# ĐỀ CƯƠNG ÔN TẬP TỔNG HỢP CUỐI HỌC KÌ I — MÔN TOÁN LỚP 12
**Bám sát 100% Ma trận & Bản đặc tả Sở GD&ĐT TP.HCM (Năm học 2026 – 2027)**
*Thời lượng chuẩn đề thi: 90 phút | Cấu trúc: 12 TN (3,0đ) + 4 Đ/S (4,0đ) + 6 TLN (3,0đ)*

---

## CHƯƠNG I. ỨNG DỤNG ĐẠO HÀM ĐỂ KHẢO SÁT VÀ VẼ ĐỒ THỊ HÀM SỐ (5,0 điểm — 50%)

### 1.1. Tính đơn điệu và cực trị của hàm số (1,75 điểm)
- **Định lí đơn điệu:** Cho hàm số $y = f(x)$ có đạo hàm trên khoảng $K$:
  - $f'(x) \ge 0\ \forall x \in K$ và $f'(x) = 0$ tại hữu hạn điểm $\Rightarrow$ hàm số **đồng biến** trên $K$.
  - $f'(x) \le 0\ \forall x \in K$ và $f'(x) = 0$ tại hữu hạn điểm $\Rightarrow$ hàm số **nghịch biến** trên $K$.
  - **Điều kiện áp dụng (Bẫy #2):** Tuyệt đối **KHÔNG** dùng ký hiệu hợp $\cup$ để kết luận khoảng đơn điệu khi hàm bị gián đoạn (ví dụ: viết *"đồng biến trên $(-\infty; 1)$ và $(1; +\infty)$"*, KHÔNG viết $(-\infty; 1) \cup (1; +\infty)$).
- **Cực trị hàm số:**
  - $x_0$ là **điểm cực đại** nếu $f'(x)$ đổi dấu từ **$(+) \to (-)$** qua $x_0$; là **điểm cực tiểu** nếu đổi dấu từ **$(-) \to (+)$** qua $x_0$.
  - Nghiệm bội chẵn của $f'(x) = 0$ (ví dụ $(x - 2)^2$) **KHÔNG** là điểm cực trị vì $f'(x)$ không đổi dấu.
  - **Phân biệt thuật ngữ (Bẫy #1):**
    - *Điểm cực trị của hàm số:* hoành độ $x_0$.
    - *Giá trị cực trị (cực đại / cực tiểu):* tung độ $y_0 = f(x_0)$.
    - *Điểm cực trị của đồ thị hàm số:* tọa độ điểm $M(x_0; y_0)$.
- **Công thức giải nhanh (Hàm bậc ba & Hàm phân thức bậc 2/bậc 1):**
  - Hàm bậc ba $y = ax^3 + bx^2 + cx + d\ (a \neq 0)$ có 2 điểm cực trị $\Leftrightarrow b^2 - 3ac > 0$.
  - Hoành độ tâm đối xứng đồ thị bậc ba: $x_I = -\dfrac{b}{3a}$ (trung điểm 2 điểm cực trị).
  - Hàm phân thức $y = \dfrac{u(x)}{v(x)}$ đạt cực trị tại $x_0 \Rightarrow y(x_0) = \dfrac{u'(x_0)}{v'(x_0)}$ *(rất mạnh khi tính nhanh tung độ cực trị)*.

### 1.2. Giá trị lớn nhất và giá trị nhỏ nhất của hàm số (1,0 điểm)
- **Quy trình tìm GTLN ($M$), GTNN ($m$) của $f(x)$ liên tục trên đoạn $[a; b]$:**
  1. Tìm các điểm $x_i \in (a; b)$ sao cho $f'(x_i) = 0$ hoặc $f'(x_i)$ không xác định.
  2. Tính $f(a),\ f(b),\ f(x_i)$.
  3. So sánh: $M = \max\{f(a), f(b), f(x_i)\}$, $m = \min\{f(a), f(b), f(x_i)\}$.
- **Lưu ý đặc biệt:** Trên khoảng $(a; b)$ hoặc nửa khoảng, **bắt buộc lập bảng biến thiên** để kiểm tra giới hạn tại hai đầu mút (GTLN/GTNN có thể không tồn tại).

### 1.3. Đường tiệm cận của đồ thị hàm số (0,75 điểm)
- **Tiệm cận ngang (TCN):** Đường thẳng $y = y_0$ nếu $\lim\limits_{x \to +\infty} f(x) = y_0$ hoặc $\lim\limits_{x \to -\infty} f(x) = y_0$. *(Đồ thị có tối đa 2 TCN).*
- **Tiệm cận đứng (TCĐ):** Đường thẳng $x = x_0$ nếu ít nhất một trong các giới hạn $\lim\limits_{x \to x_0^+} f(x),\ \lim\limits_{x \to x_0^-} f(x)$ bằng $+\infty$ hoặc $-\infty$. *(Điều kiện bắt buộc: rút gọn nhân tử chung tử – mẫu trước khi kết luận TCĐ!)*
- **Tiệm cận xiên (TCX):** Đường thẳng $y = ax + b\ (a \neq 0)$ nếu $\lim\limits_{x \to +\infty}[f(x) - (ax + b)] = 0$ (hoặc $x \to -\infty$):
  $$a = \lim_{x \to \pm\infty} \frac{f(x)}{x}, \qquad b = \lim_{x \to \pm\infty} \big[f(x) - ax\big]$$
  - **Mẹo chia đa thức cho hàm bậc 2 / bậc 1:** Biến đổi $y = \dfrac{px^2+qx+r}{mx+n} = ax + b + \dfrac{k}{mx+n}\ (k \neq 0) \Rightarrow$ TCĐ: $x = -\dfrac{n}{m}$, TCX: $y = ax + b$, **Tâm đối xứng** là giao điểm $I$ của TCĐ và TCX.

![Đồ thị hàm phân thức và các đường tiệm cận](../assets/figures/fig_guide_rational_asymptotes.png)

### 1.4. Khảo sát, nhận dạng đồ thị & Bài toán tối ưu thực tế (1,5 điểm)
- **4 dáng đồ thị hàm bậc ba $y = ax^3 + bx^2 + cx + d\ (a \neq 0)$:** Nhánh phải đi lên $\Leftrightarrow a > 0$; nhánh phải đi xuống $\Leftrightarrow a < 0$; giao $Oy$ tại $(0; d)$.

![4 dạng đồ thị hàm bậc ba](../assets/figures/fig_guide_cubic_types.png)

- **Mô hình bài toán tối ưu thực tế (Kinh tế – Kĩ thuật – Hình học):**
  - **Kinh tế:** Doanh thu $R(x) = x \cdot p(x)$; Chi phí $C(x)$; Chi phí trung bình $\overline{C}(x) = \dfrac{C(x)}{x}$; Lợi nhuận sau thuế $L(x) = R(x) - C(x) - t \cdot x$.
  - **Vật lí:** Vận tốc $v(t) = s'(t)$; Gia tốc $a(t) = v'(t) = s''(t)$.
  - **Hình học / Kĩ thuật:** Chọn ẩn kích thước $x$ kèm **điều kiện biên vật lí** ($0 < x < x_{\max}$), biểu diễn diện tích/thể tích/chi phí theo $x$, giải $f'(x) = 0$ và lập BBT khẳng định cực trị toàn cục.
  - **Kiểm tra điều kiện nguyên:** Nếu $x$ là số sản phẩm/số khách nguyên mà nghiệm $x_0 \notin \mathbb{N}$, phải so sánh hai giá trị nguyên kề $\lfloor x_0 \rfloor$ và $\lceil x_0 \rceil$.

---

## CHƯƠNG II. VECTƠ VÀ HỆ TRỤC TỌA ĐỘ TRONG KHÔNG GIAN (2,75 điểm — 27,5%)

### 2.1. Vectơ trong không gian (0,5 điểm)
- **Quy tắc hình hộp:** Với hình hộp $ABCD.A'B'C'D'$, ta luôn có $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
- **Trung điểm & Trọng tâm:**
  - $M$ là trung điểm $AB \Leftrightarrow \overrightarrow{OA} + \overrightarrow{OB} = 2\overrightarrow{OM}$.
  - $G$ là trọng tâm $\triangle BCD \Leftrightarrow \overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = 3\overrightarrow{AG}$.
  - $G$ là trọng tâm tứ diện $ABCD \Leftrightarrow \overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \overrightarrow{0}$.
- **Tích vô hướng & Góc:** $\vec{u} \cdot \vec{v} = |\vec{u}|\cdot|\vec{v}|\cdot\cos(\vec{u},\vec{v})$. *(Bẫy #6: Đưa hai vectơ về **chung điểm gốc** trước khi xác định góc! Trong hình lập phương, $(\overrightarrow{AB}, \overrightarrow{B'D'}) = (\overrightarrow{AB}, \overrightarrow{BD}) = 180^\circ - \widehat{ABD} = 135^\circ$).*

![Quy tắc hình hộp và cân bằng lực 3D](../assets/figures/fig_guide_oxyz_cube_forces.png)

### 2.2. Hệ trục tọa độ trong không gian $Oxyz$ (1,25 điểm)
- $\overrightarrow{OM} = x\vec{i} + y\vec{j} + z\vec{k} \Leftrightarrow M(x; y; z)$. *(Bẫy: khuyết thành phần nào thì tọa độ thành phần đó bằng $0$).*
- **Hình chiếu & Đối xứng của $M(x_0; y_0; z_0)$:**
  - Chiếu lên $Ox$: $(x_0; 0; 0)$ | lên $(Oxy)$: $(x_0; y_0; 0)$ *(thiếu trục nào thì tọa độ đó bằng $0$)*.
  - Đối xứng qua $Oy$: $(-x_0; y_0; -z_0)$ | qua $(Oxz)$: $(x_0; -y_0; z_0)$ *(đổi dấu các trục bị thiếu)*.
- **Điểm thỏa mãn điều kiện hình học:**
  - $ABCD$ là hình bình hành $\Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC} \Leftrightarrow D = A + C - B$. *(Bẫy #7: Đúng thứ tự đỉnh!)*
  - Chia đoạn thẳng: $\overrightarrow{AM} = k\overrightarrow{MB} \Leftrightarrow M = \dfrac{A + kB}{1 + k}\ (k \neq -1)$.
  - Trọng tâm $\triangle ABC$: $G\left(\dfrac{x_A+x_B+x_C}{3}; \dfrac{y_A+y_B+y_C}{3}; \dfrac{z_A+z_B+z_C}{3}\right)$.

### 2.3. Biểu thức tọa độ của các phép toán vectơ & Cực trị 3D (1,0 điểm)
Cho $\vec{u} = (x_1; y_1; z_1)$, $\vec{v} = (x_2; y_2; z_2)$:
- $|\vec{u}| = \sqrt{x_1^2 + y_1^2 + z_1^2}$; $\quad \vec{u} \cdot \vec{v} = x_1x_2 + y_1y_2 + z_1z_2$; $\quad \vec{u} \perp \vec{v} \Leftrightarrow x_1x_2 + y_1y_2 + z_1z_2 = 0$.
- $\cos(\vec{u}, \vec{v}) = \dfrac{x_1x_2 + y_1y_2 + z_1z_2}{\sqrt{x_1^2+y_1^2+z_1^2}\cdot\sqrt{x_2^2+y_2^2+z_2^2}}$ (góc nhọn $\Leftrightarrow \vec{u}\cdot\vec{v} > 0$, góc tù $\Leftrightarrow \vec{u}\cdot\vec{v} < 0$).
- **Cân bằng lực 3D:** $\sum \vec{F}_i + \vec{P} = \vec{0}$. Biểu diễn mỗi lực căng theo vectơ đơn vị dọc sợi dây: $\vec{F}_i = T_i \cdot \dfrac{\overrightarrow{SA_i}}{|\overrightarrow{SA_i}|}$.
- **Cực trị tâm tỉ cự ($M$ chạy trên mặt phẳng tọa độ hoặc trục tọa độ):**
  - Tìm điểm $I$ thỏa $\alpha\overrightarrow{IA} + \beta\overrightarrow{IB} + \gamma\overrightarrow{IC} = \vec{0}\ (\alpha + \beta + \gamma \neq 0) \Rightarrow I = \dfrac{\alpha A + \beta B + \gamma C}{\alpha + \beta + \gamma}$.
  - Khi đó: $\left|\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC}\right| = |\alpha + \beta + \gamma|\cdot MI$ đạt **GTNN** khi $M$ là **hình chiếu vuông góc của $I$** lên mặt phẳng/trục tọa độ! *(Bẫy #9: KHÔNG quên nhân hệ số $|\alpha+\beta+\gamma|$!)*
- **Cực trị tổng khoảng cách $MA + MB$ với $M \in (Oxy)$ ($A, B$ cùng phía):** Lấy $B'(x_B; y_B; -z_B)$ đối xứng $B$ qua $(Oxy) \Rightarrow (MA + MB)_{\min} = AB'$.

---

## CHƯƠNG III. CÁC SỐ ĐẶC TRƯNG ĐO MỨC ĐỘ PHÂN TÁN MẪU SỐ LIỆU GHÉP NHÓM (2,25 điểm — 22,5%)

Cho mẫu số liệu ghép nhóm gồm $k$ nhóm $[a_1; a_2),\ [a_2; a_3),\ \dots,\ [a_k; a_{k+1})$ với tần số $m_1, m_2, \dots, m_k$, cỡ mẫu $n = \sum\limits_{i=1}^k m_i$, giá trị đại diện $x_i = \dfrac{a_i + a_{i+1}}{2}$.

### 3.1. Khoảng biến thiên ($R$) và Khoảng tứ phân vị ($\Delta_Q$) (1,25 điểm)
- **Khoảng biến thiên:** $R = u_{\text{cuối}} - u_{\text{đầu}}$, trong đó $u_{\text{đầu}}$ là đầu mút trái của **nhóm đầu tiên có tần số khác $0$**, $u_{\text{cuối}}$ là đầu mút phải của **nhóm cuối cùng có tần số khác $0$**.
  - **Bẫy #10 (Kinh điển TP.HCM):** Nếu bảng có nhóm đầu/cuối tần số $m_i = 0$, **phải loại bỏ nhóm đó** trước khi tính $R$!
- **Tứ phân vị $Q_1, Q_3$ và Khoảng tứ phân vị $\Delta_Q$:**
  - Nếu nhóm chứa $Q_1$ là $[u_p; u_{p+1})$ (nhóm đầu tiên có tần số tích lũy $cf \ge \dfrac{n}{4}$) với tần số $m_p$ và tần số tích lũy trước đó là $C = m_1 + \dots + m_{p-1}$:
    $$Q_1 = u_p + \frac{\frac{n}{4} - C}{m_p}\cdot (u_{p+1} - u_p)$$
  - Tương tự cho $Q_3$ (thay $\dfrac{n}{4}$ bằng $\dfrac{3n}{4}$).
  - **Khoảng tứ phân vị:** $\Delta_Q = Q_3 - Q_1$ *(đo độ phân tán của 50% số liệu ở giữa, không bị ảnh hưởng bởi giá trị ngoại lệ)*.

### 3.2. Phương sai ($s^2$) và Độ lệch chuẩn ($s$) (1,0 điểm)
- **Số trung bình:** $\bar{x} = \dfrac{1}{n}\sum\limits_{i=1}^k m_i x_i$.
- **Phương sai (Chuẩn — chia cho $n$):**
  $$s^2 = \frac{1}{n}\sum_{i=1}^k m_i (x_i - \bar{x})^2 = \left(\frac{1}{n}\sum_{i=1}^k m_i x_i^2\right) - \bar{x}^2$$
- **Độ lệch chuẩn:** $s = \sqrt{s^2}$.
- **Ý nghĩa so sánh:** Với hai mẫu cùng đơn vị đo (và trung bình tương đương), mẫu có **$s$ (hoặc $s^2$) nhỏ hơn** thì có mức độ phân tán thấp hơn (**đồng đều hơn / ổn định hơn / ít rủi ro hơn**).
- **Bẫy #11 & #12 (Bấm máy Casio & TLN):**
  - Trên Casio `fx-580VNX / 880BTG` (Menu 6 `Statistics` → `1-Variable` bật `Frequency: On`), đọc **`\sigma^2 x`** (phương sai) và **`\sigma x`** (độ lệch chuẩn), **KHÔNG** đọc `s^2 x` hay `sx` (chia $n-1$)!
  - **Tuyệt đối không làm tròn $\bar{x}$** ở bước trung gian khi tính tay; lưu $\bar{x}$ vào biến nhớ `A` rồi mới tính $s^2, s$.

---

## BẢNG TÓM TẮT 6 LỖI SAI MẤT ĐIỂM OAN NHIỀU NHẤT TRONG PHÒNG THI

| # | Ô kiến thức | Sai lầm phổ biến | Cách phòng tránh 3 giây |
| :-: | :--- | :--- | :--- |
| 1 | 1.1 – Cực trị | Nhìn đồ thị $f'(x)$ tưởng là đồ thị $f(x)$ | Khoanh tròn nhãn $y = f'(x)$ ngay khi đọc đề; đếm số lần đồ thị **cắt xuyên** trục $Ox$ |
| 2 | 1.3 – Tiệm cận | Quên rút gọn nghiệm chung tử–mẫu | Thay nghiệm mẫu $x_0$ vào tử; nếu tử $= 0$ thì bắt buộc phân tích nhân tử trước |
| 3 | 2.1 – Góc vectơ | Lấy góc trong tam giác khi 2 vectơ nối đuôi nhau | Đưa 2 vectơ về chung gốc; nếu 1 vectơ nối đuôi vectơ kia $\Rightarrow$ lấy $180^\circ - \alpha$ |
| 4 | 2.3 – Tâm tỉ cự | Quên nhân $|\alpha + \beta + \gamma|$ vào $MI_{\min}$ | Luôn viết nguyên đẳng thức $|\sum \alpha_i \overrightarrow{MA_i}| = |\sum \alpha_i|\cdot MI$ |
| 5 | 3.1 – Khoảng biến thiên | Lấy $a_{k+1} - a_1$ khi nhóm đầu/cuối có tần số $0$ | Gạch chéo mọi cột có $m_i = 0$ ở hai đầu bảng trước khi trừ |
| 6 | 3.2 – Phương sai & TLN | Chia $n-1$ hoặc nhầm $s^2$ với $s$ | Gạch chân từ khóa **"phương sai ($s^2$)"** hay **"độ lệch chuẩn ($s$)"** và số chữ số làm tròn |
