# ĐÁP ÁN & LỜI GIẢI BẢN CHẤT CHI TIẾT — 3 MÃ ĐỀ THI THỬ 101, 102, 103 (VẬT LÍ 12 — CHƯƠNG III)

> **Trạng thái kiểm chứng:** `100% PASS` qua `scripts/solve_and_verify_physics.py` (19 kiểm chứng vector 3D + 18 đáp án Phần III $\le 4$ ký tự) và `scripts/verify_matrix_spec.py`.

---

## PHẦN A. BẢNG ĐÁP ÁN TRA NHANH 3 MÃ ĐỀ (`101`, `102`, `103`)

### 1. Phần I — Trắc nghiệm 4 lựa chọn (`0,25 đ/câu`)

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Mã 101** | B | C | A | D | B | C | A | B | D | C | A | D | A | C | B | D | B | C |
| **Mã 102** | C | A | D | A | B | D | B | C | A | D | B | C | D | B | A | C | A | B |
| **Mã 103** | B | D | A | C | A | B | D | C | A | B | D | A | C | B | A | D | C | A |

### 2. Phần II — Trắc nghiệm Đúng – Sai (`1,0 đ/câu: 1 ý 0,1 | 2 ý 0,25 | 3 ý 0,5 | 4 ý 1,0`)

| Câu | Mã đề 101 (a-b-c-d) | Mã đề 102 (a-b-c-d) | Mã đề 103 (a-b-c-d) |
| :-: | :---: | :---: | :---: |
| **Câu 1** | **Đ – S – Đ – Đ** | **Đ – Đ – S – Đ** | **Đ – S – Đ – Đ** |
| **Câu 2** | **Đ – Đ – S – Đ** | **Đ – S – Đ – Đ** | **Đ – Đ – S – Đ** |
| **Câu 3** | **Đ – S – Đ – S** | **S – Đ – Đ – Đ** | **Đ – S – Đ – S** |
| **Câu 4** | **Đ – S – Đ – Đ** | **Đ – Đ – S – S** | **Đ – Đ – S – Đ** |

### 3. Phần III — Trắc nghiệm Trả lời ngắn (`0,25 đ/câu — Tối đa 4 ký tự`)

| Câu | Mã đề 101 | Mã đề 102 | Mã đề 103 |
| :-: | :---: | :---: | :---: |
| **Câu 1** | `4` | `9,8` | `45` |
| **Câu 2** | `0,24` | `0,25` | `12` |
| **Câu 3** | `3` | `20` | `0,5` |
| **Câu 4** | `0,2` | `0,2` | `60` |
| **Câu 5** | `12,7` | `40` | `50` |
| **Câu 6** | `15` | `125` | `120` |

---

## PHẦN B. LỜI GIẢI BẢN CHẤT CHI TIẾT MÃ ĐỀ 101

### Phần I (Giải nhanh các câu Thông hiểu 13–18)
- **Câu 13 (A):** Hai dòng điện thẳng song song **cùng chiều hút nhau** (ngược chiều đẩy nhau).
- **Câu 14 (C):** $\vec{I} = +\hat{x}$, $\vec{B} = -\hat{z}\ (\otimes)$. Áp dụng bàn tay trái (hay $\vec{F} = I\vec{L}\times\vec{B} = (+\hat{x})\times(-\hat{z}) = +\hat{y}$) $\Rightarrow \vec{F}$ **hướng lên trên**.
- **Câu 15 (B):** P rơi tự do; R rơi qua vòng **hở** nên $I_c = 0$, không có lực cản từ $\Rightarrow$ P và R chạm đất cùng lúc; Q qua vòng kín sinh $I_c$ hãm theo định luật Lenz nên chạm đất sau cùng.
- **Câu 16 (D):** Cực Bắc lại gần $\Rightarrow \Phi$ tăng $\Rightarrow$ mặt vòng đối diện nam châm sinh cực Bắc đẩy nam châm (theo Lenz) $\Rightarrow$ nắm tay phải cho chiều $I_c$ **ngược chiều kim đồng hồ**.
- **Câu 17 (B):** $\Delta P = \dfrac{P^2 R}{U^2} \Rightarrow U$ tăng $4$ lần thì $\Delta P$ giảm $4^2 = 16$ lần.
- **Câu 18 (C):** Tam diện thuận $\vec{E}\times\vec{B} \parallel \vec{v}$: $(+\hat{y})\times(+\hat{z}) = +\hat{x} \Rightarrow \vec{B}$ đi ra ($\odot$).

### Phần II (Giải chi tiết 4 câu — 16 ý)
- **Câu II.1 (Đ–S–Đ–Đ):**
  - a) **Đúng:** Từ trường trong khe nam châm chữ U là từ trường đều.
  - b) **Sai:** $\vec{I} = +\hat{x}, \vec{B} = -\hat{z} \Rightarrow \vec{F}_{\text{lên dây}} = (+\hat{x})\times(-\hat{z}) = +\hat{y}$ hướng **lên trên** (không phải xuống dưới).
  - c) **Đúng:** Theo định luật III Newton, phản lực $\vec{F}' = -\vec{F}$ tác dụng lên nam châm hướng **xuống dưới**, ép mạnh hơn lên đĩa cân nên số chỉ cân **tăng**.
  - d) **Đúng:** Độ dốc $k = \dfrac{0,40}{1,0} = 0,40\text{ N/A} = NBL \Rightarrow B = \dfrac{0,40}{100 \times 0,05} = 0,080\text{ T} = 80\text{ mT}$. Khi $I = 0,5\text{ A}$: $F = 0,20\text{ N} \Rightarrow \Delta m = \dfrac{0,20}{9,8} \approx 0,02041\text{ kg} = 20,41\text{ g}$.
- **Câu II.2 (Đ–Đ–S–Đ):**
  - a) **Đúng:** Thanh trượt sang phải làm diện tích $S$ tăng $\Rightarrow \Phi = BS$ tăng $\Rightarrow$ có $I_c$.
  - b) **Đúng:** Bàn tay phải ($\vec{v}\times\vec{B} = (+\hat{x})\times(-\hat{z}) = +\hat{y}$) $\Rightarrow I_c$ chạy từ `N` lên `M` (ngược kim đồng hồ `NMQPN`).
  - c) **Sai:** Lực từ hãm tác dụng lên `MN` là $\vec{F} = I\vec{L}\times\vec{B} = (+\hat{y})\times(-\hat{z}) = -\hat{x}$ hướng **sang trái** (chống lại $\vec{v}$, không phải sang phải!). Độ lớn $F = B I_c l = 0,20\times 0,08\times 0,25 = 4\text{ mN}$.
  - d) **Đúng:** $e_c = Bvl = 0,20\times 0,8\times 0,25 = 0,04\text{ V} = 40\text{ mV} \Rightarrow I_c = \dfrac{0,04}{0,5} = 0,08\text{ A} = 80\text{ mA}$; $P = Fv = I_c^2 R = 0,08^2 \times 0,5 = 3,2\text{ mW}$.
- **Câu II.3 (Đ–S–Đ–S):**
  - a) **Đúng:** $N_2 = 100 < N_1 = 1100 \Rightarrow$ máy hạ áp.
  - b) **Sai:** Trên đồ thị, $220\sqrt{2}\text{ V}$ là điện áp **cực đại** $U_{01}$; điện áp hiệu dụng là $U_1 = 220\text{ V}$! ($T = 20\text{ ms} \Rightarrow f = 50\text{ Hz}$).
  - c) **Đúng:** Nguyên lý hoạt động máy biến áp là hiện tượng cảm ứng điện từ.
  - d) **Sai:** $U_2 = U_1 \dfrac{N_2}{N_1} = 220 \times \dfrac{100}{1100} = 20\text{ V} \Rightarrow I_2 = \dfrac{20}{10} = 2,0\text{ A}$; nhưng $I_1 = I_2 \dfrac{N_2}{N_1} = \dfrac{2}{11} \approx 0,182\text{ A} \ne 22\text{ A}$!
- **Câu II.4 (Đ–S–Đ–Đ):**
  - a) **Đúng.** b) **Sai:** $\vec{E}$ và $\vec{B}$ trong sóng điện từ luôn **cùng pha**.
  - c) **Đúng:** $F = BIl = 0,25 \times 0,8 \times 4 = 0,8\text{ N}$.
  - d) **Đúng:** $\lambda = \dfrac{c}{f} = \dfrac{3\cdot 10^8}{100\cdot 10^6} = 3,0\text{ m}$.

### Phần III (Giải chi tiết 6 câu Trả lời ngắn — Mã 101)
1. **Câu III.1 (`4`):** Cân bằng lực căng $T = 0 \Leftrightarrow BIl = mg \Rightarrow I = \dfrac{0,012\times 10}{0,15\times 0,20} = 4\text{ A}$.
2. **Câu III.2 (`0,24`):** Tây–Đông vuông góc Nam–Bắc ($\alpha = 90^\circ$) $\Rightarrow F = 40\cdot 10^{-6}\times 12\times 0,50 = 2,4\cdot 10^{-4}\text{ N} = 0,24\text{ mN}$.
3. **Câu III.3 (`3`):** Góc với mặt phẳng khung là $30^\circ \Rightarrow \alpha = 90^\circ - 30^\circ = 60^\circ$. $|e_c| = 500\times 40\cdot 10^{-4}\times \cos 60^\circ \times \dfrac{0,7 - 0,1}{0,2} = 3\text{ V}$.
4. **Câu III.4 (`0,2`):** $e_c = 0,4\times 2,5\times 0,4 = 0,4\text{ V} \Rightarrow P = \dfrac{e_c^2}{R} = \dfrac{0,16}{0,8} = 0,2\text{ W}$.
5. **Câu III.5 (`12,7`):** $P = \dfrac{E_0^2}{2R} = \dfrac{(2\pi f \Phi_0)^2}{2R} \Rightarrow f = \dfrac{\sqrt{2PR}}{2\pi\Phi_0} = \dfrac{\sqrt{2\times 1600\times 32}}{2\pi\times 4\cdot 10^{-3}} = \dfrac{320}{8\pi\cdot 10^{-3}} \approx 12732,4\text{ Hz} \approx 12,7\text{ kHz}$.
6. **Câu III.6 (`15`):** $\omega = 4\pi\cdot 10^7\text{ rad/s} \Rightarrow f = 2\cdot 10^7\text{ Hz} \Rightarrow \lambda = \dfrac{3\cdot 10^8}{2\cdot 10^7} = 15\text{ m}$.

---

## PHẦN C. LỜI GIẢI BẢN CHẤT CHI TIẾT MÃ ĐỀ 102

### Phần I (Giải nhanh các câu Thông hiểu 13–18)
- **Câu 13 (D):** Nắm tay phải với ngón cái $\odot$ (hướng ra mắt mình) $\Rightarrow$ 4 ngón khum **ngược chiều kim đồng hồ**.
- **Câu 14 (B):** Hai dòng song song ngược chiều **đẩy nhau**.
- **Câu 15 (A):** Nam châm ra xa $\Rightarrow \Phi$ giảm $\Rightarrow \vec{B}_c$ cùng chiều $\vec{B}$ để chống lại sự giảm từ thông (hút nam châm lại).
- **Câu 16 (C):** Mặt phẳng khung song song $\vec{B} \Rightarrow \vec{n} \perp \vec{B} \Rightarrow \alpha = 90^\circ \Rightarrow \Phi = 0$.
- **Câu 17 (A):** Dòng điện **một chiều không đổi** tạo từ thông không đổi $\Rightarrow \Delta\Phi/\Delta t = 0 \Rightarrow U_2 = 0\text{ V}$.
- **Câu 18 (B):** Mặt kính cách điện không tự sinh dòng Foucault; đáy nồi nhiễm từ nóng trực tiếp nhờ dòng Foucault.

### Phần II (Giải chi tiết 4 câu — 16 ý)
- **Câu II.1 (Đ–Đ–S–Đ):**
  - a) **Đúng.** b) **Đúng** (dòng $\otimes \Rightarrow$ nắm tay phải cho $\vec{B}_{\text{dây}}$ cùng chiều kim đồng hồ).
  - c) **Sai:** $\vec{I} = -\hat{z}$, $\vec{B} = -\hat{y} \Rightarrow \vec{F} = (-\hat{z})\times(-\hat{y}) = -\hat{x}$ hướng **sang TRÁI** (không phải sang phải!). Độ lớn $F = 0,40\times 4\times 0,25 = 0,40\text{ N}$.
  - d) **Đúng:** $P = mg = 0,04\times 10 = 0,40\text{ N} \Rightarrow \tan\theta = \dfrac{F}{P} = 1 \Rightarrow \theta = 45^\circ$; $2T = \sqrt{F^2 + P^2} = 0,40\sqrt{2}\text{ N} \Rightarrow T = 0,20\sqrt{2} \approx 0,283\text{ N}$.
- **Câu II.2 (Đ–S–Đ–Đ):**
  - a) **Đúng.** b) **Sai:** Giai đoạn 2 ($0,1 \to 0,3\text{ s}$), $B = 0,4\text{ T}$ **không đổi** $\Rightarrow \Delta B/\Delta t = 0 \Rightarrow e_2 = 0, I_2 = 0$!
  - c) **Đúng:** $|e_1| = 200\times 50\cdot 10^{-4}\times \dfrac{0,4}{0,1} = 4,0\text{ V}$; $|e_3| = 200\times 50\cdot 10^{-4}\times \dfrac{0,4}{0,2} = 2,0\text{ V}$ $\Rightarrow |e_1| = 2|e_3|$.
  - d) **Đúng:** $I_1 = 4/4 = 1\text{ A}$; $I_3 = 2/4 = 0,5\text{ A}$; $Q = I_1^2 R \Delta t_1 + 0 + I_3^2 R \Delta t_3 = 1^2\times 4\times 0,1 + 0,5^2\times 4\times 0,2 = 0,4 + 0,2 = 0,60\text{ J}$.
- **Câu II.3 (S–Đ–Đ–Đ):**
  - a) **Sai:** $I = \dfrac{P}{U} = \dfrac{100\cdot 10^3}{10\cdot 10^3} = 10\text{ A} \ne 100\text{ A}$.
  - b) **Đúng:** $\Delta P = I^2 R_{\text{dây}} = 10^2 \times 20 = 2000\text{ W} = 2\text{ kW}$; $\eta = \dfrac{100 - 2}{100} = 98\%$.
  - c) **Đúng.** d) **Đúng:** Tăng $U$ lên $5$ lần $\Rightarrow \Delta P' = \dfrac{2000}{5^2} = 80\text{ W}$.
- **Câu II.4 (Đ–Đ–S–S):**
  - a) **Đúng.** b) **Đúng.**
  - c) **Sai:** $F = NBIL = 50\times 0,2\times 0,5\times 0,01 = 0,05\text{ N} \ne 0,5\text{ N}$ (bẫy quên đổi `cm -> m` 10 lần!).
  - d) **Sai:** $\lambda = \dfrac{3\cdot 10^8}{13,56\cdot 10^6} \approx 22,12\text{ m} > 10\text{ m}$.

### Phần III (Giải chi tiết 6 câu Trả lời ngắn — Mã 102)
1. **Câu III.1 (`9,8`):** $\Delta m = 452,20 - 450,20 = 2,00\text{ g} = 2\cdot 10^{-3}\text{ kg} \Rightarrow B = \dfrac{2\cdot 10^{-3}\times 9,8}{50\times 0,5\times 0,08} = 0,0098\text{ T} = 9,8\text{ mT}$.
2. **Câu III.2 (`0,25`):** $F_{\max} = B I_0 l \sin 30^\circ = 2,5\cdot 10^{-5}\times 8\times 2,5\times 0,5 = 2,5\cdot 10^{-4}\text{ N} = 0,25\text{ mN}$.
3. **Câu III.3 (`20`):** $S = 0,10^2 = 0,01\text{ m}^2$; $|e_c| = \dfrac{400\times 0,25\times 0,01\times |\cos 90^\circ - \cos 0^\circ|}{0,05} = 20\text{ V}$.
4. **Câu III.4 (`0,2`):** $e_c = 0,25\times 4\times 0,30 = 0,30\text{ V} \Rightarrow I_c = \dfrac{0,30}{1,5} = 0,2\text{ A}$.
5. **Câu III.5 (`40`):** $N_2 = N_1 \dfrac{U_2}{U_1} = 800\times \dfrac{11}{220} = 40$ vòng.
6. **Câu III.6 (`125`):** Từ đồ thị $u(t)$, $1$ chu kì $T = 8\text{ ms} = 8\cdot 10^{-3}\text{ s} \Rightarrow f = \dfrac{1}{8\cdot 10^{-3}} = 125\text{ Hz}$.

---

## PHẦN D. LỜI GIẢI BẢN CHẤT CHI TIẾT MÃ ĐỀ 103

### Phần I (Giải nhanh các câu Thông hiểu 13–18)
- **Câu 13 (C):** Khum 4 ngón tay phải ôm mặt trước ống dây đi xuống $\Rightarrow$ ngón cái chỉ **sang phải** $\Rightarrow$ đầu phải là cực Bắc (`N`), đầu trái là cực Nam (`S`).
- **Câu 14 (B):** Với $q>0$: $(+\hat{x})\times(-\hat{z}) = +\hat{y}$ (lên); với electron $q<0$ phải đảo chiều $\Rightarrow \vec{F}_L$ **hướng xuống dưới** ($-\hat{y}$).
- **Câu 15 (A):** $S$ giảm $\Rightarrow \Phi$ giảm $\Rightarrow$ theo Lenz, $\vec{B}_c$ cùng chiều $\vec{B}$.
- **Câu 16 (D):** Lắc nhanh hơn $\Rightarrow |\Delta\Phi/\Delta t|$ lớn hơn $\Rightarrow |e_c|$ lớn hơn $\Rightarrow$ đèn sáng hơn.
- **Câu 17 (C):** $P = I^2 R = 2^2 \times 50 = 200\text{ W}$; $I_0 = I\sqrt{2} = 2\sqrt{2}\text{ A}$.
- **Câu 18 (A):** Trong chân không $c = \text{const} = 3\cdot 10^8\text{ m/s}$, $f$ tăng $3$ lần $\Rightarrow \lambda = c/f$ giảm $3$ lần.

### Phần II (Giải chi tiết 4 câu — 16 ý)
- **Câu II.1 (Đ–S–Đ–Đ):**
  - a) **Đúng** (ngoài nam châm: `N -> S`, từ trái sang phải $+\hat{x}$).
  - b) **Sai:** $\vec{I} = -\hat{z}\ (\otimes)$, $\vec{B} = +\hat{x} \Rightarrow \vec{F}_{\text{dây}} = (-\hat{z})\times(+\hat{x}) = -\hat{y}$ hướng **xuống dưới**.
  - c) **Đúng:** Phản lực lên nam châm hướng **lên trên**, nhấc nhẹ nam châm làm cân giảm $\Delta m = 500,00 - 496,43 = 3,57\text{ g}$; đảo chiều dòng thì cân tăng lên $500,00 + 3,57 = 503,57\text{ g}$.
  - d) **Đúng:** $F = \Delta m \cdot g = 3,5714\cdot 10^{-3} \times 9,8 = 0,035\text{ N} = 35\text{ mN}$; $B = \dfrac{0,035}{2,5\times 0,10} = 0,14\text{ T}$.
- **Câu II.2 (Đ–Đ–S–Đ):**
  - a) **Đúng.**
  - b) **Đúng:** Bàn tay phải: $\vec{v} = -\hat{x}, \vec{B} = +\hat{z}\ (\odot) \Rightarrow \vec{v}\times\vec{B} = (-\hat{x})\times(+\hat{z}) = +\hat{y}$ (từ `B` lên `A` trong thanh $\Rightarrow$ `A` là cực dương).
  - c) **Sai:** Lực từ hãm $\vec{F} = (+\hat{y})\times(+\hat{z}) = +\hat{x}$ hướng **sang phải** (ngược chiều chuyển động $\vec{v}$, không phải sang trái!). Độ lớn $F = 0,30\times 0,10\times 0,20 = 6,0\text{ mN}$.
  - d) **Đúng:** $e_c = 0,30\times 1,5\times 0,20 = 0,09\text{ V} = 90\text{ mV} \Rightarrow I_c = 0,09/0,9 = 0,10\text{ A} = 100\text{ mA}$.
- **Câu II.3 (Đ–S–Đ–S):**
  - a) **Đúng:** $T = 20\text{ ms} \Rightarrow f = 50\text{ Hz}$.
  - b) **Sai:** Từ đồ thị (và quy luật vuông pha), tại $t = 0$, $\Phi = \Phi_0$ cực đại thì $e = 0$!
  - c) **Đúng.**
  - d) **Sai:** $E_0 = 2\pi f N B S = 100\pi \times 0,20 = 20\pi \approx 62,83\text{ V}$, còn giá trị **hiệu dụng** là $E = \dfrac{E_0}{\sqrt{2}} \approx 44,43\text{ V} \ne 62,83\text{ V}$!
- **Câu II.4 (Đ–Đ–S–Đ):**
  - a) **Đúng** ($\sin 0^\circ = 0$).
  - b) **Đúng:** Hệ trục thuận `(Đông = +x, Bắc = +y, Lên = +z)`: $\vec{E}\times\vec{B} = (+\hat{x})\times(+\hat{y}) = +\hat{z} \parallel \vec{v}$.
  - c) **Sai:** $F = 1,5\times 2\times 0,20 = 0,6\text{ N} \ne 6\text{ N}$ (bẫy đổi `20 cm -> 0,2 m`!).
  - d) **Đúng:** $\lambda = \dfrac{3\cdot 10^8}{64\cdot 10^6} = 4,6875 \approx 4,69\text{ m}$.

### Phần III (Giải chi tiết 6 câu Trả lời ngắn — Mã 103)
1. **Câu III.1 (`45`):** $\tan\theta = \dfrac{BIl}{mg} = \dfrac{0,2\times 2\times 0,5}{0,02\times 10} = 1 \Rightarrow \theta = 45^\circ$.
2. **Câu III.2 (`12`):** $B = \dfrac{\Delta m \cdot g}{N I L} = \dfrac{1,47\cdot 10^{-3}\times 9,8}{20\times 1,2\times 0,05} = 0,012005\text{ T} \approx 12\text{ mT}$.
3. **Câu III.3 (`0,5`):** $|e_c| = 250\times 80\cdot 10^{-4}\times \dfrac{0,6 - 0,1}{0,4} = 2,5\text{ V} \Rightarrow I_c = \dfrac{2,5}{5} = 0,5\text{ A}$.
4. **Câu III.4 (`60`):** $F_{\text{hãm}} = \dfrac{B^2 l^2 v}{R} = \dfrac{0,4^2 \times 0,25^2 \times 3}{0,5} = 0,06\text{ N} = 60\text{ mN}$.
5. **Câu III.5 (`50`):** $f = \dfrac{n p}{60} = \dfrac{750 \times 4}{60} = 50\text{ Hz}$.
6. **Câu III.6 (`120`):** Xung đi và phản xạ về mất $\Delta t = 0,8\ \mu\text{s} \Rightarrow d = \dfrac{c\Delta t}{2} = \dfrac{3\cdot 10^8 \times 0,8\cdot 10^{-6}}{2} = 120\text{ m}$.
