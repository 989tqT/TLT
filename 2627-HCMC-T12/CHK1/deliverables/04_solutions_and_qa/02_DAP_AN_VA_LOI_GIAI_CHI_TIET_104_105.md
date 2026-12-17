# ĐÁP ÁN CHẤM NHANH & LỜI GIẢI CHI TIẾT BỘ ĐỀ THI THỬ BATCH 2 (MÃ ĐỀ 104 – 105)
**Sở GD&ĐT TP.HCM — Toán 12 Cuối Học kì I (2026–2027) | Kiểm chứng Toán học Python (`solve_and_verify_batch2.py` — `PASS 100%`)**

---

## PHẦN A. BẢNG ĐÁP ÁN CHẤM NHANH

### 1. Phần I — Trắc nghiệm 4 lựa chọn (`0,25 điểm/câu`)

| Mã đề | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **104** | B | C | D | A | B | D | C | A | B | D | A | C |
| **105** | C | B | A | D | A | D | B | C | A | B | C | D |

### 2. Phần II — Trắc nghiệm Đúng/Sai (`1 ý: 0,1đ | 2 ý: 0,25đ | 3 ý: 0,5đ | 4 ý: 1,0đ`)

| Mã đề | Câu 1 (`a-b-c-d`) | Câu 2 (`a-b-c-d`) | Câu 3 (`a-b-c-d`) | Câu 4 (`a-b-c-d`) |
| :---: | :---: | :---: | :---: | :---: |
| **104** | Đ – Đ – S – Đ | Đ – Đ – S – Đ | Đ – Đ – Đ – S | Đ – Đ – Đ – S |
| **105** | Đ – S – Đ – Đ | Đ – Đ – Đ – S | Đ – Đ – S – Đ | S – Đ – Đ – Đ |

### 3. Phần III — Trả lời ngắn (`0,5 điểm/câu`)

| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Câu 6 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **104** | `5` | `200` | `87,9` | `300` | `15` | `45` |
| **105** | `4` | `972` | `10,4` | `12` | `39` | `0,75` |

---

## PHẦN B. LỜI GIẢI CHI TIẾT & GHI CHÚ BẪY CẦN TRÁNH — MÃ ĐỀ 104

### Phần I (Đề 104)
- **Câu 1 (B):** Trên $(-2; 0)$, $f'(x) < 0$ nên hàm số nghịch biến trên $(-2; 0)$.
- **Câu 2 (C):** Đồ thị $f'(x)$ **cắt xuyên** trục $Ox$ (đổi dấu) tại đúng $2$ điểm $x = -2$ và $x = 1$; tại $x = 3$ chỉ tiếp xúc (nghiệm bội chẵn, không đổi dấu) $\Rightarrow$ có **$2$** điểm cực trị. *(Bẫy: đếm nhầm nghiệm kép $x = 3$!).*
- **Câu 3 (D):** Từ đồ thị trên $[-2; 3]$, tung độ thấp nhất bằng $-3$ tại $x = 1$.
- **Câu 4 (A):** Mẫu $2 - x = 0 \Leftrightarrow x = 2$ (TCĐ); $\lim_{x\to\pm\infty}\frac{3x+5}{-x+2} = -3$ (TCN). *(Bẫy đảo vị trí $2 - x$!).*
- **Câu 5 (B):** TCĐ $x = 1$, TCN $y = 2$, cắt $Oy$ tại $(0; 3)$ và $Ox$ tại $\left(\frac{3}{2}; 0\right) \Rightarrow y = \frac{2x-3}{x-1}$.
- **Câu 6 (D):** $\overrightarrow{B'C'} = \overrightarrow{BC}$, đưa về chung gốc $B$: $(\overrightarrow{DB}, \overrightarrow{BC}) = 180^\circ - \widehat{DBC} = 180^\circ - 45^\circ = 135^\circ$. *(Bẫy góc vectơ nối đuôi!).*
- **Câu 7 (C):** Đối xứng qua trục $Oz$ giữ nguyên $z$, đổi dấu $x, y \Rightarrow (-3; 4; 5)$.
- **Câu 8 (A):** $R = 70 - 45 = 25$.
- **Câu 9 (B):** $n = 40 \Rightarrow \frac{n}{4} = 10 \in (6; 18] \Rightarrow Q_1 \in [3; 5)$.
- **Câu 10 (D):** $s^2 = 3{,}5^2 = 12{,}25$.
- **Câu 11 (A):** $y = x - 2 + \frac{4}{x-2} \Rightarrow y' = 1 - \frac{4}{(x-2)^2} = 0 \Leftrightarrow x = 0$ ($y_{\text{CĐ}} = -4$) hoặc $x = 4$ ($y_{\text{CT}} = 4$). Tích $y_{\text{CĐ}}\cdot y_{\text{CT}} = -16$.
- **Câu 12 (C):** $\overrightarrow{AB} = (2; 2; -1),\ \overrightarrow{AC} = (1; -2; 2) \Rightarrow AB = AC = 3$; $\cos\widehat{BAC} = \frac{2 - 4 - 2}{3\cdot 3} = -\frac{4}{9}$.

### Phần II (Đề 104)
- **Câu 1 (`Đ – Đ – S – Đ`):** $y = x + 2 + \frac{4}{x-1}$.
  - a) Đúng ($D = \mathbb{R}\setminus\{1\}$, TCĐ $x = 1$).
  - b) Đúng (TCX $y = x + 2$, tâm đối xứng $I = \{x=1\}\cap\{y=x+2\} = (1; 3)$).
  - c) Sai ($y' = 1 - \frac{4}{(x-1)^2} < 0$ trên $(-1; 1)$ và $(1; 3)$, hàm nghịch biến và gián đoạn tại $x = 1$).
  - d) Đúng ($y' = 0 \Leftrightarrow x = 3 \in [2; 5]$; $f(2) = 8,\ f(3) = 7,\ f(5) = 8 \Rightarrow \min_{[2;5]} f = 7$).
- **Câu 2 (`Đ – Đ – S – Đ`):**
  - a) Đúng: $R(x) = x\cdot p(x) = 60x - 0{,}002x^3$.
  - b) Đúng: $C(10) = 200 + 360 = 560$ triệu đồng.
  - c) **Sai (Bẫy thuế doanh thu!):** Sau khi trừ $10\%$ thuế doanh thu, doanh thu còn $0{,}9R(x) = 54x - 0{,}0018x^3 \Rightarrow L(x) = -0{,}0018x^3 + 18x - 200$.
  - d) Đúng: $L'(x) = -0{,}0054x^2 + 18 = 0 \Leftrightarrow x = \frac{100}{\sqrt{3}} \approx 57{,}735 \approx 57{,}7$ tấn.
- **Câu 3 (`Đ – Đ – Đ – S`):**
  - a) Đúng: $B'(6; 8; 4)$. b) Đúng: $\overrightarrow{SO'} = (-3; -4; -3)$. c) Đúng: $SO' = \sqrt{9+16+9} = \sqrt{34}\text{ m}$.
  - d) Sai: $\overrightarrow{SB'} = (3; 4; -3) \Rightarrow \overrightarrow{SO'}\cdot\overrightarrow{SB'} = -9 - 16 + 9 = -16 < 0 \Rightarrow$ góc tù!
- **Câu 4 (`Đ – Đ – Đ – S`):** Đọc tần số từ biểu đồ cột: `[20;40): 6`, `[40;60): 14`, `[60;80): 18`, `[80;100): 9`, `[100;120): 3`.
  - a) Đúng ($n = 50$, $R = 120 - 20 = 100$). b) Đúng ($\frac{n}{4} = 12{,}5 \in (6; 20] \Rightarrow Q_1 \in [40; 60)$).
  - c) Đúng: $Q_1 = 40 + \frac{12{,}5 - 6}{14}\cdot 20 = \frac{345}{7}$; $Q_3 = 60 + \frac{37{,}5 - 20}{18}\cdot 20 = \frac{715}{9} \Rightarrow \Delta_Q = \frac{1900}{63} \approx 30{,}16$.
  - d) Sai: $\bar{x} = 65{,}6 \Rightarrow s^2 = 452{,}64 \Rightarrow s \approx 21{,}28 < 22$ phút.

### Phần III (Đề 104)
- **Câu 1 (`5`):** Chia đa thức: $y = 2x + (m - 1) + \frac{m + 4}{x - 1}$. Để có TCX cần $m + 4 \neq 0 \Leftrightarrow m \neq -4$. TCX $y = 2x + m - 1$ qua $M(3; 10) \Leftrightarrow 6 + m - 1 = 10 \Leftrightarrow m = 5$ (thỏa mãn $m \neq -4$).
- **Câu 2 (`200`):** Thuế TNDN $20\%$ đánh **trên lợi nhuận** nên $L_{\text{sau}}(x) = 0{,}8 L_{\text{trước}}(x)$ — **KHÔNG làm thay đổi sản lượng tối ưu $x$**! Ta có $L_{\text{trước}}(x) = x(1460 - 2{,}4x) - (10000 + 500x - 1{,}2x^2 + 0{,}004x^3) = -0{,}004x^3 - 1{,}2x^2 + 960x - 10000$. Cho $L'_{\text{trước}}(x) = -0{,}012(x^2 + 200x - 80000) = 0 \Leftrightarrow x = 200$ (vì $x > 0$).
- **Câu 3 (`87,9`):** $y = x - 1 + \frac{4}{x - 2}$ có tâm đối xứng $I(2; 1)$. Cầu ngắn nhất $AB$ nối hai điểm đối xứng nhau qua $I$ sao cho $IM$ nhỏ nhất với $M(2 + u; 1 + u + \frac{4}{u})$ ($u > 0$). Ta có $IM^2 = u^2 + (u + \frac{4}{u})^2 = 2u^2 + \frac{16}{u^2} + 8 \ge 8\sqrt{2} + 8$ (AM-GM tại $u = \sqrt[4]{8}$). Vậy $AB_{\min} = 2\sqrt{8 + 8\sqrt{2}} \times 10 \approx 87{,}8947 \approx 87{,}9\text{ m}$.
- **Câu 4 (`300`):** $OA \le 500 \Leftrightarrow 240^2 + 320^2 + z^2 \le 500^2 \Leftrightarrow z^2 \le 90000 \Leftrightarrow z \le 300\text{ km}$.
- **Câu 5 (`15`):** $\overrightarrow{BC} = (4; 4; 4)$, tham số hóa $H(-2 + 4t; 4t; 5 + 4t)$ ($0 \le t \le 1$) $\Rightarrow \overrightarrow{AH} = (-4 + 4t; 4t; 2 + 4t)$. Vuông góc: $\overrightarrow{AH}\cdot\overrightarrow{BC} = 0 \Leftrightarrow 4(-4+4t) + 4(4t) + 4(2+4t) = 0 \Leftrightarrow t = \frac{1}{6} \in [0; 1] \Rightarrow H\left(-\frac{4}{3}; \frac{2}{3}; \frac{17}{3}\right) \Rightarrow T = 3a + 3b + 3c = -4 + 2 + 17 = 15$.
- **Câu 6 (`45`):** $\bar{x} = \frac{6\cdot 15 + 12\cdot 45 + 75x + 6\cdot 105}{24 + x} = 60 \Leftrightarrow 1260 + 75x = 1440 + 60x \Leftrightarrow x = 12$ ($n = 36$). Khi đó $Q_1 = 30 + \frac{9 - 6}{12}\cdot 30 = 37{,}5$; $Q_3 = 60 + \frac{27 - 18}{12}\cdot 30 = 82{,}5 \Rightarrow \Delta_Q = 82{,}5 - 37{,}5 = 45$.

---

## PHẦN C. LỜI GIẢI CHI TIẾT & GHI CHÚ BẪY CẦN TRÁNH — MÃ ĐỀ 105

### Phần I (Đề 105)
- **Câu 1 (C):** Trên $(-1; 0)$ đồ thị đi lên từ trái sang phải $\Rightarrow$ đồng biến.
- **Câu 2 (B):** $f'(x)$ đổi dấu từ $-$ sang $+$ qua $x = 3$ (và hàm xác định tại $x = 3$) $\Rightarrow x_{\text{CT}} = 3$.
- **Câu 3 (A):** $M = 5$ (tại $x = 0$), $m = -4$ (tại $x = 2$) $\Rightarrow M + m = 1$.
- **Câu 4 (D):** Chia đa thức: $\frac{-x^2 + 5x - 3}{x + 2} = -x + 7 - \frac{17}{x + 2} \Rightarrow$ TCX $y = -x + 7$.
- **Câu 5 (A):** TCĐ $x = 1$, TCX $y = x - 1$, hai cực trị $(0; -2)$ và $(2; 2) \Rightarrow y = \frac{x^2 - 2x + 2}{x - 1}$.
- **Câu 6 (D):** Hai cạnh đối của tứ diện đều vuông góc nhau $\Rightarrow \overrightarrow{AB}\cdot\overrightarrow{CD} = 0$.
- **Câu 7 (B):** Sắp đúng thứ tự $\vec{i}, \vec{j}, \vec{k}$: $M(-2; 3; 4) \Rightarrow$ chiếu lên $(Oxy)$ là $(-2; 3; 0)$. *(Bẫy đảo thứ tự $3\vec{j} - 2\vec{i}$!).*
- **Câu 8 (C):** $x_3 = \frac{160 + 165}{2} = 162{,}5$.
- **Câu 9 (A):** $\frac{3n}{4} = 30 \in (28; 36] \Rightarrow Q_3 \in [40; 50)$.
- **Câu 10 (B):** $s_A < s_B \Rightarrow$ dây chuyền $A$ có khối lượng đồng đều hơn.
- **Câu 11 (C):** $y' = 3x^2 - 6x = 0 \Leftrightarrow x = 0 \Rightarrow A(0; 4)$ hoặc $x = 2 \Rightarrow B(2; 0) \Rightarrow AB = \sqrt{4 + 16} = 2\sqrt{5}$.
- **Câu 12 (D):** $\vec{a}\cdot\vec{b} = 6 + 2(m - 1) - 3m = 0 \Leftrightarrow 4 - m = 0 \Leftrightarrow m = 4$.

### Phần II (Đề 105)
- **Câu 1 (`Đ – S – Đ – Đ`):** Từ đồ thị parabol: $f'(x) = (x - 1)(x - 3)$.
  - a) Đúng ($f'(x) < 0$ trên $(1; 3)$). b) Sai ($f'$ đổi từ $-$ sang $+$ qua $x = 3 \Rightarrow$ cực tiểu tại $x = 3$).
  - c) Đúng (nghịch biến trên $[1; 3]$ nên $f(1) > f(2) > f(3)$).
  - d) Đúng: $g'(x) = f'(x) + 1 = x^2 - 4x + 4 = (x - 2)^2 \ge 0\ \forall x \in [1; 3]$ (bằng $0$ tại hữu hạn điểm $x = 2$).
- **Câu 2 (`Đ – Đ – Đ – S`):**
  - a) Đúng ($h(0) = 8$). b) Đúng ($v(t) = h'(t) = -3t^2 + 24t + 27$).
  - c) Đúng ($a(t) = -6t + 24 > 0$ trên $(0; 4) \Rightarrow v_{\max} = v(4) = 75\text{ m/s}$).
  - d) Sai ($v(t) = 0 \Leftrightarrow t = 9 \in [0; 14] \Rightarrow h_{\max} = h(9) = 494\text{ m} \neq 500\text{ m}$).
- **Câu 3 (`Đ – Đ – S – Đ`):** $I(4; 3; 4),\ K(8; 6; 2)$.
  - a) Đúng. b) Đúng ($IK = \sqrt{4^2 + 3^2 + (-2)^2} = \sqrt{29}$).
  - c) Sai ($\overrightarrow{IA} = (-4; -3; -4),\ \overrightarrow{IB} = (4; -3; -4) \Rightarrow \overrightarrow{IA}\cdot\overrightarrow{IB} = -16 + 9 + 16 = 9 > 0 \Rightarrow$ góc nhọn!).
  - d) Đúng (trải phẳng tường $BCC'B'$ cùng mặt sàn $(Oxy)$ qua bản lề $BC$: $K(8; 6; 2) \mapsto K^*(8 + 2; 6; 0) = (10; 6; 0) \Rightarrow (AM + MK)_{\min} = AK^* = \sqrt{10^2 + 6^2} = 2\sqrt{34}\text{ m}$).
- **Câu 4 (`S – Đ – Đ – Đ`):**
  - a) **Sai (Bẫy nhóm tần số $0$!):** Nhóm $[20; 30)$ của lớp 12A có tần số $0$ nên $R_A = 70 - 30 = 40$ phút.
  - b) Đúng ($n = 40$, $\frac{3n}{4} = 30 \in (24; 36] \Rightarrow Q_3 \in [50; 60)$).
  - c) Đúng: $Q_1(12A) = 40 + \frac{10 - 8}{16}\cdot 10 = 41{,}25$; $Q_3(12A) = 50 + \frac{30 - 24}{12}\cdot 10 = 55 \Rightarrow \Delta_Q = 13{,}75$.
  - d) Đúng: $s_A = \sqrt{81} = 9{,}0 < s_B = \sqrt{130} \approx 11{,}40 \Rightarrow$ lớp 12A đồng đều hơn.

### Phần III (Đề 105)
- **Câu 1 (`4`):** Chia đa thức: $y = x + m + \frac{3 - m}{x + 1}$ (điều kiện có TCX: $m \neq 3$). TCX $y = x + m$ tạo với $Ox, Oy$ tam giác vuông cân diện tích $S = \frac{m^2}{2} = 8 \Leftrightarrow m = 4$ (do $m > 0$ và $4 \neq 3$).
- **Câu 2 (`972`):** Gọi chiều rộng đáy $w$, chiều dài $2w$, chiều cao $h$ ($w, h > 0$). Diện tích toàn phần không nắp: $2w^2 + 6wh = 486 \Rightarrow h = \frac{243 - w^2}{3w}$. Thể tích $V(w) = 2w^2h = \frac{2}{3}(243w - w^3)$ ($0 < w < \sqrt{243}$). $V'(w) = 0 \Leftrightarrow w = 9 \Rightarrow h = 6 \Rightarrow V_{\max} = 9\cdot 18\cdot 6 = 972\text{ cm}^3$.
- **Câu 3 (`10,4`):** Đặt góc nghiêng nếp gấp với cạnh dài là $\theta$, chiều rộng $W = 8\text{ cm}$. Khi gấp góc chạm cạnh dưới, độ dài nếp gấp $y(\theta) = \frac{W}{2\sin\theta\cos^2\theta}$. Đặt $u = \sin\theta \in (0; 1)$: $y$ nhỏ nhất khi $u(1 - u^2)$ lớn nhất $\Leftrightarrow u = \frac{1}{\sqrt{3}}$ (kiểm tra cạnh trên bị gấp có độ dài $a = 6\sqrt{2} \approx 8{,}49 < 12\text{ cm}$, thỏa mãn!). Khi đó $y_{\min} = \frac{3\sqrt{3}}{4}\cdot 8 = 6\sqrt{3} \approx 10{,}392 \approx 10{,}4\text{ cm}$.
- **Câu 4 (`12`):** $\overrightarrow{AB} = (6; 12; 12) \Rightarrow AB = \sqrt{36 + 144 + 144} = 18\text{ m}$. Tại độ sâu $4\text{ m}$ ($z_M = -4$), tỉ số $t = \frac{-4 - (-12)}{0 - (-12)} = \frac{2}{3} \Rightarrow AM = \frac{2}{3}\cdot 18 = 12\text{ m}$.
- **Câu 5 (`39`):** Trọng tâm $\triangle ABC$ là $G(1; 1; 2) \Rightarrow \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG} \Rightarrow f = 3(MG + MD)$. Vì $z_G = 2 > 0$ và $z_D = 10 > 0$ ($G, D$ cùng phía $(Oxy)$), lấy đối xứng $D'(4; 5; -10)$ qua $(Oxy)$. Khi đó $(MG + MD)_{\min} = GD' = \sqrt{3^2 + 4^2 + 12^2} = 13 \Rightarrow f_{\min} = 3\cdot 13 = 39$.
- **Câu 6 (`0,75`):** $n = 40 \Rightarrow \frac{n}{2} = 20$. Từ $Q_2 = 3{,}25 \in [3{,}0; 3{,}5)$: $3{,}0 + \frac{20 - (4 + m)}{16}\cdot 0{,}5 = 3{,}25 \Leftrightarrow \frac{16 - m}{32} = 0{,}25 \Leftrightarrow m = 8 \Rightarrow n_{\text{cuối}} = 40 - 4 - 8 - 16 - 8 = 4$. Tính tứ phân vị: $Q_1 = 2{,}5 + \frac{10 - 4}{8}\cdot 0{,}5 = 2{,}875$; $Q_3 = 3{,}5 + \frac{30 - 28}{8}\cdot 0{,}5 = 3{,}625 \Rightarrow \Delta_Q = 3{,}625 - 2{,}875 = 0{,}75$.
