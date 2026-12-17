# 03_EXAM_BLUEPRINT — KHUNG THIẾT KẾ CHUẨN ĐỀ THẬT SỞ GD&ĐT TP.HCM (KNTT — 2026–2027)

> **Chuẩn đối chiếu:** 100% bám sát [`00_MATRIX_SPEC.md`](../00_ground_truth/00_MATRIX_SPEC.md) (Sở GD&ĐT TP.HCM — Phụ lục 7) & [`TREND_AND_PREDICTION.md`](TREND_AND_PREDICTION.md).
> **Đảm bảo kỹ thuật:** 3 đề thi thử độc lập (**Mã đề `101`, `102`, `103`**) khớp ma trận 100% tới từng câu/ý, **0% trùng lặp bài toán hoặc hàm số**, 100% nghiệm & phương án nhiễu kiểm chứng bằng Python trước khi xuất bản, 100% hình vẽ dựng bằng mã Python `matplotlib` (`300 DPI`).

---

## 1. Quy chuẩn Hành chính & Trình bày Bố cục Đề thi Thật

### 1.1. Đầu trang (Header chuẩn Sở GD&ĐT TP.HCM)
```text
SỞ GIÁO DỤC VÀ ĐÀO TẠO THÀNH PHỐ HỒ CHÍ MINH          ĐỀ KIỂM TRA CUỐI HỌC KÌ I
          [ĐỀ THI THỬ CHUẨN MA TRẬN]                      NĂM HỌC 2026 – 2027
             (Đề thi gồm ... trang)                        MÔN: TOÁN – LỚP 12
                                                   Thời gian làm bài: 90 phút
                                                   (Không kể thời gian phát đề)
--------------------------------------------------------------------------------
Họ và tên thí sinh: ...........................................   Mã đề: 10X
Số báo danh: ..................................................
```

### 1.2. Hướng dẫn Quy ước Làm bài & Làm tròn (In rõ đầu từng phần)
- **PHẦN I (3,0 điểm):** Câu trắc nghiệm nhiều phương án lựa chọn (từ Câu 1 đến Câu 12). Mỗi câu hỏi thí sinh chỉ chọn một phương án (0,25 điểm/câu).
- **PHẦN II (4,0 điểm):** Câu trắc nghiệm đúng sai (từ Câu 1 đến Câu 4). Trong mỗi ý a), b), c), d) ở mỗi câu, thí sinh chọn Đúng hoặc Sai. *(Thang điểm QĐ 764: 1 ý đúng = 0,1đ; 2 ý = 0,25đ; 3 ý = 0,5đ; 4 ý = 1,0đ).*
- **PHẦN III (3,0 điểm):** Câu trắc nghiệm trả lời ngắn (từ Câu 1 đến Câu 6). Thí sinh chỉ ghi kết quả số (tối đa 4 ký tự gồm dấu âm `-` và dấu phẩy `,`, không ghi đơn vị đo; tuân thủ đúng yêu cầu làm tròn ở cuối mỗi câu; 0,5 điểm/câu).
- **Quy ước SGK (KNTT):** Nửa khoảng viết dạng $[a; b)$, phân cách thập phân bằng dấu phẩy `,` trong văn bản tiếng Việt; phương sai mẫu ghép nhóm chia cho $n$.

---

## 2. Bản đồ Phân bổ Chi tiết 3 Đề thi Thử Độc lập (Mã đề `101`, `102`, `103`)

Mọi ô dưới đây thỏa mãn tuyệt đối:
- **Chương I:** `6 TN + 2 Đ/S + 3 TLN = 5,00 đ` (`1.1: 1,75đ`, `1.2: 1,00đ`, `1.3: 0,75đ`, `1.4: 1,50đ`)
- **Chương II:** `3 TN + 1 Đ/S + 2 TLN = 2,75 đ` (`2.1: 0,50đ`, `2.2: 1,25đ`, `2.3: 1,00đ`)
- **Chương III:** `3 TN + 1 Đ/S + 1 TLN = 2,25 đ` (`3.1: 1,25đ`, `3.2: 1,00đ`)
- **Mức độ:** `NB = 18 lệnh (3,5đ)`, `TH = 11 lệnh (4,0đ)`, `VD = 3 lệnh (1,5đ)`, `VDC = 2 lệnh (1,0đ)`.

### 2.1. PHẦN I — 12 Câu Trắc nghiệm 4 Lựa chọn (3,0 điểm)

| Câu | ĐVKT | Mức | Mã đề `101` | Mã đề `102` | Mã đề `103` | Hình vẽ (`300 DPI`) |
| :---: | :---: | :---: | :--- | :--- | :--- | :---: |
| **C1** | 1.1 | NB | Khoảng đồng biến từ BBT hàm bậc 3 | Khoảng nghịch biến từ đồ thị hàm bậc 3 *(hình)* | Khoảng đồng biến từ bảng xét dấu $f'(x)$ (có nghiệm kép!) | Đề 102 (`fig_e102_c1.png`) |
| **C2** | 1.1 | NB | Giá trị cực tiểu từ đồ thị hàm bậc 3 *(hình)* | Điểm cực đại từ BBT hàm phân thức bậc 2/bậc 1 | Số điểm cực trị từ đồ thị $f'(x)$ *(hình — bẫy $f'$)* | Đề 101 (`fig_e101_c2.png`), Đề 103 (`fig_e103_c2.png`) |
| **C3** | 1.2 | NB | GTLN của hàm số trên $[-2; 3]$ từ đồ thị *(hình)* | GTNN của hàm số trên $[-1; 4]$ từ BBT | Tổng $M + m$ trên $[0; 4]$ từ đồ thị *(hình)* | Đề 101 (`fig_e101_c3.png`), Đề 103 (`fig_e103_c3.png`) |
| **C4** | 1.3 | NB | Tiệm cận đứng & ngang của hàm $y = \frac{ax+b}{cx+d}$ | Tiệm cận xiên của hàm $y = \frac{ax^2+bx+c}{dx+e}$ | Đọc tiệm cận đứng và ngang từ BBT (có 2 giới hạn ngang khác nhau) | — |
| **C5** | 1.4 | NB | Nhận dạng đồ thị hàm bậc 3 *(hình)* | Nhận dạng đồ thị hàm phân thức bậc 1/bậc 1 *(hình)* | Nhận dạng đồ thị hàm phân thức bậc 2/bậc 1 *(hình)* | 3 hình (`fig_e101_c5`, `fig_e102_c5`, `fig_e103_c5`) |
| **C6** | 2.1 | NB | Quy tắc hình hộp tìm tổng 3 vectơ *(hình)* | Góc giữa hai vectơ trong hình lập phương *(bẫy ngược gốc — hình)* | Đẳng thức vectơ trọng tâm tứ diện / hình chóp *(hình)* | 3 hình (`fig_e101_c6`, `fig_e102_c6`, `fig_e103_c6`) |
| **C7** | 2.2 | NB | Hình chiếu vuông góc của điểm $M$ lên mặt phẳng $(Oxz)$ | Tọa độ điểm $A$ từ $\overrightarrow{OA} = a\vec{i}+b\vec{j}+c\vec{k}$ | Tọa độ điểm đối xứng qua trục $Oy$ và tọa độ $\overrightarrow{AB}$ | — |
| **C8** | 3.1 | NB | Khoảng biến thiên $R$ có **bẫy nhóm đầu/cuối tần số $0$** | Cỡ mẫu $n$ và giá trị đại diện nhóm thứ 3 | Khoảng biến thiên $R$ của bảng nhiệt độ Vũng Tàu (độ dài nhóm không bằng 10) | — |
| **C9** | 3.1 | NB | Xác định nhóm chứa tứ phân vị $Q_3$ | Xác định nhóm chứa tứ phân vị $Q_1$ | Nhận biết công thức tính $Q_1$ từ nhóm chứa $Q_1$ | — |
| **C10** | 3.2 | NB | Tính độ lệch chuẩn $s$ khi biết phương sai $s^2$ | So sánh ý nghĩa độ phân tán 2 danh mục đầu tư qua $s$ | Nhận biết công thức phương sai $s^2$ mẫu ghép nhóm (bẫy chia $n-1$) | — |
| **C11** | 1.1 | TH | Tính $y_{CĐ} - 2y_{CT}$ của hàm bậc 3 cụ thể | Tính khoảng cách giữa 2 điểm cực trị của hàm bậc 2/bậc 1 | Tính $x_{CĐ}^2 + x_{CT}^2$ của hàm bậc 3 cụ thể | — |
| **C12** | 2.3 | TH | Tính $\cos(\vec{u}, \vec{v})$ từ tọa độ cho trước | Tìm $m$ để $\vec{u} \perp \vec{v}$ và tính $|\vec{u} + \vec{v}|$ | Tính $|\vec{a} - 2\vec{b}|$ và tích vô hướng $\vec{a}\cdot\vec{b}$ | — |

### 2.2. PHẦN II — 4 Câu Trắc nghiệm Đúng / Sai (4,0 điểm — 16 ý)

*Kiểm soát phân bổ đơn vị danh nghĩa `0,25đ/ý` khớp tuyệt đối cột Điểm Bản đặc tả:*

| Câu | Chương | Cấu trúc mức độ | Mã đề `101` | Mã đề `102` | Mã đề `103` | Hình vẽ |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **Câu 1** | I | `1a(NB), 1b(NB), 1c(TH), 1d(TH)` | **Hàm phân thức bậc 2/bậc 1** (công thức tường minh): TXĐ/tiệm cận đứng (`1.3`), tiệm cận xiên (`1.3`), cực trị (`1.1`), GTLN trên đoạn (`1.2`) | **Hàm bậc 3** (cho bởi **đồ thị $f(x)$**): đơn điệu (`1.1`), cực trị (`1.1`), GTLN/GTNN trên đoạn (`1.2`), xác định hệ số $a,b,c,d$ & phương trình $f(x)=m$ (`1.4`) | **Hàm phân thức bậc 1/bậc 1** & hàm hợp đơn giản / **hàm bậc 2/bậc 1 từ đồ thị**: tiệm cận (`1.3`), tâm đối xứng (`1.4`), cực trị (`1.1`), GTNN trên đoạn (`1.2`) | Đề 102 (`fig_e102_ds1.png`), Đề 103 (`fig_e103_ds1.png`) |
| **Câu 2** | I | `2a(NB), 2b(NB), 2c(TH), 2d(VD)` | **Thực tế Y – Sinh (KNTT):** Nồng độ thuốc trong máu $C(t) = \frac{kt}{t^2+a}$ (`1.1, 1.2, 1.3, 1.4`): giá trị ban đầu, giới hạn $t\to+\infty$ (TCN), tốc độ biến thiên $C'(t)$, thời điểm nồng độ đạt cực đại | **Thực tế Kinh tế:** Chi phí trung bình $\overline{C}(x) = \frac{C(x)}{x}$ của xưởng cơ khí TP.HCM (`1.1, 1.2, 1.3, 1.4`): chi phí cố định, tiệm cận xiên, tính đơn điệu, mức sản lượng tối thiểu hóa chi phí trung bình | **Thực tế Chuyển động:** Quãng đường & vận tốc tàu cao tốc TP.HCM – Vũng Tàu $s(t)$ bậc 3 (`1.1, 1.2, 1.4`): vận tốc ban đầu, gia tốc, khoảng tăng tốc, vận tốc cực đại trong hành trình | — |
| **Câu 3** | II | `3a(NB), 3b(NB), 3c(TH), 3d(VD)`<br>*(Phân bổ cứng: `3a`→2.1, `3b,3c`→2.2, `3d`→2.3)* | **Mô hình 3D Phòng học / Mái nhà hình hộp** gắn $Oxyz$ *(hình)*: `3a` quy tắc hình hộp (`2.1`), `3b` tọa độ đỉnh (`2.2`), `3c` tọa độ tâm trần / đỉnh hình bình hành (`2.2`), `3d` góc giữa tia đèn & phương đứng hoặc độ dài dây điện (`2.3`) | **Mô hình 3D Trạm quan sát cảng biển Vũng Tàu & UAV** gắn $Oxyz$ *(hình)*: `3a` tổng vectơ không gian (`2.1`), `3b` tọa độ vị trí & hình chiếu (`2.2`), `3c` trung điểm/chia đoạn đường bay (`2.2`), `3d` góc quan sát giữa 2 hướng bay (`2.3`) | **Mô hình 3D Hệ 3 dây cáp treo vật nặng / đèn chùm cân bằng** gắn $Oxyz$ *(hình)*: `3a` điều kiện tổng vectơ lực (`2.1`), `3b` tọa độ điểm neo (`2.2`), `3c` trọng tâm tam giác neo (`2.2`), `3d` độ lớn lực căng mỗi dây (`2.3`) | 3 hình 3D (`fig_e101_ds3`, `fig_e102_ds3`, `fig_e103_ds3`) |
| **Câu 4** | III | `4a(NB), 4b(NB), 4c(TH), 4d(TH)` | **So sánh 2 mẫu số liệu ghép nhóm** (Thời gian đi học của học sinh lớp 12A & 12B — kèm biểu đồ cột ghép nhóm *(hình)*): cỡ mẫu & giá trị đại diện (`3.1`), khoảng biến thiên (`3.1`), khoảng tứ phân vị $\Delta_Q$ (`3.1`), so sánh độ đồng đều qua độ lệch chuẩn $s$ (`3.2`) | **So sánh 2 dây chuyền đóng gói hạt điều / cà phê**: khoảng biến thiên có nhóm tần số 0 (`3.1`), nhóm chứa $Q_1, Q_3$ (`3.1`), tính $\Delta_Q$ (`3.1`), phương sai $s^2$ và kết luận dây chuyền ổn định hơn (`3.2`) | **Thống kê doanh thu theo ngày 2 cửa hàng tại TP.HCM & Vũng Tàu**: cỡ mẫu & khoảng biến thiên (`3.1`), tứ phân vị $Q_1, Q_3$ (`3.1`), khoảng tứ phân vị (`3.1`), so sánh mức độ rủi ro bằng độ lệch chuẩn $s$ (`3.2`) | Đề 101 (`fig_e101_ds4.png`) |

### 2.3. PHẦN III — 6 Câu Trắc nghiệm Trả lời ngắn (3,0 điểm)

| Câu | Ch. / ĐVKT | Mức | Mã đề `101` | Mã đề `102` | Mã đề `103` | Hình vẽ |
| :---: | :---: | :---: | :--- | :--- | :--- | :---: |
| **C1** | I (`1.3` / `1.2`) | TH | Tìm tham số $m$ để đồ thị hàm phân thức có tiệm cận ngang/đứng (hoặc tổng $a+b$ của tiệm cận xiên) thỏa điều kiện diện tích tam giác với 2 trục tọa độ | Tìm tham số $m$ để GTLN của hàm số trên $[0; 2]$ bằng giá trị cho trước | Tìm $a + b + c$ từ đồ thị hàm phân thức bậc 2/bậc 1 cho sẵn tiệm cận và cực trị *(hình)* | Đề 103 (`fig_e103_tln1.png`) |
| **C2** | I (`1.4` / `1.2`) | VD | **Tối ưu Kinh tế (Doanh thu/Lợi nhuận sau thuế):** Doanh nghiệp sản xuất sản phẩm với hàm cầu $p(x)$ và chi phí $C(x)$ + thuế $t$/sp — tìm mức giá bán tối đa hóa lợi nhuận | **Tối ưu Kinh tế (Giá vé Tour du lịch Vũng Tàu – Côn Đảo):** Giá vé giảm theo số khách tăng thêm — tìm giá vé để doanh thu lớn nhất | **Tối ưu Kỹ thuật (Chi phí sản xuất bể chứa không nắp):** Thể tích cố định $V_0$, giá đáy đắt gấp $k$ lần thành — tìm chi phí thấp nhất | — |
| **C3** | I (`1.4`) | VDC | **Tối ưu Hình học thực tế:** Kéo đường cáp quang từ trạm $A$ bờ sông sang nhà máy $B$ bên kia sông *(hình)* — tìm tổng chi phí nhỏ nhất (làm tròn hàng phần mười) | **Tối ưu Hình học thực tế:** Cắt 4 góc tấm tôn hình chữ nhật gấp hộp không nắp HOẶC thiết kế cửa sổ hình chữ nhật kết hợp bán nguyệt trên cùng chu vi cố định *(hình)* — tìm diện tích/thể tích lớn nhất | **Tối ưu Hình học thực tế:** Dựng mái vòm / hình chữ nhật nội tiếp cổng Parabol *(hình)* tối đa hóa diện tích khung kính (hoặc đường đi ngắn nhất tiếp xúc bờ hồ hàm bậc 3) | 3 hình (`fig_e101_tln3`, `fig_e102_tln3`, `fig_e103_tln3`) |
| **C4** | II (`2.2`) | TH | **Tọa độ thực tế Radar – Máy bay:** Máy bay chuyển động thẳng đều từ $A$ đến $B$ trong 10 phút; tính $x+y+z$ tọa độ sau 15 phút tiếp theo | Tìm tọa độ điểm $M \in Ox$ để tam giác $MAB$ vuông tại $M$ (hoặc tìm đỉnh $D$ hình bình hành & tính $a+2b-c$) | **Tọa độ không gian lăng trụ / nhà mái dốc:** Cho tọa độ 3 đỉnh, tìm tọa độ điểm chia đoạn thẳng theo tỉ số $k$ trên thanh xà gỗ | — |
| **C5** | II (`2.3`) | VDC | **Cực trị độ dài tổng vectơ (Tâm tỉ cự):** Tìm $M \in (Oxy)$ sao cho $|\overrightarrow{MA} + 2\overrightarrow{MB} + \overrightarrow{MC}|$ đạt GTNN — tính giá trị nhỏ nhất (hoặc $x_M + y_M$) | **Mô hình hóa 3D — Hai tàu/Drone tối thiểu hóa khoảng cách:** Hai UAV bay thẳng đều theo 2 quỹ đạo trong $Oxyz$ — tìm khoảng cách ngắn nhất giữa 2 UAV *(hình)* | **Cực trị thực tế 3D (Điểm đặt trạm tiếp sóng trên mặt đất $(Oxy)$):** Tìm $M \in (Oxy)$ để $MA + MB$ nhỏ nhất (đối xứng qua $(Oxy)$) *(hình)* — tính tổng chiều dài cáp tối thiểu | Đề 102 (`fig_e102_tln5`), Đề 103 (`fig_e103_tln5`) |
| **C6** | III (`3.1` / `3.2`) | TH | Tính **khoảng tứ phân vị $\Delta_Q$** của mẫu số liệu ghép nhóm (chiều cao / sản lượng) — làm tròn hàng phần trăm | Tính **độ lệch chuẩn $s$** của mẫu số liệu ghép nhóm (thời gian tự học / tốc độ gió) — làm tròn hàng phần trăm | Tính **phương sai $s^2$** của mẫu số liệu ghép nhóm (cân nặng nông sản) — làm tròn hàng phần mười *(gài bẫy hỏi $s^2$, không lấy căn!)* | — |

---

## 3. Kế hoạch Hình vẽ Chuẩn hóa (Python `matplotlib` — `300 DPI`)

Toàn bộ hình vẽ trong bộ học liệu (tối thiểu **18 hình ảnh độc lập**, 100% xuất từ tọa độ và phương trình nghiệm đã giải bởi Python, không dùng AI diffusion):
- **Đề cương & Chuyên đề (`deliverables/assets/figures/`):**
  - `fig_guide_cubic_types.png`: 4 dạng đồ thị hàm bậc 3 ($a>0, a<0$; có 2 cực trị & không cực trị)
  - `fig_guide_rational_asymptotes.png`: Đồ thị hàm phân thức bậc 1/bậc 1 và bậc 2/bậc 1 kèm tiệm cận đứng, ngang, xiên & tâm đối xứng
  - `fig_guide_oxyz_cube_forces.png`: Quy tắc hình hộp & phân tích 3 lực căng dây cân bằng trong $Oxyz$
- **Đề thi thử 101 (5 hình):** `fig_e101_c2.png`, `fig_e101_c3.png`, `fig_e101_c5.png`, `fig_e101_c6.png`, `fig_e101_ds3.png`, `fig_e101_ds4.png`, `fig_e101_tln3.png` (7 hình!)
- **Đề thi thử 102 (5 hình):** `fig_e102_c1.png`, `fig_e102_c5.png`, `fig_e102_c6.png`, `fig_e102_ds1.png`, `fig_e102_ds3.png`, `fig_e102_tln3.png`, `fig_e102_tln5.png` (7 hình!)
- **Đề thi thử 103 (6 hình):** `fig_e103_c2.png`, `fig_e103_c3.png`, `fig_e103_c5.png`, `fig_e103_c6.png`, `fig_e103_ds1.png`, `fig_e103_ds3.png`, `fig_e103_tln1.png`, `fig_e103_tln3.png`, `fig_e103_tln5.png` (9 hình!)

*(Tổng cộng **26 hình ảnh vector-grade 300 DPI** sinh trực tiếp từ script Python xác thực!)*
