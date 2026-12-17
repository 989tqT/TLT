# qa verifier for 5 direct-hit nbm varied-data mock exams (201-205)
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
NBM_DIR = ROOT / "deliverables" / "03_mock_exams" / "batch_20261216_NBM"
BANK_PATH = ROOT / "deliverables" / "04_solutions_and_qa" / "verified_nbm_variants_201_205.json"
KEY_MD = ROOT / "deliverables" / "04_solutions_and_qa" / "03_DAP_AN_BIEN_THE_NGUYEN_BAN_MAI_201_205.md"
OUT_REPORT = ROOT / "deliverables" / "04_solutions_and_qa" / "nbm_variants_qa_report.json"

QTI_RE = re.compile(r'<div\s+class="exam-footer">([A-Za-z_][A-Za-z0-9._-]*)</div>')
ISO_QTI_RE = re.compile(r"^VL12-\d{4}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])-[A-Za-z0-9]+-[a-z0-9]+$")


def verify_nbm_suite():
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    key_txt = KEY_MD.read_text(encoding="utf-8")
    report = {"status": "PASS", "exams": {}}

    for code in ["201", "202", "203", "204", "205"]:
        md_path = NBM_DIR / f"DE_THI_THU_NBM_MA_{code}.md"
        assert md_path.exists(), f"missing {md_path}"
        txt = md_path.read_text(encoding="utf-8")

        # split into 3 sections
        p1_idx = txt.index("## PHẦN I.")
        p2_idx = txt.index("## PHẦN II.")
        p3_idx = txt.index("## PHẦN III.")
        s1, s2, s3 = txt[p1_idx:p2_idx], txt[p2_idx:p3_idx], txt[p3_idx:]

        p1_qs = re.findall(r"^\*\*Câu\s+(\d+)\.\*\*", s1, re.M)
        p2_qs = re.findall(r"^\*\*Câu\s+(\d+)\.\*\*", s2, re.M)
        p2_items = re.findall(r"^-\s+[a-d]\)\s+", s2, re.M)
        p3_qs = re.findall(r"^\*\*Câu\s+(\d+)\.\*\*", s3, re.M)

        assert len(p1_qs) == 18, f"MA {code}: P1 expected 18, got {len(p1_qs)}"
        assert len(p2_qs) == 4, f"MA {code}: P2 expected 4, got {len(p2_qs)}"
        assert len(p2_items) == 16, f"MA {code}: P2 items expected 16, got {len(p2_items)}"
        assert len(p3_qs) == 6, f"MA {code}: P3 expected 6, got {len(p3_qs)}"

        # verify every linked figure exists on disk
        figs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", txt)
        assert len(figs) >= 4, f"MA {code}: expected >=4 authentic figures, got {len(figs)}"
        for rel in figs:
            resolved = (md_path.parent / rel).resolve()
            assert resolved.exists(), f"MA {code}: missing figure {rel} -> {resolved}"

        # verify strict qti footer id
        fm = QTI_RE.search(txt)
        assert fm, f"MA {code}: missing exam-footer"
        qti_id = fm.group(1)
        assert len(qti_id) <= 32 and ISO_QTI_RE.match(qti_id), f"MA {code}: bad QTI id {qti_id}"
        assert qti_id == bank["exams"][code]["qti_id"], f"MA {code}: QTI mismatch"

        # verify every part iii answer in bank is <=4 chars and appears in key md
        p3_ans = [v["ans"] for v in bank["exams"][code]["part3"].values()]
        for a in p3_ans:
            assert len(a) <= 4, f"MA {code}: P3 answer '{a}' > 4 chars"
            assert f"`{a}`" in key_txt, f"MA {code}: P3 answer `{a}` missing from key md"

        report["exams"][code] = {
            "total_items": 40,
            "p1": 18, "p2_questions": 4, "p2_statements": 16, "p3": 6,
            "figures_verified": len(figs),
            "qti_id": qti_id,
            "p3_answers": p3_ans,
            "status": "PASS",
        }

    OUT_REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    rep = verify_nbm_suite()
    print(f"NBM_VARIANTS_QA_GATE: PASS 100% | EXAMS={len(rep['exams'])} | TOTAL_ITEMS={len(rep['exams'])*40}")
    for c, info in rep["exams"].items():
        print(f"  MA {c}: figs={info['figures_verified']} | qti={info['qti_id']} | P3={info['p3_answers']}")
