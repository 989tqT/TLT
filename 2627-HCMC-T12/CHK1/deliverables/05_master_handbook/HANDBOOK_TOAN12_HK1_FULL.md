# CẨM NANG TỔNG HỢP MASTER — CHINH PHỤC TOÁN 12 CUỐI HỌC KÌ I
**Bám sát 100% Ma trận Sở GD&ĐT TP.HCM / BR-VT (Năm học 2026 – 2027) | Tích hợp Bấm máy Casio fx-580VN X & Flexio Fx-799VN**
*Thời lượng đề chuẩn: 90 phút | 3 phần (12 TN + 4 Đ/S + 6 TLN) = 34 lệnh hỏi = 10,0 điểm | Toàn bộ đáp số kiểm chứng bằng Python (`PASS 100%`)*

---

## PHẦN 1. HỆ THỐNG LÝ THUYẾT CỐT LÕI & BẢN ĐỒ TƯ DUY HK1

### 1.1. Bản đồ Tư duy Ma trận & Phân bổ Điểm (Chuẩn Sở GD&ĐT TP.HCM)

![Bản đồ tư duy Toán 12 Cuối HK1 Sở GD&ĐT TP.HCM](../assets/figures/fig_handbook_hk1_mindmap.png)

- **Phạm vi ĐÚNG chương trình HK1 (Tập 1 — 50 tiết):**
  - **Chương I (`5,0đ — 50%`):** Ứng dụng đạo hàm để khảo sát & vẽ đồ thị hàm số (24 tiết; `6 TN + 2 Đ/S + 3 TLN`).
  - **Chương II (`2,75đ — 27,5%`):** Vectơ & hệ trục tọa độ trong không gian $Oxyz$ (14 tiết; `3 TN + 1 Đ/S + 2 TLN`).
  - **Chương III (`2,25đ — 22,5%`):** Các số đặc trưng đo mức độ phân tán mẫu số liệu ghép nhóm (12 tiết; `3 TN + 1 Đ/S + 1 TLN`; **0 câu VD/VDC**).
- **Giới hạn chống lệch đề (CẤM ôn nhầm sang HK2):** Nguyên hàm – Tích phân, Phương trình mặt phẳng / đường thẳng / mặt cầu trong $Oxyz$, Xác suất có điều kiện / Bayes, Lý thuyết đồ thị.
- **Tỉ trọng nhận thức (Thang lũy tiến QĐ 764 cho Phần II: 1 ý = `0,1đ`, 2 ý = `0,25đ`, 3 ý = `0,5đ`, 4 ý = `1,0đ`):**
  - `Nhận biết (35% — 3,5đ)` | `Thông hiểu (40% — 4,0đ)` | `Vận dụng (15% — 1,5đ)` | `Vận dụng cao (10% — 1,0đ)`.

### 1.2. Cốt lõi Lý thuyết 3 Chương (Đọc 5 phút nhớ toàn tập)

1. **Chương I — Đạo hàm & Khảo sát:**
   - **Đơn điệu:** $f'(x) \ge 0$ trên $K$ (bằng $0$ tại hữu hạn điểm) $\Rightarrow$ đồng biến trên $K$. Kết luận tách từng khoảng bằng từ *"và"*, không dùng $\cup$.
   - **Cực trị:** $x_0$ là điểm cực trị $\Leftrightarrow f'(x)$ **đổi dấu** qua $x_0$ (cắt xuyên trục $Ox$ nếu xem đồ thị $f'(x)$). Nghiệm bội chẵn không sinh cực trị.
   - **Tiệm cận:** TCĐ $x=x_0$ ($\lim_{x\to x_0^\pm} f = \pm\infty$, đã rút gọn tử–mẫu); TCN $y=y_0$ ($\lim_{x\to\pm\infty} f = y_0$); TCX $y = ax + b$ ($a = \lim\frac{f(x)}{x} \neq 0$, $b = \lim[f(x)-ax]$).
   - **GTLN / GTNN trên đoạn $[a; b]$:** So sánh $f(a), f(b)$ và mọi $f(x_i)$ với $x_i \in (a; b)$ thỏa $f'(x_i) = 0$ hoặc không xác định.
2. **Chương II — Vectơ & $Oxyz$:**
   - **Hình hộp $ABCD.A'B'C'D'$:** $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$. **Trọng tâm $\triangle BCD$:** $\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} = 3\overrightarrow{AG}$.
   - **Chiếu & Đối xứng $M(x_0; y_0; z_0)$:** Chiếu lên mặt/trục nào thì giữ nguyên thành phần đó, phần thiếu bằng $0$; đối xứng thì giữ nguyên thành phần có mặt, **đổi dấu** phần bị thiếu.
   - **Tích vô hướng & Góc:** $\vec{u}\cdot\vec{v} = x_1x_2 + y_1y_2 + z_1z_2$; $\cos(\vec{u},\vec{v}) = \dfrac{\vec{u}\cdot\vec{v}}{|\vec{u}|\cdot|\vec{v}|}$; góc nhọn $\Leftrightarrow \vec{u}\cdot\vec{v} > 0$, vuông $\Leftrightarrow = 0$, tù $\Leftrightarrow < 0$.
3. **Chương III — Thống kê Mẫu Ghép nhóm:**
   - Giá trị đại diện $x_i = \dfrac{a_i+a_{i+1}}{2}$; cỡ mẫu $n = \sum m_i$.
   - Khoảng biến thiên $R = u_{\text{cuối}} - u_{\text{đầu}}$ (**bỏ mọi nhóm tần số $0$ ở hai đầu!**).
   - Tứ phân vị $Q_1, Q_3$ tính bằng công thức nội suy tuyến tính liên tục trên nhóm chứa nó; khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$.
   - Phương sai $s^2 = \dfrac{1}{n}\sum m_i(x_i-\bar{x})^2 = \dfrac{1}{n}\sum m_ix_i^2 - \bar{x}^2$ (**chia $n$, KHÔNG chia $n-1$**); độ lệch chuẩn $s = \sqrt{s^2}$.

### 1.3. Khung 8 Dạng bài Vận dụng Trọng tâm Sở GD&ĐT (Cập nhật từ 11 nguồn 2026–2027)

| # | Nhóm Vận dụng (Chuẩn Đề cương Sở) | Biến thể "nóng" 2026–2027 cần nắm chắc |
| :-: | :--- | :--- |
| 1 | **Chi phí – Lợi nhuận** | Phân biệt **thuế trên doanh thu** $L=(1-r)R(x)-C(x)$ (lệch $x_{\text{opt}}$) vs **thuế trên lợi nhuận** $L_{\text{sau}}=(1-r)[R(x)-C(x)]$ (giữ nguyên $x_{\text{opt}}$) |
| 2 | **Tốc độ thay đổi** | Quỹ đạo tên lửa $h(t)$, nồng độ thuốc $C(t)=\frac{kt}{t^2+a}$, vận tốc cực đại $v'(t)=0$ |
| 3 | **Hình học khối hộp đứng** | Hộp/bể không nắp đáy dài $= 2\times$ rộng tối ưu vật liệu hoặc tối đa thể tích |
| 4 | **Hình học phẳng tối ưu** | Cổng parabol, cửa vòm Norman, gấp góc giấy tìm nếp gấp min, cầu nối ngắn nhất 2 nhánh đồ thị |
| 5 | **Bài toán thực tế về lực 3D** | Cân bằng 3–4 dây cáp; **nhớ trừ trọng lượng khung sắt** khi cẩu xe ô tô |
| 6 | **Chuyển động thẳng đều 3D** | Drone, máy bay & **phạm vi radar mặt cầu** $x^2+y^2+z^2 \le R^2$, robot lặn theo độ sâu $z$ |
| 7 | **Tọa độ hóa không gian** | Nhà mái chóp $S.O'A'B'C'$, phòng gắn đèn & camera **trải phẳng tường** tính $AM+MK$ |
| 8 | **Min-Max trong $Oxyz$** | Tâm tỉ cự, **tổng 2 môđun** $\lvert\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}\rvert+3\lvert\overrightarrow{MD}\rvert$ (phản xạ), chân vuông góc $H \in BC$ |

---

## PHẦN 2. KHO CÔNG THỨC THỰC DỤNG, MIỀN ÁP DỤNG & PHẢN VÍ DỤ

![4 dạng đồ thị hàm bậc ba](../assets/figures/fig_guide_cubic_types.png)

![Đồ thị hàm phân thức và tiệm cận](../assets/figures/fig_guide_rational_asymptotes.png)

![Quy tắc hình hộp và cân bằng lực 3D](../assets/figures/fig_guide_oxyz_cube_forces.png)

| # | Công thức thực dụng / Giải nhanh | Điều kiện áp dụng bắt buộc | Phản ví dụ khi dùng sai miền (Dính bẫy!) |
| :-: | :--- | :--- | :--- |
| 1 | Hàm bậc 3 $y = ax^3+bx^2+cx+d$: tâm đối xứng $x_I = -\frac{b}{3a}$; có 2 cực trị $\Leftrightarrow b^2 - 3ac > 0$ | $a \neq 0$ | Với $y = x^3 + 3x + 2$: $b^2-3ac = -9 < 0 \Rightarrow$ hàm đồng biến trên $\mathbb{R}$, không có cực trị |
| 2 | Tung độ cực trị hàm phân thức $y=\frac{u(x)}{v(x)}$: $y(x_0) = \frac{u'(x_0)}{v'(x_0)}$ | $x_0$ là nghiệm của $y'(x_0)=0$ và $v(x_0)\neq 0,\ v'(x_0)\neq 0$ | Thay điểm đầu mút đoạn $[a;b]$ (không phải điểm dừng $y'=0$) vào $\frac{u'}{v'}$ $\Rightarrow$ **SAI HOÀN TOÀN** |
| 3 | Phân thức bậc 2/bậc 1: $y = ax + b + \frac{k}{mx+n} \Rightarrow$ TCĐ $x=-\frac{n}{m}$, TCX $y=ax+b$, tâm đối xứng $I = \text{TCĐ}\cap\text{TCX}$ | $m \neq 0,\ a \neq 0,\ k \neq 0$ | Nếu $k = 0$ (tử chia hết mẫu): đồ thị suy biến thành đường thẳng thủng 1 điểm, **KHÔNG có TCĐ và TCX** |
| 4 | Kinh tế: $L(x) = x\cdot p(x) - C(x) - tx$; $\overline{C}(x) = \frac{C(x)}{x}$ | $x > 0$ (và $x \in \mathbb{N}^*$ nếu là sản phẩm nguyên) | Nghiệm $L'(x)=0$ ra $x = 12{,}4$ sản phẩm nguyên nhưng không so sánh $L(12)$ và $L(13)$ $\Rightarrow$ lệch đáp án |
| 5 | Đỉnh thứ 4 hình bình hành $ABCD$: $D = A + C - B$ | Đúng thứ tự vòng đỉnh $A \to B \to C \to D$ | Dùng $D = A + B - C$ (tương ứng hình bình hành $ABDC$, khác $ABCD$) $\Rightarrow$ **SAI TỌA ĐỘ** |
| 6 | Chia đoạn thẳng $M \in AB$ với $AM = k\cdot MB$: $M = \frac{A + kB}{1 + k}$ | $M$ nằm **trong** đoạn $AB$ ($k > 0$) | Nếu $M$ nằm **ngoài** đoạn $AB$ thì $\overrightarrow{AM} = -k\overrightarrow{MB} \Rightarrow$ đổi dấu $k \to -k$ |
| 7 | Tâm tỉ cự $I = \frac{\alpha A+\beta B+\gamma C}{\alpha+\beta+\gamma}$: $\left\lvert\alpha\overrightarrow{MA}+\beta\overrightarrow{MB}+\gamma\overrightarrow{MC}\right\rvert = \lvert\alpha+\beta+\gamma\rvert\cdot MI$ | $\alpha + \beta + \gamma \neq 0$ | Quên nhân hệ số $\lvert\alpha+\beta+\gamma\rvert$ (ví dụ chỉ lấy $MI = 3$ thay vì $4MI = 12$ ở Đề 101 TLN C5!) |
| 8 | Tổng khoảng cách min $M \in (Oxy)$: $(MA + MB)_{\min} = AB'$ với $B'(x_B; y_B; -z_B)$ | $A, B$ nằm **cùng phía** $(Oxy)$ ($z_A \cdot z_B > 0$) | Nếu $z_A \cdot z_B < 0$ ($A, B$ khác phía) thì $(MA+MB)_{\min} = AB$ trực tiếp, KHÔNG lấy đối xứng! |
| 9 | Cân bằng lực $k$ dây đối xứng: $k\cdot T\cdot \sin\varphi = P$ (hoặc $k\cdot T\cdot \frac{h}{L} = P$) | $\varphi$ là góc giữa dây với **mặt ngang**; $k$ dây đều nhau | Đề cho góc $\theta$ với **phương thẳng đứng** nhưng vẫn bấm $\sin\theta$ thay vì $\cos\theta$; hoặc chia thẳng $P/k$ bỏ qua góc nghiêng (`40 N` thay vì `50 N` ở Đề 103 Đ/S 3d!) |
| 10 | Khoảng biến thiên $R = u_{\text{cuối}} - u_{\text{đầu}}$ | $u_{\text{đầu}}, u_{\text{cuối}}$ thuộc nhóm có **tần số $m_i > 0$** | Bảng có cột đầu/cuối $m_i = 0$ (Đề 101 C8, Đề 102 Đ/S 4a): lấy $90 - 40 = 50$ thay vì $80 - 50 = 30$ $\Rightarrow$ **SAI** |
| 11 | Phương sai mẫu ghép nhóm: $s^2 = \frac{1}{n}\sum m_i x_i^2 - \bar{x}^2$ | Chia cho **$n$** (dùng `σ²x` trên máy tính) | Dùng `s²x` (chia $n - 1$) $\Rightarrow$ sai lệch hàng phần trăm ở `TLN C6`; nếu nhân dữ liệu với $k$, $s^2$ nhân **$k^2$** (giảm 20% $\Rightarrow s^2$ giảm **36%**, `QN 16/12`!) |
| 12 | Tứ diện gần đều ($AB=CD=d_1,\ AC=BD=d_2,\ AD=BC=d_3$) | 3 cặp cạnh đối bằng nhau (dựng hình hộp ngoại tiếp) | $(MA+MB+MC+MD)_{\min} = 4R = \sqrt{2(d_1^2+d_2^2+d_3^2)}$ (`QN 16/12`); thay nhầm $2\sqrt{d_1^2+d_2^2+d_3^2}$ sẽ sai gấp $\sqrt{2}$ lần! |
| 13 | Hiệu 2 môđun $\big|p\cdot MI_1 - p\cdot MI_2\big|_{\max}$ với $M \in (Oxy)$ | Xét **cùng phía / khác phía** $(Oxy)$ của $I_1, I_2$ | Nếu $z_{I_1}\cdot z_{I_2} > 0$ (cùng phía): $\max = p\cdot I_1I_2$; nếu $z_{I_1}\cdot z_{I_2} < 0$ (khác phía): **lấy đối xứng** $I_2'$ qua $(Oxy)$ rồi mới tính $p\cdot I_1I_2'$ (`Gia Định SỐ 10`)! |

---

## PHẦN 3. BÍ KÍP BẤM MÁY TOÀN DIỆN (CASIO FX-580VN X & FLEXIO FX-799VN)

### 3.1. Đối chiếu nhanh 2 dòng máy được phép mang vào phòng thi

| Tác vụ HK1 | Thao tác chuẩn trên **Casio fx-580VN X** (`VERIFIED_MANUAL`) | Thao tác chuẩn trên **Flexio Fx-799VN** (`VERIFIED_MANUAL`/`CORROBORATED`) |
| :--- | :--- | :--- |
| **Cực trị hàm bậc 3** | `MENU` $\to$ `9` $\to$ `2` $\to$ `3` $\to$ nhập $a,b,c,d$ $\to$ bấm `=` qua các nghiệm để đọc `(x_CĐ, y_CĐ)`, `(x_CT, y_CT)` | `HOME` $\to$ `Phương trình` $\to$ `Đa thức bậc 3` $\to$ nhập hệ số $\to$ bấm `=` (có thể gán vào **phím Gán nhanh** bên sườn máy) |
| **Tiệm cận Đ/N/X** | `MENU 1` $\to$ gõ $f(x)$ $\to$ `CALC`: TCĐ thử $x_0 \pm 10^{-6}$; TCN thử $\pm 10^6$; TCX tính $a = f(10^6)/10^6$, $b = f(10^6) - a\cdot 10^6$ | Tương tự tại Mode `Tính toán`, dùng `CALC` tại $10^5$–$10^6$ (tận dụng bộ nhớ `dAns`/`PAns` bản 2026 để giữ kết quả trung gian) |
| **GTLN / GTNN (TABLE 2-Pass)** | Tắt $g(x)$ (`SHIFT`+`MENU` ↓ `1` $\to$ `1`) để mở **45 dòng** $\to$ `MENU 8` quét `[a; b]` bước `(b-a)/44` $\to$ zoom lượt 2 quanh $x_{\text{best}} \pm \text{Step}$ | `HOME` $\to$ `Bảng giá trị` $\to$ nhập $f(x)$, quét 2 lượt (quét thô rồi thu hẹp khoảng zoom để đạt độ chính xác $< 10^{-4}$) |
| **Giải phương trình & Khử nghiệm** | `SHIFT`+`CALC` (`SOLVE`) $\to$ lưu `STO A` $\to$ sửa thành $\frac{f(x)}{x - A} = 0$ $\to$ `SOLVE` tiếp | `SHIFT`+`CALC` (`SOLVE` cải thiện tốc độ bản 2026) + kỹ thuật khử nghiệm $\frac{f(x)}{x - A} = 0$ |
| **Vectơ & Oxyz** | `MENU 5` (tối đa **3 chiều**, 4 biến `VctA..D`) $\to$ `OPTN` tính tích vô hướng, góc, độ dài `Abs` | `HOME` $\to$ **Hình học không gian (~30 tính năng)** hoặc `Vectơ`: nhập trực tiếp tọa độ điểm $A, B, C$ tính khoảng cách, trung điểm, góc |
| **Thống kê ghép nhóm** | Bật tần số (`SHIFT`+`MENU` ↓ `3` $\to$ `1`) $\to$ `MENU 6` $\to$ `1` $\to$ nhập $x_i, m_i$ $\to$ `OPTN` `3` đọc **`x̄`, `σ²x`, `σx`** (**CẤM đọc `Q1, Q3, s²x`!**) | `HOME` $\to$ `Thống kê` (chế độ ghép nhóm) $\to$ đọc $\bar{x}, s^2, s$; **luôn kiểm chứng lại `Q1, Q3` bằng công thức nội suy chuẩn ở Mode Tính toán!** |

### 3.2. Minh họa Trực quan 2 Bẫy Thuật toán Kinh điển (Chứng minh Python)

![Minh họa bẫy bước nhảy TABLE và bẫy sai phân trung tâm tại điểm gãy](../assets/figures/fig_handbook_calc_traps.png)

| Bẫy thuật toán | Cơ chế gây sai trên máy tính | Bằng chứng Python (`verify_calculator_techniques.py`) | Cách hóa giải tuyệt đối |
| :--- | :--- | :--- | :--- |
| **1. Triệt tiêu 15 chữ số khi `CALC` $X$ quá lớn** | Với $X \ge 10^{15}$, $aX^2$ lấn át toàn bộ số hạng bậc nhất trong thanh ghi 15 chữ số | Trên $y=\frac{2x^2-5x+7}{x-1}$: tại $X=10^6$ sai số $b$ chỉ $4\cdot 10^{-6}$, nhưng tại $X=10^{15}$ máy báo $b = 0$ (**sai `3,0`!**) | Chỉ `CALC` tại $X = 10^5$ hoặc $10^6$ |
| **2. `TABLE` nhảy cóc cực trị** | Giới hạn 45 dòng (580VN X) làm bước nhảy thô bỏ qua đỉnh hẹp | Trên $g(x)=-20(x-2{,}16)^2+5$ trên $[0;10]$: 1 lượt sai **`0,2541`**; 2-Pass Zoom sai **`0,00002`** | Luôn zoom lượt 2 hoặc giải $f'(x)=0$ bằng `SOLVE` |
| **3. Sai phân trung tâm $\frac{d}{dx}$ tại điểm gãy** | Máy tính $\frac{f(x_0+h)-f(x_0-h)}{2h}$ nên tự triệt tiêu góc nhọn đối xứng | Tại $x=0$: $\lvert x \rvert$ máy báo `0`, $\lvert x \rvert + 2x$ máy báo `2` — cả hai đều **KHÔNG KHẢ VI!** | Chỉ bấm $\frac{d}{dx}$ khi biết chắc hàm trơn tại $x_0$ |
| **4. `SOLVE` đứng máy / sót nghiệm** | Khởi tạo tại cực trị ($f'=0$) hoặc nghiệm bội chẵn làm Newton-Raphson chậm/văng | Khởi tạo gần cực trị tốn **56 vòng lặp**; nghiệm kép tốn **21 vòng** | Chọn $X_0$ xa cực trị và dùng khử nghiệm $f(x)/(x-A)=0$ |
| **5. Đọc nhầm `Q1, Q3` & `s²x` trong `MENU 6` Casio** | Casio `1-Var` coi $x_i$ là điểm rời rạc (không nội suy); `s²x` chia $n-1$ | Đề 101 TLN C6: Casio báo $\Delta_Q = 3{,}00$ (**SAI**, đúng `3,09`); Đề 101 Q4c báo `10,0` (**SAI**, đúng `9,0`) | Chỉ đọc **`x̄`, `σ²x`, `σx`**; luôn tính $Q_1, Q_3$ bằng phân số chuẩn ở `MENU 1` |

---

## PHẦN 4. NGÂN HÀNG BÀI TẬP TRỌNG TÂM KÈM LỜI GIẢI 2 LUỒNG (TỰ LUẬN + BẤM MÁY)

*12 bài đại diện phủ đủ cả 9 đơn vị kiến thức (`1.1` → `3.2`) và 3 định dạng (`TN`, `Đ/S`, `TLN`). Toàn bộ đáp số kiểm chứng bằng Python (`PASS 100%`).*

### Bài M1 (ĐVKT 1.1 — TN TH — Biểu thức cực trị hàm bậc 3)
**Đề bài:** Cho hàm số $y = x^3 - 3x^2 - 9x + 5$. Tính $P = y_{\text{CĐ}} - 2y_{\text{CT}}$.
- **Cách 1 (Tự luận):** $y' = 3x^2 - 6x - 9 = 0 \Leftrightarrow x = -1$ ($y_{\text{CĐ}} = 10$) hoặc $x = 3$ ($y_{\text{CT}} = -22$). Suy ra $P = 10 - 2(-22) = 54$.
- **Cách 2 (Bấm máy 15 giây):** `580VN X`: `MENU` $\to$ `9` $\to$ `2` $\to$ `3` $\to$ nhập `1 = -3 = -9 = 5 =` $\to$ bấm `=` liên tiếp đọc ngay `Giá trị CĐ y = 10`, `Giá trị CT y = -22` $\to$ về `MENU 1` bấm `10 - 2(-22) = 54`. *(Tương tự trên `799VN` tại Mode Phương trình bậc 3).*
- **Đáp án:** **`54`**.

### Bài M2 (ĐVKT 1.3 — TLN TH — Tiệm cận xiên tạo tam giác với hai trục)
**Đề bài:** Tính diện tích tam giác tạo bởi đường tiệm cận xiên của $y = \dfrac{2x^2 - 5x + 7}{x - 1}$ và hai trục $Ox, Oy$.
- **Cách 1 (Tự luận):** Chia đa thức: $y = 2x - 3 + \dfrac{4}{x - 1} \Rightarrow$ TCX $y = 2x - 3$, cắt $Ox$ tại $\left(\frac{3}{2}; 0\right)$, cắt $Oy$ tại $(0; -3) \Rightarrow S = \dfrac{1}{2}\cdot\dfrac{3}{2}\cdot 3 = 2{,}25$.
- **Cách 2 (Bấm máy kiểm chứng):** `MENU 1` $\to$ nhập $\frac{2X^2-5X+7}{X(X-1)}$ $\to$ `CALC` `10^6` $\to$ `1,999997` $\Rightarrow a = 2$. Sửa thành $\frac{2X^2-5X+7}{X-1} - 2X$ $\to$ `CALC` `10^6` $\to$ `-2,999996` $\Rightarrow b = -3$. Diện tích: $\frac{1}{2}\cdot\left|\frac{b}{a}\right|\cdot|b| = \frac{b^2}{2|a|} = \frac{9}{4} = 2{,}25$.
- **Đáp án:** **`2,25`**.

### Bài M3 (ĐVKT 1.1–1.4 — Đ/S — Bài toán Y-Sinh Nồng độ thuốc)
**Đề bài:** Nồng độ thuốc trong máu $C(t) = \dfrac{12t}{t^2 + 9}$ ($\text{mg/l}$, $t \ge 0$ giờ). Xét: a) $C(0)=0$; b) TCN $y=0$; c) $C'(t) = \frac{12(9+t^2)}{(t^2+9)^2}$; d) $C_{\max} = 2\text{ mg/l}$ tại $t=3$.
- **Cách 1 (Tự luận):** $C(0)=0$ (Đ); $\lim_{t\to+\infty}C(t)=0$ (Đ); $C'(t)=\frac{12(9-t^2)}{(t^2+9)^2}$ nên ý c **Sai**; $C'(t)=0 \Leftrightarrow t=3 \Rightarrow C_{\max} = C(3) = 2$ (Đ).
- **Cách 2 (Bấm máy kiểm tra bẫy ý c & d):** Kiểm ý c bằng `SHIFT`+`∫` ($\frac{d}{dx}\left(\frac{12X}{X^2+9}\right)|_{X=2}$) ra `0,3550...`, trong khi thay $t=2$ vào biểu thức ý c cho $\frac{12(13)}{169} = 0,923... \neq 0,355$ $\Rightarrow$ chốt ngay ý c **SAI** trong 8 giây! Kiểm ý d bằng `TABLE` (`MENU 8`) trên $[0; 10]$ thấy đạt cực đại đúng `2` tại $t = 3$.
- **Đáp án:** **`Đ – Đ – S – Đ`**.

### Bài M4 (ĐVKT 1.4 — TLN VD — Tối ưu Lợi nhuận sau thuế)
**Đề bài:** Hàm cầu $p(x) = 450 - 0{,}5x$ (nghìn đồng), chi phí $C(x) = 50x + 2000$, thuế $20$ nghìn đồng/sp. Tìm **giá bán** để lợi nhuận sau thuế đạt lớn nhất.
- **Cách 1 (Tự luận):** $L(x) = x(450 - 0{,}5x) - (50x+2000) - 20x = -0{,}5x^2 + 380x - 2000$. Cực đại tại $x = 380 \Rightarrow p(380) = 450 - 190 = 260$.
- **Cách 2 (Bấm máy):** `MENU 9` $\to$ `2` $\to$ `2` (PT bậc 2) nhập `-0,5 = 380 = -2000 =` $\to$ bấm `=` đọc thẳng hoành độ đỉnh `x_max = 380` $\to$ về `MENU 1` tính `450 - 0,5 × 380 = 260`.
- **Đáp án:** **`260`**.

### Bài M5 (ĐVKT 1.4 — TLN VDC — Tối ưu Hình học: Kéo cáp qua sông)
**Đề bài:** Sông rộng $AD = 3\text{ km}$, $DB = 8\text{ km}$, giá cáp dưới nước $50$ tr/km, trên bờ $30$ tr/km. Tìm tổng chi phí lắp đặt nhỏ nhất.

![Sơ đồ kéo cáp qua sông](../assets/figures/fig_e101_tln3.png)

- **Cách 1 (Tự luận):** $T(x) = 50\sqrt{x^2+9} + 30(8-x)$ ($0 \le x \le 8$). $T'(x) = \frac{50x}{\sqrt{x^2+9}} - 30 = 0 \Leftrightarrow x = 2{,}25 \Rightarrow T_{\min} = 360$ (triệu đồng).
- **Cách 2 (Bấm máy 2-Pass + SOLVE):** Nhập `SHIFT`+`∫` ($\frac{d}{dx}(50\sqrt{X^2+9}+30(8-X))|_{X=X}$) `= 0` $\to$ `SHIFT`+`CALC` (`X_0 = 2`) $\to$ máy trả `X = 2,25` $\to$ `STO A` $\to$ tính `50×√(A²+9) + 30×(8-A) = 360`! So sánh 2 đầu mút $T(0)=390,\ T(8)\approx 427{,}2 > 360$ $\Rightarrow$ chốt `360`.
- **Đáp án:** **`360`**.

### Bài M6 (ĐVKT 1.4 — TLN VDC — Hình chữ nhật nội tiếp cổng Parabol)
**Đề bài:** Cổng parabol $y = 9 - x^2$ (m). Tìm diện tích lớn nhất khung kính hình chữ nhật nội tiếp cổng *(làm tròn hàng phần mười)*.

![Cổng parabol nội tiếp hình chữ nhật](../assets/figures/fig_e103_tln3.png)

- **Cách 1 (Tự luận):** $S(x) = 2x(9-x^2) = -2x^3 + 18x$ ($0 < x < 3$). $S'(x) = -6x^2 + 18 = 0 \Leftrightarrow x = \sqrt{3} \Rightarrow S_{\max} = 12\sqrt{3} \approx 20{,}8\text{ m}^2$.
- **Cách 2 (Bấm máy 10 giây):** Vì $S(x)$ là **hàm bậc 3**, bấm ngay `MENU 9` $\to$ `2` $\to$ `3` nhập `-2 = 0 = 18 = 0 =` $\to$ máy xuất trực tiếp `Cực đại y = 12√3 ≈ 20,7846` $\to$ làm tròn hàng phần mười thành `20,8`!
- **Đáp án:** **`20,8`**.

### Bài M7 (ĐVKT 2.3 — TN TH — Góc giữa hai vectơ trong $Oxyz$)
**Đề bài:** Cho $\vec{u} = (1; -2; 2),\ \vec{v} = (2; 1; -2)$. Tính $\cos(\vec{u}, \vec{v})$.
- **Cách 1 (Tự luận):** $\cos(\vec{u},\vec{v}) = \dfrac{1\cdot 2 + (-2)\cdot 1 + 2\cdot(-2)}{\sqrt{9}\cdot\sqrt{9}} = -\dfrac{4}{9}$.
- **Cách 2 (Bấm máy):**
  - `Casio 580VN X`: `MENU 5` $\to$ tạo `VctA(1;-2;2)` & `VctB(2;1;-2)` $\to$ `AC` $\to$ bấm `(OPTN 3 OPTN ↓ 2 OPTN 4) ÷ (Abs(VctA) × Abs(VctB)) = -4/9`.
  - `Flexio 799VN`: Vào `Vectơ` / `Hình học`, nhập 2 vectơ $\to$ `OPTN` tính trực tiếp tích vô hướng chia tích độ dài $\to$ `-4/9`.
- **Đáp án:** **`-4/9`**.

### Bài M8 (ĐVKT 2.3 — Đ/S — Hệ 4 dây cáp cân bằng đèn chùm 3D)
**Đề bài:** Đèn nặng $160\text{ N}$ treo tại $S(0;0;0)$ bởi 4 dây bằng nhau gắn tại $A(3;0;4), B(0;3;4), C(-3;0;4), D(0;-3;4)$. Tính lực căng mỗi dây.

![Hệ 4 dây cáp đèn chùm 3D](../assets/figures/fig_e103_ds3.png)

- **Cách 1 (Tự luận):** $SA = \sqrt{3^2+4^2} = 5\text{ m}$. Chiếu $\sum\vec{F}_i + \vec{P} = \vec{0}$ lên $Oz$: $4\cdot T\cdot\frac{4}{5} = 160 \Leftrightarrow T = 50\text{ N}$.
- **Cách 2 (Bấm máy kiểm chứng hệ lực):** Tính $|\overrightarrow{SA}| = 5$, gõ `4 × X × (4/5) = 160` $\to$ `SHIFT SOLVE` $\to$ `50`. *(Tránh tuyệt đối bẫy chia đều $160/4 = 40\text{ N}$!).*
- **Đáp án:** **`50 N`** (nên ý d nói `40 N` là **Sai**).

### Bài M9 (ĐVKT 2.3 — TLN VDC — Khoảng cách ngắn nhất giữa 2 UAV trong $Oxyz$)
**Đề bài:** Đơn vị trục là $100\text{ m}$. UAV 1: $P_1(t)=(3t;0;1)$; UAV 2: $P_2(t)=(8; 4-4t; 4)$. Tính $d_{\min}$ theo **mét**.

![Quỹ đạo 2 UAV trong Oxyz](../assets/figures/fig_e102_tln5.png)

- **Cách 1 (Tự luận):** $d^2(t) = (8-3t)^2 + (4-4t)^2 + 3^2 = 25t^2 - 80t + 89 = 25(t-1{,}6)^2 + 25 \ge 25 \Rightarrow d_{\min} = 5$ (đơn vị trục) $= 500\text{ m}$.
- **Cách 2 (Bấm máy):** Dùng `MENU 9` $\to$ `2` $\to$ `2` nhập `25 = -80 = 89 =` $\to$ máy xuất ngay `GTNN y = 25` tại `x = 8/5 = 1,6` $\to$ lấy $\sqrt{25} \times 100 = 500$. *(Hoặc dùng `TABLE 2-Pass` trên $f(t)=\sqrt{(8-3t)^2+(4-4t)^2+9}$).*
- **Đáp án:** **`500`**.

### Bài M10 (ĐVKT 3.1 & 3.2 — TLN TH — Mẫu ghép nhóm: Phân biệt $\Delta_Q$ vs $s^2, s$)
**Đề bài:** Cho bảng chiều cao 40 cây bạch đàn: `[10;12): 5`, `[12;14): 11`, `[14;16): 14`, `[16;18): 7`, `[18;20): 3`. Tính $\Delta_Q$ và độ lệch chuẩn $s$ *(làm tròn hàng phần trăm)*.
- **Cách 1 (Tự luận chuẩn):**
  - $Q_1 = 12 + \frac{10-5}{11}\cdot 2 = \frac{142}{11}$; $Q_3 = 14 + \frac{30-16}{14}\cdot 2 = 16 \Rightarrow \Delta_Q = \frac{34}{11} \approx 3{,}09$.
  - $\bar{x} = 14{,}6 \Rightarrow s^2 = 4{,}84 \Rightarrow s = 2{,}20$.
- **Cách 2 (Bấm máy An toàn 2 bước):**
  - **Bước A (Tính $s^2, s$ trong `MENU 6`):** Nhập `x = {11,13,15,17,19}`, `Freq = {5,11,14,7,3}` $\to$ `OPTN` `3` đọc thẳng `x̄ = 14,6`, `σ²x = 4,84`, `σx = 2,2` (**100% EXACT**).
  - **Bước B (Tính $\Delta_Q$ ở `MENU 1` — KHÔNG đọc `Q1, Q3` từ `MENU 6`!):** Gõ `(14 + (30-16)/14 × 2) - (12 + (10-5)/11 × 2) = 34/11 ≈ 3,09`.
- **Đáp án:** $\Delta_Q \approx \mathbf{3{,}09}$; $s = \mathbf{2{,}20}$.

### Bài M11 (ĐVKT 1.4 — Đ/S & TLN VD — Phân biệt Thuế Doanh thu vs Thuế Lợi nhuận)
**Đề bài:** Công ty sản xuất $x$ sản phẩm có $C(x) = 10000 + 500x - 1{,}2x^2 + 0{,}004x^3$ và giá bán $p(x) = 1460 - 2{,}4x$ (nghìn đồng). Nếu chịu thuế TNDN $20\%$ **trên lợi nhuận**, cần sản xuất bao nhiêu sản phẩm để lợi nhuận sau thuế lớn nhất?
- **Cách 1 (Tự luận):** Vì thuế đánh **trên lợi nhuận**, $L_{\text{sau}}(x) = 0{,}8 L_{\text{trước}}(x)$ nên $x_{\text{opt}}$ **không đổi**. Lập $L_{\text{trước}}(x) = -0{,}004x^3 - 1{,}2x^2 + 960x - 10000 \Rightarrow L'(x) = -0{,}012(x^2+200x-80000) = 0 \Leftrightarrow x = 200$ ($x > 0$). *(Lưu ý: nếu thuế đánh **trên doanh thu**, phải nhân $0{,}8$ vào $x\cdot p(x)$ trước khi trừ $C(x)$, làm dịch chuyển $x_{\text{opt}}$!).*
- **Cách 2 (Bấm máy 10 giây):** Vì $L_{\text{trước}}(x)$ là hàm bậc 3, bấm ngay `MENU 9` $\to$ `2` $\to$ `3` nhập `-0,004 = -1,2 = 960 = -10000 =` $\to$ bấm `=` đọc thẳng `Cực đại x = 200`!
- **Đáp án:** **`200`**.

### Bài M12 (ĐVKT 3.1 — TLN TH — Biểu đồ cột Histogram & Bài toán ngược tìm tần số ẩn)
**Đề bài:** Cho bảng thời gian tự học (`[0;30): 6`, `[30;60): 12`, `[60;90): x`, `[90;120): 6`) có số trung bình $\bar{x} = 60$ phút. Tính khoảng tứ phân vị $\Delta_Q$.
- **Cách 1 (Tự luận):** Từ $\dfrac{6\cdot 15 + 12\cdot 45 + 75x + 6\cdot 105}{24 + x} = 60 \Leftrightarrow 1260 + 75x = 1440 + 60x \Leftrightarrow x = 12$ ($n = 36$). Khi đó $Q_1 = 30 + \frac{9-6}{12}\cdot 30 = 37{,}5$; $Q_3 = 60 + \frac{27-18}{12}\cdot 30 = 82{,}5 \Rightarrow \Delta_Q = 45$.
- **Cách 2 (Bấm máy):** Gõ `(1260 + 75X)/(24 + X) = 60` $\to$ `SHIFT SOLVE` ra `X = 12` $\to$ tính trực tiếp `(60 + (27-18)/12 × 30) - (30 + (9-6)/12 × 30) = 45` ở `MENU 1`. *(Với bài cho **biểu đồ cột Histogram**, đọc kỹ chiều cao từng cột rồi cộng kiểm tra cỡ mẫu $n$ trước khi bấm!).*
- **Đáp án:** **`45`**.

### Bài M13 (ĐVKT 1.4 — TLN VDC — Chóp cụt tứ giác đều dựng từ tổng 12 cạnh thép — Chuẩn Sở Hà Nội `18/12/2026`)
**Đề bài:** Dùng đoạn dây thép $L = 280\text{ cm}$ làm vừa đủ $12$ cạnh của khung chóp cụt tứ giác đều có cạnh đáy lớn gấp $3$ lần cạnh đáy nhỏ ($3x$ và $x$). Tìm $x$ ($\text{cm}$) để thể tích khối chóp cụt đạt lớn nhất.
- **Cách 1 (Giải tích chuẩn + Mẹo bình phương $V^2$):**
  1. Từ $4(3x) + 4x + 4AA' = 280 \Rightarrow AA' = 70 - 4x$.
  2. Bán kính hai đáy: $OA = \frac{3x\sqrt{2}}{2},\ O'A' = \frac{x\sqrt{2}}{2} \Rightarrow h^2 = AA'^2 - (OA-O'A')^2 = (70-4x)^2 - 2x^2 = 14(x^2-40x+350)$, miền $0 < x < 20 - 5\sqrt{2}$.
  3. Thể tích $V = \frac{h}{3}(9x^2+x^2+3x^2) = \frac{13}{3}x^2 h \Rightarrow V^2 = \frac{2366}{9} x^4(x^2-40x+350)$.
  4. Xét $g(x) = x^4(x^2-40x+350) \Rightarrow g'(x) = 2x^3(3x^2-100x+700) = 2x^3(x-10)(3x-70) = 0 \Rightarrow x = 10$ (nhận vì $10 < 20-5\sqrt{2} \approx 12{,}93$; loại $x = \frac{70}{3}$).
- **Cách 2 (Casio `MENU 8` Quét bảng):** Nhập $f(x) = x^2\sqrt{(70-4x)^2 - 2x^2}$, quét `Start 1`, `End 12`, `Step 1` thấy cực đại rõ rệt tại **`x = 10`**.
- **Đáp án:** **`10`**.

### Bài M14 (ĐVKT 2.2 — TLN TH — Máy bay chuyển động `t1 + t2` phút & Đài kiểm soát cao độ lẻ — Chuẩn Sở Hà Nội `18/12/2026`)
**Đề bài:** Đơn vị $1\text{ km}$. Máy bay bay thẳng đều từ $B(240;250;8)$ đến $C(170;225;8)$ trong $5$ phút, rồi giữ nguyên hướng và tốc độ bay tiếp $2$ phút tới $D$. Tính khoảng cách từ $D$ tới đài kiểm soát $A\!\left(0;0;\frac{3}{100}\right)$ (làm tròn hàng đơn vị).
- **Lời giải chuẩn:** $\overrightarrow{BC} = (-70;-25;0) \Rightarrow \overrightarrow{CD} = \frac{2}{5}\overrightarrow{BC} = (-28;-10;0) \Rightarrow D(142;215;8)$. Khi đó $AD = \sqrt{142^2 + 215^2 + \left(8 - \frac{3}{100}\right)^2} = \sqrt{66452{,}5209} \approx \mathbf{258}\text{ km}$. *(Lưu ý: luôn giữ nguyên tỉ số $\frac{t_2}{t_1}$ và không bỏ qua cao độ đài kiểm soát!)*.
- **Đáp án:** **`258`**.

---

## PHẦN 5. CHECKLIST KIỂM TRA NHANH 15 PHÚT CUỐI GIỜ (KHÓA CHẶT 9+ ĐIỂM)

> **Kỷ luật phòng thi:** Kết thúc toàn bài ở phút thứ `75`, dành trọn **15 phút cuối** quét ngược theo 5 chốt chặn sau:

### Chốt 1 — Phần II Đúng/Sai (4,0 điểm — Ưu tiên số 1 vì mất 1 ý mất ngay `0,5đ`!)
- [ ] Kiểm tra lại mọi câu có từ **"điểm cực trị ($x_0$)"** vs **"giá trị cực trị ($y_0$)"** — đã đọc đúng hoành độ hay tung độ chưa?
- [ ] Kiểm tra lại mọi câu **đồ thị $f'(x)$** — đã đếm số lần **cắt xuyên** $Ox$ (bỏ nghiệm kép tiếp xúc) chưa?
- [ ] Kiểm tra lại mọi ý tính toán trong Câu 1, 2, 3, 4 bằng **luồng kiểm chứng thứ 2** (bấm `CALC` / `MENU 5` / `MENU 6` độc lập với bài giải nháp).
- [ ] Kiểm tra lại **tâm đối xứng** (giao TCĐ và TCX) và **tọa độ hình chiếu / đối xứng** (đúng dấu âm/dương từng trục $x, y, z$).

### Chốt 2 — Phần III Trả lời ngắn (3,0 điểm — Không có đáp án A/B/C/D để loại trừ!)
- [ ] **Quy tắc làm tròn:** Đề yêu cầu *"hàng phần mười"* (`x,x`) hay *"hàng phần trăm"* (`x,xx`) hay *"hàng đơn vị"*? Đã giữ nguyên phân số/biến nhớ ở bước trung gian và chỉ làm tròn ở bước cuối cùng chưa?
- [ ] **Giới hạn 4 ký tự phiếu tô (QĐ 764):** Đáp số có vượt quá 4 ký tự (tính cả dấu `-` và dấu phẩy `,`) không? Nếu vượt 4 ký tự $\Rightarrow$ **báo động đỏ**, kiểm tra lại ngay xem có quên đổi đơn vị (ví dụ triệu đồng thay vì đồng, km thay vì m)!
- [ ] **Bẫy đổi đơn vị ẩn:** Đề cho trục tọa độ đơn vị `10 m` hoặc `100 m` (như Đề 102 C5, Đề 103 C5), vận tốc `km/h` với thời gian `phút` $\Rightarrow$ đã nhân hệ số quy đổi về đúng đơn vị câu hỏi chưa?
- [ ] **Đề hỏi đại lượng nào?** Hỏi **giá bán $p$** hay **sản lượng $x$**? Hỏi **phương sai $s^2$** hay **độ lệch chuẩn $s$**? Hỏi **$x + y + z$** hay **$a + 2b + 3c$**?
- [ ] **Bẫy Thuế & Lực ẩn (Mới 2026–2027):** Thuế đánh trên **doanh thu** ($0{,}85 R(x)$) hay trên **lợi nhuận** ($0{,}8 L(x)$)? Bài toán cần cẩu nâng ô tô có **trừ trọng lượng khung sắt** không? Bài toán Đông–Tây–Nam–Bắc đã kiểm tra dấu âm/dương theo đúng quy ước trục $Ox, Oy$ chưa?

### Chốt 3 — Kiểm tra Miền xác định & Điều kiện biên
- [ ] Bài toán tối ưu hình học/kinh tế: nghiệm $x_0$ có nằm trong miền $(0; x_{\max})$ không? Nếu $x$ là số nguyên (số sản phẩm/khách/căn hộ) mà $x_0$ lẻ, đã kiểm tra hai số nguyên kề chưa?
- [ ] Cực trị tâm tỉ cự $\left|\sum \alpha_i \overrightarrow{MA_i}\right|$: đã nhân hệ số $|\sum \alpha_i|$ vào khoảng cách $MI_{\min}$ chưa?

### Chốt 4 — Chốt chặn Chương III (Mẫu số liệu ghép nhóm)
- [ ] Tính khoảng biến thiên $R$: đã **gạch bỏ** các nhóm có tần số $0$ ở hai đầu bảng chưa?
- [ ] Tính phương sai/độ lệch chuẩn trên Casio: chắc chắn đọc **`σ²x` / `σx`** (KHÔNG phải `s²x` / `sx`)?
- [ ] Tính khoảng tứ phân vị $\Delta_Q$: chắc chắn tính bằng **công thức nội suy chuẩn**, KHÔNG đọc `Q1, Q3` từ `MENU 6` Casio?
- [ ] Nếu đề cho **Biểu đồ cột (Histogram)** hoặc **tần số ẩn $x, (m, n)$**: đã đọc đúng chiều cao từng cột, giải đúng $m, n$ từ $\bar{x}$ / $Q_2$ và kiểm tra lại tổng $\sum m_i = n$ chưa?

### Chốt 5 — Soát phiếu tô (3 phút cuối)
- [ ] Tô đủ 12 câu Phần I, 16 ô Đ/S Phần II, 6 ô số Phần III (ghi dấu phẩy `,` rõ ràng, không ghi đơn vị đo, không lệch dòng giữa các mã đề).
