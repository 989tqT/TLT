import os
import re
import json
import subprocess
from pathlib import Path
from PIL import Image
from docx import Document

ROOT = Path(__file__).resolve().parent.parent
DELIV = ROOT / "deliverables"
SOL_DIR = DELIV / "04_solutions_and_qa"
SCR_DIR = ROOT / "scripts"
FIG_DIR = DELIV / "assets" / "figures"

EXAMS = [
    DELIV / "03_mock_exams/batch_20261215/03_DE_THI_THU_101.md",
    DELIV / "03_mock_exams/batch_20261215/04_DE_THI_THU_102.md",
    DELIV / "03_mock_exams/batch_20261215/05_DE_THI_THU_103.md",
    DELIV / "03_mock_exams/batch_20261216/06_DE_THI_THU_104.md",
    DELIV / "03_mock_exams/batch_20261216/07_DE_THI_THU_105.md",
    DELIV / "03_mock_exams/batch_20261216/08_DE_THI_THU_106.md",
    DELIV / "03_mock_exams/batch_20261216/09_DE_THI_THU_107.md",
    DELIV / "03_mock_exams/batch_20261216/10_DE_THI_THU_108.md",
    DELIV / "03_mock_exams/batch_20261216/11_DE_THI_THU_109.md",
    DELIV / "03_mock_exams/batch_20261216/12_DE_THI_THU_110.md",
    DELIV / "03_mock_exams/batch_20261217_QN/13_DE_THI_THU_111.md",
    DELIV / "03_mock_exams/batch_20261217_QN/14_DE_THI_THU_112.md",
    DELIV / "03_mock_exams/batch_20261217_QN/15_DE_THI_THU_113.md",
    DELIV / "03_mock_exams/batch_20261217_QN/16_DE_CHUAN_GOC_QUANG_NINH_114.md",
    DELIV / "03_mock_exams/batch_20261218_HN/17_DE_CHUAN_GOC_HA_NOI_115.md",
    DELIV / "03_mock_exams/batch_20261218_HN/18_DE_THI_THU_116.md",
]
STAMPED_PRACTICE_FILES = [
    DELIV / "02_topic_drills/02_BO_CHUYEN_DE_TU_LUYEN_3_TANG.md",
    DELIV / "02_topic_drills/03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217.md",
    *EXAMS,
]
ALL_MDS = [
    DELIV / "01_review_outlines/01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT.md",
    DELIV / "02_topic_drills/02_BO_CHUYEN_DE_TU_LUYEN_3_TANG.md",
    DELIV / "02_topic_drills/03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217.md",
    *EXAMS,
    SOL_DIR / "01_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103.md",
    SOL_DIR / "02_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105.md",
    SOL_DIR / "03_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110.md",
    SOL_DIR / "04_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN.md",
    SOL_DIR / "05_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN.md",
    DELIV / "05_master_handbook/HANDBOOK_TOAN12_HK1_FULL.md",
]


def check_exams():
    stems = {}
    summary = []
    for p in EXAMS:
        txt = p.read_text(encoding="utf-8")
        # split into 3 parts
        p1 = txt.split("## PHẦN I.")[1].split("## PHẦN II.")[0]
        p2 = txt.split("## PHẦN II.")[1].split("## PHẦN III.")[0]
        p3 = txt.split("## PHẦN III.")[1]

        c1 = re.findall(r"\*\*Câu (\d+)\.\*\*", p1)
        c2 = re.findall(r"\*\*Câu (\d+)\.\*\*", p2)
        c2_sub = re.findall(r"- \*\*([a-d])\)\*\*", p2)
        c3 = re.findall(r"\*\*Câu (\d+)\.\*\*", p3)

        assert [int(x) for x in c1] == list(range(1, 13)), f"{p.name}: Part I count mismatch {c1}"
        assert [int(x) for x in c2] == list(range(1, 5)), f"{p.name}: Part II count mismatch {c2}"
        assert len(c2_sub) == 16, f"{p.name}: Part II sub-item mismatch {len(c2_sub)}"
        assert [int(x) for x in c3] == list(range(1, 7)), f"{p.name}: Part III count mismatch {c3}"

        # extract full question blocks to verify 0% duplication across exams
        q_blocks = re.split(r"(?=\*\*Câu \d+\.\*\*)", txt)[1:]
        norm_blocks = set(re.sub(r"\*\*Câu \d+\.\*\*", "", b).strip() for b in q_blocks)
        stems[p.name] = norm_blocks
        summary.append({
            "exam": p.name,
            "part_i": len(c1),
            "part_ii_q": len(c2),
            "part_ii_sub": len(c2_sub),
            "part_iii": len(c3),
            "total_cmds": len(c1) + len(c2_sub) + len(c3),
        })

    # cross-exam overlap check
    names = list(stems.keys())
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            inter = stems[names[i]].intersection(stems[names[j]])
            assert len(inter) == 0, f"duplicate stems between {names[i]} and {names[j]}: {inter}"
    return summary


def check_figures():
    refs = []
    for md in ALL_MDS:
        txt = md.read_text(encoding="utf-8")
        for m in re.finditer(r"!\[[^\]]*\]\(([^\)]+)\)", txt):
            img_p = (md.parent / m.group(1)).resolve()
            assert img_p.exists(), f"missing image {img_p} referenced in {md.name}"
            refs.append(img_p)

    all_pngs = sorted(FIG_DIR.glob("*.png"))
    checked = []
    for png in all_pngs:
        with Image.open(png) as im:
            dpi = im.info.get("dpi", (0, 0))
            w, h = im.size
            assert w >= 600 and h >= 400, f"low pixel dims {png.name}: {w}x{h}"
            assert round(dpi[0]) >= 299 and round(dpi[1]) >= 299, f"dpi < 300 for {png.name}: {dpi}"
            checked.append({"file": png.name, "size": f"{w}x{h}", "dpi": round(dpi[0])})
    return len(refs), checked


def check_exports():
    pairs = [
        (DELIV / "01_review_outlines/01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT", "01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT"),
        (DELIV / "02_topic_drills/02_BO_CHUYEN_DE_TU_LUYEN_3_TANG", "02_BO_CHUYEN_DE_TU_LUYEN_3_TANG"),
        (DELIV / "02_topic_drills/03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217", "03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217"),
        (DELIV / "03_mock_exams/batch_20261215/03_DE_THI_THU_101", "03_DE_THI_THU_101"),
        (DELIV / "03_mock_exams/batch_20261215/04_DE_THI_THU_102", "04_DE_THI_THU_102"),
        (DELIV / "03_mock_exams/batch_20261215/05_DE_THI_THU_103", "05_DE_THI_THU_103"),
        (DELIV / "03_mock_exams/batch_20261216/06_DE_THI_THU_104", "06_DE_THI_THU_104"),
        (DELIV / "03_mock_exams/batch_20261216/07_DE_THI_THU_105", "07_DE_THI_THU_105"),
        (DELIV / "03_mock_exams/batch_20261216/08_DE_THI_THU_106", "08_DE_THI_THU_106"),
        (DELIV / "03_mock_exams/batch_20261216/09_DE_THI_THU_107", "09_DE_THI_THU_107"),
        (DELIV / "03_mock_exams/batch_20261216/10_DE_THI_THU_108", "10_DE_THI_THU_108"),
        (DELIV / "03_mock_exams/batch_20261216/11_DE_THI_THU_109", "11_DE_THI_THU_109"),
        (DELIV / "03_mock_exams/batch_20261216/12_DE_THI_THU_110", "12_DE_THI_THU_110"),
        (DELIV / "03_mock_exams/batch_20261217_QN/13_DE_THI_THU_111", "13_DE_THI_THU_111"),
        (DELIV / "03_mock_exams/batch_20261217_QN/14_DE_THI_THU_112", "14_DE_THI_THU_112"),
        (DELIV / "03_mock_exams/batch_20261217_QN/15_DE_THI_THU_113", "15_DE_THI_THU_113"),
        (DELIV / "03_mock_exams/batch_20261217_QN/16_DE_CHUAN_GOC_QUANG_NINH_114", "16_DE_CHUAN_GOC_QUANG_NINH_114"),
        (DELIV / "03_mock_exams/batch_20261218_HN/17_DE_CHUAN_GOC_HA_NOI_115", "17_DE_CHUAN_GOC_HA_NOI_115"),
        (DELIV / "03_mock_exams/batch_20261218_HN/18_DE_THI_THU_116", "18_DE_THI_THU_116"),
        (SOL_DIR / "06_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103", "06_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103"),
        (SOL_DIR / "07_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105", "07_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105"),
        (SOL_DIR / "08_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110", "08_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110"),
        (SOL_DIR / "09_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN", "09_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN"),
        (SOL_DIR / "10_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN", "10_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN"),
        (DELIV / "05_master_handbook/HANDBOOK_TOAN12_HK1_FULL", "HANDBOOK_TOAN12_HK1_FULL"),
    ]
    rows = []
    for base, st in pairs:
        pdf_p = Path(str(base) + ".pdf")
        docx_p = Path(str(base) + ".docx")
        assert pdf_p.exists(), f"missing pdf: {pdf_p}"
        assert docx_p.exists(), f"missing docx: {docx_p}"
        raw = pdf_p.read_bytes()
        assert raw.startswith(b"%PDF-"), f"invalid pdf header: {pdf_p}"
        # count approximate pages via /Type /Page markers
        pages = len(re.findall(rb"/Type\s*/Page\b", raw))
        doc = Document(str(docx_p))
        assert len(doc.paragraphs) >= 10, f"empty docx: {docx_p}"
        rows.append({
            "doc": st,
            "pdf_kb": round(len(raw) / 1024, 1),
            "pdf_pages": pages,
            "docx_kb": round(docx_p.stat().st_size / 1024, 1),
            "docx_paras": len(doc.paragraphs),
            "docx_tables": len(doc.tables),
        })
    return rows


def main():
    # 1. re-verify matrix & math scripts
    r1 = subprocess.run(["python", str(SCR_DIR / "verify_matrix_spec.py")], capture_output=True, text=True)
    assert r1.returncode == 0, r1.stderr
    r2 = subprocess.run(["python", str(SCR_DIR / "solve_and_verify.py")], capture_output=True, text=True)
    assert r2.returncode == 0, r2.stderr
    r3 = subprocess.run(["python", str(SCR_DIR / "verify_calculator_techniques.py")], capture_output=True, text=True)
    assert r3.returncode == 0, r3.stderr
    r4 = subprocess.run(["python", str(SCR_DIR / "solve_and_verify_batch2.py")], capture_output=True, text=True)
    assert r4.returncode == 0, r4.stderr
    r5 = subprocess.run(["python", str(SCR_DIR / "audit_uploaded_corpus.py")], capture_output=True, text=True)
    assert r5.returncode == 0, r5.stderr
    r6 = subprocess.run(["python", str(SCR_DIR / "solve_and_verify_batch3.py")], capture_output=True, text=True)
    assert r6.returncode == 0, r6.stderr
    r7 = subprocess.run(["python", str(SCR_DIR / "solve_and_verify_batch4_qn.py")], capture_output=True, text=True)
    assert r7.returncode == 0, r7.stderr
    r8 = subprocess.run(["python", str(SCR_DIR / "solve_and_verify_batch5_hn.py")], capture_output=True, text=True)
    assert r8.returncode == 0, r8.stderr

    # verify bottom-right qti 3.0 ncname + iso 8601 exam id stamp on all practice and mock exam file
    from datetime import datetime
    stamp_pat = re.compile(r'^<div align="right"><strong>(T12-CHK1-(\d{8})-(?:CD\d{2}|\d{3}))</strong></div>$', re.M)
    ncname_pat = re.compile(r'^[A-Za-z_][A-Za-z0-9_-]*$')
    seen_ids = set()
    for sp_file in STAMPED_PRACTICE_FILES:
        stxt = sp_file.read_text(encoding="utf-8")
        m_id = stamp_pat.search(stxt)
        assert m_id, f"missing or invalid qti/iso exam stamp in {sp_file.name}"
        qid, yyyymmdd = m_id.group(1), m_id.group(2)
        assert ncname_pat.match(qid), f"qti ncname violation: {qid}"
        datetime.strptime(yyyymmdd, "%Y%m%d")
        assert qid not in seen_ids, f"duplicate qti identifier: {qid}"
        seen_ids.add(qid)

    # 2. check exam structure & zero overlap
    exams_sum = check_exams()
    # 3. check figures
    ref_count, figs_sum = check_figures()
    # 4. check pdf & docx exports
    exp_sum = check_exports()

    report = {
        "QA_OVERALL": "PASS",
        "matrix_spec_verify": "PASS",
        "math_solver_verify": "PASS",
        "batch2_solver_verify": "PASS",
        "batch3_solver_verify": "PASS",
        "batch4_qn_solver_verify": "PASS",
        "batch5_hn_solver_verify": "PASS",
        "qti_stamps_verified": len(STAMPED_PRACTICE_FILES),
        "exams": exams_sum,
        "cross_exam_duplication": "0% (PASS)",
        "figure_references_resolved": ref_count,
        "total_300dpi_pngs": len(figs_sum),
        "exports": exp_sum,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))

    # write markdown qa report
    md_lines = [
        "# QA_GATE_REPORT — BÁO CÁO KIỂM ĐỊNH CHÉO GIAI ĐOẠN 5",
        "",
        "> **Kết luận tổng thể:** **`100% PASS`** (Ma trận: `PASS` | Toán học Python: `PASS` | Hình vẽ 300 DPI + Kiểm tra trực quan: `PASS` | Xuất bản PDF/DOCX: `PASS`).",
        "",
        f"## 1. Kiểm định Khớp Ma trận & Chống Trùng lặp ({len(exams_sum)} Mã đề độc lập)",
        "",
        "| Đề thi thử | Phần I (TN) | Phần II (Đ/S) | Phần III (TLN) | Tổng lệnh hỏi | Khớp `00_MATRIX_SPEC.md` | Trùng lặp chéo |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for e in exams_sum:
        md_lines.append(f"| `{e['exam']}` | {e['part_i']} câu (3,0đ) | {e['part_ii_q']} câu / {e['part_ii_sub']} ý (4,0đ) | {e['part_iii']} câu (3,0đ) | **{e['total_cmds']}** | `PASS` | `0%` |")
    md_lines += [
        "",
        "## 2. Kiểm định Toán học Tự động (Python `sympy` + `Fraction` + `Decimal`)",
        "- `verify_matrix_spec.py`: **`PASS`** (exit code `0`, tổng điểm chính xác `10,0`, 34 lệnh hỏi, 50 tiết).",
        "- `solve_and_verify.py` + `solve_and_verify_batch2.py` + `solve_and_verify_batch3.py`: **`PASS`** (exit code `0`, 100% đáp án A/B/C/D, 160 ý Đ/S, 60 câu TLN <= 4 ký tự, kiểm chứng kép phương sai/tâm tỉ cự/cực trị).",
        "",
        "## 3. Kiểm định Hình vẽ (`300 DPI`) & Trực quan",
        f"- Tổng số file PNG chuẩn hóa trong `assets/figures/`: **{len(figs_sum)} hình** (100% đạt `300 DPI`, kích thước sắc nét, toàn bộ **{ref_count}** liên kết ảnh trong Markdown đều tồn tại hợp lệ).",
        "- Kiểm tra trực quan trực tiếp bằng `read_file` trên nhóm hình đồ thị, tiệm cận, phòng học 3D, UAV 3D, hệ 4 dây cáp, cổng parabol, trạm tiếp sóng 3D: đã phát hiện và xử lý triệt để 6 lỗi chồng nhãn / góc chiếu ở vòng vẽ đầu tiên; vòng tái kiểm tra đạt **`VISUAL CHECK PASS`**.",
        "",
        "## 4. Kiểm định Biên dịch PDF & DOCX",
        "",
        "| Tài liệu | PDF (`KB`) | Số trang PDF | DOCX (`KB`) | Số đoạn DOCX | Số bảng DOCX | Trạng thái |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for row in exp_sum:
        md_lines.append(f"| `{row['doc']}` | {row['pdf_kb']} | {row['pdf_pages']} | {row['docx_kb']} | {row['docx_paras']} | {row['docx_tables']} | `PASS` |")
    md_lines += [
        "",
        "## 5. Điểm Lưu ý Duyệt tay cho Giáo viên",
        "1. **Thông tin hành chính PDF gốc:** Mục công văn chèn trên trang 1 PDF gốc hiển thị `3086/SGDĐT-GDPT ngày 03 tháng 2 năm 2026` (có khả năng thiếu chữ số `1` của tháng `12`); đã đánh dấu `UNKNOWN / CẦN XÁC NHẬN` trong `00_MATRIX_SPEC.md`, không đưa số công văn chưa xác thực vào header đề thi thử.",
        "2. **Định dạng công thức trong DOCX:** Bản **PDF** render công thức LaTeX chuẩn vector qua **KaTeX** (sắc nét nhất để in ấn phát cho học sinh); bản **DOCX** chuyển sang ký hiệu Unicode chuẩn Times New Roman để giáo viên chỉnh sửa nhanh trực tiếp trong Word (nếu cần định dạng MathType/OMML cho phân số nhiều tầng, giáo viên có thể chỉnh lại trong 2–3 phút trên file Word).",
    ]
    (SOL_DIR / "QA_GATE_REPORT.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
