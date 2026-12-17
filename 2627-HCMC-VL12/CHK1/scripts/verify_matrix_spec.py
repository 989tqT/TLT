# verify all 3 mock exams match 00_MATRIX_SPEC.md, verified_physics_bank.json, and zero-overlap policy
import json
import pathlib
import re
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
MOCK_ROOT = ROOT / "deliverables" / "03_mock_exams"
BANK_PATH = ROOT / "deliverables" / "04_solutions_and_qa" / "verified_physics_bank.json"

EXAM_FILES = {
    "101": MOCK_ROOT / "batch_20261215" / "DE_THI_THU_VL12_MA_101.md",
    "102": MOCK_ROOT / "batch_20261215" / "DE_THI_THU_VL12_MA_102.md",
    "103": MOCK_ROOT / "batch_20261215" / "DE_THI_THU_VL12_MA_103.md",
    "104": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_104.md",
    "105": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_105.md",
    "106": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_106.md",
    "107": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_107.md",
    "108": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_108.md",
    "109": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_109.md",
    "110": MOCK_ROOT / "batch_20261216" / "DE_THI_THU_VL12_MA_110.md",
}

# exact target matrix from 00_MATRIX_SPEC.md
TARGET_PART_LEVEL = {
    ("P1", "NB"): 12, ("P1", "TH"): 6, ("P1", "VD"): 0,
    ("P2", "NB"): 4,  ("P2", "TH"): 6, ("P2", "VD"): 6,
    ("P3", "NB"): 0,  ("P3", "TH"): 0, ("P3", "VD"): 6,
}
TARGET_TOPIC_TOTAL = {
    "C3.1": 6,
    "C3.2": 9,
    "C3.3": 12,
    "C3.4": 7,
    "C3.5": 6,
}
META_RE = re.compile(r"<!--\s*META:\s*(P[123])\s*\|\s*(C3\.[1-5])\s*\|\s*(NB|TH|VD)\s*\|\s*ANS:([^\s]+)\s*-->")
QTI_FOOTER_RE = re.compile(r'<div\s+align="right"><strong>([A-Za-z_][A-Za-z0-9._-]*)</strong></div>')
ISO_QTI_ID_RE = re.compile(r"^VL12-\d{4}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])-[A-Za-z0-9]+-[a-z0-9]+$")


def verify_exams():
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    all_stems = {}
    report = {"status": "PASS", "exams": {}, "cross_exam_duplicates": 0}

    for code, fpath in EXAM_FILES.items():
        if not fpath.exists():
            raise FileNotFoundError(f"missing exam file: {fpath}")
        txt = fpath.read_text(encoding="utf-8")
        metas = META_RE.findall(txt)
        if len(metas) != 40:
            raise AssertionError(f"MA {code}: expected 40 items, got {len(metas)}")

        pl_counts = Counter((p, lv) for p, tp, lv, ans in metas)
        tp_counts = Counter(tp for p, tp, lv, ans in metas)

        for k, expected in TARGET_PART_LEVEL.items():
            got = pl_counts.get(k, 0)
            if got != expected:
                raise AssertionError(f"MA {code} {k}: expected {expected}, got {got}")

        for k, expected in TARGET_TOPIC_TOTAL.items():
            got = tp_counts.get(k, 0)
            if got != expected:
                raise AssertionError(f"MA {code} topic {k}: expected {expected}, got {got}")

        # verify part II answers match verified_physics_bank.json
        p2_ans = [ans for p, tp, lv, ans in metas if p == "P2"]
        for qi in range(1, 5):
            expected_4 = bank["exams"][code][f"II.{qi}"]["ans"]
            got_4 = p2_ans[(qi - 1) * 4 : qi * 4]
            if got_4 != expected_4:
                raise AssertionError(f"MA {code} II.{qi}: got {got_4}, expected {expected_4}")

        # verify part III answers match verified_physics_bank.json and <= 4 chars
        p3_ans = [ans for p, tp, lv, ans in metas if p == "P3"]
        for qi in range(1, 7):
            expected_s = bank["exams"][code][f"III"][f"III.{qi}"]["ans"]
            got_s = p3_ans[qi - 1]
            if got_s != expected_s:
                raise AssertionError(f"MA {code} III.{qi}: got '{got_s}', expected '{expected_s}'")
            if len(got_s) > 4:
                raise AssertionError(f"MA {code} III.{qi}: '{got_s}' > 4 chars")

        # verify linked figure files exist on disk
        figs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", txt)
        for rel in figs:
            resolved = (fpath.parent / rel).resolve()
            if not resolved.exists():
                raise FileNotFoundError(f"MA {code}: broken figure link {rel} -> {resolved}")

        # verify strict qti 2.1/3.0 xsd:ncname footer identifier (<= 32 chars, iso 8601 date)
        fm = QTI_FOOTER_RE.search(txt)
        if not fm:
            raise AssertionError(f"MA {code}: missing QTI footer identifier")
        qti_id = fm.group(1)
        if len(qti_id) > 32 or not ISO_QTI_ID_RE.match(qti_id):
            raise AssertionError(f"MA {code}: invalid QTI 2.1/3.0 identifier '{qti_id}' (len={len(qti_id)})")

        # collect normalized question stems for duplicate check across exams
        stems = re.findall(r"\*\*Câu\s+\d+\.\*\*\s*(?:<!--[^>]+-->)?\s*([^\n]+)", txt)
        for st in stems:
            norm = re.sub(r"\s+", " ", st.strip().lower())
            if norm in all_stems:
                raise AssertionError(f"duplicate question stem between {all_stems[norm]} and {code}: {norm[:80]}")
            all_stems[norm] = code

        p1_dist = Counter(ans for p, tp, lv, ans in metas if p == "P1")
        report["exams"][code] = {
            "total_items": len(metas),
            "nb_th_vd": [pl_counts[("P1","NB")]+pl_counts[("P2","NB")],
                         pl_counts[("P1","TH")]+pl_counts[("P2","TH")],
                         pl_counts[("P2","VD")]+pl_counts[("P3","VD")]],
            "topics": dict(sorted(tp_counts.items())),
            "p1_answer_balance": dict(sorted(p1_dist.items())),
            "figures_verified": len(figs),
            "qti_identifier": qti_id,
            "qti_len": len(qti_id),
            "p3_answers": p3_ans,
            "status": "PASS",
        }

    out_log = ROOT / "deliverables" / "04_solutions_and_qa" / "matrix_qa_report.json"
    out_log.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    rep = verify_exams()
    print("MATRIX_QA_GATE: PASS 100%")
    print(json.dumps(rep, ensure_ascii=False, indent=2))
