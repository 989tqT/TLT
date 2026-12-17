# 12a1 / 2627-HCMC-VL12 / CHK1 — Hệ thống Ôn tập, Đề thi & Cẩm nang Vật lí 12 (Cuối HK1, 2026–2027)

- **Cập nhật lớn (`2026-12-16` — 100% NotebookLM GV Nguyễn Ban Mai + Biến thể Đổi Dữ Kiện):**
  - Đề thi thực tế lấy **100% trong ngân hàng 178 câu gốc (`176` câu duy nhất, `1000033208.jpg`–`1000033232.jpg`)** từ NotebookLM `#12a1/SN-vật lý` và **thay đổi dữ kiện số/chiều**.
  - **Tuyến Trọng tâm (Ưu tiên số 1):**
    - `02_TONG_ON_178_CAU_GOC_NGUYEN_BAN_MAI_VA_CONG_THUC.md/.pdf`: Giải & rà soát 100% 176 câu gốc, sửa **13 lỗi bút chì/câu bỏ trống** trên ảnh chụp gốc, và bảng công thức thay số nhanh khi đổi dữ kiện.
    - **5 Đề Biến thể Đổi Dữ Kiện (`Mã 201`–`205`, `batch_20261216_NBM/`):** Bao phủ 100% toàn bộ 16 câu Đúng–Sai gốc & 11 dạng Trả lời ngắn gốc với bộ số mới, kèm **20 hình ảnh thực tế thiết bị (Wikimedia Commons) + sơ đồ 1:1 chuẩn GV Nguyễn Ban Mai `300 DPI`** (`deliverables/assets/figures/nbm_authentic/`).
  - **Tuyến Luyện mở rộng (`Mã 101`–`110`, 10 đề độc lập = 400 lệnh hỏi, 26 hình 300 DPI):** Giữ nguyên toàn vẹn để rèn tốc độ 50 phút.
- **Định danh chuẩn quốc tế:** 100% đề dùng mã **1EdTech QTI 2.1 / 3.0 `xsd:NCName`** ($\le 32$ ký tự, ISO 8601 `YYYYMMDD`, ví dụ `VL12-20261216-201-thiquocthuan`).
- **Kiểm chứng Python 100% (`PASS`):**
  - `verify_nguyen_ban_mai_178.py`: 28 câu tính toán TN + 12 câu 3D vector + 16 câu Đ/S + 11 câu TLN gốc.
  - `solve_and_verify_nbm_variants.py` + `verify_nbm_variants.py`: 5 đề biến thể `201–205` (`200` lệnh hỏi).
  - `solve_and_verify_physics.py` + `verify_matrix_spec.py`: 10 đề mở rộng `101–110` (`400` lệnh hỏi).

## Lệnh Chạy Kiểm định QA (Tái lập 100%)
```powershell
python scripts/verify_nguyen_ban_mai_178.py
python scripts/solve_and_verify_nbm_variants.py
python scripts/render_nbm_authentic_figures.py
python scripts/verify_nbm_variants.py
python scripts/solve_and_verify_physics.py
python scripts/verify_matrix_spec.py
python scripts/build_handbook_pdf.py nbm
```

> *Tùy chọn cắt trực tiếp ảnh gốc từ điện thoại:* Nếu muốn cắt pixel trực tiếp từ ảnh chụp điện thoại, chép các tệp `1000033208.jpg`–`1000033232.jpg` vào `00_ground_truth/source_images/` rồi chạy `python scripts/crop_source_figures.py`.
