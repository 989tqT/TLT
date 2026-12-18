from __future__ import annotations

import json
import random
from datetime import datetime
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from backend.exam_loader import ExamRepository
from backend.exam_shuffler import generate_room_variants, shuffle_exam_variant
from backend.grader import (
    grade_candidate_submission,
    grade_room_by_sbd,
    normalize_part3_value,
    parse_part3_columns,
)
from backend.main import app, configure_runtime
from backend.pdf_exporter import export_room_and_user_reports
from backend.room_simulator import build_room_roster


@pytest.fixture(scope="module")
def repo() -> ExamRepository:
    return ExamRepository()


def test_loader_parses_all_t12_and_vl12_exams(repo: ExamRepository) -> None:
    catalog = repo.list_catalog()
    assert catalog["system_name"] == "Trạm Luyện Thi"
    assert catalog["school_year"] == "2026–2027"
    assert any(ep["id"] == "CHK1" and ep["label"] == "Cuối học kì 1" for ep in catalog["exam_periods"])
    assert "T12" in catalog["subjects"]
    assert "VL12" in catalog["subjects"]
    assert len(repo.by_subject["T12"]) == 16
    assert len(repo.by_subject["VL12"]) == 15
    assert len(repo.comprehensive_by_subject["VL12"]) == 1

    for exam in repo.by_subject["T12"]:
        assert Path(exam["source_pdf_path"]).exists()
        assert "GDPT 2018" not in exam["full_title"] and "KNTT" not in exam["full_title"]
        assert "GDPT 2018" not in exam["preamble"] and "KNTT" not in exam["preamble"]
        assert len(exam["part1"]) == 12
        assert len(exam["part2"]) == 4
        assert len(exam["part3"]) == 6
        for q in exam["part1"]:
            assert q["answer"] in {"A", "B", "C", "D"}
            assert "<!-- META" not in q["stem"]
            assert "KNTT" not in q["stem"] and "Kết nối tri thức" not in q["stem"]
        for q in exam["part2"]:
            assert len(q["subitems"]) == 4
            assert all(s["answer"] in {"Đ", "S"} for s in q["subitems"])
        for q in exam["part3"]:
            assert 1 <= len(q["answer"]) <= 4

    for exam in repo.by_subject["VL12"]:
        assert Path(exam["source_pdf_path"]).exists()
        assert "GDPT 2018" not in exam["full_title"] and "KNTT" not in exam["full_title"]
        assert len(exam["part1"]) == 18
        assert len(exam["part2"]) == 4
        assert len(exam["part3"]) == 6
        for q in exam["part1"]:
            assert q["answer"] in {"A", "B", "C", "D"}
            assert "<!-- META" not in q["stem"]
        for q in exam["part2"]:
            assert len(q["subitems"]) == 4
            assert all(s["answer"] in {"Đ", "S"} for s in q["subitems"])
        for q in exam["part3"]:
            assert 1 <= len(q["answer"]) <= 4


def test_matrix_composite_preserves_counts(repo: ExamRepository) -> None:
    rng = random.Random(42)
    t12_comp = repo.build_matrix_composite("T12", rng=rng)
    vl12_comp = repo.build_matrix_composite("VL12", rng=rng)
    assert len(t12_comp["part1"]) == 12 and len(t12_comp["part2"]) == 4 and len(t12_comp["part3"]) == 6
    assert len(vl12_comp["part1"]) == 18 and len(vl12_comp["part2"]) == 4 and len(vl12_comp["part3"]) == 6


def test_shuffler_preserves_exact_answers_and_hides_keys(repo: ExamRepository) -> None:
    base = repo.get_exam("T12_101")
    orig_p1_by_id = {q["id"]: q for q in base["part1"]}
    orig_p2_by_id = {q["id"]: q for q in base["part2"]}
    orig_p3_by_id = {q["id"]: q for q in base["part3"]}

    variants = generate_room_variants(base, variant_count=6, rng=random.Random(123))
    codes = [c for c, _, _ in variants]
    assert len(set(codes)) == 6
    assert all(len(c) == 3 and c.isdigit() and 101 <= int(c) <= 999 for c in codes)

    for _code, payload, key in variants:
        # public payload must never expose answer keys
        for q in payload["part1"]:
            assert "answer" not in q
            orig_q = orig_p1_by_id[q["id"]]
            orig_correct_text = next(o["text"] for o in orig_q["options"] if o["label"] == orig_q["answer"])
            mapped_ans = key["part1"][str(q["number"])]["answer"]
            shuffled_correct_text = next(o["text"] for o in q["options"] if o["label"] == mapped_ans)
            assert shuffled_correct_text == orig_correct_text

        for q in payload["part2"]:
            orig_q = orig_p2_by_id[q["id"]]
            orig_by_text = {s["text"]: s["answer"] for s in orig_q["subitems"]}
            for sub in q["subitems"]:
                assert "answer" not in sub
                mapped_sub_ans = key["part2"][str(q["number"])]["subitems"][sub["label"]]["answer"]
                assert mapped_sub_ans == orig_by_text[sub["text"]]

        for q in payload["part3"]:
            assert "answer" not in q
            assert key["part3"][str(q["number"])]["answer"] == orig_p3_by_id[q["id"]]["answer"]


@pytest.mark.parametrize(
    "raw,expected,should_warn",
    [
        ("-1,5", "-1,5", False),
        ("0,25", "0,25", False),
        ("-8", "-8", False),
        ("2.25", "2,25", False),
        ("1250", "1250", False),
        ("1-5", "1-5", True),
        (",25", ",25", True),
        ("-,5", "-,5", True),
        ("12,34", "12,34", True),
        ("1,2,", "1,2,", True),
    ],
)
def test_part3_parser_and_omr_rules(raw: str, expected: str, should_warn: bool) -> None:
    norm, warns = normalize_part3_value(raw)
    assert norm == expected
    assert (len(warns) > 0) == should_warn


def test_part3_column_gap_detection() -> None:
    norm, warns = parse_part3_columns(["1", None, "5", None])
    assert norm == "15"
    assert any("bỏ trống cột" in w for w in warns)


def test_grading_scoring_rules_t12_and_vl12(repo: ExamRepository) -> None:
    # test exact progressive part2 (0, 0.1, 0.25, 0.5, 1.0) + part1 + part3 weights
    base_t12 = repo.get_exam("T12_101")
    _, key_t12 = shuffle_exam_variant(base_t12, "201", seed=7)

    # build exact controlled answers:
    # P1: 10 correct, 1 wrong, 1 multi-bubble (0 pts) -> 10 * 0.25 = 2.50
    p1_ans = {}
    for i in range(1, 13):
        k = key_t12["part1"][str(i)]["answer"]
        if i <= 10:
            p1_ans[str(i)] = [k]
        elif i == 11:
            wrong = "A" if k != "A" else "B"
            p1_ans[str(i)] = [wrong]
        else:
            p1_ans[str(i)] = ["A", "B"]

    # P2: Q1 -> 1 right (0.10), Q2 -> 2 right (0.25), Q3 -> 3 right (0.50), Q4 -> 4 right (1.00) => total 1.85
    p2_ans = {}
    target_counts = {"1": 1, "2": 2, "3": 3, "4": 4}
    for q_no, want in target_counts.items():
        p2_ans[q_no] = {}
        for idx, lbl in enumerate(["a", "b", "c", "d"]):
            truth = key_t12["part2"][q_no]["subitems"][lbl]["answer"]
            p2_ans[q_no][lbl] = truth if idx < want else ("S" if truth == "Đ" else "Đ")

    # P3: 4 right * 0.50 = 2.00, 1 blank, 1 wrong
    p3_ans = {}
    for i in range(1, 7):
        k = key_t12["part3"][str(i)]["answer"]
        if i <= 4:
            p3_ans[str(i)] = k
        elif i == 5:
            p3_ans[str(i)] = ""
        else:
            p3_ans[str(i)] = "9999"

    graded = grade_candidate_submission(
        sbd="020105",
        ma_de="201",
        answers={"part1": p1_ans, "part2": p2_ans, "part3": p3_ans},
        answer_key=key_t12,
        omr_sbd_filled="020105",
        omr_made_filled="201",
        is_user=True,
    )
    assert graded["score_p1"] == pytest.approx(2.50)
    assert graded["score_p2"] == pytest.approx(1.85)
    assert graded["score_p3"] == pytest.approx(2.00)
    assert graded["total_score"] == pytest.approx(6.35)
    assert any("Tô 2 ô" in w for w in graded["omr_warnings"])

    # verify vl12 perfect score = 18*0.25 (4.5) + 4*1.0 (4.0) + 6*0.25 (1.5) = 10.00
    base_vl = repo.get_exam("VL12_101")
    _, key_vl = shuffle_exam_variant(base_vl, "305", seed=9)
    perfect_vl = {
        "part1": {q: [v["answer"]] for q, v in key_vl["part1"].items()},
        "part2": {
            q: {lbl: sv["answer"] for lbl, sv in v["subitems"].items()}
            for q, v in key_vl["part2"].items()
        },
        "part3": {q: v["answer"] for q, v in key_vl["part3"].items()},
    }
    res_vl = grade_candidate_submission(
        sbd="020201",
        ma_de="305",
        answers=perfect_vl,
        answer_key=key_vl,
        omr_sbd_filled="020201",
        omr_made_filled="305",
        is_user=True,
    )
    assert res_vl["score_p1"] == pytest.approx(4.50)
    assert res_vl["score_p2"] == pytest.approx(4.00)
    assert res_vl["score_p3"] == pytest.approx(1.50)
    assert res_vl["total_score"] == pytest.approx(10.00)
    assert res_vl["omr_warnings"] == []


def test_room_sbd_ordering_and_snapshot_path(repo: ExamRepository, tmp_path: Path) -> None:
    base = repo.get_exam("VL12_102")
    variants = generate_room_variants(base, variant_count=5, rng=random.Random(11))
    v_keys = {c: k for c, _, k in variants}
    roster = build_room_roster(
        user_profile={"full_name": "Trần Minh Khoa", "gender": "Nam", "dob": "01/05/2009", "class_name": "12A2"},
        variant_keys=v_keys,
        started_at=1000.0,
        ends_at=4000.0,
        bot_count=26,
        rng=random.Random(12),
    )
    # shuffle input order deliberately to prove grader enforces strict ascending sbd order
    shuffled_in = list(roster)
    random.Random(99).shuffle(shuffled_in)
    graded = grade_room_by_sbd(shuffled_in, v_keys)

    sbds = [c["sbd"] for c in graded["graded_by_sbd"]]
    assert sbds == sorted(sbds)
    assert len(sbds) == 27

    fixed_dt = datetime(2026, 12, 16, 20, 45, 30)
    exported = export_room_and_user_reports(
        room_meta={
            "id": "testroom01",
            "subject": "VL12",
            "source_exam_id": "VL12_102",
            "room_number": "P204",
            "exam_council": "Sở GD&ĐT TP.HCM",
            "exam_title": "Đề thử Vật lý 12",
        },
        graded_bundle=graded,
        prior_history=[],
        reports_root=tmp_path,
        now_dt=fixed_dt,
    )

    room_pdf = Path(exported["room_summary_pdf"])
    user_pdf = Path(exported["user_snapshot_pdf"])
    user_json = Path(exported["user_snapshot_json"])

    assert room_pdf.exists() and room_pdf.read_bytes().startswith(b"%PDF")
    assert user_pdf.exists() and user_pdf.read_bytes().startswith(b"%PDF")
    assert user_json.exists()
    # exact yyyy/mm/dd hierarchy
    assert user_pdf.parent == tmp_path / "user_snapshots" / "2026" / "12" / "16"
    assert user_pdf.name.startswith("report_204530_VL12_")
    assert user_json.name.startswith("metrics_204530_VL12_")


def test_api_end_to_end_and_zero_leak_during_exam(tmp_path: Path) -> None:
    db_file = tmp_path / "test_arena.db"
    rep_dir = tmp_path / "reports"
    configure_runtime(db_path=db_file, reports_root=rep_dir)

    client = TestClient(app)

    r_cat = client.get("/api/catalog")
    assert r_cat.status_code == 200
    assert r_cat.json()["total_exams"] == 31
    assert r_cat.json()["total_comprehensive"] == 1

    r_create = client.post(
        "/api/rooms",
        json={
            "mode": "subject",
            "subject": "T12",
            "exam_id": "T12_101",
            "duration_sec": 300,
            "bot_count": 24,
            "full_name": "Lê Gia Huy",
        },
    )
    assert r_create.status_code == 200
    sess = r_create.json()
    room_id = sess["room"]["id"]
    sbd = sess["candidate"]["sbd"]
    ma_de = sess["candidate"]["ma_de"]

    # active room must forbid results endpoint (no answer/score leak)
    r_early = client.get(f"/api/rooms/{room_id}/results")
    assert r_early.status_code == 403

    # autosave omr bubbles
    r_save = client.post(
        f"/api/rooms/{room_id}/autosave",
        json={
            "answers": {"part1": {"1": ["A"]}, "part2": {"1": {"a": "Đ", "b": "S", "c": "Đ", "d": "S"}}, "part3": {"1": "2,25"}},
            "omr_sbd_filled": sbd,
            "omr_made_filled": ma_de,
            "omr_meta": {"signature": "Huy"},
        },
    )
    assert r_save.status_code == 200 and r_save.json()["saved"] is True

    # submit room
    r_sub = client.post(
        f"/api/rooms/{room_id}/submit",
        json={
            "answers": {"part1": {"1": ["A"]}, "part2": {"1": {"a": "Đ", "b": "S", "c": "Đ", "d": "S"}}, "part3": {"1": "2,25"}},
            "omr_sbd_filled": sbd,
            "omr_made_filled": ma_de,
            "omr_meta": {"signature": "Huy"},
        },
    )
    assert r_sub.status_code == 200
    res = r_sub.json()
    assert len(res["graded_by_sbd"]) == 25
    assert [c["sbd"] for c in res["graded_by_sbd"]] == sorted(c["sbd"] for c in res["graded_by_sbd"])
    assert res["user"]["omr_warnings"] == []

    # verify PDF endpoints serve valid PDFs
    r_pdf1 = client.get(res["reports"]["room_summary_pdf_url"])
    r_pdf2 = client.get(res["reports"]["user_snapshot_pdf_url"])
    assert r_pdf1.status_code == 200 and r_pdf1.content.startswith(b"%PDF")
    assert r_pdf2.status_code == 200 and r_pdf2.content.startswith(b"%PDF")

    # verify progress dashboard reads snapshot
    r_prog = client.get("/api/progress")
    assert r_prog.status_code == 200
    prog = r_prog.json()
    assert prog["total_snapshots"] == 1
    assert "T12" in prog["by_subject"]
    assert prog["snapshots"][0]["sbd"] == sbd


def test_vl12_nbm_201_205_and_comprehensive_178(repo: ExamRepository, tmp_path: Path) -> None:
    # verify all 5 NBM variant exams (201-205) loaded cleanly with nested authentic images
    for code in ["201", "202", "203", "204", "205"]:
        ex = repo.get_exam(f"VL12_{code}")
        assert len(ex["part1"]) == 18
        assert len(ex["part2"]) == 4
        assert len(ex["part3"]) == 6
        assert any("nbm_authentic/" in img["filename"] for q in ex["part1"] + ex["part2"] + ex["part3"] for img in q["images"])

    # verify comprehensive 178Q exam parsing, Q80a/80b split, Q94 accepted A/C, and exact 10.00 score
    comp = repo.get_exam("VL12_NBM178")
    assert len(comp["part1"]) == 150
    assert len(comp["part2"]) == 16
    assert len(comp["part3"]) == 11
    labels = [q["orig_label"] for q in comp["part1"]]
    assert "Q80a" in labels and "Q80b" in labels
    q94 = next(q for q in comp["part1"] if q["orig_label"] == "Q94")
    assert set(q94["accepted_answers"]) == {"A", "C"}

    payload, key = shuffle_exam_variant(comp, "888", seed=1, preserve_order=True)
    assert payload["part1"][0]["orig_label"] == "Q1"
    perfect_ans = {
        "part1": {q: [v["answer"]] for q, v in key["part1"].items()},
        "part2": {q: {lbl: sv["answer"] for lbl, sv in v["subitems"].items()} for q, v in key["part2"].items()},
        "part3": {q: v["answer"] for q, v in key["part3"].items()},
    }
    res = grade_candidate_submission(
        sbd="020999",
        ma_de="888",
        answers=perfect_ans,
        answer_key=key,
        omr_sbd_filled="020999",
        omr_made_filled="888",
        is_user=True,
    )
    assert res["score_p1"] == pytest.approx(4.50)
    assert res["score_p2"] == pytest.approx(4.00)
    assert res["score_p3"] == pytest.approx(1.50)
    assert res["total_score"] == pytest.approx(10.00)

    # verify nested figure asset & 178Q PDF endpoint through FastAPI
    configure_runtime(db_path=tmp_path / "c178.db", reports_root=tmp_path / "reps")
    client = TestClient(app)
    r_img = client.get("/api/assets/VL12/nbm_authentic/cropped_raw/fig_nbm_q80.png")
    assert r_img.status_code == 200 and len(r_img.content) > 1000
    r_pdf = client.get("/api/source-pdf/VL12/NBM178")
    assert r_pdf.status_code == 200 and r_pdf.content.startswith(b"%PDF")

    # register user, claim welcome mailbox (30 xu), and unlock comprehensive 178Q review pack (5 xu)
    r_reg_178 = client.post("/api/auth/register", json={"username": "rev_178_u", "password": "pw_rev_178"})
    assert r_reg_178.status_code == 200
    hdr_178 = {"Authorization": f"Bearer {r_reg_178.json()['token']}"}
    client.post("/api/mailbox/claim", json={}, headers=hdr_178)
    r_unl_178 = client.post("/api/exams/unlock", json={"exam_id": "VL12_NBM178"}, headers=hdr_178)
    assert r_unl_178.status_code == 200 and r_unl_178.json()["coins_spent"] == 5

    r_room = client.post(
        "/api/rooms",
        json={"mode": "comprehensive", "subject": "VL12", "exam_id": "VL12_NBM178", "preserve_order": True, "bot_count": 24},
        headers=hdr_178,
    )
    assert r_room.status_code == 200
    sess = r_room.json()
    assert len(sess["exam"]["part1"]) == 150
    assert len(sess["exam"]["part2"]) == 16
    assert len(sess["exam"]["part3"]) == 11
    # verify candidate info starts blank when not pre-supplied
    assert sess["candidate"]["full_name"] == ""
    assert sess["candidate"]["class_name"] == ""
    assert sess["candidate"]["dob"] == ""
    assert sess["candidate"]["gender"] == ""
    # verify omr_meta candidate fields sync back on submit
    r_sub = client.post(
        f"/api/rooms/{sess['room']['id']}/submit",
        json={
            "answers": {"part1": {}, "part2": {}, "part3": {}},
            "omr_sbd_filled": sess["candidate"]["sbd"],
            "omr_made_filled": sess["candidate"]["ma_de"],
            "omr_meta": {"full_name": "Phạm Hoàng Nam", "class_name": "12A5", "dob": "02/03/2009", "gender": "Nam"},
            "auto_submitted": False,
        },
    )
    assert r_sub.status_code == 200
    assert r_sub.json()["user"]["full_name"] == "Phạm Hoàng Nam"


def test_cloud_data_dir_env_and_health(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from backend.db import _resolve_default_db_path
    from backend.pdf_exporter import _resolve_default_reports_dir

    vol_dir = tmp_path / "railway_vol"
    monkeypatch.setenv("TRAM_LUYEN_THI_DATA_DIR", str(vol_dir))
    assert _resolve_default_db_path() == (vol_dir / "tram_luyen_thi.db").resolve()
    assert _resolve_default_reports_dir() == (vol_dir / "reports").resolve()

    configure_runtime(db_path=tmp_path / "h.db", reports_root=tmp_path / "h_reps")
    client = TestClient(app)
    r_health = client.get("/api/health")
    assert r_health.status_code == 200
    body = r_health.json()
    assert body["status"] == "ok"
    assert set(body["subjects"]) >= {"T12", "VL12"}
    assert body["total_exams"] >= 26


def test_quang_ninh_and_number_mutation(tmp_path: Path) -> None:
    from backend.db import connect_db, json_loads
    from backend.exam_mutator import mutate_exam_numbers

    configure_runtime(db_path=tmp_path / "qn.db", reports_root=tmp_path / "qn_reps")
    client = TestClient(app)

    cat = client.get("/api/catalog").json()
    qn_summary = cat.get("quang_ninh_exam")
    assert qn_summary is not None
    assert qn_summary["exam_id"] == "T12_114"
    assert qn_summary["pack_id"] == "PACK_QN_T12"
    assert qn_summary["pack_exam_ids"] == ["T12_111", "T12_112", "T12_113", "T12_114"]
    assert qn_summary["unlock_cost"] == 1
    assert qn_summary["qti_id"] == "T12-CHK1-20261216-114"
    assert qn_summary["part1_count"] == 12
    assert qn_summary["part2_count"] == 4
    assert qn_summary["part3_count"] == 6

    hn_summary = cat.get("ha_noi_exam")
    assert hn_summary is not None
    assert hn_summary["exam_id"] == "T12_115"
    assert hn_summary["pack_id"] == "PACK_HN_T12"
    assert hn_summary["pack_exam_ids"] == ["T12_115", "T12_116"]
    assert hn_summary["unlock_cost"] == 1
    assert hn_summary["qti_id"] == "T12-CHK1-20261218-115"

    rev_summary = cat["subjects"]["VL12"]["comprehensive_exams"][0]
    assert rev_summary["exam_id"] == "VL12_NBM178"
    assert rev_summary["unlock_cost"] == 5
    assert "Tổng Quát" not in rev_summary["title"] and "tổng quát" not in rev_summary["title"].lower()

    t12_codes = {ex["source_code"] for ex in cat["subjects"]["T12"]["exams"]}
    assert {"111", "112", "113", "114", "115", "116"}.issubset(t12_codes)
    # verify every catalog exam carries clean qti_id (no thiquocthuan) and clean source_pdf_name (no .pdf)
    for subj_code in ("T12", "VL12"):
        for ex in cat["subjects"][subj_code]["exams"]:
            assert ex.get("qti_id")
            assert "thiquocthuan" not in ex.get("qti_id", "").lower()
            assert not ex.get("source_pdf_name", "").lower().endswith(".pdf")
        for ce in cat["subjects"][subj_code].get("comprehensive_exams", []):
            assert ce.get("qti_id")
            assert "thiquocthuan" not in ce.get("qti_id", "").lower()

    # verify direct mutator preserves structure and changes stems/answers
    repo = ExamRepository()
    base_qn = repo.get_exam("T12_114")
    mut_qn = mutate_exam_numbers(base_qn, seed=42)
    assert mut_qn["is_mutated"] is True
    assert mut_qn["mutated_question_count"] == 16
    assert len(mut_qn["part1"]) == 12
    assert len(mut_qn["part2"]) == 4
    assert len(mut_qn["part3"]) == 6

    # verify T12_111..114, T12_115..116, and VL12_NBM178 are locked (403) before purchase
    r_locked = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "exam_id": "T12_114", "bot_count": 0},
    )
    assert r_locked.status_code == 403
    r_locked_111 = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "exam_id": "T12_111", "bot_count": 0},
    )
    assert r_locked_111.status_code == 403
    r_locked_hn115 = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "exam_id": "T12_115", "bot_count": 0},
    )
    assert r_locked_hn115.status_code == 403
    r_locked_hn116 = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "exam_id": "T12_116", "bot_count": 0},
    )
    assert r_locked_hn116.status_code == 403
    r_locked_rev = client.post(
        "/api/rooms",
        json={"mode": "comprehensive", "subject": "VL12", "exam_id": "VL12_NBM178", "bot_count": 0},
    )
    assert r_locked_rev.status_code == 403

    r_reg = client.post("/api/auth/register", json={"username": "qn_buyer", "password": "pass_buyer"})
    assert r_reg.status_code == 200
    headers = {"Authorization": f"Bearer {r_reg.json()['token']}"}

    # cannot buy before claiming coins (0 xu < 1 xu)
    r_short = client.post("/api/exams/unlock", json={"exam_id": "PACK_QN_T12"}, headers=headers)
    assert r_short.status_code == 400
    r_short_hn = client.post("/api/exams/unlock", json={"exam_id": "PACK_HN_T12"}, headers=headers)
    assert r_short_hn.status_code == 400

    # claim mailbox (30 xu) -> unlock PACK_QN_T12 (1 xu) + PACK_HN_T12 (1 xu) + VL12_NBM178 (5 xu) -> remaining 23 xu
    client.post("/api/mailbox/claim", json={}, headers=headers)
    r_unlock = client.post("/api/exams/unlock", json={"exam_id": "PACK_QN_T12"}, headers=headers)
    assert r_unlock.status_code == 200
    assert r_unlock.json()["coins_spent"] == 1
    assert r_unlock.json()["user"]["coins"] == 29
    for pid in ("T12_111", "T12_112", "T12_113", "T12_114"):
        assert pid in r_unlock.json()["user"]["unlocked_exams"]

    r_unlock_hn = client.post("/api/exams/unlock", json={"exam_id": "PACK_HN_T12"}, headers=headers)
    assert r_unlock_hn.status_code == 200
    assert r_unlock_hn.json()["coins_spent"] == 1
    assert r_unlock_hn.json()["user"]["coins"] == 28
    for pid in ("T12_115", "T12_116"):
        assert pid in r_unlock_hn.json()["user"]["unlocked_exams"]

    r_unlock_rev = client.post("/api/exams/unlock", json={"exam_id": "VL12_NBM178"}, headers=headers)
    assert r_unlock_rev.status_code == 200
    assert r_unlock_rev.json()["coins_spent"] == 5
    assert r_unlock_rev.json()["user"]["coins"] == 23
    assert "VL12_NBM178" in r_unlock_rev.json()["user"]["unlocked_exams"]

    # verify both T12_115 and T12_116 can be launched after PACK_HN_T12 unlock (0 extra cost)
    assert (
        client.post(
            "/api/rooms",
            json={"mode": "subject", "subject": "T12", "exam_id": "T12_115", "mutate_numbers": True, "bot_count": 0},
            headers=headers,
        ).status_code
        == 200
    )
    assert (
        client.post(
            "/api/rooms",
            json={"mode": "subject", "subject": "T12", "exam_id": "T12_116", "mutate_numbers": True, "bot_count": 0},
            headers=headers,
        ).status_code
        == 200
    )

    # verify room creation with T12_114 + mutate_numbers + shuffle (preserve_order=False)
    r_qn = client.post(
        "/api/rooms",
        json={
            "mode": "subject",
            "subject": "T12",
            "exam_id": "T12_114",
            "preserve_order": False,
            "mutate_numbers": True,
            "bot_count": 0,
        },
        headers=headers,
    )
    assert r_qn.status_code == 200
    sess_qn = r_qn.json()
    assert sess_qn["exam"]["exam_id"] == "T12_114"
    assert sess_qn["exam"]["exam_stamp"] == "T12-CHK1-20261216-114"
    assert sess_qn["exam"]["is_mutated"] is True
    assert sess_qn["exam"]["mutated_question_count"] == 16

    # submit exact stored answer_key for mutated quang_ninh variant -> must grade 10.00
    with connect_db(tmp_path / "qn.db") as conn:
        row = conn.execute(
            "SELECT answer_key_json FROM exam_variants WHERE room_id = ? AND ma_de = ?",
            (sess_qn["room"]["id"], sess_qn["candidate"]["ma_de"]),
        ).fetchone()
    key_qn = json_loads(row["answer_key_json"], {})
    perfect_qn = {
        "part1": {qnum: [item["answer"]] for qnum, item in key_qn["part1"].items()},
        "part2": {
            qnum: {lbl: sub["answer"] for lbl, sub in item["subitems"].items()}
            for qnum, item in key_qn["part2"].items()
        },
        "part3": {qnum: item["answer"] for qnum, item in key_qn["part3"].items()},
    }
    r_sub_qn = client.post(
        f"/api/rooms/{sess_qn['room']['id']}/submit",
        json={
            "answers": perfect_qn,
            "omr_sbd_filled": sess_qn["candidate"]["sbd"],
            "omr_made_filled": sess_qn["candidate"]["ma_de"],
            "auto_submitted": False,
        },
        headers=headers,
    )
    assert r_sub_qn.status_code == 200
    assert r_sub_qn.json()["user"]["total_score"] == pytest.approx(10.00)

    # unlocked forever across all 111..114 variants: second entry to T12_111 costs 0 additional xu
    r_qn2 = client.post(
        "/api/rooms",
        json={"mode": "subject", "subject": "T12", "exam_id": "T12_111", "bot_count": 0},
        headers=headers,
    )
    assert r_qn2.status_code == 200

    # verify comprehensive 178Q with mutate_numbers=True & shuffle (preserve_order=False) and 0 coin payout
    r_178 = client.post(
        "/api/rooms",
        json={
            "mode": "comprehensive",
            "subject": "VL12",
            "exam_id": "VL12_NBM178",
            "preserve_order": False,
            "mutate_numbers": True,
            "bot_count": 0,
        },
        headers=headers,
    )
    assert r_178.status_code == 200
    sess_178 = r_178.json()
    assert sess_178["exam"]["is_mutated"] is True
    assert sess_178["exam"]["mutated_question_count"] >= 18

    with connect_db(tmp_path / "qn.db") as conn:
        row178 = conn.execute(
            "SELECT answer_key_json FROM exam_variants WHERE room_id = ? AND ma_de = ?",
            (sess_178["room"]["id"], sess_178["candidate"]["ma_de"]),
        ).fetchone()
    key_178 = json_loads(row178["answer_key_json"], {})
    perfect_178 = {
        "part1": {qnum: [item["answer"]] for qnum, item in key_178["part1"].items()},
        "part2": {
            qnum: {lbl: sub["answer"] for lbl, sub in item["subitems"].items()}
            for qnum, item in key_178["part2"].items()
        },
        "part3": {qnum: item["answer"] for qnum, item in key_178["part3"].items()},
    }
    r_sub_178 = client.post(
        f"/api/rooms/{sess_178['room']['id']}/submit",
        json={
            "answers": perfect_178,
            "omr_sbd_filled": sess_178["candidate"]["sbd"],
            "omr_made_filled": sess_178["candidate"]["ma_de"],
            "auto_submitted": False,
        },
        headers=headers,
    )
    assert r_sub_178.status_code == 200
    assert r_sub_178.json()["user"]["total_score"] == pytest.approx(10.00)
    me_after_rev = client.get("/api/auth/me", headers=headers).json()["user"]
    # balance after QN (53 xu: 23 + 30 xu reward) stays 53 xu because review exam grants 0 xu
    assert me_after_rev["coins"] == 53


def test_all_t12_vl12_mutate_and_shuffle(tmp_path: Path) -> None:
    from backend.db import connect_db, json_loads

    configure_runtime(db_path=tmp_path / "all_mut.db", reports_root=tmp_path / "all_mut_reps")
    client = TestClient(app)

    r_reg = client.post("/api/auth/register", json={"username": "mut_tester", "password": "pw_mut_tester"})
    assert r_reg.status_code == 200
    hdrs = {"Authorization": f"Bearer {r_reg.json()['token']}"}
    client.post("/api/mailbox/claim", json={}, headers=hdrs)
    r_unl = client.post("/api/exams/unlock", json={"exam_id": "PACK_QN_T12"}, headers=hdrs)
    assert r_unl.status_code == 200

    for subject, exam_id, preserve_order in [
        ("T12", "T12_101", False),
        ("T12", "T12_111", True),
        ("VL12", "VL12_101", False),
        ("VL12", "VL12_201", True),
    ]:
        r_room = client.post(
            "/api/rooms",
            json={
                "mode": "subject",
                "subject": subject,
                "exam_id": exam_id,
                "preserve_order": preserve_order,
                "mutate_numbers": True,
                "bot_count": 0,
            },
            headers=hdrs,
        )
        assert r_room.status_code == 200
        sess = r_room.json()
        assert sess["exam"]["exam_id"] == exam_id
        assert sess["exam"]["is_mutated"] is True
        assert sess["exam"]["mutated_question_count"] >= 6

        with connect_db(tmp_path / "all_mut.db") as conn:
            row = conn.execute(
                "SELECT answer_key_json FROM exam_variants WHERE room_id = ? AND ma_de = ?",
                (sess["room"]["id"], sess["candidate"]["ma_de"]),
            ).fetchone()
        key = json_loads(row["answer_key_json"], {})
        perfect = {
            "part1": {qnum: [item["answer"]] for qnum, item in key["part1"].items()},
            "part2": {
                qnum: {lbl: sub["answer"] for lbl, sub in item["subitems"].items()}
                for qnum, item in key["part2"].items()
            },
            "part3": {qnum: item["answer"] for qnum, item in key["part3"].items()},
        }
        r_sub = client.post(
            f"/api/rooms/{sess['room']['id']}/submit",
            json={
                "answers": perfect,
                "omr_sbd_filled": sess["candidate"]["sbd"],
                "omr_made_filled": sess["candidate"]["ma_de"],
                "auto_submitted": False,
            },
        )
        assert r_sub.status_code == 200
        assert r_sub.json()["user"]["total_score"] == pytest.approx(10.00)
