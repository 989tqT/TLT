# 00_MATRIX_SPEC — MA TRẬN & BẢN ĐẶC TẢ CHUẨN HÓA (TOÁN 12 — CUỐI HK1)

> **Trạng thái kiểm chứng:** `VERIFIED_PDF` (trích xuất trực tiếp 100% từ ảnh & OCR 5 trang PDF đính kèm; toàn bộ tổng điểm, số lệnh hỏi, tỷ lệ % và phân bổ tiết đã kiểm chứng bằng Python tại [`verify_matrix_spec.py`](../scripts/verify_matrix_spec.py) — kết quả `PASS`).

---

## 1. Thông tin Hành chính & Phạm vi Văn bản

| Thuộc tính | Giá trị trích từ PDF gốc | Trạng thái / Ghi chú thẩm định |
| :--- | :--- | :--- |
| **Đơn vị ban hành (con dấu đỏ)** | Sở Giáo dục và Đào tạo Thành phố Hồ Chí Minh | `VERIFIED_PDF` (đọc từ con dấu tròn đỏ trang 1) |
| **Tên văn bản** | PHỤ LỤC 7 — HƯỚNG DẪN KIỂM TRA ĐỊNH KÌ CUỐI HỌC KÌ I MÔN TOÁN LỚP 12, NĂM HỌC 2026 - 2027 | `VERIFIED_PDF` |
| **Số công văn & ngày ban hành** | In chèn chữ nghiêng trên ảnh: `3086` / `SGDĐT-GDPT`, `ngày 03 tháng 2 năm 2026` (OCR bỏ sót các chữ số chèn) | `UNKNOWN / CẦN XÁC NHẬN` — `tháng 2 năm 2026` có dấu hiệu in chèn bị lệch/thiếu chữ số (có thể là `tháng 12 năm 2026` hoặc công văn khung đầu năm); giữ nguyên ghi nhận trực quan, không tự sửa |
| **Căn cứ cấu trúc** | `Theo CV 764/QĐ-BGDĐT` (nguyên văn PDF) | `VERIFIED_PDF` (lưu ý: văn bản thực tế của Bộ GD&ĐT là **Quyết định số 764/QĐ-BGDĐT** ngày 08/03/2024) |
| **Khối lớp / Học kì / Môn** | Toán lớp 12 — Cuối Học kì I — Năm học 2026 - 2027 (GDPT 2018) | `VERIFIED_PDF` |
| **Thời gian làm bài** | **90 phút** *(không ghi trong PDF, đã xác nhận bởi người dùng theo chuẩn THPT)* | `CONFIRMED_USER` |
| **Bộ SGK tham chiếu** | **Kết nối tri thức với cuộc sống (KNTT)** — Toán 12 Tập 1 (GDPT 2018) | `CONFIRMED_USER` |
| **Quy ước làm tròn TLN** | Chuẩn QĐ 764/QĐ-BGDĐT (tối đa 4 ký tự gồm dấu `-` và dấu `,`, làm tròn rõ từng câu) | `CONFIRMED_STANDARD` |
| **Mục tiêu sản xuất (GĐ 4)** | 1 Đề cương tổng hợp + 1 Bộ chuyên đề 3 tầng + 3 Đề thi thử độc lập (Mã đề `101`, `102`, `103`) kèm lời giải chi tiết | `CONFIRMED_USER` |
| **Định dạng xuất bản** | Markdown + Hình vẽ PNG `300 DPI` (Python) + Bản biên dịch **PDF** & **DOCX** | `CONFIRMED_USER` |

---

## 2. Cấu trúc Đề thi & Thang điểm

### 2.1. Phân bổ theo Định dạng Câu hỏi

| Phần | Định dạng | Số câu | Số lệnh hỏi | Điểm / câu | Tổng điểm | Tỷ trọng |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Phần I (TN)** | Trắc nghiệm nhiều lựa chọn (4 phương án A, B, C, D) | 12 | 12 | 0,25 đ | **3,0 đ** | 30% |
| **Phần II (Đ/S)** | Trắc nghiệm Đúng / Sai (mỗi câu 4 ý a, b, c, d) | 4 | 16 | 1,00 đ | **4,0 đ** | 40% |
| **Phần III (TLN)** | Trắc nghiệm Trả lời ngắn | 6 | 6 | 0,50 đ | **3,0 đ** | 30% |
| **TỔNG CỘNG** | **3 phần** | **22 câu** | **34 lệnh hỏi** | — | **10,0 đ** | **100%** |

> **Xác minh thang điểm lũy tiến Phần II (Đ/S):** PDF không in tường minh thang điểm từng mức đúng (1/2/3/4 ý), nhưng bảng **Mức độ nhận thức** ở trang 1 chỉ khớp chính xác tuyệt đối khi áp dụng thang điểm lũy tiến QĐ 764/QĐ-BGDĐT:
> - Đúng **1 ý**: `0,10 đ` | Đúng **2 ý**: `0,25 đ` | Đúng **3 ý**: `0,50 đ` | Đúng **4 ý**: `1,00 đ`.
> - Kiểm chứng biên theo từng câu Đ/S trong Bản đặc tả:
>   - Câu 1 & Câu 4 (`NB, NB, TH, TH`): 2 NB = `0,25 đ`; +2 TH = `+0,75 đ`.
>   - Câu 2 & Câu 3 (`NB, NB, TH, VD`): 2 NB = `0,25 đ`; +1 TH = `+0,25 đ`; +1 VD = `+0,50 đ`.
>   - Cộng 4 câu: NB = `4 × 0,25 = 1,0 đ` (8 ý); TH = `0,75 + 0,25 + 0,25 + 0,75 = 2,0 đ` (6 ý); VD = `0,50 + 0,50 = 1,0 đ` (2 ý); VDC = `0 đ` (0 ý) → **Khớp 100% bảng trang 1**.

### 2.2. Phân bổ theo Chương & Số tiết

| Chương | Tên chương | Số tiết (% PPCT) | Phần I (TN) | Phần II (Đ/S) | Phần III (TLN) | Tổng điểm | Tỷ trọng điểm |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Chương I** | Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số | 24 tiết (~48%) | 6 câu (1,50 đ) | 2 câu (2,00 đ) | 3 câu (1,50 đ) | **5,00 đ** | **50,0%** |
| **Chương II** | Vectơ và hệ trục tọa độ trong không gian | 14 tiết (~28%) | 3 câu (0,75 đ) | 1 câu (1,00 đ) | 2 câu (1,00 đ) | **2,75 đ** | **27,5%** |
| **Chương III** | Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm | 12 tiết (~24%) | 3 câu (0,75 đ) | 1 câu (1,00 đ) | 1 câu (0,50 đ) | **2,25 đ** | **22,5%** |
| **TỔNG** | **3 Chương (9 Đơn vị kiến thức)** | **50 tiết (100%)** | **12 câu (3,00 đ)** | **4 câu (4,00 đ)** | **6 câu (3,00 đ)** | **10,00 đ** | **100,0%** |

### 2.3. Phân bổ theo Mức độ Nhận thức

| Mức độ nhận thức | Phần I (TN) | Phần II (Đ/S) | Phần III (TLN) | Tổng số câu / ý | Điểm thực tế | Tỉ lệ (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Nhận biết (NB)** | 10 câu (2,5 đ) | 8 ý (1,0 đ) | 0 câu (0 đ) | 18 | 3,5 điểm | 35% |
| **Thông hiểu (TH)** | 2 câu (0,5 đ) | 6 ý (2,0 đ) | 3 câu (1,5 đ) | 11 | 4,0 điểm | 40% |
| **Vận dụng (VD)** | 0 câu (0 đ) | 2 ý (1,0 đ) | 1 câu (0,5 đ) | 3 | 1,5 điểm | 15% |
| **Vận dụng cao (VDC)** | 0 câu (0 đ) | 0 ý (0 đ) | 2 câu (1,0 đ) | 2 | 1,0 điểm | 10% |
| **TỔNG CỘNG** | **12 câu (3,0 đ)** | **16 ý (4,0 đ)** | **6 câu (3,0 đ)** | **34 lệnh hỏi** | **10,0 điểm** | **100%** |

---

## 3. Bản Đặc tả Chi tiết (Trích xuất 100% nguyên bản từ Trang 2–5)

| TT | Chương | Nội dung / Đơn vị kiến thức | Yêu cầu cần đạt (Mức độ đánh giá) | Phần I (TN) | Phần II (Đ/S) *(gộp theo chương)* | Phần III (TLN) *(gộp theo chương)* | Điểm đơn vị |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **1** | **Chương I**<br>Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số<br>*(24 tiết ~ 48%)* | **1.1.** Tính đơn điệu và cực trị của hàm số | • **NB:** Nhận biết khoảng đồng biến, nghịch biến, điểm cực trị qua BBT hoặc đồ thị.<br>• **TH:** Tính giá trị biểu thức cực trị của hàm bậc ba, phân thức.<br>• **VD:** Bài toán thực tiễn | `C1 (NB)`<br>`C2 (NB)`<br>`C11 (TH)` | **Câu 1:**<br>`1a (NB)`<br>`1b (NB)`<br>`1c (TH)`<br>`1d (TH)`<br><br>**Câu 2:**<br>`2a (NB)`<br>`2b (NB)`<br>`2c (TH)`<br>`2d (VD)` | `C1 (TH)`<br>`C2 (VD)`<br>`C3 (VDC)` | **1,75** |
| **2** | *(nt)* | **1.2.** Giá trị lớn nhất và giá trị nhỏ nhất của hàm số | • **NB:** Nhận biết GTLN, GTNN của hàm số trên đoạn từ BBT hoặc đồ thị.<br>• **TH:** Tìm GTLN, GTNN của hàm số trên một đoạn hoặc khoảng cho trước.<br>• **VD:** Bài toán thực tiễn | `C3 (NB)` | *(gộp chung Chương I)* | *(gộp chung Chương I)* | **1,0** |
| **3** | *(nt)* | **1.3.** Đường tiệm cận của đồ thị hàm số | • **NB:** Xác định tiệm cận đứng, ngang, xiên từ BBT hoặc công thức hàm phân thức.<br>• **TH:** Tìm tham số để đồ thị có đường tiệm cận thỏa mãn điều kiện cho trước. | `C4 (NB)` | *(gộp chung Chương I)* | *(gộp chung Chương I)* | **0,75** |
| **4** | *(nt)* | **1.4.** Khảo sát sự biến thiên và vẽ đồ thị; Ứng dụng thực tiễn | • **NB:** Nhận dạng bảng biến thiên, đồ thị của hàm đa thức bậc ba, hàm phân thức.<br>• **VD:** Thiết lập hàm số mô tả bài toán tối ưu trong kinh tế, kĩ thuật (chi phí, lợi nhuận, thể tích).<br>• **VDC:** Giải quyết bài toán tối ưu thực tiễn; bài toán kết hợp hình học. | `C5 (NB)` | *(gộp chung Chương I)* | *(gộp chung Chương I)* | **1,5** |
| **5** | **Chương II**<br>Vectơ và hệ trục tọa độ trong không gian<br>*(14 tiết ~ 28%)* | **2.1.** Vectơ trong không gian | • **NB:** Thực hiện phép cộng, trừ, nhân vectơ với một số; xác định góc, tích vô hướng cơ bản trong không gian. | `C6 (NB)` | **Câu 3:**<br>`3a (NB)`<br>`3b (NB)`<br>`3c (TH)`<br>`3d (VD)` | `C4 (TH)`<br>`C5 (VDC)` | **0,5** |
| **6** | *(nt)* | **2.2.** Hệ trục tọa độ trong không gian $Oxyz$ | • **NB:** Xác định tọa độ điểm, tọa độ vectơ, hình chiếu vuông góc trong $Oxyz$.<br>• **TH:** Tìm tọa độ điểm thỏa mãn điều kiện hình học (hình bình hành, trọng tâm, chia đoạn thẳng). | `C7 (NB)` | *(gộp chung Chương II)* | *(gộp chung Chương II)* | **1,25** |
| **7** | *(nt)* | **2.3.** Biểu thức tọa độ của các phép toán vectơ | • **TH:** Tính độ dài vectơ, tích vô hướng, góc giữa hai vectơ bằng tọa độ.<br>• **VD:** Ứng dụng tọa độ vectơ tính lực, vị trí vật thể hoặc góc trong mô hình thực tế 3D.<br>• **VDC:** Bài toán thực tiễn, mô hình hóa. Cực trị độ dài tổng/hiệu vectơ trong không gian $Oxyz$, *(nguyên văn có dấu phẩy cuối)* | `C12 (TH)` | *(gộp chung Chương II)* | *(gộp chung Chương II)* | **1,0** |
| **8** | **Chương III**<br>Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm<br>*(12 tiết ~ 24%)* | **3.1.** Khoảng biến thiên và khoảng tứ phân vị | • **NB:** Xác định cỡ mẫu $n$, giá trị đại diện, tính khoảng biến thiên $R$ và xác định nhóm chứa tứ phân vị $Q_1, Q_3$.<br>• **TH:** Tính chính xác tứ phân vị $Q_1, Q_3$ và khoảng tứ phân vị $\Delta_Q$ từ bảng tần số ghép nhóm. | `C8 (NB)`<br>`C9 (NB)` | **Câu 4:**<br>`4a (NB)`<br>`4b (NB)`<br>`4c (TH)`<br>`4d (TH)` | `C6 (TH)` | **1,25** |
| **9** | *(nt)* | **3.2.** Phương sai và độ lệch chuẩn | • **NB:** Nhận biết công thức và ý nghĩa của phương sai $s^2$, độ lệch chuẩn $s$ của mẫu số liệu ghép nhóm.<br>• **TH:** Tính phương sai $s^2$ hoặc độ lệch chuẩn $s$ của mẫu số liệu ghép nhóm cho trước. | `C10 (NB)` | *(gộp chung Chương III)* | *(gộp chung Chương III)* | **1,0** |
| **TỔNG** | **3 Chương** | **9 Đơn vị kiến thức** | — | **12 câu (3,0 đ)** | **4 câu (4,0 đ)** | **6 câu (3,0 đ)** | **10,0** |

---

## 4. Ràng buộc Cấu trúc & Quy ước Phân bổ Điểm Đơn vị (Phát hiện từ Kiểm định Toán học)

1. **Thứ tự đánh số câu hỏi cứng (Hard-coded IDs trong PDF):**
   - **Phần I (TN):** `C1`–`C10` là 10 câu **NB** xếp theo đúng thứ tự đơn vị kiến thức (`1.1 → 3.2`); `C11 (TH, 1.1)` và `C12 (TH, 2.3)` đặt ở cuối Phần I.
   - **Phần II (Đ/S):**
     - `Câu 1` (Chương I): `1a (NB), 1b (NB), 1c (TH), 1d (TH)`
     - `Câu 2` (Chương I): `2a (NB), 2b (NB), 2c (TH), 2d (VD)`
     - `Câu 3` (Chương II): `3a (NB), 3b (NB), 3c (TH), 3d (VD)`
     - `Câu 4` (Chương III): `4a (NB), 4b (NB), 4c (TH), 4d (TH)`
   - **Phần III (TLN):**
     - `C1 (TH)` — Chương I | `C2 (VD)` — Chương I | `C3 (VDC)` — Chương I
     - `C4 (TH)` — Chương II | `C5 (VDC)` — Chương II
     - `C6 (TH)` — Chương III *(Chương III không có câu VD/VDC nào trong toàn đề)*.

2. **Phát hiện quy ước tính điểm cột "Điểm" trong Bản đặc tả (đã chứng minh bằng Python):**
   - Trong khi **Bảng Mức độ nhận thức (Trang 1)** quy đổi điểm Phần II theo **thang lũy tiến QĐ 764** (`0,1 / 0,25 / 0,5 / 1,0`), cột **Điểm đơn vị (Trang 2–5)** sử dụng **trọng số danh nghĩa `0,25 đ / ý Đ/S`** và `0,50 đ / câu TLN` để chia ngân sách điểm giữa các đơn vị kiến thức trong cùng một chương.
   - **Bằng chứng định lượng tại Chương II:**
     - Phần điểm còn lại sau Phần I: `2.1` còn `0,25 đ`; `2.2` còn `1,00 đ`; `2.3` còn `0,75 đ`.
     - Nếu tính theo điểm biên lũy tiến (`3d VD = 0,50 đ` + `C5 VDC = 0,50 đ`), riêng đơn vị `2.3` đã tốn `1,00 đ > 0,75 đ` (mâu thuẫn).
     - Khi tính theo trọng số danh nghĩa `0,25 đ / ý Đ/S`:
       - `2.1` (`0,50 đ`) = `C6 (NB, 0,25)` + 1 ý NB (`3a`, `0,25`) — khớp chính xác yêu cầu chỉ có mức NB.
       - `2.2` (`1,25 đ`) = `C7 (NB, 0,25)` + `3b (NB, 0,25)` + `3c (TH, 0,25)` + `C4 (TH, 0,50)` — khớp chính xác yêu cầu NB + TH.
       - `2.3` (`1,00 đ`) = `C12 (TH, 0,25)` + `3d (VD, 0,25)` + `C5 (VDC, 0,50)` — khớp chính xác yêu cầu TH + VD + VDC.
   - **Ánh xạ ngân sách còn lại sau Phần I cho toàn đề:**
     - **Chương I:** `1.1` (`1,00 đ`), `1.2` (`0,75 đ`), `1.3` (`0,50 đ`), `1.4` (`1,25 đ`) ← phân bổ từ 8 ý Đ/S (`2,00 đ`) + `C1(TH), C2(VD), C3(VDC)` (`1,50 đ`). Trong đó `1.4` bắt buộc giữ `C3 (VDC)` và bài toán tối ưu thực tiễn (`C2 VD` và/hoặc `2d VD`).
     - **Chương II:** phân bổ duy nhất như chứng minh trên.
     - **Chương III:** `3.1` (`0,75 đ`), `3.2` (`0,75 đ`) ← phân bổ từ 4 ý Đ/S `Câu 4` (`1,00 đ`) + `C6 (TH)` (`0,50 đ`), chia thành `(3 ý Đ/S = 0,75)` và `(1 ý Đ/S + C6 = 0,75)` linh hoạt giữa `3.1` và `3.2`.

3. **Giới hạn phạm vi Chương trình (Anti-Drift Gate):**
   - **ĐÚNG phạm vi:** Toàn bộ Tập 1 Toán 12 GDPT 2018 (Chương I: Ứng dụng đạo hàm; Chương II: Vectơ & tọa độ $Oxyz$; Chương III: Số đặc trưng đo mức độ phân tán mẫu ghép nhóm).
   - **NGOÀI phạm vi (cấm lọt vào đề):** Nguyên hàm – Tích phân, Phương trình mặt phẳng / đường thẳng / mặt cầu trong $Oxyz$, Xác suất có điều kiện / Công thức Bayes (thuộc Học kì II).

---

## 5. Nhật ký Kiểm chứng Tự động (Giai đoạn 1)

- Script kiểm chứng: [`scripts/verify_matrix_spec.py`](../scripts/verify_matrix_spec.py)
- Kết quả thực thi (`Python 3.14.6`):
  - `status`: **`PASS`**
  - `total_score`: `10.0` (kiểm bằng `fractions.Fraction`, sai số `0`)
  - `total_commands`: `34` (`NB: 18`, `TH: 11`, `VD: 3`, `VDC: 2`)
  - `cognitive_points`: `NB: 3.5 (35%)`, `TH: 4.0 (40%)`, `VD: 1.5 (15%)`, `VDC: 1.0 (10%)`
  - `lessons_total`: `50` (`Ch1: 24`, `Ch2: 14`, `Ch3: 12`)
  - `unit_residual_after_part_i`: `1.1: 1.0`, `1.2: 0.75`, `1.3: 0.5`, `1.4: 1.25`, `2.1: 0.25`, `2.2: 1.0`, `2.3: 0.75`, `3.1: 0.75`, `3.2: 0.75`
