# NotebookLM Extraction Inventory — `#12a1/SN-vật lý`

- **Notebook ID:** `280c9808-3a48-4215-bd2c-9c9a24569a69`
- **Ngày trích xuất:** `2026-12-15`
- **Tổng số nguồn kiểm kê:** `36 / 36` (`100%` — không còn trang tiếp theo, `has_more = false`)
- **Nhãn xác thực:** `VERIFIED_NLM`

## 1. Phân nhóm 36 nguồn trong `#12a1/SN-vật lý`

| Nhóm | Số lượng | File nguồn trong NotebookLM | Nội dung thực tế trích xuất (`VERIFIED_NLM`) | File lưu cục bộ |
| :--- | :---: | :--- | :--- | :--- |
| **A. Ma trận PDF** | 1 | `#32` `MA TRẬN ĐỀ KIỂM TRA CUỐI HỌC KỲ I` (`b76c0ffc-...`) | PDF Trường THPT số 1 Ngô Gia Tự (Đắk Lắk), năm học 2025–2026, 45 phút: **18 TN + 4 Đ/S (16 ý) + 6 TLN = 40 câu/ý = 10đ** (`40% NB / 30% TH / 30% VD`). **Chỉ gồm Chương I Vật lí nhiệt (25%) + Chương II Khí lí tưởng (75%) — không có Chương III.** | `32_pdf_MA_TRAN_CUOI_HK1_NGO_GIA_TU_2526.md` |
| **B. Lý thuyết Chương 3 (ảnh chụp)** | 5 | `#26–#30` `IMG_2026-12-09T21-43-29..44-06.jpg` | Trang 6–10 tài liệu *"Tổng hợp lí thuyết cơ bản cần nắm – CHƯƠNG 3 – TỪ TRƯỜNG"* (ThS Nguyễn Quốc Duẩn): từ trường, từ phổ, đường sức từ dây thẳng/tròn/ống dây, lực từ, cảm ứng từ, từ thông, cảm ứng điện từ, Faraday–Lenz, dòng xoay chiều, máy biến áp, sóng điện từ. | `batchA_IMG_2026_12_09_5imgs.md` |
| **C. Đề cương Chương 3 2026–2027 (ảnh chụp)** | 25 *(24 ảnh thực, trùng 1 file `1000033228.jpg`)* | `#01–#25` `1000033208.jpg` – `1000033232.jpg` *(không có `3209`)* | • Trang 1–20: `ÔN TẬP CHƯƠNG 3 – TỪ TRƯỜNG`, **Năm học 2026–2027**, GV Nguyễn Ban Mai (Câu 1–167; khuyết đánh số Câu 43, 126): gồm TN 4 lựa chọn (Câu 1–151), Đúng–Sai (Câu 152–157), Trả lời ngắn 4 ô (Câu 158–167).<br>• 4 trang cuối (`3229–3232`): Tuyển tập câu hỏi Đúng–Sai & Trả lời ngắn Chương 3 trích từ đề Bộ GD&ĐT và Sở GD&ĐT 2025 (Câu 168–178: guitar điện, đèn pin lắc tay, micro, sạc không dây, NFC, bếp từ Đà Nẵng 2025, loa điện động Chuyên Lam Sơn 2025). | `batchB_1000033208_to_1000033215.md`<br>`batchC_1000033216_to_1000033223.md`<br>`batchC_addon_1000033224.md`<br>`batchD_1000033224_to_1000033232.md` |
| **D. Quy tắc bàn tay phải / trái / tam diện thuận** | 4 | `#31` Marathon Blog, `#33` Studocu, `#34` Gemini Chat `Quy tắc Vật lý`, `#35` Luật Minh Khuê | Hệ thống đầy đủ quy tắc nắm tay phải (dòng thẳng/tròn/ống dây), quy tắc bàn tay trái (lực từ $\vec{F}$ trên dòng điện & lực Lorentz), quy tắc bàn tay phải (chiều dòng cảm ứng thanh dẫn chuyển động), quy tắc tam diện thuận ($\vec{E}, \vec{B}, \vec{v}$ sóng điện từ và tích có hướng), cùng quy trình giải Vật lý từ nguyên lý gốc. | `31_web_...txt`, `33_web_...txt`, `34_gemini_chat_...txt`, `35_web_...txt` |
| **E. Tổng hợp công thức VL12 CT mới** | 1 | `#36` Studocu `Tổng Hợp Công Thức Vật Lý 12 (2025-2026)` | Bảng công thức tóm tắt cả 4 chương GDPT 2018: Chương I Vật lí nhiệt, Chương II Khí lí tưởng, Chương III Từ trường & Sóng điện từ, Chương IV Vật lí hạt nhân. | `36_web_Tong_Hop_Cong_Thuc_VL12_2025_2026.txt` |

## 2. Xung đột trọng yếu cần chốt trước khi sản xuất Đề thi thử (Tasks 2–5)

- **Nguồn `#32` (Ma trận PDF):** Lấy từ **THPT số 1 Ngô Gia Tự (Đắk Lắk, 2025–2026)**, phạm vi **chỉ gồm Chương 1 (25%) + Chương 2 (75%)**, **0% Chương 3**.
- **34/36 nguồn còn lại trong `#12a1/SN-vật lý` + yêu cầu nhấn mạnh của người dùng:** Tập trung cực mạnh vào **Chương 3 – Từ trường (2026–2027)**, đặc biệt là các quy tắc bàn tay phải/trái/tam diện thuận, đường sức từ ($\otimes, \odot, \vec{B}, \vec{F}, \vec{I}$), cảm ứng điện từ, dòng điện xoay chiều, sóng điện từ và ứng dụng thực tế.
- **Định dạng khung đề thi (thống nhất 100% giữa `#32` và `#01–#25`):** 3 phần chuẩn GDPT 2018 (18 câu TN 4 lựa chọn + 4 câu Đúng/Sai [16 ý] + 6 câu Trả lời ngắn tối đa 4 ký tự = 40 câu/ý = 10,0 điểm; tỷ lệ 40% NB / 30% TH / 30% VD; 45–50 phút).
