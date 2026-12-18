# QA_GATE_REPORT — BÁO CÁO KIỂM ĐỊNH CHÉO GIAI ĐOẠN 5

> **Kết luận tổng thể:** **`100% PASS`** (Ma trận: `PASS` | Toán học Python: `PASS` | Hình vẽ 300 DPI + Kiểm tra trực quan: `PASS` | Xuất bản PDF/DOCX: `PASS`).

## 1. Kiểm định Khớp Ma trận & Chống Trùng lặp (16 Mã đề độc lập)

| Đề thi thử | Phần I (TN) | Phần II (Đ/S) | Phần III (TLN) | Tổng lệnh hỏi | Khớp `00_MATRIX_SPEC.md` | Trùng lặp chéo |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `03_DE_THI_THU_101.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `04_DE_THI_THU_102.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `05_DE_THI_THU_103.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `06_DE_THI_THU_104.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `07_DE_THI_THU_105.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `08_DE_THI_THU_106.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `09_DE_THI_THU_107.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `10_DE_THI_THU_108.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `11_DE_THI_THU_109.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `12_DE_THI_THU_110.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `13_DE_THI_THU_111.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `14_DE_THI_THU_112.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `15_DE_THI_THU_113.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `16_DE_CHUAN_GOC_QUANG_NINH_114.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `17_DE_CHUAN_GOC_HA_NOI_115.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |
| `18_DE_THI_THU_116.md` | 12 câu (3,0đ) | 4 câu / 16 ý (4,0đ) | 6 câu (3,0đ) | **34** | `PASS` | `0%` |

## 2. Kiểm định Toán học Tự động (Python `sympy` + `Fraction` + `Decimal`)
- `verify_matrix_spec.py`: **`PASS`** (exit code `0`, tổng điểm chính xác `10,0`, 34 lệnh hỏi, 50 tiết).
- `solve_and_verify.py` + `solve_and_verify_batch2.py` + `solve_and_verify_batch3.py`: **`PASS`** (exit code `0`, 100% đáp án A/B/C/D, 160 ý Đ/S, 60 câu TLN <= 4 ký tự, kiểm chứng kép phương sai/tâm tỉ cự/cực trị).

## 3. Kiểm định Hình vẽ (`300 DPI`) & Trực quan
- Tổng số file PNG chuẩn hóa trong `assets/figures/`: **109 hình** (100% đạt `300 DPI`, kích thước sắc nét, toàn bộ **116** liên kết ảnh trong Markdown đều tồn tại hợp lệ).
- Kiểm tra trực quan trực tiếp bằng `read_file` trên nhóm hình đồ thị, tiệm cận, phòng học 3D, UAV 3D, hệ 4 dây cáp, cổng parabol, trạm tiếp sóng 3D: đã phát hiện và xử lý triệt để 6 lỗi chồng nhãn / góc chiếu ở vòng vẽ đầu tiên; vòng tái kiểm tra đạt **`VISUAL CHECK PASS`**.

## 4. Kiểm định Biên dịch PDF & DOCX

| Tài liệu | PDF (`KB`) | Số trang PDF | DOCX (`KB`) | Số đoạn DOCX | Số bảng DOCX | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT` | 424.6 | 5 | 279.0 | 91 | 1 | `PASS` |
| `02_BO_CHUYEN_DE_TU_LUYEN_3_TANG` | 271.6 | 5 | 39.8 | 117 | 2 | `PASS` |
| `03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217` | 270.2 | 4 | 39.2 | 46 | 1 | `PASS` |
| `03_DE_THI_THU_101` | 391.3 | 7 | 311.2 | 117 | 4 | `PASS` |
| `04_DE_THI_THU_102` | 370.9 | 7 | 268.3 | 119 | 5 | `PASS` |
| `05_DE_THI_THU_103` | 449.0 | 8 | 361.4 | 122 | 4 | `PASS` |
| `06_DE_THI_THU_104` | 422.9 | 8 | 317.5 | 119 | 4 | `PASS` |
| `07_DE_THI_THU_105` | 421.1 | 7 | 314.0 | 119 | 5 | `PASS` |
| `08_DE_THI_THU_106` | 328.6 | 6 | 178.9 | 113 | 5 | `PASS` |
| `09_DE_THI_THU_107` | 373.0 | 7 | 234.0 | 113 | 4 | `PASS` |
| `10_DE_THI_THU_108` | 359.1 | 6 | 235.0 | 114 | 4 | `PASS` |
| `11_DE_THI_THU_109` | 357.0 | 7 | 189.3 | 113 | 5 | `PASS` |
| `12_DE_THI_THU_110` | 348.6 | 6 | 186.6 | 113 | 5 | `PASS` |
| `13_DE_THI_THU_111` | 390.3 | 7 | 292.2 | 118 | 4 | `PASS` |
| `14_DE_THI_THU_112` | 365.4 | 7 | 264.0 | 119 | 5 | `PASS` |
| `15_DE_THI_THU_113` | 346.1 | 7 | 249.4 | 118 | 5 | `PASS` |
| `16_DE_CHUAN_GOC_QUANG_NINH_114` | 366.0 | 7 | 216.7 | 114 | 4 | `PASS` |
| `17_DE_CHUAN_GOC_HA_NOI_115` | 358.1 | 7 | 221.2 | 117 | 3 | `PASS` |
| `18_DE_THI_THU_116` | 398.2 | 7 | 279.1 | 116 | 3 | `PASS` |
| `06_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103` | 414.0 | 7 | 42.0 | 133 | 3 | `PASS` |
| `07_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105` | 311.3 | 4 | 39.9 | 84 | 3 | `PASS` |
| `08_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110` | 428.3 | 6 | 40.9 | 90 | 3 | `PASS` |
| `09_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN` | 384.2 | 5 | 40.3 | 77 | 3 | `PASS` |
| `10_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN` | 368.1 | 4 | 39.7 | 91 | 3 | `PASS` |
| `HANDBOOK_TOAN12_HK1_FULL` | 1014.8 | 14 | 833.3 | 154 | 4 | `PASS` |

## 5. Điểm Lưu ý Duyệt tay cho Giáo viên
1. **Thông tin hành chính PDF gốc:** Mục công văn chèn trên trang 1 PDF gốc hiển thị `3086/SGDĐT-GDPT ngày 03 tháng 2 năm 2026` (có khả năng thiếu chữ số `1` của tháng `12`); đã đánh dấu `UNKNOWN / CẦN XÁC NHẬN` trong `00_MATRIX_SPEC.md`, không đưa số công văn chưa xác thực vào header đề thi thử.
2. **Định dạng công thức trong DOCX:** Bản **PDF** render công thức LaTeX chuẩn vector qua **KaTeX** (sắc nét nhất để in ấn phát cho học sinh); bản **DOCX** chuyển sang ký hiệu Unicode chuẩn Times New Roman để giáo viên chỉnh sửa nhanh trực tiếp trong Word (nếu cần định dạng MathType/OMML cho phân số nhiều tầng, giáo viên có thể chỉnh lại trong 2–3 phút trên file Word).
