"""pytest suite for user auth, profile file persistence, daily streak mailbox, anti-inflation coin economy, and 8-category leaderboard."""

from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path

from fastapi.testclient import TestClient

from backend.db import connect_db
from backend.main import app, configure_runtime
from backend.user_system import (
    DAILY_CYCLE_COINS,
    MAX_COIN_EXAMS_PER_DAY,
    WELCOME_BONUS_COINS,
    build_leaderboard,
    compute_flame_stage,
    compute_rank_tier,
    process_daily_checkin_and_weekly_payout,
    record_user_exam_completion,
)


def test_auth_register_login_persistence_and_mailbox_claim(tmp_path: Path) -> None:
    db_path = tmp_path / "auth_test.db"
    rep_root = tmp_path / "reps"
    configure_runtime(db_path=db_path, reports_root=rep_root)
    client = TestClient(app)

    # fresh server reports has_users=False
    r0 = client.get("/api/auth/status")
    assert r0.status_code == 200
    assert r0.json()["has_users"] is False

    # register first user
    r_reg = client.post(
        "/api/auth/register",
        json={"username": "thuan12a1", "password": "secret123", "display_name": "Nguyễn Thuận"},
    )
    assert r_reg.status_code == 200
    reg_data = r_reg.json()
    token = reg_data["token"]
    user = reg_data["user"]
    assert user["username"] == "thuan12a1"
    assert user["display_name"] == "Nguyễn Thuận"
    assert user["current_streak"] == 1
    assert user["flame"]["stage"] == "spark"
    assert user["claimable_mail_count"] == 2  # welcome + day-1 daily checkin

    # persistent profile json mirror created under <db_dir>/users/
    user_files = list((tmp_path / "users").glob(f"{user['id']}_*.json"))
    assert len(user_files) == 1

    # duplicate registration rejected
    r_dup = client.post("/api/auth/register", json={"username": "THUAN12A1", "password": "otherpassword"})
    assert r_dup.status_code == 400

    # wrong password rejected
    r_bad = client.post("/api/auth/login", json={"username": "thuan12a1", "password": "wrong"})
    assert r_bad.status_code == 401

    # valid login succeeds
    r_login = client.post("/api/auth/login", json={"username": "thuan12a1", "password": "secret123"})
    assert r_login.status_code == 200
    headers = {"Authorization": f"Bearer {token}"}

    # mailbox lists welcome (20 xu) + day 1 checkin (10 xu)
    r_mb = client.get("/api/mailbox", headers=headers)
    assert r_mb.status_code == 200
    mb = r_mb.json()
    assert len(mb["messages"]) == 2

    # claim all atomically adds 30 xu; second claim adds 0 (idempotent)
    r_claim = client.post("/api/mailbox/claim", json={}, headers=headers)
    assert r_claim.status_code == 200
    assert r_claim.json()["coins_added"] == WELCOME_BONUS_COINS + DAILY_CYCLE_COINS[0]
    assert r_claim.json()["coins"] == 30

    r_claim2 = client.post("/api/mailbox/claim", json={}, headers=headers)
    assert r_claim2.status_code == 200
    assert r_claim2.json()["coins_added"] == 0
    assert r_claim2.json()["coins"] == 30

    # create & submit exam as authenticated user -> awards rp, coins, updates leaderboard & json mirror
    r_room = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "bot_count": 8, "duration_sec": 600},
        headers=headers,
    )
    assert r_room.status_code == 200
    sess = r_room.json()
    r_sub = client.post(
        f"/api/rooms/{sess['room']['id']}/submit",
        json={
            "answers": {"part1": {"1": ["A"], "2": ["B"]}, "part2": {}, "part3": {}},
            "omr_sbd_filled": sess["candidate"]["sbd"],
            "omr_made_filled": sess["candidate"]["ma_de"],
            "omr_meta": {"full_name": "Nguyễn Thuận"},
        },
        headers=headers,
    )
    assert r_sub.status_code == 200
    assert "exam_reward" in r_sub.json()

    # below 100 total points: user is unranked, earns 0 rp, and does not appear on public leaderboard
    assert r_sub.json()["exam_reward"]["rp_earned"] == 0
    assert r_sub.json()["exam_reward"]["new_tier"]["id"] == "unranked"

    r_lb_unranked = client.get("/api/leaderboard?category=rank_points", headers=headers)
    assert r_lb_unranked.status_code == 200
    lb_u = r_lb_unranked.json()
    assert lb_u["min_total_points"] == 100.0
    assert lb_u["current_user_qualified"] is False
    assert lb_u["entries"] == []
    assert all(c["id"] != "omr_clean_count" for c in lb_u["categories"])
    assert len(lb_u["categories"]) == 7

    # cross 100 total points -> qualifies on leaderboard starting at bronze (0 rp), then next exam earns rp
    with connect_db(db_path) as conn:
        conn.execute("UPDATE users SET total_points = 95.0 WHERE id = ?", (user["id"],))
        cross = record_user_exam_completion(
            conn,
            user_id=user["id"],
            room_id="cross_100",
            subject="T12",
            source_exam_id="T12_101",
            total_score=8.0,
            elapsed_sec=900,
            questions_answered=22,
            omr_clean=True,
            db_path=db_path,
        )
        assert cross is not None
        assert cross["rp_earned"] == 0
        assert cross["new_tier"]["id"] == "bronze"
        assert cross["rank_up"] is True

        ranked_exam = record_user_exam_completion(
            conn,
            user_id=user["id"],
            room_id="post_100",
            subject="T12",
            source_exam_id="T12_102",
            total_score=9.0,
            elapsed_sec=900,
            questions_answered=22,
            omr_clean=True,
            db_path=db_path,
        )
        assert ranked_exam is not None
        assert ranked_exam["rp_earned"] > 0

    # verify all 7 leaderboard categories (without Chuẩn OMR) return valid sorted boards
    for cat in [
        "rank_points",
        "total_points",
        "exams_completed",
        "study_minutes",
        "avg_score",
        "current_streak",
        "high_score_count",
    ]:
        r_lb = client.get(f"/api/leaderboard?category={cat}", headers=headers)
        assert r_lb.status_code == 200
        lb = r_lb.json()
        assert lb["season"]["multiplier"] in {1, 2, 3, 5, 8, 10}
        assert len(lb["rank_tiers"]) == 8
        assert len(lb["entries"]) == 1
        assert all(e["is_real_user"] for e in lb["entries"])
        assert lb["current_user_entry"] is not None
        assert lb["current_user_qualified"] is True

    # register a 2nd real user (<100 pts stays off leaderboard until >=100 pts)
    r_reg2 = client.post(
        "/api/auth/register",
        json={"username": "ngocanh12a2", "password": "secret456", "display_name": "Ngọc Anh"},
    )
    assert r_reg2.status_code == 200
    assert client.get("/api/leaderboard", headers=headers).json()["total_real_users"] == 1
    with connect_db(db_path) as conn:
        conn.execute("UPDATE users SET total_points = 105.0, exams_completed = 12 WHERE id = ?", (r_reg2.json()["user"]["id"],))
    r_lb2 = client.get("/api/leaderboard?category=exams_completed", headers=headers)
    assert r_lb2.status_code == 200
    lb2 = r_lb2.json()
    assert lb2["total_real_users"] == 2
    assert lb2["entries"][0]["display_name"] == "Ngọc Anh"
    assert lb2["entries"][1]["display_name"] == "Nguyễn Thuận"

    # verify profile-detail, profile settings patch, and password change endpoints
    r_prof = client.get("/api/auth/profile-detail", headers=headers)
    assert r_prof.status_code == 200
    prof_data = r_prof.json()
    assert prof_data["leaderboard_status"]["qualified"] is True
    assert prof_data["academics"]["exams_completed"] >= 3
    assert "T12" in prof_data["academics"]["by_subject"]

    r_patch = client.patch(
        "/api/auth/profile",
        json={"display_name": "Thuận 12A1", "profile": {"default_solo_mode": True, "target_score": "9.5"}},
        headers=headers,
    )
    assert r_patch.status_code == 200
    assert r_patch.json()["user"]["display_name"] == "Thuận 12A1"

    r_pw = client.post(
        "/api/auth/change-password",
        json={"current_password": "secret123", "new_password": "newpass456"},
        headers=headers,
    )
    assert r_pw.status_code == 200
    assert client.post("/api/auth/login", json={"username": "thuan12a1", "password": "newpass456"}).status_code == 200

    # verify solo mode (bot_count=0) and large custom bot count (bot_count=100)
    r_solo = client.post("/api/rooms", json={"mode": "subject", "subject": "T12", "bot_count": 0}, headers=headers)
    assert r_solo.status_code == 200
    solo_sess = r_solo.json()
    assert solo_sess["room"]["total_candidates"] == 1
    r_solo_sub = client.post(
        f"/api/rooms/{solo_sess['room']['id']}/submit",
        json={
            "answers": {"part1": {}, "part2": {}, "part3": {}},
            "omr_sbd_filled": solo_sess["candidate"]["sbd"],
            "omr_made_filled": solo_sess["candidate"]["ma_de"],
            "omr_meta": {},
        },
        headers=headers,
    )
    assert r_solo_sub.status_code == 200
    assert r_solo_sub.json()["stats"]["total_candidates"] == 1
    assert r_solo_sub.json()["user"]["rank"] == 1

    r_big = client.post("/api/rooms", json={"mode": "subject", "subject": "VL12", "bot_count": 100}, headers=headers)
    assert r_big.status_code == 200
    big_sess = r_big.json()
    assert big_sess["room"]["total_candidates"] == 101
    r_big_sub = client.post(
        f"/api/rooms/{big_sess['room']['id']}/submit",
        json={
            "answers": {"part1": {"1": ["A"]}, "part2": {}, "part3": {}},
            "omr_sbd_filled": big_sess["candidate"]["sbd"],
            "omr_made_filled": big_sess["candidate"]["ma_de"],
            "omr_meta": {},
        },
        headers=headers,
    )
    assert r_big_sub.status_code == 200
    big_res = r_big_sub.json()
    assert len(big_res["graded_by_sbd"]) == 101
    sbds = [c["sbd"] for c in big_res["graded_by_sbd"]]
    assert len(set(sbds)) == 101 and sbds == sorted(sbds)


def test_anti_inflation_daily_cap_streak_flames_and_weekly_payout(tmp_path: Path) -> None:
    db_path = tmp_path / "econ.db"
    configure_runtime(db_path=db_path, reports_root=tmp_path / "reps")
    client = TestClient(app)

    r_reg = client.post("/api/auth/register", json={"username": "eco_tester", "password": "pass1234"})
    assert r_reg.status_code == 200
    uid = r_reg.json()["user"]["id"]

    # verify rank progression and flame evolution tiers
    assert compute_rank_tier(0)["id"] == "bronze"
    assert compute_rank_tier(300)["id"] == "platinum"
    assert compute_rank_tier(1850)["id"] == "challenger"
    assert compute_flame_stage(1)["stage"] == "spark"
    assert compute_flame_stage(3)["stage"] == "blaze"
    assert compute_flame_stage(7)["stage"] == "cobalt"
    assert compute_flame_stage(14)["stage"] == "plasma"
    assert compute_flame_stage(30)["stage"] == "phoenix"

    # simulate 6 exam completions in one day -> only first MAX_COIN_EXAMS_PER_DAY earn coins/rp
    base_dt = datetime(2026, 12, 17, 10, 0, 0)
    earned_coins = []
    with connect_db(db_path) as conn:
        for i in range(MAX_COIN_EXAMS_PER_DAY + 2):
            rew = record_user_exam_completion(
                conn,
                user_id=uid,
                room_id=f"rm_{i}",
                subject="T12",
                source_exam_id="T12_101",
                total_score=8.5,
                elapsed_sec=1800,
                questions_answered=20,
                omr_clean=True,
                db_path=db_path,
                now_dt=base_dt,
            )
            assert rew is not None
            earned_coins.append(rew["coins_earned"])

        assert all(c > 0 for c in earned_coins[:MAX_COIN_EXAMS_PER_DAY])
        assert all(c == 0 for c in earned_coins[MAX_COIN_EXAMS_PER_DAY:])

        # qualify user (>= 100 total points) and advance 8 consecutive days -> triggers weekly leaderboard payout once
        conn.execute(
            "UPDATE users SET total_points = 120.0, created_iso = ?, last_login_date = ? WHERE id = ?",
            ("2026-12-10T09:00:00", "2026-12-10", uid),
        )
        res_next_week = process_daily_checkin_and_weekly_payout(conn, uid, now_dt=base_dt + timedelta(days=7))
        assert res_next_week["new_daily_mail"] is True
        assert res_next_week["new_weekly_mail"] is True

        # repeating same week never duplicates payout
        res_repeat = process_daily_checkin_and_weekly_payout(conn, uid, now_dt=base_dt + timedelta(days=7))
        assert res_repeat["new_weekly_mail"] is False

        lb = build_leaderboard(conn, category="rank_points", current_user_id=uid, now_dt=base_dt + timedelta(days=7))
        assert lb["current_user_rank"] is not None


def test_hidden_admin_challenger_mail_and_private_room_gate(tmp_path: Path) -> None:
    db_path = tmp_path / "admin_gate.db"
    configure_runtime(db_path=db_path, reports_root=tmp_path / "admin_reps")
    client = TestClient(app)

    r_admin = client.post("/api/auth/register", json={"username": "thiquocthuan", "password": "pw_admin_gate"})
    r_std = client.post("/api/auth/register", json={"username": "student01", "password": "pw_student01"})
    assert r_admin.status_code == 200 and r_std.status_code == 200

    admin_user = r_admin.json()["user"]
    std_user = r_std.json()["user"]
    assert admin_user["is_admin"] is True
    assert admin_user["is_hidden_from_leaderboard"] is True
    assert std_user["is_admin"] is False

    admin_hdr = {"Authorization": f"Bearer {r_admin.json()['token']}"}
    std_hdr = {"Authorization": f"Bearer {r_std.json()['token']}"}

    # verify 1B coin + Challenger rank mail was auto-delivered to admin mailbox on register
    admin_mb = client.get("/api/mailbox", headers=admin_hdr).json()
    grant_mail = next(m for m in admin_mb["messages"] if m["mail_key"] == "admin_billion_challenger_grant")
    assert grant_mail["coins_reward"] == 1_000_000_000
    assert grant_mail["claimed"] is False

    # even with 500 total points and challenger rp, admin must stay completely hidden from leaderboard
    with connect_db(db_path) as conn:
        conn.execute("UPDATE users SET total_points = 500.0, exams_completed = 50 WHERE id = ?", (admin_user["id"],))
        conn.execute("UPDATE users SET total_points = 120.0, exams_completed = 14 WHERE id = ?", (std_user["id"],))

    r_claim = client.post("/api/mailbox/claim", json={"mail_id": grant_mail["id"]}, headers=admin_hdr)
    assert r_claim.status_code == 200
    assert r_claim.json()["coins_added"] == 1_000_000_000
    assert r_claim.json()["user"]["coins"] == 1_000_000_000
    assert r_claim.json()["user"]["rank_tier"]["id"] == "challenger"
    assert r_claim.json()["user"]["rank_points"] == 1800

    lb_admin = client.get("/api/leaderboard", headers=admin_hdr).json()
    assert lb_admin["current_user_is_hidden_admin"] is True
    assert lb_admin["current_user_rank"] is None
    assert lb_admin["total_real_users"] == 1
    assert all(e["id"] != admin_user["id"] for e in lb_admin["entries"])

    # non-admin authenticated user cannot call /api/homework/unlock
    r_hw_denied = client.post("/api/homework/unlock", json={"access_code": "any-code-123456"}, headers=std_hdr)
    assert r_hw_denied.status_code == 403
    assert "quản trị" in r_hw_denied.json()["detail"].lower()


def test_coin_reward_tiers_and_p2p_transfer_with_admin_fee(tmp_path: Path) -> None:
    from backend.user_system import compute_exam_coin_reward, compute_transfer_fee

    # verify exact tiered coin payout rules for standard and comprehensive exams
    assert compute_exam_coin_reward(4.99, False) == 0
    assert compute_exam_coin_reward(5.0, False) == 1
    assert compute_exam_coin_reward(6.25, False) == 3
    assert compute_exam_coin_reward(7.75, False) == 5
    assert compute_exam_coin_reward(8.0, False) == 10
    assert compute_exam_coin_reward(9.25, False) == 20
    assert compute_exam_coin_reward(10.0, False) == 30

    # review/comprehensive exams award 0 coins regardless of score
    assert compute_exam_coin_reward(7.9, True) == 0
    assert compute_exam_coin_reward(8.0, True) == 0
    assert compute_exam_coin_reward(9.0, True) == 0
    assert compute_exam_coin_reward(10.0, True) == 0

    assert compute_transfer_fee(10) == 2
    assert compute_transfer_fee(50) == 4
    assert compute_transfer_fee(100) == 8

    db_path = tmp_path / "tx_test.db"
    configure_runtime(db_path=db_path, reports_root=tmp_path / "tx_reps")
    client = TestClient(app)

    # create fee recipient, sender, and recipient accounts
    r_admin = client.post("/api/auth/register", json={"username": "thiquocthuan", "password": "pw_admin_test"})
    r_sender = client.post("/api/auth/register", json={"username": "sender01", "password": "pw_sender01"})
    r_recv = client.post("/api/auth/register", json={"username": "recv01", "password": "pw_recv01"})
    assert r_admin.status_code == 200 and r_sender.status_code == 200 and r_recv.status_code == 200

    admin_hdr = {"Authorization": f"Bearer {r_admin.json()['token']}"}
    sender_hdr = {"Authorization": f"Bearer {r_sender.json()['token']}"}
    recv_hdr = {"Authorization": f"Bearer {r_recv.json()['token']}"}

    # claim admin & sender welcome + day-1 (30 xu each), plus credit +30 xu via mock exam + 10.0 score (total 60 xu)
    client.post("/api/mailbox/claim", json={}, headers=admin_hdr)
    client.post("/api/mailbox/claim", json={}, headers=sender_hdr)
    with connect_db(db_path) as conn:
        record_user_exam_completion(
            conn,
            user_id=r_sender.json()["user"]["id"],
            room_id="tx_exam_1",
            subject="VL12",
            source_exam_id="VL12_101",
            total_score=10.0,
            elapsed_sec=1200,
            questions_answered=28,
            omr_clean=True,
            is_comprehensive=False,
            db_path=db_path,
        )

    # transfer 50 xu -> fee 4 xu -> sender debited 54 xu (60 - 54 = 6), recipient +50 xu, admin gets +4 xu in mailbox
    r_tx = client.post(
        "/api/coins/transfer",
        json={"recipient_username": "recv01", "amount": 50, "note": "Mở đề Quảng Ninh"},
        headers=sender_hdr,
    )
    assert r_tx.status_code == 200
    tx = r_tx.json()
    assert tx["amount"] == 50
    assert tx["fee"] == 4
    assert tx["total_debit"] == 54
    assert tx["user"]["coins"] == 6

    # recipient must NOT auto-receive coins before clicking Claim in mailbox
    recv_me = client.get("/api/auth/me", headers=recv_hdr).json()["user"]
    assert recv_me["coins"] == 0
    recv_mb = client.get("/api/mailbox", headers=recv_hdr).json()
    tx_mails = [m for m in recv_mb["messages"] if m["category"] == "transfer_received"]
    assert len(tx_mails) == 1
    assert tx_mails[0]["coins_reward"] == 50
    assert tx_mails[0]["claimed"] is False

    # claiming transfer mail credits +50 xu to recipient
    r_recv_claim = client.post("/api/mailbox/claim", json={"mail_id": tx_mails[0]["id"]}, headers=recv_hdr)
    assert r_recv_claim.status_code == 200
    assert r_recv_claim.json()["coins_added"] == 50
    assert r_recv_claim.json()["coins"] == 50

    admin_mb = client.get("/api/mailbox", headers=admin_hdr).json()
    fee_mails = [m for m in admin_mb["messages"] if m["category"] == "transfer_fee"]
    assert len(fee_mails) == 1
    assert fee_mails[0]["coins_reward"] == 4
    assert fee_mails[0]["claimed"] is False

    # claiming admin fee mailbox credits +4 xu
    r_admin_claim = client.post("/api/mailbox/claim", json={"mail_id": fee_mails[0]["id"]}, headers=admin_hdr)
    assert r_admin_claim.status_code == 200
    assert r_admin_claim.json()["coins_added"] == 4
