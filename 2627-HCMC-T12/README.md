# 2627-HCMC-T12 — Hệ thống Nghiên cứu, Tiên tri & Tạo đề Tự động Toán 12 HK1 (Sở GD&ĐT TP.HCM / BR-VT)

- **Năm học mục tiêu:** `2026 – 2027` (Cuối Học kì I — Chương trình GDPT 2018, Bộ SGK **Kết nối tri thức với cuộc sống (KNTT)**)
- **Đơn vị chuẩn tham chiếu:** Sở Giáo dục và Đào tạo Thành phố Hồ Chí Minh (gồm khu vực TP.HCM & Bà Rịa – Vũng Tàu)
- **Ngày cập nhật mới nhất:** `2026-12-18`
- **Trạng thái kiểm định:** Ma trận (`100% PASS`) | Toán học Python + Wolfram Cloud (`100% PASS` — 16 đề `101–116`, gồm Batch 4 `111–114` Sở Quảng Ninh & Batch 5 `115–116` Sở Hà Nội `1205`) | Kỹ thuật máy tính (`100% PASS`) | Hình vẽ 300 DPI (`109 hình PASS`) | Tem định danh QTI 3.0 `xs:NCName` (`18/18 PASS`) | Xuất bản PDF & DOCX (`25/25 PASS`)
- **Ghi chú bố cục:** Toàn bộ học liệu, nghiên cứu, mã kiểm chứng và sản phẩm Cuối Học kì I được gom chuẩn trong `2627-HCMC-T12/CHK1/` (sẵn sàng mở rộng song song cho `CHK2/` hoặc `TNTHPT/`).

---

## Sơ đồ Cây Thư mục Chuẩn

```text
2627-HCMC-T12/
├── README.md                                      # Tài liệu tổng quan dự án & lệnh kiểm định
└── CHK1/                                          # Toàn bộ không gian Toán 12 Cuối Học kì I
    ├── 00_ground_truth/                           # Ma trận & đặc tả gốc (Single Source of Truth)
    │   ├── source_pdfs/                           # Lưu bản PDF gốc của Sở GD&ĐT (read-only)
    │   └── 00_MATRIX_SPEC.md                      # Ma trận 34 lệnh hỏi, 10 điểm đã chuẩn hóa & verify
    ├── research/                                  # Kho nghiên cứu tích lũy theo từng ngày (YYYYMMDD)
    │   ├── 20261215/                              # Day 1: 30 nguồn web + 11 tệp nguồn PDF/DOCX người dùng nhập
    │   └── 20261216/                              # Day 2: Nâng cấp 4 trường trọng điểm TP.HCM (S15, S16, S19, S20) -> Batch 3 (106–110)
    ├── knowledge_base/                            # Tri thức hợp nhất xuyên suốt dự án
    │   ├── MASTER_CORPUS_CATALOG.md               # Danh mục tổng hợp 30 nguồn đề 2024–2027
    │   ├── TREND_AND_PREDICTION.md                # Xếp hạng xác suất HIGH/MEDIUM/LOW theo từng ô ma trận
    │   ├── APPLIED_CONTEXTS_AND_TRAPS.md          # Kho ngữ cảnh thực tế & 12 bẫy tư duy kinh điển
    │   ├── EXAM_BLUEPRINT.md                      # Khung bố cục đề thi chuẩn Sở TP.HCM
    │   └── CALCULATOR_MASTERY_580_799.md          # Nghiên cứu đột phá Casio fx-580VN X & Flexio Fx-799VN
    ├── scripts/                                   # Công cụ Python kiểm chứng & dựng hình tái lập 100%
    │   ├── verify_matrix_spec.py                  # Kiểm chứng tổng điểm, lệnh hỏi & quy ước Ma trận
    │   ├── solve_and_verify.py                    # Giải & kiểm chứng kép toàn bộ ngân hàng câu hỏi (SymPy)
    │   ├── verify_calculator_techniques.py        # Kiểm chứng toán học mọi combo bấm máy & ngoại lệ
    │   ├── render_figures.py                      # Sinh toàn bộ 28 hình vẽ 300 DPI bằng Matplotlib
    │   ├── export_pdf_docx.py                     # Biên dịch MD -> PDF (KaTeX) & DOCX
    │   └── run_phase5_qa_gate.py                  # Cổng kiểm định tự động toàn dự án
    └── deliverables/                              # Sản phẩm bàn giao (MD + PDF + DOCX)
        ├── 01_review_outlines/                    # Đề cương ôn tập tổng hợp
        ├── 02_topic_drills/                       # Bộ chuyên đề tự luyện 3 tầng (NB-TH / VD / VDC)
        ├── 03_mock_exams/                         # Bộ 10 đề thi thử độc lập chuẩn Sở (0% trùng lặp)
        │   ├── batch_20261215/                    # Batch 1: Mã đề 101, 102, 103
        │   └── batch_20261216/                    # Batch 2–3: Mã đề 104, 105, 106, 107, 108, 109, 110
        ├── 04_solutions_and_qa/                   # Đáp án, lời giải chi tiết (101–110), verified_bank*.json, QA report
        ├── 05_master_handbook/                    # Cẩm nang tổng hợp Master (HANDBOOK_TOAN12_HK1_FULL.md/.pdf/.docx)
        └── assets/figures/                        # Kho 68 hình vẽ PNG sắc nét 300 DPI
```

---

## Lệnh Kiểm định Nhanh

```powershell
python 2627-HCMC-T12/CHK1/scripts/verify_matrix_spec.py
python 2627-HCMC-T12/CHK1/scripts/solve_and_verify.py
python 2627-HCMC-T12/CHK1/scripts/verify_calculator_techniques.py
python 2627-HCMC-T12/CHK1/scripts/run_phase5_qa_gate.py
```
