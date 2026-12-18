"""user authentication, continuous profile persistence, rank system, anti-inflation coin economy, mailbox, and leaderboard."""

from __future__ import annotations

import hashlib
import hmac
import json
import math
import os
import random
import re
import secrets
import sqlite3
import time
import uuid
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

from backend.db import get_db_path, json_dumps, json_loads

SESSION_TTL_SEC = 30 * 24 * 3600
MAX_COIN_EXAMS_PER_DAY = 4
WELCOME_BONUS_COINS = 20

QUANG_NINH_EXAM_ID = "T12_114"
PACK_QN_T12 = "PACK_QN_T12"
QUANG_NINH_GROUP_IDS: tuple[str, ...] = ("T12_111", "T12_112", "T12_113", "T12_114")
HA_NOI_EXAM_ID = "T12_115"
PACK_HN_T12 = "PACK_HN_T12"
HA_NOI_GROUP_IDS: tuple[str, ...] = ("T12_115", "T12_116")
REVIEW_VL12_EXAM_ID = "VL12_NBM178"

EXAM_PACK_MAP: dict[str, str] = {
    **{eid: PACK_QN_T12 for eid in QUANG_NINH_GROUP_IDS},
    **{eid: PACK_HN_T12 for eid in HA_NOI_GROUP_IDS},
    REVIEW_VL12_EXAM_ID: REVIEW_VL12_EXAM_ID,
}

PACK_UNLOCK_COSTS: dict[str, int] = {
    PACK_QN_T12: 1,
    PACK_HN_T12: 1,
    REVIEW_VL12_EXAM_ID: 5,
}
# keep legacy alias for existing callers/imports
EXAM_UNLOCK_COSTS = {eid: PACK_UNLOCK_COSTS[pid] for eid, pid in EXAM_PACK_MAP.items()}

# balanced transfer economics: 8% fee (min 2 xu), min transfer 10 xu
MIN_TRANSFER_COINS = 10
MAX_TRANSFER_COINS = 1_000_000
TRANSFER_FEE_RATE = 0.08
MIN_TRANSFER_FEE = 2
FEE_RECIPIENT_USERNAME = os.environ.get("TRAM_LUYEN_THI_FEE_RECIPIENT", "thiquocthuan")
ADMIN_USERNAME = os.environ.get("TRAM_LUYEN_THI_ADMIN_USER", FEE_RECIPIENT_USERNAME).strip().lower()
LEADERBOARD_MIN_TOTAL_POINTS = 100.0


def is_admin_username(username: str | None) -> bool:
    return (username or "").strip().lower() == ADMIN_USERNAME

# bounded 7-day daily check-in reward cycle (total 143 xu/week -> prevents runaway inflation)
DAILY_CYCLE_COINS: tuple[int, ...] = (10, 12, 15, 18, 22, 26, 40)

# one-time streak milestone bonus on exact days
STREAK_MILESTONE_BONUS: dict[int, int] = {
    14: 25,
    30: 50,
    60: 80,
    100: 120,
    180: 180,
    365: 300,
}

# weighted weekly random multiplier distribution
WEEKLY_MULTIPLIER_WEIGHTS: list[tuple[int, int, str]] = [
    (1, 40, "Tuần Tiêu Chuẩn ×1"),
    (2, 28, "Tuần Tăng Tốc ×2"),
    (3, 16, "Tuần Nhân Ba ×3"),
    (5, 10, "Tuần Đặc Biệt ×5"),
    (8, 4, "Tuần Cực Đại ×8"),
    (10, 2, "Tuần Jackpot ×10"),
]

# internet-standard 8-tier competitive ranking hierarchy
RANK_TIERS: list[dict[str, Any]] = [
    {"id": "bronze", "name": "Đồng", "en": "Bronze", "min_rp": 0, "stipend": 0, "color": "#B45309"},
    {"id": "silver", "name": "Bạc", "en": "Silver", "min_rp": 50, "stipend": 4, "color": "#64748B"},
    {"id": "gold", "name": "Vàng", "en": "Gold", "min_rp": 150, "stipend": 8, "color": "#D97706"},
    {"id": "platinum", "name": "Bạch Kim", "en": "Platinum", "min_rp": 300, "stipend": 12, "color": "#0891B2"},
    {"id": "emerald", "name": "Ngọc Lục Bảo", "en": "Emerald", "min_rp": 500, "stipend": 18, "color": "#059669"},
    {"id": "diamond", "name": "Kim Cương", "en": "Diamond", "min_rp": 800, "stipend": 25, "color": "#2563EB"},
    {"id": "master", "name": "Cao Thủ", "en": "Master", "min_rp": 1200, "stipend": 35, "color": "#7C3AED"},
    {"id": "challenger", "name": "Thách Đấu", "en": "Challenger", "min_rp": 1800, "stipend": 50, "color": "#DC2626"},
]

# weekly base coin payout by leaderboard placement (before weekly multiplier)
WEEKLY_BASE_PAYOUTS: list[tuple[int, int, int]] = [
    (1, 1, 80),
    (2, 2, 60),
    (3, 3, 45),
    (4, 5, 30),
    (6, 10, 20),
    (11, 20, 12),
    (21, 9999, 6),
]

LEADERBOARD_CATEGORIES: list[dict[str, str]] = [
    {"id": "rank_points", "label": "Hạng Đấu", "unit": "RP", "desc": "Điểm xếp hạng tổng hợp quyết định Bậc Hạng"},
    {"id": "total_points", "label": "Tổng Điểm", "unit": "đ", "desc": "Tổng điểm tích lũy qua mọi bài thi"},
    {"id": "exams_completed", "label": "Số Đề Thi", "unit": "đề", "desc": "Tổng số đề thi thử đã hoàn thành"},
    {"id": "study_minutes", "label": "Bền Bỉ", "unit": "phút", "desc": "Tổng thời gian tập trung làm bài"},
    {"id": "avg_score", "label": "Chính Xác", "unit": "đ/đề", "desc": "Điểm trung bình mỗi bài thi"},
    {"id": "current_streak", "label": "Chuỗi Ngày", "unit": "ngày", "desc": "Số ngày đăng nhập liên tục giữ chuỗi"},
    {"id": "high_score_count", "label": "Điểm 8.5+", "unit": "lần", "desc": "Số bài đạt từ 8,50 điểm trở lên"},
]


class AuthError(ValueError):
    pass


def normalize_username(raw: str) -> str:
    cleaned = re.sub(r"\s+", " ", (raw or "").strip()).lower()
    if len(cleaned) < 2 or len(cleaned) > 36:
        raise AuthError("Tên đăng nhập phải từ 2 đến 36 ký tự")
    if any(ord(ch) < 32 for ch in cleaned):
        raise AuthError("Tên đăng nhập chứa ký tự không hợp lệ")
    return cleaned


def validate_password(raw: str) -> str:
    if not raw or len(raw) < 4:
        raise AuthError("Mật khẩu phải có ít nhất 4 ký tự")
    if len(raw) > 128:
        raise AuthError("Mật khẩu tối đa 128 ký tự")
    return raw


def hash_password(password: str, salt_hex: str | None = None) -> tuple[str, str]:
    salt = bytes.fromhex(salt_hex) if salt_hex else secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=16384, r=8, p=1, dklen=32)
    return digest.hex(), salt.hex()


def verify_password(password: str, stored_hash: str, salt_hex: str) -> bool:
    cand_hash, _ = hash_password(password, salt_hex)
    return hmac.compare_digest(cand_hash, stored_hash)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def compute_rank_tier(rank_points: int) -> dict[str, Any]:
    rp = max(0, int(rank_points))
    current = RANK_TIERS[0]
    next_tier: dict[str, Any] | None = None
    for idx, tier in enumerate(RANK_TIERS):
        if rp >= tier["min_rp"]:
            current = tier
            next_tier = RANK_TIERS[idx + 1] if idx + 1 < len(RANK_TIERS) else None
        else:
            break
    if next_tier:
        span = max(1, next_tier["min_rp"] - current["min_rp"])
        pct = round(min(100.0, ((rp - current["min_rp"]) / span) * 100.0), 1)
        rp_to_next = max(0, next_tier["min_rp"] - rp)
    else:
        pct = 100.0
        rp_to_next = 0
    return {
        "id": current["id"],
        "name": current["name"],
        "en": current["en"],
        "color": current["color"],
        "min_rp": current["min_rp"],
        "stipend": current["stipend"],
        "next_id": next_tier["id"] if next_tier else None,
        "next_name": next_tier["name"] if next_tier else None,
        "next_min_rp": next_tier["min_rp"] if next_tier else None,
        "rp_to_next": rp_to_next,
        "progress_pct": pct,
    }


def compute_effective_rank_tier(
    rank_points: int,
    total_points: float,
    *,
    is_admin: bool = False,
) -> dict[str, Any]:
    if not is_admin and float(total_points) < LEADERBOARD_MIN_TOTAL_POINTS:
        pts = max(0.0, float(total_points))
        pct = round(min(100.0, (pts / LEADERBOARD_MIN_TOTAL_POINTS) * 100.0), 1)
        return {
            "id": "unranked",
            "name": "Chưa xếp hạng",
            "en": "Unranked",
            "color": "#64748B",
            "min_rp": 0,
            "stipend": 0,
            "next_id": "bronze",
            "next_name": "Đồng",
            "next_min_rp": 0,
            "rp_to_next": 0,
            "progress_pct": pct,
        }
    return compute_rank_tier(rank_points)


def compute_flame_stage(streak: int) -> dict[str, Any]:
    s = max(0, int(streak))
    if s >= 30:
        return {"stage": "phoenix", "label": "Xuất sắc", "tier": 5, "next_milestone": 60 if s < 60 else 100}
    if s >= 14:
        return {"stage": "plasma", "label": "Vững vàng", "tier": 4, "next_milestone": 30}
    if s >= 7:
        return {"stage": "cobalt", "label": "Bền bỉ", "tier": 3, "next_milestone": 14}
    if s >= 3:
        return {"stage": "blaze", "label": "Đều đặn", "tier": 2, "next_milestone": 7}
    if s >= 1:
        return {"stage": "spark", "label": "Khởi đầu", "tier": 1, "next_milestone": 3}
    return {"stage": "dormant", "label": "Chưa bắt đầu", "tier": 0, "next_milestone": 1}


def iso_week_key(dt: datetime | None = None) -> str:
    d = (dt or datetime.now()).date()
    iso_year, iso_week, _ = d.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"


def prev_iso_week_key(dt: datetime | None = None) -> str:
    d = (dt or datetime.now()).date() - timedelta(days=7)
    iso_year, iso_week, _ = d.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"


def seconds_until_week_end(now_dt: datetime | None = None) -> tuple[int, str]:
    now = now_dt or datetime.now()
    # iso week ends sunday 23:59:59 -> next monday 00:00:00
    days_ahead = 7 - now.weekday()
    next_monday = (now + timedelta(days=days_ahead)).replace(hour=0, minute=0, second=0, microsecond=0)
    secs = max(0, int((next_monday - now).total_seconds()))
    return secs, next_monday.isoformat(timespec="seconds")


def get_or_create_weekly_season(
    conn: sqlite3.Connection,
    week_key: str | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    wk = week_key or iso_week_key(now_dt)
    row = conn.execute("SELECT * FROM weekly_seasons WHERE week_key = ?", (wk,)).fetchone()
    if row:
        return dict(row)

    # deterministic per-week weighted roll seeded with system entropy + week_key when first created
    rng = random.SystemRandom()
    mults = [m for m, _, _ in WEEKLY_MULTIPLIER_WEIGHTS]
    weights = [w for _, w, _ in WEEKLY_MULTIPLIER_WEIGHTS]
    chosen = rng.choices(mults, weights=weights, k=1)[0]
    label = next(lbl for m, _, lbl in WEEKLY_MULTIPLIER_WEIGHTS if m == chosen)
    created_iso = (now_dt or datetime.now()).isoformat(timespec="seconds")
    conn.execute(
        "INSERT OR IGNORE INTO weekly_seasons (week_key, multiplier, multiplier_label, created_iso) VALUES (?, ?, ?, ?)",
        (wk, chosen, label, created_iso),
    )
    row = conn.execute("SELECT * FROM weekly_seasons WHERE week_key = ?", (wk,)).fetchone()
    return dict(row)


def _base_payout_for_rank(rank_pos: int) -> int:
    for lo, hi, coins in WEEKLY_BASE_PAYOUTS:
        if lo <= rank_pos <= hi:
            return coins
    return 6


def log_user_activity(
    conn: sqlite3.Connection,
    user_id: str,
    event_type: str,
    detail: dict[str, Any] | None = None,
    now_dt: datetime | None = None,
) -> None:
    conn.execute(
        "INSERT INTO user_activity_log (user_id, event_type, detail_json, created_iso) VALUES (?, ?, ?, ?)",
        (
            user_id,
            event_type,
            json_dumps(detail or {}),
            (now_dt or datetime.now()).isoformat(timespec="seconds"),
        ),
    )


def sync_user_profile_file(
    conn: sqlite3.Connection,
    user_id: str,
    db_path: Path | None = None,
) -> Path | None:
    """mirror full user profile, stats, mailbox summary, and recent activity to data/users/<id>.json."""
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        return None
    base_dir = get_db_path(db_path).parent / "users"
    base_dir.mkdir(parents=True, exist_ok=True)
    safe_slug = re.sub(r"[^a-z0-9_-]+", "_", row["username"].lower()).strip("_") or "user"
    target = base_dir / f"{row['id']}_{safe_slug[:24]}.json"

    acts = conn.execute(
        "SELECT event_type, detail_json, created_iso FROM user_activity_log WHERE user_id = ? ORDER BY id DESC LIMIT 40",
        (user_id,),
    ).fetchall()
    rooms = conn.execute(
        """
        SELECT r.id, r.subject, r.source_exam_id, r.status, r.created_iso, c.total_score, c.rank
        FROM rooms r
        LEFT JOIN candidates c ON c.room_id = r.id AND c.is_user = 1
        WHERE r.user_id = ?
        ORDER BY r.started_at DESC
        LIMIT 30
        """,
        (user_id,),
    ).fetchall()

    snapshot = {
        "id": row["id"],
        "username": row["username"],
        "display_name": row["display_name"],
        "coins": int(row["coins"]),
        "rank_points": int(row["rank_points"]),
        "rank_tier": compute_effective_rank_tier(
            int(row["rank_points"]),
            float(row["total_points"]),
            is_admin=is_admin_username(row["username"]),
        ),
        "total_points": round(float(row["total_points"]), 2),
        "exams_completed": int(row["exams_completed"]),
        "total_study_sec": int(row["total_study_sec"]),
        "questions_answered": int(row["questions_answered"]),
        "high_score_count": int(row["high_score_count"]),
        "perfect_scores": int(row["perfect_scores"]),
        "omr_clean_count": int(row["omr_clean_count"]),
        "current_streak": int(row["current_streak"]),
        "longest_streak": int(row["longest_streak"]),
        "flame": compute_flame_stage(int(row["current_streak"])),
        "last_login_date": row["last_login_date"],
        "created_iso": row["created_iso"],
        "profile": json_loads(row["profile_json"], {}),
        "recent_rooms": [dict(r) for r in rooms],
        "recent_activity": [
            {"event_type": a["event_type"], "detail": json_loads(a["detail_json"], {}), "created_iso": a["created_iso"]}
            for a in acts
        ],
        "synced_at": datetime.now().isoformat(timespec="seconds"),
    }

    tmp_file = target.with_suffix(".tmp")
    tmp_file.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp_file.replace(target)
    return target


def serialize_user(conn: sqlite3.Connection, row: sqlite3.Row) -> dict[str, Any]:
    unread = conn.execute(
        "SELECT COUNT(*) AS cnt FROM mailbox_messages WHERE user_id = ? AND (claimed = 0 AND coins_reward > 0 OR is_read = 0)",
        (row["id"],),
    ).fetchone()["cnt"]
    claimable = conn.execute(
        "SELECT COUNT(*) AS cnt FROM mailbox_messages WHERE user_id = ? AND claimed = 0 AND coins_reward > 0",
        (row["id"],),
    ).fetchone()["cnt"]
    exams = int(row["exams_completed"])
    total_pts = round(float(row["total_points"]), 2)
    avg_score = round(total_pts / exams, 2) if exams > 0 else 0.0
    streak = int(row["current_streak"])
    is_unlim = bool(row["is_unlimited_coins"]) if "is_unlimited_coins" in row.keys() else False
    is_admin = is_admin_username(row["username"])
    is_ranked = (not is_admin) and total_pts >= LEADERBOARD_MIN_TOTAL_POINTS
    points_to_rank = 0.0 if (is_admin or total_pts >= LEADERBOARD_MIN_TOTAL_POINTS) else round(LEADERBOARD_MIN_TOTAL_POINTS - total_pts, 2)
    effective_rp = int(row["rank_points"]) if (is_admin or is_ranked) else 0
    rank_tier = compute_effective_rank_tier(effective_rp, total_pts, is_admin=is_admin)
    today_str = date.today().isoformat()
    daily_used = int(row["daily_coin_exams"]) if row["daily_coin_date"] == today_str else 0
    raw_unlocks = [
        r["exam_id"]
        for r in conn.execute("SELECT exam_id FROM user_exam_unlocks WHERE user_id = ? ORDER BY id ASC", (row["id"],)).fetchall()
    ]
    unlocked_set: list[str] = []
    for u_item in raw_unlocks:
        if u_item not in unlocked_set:
            unlocked_set.append(u_item)
        if u_item == PACK_QN_T12 or u_item == QUANG_NINH_EXAM_ID:
            if PACK_QN_T12 not in unlocked_set:
                unlocked_set.append(PACK_QN_T12)
            for eid in QUANG_NINH_GROUP_IDS:
                if eid not in unlocked_set:
                    unlocked_set.append(eid)
        if u_item == PACK_HN_T12 or u_item in HA_NOI_GROUP_IDS:
            if PACK_HN_T12 not in unlocked_set:
                unlocked_set.append(PACK_HN_T12)
            for eid in HA_NOI_GROUP_IDS:
                if eid not in unlocked_set:
                    unlocked_set.append(eid)
    return {
        "id": row["id"],
        "username": row["username"],
        "display_name": row["display_name"],
        "is_admin": is_admin,
        "is_hidden_from_leaderboard": is_admin,
        "is_ranked": is_ranked,
        "leaderboard_min_points": LEADERBOARD_MIN_TOTAL_POINTS,
        "points_to_rank": points_to_rank,
        "coins": int(row["coins"]),
        "is_unlimited_coins": is_unlim,
        "unlocked_exams": unlocked_set,
        "rank_points": effective_rp,
        "rank_tier": rank_tier,
        "total_points": total_pts,
        "exams_completed": exams,
        "avg_score": avg_score,
        "total_study_sec": int(row["total_study_sec"]),
        "study_minutes": round(int(row["total_study_sec"]) / 60.0, 1),
        "questions_answered": int(row["questions_answered"]),
        "high_score_count": int(row["high_score_count"]),
        "perfect_scores": int(row["perfect_scores"]),
        "current_streak": streak,
        "longest_streak": int(row["longest_streak"]),
        "flame": compute_flame_stage(streak),
        "daily_coin_exams_used": daily_used,
        "daily_coin_exams_max": MAX_COIN_EXAMS_PER_DAY,
        "last_login_date": row["last_login_date"],
        "created_iso": row["created_iso"],
        "profile": json_loads(row["profile_json"], {}),
        "unread_mail_count": int(unread),
        "claimable_mail_count": int(claimable),
    }


def _issue_session(conn: sqlite3.Connection, user_id: str, now_ts: float | None = None) -> str:
    now = now_ts or time.time()
    token = secrets.token_urlsafe(32)
    conn.execute(
        "INSERT INTO user_sessions (token_hash, user_id, created_at, expires_at, last_seen_at) VALUES (?, ?, ?, ?, ?)",
        (hash_token(token), user_id, now, now + SESSION_TTL_SEC, now),
    )
    return token


def process_daily_checkin_and_weekly_payout(
    conn: sqlite3.Connection,
    user_id: str,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    """update login streak, drop daily check-in mail (idempotent), and settle previous week leaderboard payout."""
    now = now_dt or datetime.now()
    today_str = now.date().isoformat()
    yesterday_str = (now.date() - timedelta(days=1)).isoformat()

    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        return {"new_daily_mail": False, "new_weekly_mail": False}

    last_date = row["last_login_date"]
    cur_streak = int(row["current_streak"])
    best_streak = int(row["longest_streak"])
    new_daily = False

    if last_date != today_str:
        if last_date == yesterday_str:
            cur_streak += 1
        else:
            cur_streak = 1
        best_streak = max(best_streak, cur_streak)

        conn.execute(
            "UPDATE users SET current_streak = ?, longest_streak = ?, last_login_date = ?, last_active_at = ? WHERE id = ?",
            (cur_streak, best_streak, today_str, time.time(), user_id),
        )

        # bounded 7-day cycle + exact milestone bonus
        cycle_idx = (cur_streak - 1) % len(DAILY_CYCLE_COINS)
        base_daily = DAILY_CYCLE_COINS[cycle_idx]
        milestone_bonus = STREAK_MILESTONE_BONUS.get(cur_streak, 0)
        reward_coins = base_daily + milestone_bonus
        flame = compute_flame_stage(cur_streak)

        title = f"Quà điểm danh ngày {now.strftime('%d/%m')} • Chuỗi {cur_streak} ngày"
        body = (
            f"Ngọn lửa [{flame['label']}] đang rực sáng ở ngày thứ {cur_streak} (chu kỳ ngày {cycle_idx + 1}/7). "
            f"Bạn nhận được +{base_daily} Xu điểm danh hằng ngày"
            + (f" và +{milestone_bonus} Xu thưởng cột mốc chuỗi {cur_streak} ngày!" if milestone_bonus else ".")
        )
        mail_key = f"daily:{today_str}"
        cur = conn.execute(
            """
            INSERT OR IGNORE INTO mailbox_messages (
                id, user_id, mail_key, category, title, body, coins_reward,
                streak_day, multiplier, meta_json, is_read, claimed, created_iso
            ) VALUES (?, ?, ?, 'daily_checkin', ?, ?, ?, ?, 1, ?, 0, 0, ?)
            """,
            (
                f"mail_{uuid.uuid4().hex[:12]}",
                user_id,
                mail_key,
                title,
                body,
                reward_coins,
                cur_streak,
                json_dumps({"cycle_day": cycle_idx + 1, "base_coins": base_daily, "milestone_bonus": milestone_bonus, "flame": flame}),
                now.isoformat(timespec="seconds"),
            ),
        )
        new_daily = cur.rowcount > 0

    # ensure admin account always has the 1B xu + challenger rank grant mail (idempotent)
    if is_admin_username(row["username"]):
        conn.execute("UPDATE users SET rank_points = MAX(rank_points, 1800) WHERE id = ?", (user_id,))
        conn.execute(
            """
            INSERT OR IGNORE INTO mailbox_messages (
                id, user_id, mail_key, category, title, body, coins_reward,
                streak_day, multiplier, meta_json, is_read, claimed, created_iso
            ) VALUES (?, ?, 'admin_billion_challenger_grant', 'special', ?, ?, ?, 0, 1, ?, 0, 0, ?)
            """,
            (
                f"mail_{uuid.uuid4().hex[:12]}",
                user_id,
                "Đặc quyền Quản trị — Quà tặng 1B Xu & Hạng Thách Đấu",
                "Hệ thống gửi tặng tài khoản quản trị 1.000.000.000 Xu (1B) kèm tự động nâng bậc hạng Thách Đấu (1.800 RP). Tài khoản quản trị được đặt ở chế độ ẩn trên Bảng Xếp Hạng công khai.",
                1_000_000_000,
                json_dumps({"grant_rank_tier": "challenger", "grant_rank_points": 1800}),
                now.isoformat(timespec="seconds"),
            ),
        )

    # ensure current week season exists
    get_or_create_weekly_season(conn, iso_week_key(now), now)

    # settle unclaimed previous week leaderboard payout if user existed before this week
    new_weekly = _maybe_settle_previous_week_payout(conn, user_id, now)
    return {"new_daily_mail": new_daily, "new_weekly_mail": new_weekly}


def _maybe_settle_previous_week_payout(
    conn: sqlite3.Connection,
    user_id: str,
    now_dt: datetime,
) -> bool:
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        return False

    cur_wk = iso_week_key(now_dt)
    prev_wk = prev_iso_week_key(now_dt)
    created_str = str(row["created_iso"] or "")
    try:
        created_dt = datetime.fromisoformat(created_str)
    except ValueError:
        return False

    # hidden admin and unqualified users (< 100 total points) do not receive weekly leaderboard payouts
    if is_admin_username(row["username"]) or float(row["total_points"]) < LEADERBOARD_MIN_TOTAL_POINTS:
        return False

    # only award previous week if user already existed before current week and completed >= 1 exam
    if iso_week_key(created_dt) >= cur_wk or int(row["exams_completed"]) < 1:
        return False

    already = conn.execute(
        "SELECT 1 FROM weekly_payouts WHERE user_id = ? AND week_key = ?",
        (user_id, prev_wk),
    ).fetchone()
    if already:
        return False

    season = get_or_create_weekly_season(conn, prev_wk, now_dt - timedelta(days=7))
    board = build_leaderboard(conn, category="rank_points", current_user_id=user_id, now_dt=now_dt)
    user_rank = board["current_user_rank"] or 25
    tier = compute_rank_tier(int(row["rank_points"]))
    base_coins = _base_payout_for_rank(user_rank)
    mult = int(season["multiplier"])
    stipend = int(tier["stipend"])
    total_coins = base_coins * mult + stipend

    conn.execute(
        """
        INSERT OR IGNORE INTO weekly_payouts (
            user_id, week_key, rank_pos, tier_id, base_coins, multiplier, tier_bonus, total_coins, created_iso
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (user_id, prev_wk, user_rank, tier["id"], base_coins, mult, stipend, total_coins, now_dt.isoformat(timespec="seconds")),
    )
    cur = conn.execute(
        """
        INSERT OR IGNORE INTO mailbox_messages (
            id, user_id, mail_key, category, title, body, coins_reward,
            streak_day, multiplier, meta_json, is_read, claimed, created_iso
        ) VALUES (?, ?, ?, 'weekly_rank', ?, ?, ?, 0, ?, ?, 0, 0, ?)
        """,
        (
            f"mail_{uuid.uuid4().hex[:12]}",
            user_id,
            f"weekly:{prev_wk}",
            f"Thưởng Tổng kết Bảng Xếp hạng Tuần {prev_wk} ({season['multiplier_label']})",
            (
                f"Chúc mừng bạn kết thúc tuần {prev_wk} ở Hạng #{user_rank} ({tier['name']}). "
                f"Thưởng cơ bản {base_coins} Xu × hệ số tuần {mult} = {base_coins * mult} Xu"
                + (f" + phụ cấp bậc {tier['name']} {stipend} Xu" if stipend else "")
                + f" → Tổng nhận {total_coins} Xu!"
            ),
            total_coins,
            mult,
            json_dumps({"week_key": prev_wk, "rank_pos": user_rank, "tier_id": tier["id"], "base_coins": base_coins, "stipend": stipend}),
            now_dt.isoformat(timespec="seconds"),
        ),
    )
    if cur.rowcount > 0:
        log_user_activity(conn, user_id, "weekly_payout", {"week_key": prev_wk, "rank": user_rank, "coins": total_coins, "multiplier": mult}, now_dt)
        return True
    return False


def register_user(
    conn: sqlite3.Connection,
    *,
    username: str,
    password: str,
    display_name: str | None = None,
    db_path: Path | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    now = now_dt or datetime.now()
    norm_user = normalize_username(username)
    valid_pw = validate_password(password)
    disp = re.sub(r"\s+", " ", (display_name or username).strip())[:48] or norm_user

    exists = conn.execute("SELECT 1 FROM users WHERE username = ?", (norm_user,)).fetchone()
    if exists:
        raise AuthError("Tên tài khoản này đã được đăng ký — vui lòng chuyển sang Đăng nhập hoặc chọn tên khác")

    user_id = f"usr_{uuid.uuid4().hex[:12]}"
    pw_hash, pw_salt = hash_password(valid_pw)
    now_ts = time.time()
    created_iso = now.isoformat(timespec="seconds")

    conn.execute(
        """
        INSERT INTO users (
            id, username, display_name, password_hash, password_salt,
            coins, rank_points, total_points, exams_completed, total_study_sec,
            questions_answered, high_score_count, perfect_scores, omr_clean_count,
            current_streak, longest_streak, last_login_date, daily_coin_date,
            daily_coin_exams, last_active_at, created_iso, profile_json
        ) VALUES (?, ?, ?, ?, ?, 0, 0, 0.0, 0, 0, 0, 0, 0, 0, 0, 0, NULL, NULL, 0, ?, ?, '{}')
        """,
        (user_id, norm_user, disp, pw_hash, pw_salt, now_ts, created_iso),
    )

    # welcome gift mail
    conn.execute(
        """
        INSERT OR IGNORE INTO mailbox_messages (
            id, user_id, mail_key, category, title, body, coins_reward,
            streak_day, multiplier, meta_json, is_read, claimed, created_iso
        ) VALUES (?, ?, 'welcome', 'welcome', ?, ?, ?, 0, 1, '{}', 0, 0, ?)
        """,
        (
            f"mail_{uuid.uuid4().hex[:12]}",
            user_id,
            "Chào mừng đến với Trạm Luyện Thi!",
            f"Chào {disp}! Hồ sơ luyện thi của bạn đã được kích hoạt và đồng bộ tự động. Tặng bạn +{WELCOME_BONUS_COINS} Xu khởi đầu — hãy vào Hộp thư để nhận quà điểm danh mỗi ngày nhé.",
            WELCOME_BONUS_COINS,
            created_iso,
        ),
    )

    process_daily_checkin_and_weekly_payout(conn, user_id, now)
    log_user_activity(conn, user_id, "register", {"username": norm_user, "display_name": disp}, now)
    token = _issue_session(conn, user_id, now_ts)
    sync_user_profile_file(conn, user_id, db_path)

    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return {"token": token, "user": serialize_user(conn, row)}


def login_user(
    conn: sqlite3.Connection,
    *,
    username: str,
    password: str,
    db_path: Path | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    now = now_dt or datetime.now()
    norm_user = normalize_username(username)
    row = conn.execute("SELECT * FROM users WHERE username = ?", (norm_user,)).fetchone()
    if not row or not verify_password(password or "", row["password_hash"], row["password_salt"]):
        raise AuthError("Tên đăng nhập hoặc mật khẩu không chính xác")

    user_id = row["id"]
    checkin = process_daily_checkin_and_weekly_payout(conn, user_id, now)
    log_user_activity(conn, user_id, "login", checkin, now)
    token = _issue_session(conn, user_id)
    sync_user_profile_file(conn, user_id, db_path)

    fresh = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return {"token": token, "user": serialize_user(conn, fresh), "checkin": checkin}


def authenticate_bearer_token(
    conn: sqlite3.Connection,
    auth_header: str | None,
    db_path: Path | None = None,
    touch_daily: bool = True,
) -> sqlite3.Row | None:
    if not auth_header:
        return None
    parts = auth_header.strip().split(" ", 1)
    token = parts[1].strip() if len(parts) == 2 and parts[0].lower() == "bearer" else auth_header.strip()
    if not token:
        return None

    now_ts = time.time()
    sess = conn.execute(
        "SELECT user_id, expires_at FROM user_sessions WHERE token_hash = ?",
        (hash_token(token),),
    ).fetchone()
    if not sess or float(sess["expires_at"]) <= now_ts:
        return None

    conn.execute("UPDATE user_sessions SET last_seen_at = ? WHERE token_hash = ?", (now_ts, hash_token(token)))
    user_id = sess["user_id"]
    if touch_daily:
        res = process_daily_checkin_and_weekly_payout(conn, user_id)
        if res["new_daily_mail"] or res["new_weekly_mail"]:
            sync_user_profile_file(conn, user_id, db_path)
    return conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def logout_bearer_token(conn: sqlite3.Connection, auth_header: str | None) -> None:
    if not auth_header:
        return
    parts = auth_header.strip().split(" ", 1)
    token = parts[1].strip() if len(parts) == 2 and parts[0].lower() == "bearer" else auth_header.strip()
    if token:
        conn.execute("DELETE FROM user_sessions WHERE token_hash = ?", (hash_token(token),))


def compute_exam_coin_reward(total_score: float, is_comprehensive: bool = False) -> int:
    """calculate exam coin reward using tiered accuracy rules; review banks earn 0 xu."""
    if is_comprehensive:
        return 0
    s = round(float(total_score), 4)
    if s >= 9.99:
        return 30
    if s >= 9.0:
        return 20
    if s >= 8.0:
        return 10
    if s >= 7.0:
        return 5
    if s >= 6.0:
        return 3
    if s >= 5.0:
        return 1
    return 0


def record_user_exam_completion(
    conn: sqlite3.Connection,
    *,
    user_id: str,
    room_id: str,
    subject: str,
    source_exam_id: str,
    total_score: float,
    elapsed_sec: int,
    questions_answered: int,
    omr_clean: bool,
    is_comprehensive: bool = False,
    db_path: Path | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any] | None:
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        return None

    now = now_dt or datetime.now()
    today_str = now.date().isoformat()
    is_admin = is_admin_username(row["username"])
    prev_total = round(float(row["total_points"]), 2)
    score_val = round(float(total_score), 2)
    new_total = round(prev_total + score_val, 2)
    was_ranked = (not is_admin) and prev_total >= LEADERBOARD_MIN_TOTAL_POINTS
    now_ranked = (not is_admin) and new_total >= LEADERBOARD_MIN_TOTAL_POINTS
    old_tier = compute_effective_rank_tier(int(row["rank_points"]), prev_total, is_admin=is_admin)

    # anti-farm daily cap: only first MAX_COIN_EXAMS_PER_DAY coin-earning exams per day earn rp & coins
    daily_date = row["daily_coin_date"]
    daily_cnt = int(row["daily_coin_exams"]) if daily_date == today_str else 0
    cap_reached = daily_cnt >= MAX_COIN_EXAMS_PER_DAY

    if not cap_reached and (questions_answered >= 1 or total_score > 0):
        coins_earned = compute_exam_coin_reward(total_score, is_comprehensive)
        if coins_earned > 0:
            daily_cnt += 1
        # rp only accrues once user is qualified on leaderboard (>= 100 total points); crossing 100 enters bronze at 0 rp
        if was_ranked:
            base_rp = round(total_score * 10)
            accuracy_bonus = 40 if total_score >= 9.99 else (25 if total_score >= 9.0 else (10 if total_score >= 8.0 else 0))
            mult = 1.5 if is_comprehensive else 1.0
            rp_earned = int(round((base_rp + accuracy_bonus) * mult))
        else:
            rp_earned = 0
    else:
        rp_earned = 0
        coins_earned = 0

    base_rp_stored = int(row["rank_points"]) if (is_admin or was_ranked) else 0
    new_rp = base_rp_stored + rp_earned
    new_coins = int(row["coins"]) + coins_earned
    new_tier = compute_effective_rank_tier(new_rp, new_total, is_admin=is_admin)

    conn.execute(
        """
        UPDATE users
        SET coins = ?,
            rank_points = ?,
            total_points = total_points + ?,
            exams_completed = exams_completed + 1,
            total_study_sec = total_study_sec + ?,
            questions_answered = questions_answered + ?,
            high_score_count = high_score_count + ?,
            perfect_scores = perfect_scores + ?,
            omr_clean_count = omr_clean_count + ?,
            daily_coin_date = ?,
            daily_coin_exams = ?,
            last_active_at = ?
        WHERE id = ?
        """,
        (
            new_coins,
            new_rp,
            round(float(total_score), 2),
            max(0, int(elapsed_sec)),
            max(0, int(questions_answered)),
            1 if total_score >= 8.5 else 0,
            1 if total_score >= 9.99 else 0,
            1 if omr_clean else 0,
            today_str,
            daily_cnt,
            time.time(),
            user_id,
        ),
    )

    log_user_activity(
        conn,
        user_id,
        "submit_exam",
        {
            "room_id": room_id,
            "subject": subject,
            "source_exam_id": source_exam_id,
            "total_score": total_score,
            "elapsed_sec": elapsed_sec,
            "rp_earned": rp_earned,
            "coins_earned": coins_earned,
            "daily_cap_reached": cap_reached,
        },
        now,
    )
    sync_user_profile_file(conn, user_id, db_path)

    return {
        "rp_earned": rp_earned,
        "coins_earned": coins_earned,
        "new_coins": new_coins,
        "new_rank_points": new_rp,
        "old_tier": old_tier,
        "new_tier": new_tier,
        "rank_up": new_tier["id"] != old_tier["id"],
        "daily_cap_reached": cap_reached,
        "daily_coin_exams_used": daily_cnt,
        "daily_coin_exams_max": MAX_COIN_EXAMS_PER_DAY,
    }


def list_mailbox(conn: sqlite3.Connection, user_id: str) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        raise AuthError("Tài khoản không tồn tại")

    msgs = conn.execute(
        "SELECT * FROM mailbox_messages WHERE user_id = ? ORDER BY created_iso DESC, id DESC LIMIT 50",
        (user_id,),
    ).fetchall()
    streak = int(row["current_streak"])
    cycle_pos = ((streak - 1) % len(DAILY_CYCLE_COINS)) + 1 if streak > 0 else 0
    is_unlim = bool(row["is_unlimited_coins"]) if "is_unlimited_coins" in row.keys() else False
    return {
        "coins": int(row["coins"]),
        "is_unlimited_coins": is_unlim,
        "current_streak": streak,
        "longest_streak": int(row["longest_streak"]),
        "flame": compute_flame_stage(streak),
        "cycle_day": cycle_pos,
        "daily_cycle": [
            {"day": idx + 1, "coins": c, "reached": idx + 1 <= cycle_pos}
            for idx, c in enumerate(DAILY_CYCLE_COINS)
        ],
        "messages": [
            {
                "id": m["id"],
                "mail_key": m["mail_key"],
                "category": m["category"],
                "title": m["title"],
                "body": m["body"],
                "coins_reward": int(m["coins_reward"]),
                "streak_day": int(m["streak_day"]),
                "multiplier": int(m["multiplier"]),
                "meta": json_loads(m["meta_json"], {}),
                "is_read": bool(m["is_read"]),
                "claimed": bool(m["claimed"]),
                "claimed_iso": m["claimed_iso"],
                "created_iso": m["created_iso"],
            }
            for m in msgs
        ],
    }


def claim_mailbox_item(
    conn: sqlite3.Connection,
    user_id: str,
    mail_id: str | None = None,
    db_path: Path | None = None,
) -> dict[str, Any]:
    now_iso = datetime.now().isoformat(timespec="seconds")
    if mail_id:
        rows = conn.execute(
            "SELECT id, coins_reward, title, meta_json FROM mailbox_messages WHERE id = ? AND user_id = ? AND claimed = 0",
            (mail_id, user_id),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT id, coins_reward, title, meta_json FROM mailbox_messages WHERE user_id = ? AND claimed = 0",
            (user_id,),
        ).fetchall()

    total_claimed = 0
    claimed_ids: list[str] = []
    grant_unlimited = False
    grant_rank_points = 0
    for r in rows:
        cur = conn.execute(
            "UPDATE mailbox_messages SET claimed = 1, is_read = 1, claimed_iso = ? WHERE id = ? AND user_id = ? AND claimed = 0",
            (now_iso, r["id"], user_id),
        )
        if cur.rowcount > 0:
            total_claimed += int(r["coins_reward"])
            claimed_ids.append(r["id"])
            meta = json_loads(r["meta_json"], {})
            if meta.get("grants_unlimited"):
                grant_unlimited = True
            rp_grant = int(meta.get("grant_rank_points") or 0)
            if rp_grant > grant_rank_points:
                grant_rank_points = rp_grant

    if total_claimed > 0 or grant_unlimited or grant_rank_points > 0:
        if grant_unlimited:
            conn.execute(
                "UPDATE users SET coins = coins + ?, is_unlimited_coins = 1, rank_points = MAX(rank_points, ?), last_active_at = ? WHERE id = ?",
                (total_claimed, grant_rank_points, time.time(), user_id),
            )
        elif grant_rank_points > 0:
            conn.execute(
                "UPDATE users SET coins = coins + ?, rank_points = MAX(rank_points, ?), last_active_at = ? WHERE id = ?",
                (total_claimed, grant_rank_points, time.time(), user_id),
            )
        else:
            conn.execute("UPDATE users SET coins = coins + ?, last_active_at = ? WHERE id = ?", (total_claimed, time.time(), user_id))
        log_user_activity(
            conn,
            user_id,
            "claim_mail",
            {"claimed_ids": claimed_ids, "coins": total_claimed, "unlimited": grant_unlimited, "rank_points_grant": grant_rank_points},
        )
        sync_user_profile_file(conn, user_id, db_path)

    user_row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return {
        "claimed_count": len(claimed_ids),
        "coins_added": total_claimed,
        "coins": int(user_row["coins"]) if user_row else 0,
        "is_unlimited_coins": bool(user_row["is_unlimited_coins"]) if user_row and "is_unlimited_coins" in user_row.keys() else False,
        "user": serialize_user(conn, user_row) if user_row else None,
        "mailbox": list_mailbox(conn, user_id),
    }


def resolve_pack_id(exam_or_pack_id: str) -> str | None:
    if exam_or_pack_id in PACK_UNLOCK_COSTS:
        return exam_or_pack_id
    return EXAM_PACK_MAP.get(exam_or_pack_id)


def get_unlock_cost(exam_or_pack_id: str) -> int:
    pid = resolve_pack_id(exam_or_pack_id)
    return int(PACK_UNLOCK_COSTS.get(pid or "", 0))


def is_exam_unlocked_for_user(conn: sqlite3.Connection, user_id: str | None, exam_or_pack_id: str) -> bool:
    pid = resolve_pack_id(exam_or_pack_id)
    if not pid:
        return True
    if not user_id:
        return False
    check_ids = (
        (pid, QUANG_NINH_EXAM_ID)
        if pid == PACK_QN_T12
        else (pid, *HA_NOI_GROUP_IDS)
        if pid == PACK_HN_T12
        else (pid,)
    )
    placeholders = ",".join("?" for _ in check_ids)
    row = conn.execute(
        f"SELECT 1 FROM user_exam_unlocks WHERE user_id = ? AND exam_id IN ({placeholders})",
        (user_id, *check_ids),
    ).fetchone()
    return row is not None


def unlock_exam_for_user(
    conn: sqlite3.Connection,
    user_id: str,
    exam_or_pack_id: str,
    db_path: Path | None = None,
) -> dict[str, Any]:
    pid = resolve_pack_id(exam_or_pack_id)
    if not pid:
        raise AuthError(f"Đề thi {exam_or_pack_id} không yêu cầu mở khóa bằng Xu")
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        raise AuthError("Vui lòng đăng nhập để mở khóa đề thi")

    cost = int(PACK_UNLOCK_COSTS[pid])
    if pid == PACK_QN_T12:
        label = "gói đề Quảng Ninh (111–114)"
    elif pid == PACK_HN_T12:
        label = "gói đề Hà Nội (115–116)"
    else:
        label = "Bộ đề Ôn tập 178 Câu"
    if is_exam_unlocked_for_user(conn, user_id, pid):
        return {
            "exam_id": pid,
            "already_unlocked": True,
            "coins_spent": 0,
            "user": serialize_user(conn, row),
        }

    is_unlim = bool(row["is_unlimited_coins"]) if "is_unlimited_coins" in row.keys() else False
    if not is_unlim:
        cur = conn.execute(
            "UPDATE users SET coins = coins - ?, last_active_at = ? WHERE id = ? AND coins >= ?",
            (cost, time.time(), user_id, cost),
        )
        if cur.rowcount == 0:
            cur_coins = int(row["coins"])
            raise AuthError(
                f"Không đủ Xu để mở khóa {label} (cần {cost} Xu, hiện có {cur_coins} Xu). "
                "Hãy hoàn thành các đề thi thử khác để kiếm thêm Xu!"
            )

    now_iso = datetime.now().isoformat(timespec="seconds")
    conn.execute(
        "INSERT OR IGNORE INTO user_exam_unlocks (user_id, exam_id, cost_paid, unlocked_iso) VALUES (?, ?, ?, ?)",
        (user_id, pid, 0 if is_unlim else cost, now_iso),
    )
    log_user_activity(conn, user_id, "unlock_exam", {"exam_id": pid, "cost": cost})
    sync_user_profile_file(conn, user_id, db_path)
    fresh = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return {
        "exam_id": pid,
        "already_unlocked": False,
        "coins_spent": 0 if is_unlim else cost,
        "user": serialize_user(conn, fresh),
    }


def compute_transfer_fee(amount: int) -> int:
    """calculate 8% coin transfer fee with minimum 2 xu."""
    amt = max(0, int(amount))
    if amt <= 0:
        return 0
    return max(MIN_TRANSFER_FEE, math.ceil(amt * TRANSFER_FEE_RATE))


def transfer_coins_to_user(
    conn: sqlite3.Connection,
    *,
    sender_id: str,
    recipient_username: str,
    amount: int,
    note: str = "",
    db_path: Path | None = None,
) -> dict[str, Any]:
    amt = int(amount)
    if amt < MIN_TRANSFER_COINS or amt > MAX_TRANSFER_COINS:
        raise AuthError(f"Số Xu chuyển phải từ {MIN_TRANSFER_COINS} đến {MAX_TRANSFER_COINS:,} Xu")

    sender = conn.execute("SELECT * FROM users WHERE id = ?", (sender_id,)).fetchone()
    if not sender:
        raise AuthError("Phiên đăng nhập không hợp lệ")

    target_uname = normalize_username(recipient_username)
    recipient = conn.execute("SELECT * FROM users WHERE username = ?", (target_uname,)).fetchone()
    if not recipient:
        raise AuthError(f"Không tìm thấy người dùng '{target_uname}'")
    if recipient["id"] == sender["id"]:
        raise AuthError("Không thể tự chuyển Xu cho chính mình")

    fee = compute_transfer_fee(amt)
    total_debit = amt + fee
    is_unlim = bool(sender["is_unlimited_coins"]) if "is_unlimited_coins" in sender.keys() else False

    if not is_unlim:
        cur = conn.execute(
            "UPDATE users SET coins = coins - ?, last_active_at = ? WHERE id = ? AND coins >= ?",
            (total_debit, time.time(), sender_id, total_debit),
        )
        if cur.rowcount == 0:
            raise AuthError(
                f"Số dư không đủ (cần {total_debit} Xu gồm {amt} Xu gửi + {fee} Xu phí, hiện có {int(sender['coins'])} Xu)"
            )

    now_iso = datetime.now().isoformat(timespec="seconds")
    tx_id = uuid.uuid4().hex[:16]
    clean_note = (note or "").strip()[:120]

    fee_recipient = conn.execute(
        "SELECT id, username FROM users WHERE username = ?",
        (FEE_RECIPIENT_USERNAME.lower(),),
    ).fetchone()
    fee_rec_id = fee_recipient["id"] if fee_recipient else None

    conn.execute(
        """
        INSERT INTO coin_transfers (id, sender_id, recipient_id, amount, fee, total_debit, fee_recipient_id, note, created_iso)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (tx_id, sender_id, recipient["id"], amt, fee, total_debit, fee_rec_id, clean_note, now_iso),
    )

    # deliver claimable coin transfer to recipient mailbox (not auto-credited until claimed)
    note_line = f" Lời nhắn: \"{clean_note}\"" if clean_note else ""
    conn.execute(
        """
        INSERT INTO mailbox_messages (
            id, user_id, mail_key, category, title, body,
            coins_reward, streak_day, multiplier, meta_json, is_read, claimed, created_iso
        ) VALUES (?, ?, ?, 'transfer_received', ?, ?, ?, 0, 1, ?, 0, 0, ?)
        """,
        (
            uuid.uuid4().hex[:12],
            recipient["id"],
            f"tx_in_{tx_id}",
            f"Nhận +{amt} Xu từ {sender['display_name']}",
            f"Tài khoản @{sender['username']} vừa gửi cho bạn {amt} Xu. Nhấn \"Nhận\" trong Hộp thư để cộng vào ví.{note_line}",
            amt,
            json_dumps({"tx_id": tx_id, "sender": sender["username"], "amount": amt}),
            now_iso,
        ),
    )

    # route transaction fee into admin fee recipient's mailbox as claimable xu
    if fee_rec_id and fee > 0:
        conn.execute(
            """
            INSERT INTO mailbox_messages (
                id, user_id, mail_key, category, title, body,
                coins_reward, streak_day, multiplier, meta_json, is_read, claimed, created_iso
            ) VALUES (?, ?, ?, 'transfer_fee', ?, ?, ?, 0, 1, ?, 0, 0, ?)
            """,
            (
                uuid.uuid4().hex[:12],
                fee_rec_id,
                f"tx_fee_{tx_id}",
                f"Phí chuyển Xu (+{fee} Xu)",
                f"Thu phí 8% từ giao dịch @{sender['username']} → @{recipient['username']} ({amt} Xu).",
                fee,
                json_dumps({"tx_id": tx_id, "sender": sender["username"], "recipient": recipient["username"], "amount": amt, "fee": fee}),
                now_iso,
            ),
        )
        sync_user_profile_file(conn, fee_rec_id, db_path)

    log_user_activity(conn, sender_id, "transfer_coins", {"tx_id": tx_id, "to": recipient["username"], "amount": amt, "fee": fee})
    sync_user_profile_file(conn, sender_id, db_path)
    sync_user_profile_file(conn, recipient["id"], db_path)

    fresh_sender = conn.execute("SELECT * FROM users WHERE id = ?", (sender_id,)).fetchone()
    return {
        "tx_id": tx_id,
        "recipient_username": recipient["username"],
        "recipient_display_name": recipient["display_name"],
        "amount": amt,
        "fee": fee,
        "total_debit": total_debit,
        "user": serialize_user(conn, fresh_sender),
    }


def build_leaderboard(
    conn: sqlite3.Connection,
    *,
    category: str = "rank_points",
    current_user_id: str | None = None,
    now_dt: datetime | None = None,
) -> dict[str, Any]:
    now = now_dt or datetime.now()
    valid_cats = {c["id"] for c in LEADERBOARD_CATEGORIES}
    cat = category if category in valid_cats else "rank_points"

    season = get_or_create_weekly_season(conn, iso_week_key(now), now)
    secs_left, next_payout_iso = seconds_until_week_end(now)

    real_rows = conn.execute("SELECT * FROM users").fetchall()
    entries: list[dict[str, Any]] = []
    cur_user_row: sqlite3.Row | None = None

    for r in real_rows:
        if r["id"] == current_user_id:
            cur_user_row = r
        # hide admin account and exclude users under 100 total points from public leaderboard
        if is_admin_username(r["username"]):
            continue
        total_pts = round(float(r["total_points"]), 2)
        if total_pts < LEADERBOARD_MIN_TOTAL_POINTS:
            continue

        exams = int(r["exams_completed"])
        avg_sc = round(total_pts / exams, 2) if exams > 0 else 0.0
        study_min = round(int(r["total_study_sec"]) / 60.0, 1)
        prof = json_loads(r["profile_json"], {})
        entries.append(
            {
                "id": r["id"],
                "display_name": r["display_name"],
                "class_name": str(prof.get("class_name", "") or ""),
                "is_current_user": r["id"] == current_user_id,
                "is_real_user": True,
                "rank_points": int(r["rank_points"]),
                "rank_tier": compute_rank_tier(int(r["rank_points"])),
                "total_points": total_pts,
                "exams_completed": exams,
                "study_minutes": study_min,
                "avg_score": avg_sc,
                "current_streak": int(r["current_streak"]),
                "flame": compute_flame_stage(int(r["current_streak"])),
                "high_score_count": int(r["high_score_count"]),
                "perfect_scores": int(r["perfect_scores"]),
                "coins": int(r["coins"]),
            }
        )

    def _sort_key(item: dict[str, Any]) -> tuple[Any, ...]:
        primary = item.get(cat, 0)
        # for avg_score, break ties by exams_completed and penalize 0-exam entries
        if cat == "avg_score" and item["exams_completed"] == 0:
            primary = -1
        return (-float(primary), -int(item["rank_points"]), -float(item["total_points"]), item["display_name"])

    entries.sort(key=_sort_key)

    current_user_rank: int | None = None
    current_user_entry: dict[str, Any] | None = None
    for idx, item in enumerate(entries, start=1):
        item["position"] = idx
        base_pay = _base_payout_for_rank(idx)
        item["projected_weekly_coins"] = base_pay * int(season["multiplier"]) + int(item["rank_tier"]["stipend"])
        item["metric_value"] = item.get(cat, 0)
        if item["is_current_user"]:
            current_user_rank = idx
            current_user_entry = item

    cur_is_admin = bool(cur_user_row and is_admin_username(cur_user_row["username"]))
    cur_total_pts = round(float(cur_user_row["total_points"]), 2) if cur_user_row else 0.0
    cur_qualified = (not cur_is_admin) and cur_total_pts >= LEADERBOARD_MIN_TOTAL_POINTS
    cur_points_needed = 0.0 if (cur_is_admin or cur_qualified) else round(LEADERBOARD_MIN_TOTAL_POINTS - cur_total_pts, 2)

    return {
        "category": cat,
        "categories": LEADERBOARD_CATEGORIES,
        "min_total_points": LEADERBOARD_MIN_TOTAL_POINTS,
        "season": {
            "week_key": season["week_key"],
            "multiplier": int(season["multiplier"]),
            "multiplier_label": season["multiplier_label"],
            "seconds_until_payout": secs_left,
            "next_payout_iso": next_payout_iso,
        },
        "rank_tiers": RANK_TIERS,
        "weekly_payout_table": [
            {"from_rank": lo, "to_rank": hi if hi < 999 else None, "base_coins": base, "boosted_coins": base * int(season["multiplier"])}
            for lo, hi, base in WEEKLY_BASE_PAYOUTS
        ],
        "entries": entries,
        "total_real_users": len(entries),
        "updated_iso": now.isoformat(timespec="seconds"),
        "current_user_rank": current_user_rank,
        "current_user_entry": current_user_entry,
        "current_user_qualified": cur_qualified,
        "current_user_total_points": cur_total_pts,
        "current_user_points_needed": cur_points_needed,
        "current_user_is_hidden_admin": cur_is_admin,
    }


def change_user_password(
    conn: sqlite3.Connection,
    *,
    user_id: str,
    current_password: str,
    new_password: str,
    db_path: Path | None = None,
) -> None:
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        raise AuthError("Tài khoản không tồn tại")
    if not verify_password(current_password or "", row["password_hash"], row["password_salt"]):
        raise AuthError("Mật khẩu hiện tại không chính xác")
    valid_new = validate_password(new_password)
    if valid_new == current_password:
        raise AuthError("Mật khẩu mới phải khác mật khẩu hiện tại")
    pw_hash, pw_salt = hash_password(valid_new)
    conn.execute(
        "UPDATE users SET password_hash = ?, password_salt = ?, last_active_at = ? WHERE id = ?",
        (pw_hash, pw_salt, time.time(), user_id),
    )
    log_user_activity(conn, user_id, "change_password", {})
    sync_user_profile_file(conn, user_id, db_path)


def get_detailed_user_profile(
    conn: sqlite3.Connection,
    user_id: str,
) -> dict[str, Any]:
    row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        raise AuthError("Tài khoản không tồn tại")

    base_user = serialize_user(conn, row)
    board = build_leaderboard(conn, category="rank_points", current_user_id=user_id)

    # aggregate per-subject and per-part stats from completed exam rooms
    room_rows = conn.execute(
        """
        SELECT r.id, r.subject, r.mode, r.source_exam_id, r.exam_title, r.created_iso,
               r.total_candidates, c.score_p1, c.score_p2, c.score_p3, c.total_score, c.rank
        FROM rooms r
        JOIN candidates c ON c.room_id = r.id AND c.is_user = 1
        WHERE r.user_id = ? AND r.status = 'completed' AND c.total_score IS NOT NULL
        ORDER BY r.started_at DESC
        """,
        (user_id,),
    ).fetchall()

    scores = [float(r["total_score"]) for r in room_rows]
    best_score = round(max(scores), 2) if scores else 0.0
    worst_score = round(min(scores), 2) if scores else 0.0
    p1_avg = round(sum(float(r["score_p1"] or 0.0) for r in room_rows) / len(room_rows), 2) if room_rows else 0.0
    p2_avg = round(sum(float(r["score_p2"] or 0.0) for r in room_rows) / len(room_rows), 2) if room_rows else 0.0
    p3_avg = round(sum(float(r["score_p3"] or 0.0) for r in room_rows) / len(room_rows), 2) if room_rows else 0.0

    by_subject: dict[str, dict[str, Any]] = {}
    for subj in ("T12", "VL12"):
        sub_scores = [float(r["total_score"]) for r in room_rows if r["subject"] == subj]
        by_subject[subj] = {
            "attempts": len(sub_scores),
            "avg_score": round(sum(sub_scores) / len(sub_scores), 2) if sub_scores else 0.0,
            "best_score": round(max(sub_scores), 2) if sub_scores else 0.0,
            "total_points": round(sum(sub_scores), 2),
        }

    # economy aggregates
    mail_earned = int(
        conn.execute(
            "SELECT COALESCE(SUM(coins_reward), 0) AS s FROM mailbox_messages WHERE user_id = ? AND claimed = 1",
            (user_id,),
        ).fetchone()["s"]
    )
    unlock_rows = conn.execute(
        "SELECT exam_id, cost_paid, unlocked_iso FROM user_exam_unlocks WHERE user_id = ? ORDER BY id DESC",
        (user_id,),
    ).fetchall()
    coins_spent_unlocks = sum(int(u["cost_paid"]) for u in unlock_rows)
    tx_sent_row = conn.execute(
        "SELECT COUNT(*) AS cnt, COALESCE(SUM(amount), 0) AS amt, COALESCE(SUM(fee), 0) AS fee FROM coin_transfers WHERE sender_id = ?",
        (user_id,),
    ).fetchone()
    tx_recv_row = conn.execute(
        "SELECT COUNT(*) AS cnt, COALESCE(SUM(amount), 0) AS amt FROM coin_transfers WHERE recipient_id = ?",
        (user_id,),
    ).fetchone()

    pack_labels = {
        PACK_QN_T12: "Gói đề Sở GD&ĐT Quảng Ninh (111–114)",
        QUANG_NINH_EXAM_ID: "Gói đề Sở GD&ĐT Quảng Ninh (111–114)",
        PACK_HN_T12: "Gói đề Sở GD&ĐT Hà Nội (115–116)",
        HA_NOI_EXAM_ID: "Gói đề Sở GD&ĐT Hà Nội (115–116)",
        REVIEW_VL12_EXAM_ID: "Bộ đề Ôn tập 178 Câu Vật lý 12",
    }
    unlocked_packs = [
        {
            "id": u["exam_id"],
            "title": pack_labels.get(u["exam_id"], u["exam_id"]),
            "cost_paid": int(u["cost_paid"]),
            "unlocked_iso": u["unlocked_iso"],
        }
        for u in unlock_rows
    ]

    act_rows = conn.execute(
        "SELECT event_type, detail_json, created_iso FROM user_activity_log WHERE user_id = ? ORDER BY id DESC LIMIT 15",
        (user_id,),
    ).fetchall()

    exams_cnt = int(row["exams_completed"])
    total_sec = int(row["total_study_sec"])
    avg_sec = round(total_sec / exams_cnt) if exams_cnt > 0 else 0

    return {
        "user": base_user,
        "leaderboard_status": {
            "qualified": board["current_user_qualified"],
            "is_hidden_admin": board["current_user_is_hidden_admin"],
            "current_rank": board["current_user_rank"],
            "total_ranked_players": board["total_real_users"],
            "min_total_points": LEADERBOARD_MIN_TOTAL_POINTS,
            "points_needed": board["current_user_points_needed"],
        },
        "academics": {
            "exams_completed": exams_cnt,
            "total_points": base_user["total_points"],
            "avg_score": base_user["avg_score"],
            "best_score": best_score,
            "worst_score": worst_score,
            "high_score_count": base_user["high_score_count"],
            "perfect_scores": base_user["perfect_scores"],
            "questions_answered": base_user["questions_answered"],
            "total_study_sec": total_sec,
            "avg_study_sec_per_exam": avg_sec,
            "by_subject": by_subject,
            "part_averages": {"p1": p1_avg, "p2": p2_avg, "p3": p3_avg},
        },
        "economy": {
            "coins": base_user["coins"],
            "mail_coins_claimed": mail_earned,
            "coins_spent_unlocks": coins_spent_unlocks,
            "coins_sent": int(tx_sent_row["amt"]),
            "fees_paid": int(tx_sent_row["fee"]),
            "transfers_sent_count": int(tx_sent_row["cnt"]),
            "coins_received": int(tx_recv_row["amt"]),
            "transfers_received_count": int(tx_recv_row["cnt"]),
            "daily_coin_exams_used": base_user["daily_coin_exams_used"],
            "daily_coin_exams_max": base_user["daily_coin_exams_max"],
        },
        "unlocked_packs": unlocked_packs,
        "recent_exams": [
            {
                "room_id": r["id"],
                "subject": r["subject"],
                "source_exam_id": r["source_exam_id"],
                "exam_title": r["exam_title"],
                "total_score": round(float(r["total_score"]), 2),
                "score_p1": round(float(r["score_p1"] or 0.0), 2),
                "score_p2": round(float(r["score_p2"] or 0.0), 2),
                "score_p3": round(float(r["score_p3"] or 0.0), 2),
                "rank": int(r["rank"] or 1),
                "total_candidates": int(r["total_candidates"] or 1),
                "created_iso": r["created_iso"],
            }
            for r in room_rows[:10]
        ],
        "recent_activity": [
            {
                "event_type": a["event_type"],
                "detail": json_loads(a["detail_json"], {}),
                "created_iso": a["created_iso"],
            }
            for a in act_rows
        ],
    }
