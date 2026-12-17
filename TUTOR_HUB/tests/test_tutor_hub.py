"""pytest verification suite for TUTOR_HUB crypto vault, catalog sync, homework minter, and report analyzer."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

HUB_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = HUB_DIR / "scripts"
WORKSPACE_ROOT = HUB_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from analyze_test_reports import analyze_reports  # noqa: E402
from crypto_vault import (  # noqa: E402
    HomeworkAuthError,
    HomeworkExpiredError,
    generate_access_code,
    seal_answer_key,
    verify_and_unseal,
    verify_code_matches_manifest,
)
from mint_homework_package import mint_homework_package  # noqa: E402
from sync_12a1_catalog import sync_catalog  # noqa: E402


def _mini_spec(hw_id: str = "HW-TEST-01", time_limit_minutes: int = 0) -> dict:
    return {
        "hw_id": hw_id,
        "subject": "T12",
        "title": "Đề Kiểm Định Mã Hóa & Chấm Solo",
        "mode": "kiểm định",
        "ma_de": "901",
        "time_limit_minutes": time_limit_minutes,
        "topics": {"C1.1": "Đơn điệu", "C2.2": "Oxyz"},
        "scoring": {
            "part1_count": 1,
            "part1_points_each": 4.0,
            "part2_count": 1,
            "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
            "part3_count": 1,
            "part3_points_each": 5.0,
        },
        "part1": [
            {
                "id": f"{hw_id}_P1_1",
                "topic": "C1.1",
                "level": "NB",
                "stem": "Hàm số $y = x^2$ đồng biến trên khoảng nào?",
                "options": [
                    {"label": "A", "text": "$(0; +\\infty)$"},
                    {"label": "B", "text": "$(-\\infty; 0)$"},
                    {"label": "C", "text": "$(-1; 1)$"},
                    {"label": "D", "text": "$\\mathbb{R}$"},
                ],
                "answer": "A",
                "explanation": "$y' = 2x > 0 \\Leftrightarrow x > 0$.",
            }
        ],
        "part2": [
            {
                "id": f"{hw_id}_P2_1",
                "topic": "C2.2",
                "stem": "Cho $A(3; 0; 4)$ trong $Oxyz$.",
                "subitems": [
                    {"label": "a", "text": "$OA = 5$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "b", "text": "Hoành độ $A$ là $3$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "c", "text": "Tung độ $A$ là $4$.", "answer": "S", "topic": "C2.2", "level": "NB"},
                    {"label": "d", "text": "$A \\in (Oxz)$.", "answer": "Đ", "topic": "C2.2", "level": "TH"},
                ],
                "explanation": "Tính trực tiếp tọa độ điểm $A(3; 0; 4)$.",
            }
        ],
        "part3": [
            {
                "id": f"{hw_id}_P3_1",
                "topic": "C2.2",
                "level": "TH",
                "stem": "Tính độ dài $OA$ với $A(3; 0; 4)$.",
                "answer": "5",
                "explanation": "$OA = \\sqrt{3^2 + 4^2} = 5$.",
            }
        ],
    }


def test_csprng_and_aes_gcm_hmac_roundtrip_and_tamper_resistance() -> None:
    c1 = generate_access_code()
    c2 = generate_access_code()
    assert c1 != c2
    assert len(c1) >= 40  # 256-bit urlsafe token

    secret_key = {"part1": {"1": {"answer": "A", "explanation": "SECRET_EXPLANATION_TOKEN"}}}
    exp = (datetime.now(timezone.utc) + timedelta(hours=2)).isoformat(timespec="seconds")
    code, ct, manifest = seal_answer_key(
        hw_id="HW-CRYPTO-1",
        subject="T12",
        title="Crypto Test",
        mode="test",
        time_limit_minutes=45,
        answer_key=secret_key,
        expires_at=exp,
    )

    # verify manifest never leaks plaintext code or secret answer
    raw_man = json.dumps(manifest)
    assert code not in raw_man
    assert "SECRET_EXPLANATION_TOKEN" not in raw_man
    assert verify_code_matches_manifest(code, manifest)
    assert not verify_code_matches_manifest(code + "x", manifest)

    # valid unlock decrypts exact payload
    unsealed, _ = verify_and_unseal(access_code=code, manifest=manifest, ciphertext=ct)
    assert unsealed == secret_key

    # wrong code rejected
    with pytest.raises(HomeworkAuthError):
        verify_and_unseal(access_code="wrong-code-value-000000", manifest=manifest, ciphertext=ct)

    # ciphertext bit-flip rejected by hmac/gcm
    bad_ct = bytes([ct[0] ^ 0xFF]) + ct[1:]
    with pytest.raises(HomeworkAuthError):
        verify_and_unseal(access_code=code, manifest=manifest, ciphertext=bad_ct)

    # manifest metadata tampering (extending time limit or expiry) rejected by aad/hmac
    tampered_manifest = dict(manifest, time_limit_minutes=999)
    with pytest.raises(HomeworkAuthError):
        verify_and_unseal(access_code=code, manifest=tampered_manifest, ciphertext=ct)

    # expired code rejected
    past_now = datetime.now(timezone.utc) + timedelta(hours=5)
    with pytest.raises(HomeworkExpiredError):
        verify_and_unseal(access_code=code, manifest=manifest, ciphertext=ct, now_utc=past_now)


def test_mint_package_zero_plaintext_leak_and_typst_pdf(tmp_path: Path) -> None:
    spec = _mini_spec("HW-MINT-PDF", time_limit_minutes=0)
    res = mint_homework_package(
        spec,
        batches_dir=tmp_path,
        batch_date="20261217",
        expires_hours=24.0,
        compile_pdf=True,
    )
    pkg = Path(res["pkg_dir"])
    assert (pkg / "exam_source.md").exists()
    assert (pkg / "exam_printable.pdf").exists()
    assert (pkg / "exam_printable.pdf").stat().st_size > 2000
    assert (pkg / "answer_key_sealed.enc").exists()
    assert (pkg / "access_manifest.json").exists()

    # zero plaintext code or answers in any readable file
    for fname in ("exam_source.md", "homework_spec.json", "access_manifest.json"):
        txt = (pkg / fname).read_text(encoding="utf-8")
        assert res["access_code"] not in txt
        assert '"answer"' not in txt


def test_sync_catalog_readonly_ground_truth(tmp_path: Path) -> None:
    out = sync_catalog(workspace_root=WORKSPACE_ROOT, sync_dir=tmp_path)
    assert out["t12_exams"] >= 10
    assert out["vl12_exams"] >= 15
    assert (tmp_path / "T12_INDEX.json").exists()
    assert (tmp_path / "VL12_INDEX.json").exists()
    state = json.loads((tmp_path / "SYNC_STATE.json").read_text(encoding="utf-8"))
    assert state["ground_truth_policy"] == "READ_ONLY"


def test_analyze_reports_updates_mastery_and_review(tmp_path: Path) -> None:
    rep_dir = tmp_path / "reports"
    solo_dir = rep_dir / "solo_homework" / "20261217"
    solo_dir.mkdir(parents=True)
    sample_report = {
        "room_id": "hw_test_001",
        "generated_at": "2026-12-17T21:55:00",
        "subject": "T12",
        "source_exam_id": "HW-TEST-01",
        "homework_id": "HW-TEST-01",
        "is_solo": True,
        "elapsed_sec": 312,
        "ma_de": "901",
        "score_p1": 4.0,
        "score_p2": 0.5,
        "score_p3": 0.0,
        "total_score": 4.5,
        "omr_warnings": [],
        "topic_accuracy": {
            "C1.1": {"code": "C1.1", "name": "Đơn điệu", "correct": 1, "total": 1, "accuracy": 100.0},
            "C2.2": {"code": "C2.2", "name": "Oxyz", "correct": 3, "total": 5, "accuracy": 60.0},
        },
        "details": {
            "part1": {"1": {"is_correct": True, "topic": "C1.1", "selected": ["A"], "correct": "A", "explanation": "ok"}},
            "part2": {
                "1": {
                    "correct_count": 3,
                    "topic": "C2.2",
                    "explanation": "Nhầm tung độ.",
                    "subitems": {
                        "a": {"selected": "Đ", "correct": "Đ"},
                        "b": {"selected": "Đ", "correct": "Đ"},
                        "c": {"selected": "Đ", "correct": "S"},
                        "d": {"selected": "Đ", "correct": "Đ"},
                    },
                }
            },
            "part3": {"1": {"is_correct": False, "topic": "C2.2", "input": "7", "correct": "5", "explanation": "Pythagore 3-4-5."}},
        },
    }
    (solo_dir / "HW-TEST-01_215500_991001.json").write_text(json.dumps(sample_report, ensure_ascii=False), encoding="utf-8")

    prof_dir = tmp_path / "profile"
    rev_dir = tmp_path / "reviews"
    summary = analyze_reports(reports_dir=rep_dir, profile_dir=prof_dir, reviews_dir=rev_dir, workspace_root=WORKSPACE_ROOT)
    assert summary["reports_analyzed"] == 1
    assert summary["priority_weak_count"] == 1
    assert len(summary["reviews_written"]) == 1

    matrix = json.loads((prof_dir / "MASTERY_MATRIX.json").read_text(encoding="utf-8"))
    assert matrix["subjects"]["T12"]["C2.2"]["accuracy"] == 60.0
    assert matrix["subjects"]["T12"]["C2.2"]["mastery_tier"] == "developing"
    review_txt = Path(summary["reviews_written"][0]).read_text(encoding="utf-8")
    assert "HW-TEST-01" in review_txt
    assert "P.III C1" in review_txt
