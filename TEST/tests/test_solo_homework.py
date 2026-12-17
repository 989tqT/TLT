"""pytest suite for TEST solo homework unlock, crypto sealing, unlimited/timed clocks, grading, and TUTOR_HUB report intake."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

TEST_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = TEST_DIR.parent
TUTOR_SCRIPTS = WORKSPACE_ROOT / "TUTOR_HUB" / "scripts"
if str(TEST_DIR) not in sys.path:
    sys.path.insert(0, str(TEST_DIR))
if str(TUTOR_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(TUTOR_SCRIPTS))

from analyze_test_reports import analyze_reports  # noqa: E402
from backend.db import connect_db  # noqa: E402
from backend.homework_intake import clear_ephemeral_keys  # noqa: E402
from backend.main import app, configure_runtime  # noqa: E402
from mint_homework_package import mint_homework_package  # noqa: E402


def _make_hw_spec(hw_id: str, time_limit_minutes: int) -> dict:
    return {
        "hw_id": hw_id,
        "subject": "T12",
        "title": f"Solo Homework {hw_id}",
        "mode": "luyện tập",
        "ma_de": "905",
        "time_limit_minutes": time_limit_minutes,
        "topics": {"C1.1": "Đơn điệu", "C2.2": "Oxyz"},
        "scoring": {
            "part1_count": 1,
            "part1_points_each": 3.0,
            "part2_count": 1,
            "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
            "part3_count": 1,
            "part3_points_each": 6.0,
        },
        "part1": [
            {
                "id": f"{hw_id}_P1_1",
                "topic": "C1.1",
                "level": "NB",
                "stem": "Hàm $y = 2x + 1$ đồng biến trên?",
                "options": [
                    {"label": "A", "text": "$\\mathbb{R}$"},
                    {"label": "B", "text": "$(0;1)$"},
                    {"label": "C", "text": "$(-1;0)$"},
                    {"label": "D", "text": "$(1;2)$"},
                ],
                "answer": "A",
                "explanation": "Hệ số góc $2 > 0$.",
            }
        ],
        "part2": [
            {
                "id": f"{hw_id}_P2_1",
                "topic": "C2.2",
                "stem": "Cho $A(0; 3; 4)$.",
                "subitems": [
                    {"label": "a", "text": "$OA = 5$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "b", "text": "Hoành độ bằng $0$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "c", "text": "Tung độ bằng $4$.", "answer": "S", "topic": "C2.2", "level": "NB"},
                    {"label": "d", "text": "$A \\in (Oyz)$.", "answer": "Đ", "topic": "C2.2", "level": "TH"},
                ],
                "explanation": "Kiểm tra trực tiếp tọa độ $A(0;3;4)$.",
            }
        ],
        "part3": [
            {
                "id": f"{hw_id}_P3_1",
                "topic": "C2.2",
                "level": "TH",
                "stem": "Tính $OA$ với $A(0; 3; 4)$.",
                "answer": "5",
                "explanation": "$OA = 5$.",
            }
        ],
    }


def test_solo_homework_unlock_unlimited_grading_and_tutor_review(tmp_path: Path) -> None:
    db_path = tmp_path / "solo.db"
    rep_root = tmp_path / "reports"
    batches_dir = tmp_path / "batches"
    configure_runtime(db_path=db_path, reports_root=rep_root, homework_batches_dir=batches_dir)
    clear_ephemeral_keys()

    minted = mint_homework_package(
        _make_hw_spec("HW-SOLO-UNLIM", time_limit_minutes=0),
        batches_dir=batches_dir,
        batch_date="20261217",
        expires_hours=24.0,
        compile_pdf=False,
    )
    code = minted["access_code"]

    # place a test svg figure in figures/ to verify asset endpoint + traversal guard
    fig_svg = Path(minted["pkg_dir"]) / "figures" / "demo.svg"
    fig_svg.write_text("<svg xmlns='http://www.w3.org/2000/svg'></svg>", encoding="utf-8")

    client = TestClient(app)

    # wrong code -> 403
    r_bad = client.post("/api/homework/unlock", json={"access_code": "invalid-code-xxxxxxxxxxxx"})
    assert r_bad.status_code == 403

    # valid unlock -> solo room with 0 bots and unlimited timer
    r_ok = client.post(
        "/api/homework/unlock",
        json={"access_code": code, "full_name": "Nguyễn An", "class_name": "12A1"},
    )
    assert r_ok.status_code == 200
    sess = r_ok.json()
    room_id = sess["room"]["id"]
    assert sess["room"]["is_solo"] is True
    assert sess["room"]["is_unlimited"] is True
    assert sess["room"]["total_candidates"] == 1
    assert sess["room"]["homework_id"] == "HW-SOLO-UNLIM"

    # verify active sqlite db does NOT store plaintext answers
    with connect_db(db_path) as conn:
        vrow = conn.execute("SELECT answer_key_json FROM exam_variants WHERE room_id = ?", (room_id,)).fetchone()
        assert json.loads(vrow["answer_key_json"]) == {"sealed": True, "hw_id": "HW-SOLO-UNLIM"}
        c_cnt = conn.execute("SELECT COUNT(*) AS cnt FROM candidates WHERE room_id = ?", (room_id,)).fetchone()["cnt"]
        assert c_cnt == 1

    # live state check must NOT auto-submit unlimited room even though remaining_sec == 0
    r_state = client.get(f"/api/rooms/{room_id}/state")
    assert r_state.status_code == 200
    st = r_state.json()
    assert st["status"] == "active"
    assert st["is_unlimited"] is True
    assert st["remaining_sec"] == 0

    # asset endpoint works and blocks traversal
    r_svg = client.get("/api/homework-assets/HW-SOLO-UNLIM/demo.svg")
    assert r_svg.status_code == 200
    r_trav = client.get("/api/homework-assets/HW-SOLO-UNLIM/../answer_key_sealed.enc")
    assert r_trav.status_code == 404

    # submit with perfect answers -> decrypts and grades 10.00
    sbd = sess["candidate"]["sbd"]
    ma_de = sess["candidate"]["ma_de"]
    r_sub = client.post(
        f"/api/rooms/{room_id}/submit",
        json={
            "answers": {
                "part1": {"1": ["A"]},
                "part2": {"1": {"a": "Đ", "b": "Đ", "c": "S", "d": "Đ"}},
                "part3": {"1": "5"},
            },
            "omr_sbd_filled": sbd,
            "omr_made_filled": ma_de,
            "omr_meta": {"full_name": "Nguyễn An", "class_name": "12A1"},
        },
    )
    assert r_sub.status_code == 200
    res = r_sub.json()
    assert res["user"]["total_score"] == pytest.approx(10.0)
    assert res["room"]["is_solo"] is True
    assert Path(res["reports"]["user_snapshot_pdf_path"]).exists()
    assert Path(res["reports"]["solo_report_pdf_path"]).exists()
    assert Path(res["reports"]["solo_report_json_path"]).exists()

    # verify TUTOR_HUB analyze_test_reports ingests solo report cleanly
    prof_dir = tmp_path / "profile"
    rev_dir = tmp_path / "reviews"
    analyzed = analyze_reports(reports_dir=rep_root, profile_dir=prof_dir, reviews_dir=rev_dir, workspace_root=WORKSPACE_ROOT)
    assert analyzed["reports_analyzed"] == 1
    assert len(analyzed["reviews_written"]) == 1
    assert "HW-SOLO-UNLIM" in Path(analyzed["reviews_written"][0]).read_text(encoding="utf-8")


def test_solo_homework_timed_mode_and_expired_rejection(tmp_path: Path) -> None:
    db_path = tmp_path / "timed.db"
    rep_root = tmp_path / "reports"
    batches_dir = tmp_path / "batches"
    configure_runtime(db_path=db_path, reports_root=rep_root, homework_batches_dir=batches_dir)
    clear_ephemeral_keys()

    # timed 30-minute homework
    timed = mint_homework_package(
        _make_hw_spec("HW-TIMED-30", time_limit_minutes=30),
        batches_dir=batches_dir,
        batch_date="20261217",
        expires_hours=24.0,
        compile_pdf=False,
    )
    # expired homework
    past_iso = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat(timespec="seconds")
    expired = mint_homework_package(
        _make_hw_spec("HW-EXPIRED-1", time_limit_minutes=20),
        batches_dir=batches_dir,
        batch_date="20261217",
        expires_at_override=past_iso,
        compile_pdf=False,
    )

    client = TestClient(app)

    r_exp = client.post("/api/homework/unlock", json={"access_code": expired["access_code"]})
    assert r_exp.status_code == 410

    r_timed = client.post("/api/homework/unlock", json={"access_code": timed["access_code"]})
    assert r_timed.status_code == 200
    sess = r_timed.json()
    assert sess["room"]["is_solo"] is True
    assert sess["room"]["is_unlimited"] is False
    assert sess["room"]["duration_sec"] == 1800
    assert 1700 <= sess["room"]["remaining_sec"] <= 1800
