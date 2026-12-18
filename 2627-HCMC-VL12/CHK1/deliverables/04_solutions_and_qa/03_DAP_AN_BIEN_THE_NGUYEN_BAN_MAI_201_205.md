# ĐÁP ÁN & LỜI GIẢI CHI TIẾT BỘ 5 ĐỀ BIẾN THỂ GV NGUYỄN BAN MAI (MÃ ĐỀ 201 – 205)

- **Kiểm chứng Python:** 100% đáp số, quy đổi SI, 3D vector ($\vec{F} = I\vec{L}\times\vec{B}$, $\vec{v}\times\vec{B}$, $\vec{E}\times\vec{B}\parallel\vec{v}$) và chuẩn $\le 4$ ký tự Phần III đã chạy qua `scripts/solve_and_verify_nbm_variants.py` (`PASS`, lưu tại `verified_nbm_variants_201_205.json`).

---

## BẢNG TỔNG HỢP ĐÁP ÁN NHANH (MÃ 201 – 205)

### PHẦN I (18 câu Trắc nghiệm — 0,25đ/câu)

| Mã đề | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **201** | B | B | B | C | B | B | D | B | B | D | B | A | D | C | B | D | C | A |
| **202** | A | C | C | D | A | B | B | C | D | D | B | A | B | B | B | C | D | B |
| **203** | B | A | D | C | B | A | A | D | A | B | C | B | D | A | C | A | D | B |
| **204** | A | B | B | B | B | A | A | B | A | C | A | B | A | A | B | A | A | A |
| **205** | C | B | A | D | C | A | D | B | C | B | B | A | C | D | B | A | A | C |

### PHẦN II (4 câu Đúng/Sai — 1,0đ/câu)

| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 |
| :---: | :---: | :---: | :---: | :---: |
| **201** | **Đ – Đ – S – S** *(Q153v)* | **Đ – S – Đ – Đ** *(Q155v)* | **Đ – Đ – S – Đ** *(Q157v)* | **Đ – Đ – Đ – S** *(Q172v)* |
| **202** | **Đ – Đ – Đ – S** *(Q154v)* | **Đ – S – Đ – Đ** *(Q156v)* | **S – Đ – Đ – S** *(Q171v)* | **Đ – S – Đ – Đ** *(Q177v)* |
| **203** | **Đ – Đ – Đ – S** *(Q168v)* | **Đ – Đ – Đ – S** *(Q170v)* | **S – Đ – Đ – Đ** *(Q173v)* | **Đ – S – S – Đ** *(Q174v)* |
| **204** | **S – S – S – Đ** *(Q152v)* | **Đ – S – Đ – Đ** *(Q169v)* | **Đ – S – S – S** *(Q175v)* | **Đ – S – Đ – Đ** *(Q176v)* |
| **205** | **Đ – Đ – S – S** *(Q153v2)* | **Đ – Đ – Đ – Đ** *(Q157v2)* | **S – Đ – Đ – S** *(Q171v2)* | **Đ – S – Đ – Đ** *(Q177v2)* |

### PHẦN III (6 câu Trả lời ngắn — 0,25đ/câu, $\le 4$ ký tự)

| Mã đề | Câu 1 | Câu 2 | Câu 3 | Câu 4 | Câu 5 | Câu 6 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **201** | `3,4` | `0,5` | `0,08` | `1,3` | `20` | `62,5` |
| **202** | `45` | `320` | `0,6` | `0,15` | `55` | `80` |
| **203** | `2,9` | `0,12` | `0,8` | `20` | `25` | `44` |
| **204** | `0,75` | `35` | `300` | `0,54` | `0,12` | `71,4` |
| **205** | `1,8` | `1,1` | `24` | `0,9` | `36,7` | `90,9` |

---

## LỜI GIẢI CHI TIẾT CÁC CÂU TÍNH TOÁN & ĐÚNG/SAI TRỌNG TÂM

### MÃ ĐỀ 201 (`VL12-20261216-201`)
- **Phần I nổi bật:** C4: $e_c = 1,2/0,15 = 8,0\text{ V}$ (C). C5: Ampe kế chỉ $I = 6\sqrt{2}/\sqrt{2} = 6,0\text{ A}$ (B). C6: $F = 0,6\cdot 5\cdot 0,8\cdot \sin 30^\circ = 1,2\text{ N}$ (B). C12: $\lambda = 3\cdot 10^8 / 99,9\cdot 10^6 \approx 3,00\text{ m}$ (A). C15: $P = \frac{8^2}{2}\cdot 40 = 1280\text{ W}$ (B). C17: $\alpha = 90^\circ - 30^\circ = 60^\circ \Rightarrow \Phi = 0,2\cdot 30\cdot 10^{-4}\cdot 0,5 = 3\cdot 10^{-4}\text{ Wb}$ (C).
- **Phần II:**
  - **C1 (Đ-Đ-S-S):** $|e_c| = 20\cdot 10^{-3}\cdot 0,25\cdot 0,40 = 2,0\text{ mV} \Rightarrow i_c = \frac{2,0}{1,6} = 1,25\text{ mA} \neq 125\text{ mA}$ (d Sai). Lực từ hãm hướng sang trái (c Sai).
  - **C2 (Đ-S-Đ-Đ):** Cân tăng $\Rightarrow \vec{F}_{\text{nam châm}}$ hướng xuống (b Sai), $\vec{F}_{\text{dây}}$ hướng lên ($+\hat{y}$). Với $\vec{B}$ sang phải ($+\hat{x}$), $(+\hat{z})\times(+\hat{x}) = +\hat{y} \Rightarrow I$ từ $Q$ (sau) ra $P$ (trước) (c Đúng). $B = \frac{0,720\cdot 10^{-3}\cdot 9,8}{0,8\cdot 0,06} = 0,147\text{ T} \approx 0,15\text{ T}$ (d Đúng).
  - **C3 (Đ-Đ-S-Đ):** Đồ thị cho $1,5T = 60\text{ ms} \Rightarrow T = 40\text{ ms} \Rightarrow f = 25\text{ Hz}$ (b Đúng). $N_2 < N_1$ là máy hạ áp (c Sai). $U_{02} = 300\cdot \frac{120}{800} = 45\text{ V}$ (d Đúng).
  - **C4 (Đ-Đ-Đ-S):** $E_0 = 2\pi\cdot 440\cdot 400\cdot 0,04\cdot 1,5\cdot 10^{-4} = 6,635 \approx 6,64\text{ V}$ (b Đúng); guitar điện không có hộp cộng hưởng lớn (d Sai).
- **Phần III:**
  - **C1 (`3,4`):** $I = \frac{0,012\cdot 9,8\cdot \tan 30^\circ}{0,40\cdot 0,05} = 3,395 \approx 3,4\text{ A}$.
  - **C2 (`0,5`):** $L = \frac{0,150\cdot 10}{0,6\cdot 5} = 0,5\text{ m}$.
  - **C3 (`0,08`):** $\Delta B/\Delta t = \frac{0,32}{800\cdot 50\cdot 10^{-4}} = 0,08\text{ T/s}$.
  - **C4 (`1,3`):** $f = 2400/60 = 40\text{ Hz} \Rightarrow I_0 = \frac{2\pi\cdot 40\cdot 200\cdot 0,05\cdot 60\cdot 10^{-4}}{12} = 1,257 \approx 1,3\text{ A}$.
  - **C5 (`20`):** $I_c = \frac{12\cdot 35\cdot 10^{-4}\cdot (20/0,4)}{105} = 0,02\text{ A} = 20\text{ mA}$.
  - **C6 (`62,5`):** Đọc $T = 16\text{ ms} \Rightarrow f = \frac{1000}{16} = 62,5\text{ Hz}$.

### MÃ ĐỀ 202 (`VL12-20261216-202`)
- **Phần I nổi bật:** C5: $0,5\cdot 6\cdot 0,4 = 1,2\text{ N}$ (A). C6: $0,18/(3\cdot 0,12) = 0,5\text{ T}$ (B). C11: $2,0\cdot 3\cdot 10^{-3}\cdot 2,5\cdot 10^{-3} = 1,5\cdot 10^{-5}\text{ N}$ (B). C14: $2\cdot 3,14\cdot 25\cdot 60\cdot 0,02\cdot 2,5\cdot 10^{-4} = 47,1\text{ mV}$ (B). C16: $120\cdot 0,25\cdot 5\cdot 10^{-3} = 0,15\text{ V}$ (C). C18: $f = 2\cdot 10^5\text{ Hz} \Rightarrow \lambda = 1,5\text{ km}$ (B).
- **Phần II:**
  - **C1 (Đ-Đ-Đ-S):** Cực `N` trên, `S` dưới $\Rightarrow \vec{B}$ hướng xuống ($-\hat{y}$). Cực `+` nối $A$ (sau) $\Rightarrow I$ ra trước ($+\hat{z}$). $(+\hat{z})\times(-\hat{y}) = +\hat{x}$ (sang phải $\Rightarrow$ b Đúng). Đảo cực nguồn $\Rightarrow$ chạy sang trái (d Sai).
  - **C2 (Đ-S-Đ-Đ):** Cân giảm $\Delta m = 0,48\text{ g} \Rightarrow \vec{F}_{\text{nam châm}}$ lên, $\vec{F}_{\text{dây}}$ xuống (b Sai). Với $\vec{B}$ sang trái ($-\hat{x}$), $(+\hat{z})\times(-\hat{x}) = -\hat{y}$ (xuống) $\Rightarrow I$ từ $Q$ ra $P$ (c Đúng). $B = \frac{0,48\cdot 10^{-3}\cdot 9,8}{0,48\cdot 0,08} = 0,1225\text{ T}$ (d Đúng).
  - **C3 (S-Đ-Đ-S):** $F = 0,08\cdot 4\cdot 0,20 = 64\text{ mN} \neq 6,4\text{ mN}$ (a Sai); $(-\hat{y})\times(-\hat{z}) = +\hat{x}$ trái sang phải (b Đúng); $a = 0,064/0,16 = 0,4\text{ m/s}^2$ (c Đúng); $I_{\min} = \frac{0,25\cdot 0,16\cdot 10}{0,08\cdot 0,20} = 25\text{ A} \neq 20\text{ A}$ (d Sai).
  - **C4 (Đ-S-Đ-Đ):** $f = \frac{\sqrt{2\cdot 2000\cdot 50}}{2\pi\cdot 4\cdot 10^{-3}} = 17,79 \approx 17,8\text{ kHz}$ (d Đúng).
- **Phần III:** C1 (`45`): $B = \frac{0,9\cdot 10^{-3}}{20\cdot 1} = 45\ \mu\text{T}$. C2 (`320`): $e_c = 0,4\cdot 0,2\cdot 4 = 320\text{ mV}$. C3 (`0,6`): $v = 250\text{ m/s} \Rightarrow U = 4\cdot 10^{-5}\cdot 60\cdot 250 = 0,6\text{ V}$. C4 (`0,15`): $|i| = 4\sqrt{3}\text{ A} \Rightarrow F/L = 2,5\cdot 10^{-5}\cdot 4\sqrt{3}\cdot \frac{\sqrt{3}}{2} = 0,15\text{ mN}$. C5 (`55`): $220/4 = 55$. C6 (`80`): $1000/12,5 = 80\text{ Hz}$.

### MÃ ĐỀ 203 (`VL12-20261216-203`)
- **Phần II:**
  - **C1 (Đ-Đ-Đ-S):** $P\to Q\ (-\hat{z})$, $\vec{B}$ sang trái ($-\hat{x}$) $\Rightarrow (-\hat{z})\times(-\hat{x}) = +\hat{y}$ (lên, cân tăng $\Rightarrow$ a, b, c Đúng). $F = BIl = 0,15\cdot 2\cdot 0,08 = 0,024\text{ N} \neq 0,30\text{ N}$ (d Sai — bẫy quên nhân $l$!).
  - **C2 (Đ-Đ-Đ-S):** Đèn pin lắc tay Yên Bái (d Sai do cuộn phủ kín ống làm giảm $\Delta\Phi$).
  - **C3 (S-Đ-Đ-Đ):** Cân giảm $\Delta m = 1,47\text{ g} \Rightarrow \vec{F}_{\text{dây}}$ hướng **xuống** (a Sai!). $B = \frac{1,47\cdot 10^{-3}\cdot 9,8}{1,50\cdot 0,12} = 0,0800\text{ T}$ (b Đúng). Đảo chiều $I$: $580,45 + 1,47 = 581,92\text{ g}$ (c Đúng).
  - **C4 (Đ-S-S-Đ):** $E_{\max} = 25\cdot 24\cdot 10^{-4}\cdot 8,0 = 0,48\text{ V}$ (d Đúng).
- **Phần III:** C1 (`2,9`): $I = \frac{0,015\cdot 9,8\cdot \tan 25^\circ}{0,60\cdot 0,04} = 2,856 \approx 2,9\text{ A}$. C2 (`0,12`): $\frac{0,48}{500\cdot 80\cdot 10^{-4}} = 0,12\text{ T/s}$. C3 (`0,8`): $\frac{100\pi\cdot 300\cdot 0,03\cdot 40\cdot 10^{-4}}{15} = 0,754 \approx 0,8\text{ A}$. C4 (`20`): $\frac{15\cdot 30\cdot 10^{-4}\cdot (16/0,3)}{120} = 20\text{ mA}$. C5 (`25`): $\Delta B = 4B_0 \Rightarrow N = \frac{25\cdot 10^{-12}}{2,5\cdot (4\cdot 10^{-14}/0,1)} = 25\text{ vòng}$. C6 (`44`): $220/5 = 44$.

### MÃ ĐỀ 204 (`VL12-20261216-204`)
- **Phần II:** C1 (**S-S-S-Đ**). C2 (**Đ-S-Đ-Đ**): $\Phi = 0,2\cdot 50\cdot 10^{-4}\cdot \cos 60^\circ = 0,5\text{ mWb}$. C3 (**Đ-S-S-S**). C4 (**Đ-S-Đ-Đ**).
- **Phần III:** C1 (`0,75`): $L = \frac{0,24\cdot 10}{0,4\cdot 8} = 0,75\text{ m}$. C2 (`35`): $B = \frac{0,42\cdot 10^{-3}}{12\cdot 1} = 35\ \mu\text{T}$. C3 (`300`): $e_c = 0,5\cdot 0,24\cdot 2,5 = 300\text{ mV}$. C4 (`0,54`): $v = 240\text{ m/s} \Rightarrow U = 5\cdot 10^{-5}\cdot 45\cdot 240 = 0,54\text{ V}$. C5 (`0,12`): $|i| = 5\sqrt{3}\text{ A} \Rightarrow F/L = 1,6\cdot 10^{-5}\cdot 5\sqrt{3}\cdot \frac{\sqrt{3}}{2} = 0,12\text{ mN}$. C6 (`71,4`): $1000/14 = 71,43 \approx 71,4\text{ Hz}$.

### MÃ ĐỀ 205 (`VL12-20261216-205`)
- **Phần II:**
  - **C1 (Đ-Đ-S-S):** $\vec{v}(-\hat{x}) \times \vec{B}(-\hat{z}) = -\hat{y}$ ($M \to N$, b Đúng). $\vec{F}_{\text{hãm}} = (-\hat{y})\times(-\hat{z}) = +\hat{x}$ (**sang phải**, ngược $\vec{v} \Rightarrow$ c Sai). $|e_c| = 15\cdot 10^{-3}\cdot 0,40\cdot 0,50 = 3,0\text{ mV} \Rightarrow i_c = 3,0/1,5 = 2,0\text{ mA} \neq 200\text{ mA}$ (d Sai).
  - **C2 (Đ-Đ-Đ-Đ):** $1,5T = 30\text{ ms} \Rightarrow T = 20\text{ ms} \Rightarrow f = 50\text{ Hz}$; $N_2 > N_1$ là máy **tăng áp**; $U_{02} = 60\cdot \frac{1000}{200} = 300\text{ V}$. (Cả 4 ý đều ĐÚNG!).
  - **C3 (S-Đ-Đ-S):** $F = 0,05\cdot 6\cdot 0,40 = 120\text{ mN} \neq 12\text{ mN}$ (a Sai). $M\to N\ (+\hat{y}) \times (-\hat{z}) = -\hat{x}$ (**phải sang trái**, b Đúng). $a = 0,12/0,10 = 1,2\text{ m/s}^2$ (c Đúng). $I_{\min} = \frac{0,3\cdot 0,10\cdot 10}{0,05\cdot 0,40} = 15\text{ A} \neq 10\text{ A}$ (d Sai).
  - **C4 (Đ-S-Đ-Đ):** $f = \frac{\sqrt{2\cdot 2200\cdot 44}}{2\pi\cdot 6\cdot 10^{-3}} = 11,67 \approx 11,7\text{ kHz}$ (d Đúng).
- **Phần III:** C1 (`1,8`): $I = \frac{0,018\cdot 9,8\cdot \tan 15^\circ}{0,45\cdot 0,06} = 1,751 \approx 1,8\text{ A}$. C2 (`1,1`): $f = 30\text{ Hz} \Rightarrow I_0 = \frac{60\pi\cdot 150\cdot 0,04\cdot 80\cdot 10^{-4}}{8} = 1,131 \approx 1,1\text{ A}$. C3 (`24`): $\frac{8\cdot 50\cdot 10^{-4}\cdot (18/0,25)}{120} = 24\text{ mA}$. C4 (`0,9`): $30\cdot 25\cdot 10^{-4}\cdot 12 = 0,9\text{ V}$. C5 (`36,7`): $220/6 = 36,67 \approx 36,7$. C6 (`90,9`): $1000/11 = 90,91 \approx 90,9\text{ Hz}$.

---

<div class="exam-footer">VL12-20261216-KEY205</div>
