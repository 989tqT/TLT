# ĐÁP ÁN & LỜI GIẢI CHI TIẾT BỘ ĐỀ THI THỬ BATCH 3 (MÃ ĐỀ 106 – 107 – 108 – 109 – 110)
**Sở GD&ĐT TP.HCM — Toán 12 HK1 (2026–2027) | Kiểm chứng Python 100% (`verified_bank_batch3.json`)**

---

## A. BẢNG ĐÁP ÁN CHẤM NHANH (5 MÃ ĐỀ ĐỘC LẬP `106–110`)

### 1. Phần I — Trắc nghiệm Nhiều lựa chọn (`0,25 đ/câu`)

| Mã đề | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **106** | A | C | B | D | A | C | B | A | D | C | B | D |
| **107** | B | C | A | D | C | A | D | B | A | C | D | B |
| **108** | C | D | B | A | B | D | A | C | B | A | C | D |
| **109** | D | A | C | B | D | B | A | C | B | D | A | C |
| **110** | B | A | D | C | A | C | D | B | C | A | B | D |

### 2. Phần II — Trắc nghiệm Đúng / Sai (`1,0 đ/câu` theo thang lũy tiến QĐ 764)

| Mã đề | Câu 1 (a-b-c-d) | Câu 2 (a-b-c-d) | Câu 3 (a-b-c-d) | Câu 4 (a-b-c-d) |
| :---: | :---: | :---: | :---: | :---: |
| **106** | Đ – Đ – S – Đ | Đ – Đ – S – Đ | Đ – Đ – Đ – S | Đ – Đ – Đ – S |
| **107** | Đ – Đ – S – Đ | Đ – Đ – Đ – S | Đ – Đ – Đ – S | Đ – Đ – S – Đ |
| **108** | Đ – Đ – Đ – S | Đ – Đ – Đ – S | Đ – Đ – Đ – S | S – Đ – Đ – Đ |
| **109** | Đ – Đ – Đ – S | Đ – Đ – Đ – S | Đ – Đ – Đ – S | Đ – Đ – Đ – S |
| **110** | Đ – Đ – Đ – S | Đ – Đ – Đ – S | Đ – Đ – S – Đ | Đ – Đ – Đ – S |

### 3. Phần III — Trắc nghiệm Trả lời ngắn (`0,5 đ/câu`)

| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Câu 6 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **106** | `3` | `288` | `1250` | `68` | `56` | `6,65` |
| **107** | `3` | `75,4` | `33,7` | `13` | `260` | `11,1` |
| **108** | `10` | `130` | `284` | `18` | `21` | `2,82` |
| **109** | `34` | `3600` | `452` | `24` | `26` | `17,8` |
| **110** | `9` | `1300` | `3888` | `486` | `70` | `5,16` |

---

## B. LỜI GIẢI CHI TIẾT MÃ ĐỀ `106` (`T12-CHK1-20261216-106-thiquocthuan`)

### Phần I (Trọng tâm TH)
- **C8 (`A`):** Nhóm đầu $[10; 15)$ có tần số bằng $0$ nên bị loại $\Rightarrow R = 35 - 15 = 20$. *(Bẫy tần số $0$!)*
- **C11 (`B`):** $y' = -3x^2 + 6x + 9 = 0 \Leftrightarrow x = -1$ ($y_{\text{CT}} = -10$) hoặc $x = 3$ ($y_{\text{CĐ}} = 22$) $\Rightarrow y_{\text{CĐ}} - y_{\text{CT}} = 22 - (-10) = 32$.
- **C12 (`D`):** $\vec{w} = \vec{u} - 2\vec{v} = (2; 3; -6) \Rightarrow |\vec{w}| = \sqrt{4 + 9 + 36} = 7$.

### Phần II
- **Câu 1 (`Đ – Đ – S – Đ`):** $f(x) = x - 1 + \dfrac{4}{x - 1}$. TCĐ $x=1$, TCX $y=x-1$, tâm $I(1;0)$ (`a,b` Đúng). $f'(x) = 1 - \dfrac{4}{(x-1)^2} < 0$ trên $(-1;1)$ và $(1;3)$ nên `c` Sai. Trên $[2;6]$: $f(2)=5, f(3)=4, f(6)=5{,}8 \Rightarrow \min = 4$ (`d` Đúng).
- **Câu 2 (`Đ – Đ – S – Đ`):** $R(x)=260x$ (`a` Đúng); $C(10)=1000-600-280+420=540$ (`b` Đúng). $L(x) = -x^3 + 6x^2 + 288x - 420 \Rightarrow L'(x) = -3x^2 + 12x + 288 = 0 \Leftrightarrow x = 12 \in [1;18]$ (`c` Sai vì ghi $14$). $L_{\max} = L(12) = 2172$ nghìn đồng (`d` Đúng).
- **Câu 3 (`Đ – Đ – Đ – S`):** $|\vec{u}| = \sqrt{40^2+20^2+5^2} = 45$ (`a` Đúng); $\vec{v} = \dfrac{900}{45}\vec{u} = (800;400;100)$ (`b` Đúng). Sau $3$ phút $=\frac{1}{20}$ giờ: $B = (100;50;3) + \frac{1}{20}(800;400;100) = (140;70;8)$ (`c` Đúng). $OB = \sqrt{140^2+70^2+8^2} = \sqrt{24564} \approx 156{,}73 > 150\text{ km}$ nên máy bay đã ra ngoài phạm vi $150\text{ km}$ (`d` Sai).
- **Câu 4 (`Đ – Đ – Đ – S`):** $n = 60, R = 30$ (`a` Đúng). $Q_1 = 15 + \frac{15-12}{18}\cdot 5 = \frac{95}{6}$; $Q_3 = 20 + \frac{45-30}{16}\cdot 5 = 24{,}6875$ (`b` Đúng). $\Delta_Q = \frac{425}{48} \approx 8{,}85$ (`c` Đúng). Ngưỡng ngoại lệ trên: $Q_3 + 1{,}5\Delta_Q = 37{,}96875 < 39 \Rightarrow 39$ **LÀ giá trị ngoại lệ** (`d` Sai).

### Phần III (TLN)
- **Câu 1 (`3`):** $y = mx - 2 + \dfrac{5}{x+1}$ có TCX $y = mx - 2$. Vuông góc với $d: y = -\frac{1}{3}x + 2 \Leftrightarrow m\cdot\left(-\frac{1}{3}\right) = -1 \Leftrightarrow m = 3$.
- **Câu 2 (`288`):** $xy = 200 \Rightarrow S(x) = (x+2)(y+4) = 208 + 4x + \dfrac{400}{x}$. $S'(x) = 0 \Leftrightarrow x = 10 \Rightarrow S_{\min} = 208 + 40 + 40 = 288\text{ cm}^2$.
- **Câu 3 (`1250`):** $A(x;0)$ ($x>270$), $B(0;y)$ thẳng hàng với $M(270;640) \Rightarrow y = \dfrac{640x}{x-270}$. Tối ưu $L(x) = \sqrt{x^2 + \frac{640^2x^2}{(x-270)^2}}$ đạt cực tiểu tại $x = 270 + 270^{1/3}\cdot 640^{2/3} = 270 + 480 = 750\text{ m} \Rightarrow y = 1000\text{ m} \Rightarrow AB_{\min} = \sqrt{750^2 + 1000^2} = 1250\text{ m}$.
- **Câu 4 (`68`):** $\overrightarrow{MN} = (5;4;5) \Rightarrow A = \vec{F}\cdot\overrightarrow{MN} = 4\cdot 5 + (-3)\cdot 4 + 12\cdot 5 = 68\text{ J}$.
- **Câu 5 (`56`):** Tâm tỉ cự $I = \frac{A+B+2C}{4} = (1;2;1)$. Hình chiếu $I$ lên $(Oxz)$ là $M(1;0;1) \Rightarrow P_{\min} = MA^2+MB^2+2MC^2 = 12 + 44 + 0 = 56$.
- **Câu 6 (`6,65`):** $n=60$; $Q_1 = 10 + \frac{15-8}{16}\cdot 4 = 11{,}75$; $Q_3 = 18 + \frac{45-44}{10}\cdot 4 = 18{,}4 \Rightarrow \Delta_Q = 18{,}4 - 11{,}75 = 6{,}65$.

---

## C. LỜI GIẢI CHI TIẾT MÃ ĐỀ `107` (`T12-CHK1-20261216-107-thiquocthuan`)

### Phần I (Trọng tâm TH)
- **C6 (`A`):** Gọi $M$ là trung điểm $BC \Rightarrow |\overrightarrow{AB}+\overrightarrow{AC}| = 2AM = 2\cdot\frac{4\sqrt{3}}{2} = 4\sqrt{3}$.
- **C11 (`D`):** $y'=3x^2-12x+9=0 \Leftrightarrow x=1, x=3 \Rightarrow 1^2+3^2 = 10$.
- **C12 (`B`):** $\cos(\vec{a},\vec{b}) = \dfrac{0-3+8}{\sqrt{9}\cdot\sqrt{25}} = \dfrac{5}{15} = \dfrac{1}{3}$.

### Phần II
- **Câu 1 (`Đ – Đ – S – Đ`):** $f' = 3x^2-6x-9$ (`a` Đúng); $f(-1)=10, f(3)=-22$ (`b` Đúng); trên $[-2;4]$: $M=10, m=-22 \Rightarrow M+m=-12$ (`c` Sai); $-22 < m < 10$ có $31$ số nguyên (`d` Đúng).
- **Câu 2 (`Đ – Đ – Đ – S`):** $C(0)=0$ (`a` Đúng), $C(20)=15$ (`b` Đúng), $C'(t) = \frac{600}{(t+20)^2}>0$ và TCN $y=30$ (`c` Đúng). $C(t)=25 \Leftrightarrow 30t=25t+500 \Leftrightarrow t=100$ phút (`d` Sai).
- **Câu 3 (`Đ – Đ – Đ – S`):** $\vec{v}=\vec{v}_0+\vec{v}_{\text{gió}}=(6;8;0)$ (`a,b` Đúng); $B = A + 20\vec{v} = (120;160;50)$ (`c` Đúng); $\vec{v}_0\cdot\vec{v}_{\text{gió}} = 8+7-9 = 6 > 0$ là góc nhọn (`d` Sai).
- **Câu 4 (`Đ – Đ – S – Đ`):** $R_{12A}=10-4=6 > R_{12B}=9-5=4$ (`a` Đúng). Lớp 12B có $Q_1=6, Q_3=8 \Rightarrow \Delta_{Q,12B}=2$ (`b` Đúng). Lớp 12A có $\Delta_{Q,12A}=\frac{329}{272}\approx 1{,}21 < 2$ (`c` Sai — **bẫy $R$ và $\Delta_Q$ ngược chiều!**). $s_{12A} \approx 0{,}89 < s_{12B} \approx 1{,}12$ (`d` Đúng).

### Phần III (TLN)
- **Câu 1 (`3`):** Với $m>0$: nếu $m \le 1$ thì $y(3) = \frac{3+m^2}{4} \le 1 < 5$ (loại); với $m>1$, $y' = \frac{1-m^2}{(x+1)^2}<0 \Rightarrow \max_{[1;3]} y = y(1) = \frac{1+m^2}{2} = 5 \Leftrightarrow m = 3$.
- **Câu 2 (`75,4`):** $h = \frac{16}{r^2} \Rightarrow S(r) = 2\pi(r^2 + \frac{16}{r})$. $S'(r)=0 \Leftrightarrow r=2 \Rightarrow S_{\min} = 24\pi \approx 75{,}4\text{ dm}^2$.
- **Câu 3 (`33,7`):** Nửa đường chéo hình vuông lớn là $5\sqrt{2}$; trung đoạn mặt bên là $d = 5\sqrt{2} - \frac{x}{2}$. Chiều cao chóp $h = \sqrt{d^2 - \left(\frac{x}{2}\right)^2} = \sqrt{50 - 5\sqrt{2}x}$ ($0 < x < 5\sqrt{2}$). $V(x) = \frac{1}{3}x^2\sqrt{50 - 5\sqrt{2}x}$ đạt cực đại tại $x = 4\sqrt{2} \Rightarrow V_{\max} = \frac{32\sqrt{10}}{3} \approx 33{,}7\text{ cm}^3$.
- **Câu 4 (`13`):** $A_1(3;4;-6)$, $A_2(0;0;6) \Rightarrow A_1A_2 = \sqrt{9+16+144} = 13$.
- **Câu 5 (`260`):** $A, B$ cùng phía $(Oyz)$ ($x>0$). Lấy đối xứng $A'(-2;1;-4)$ qua $(Oyz) \Rightarrow (MA+MB)_{\min} = A'B = \sqrt{6^2+8^2+24^2} = 26$ (đơn vị $10\text{ m}$) $= 260\text{ m}$.
- **Câu 6 (`11,1`):** $n=50$; $\bar{x} = \frac{173}{5} = 34{,}6$; $s^2 = \frac{3096}{25} = 123{,}84 \Rightarrow s = \sqrt{123{,}84} \approx 11{,}1$ phút.

---

## D. LỜI GIẢI CHI TIẾT MÃ ĐỀ `108` (`T12-CHK1-20261216-108-thiquocthuan`)

### Phần I (Trọng tâm TH)
- **C11 (`C`):** $y = x+1+\frac{9}{x+1} \Rightarrow$ hai cực trị $A(-4;-6), B(2;6) \Rightarrow AB = \sqrt{36+144} = 6\sqrt{5}$.
- **C12 (`D`):** $\vec{u}\cdot\vec{v} = 4m - 2m - 6 = 0 \Leftrightarrow m = 3$.

### Phần II
- **Câu 1 (`Đ – Đ – Đ – S`):** $f(x)=x-2+\frac{1}{x-2}$; TCĐ $x=2$, TCX $y=x-2$, tâm $I(2;0)$, cực trị $(1;-2)$ và $(3;2)$ (`a,b,c` Đúng). Trên $[3;6]$, $\min = f(3) = 2$ (`d` Sai).
- **Câu 2 (`Đ – Đ – Đ – S`):** $R(x)=58x-0{,}001x^3$; $C(10)=480$; $L(x)=-0{,}001x^3+30x-200$ (`a,b,c` Đúng). $L'(x)=0 \Leftrightarrow x=100 \in [1;120] \Rightarrow L_{\max}=L(100)=1800$ triệu đồng (`d` Sai).
- **Câu 3 (`Đ – Đ – Đ – S`):** $SA = \sqrt{3^2+0+4^2}=5\text{ m}$; $\vec{F}_1 = \frac{4000}{5}(-3;0;4)=(-2400;0;3200)$ (`a,b,c` Đúng). Tổng lực nâng $4\times 3200 = 12800\text{ N} = P_{\text{hàng}} + 800 \Rightarrow P_{\text{hàng}} = 12000\text{ N}$ (`d` Sai — **bẫy quên trừ khung thép!**).
- **Câu 4 (`S – Đ – Đ – Đ`):** Bỏ 2 nhóm tần số $0$ ở hai đầu $\Rightarrow R = 50 - 10 = 40$ (`a` Sai). $n/4=10 \in (8;22] \Rightarrow Q_1 \in [20;30)$ (`b` Đúng). $\Delta_Q = \frac{110}{3} - \frac{150}{7} = \frac{320}{21} \approx 15{,}24$ (`c` Đúng). $s = \sqrt{94} \approx 9{,}70 < 10$ (`d` Đúng).

### Phần III (TLN)
- **Câu 1 (`10`):** TCX $y=3x+m \Leftrightarrow 3x-y+m=0$. $d(O,\text{TCX}) = \frac{|m|}{\sqrt{10}} = \sqrt{10} \Leftrightarrow m=10$ (do $m>0$; dư $m+2=12\neq 0$).
- **Câu 2 (`130`):** $S(\theta) = 100\sin\theta(1+\cos\theta)$ đạt cực đại tại $\theta = \frac{\pi}{3} \Rightarrow S_{\max} = 75\sqrt{3} \approx 130\text{ cm}^2$.
- **Câu 3 (`284`):** $OA = \frac{\sqrt{60^2+80^2}}{2} = 50\text{ cm}$. Đặt $OI = z \in [0;90] \Rightarrow f(z) = 4\sqrt{2500+z^2} + (90 - z)$. $f'(z)=0 \Leftrightarrow z = \frac{50}{\sqrt{15}} \approx 12{,}91 \in [0;90] \Rightarrow f_{\min} = 90 + 50\sqrt{15} \approx 284\text{ cm}$.
- **Câu 4 (`18`):** $D = \frac{A+2B}{3} = (3;0;3) \Rightarrow T = 2(3) - 0 + 4(3) = 18$.
- **Câu 5 (`21`):** Tâm tỉ cự $I = \frac{2A-B+2C}{3} = (1;3;7) \Rightarrow F = 3MI \ge 3\cdot d(I,(Oxy)) = 3\cdot 7 = 21$.
- **Câu 6 (`2,82`):** $\frac{4\cdot 2 + 4k + 14\cdot 6 + 6\cdot 8}{24+k} = 5 \Leftrightarrow 140+4k = 120+5k \Leftrightarrow k = 20$ ($n=44$). $s^2 = \frac{31}{11} \approx 2{,}82$.

---

## E. LỜI GIẢI CHI TIẾT MÃ ĐỀ `109` (`T12-CHK1-20261216-109-thiquocthuan`)

### Phần I (Trọng tâm TH)
- **C6 (`B`):** $\triangle AB'D'$ đều cạnh $a\sqrt{2} \Rightarrow (\overrightarrow{AB'},\overrightarrow{AD'}) = 60^\circ$.
- **C11 (`A`):** $y'=6x^2-6x-12=0 \Leftrightarrow x=-1$ ($y_{\text{CĐ}}=11$), $x=2$ ($y_{\text{CT}}=-16$) $\Rightarrow 2(11)+(-16)=6$.
- **C12 (`C`):** $\overrightarrow{AB}=(2;-2;1)$, $\overrightarrow{AC}=(1;2;2) \Rightarrow \overrightarrow{AB}\cdot\overrightarrow{AC}=0$ và $AB=AC=3 \Rightarrow S_{\triangle ABC} = \frac{9}{2}$.

### Phần II
- **Câu 1 (`Đ – Đ – Đ – S`):** $f'=3x^2-3$, nghịch biến $(-1;1)$, $y_{\text{CĐ}}=4, y_{\text{CT}}=0$, $f(x)=3$ có 3 nghiệm (`a,b,c` Đúng). Trên $[-2;3]$: $f(3)=20 > 4$ (`d` Sai).
- **Câu 2 (`Đ – Đ – Đ – S`):** $v(t)=-0{,}15t^2+3t+6$; $a(t)=-0{,}3t+3$; $v(0)=6$, $v_{\max}=v(10)=21\text{ m/s}$ (`a,b,c` Đúng); $v(20)=6\neq 0$ (`d` Sai).
- **Câu 3 (`Đ – Đ – Đ – S`):** Hướng Bắc ngược tia $Ox$ (Nam) $\Rightarrow A(-6;8;0)$ (`a` Đúng); $OA=10\text{ đv} = 1\text{ km}$ (`b` Đúng); $B(2;4;6) \Rightarrow AB = \sqrt{64+16+36}=2\sqrt{29}\text{ đv} = 200\sqrt{29}\text{ m}$ (`c` Đúng); $\overrightarrow{OA}\cdot\overrightarrow{OB} = -12+32+0 = 20 > 0$ là góc nhọn (`d` Sai).
- **Câu 4 (`Đ – Đ – Đ – S`):** $n=40, R=10$ (`a` Đúng); Quán Q1 có $Q_1=8, Q_3=10{,}8 \Rightarrow \Delta_{Q,1}=2{,}8$ (`b` Đúng); ngưỡng ngoại lệ $10{,}8 + 1{,}5(2{,}8) = 15 < 16$ (`c` Đúng); $s_{\text{Q1}} \approx 2{,}03 < s_{\text{Q7}} \approx 2{,}61$ nên Q1 ổn định hơn (`d` Sai).

### Phần III (TLN)
- **Câu 1 (`34`):** $\lim\limits_{x\to+\infty} y = 4+1 = 5$; $\lim\limits_{x\to-\infty} y = -4+1 = -3 \Rightarrow T = 5^2 + (-3)^2 = 34$.
- **Câu 2 (`3600`):** $4x + y = 240 \Rightarrow S(x) = x(240-4x)$ đạt cực đại tại $x=30, y=120 \Rightarrow S_{\max} = 3600\text{ m}^2$.
- **Câu 3 (`452`):** $h = 12\left(1-\frac{r}{9}\right) \Rightarrow V(r) = 12\pi\left(r^2 - \frac{r^3}{9}\right)$. $V'(r)=0 \Leftrightarrow r=6 \Rightarrow V_{\max} = 144\pi \approx 452\text{ cm}^3$.
- **Câu 4 (`24`):** $D = A+C-B = (-1;2;7) \Rightarrow T = -1 + 4 + 21 = 24$.
- **Câu 5 (`26`):** $\overrightarrow{P_2P_1} = (-14+4t;\; -23+3t;\; 24) \Rightarrow d^2(t) = 25(t-5)^2 + 676 \ge 676 \Rightarrow d_{\min} = \sqrt{676} = 26\text{ m}$.
- **Câu 6 (`17,8`):** $n=80$; $Q_1 = 50 + \frac{20-8}{18}\cdot 10 = \frac{170}{3}$; $Q_3 = 70 + \frac{60-52}{18}\cdot 10 = \frac{670}{9} \Rightarrow \Delta_Q = \frac{160}{9} \approx 17{,}8\text{ kg}$.

---

## F. LỜI GIẢI CHI TIẾT MÃ ĐỀ `110` (`T12-CHK1-20261216-110-thiquocthuan`)

### Phần I (Trọng tâm TH)
- **C1 (`B`):** Không được dùng ký hiệu hợp $\cup$ hay $\mathbb{R}\setminus\{-2\}$ cho khoảng đơn điệu $\Rightarrow$ chỉ chọn khoảng $(-\infty;-2)$.
- **C11 (`B`):** $y'=-3x^2+12x-9=0 \Leftrightarrow x=1$ ($y_{\text{CT}}=-2$), $x=3$ ($y_{\text{CĐ}}=2$) $\Rightarrow 2 - 3(-2) = 8$.
- **C12 (`D`):** $\cos(\vec{u},\vec{v}) = \dfrac{4-3+12}{7\cdot 3} = \dfrac{13}{21}$.

### Phần II
- **Câu 1 (`Đ – Đ – Đ – S`):** $f'(x)>0$ trên $(1;5)$ nên đồng biến trên $(1;5)$, CT tại $1$, CĐ tại $5$, $f(1)<f(3)<f(5)$ (`a,b,c` Đúng). $g'(x) = f'(x)-4 = -(x-3)^2 \le 0 \Rightarrow g(x)$ nghịch biến trên $\mathbb{R}$ (`d` Sai).
- **Câu 2 (`Đ – Đ – Đ – S`):** $C(x)=0{,}2x^2+15x+180$; $\overline{C}(x)=0{,}2x+15+\frac{180}{x}$ có TCX $y=0{,}2x+15$; cực tiểu tại $x=30$ (`a,b,c` Đúng). $\overline{C}_{\min}=\overline{C}(30)=27$ triệu/tấn (`d` Sai).
- **Câu 3 (`Đ – Đ – S – Đ`):** $S(5;6;6)$, $\overrightarrow{SP}=(5;-1;-4) \Rightarrow SP=\sqrt{42}$ (`a,b` Đúng). $\overrightarrow{SA}\cdot\overrightarrow{SB} = -25+36+36 = 47 > 0$ là góc nhọn (`c` Sai). Trải phẳng tường $(BCC'B')$ xuống sàn $(Oxy)$, điểm $P(10;5;2)$ biến thành $P'(12;5;0) \Rightarrow (AM+MP)_{\min} = AP' = \sqrt{12^2+5^2} = 13\text{ m}$ (`d` Đúng).
- **Câu 4 (`Đ – Đ – Đ – S`):** $n=40, R=50$, $Q_{1,\text{Quý I}}=25$, $\bar{x}_{\text{II}}=37 > \bar{x}_{\text{I}}=32{,}5$ (`a,b,c` Đúng). $s_{\text{I}} \approx 9{,}94 < s_{\text{II}} \approx 10{,}30$ nên Quý I đồng đều hơn (`d` Sai).

### Phần III (TLN)
- **Câu 1 (`9`):** $y = 2x+1+\frac{d}{x-1}$. Qua $M(0;-3) \Rightarrow 1-d=-3 \Rightarrow d=4 \Rightarrow y = \frac{2x^2-x+3}{x-1} \Rightarrow a=2,b=-1,c=3 \Rightarrow a+2b+3c=9$.
- **Câu 2 (`1300`):** Gọi $k$ là số lần tăng $50$ nghìn: $L(k) = (80-2k)(500+50k-100) = -100k^2+3200k+32000$ đạt cực đại tại $k=16 \Rightarrow$ giá tối ưu $= 500 + 50\cdot 16 = 1300$ nghìn đồng/đêm.
- **Câu 3 (`3888`):** $V(x) = x(48-2x)(30-2x)$ ($0<x<15$). $V'(x)=12(x-6)(x-20)=0 \Leftrightarrow x=6 \Rightarrow V_{\max} = 6\cdot 36\cdot 18 = 3888\text{ cm}^3$.
- **Câu 4 (`486`):** $|\vec{u}|=\sqrt{10004}$; quãng đường trong $15$ phút ($\frac{1}{4}$ giờ) là $200\text{ km} \Rightarrow B = (120;80;10) + \frac{200}{\sqrt{10004}}(80;60;-2) \Rightarrow a+b+c \approx 485{,}94 \approx 486$.
- **Câu 5 (`70`):** Trọng tâm $G(2;2;2) \Rightarrow M(2;0;0) \in Ox \Rightarrow P_{\min} = 10 + 26 + 34 = 70$.
- **Câu 6 (`5,16`):** $n=50$; $Q_2 = 20 + \frac{25-(5+m)}{20}\cdot 5 = 22 \Leftrightarrow m = 12 \Rightarrow k = 3$. Tính chính xác $\bar{x}=21{,}9$; $s^2 = 26{,}64 \Rightarrow s = \sqrt{26{,}64} \approx 5{,}16$ phút.
