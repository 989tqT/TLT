# BỘ CHUYÊN ĐỀ TỰ LUYỆN PHÂN TẦNG 3 MỨC ĐỘ — TOÁN 12 HK1
**Sở GD&ĐT TP.HCM (Năm học 2026 – 2027) | Toàn bộ bài tập đã giải & kiểm chứng bằng Python (`PASS 100%`)**

---

## TẦNG 1: NỀN TẢNG VỮNG CHẮC (NHẬN BIẾT – THÔNG HIỂU: Mục tiêu 7,5 điểm)

### Bài T1.1 (ĐVKT 1.1 — Đơn điệu & Cực trị hàm bậc ba)
Cho hàm số $y = -x^3 + 3x^2 + 9x - 1$. Tìm khoảng đồng biến, giá trị cực đại $y_{\text{CĐ}}$ và giá trị cực tiểu $y_{\text{CT}}$ của hàm số.

**Lời giải chi tiết:**
- TXĐ: $D = \mathbb{R}$. Đạo hàm: $y' = -3x^2 + 6x + 9 = -3(x + 1)(x - 3)$.
- Cho $y' = 0 \Leftrightarrow x = -1$ hoặc $x = 3$.
- Xét dấu $y'$: $y' > 0 \Leftrightarrow x \in (-1; 3)$; $y' < 0 \Leftrightarrow x \in (-\infty; -1) \cup (3; +\infty)$.
- **Kết luận:** Hàm số đồng biến trên $(-1; 3)$; đạt cực tiểu tại $x = -1$ với $y_{\text{CT}} = -6$; đạt cực đại tại $x = 3$ với $y_{\text{CĐ}} = 26$.

---

### Bài T1.2 (ĐVKT 1.1 & 1.3 — Khảo sát hàm phân thức bậc 2/bậc 1)
Cho hàm số $y = \dfrac{x^2 - 3x + 6}{x - 2}$. Xác định đường tiệm cận đứng, tiệm cận xiên, tâm đối xứng và tọa độ hai điểm cực trị của đồ thị hàm số.

**Lời giải chi tiết:**
- Chia đa thức: $y = x - 1 + \dfrac{4}{x - 2}$ ($x \neq 2$).
- **TCĐ:** $x = 2$; **TCX:** $y = x - 1$; **Tâm đối xứng:** $I(2; 1)$ (giao của $x = 2$ và $y = x - 1$).
- Đạo hàm: $y' = 1 - \dfrac{4}{(x - 2)^2} = 0 \Leftrightarrow (x - 2)^2 = 4 \Leftrightarrow x = 0$ hoặc $x = 4$.
- **Kết luận:** Điểm cực đại của đồ thị là $A(0; -3)$; điểm cực tiểu là $B(4; 5)$. *(Bẫy cần tránh: Hàm bậc 2/bậc 1 có thể xảy ra $y_{\text{CĐ}} < y_{\text{CT}}$ do gián đoạn tại TCĐ!)*

---

### Bài T1.3 (ĐVKT 1.2 — GTLN, GTNN trên đoạn)
Tìm giá trị lớn nhất $M$ và giá trị nhỏ nhất $m$ của hàm số $y = x + \dfrac{4}{x}$ trên đoạn $[1; 5]$.

**Lời giải chi tiết:**
- Hàm số liên tục trên $[1; 5]$. Đạo hàm: $y' = 1 - \dfrac{4}{x^2} = 0 \Leftrightarrow x = 2 \in (1; 5)$ (loại $x = -2$).
- Tính giá trị: $y(1) = 5$; $y(2) = 4$; $y(5) = 5{,}8$.
- **Kết luận:** $M = 5{,}8$ (tại $x = 5$) và $m = 4$ (tại $x = 2$).

---

### Bài T1.4 (ĐVKT 2.2 & 2.3 — Tọa độ trọng tâm & Độ dài vectơ trong $Oxyz$)
Trong không gian $Oxyz$, cho ba điểm $A(1; -2; 3),\ B(3; 4; -1),\ C(-1; 1; 4)$. Tìm tọa độ trọng tâm $G$ của $\triangle ABC$ và tính độ dài đoạn thẳng $AB$.

**Lời giải chi tiết:**
- $G = \left(\dfrac{1+3-1}{3}; \dfrac{-2+4+1}{3}; \dfrac{3-1+4}{3}\right) = (1; 1; 2)$.
- $\overrightarrow{AB} = (2; 6; -4) \Rightarrow AB = \sqrt{2^2 + 6^2 + (-4)^2} = \sqrt{56} = 2\sqrt{14}$.

---

### Bài T1.5 (ĐVKT 3.1 & 3.2 — Tính trọn bộ số đặc trưng mẫu ghép nhóm)
Bảng thống kê chiều cao (đơn vị: cm) của 40 học sinh lớp 12 như sau:

| Chiều cao (cm) | $[150; 155)$ | $[155; 160)$ | $[160; 165)$ | $[165; 170)$ | $[170; 175)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Số học sinh** | 3 | 9 | 16 | 8 | 4 |

Tính khoảng biến thiên $R$, khoảng tứ phân vị $\Delta_Q$, phương sai $s^2$ và độ lệch chuẩn $s$ *(làm tròn đến hàng phần trăm)*.

**Lời giải chi tiết:**
- Cỡ mẫu $n = 40$. Giá trị đại diện: $152{,}5;\ 157{,}5;\ 162{,}5;\ 167{,}5;\ 172{,}5$.
- **Khoảng biến thiên:** $R = 175 - 150 = 25$ (cm).
- **Tứ phân vị:**
  - $\dfrac{n}{4} = 10 \in (3; 12] \Rightarrow Q_1 \in [155; 160)$: $Q_1 = 155 + \dfrac{10 - 3}{9}\cdot 5 = \dfrac{1430}{9} \approx 158{,}89$.
  - $\dfrac{3n}{4} = 30 \in (28; 36] \Rightarrow Q_3 \in [165; 170)$: $Q_3 = 165 + \dfrac{30 - 28}{8}\cdot 5 = 166{,}25$.
  - $\Delta_Q = Q_3 - Q_1 = \dfrac{265}{36} \approx 7{,}36$ (cm).
- **Số trung bình, phương sai, độ lệch chuẩn:**
  - $\bar{x} = \dfrac{1301}{8} = 162{,}625$.
  - $s^2 = \dfrac{1799}{64} = 28{,}109375 \approx 28{,}11$; $\quad s = \sqrt{s^2} \approx 5{,}30$ (cm).

---

## TẦNG 2: BỨT PHÁ ĐIỂM GIỎI (VẬN DỤNG: Mục tiêu 8,5 – 9,0 điểm)

### Bài T2.1 (ĐVKT 1.3 — Tham số đường tiệm cận xiên)
Tìm giá trị của tham số thực $m$ ($m \neq 0$) để đường tiệm cận xiên của đồ thị hàm số $y = \dfrac{mx^2 + (m - 1)x + 2}{x + 1}$ đi qua điểm $P(1; 5)$.

**Lời giải chi tiết:**
- Phân tích tử theo mẫu: $mx^2 + (m - 1)x + 2 = (x + 1)(mx - 1) + 3 \Rightarrow y = mx - 1 + \dfrac{3}{x + 1}$.
- Vì $3 \neq 0$ và $m \neq 0$, đường tiệm cận xiên của đồ thị là $d: y = mx - 1$.
- $P(1; 5) \in d \Leftrightarrow 5 = m\cdot 1 - 1 \Leftrightarrow m = 6$.
- **Đáp số:** $m = 6$.

---

### Bài T2.2 (ĐVKT 1.1 — Đường thẳng đi qua hai điểm cực trị hàm bậc ba)
Viết phương trình đường thẳng đi qua hai điểm cực trị của đồ thị hàm số $y = x^3 - 3x^2 - 9x + 1$.

**Lời giải chi tiết:**
- $y' = 3x^2 - 6x - 9 = 0 \Leftrightarrow x = -1$ hoặc $x = 3$.
- Hai điểm cực trị của đồ thị là $A(-1; 6)$ và $B(3; -26)$.
- Hệ số góc: $k = \dfrac{-26 - 6}{3 - (-1)} = -8 \Rightarrow$ phương trình đường thẳng $AB$: $y = -8(x + 1) + 6 \Leftrightarrow y = -8x - 2$.

---

### Bài T2.3 (ĐVKT 1.4 — Tối ưu hóa giá cho thuê căn hộ)
Một khu căn hộ dịch vụ tại TP.HCM có 60 căn hộ cho thuê. Nếu giá thuê mỗi căn là 6 triệu đồng/tháng thì toàn bộ 60 căn đều có khách thuê. Biết rằng cứ mỗi lần tăng giá thuê thêm $200\,000$ đồng/tháng thì có thêm 1 căn bị bỏ trống. Hỏi chủ đầu tư nên đặt giá thuê bao nhiêu triệu đồng/tháng để tổng doanh thu hàng tháng lớn nhất?

**Lời giải chi tiết:**
- Gọi số lần tăng giá $0{,}2$ triệu đồng là $k$ ($k \in \mathbb{N},\ 0 \le k \le 60$).
- Giá thuê mới: $6 + 0{,}2k$ (triệu đồng); số căn cho thuê được: $60 - k$.
- Hàm doanh thu: $R(k) = (60 - k)(6 + 0{,}2k) = -0{,}2k^2 + 6k + 360$.
- $R'(k) = -0{,}4k + 6 = 0 \Leftrightarrow k = 15$ (thỏa mãn nguyên dương).
- Giá thuê tối ưu: $6 + 0{,}2 \times 15 = 9$ triệu đồng/tháng (đạt doanh thu cực đại $405$ triệu đồng/tháng).
- **Đáp số:** $9$.

---

### Bài T2.4 (ĐVKT 2.2 & 2.3 — Tìm điểm trên trục tọa độ tạo tam giác vuông)
Trong không gian $Oxyz$, cho hai điểm $A(1; 2; 1)$ và $B(2; -1; 5)$. Tìm tất cả các điểm $M$ thuộc trục $Oz$ sao cho tam giác $MAB$ vuông tại $M$.

**Lời giải chi tiết:**
- Vì $M \in Oz$ nên $M(0; 0; z)$. Ta có $\overrightarrow{MA} = (1; 2; 1 - z)$, $\overrightarrow{MB} = (2; -1; 5 - z)$.
- $\triangle MAB$ vuông tại $M \Leftrightarrow \overrightarrow{MA} \cdot \overrightarrow{MB} = 0$ (và $M$ không trùng $A, B$):
  $$1\cdot 2 + 2\cdot(-1) + (1 - z)(5 - z) = 0 \Leftrightarrow z^2 - 6z + 5 = 0 \Leftrightarrow z = 1 \text{ hoặc } z = 5.$$
- **Kết luận:** $M_1(0; 0; 1)$ và $M_2(0; 0; 5)$.

---

### Bài T2.5 (ĐVKT 3.1 & 3.2 — Tìm tần số chưa biết từ số trung bình)
Cho mẫu số liệu ghép nhóm có số trung bình $\bar{x} = 25{,}75$:

| Nhóm | $[10; 16)$ | $[16; 22)$ | $[22; 28)$ | $[28; 34)$ | $[34; 40)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Tần số** | 2 | 6 | $k$ | 10 | 2 |

Tìm $k$ và tính khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu.

**Lời giải chi tiết:**
- Giá trị đại diện: $13,\ 19,\ 25,\ 31,\ 37$. Cỡ mẫu: $n = 20 + k$.
- Ta có $\bar{x} = \dfrac{2\cdot 13 + 6\cdot 19 + 25k + 10\cdot 31 + 2\cdot 37}{20 + k} = \dfrac{524 + 25k}{20 + k} = 25{,}75 \Leftrightarrow 524 + 25k = 515 + 25{,}75k \Leftrightarrow 0{,}75k = 9 \Leftrightarrow k = 12$.
- Với $k = 12 \Rightarrow n = 32$:
  - $\dfrac{n}{4} = 8 \Rightarrow Q_1$ nằm ngay biên phải nhóm $[16; 22)$: $Q_1 = 16 + \dfrac{8 - 2}{6}\cdot 6 = 22$.
  - $\dfrac{3n}{4} = 24 \in (20; 30] \Rightarrow Q_3 = 28 + \dfrac{24 - 20}{10}\cdot 6 = 30{,}4$.
- **Đáp số:** $k = 12$; $\Delta_Q = 30{,}4 - 22 = 8{,}4$.

---

## TẦNG 3: TOÁN THỰC TẾ & CÂU PHÂN LOẠI (VẬN DỤNG CAO: Mục tiêu 9,5 – 10,0 điểm)

### Bài T3.1 (ĐVKT 1.4 VDC — Cửa sổ vòm Norman tối đa hóa ánh sáng)
Một khung cửa sổ có dạng phía dưới là hình chữ nhật và phía trên là nửa hình tròn gắn liền với cạnh trên của hình chữ nhật. Biết tổng chu vi toàn bộ khung cửa là $8\text{ m}$. Tính diện tích lớn nhất của khung cửa sổ đó *(đơn vị: $\text{m}^2$, làm tròn đến hàng phần trăm)*.

**Lời giải chi tiết:**
- Gọi bán kính nửa hình tròn là $r$ ($r > 0$), suy ra chiều rộng hình chữ nhật là $2r$; gọi chiều cao phần hình chữ nhật là $h$ ($h > 0$).
- Chu vi khung: $2r + 2h + \pi r = 8 \Rightarrow h = 4 - r\left(1 + \dfrac{\pi}{2}\right)$ (điều kiện $0 < r < \dfrac{8}{2 + \pi}$).
- Diện tích cửa sổ:
  $$S(r) = 2rh + \frac{1}{2}\pi r^2 = 8r - r^2\left(2 + \frac{\pi}{2}\right).$$
- $S'(r) = 8 - r(4 + \pi) = 0 \Leftrightarrow r = \dfrac{8}{4 + \pi}$ (thỏa mãn điều kiện biên).
- Diện tích lớn nhất: $S_{\max} = \dfrac{32}{4 + \pi} \approx 4{,}48\text{ m}^2$.
- **Đáp số:** `4,48`.

---

### Bài T3.2 (ĐVKT 1.4 VDC — Bài toán cứu hộ bãi biển Vũng Tàu)
Một nhân viên cứu hộ đang ở điểm $A$ trên bờ biển thẳng, phát hiện một người gặp nạn ở điểm $B$ cách bờ biển $60\text{ m}$ (hình chiếu vuông góc của $B$ lên bờ là $H$ sao cho $AH = 100\text{ m}$). Nhân viên cứu hộ chạy bộ dọc bờ biển với vận tốc $4\text{ m/s}$ đến điểm $M$ trên đoạn $AH$, rồi bơi thẳng từ $M$ đến $B$ với vận tốc $2\text{ m/s}$. Tính thời gian ngắn nhất để nhân viên tiếp cận được người gặp nạn *(đơn vị: giây, làm tròn đến hàng phần trăm)*.

**Lời giải chi tiết:**
- Đặt $HM = x$ ($0 \le x \le 100$). Khi đó $AM = 100 - x$, $MB = \sqrt{x^2 + 60^2} = \sqrt{x^2 + 3600}$.
- Tổng thời gian: $T(x) = \dfrac{100 - x}{4} + \dfrac{\sqrt{x^2 + 3600}}{2}$.
- $T'(x) = -\dfrac{1}{4} + \dfrac{x}{2\sqrt{x^2 + 3600}} = 0 \Leftrightarrow 2x = \sqrt{x^2 + 3600} \Leftrightarrow 3x^2 = 3600 \Leftrightarrow x = 20\sqrt{3} \approx 34{,}64 \in [0; 100]$.
- Thời gian ngắn nhất: $T_{\min} = T(20\sqrt{3}) = 25 + 15\sqrt{3} \approx 50{,}98\text{ (giây)}$.
- **Đáp số:** `50,98`.

---

### Bài T3.3 (ĐVKT 2.3 VDC — Cực trị tổng bình phương độ dài bằng tâm tỉ cự)
Trong không gian $Oxyz$, cho ba điểm $A(2; 3; 1),\ B(-1; 6; 4),\ C(4; 1; -3)$ và điểm $M$ thay đổi trên mặt phẳng $(Oxz)$. Tìm giá trị nhỏ nhất của biểu thức $P = MA^2 + 2MB^2 + 3MC^2$.

**Lời giải chi tiết:**
- Gọi $I$ là điểm thỏa mãn $\overrightarrow{IA} + 2\overrightarrow{IB} + 3\overrightarrow{IC} = \overrightarrow{0}$:
  $$I = \frac{A + 2B + 3C}{6} = \left(\frac{2 - 2 + 12}{6}; \frac{3 + 12 + 3}{6}; \frac{1 + 8 - 9}{6}\right) = (2; 3; 0).$$
- Chèn điểm $I$: $P = 6MI^2 + IA^2 + 2IB^2 + 3IC^2$.
- Vì $IA^2 + 2IB^2 + 3IC^2$ không đổi, $P$ nhỏ nhất $\Leftrightarrow MI$ nhỏ nhất $\Leftrightarrow M$ là hình chiếu vuông góc của $I(2; 3; 0)$ lên $(Oxz) \Rightarrow M(2; 0; 0)$, $MI = 3$.
- Tính trực tiếp: $MA^2 = 10$, $MB^2 = 61$, $MC^2 = 14 \Rightarrow P_{\min} = 10 + 2(61) + 3(14) = 174$.
- **Đáp số:** `174`.

---

### Bài T3.4 (ĐVKT 2.3 VDC — Cân bằng 3 sợi dây cáp đối xứng trong không gian)
Một chậu cây nặng $90\text{ N}$ được treo cân bằng bằng 3 sợi dây cáp không giãn có độ dài bằng nhau $SA, SB, SC$ gắn vào trần nhà nằm ngang. Biết mỗi sợi dây tạo với mặt phẳng trần nhà một góc $60^\circ$ và độ lớn lực căng trên cả 3 dây bằng nhau. Tính độ lớn lực căng của mỗi sợi dây *(đơn vị: Newton, làm tròn đến hàng phần mười)*.

**Lời giải chi tiết:**
- Gọi lực căng mỗi dây là $T > 0$. Chiếu điều kiện cân bằng $\vec{F}_1 + \vec{F}_2 + \vec{F}_3 + \vec{P} = \vec{0}$ lên phương thẳng đứng $Oz$ (hướng lên):
  $$3 \cdot T \cdot \sin 60^\circ = 90 \Leftrightarrow 3T \cdot \frac{\sqrt{3}}{2} = 90 \Leftrightarrow T = \frac{60}{\sqrt{3}} = 20\sqrt{3} \approx 34{,}6\text{ (N)}.$$
- **Bẫy cần tránh:** Góc cho là góc giữa dây với **mặt phẳng trần ngang** ($60^\circ$) nên thành phần thẳng đứng là $T\sin 60^\circ$; nếu đề cho góc với **phương thẳng đứng** thì dùng $T\cos\alpha$!
- **Đáp số:** `34,6`.

---

<div align="right"><strong>T12-CHK1-20261215-CD01-thiquocthuan</strong></div>
