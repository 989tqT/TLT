# THEORY AND FORMULAS — HỆ THỐNG LÝ THUYẾT BẢN CHẤT, QUY TẮC 3D & CÔNG THỨC THỰC DỤNG VẬT LÝ 12 (CHƯƠNG III – TỪ TRƯỜNG)

> **Chuẩn áp dụng:** GDPT 2018 Việt Nam (CTST / KNTT / CD), đối chiếu trực tiếp 36/36 nguồn `#12a1/SN-vật lý` (`VERIFIED_NLM`) và kiểm chứng 3D vector bằng Python.

---

## PHẦN 1. BẢN ĐỒ LÝ THUYẾT BẢN CHẤT THEO 5 CHUYÊN ĐỀ MA TRẬN (C3.1 – C3.5)

### C3.1. Từ trường, Tương tác từ, Từ phổ & Đường sức từ
- **Bản chất vật lý:** Từ trường là dạng vật chất tồn tại xung quanh **nam châm** hoặc **điện tích chuyển động (dòng điện)**. *Điện tích đứng yên chỉ gây điện trường tĩnh, không gây từ trường.*
- **Tính chất cơ bản của từ trường:** Tác dụng lực từ lên nam châm hoặc dòng điện khác đặt trong nó.
  - Hai nam châm: cùng cực đẩy nhau, khác cực hút nhau.
  - Hai dây dẫn thẳng song song mang dòng điện: **cùng chiều thì hút nhau**, **ngược chiều thì đẩy nhau** *(trái ngược với dấu điện tích tĩnh — rất hay gài bẫy Đúng/Sai!)*.
- **Từ phổ & Đường sức từ:**
  - Từ phổ: hình ảnh phân bố mạt sắt trong từ trường, cho thấy hình dạng trực quan của đường sức từ.
  - **4 tính chất bất biến của đường sức từ:**
    1. Qua mỗi điểm trong từ trường chỉ vẽ được **duy nhất một** đường sức từ (các đường sức từ **không bao giờ cắt nhau**).
    2. Đường sức từ là những **đường cong khép kín** (hoặc vô hạn ở hai đầu): **bên ngoài** nam châm/ống dây đi từ cực Bắc (`N`) sang cực Nam (`S`) — *Ra Bắc Vào Nam*; **bên trong** lòng nam châm/ống dây đi từ Nam (`S`) sang Bắc (`N`) để khép kín vòng!
    3. Tiếp tuyến tại mỗi điểm trùng phương vectơ cảm ứng từ $\vec{B}$, chiều trùng chiều cực Bắc kim nam châm thử nằm cân bằng tại điểm đó.
    4. Nơi từ trường mạnh vẽ đường sức **mau (dày)**, nơi từ trường yếu vẽ **thưa**. Từ trường đều có các đường sức là những đường thẳng song song, cùng chiều, cách đều nhau (ví dụ: khe hở nam châm chữ U, trong lòng ống dây hình trụ dài).

### C3.2. Lực từ, Cảm ứng từ $\vec{B}$ & Thí nghiệm Cân dòng điện
- **Độ lớn lực từ tác dụng lên đoạn dây dẫn thẳng mang dòng điện:**
  $$F = B \cdot I \cdot l \cdot \sin\alpha \quad (\alpha = \widehat{(\vec{I}, \vec{B})})$$
- **Ý nghĩa cảm ứng từ $B$:** Đặc trưng cho độ mạnh/yếu của từ trường về mặt tác dụng lực: $B = \frac{F}{I l \sin\alpha}$ (đơn vị SI: Tesla, $1\text{ T} = 1\ \frac{\text{N}}{\text{A}\cdot\text{m}} = 1\ \frac{\text{kg}}{\text{A}\cdot\text{s}^2}$).
- **Lực từ cực đại / bằng 0:**
  - $\alpha = 90^\circ$ ($\vec{I} \perp \vec{B}$) $\Rightarrow F_{\max} = BIl$.
  - $\alpha = 0^\circ$ hoặc $180^\circ$ ($\vec{I} \parallel \vec{B}$) $\Rightarrow F = 0$ *(dây dẫn đặt dọc theo đường sức từ không chịu lực từ!)*.
- **Nguyên lý cân dòng điện đo $B$ (Đề Bộ GD&ĐT 2025 / SGK CTST Bài 11):**
  - Nam châm đặt trên cân điện tử (số chỉ $m_0$ khi $I=0$), đoạn dây cứng (hoặc khung $N$ vòng cạnh $L$) giữ cố định nằm ngang trong khe từ trường.
  - Theo **Định luật III Newton**, dây chịu lực từ $\vec{F}$ do nam châm tác dụng $\Rightarrow$ nam châm chịu phản lực $\vec{F}' = -\vec{F}$ do dây tác dụng:
    - Nếu $\vec{F}$ tác dụng lên dây hướng **lên** $\Rightarrow \vec{F}'$ tác dụng lên nam châm hướng **xuống** $\Rightarrow$ số chỉ cân **tăng** ($m = m_0 + \frac{NBIL}{g}$).
    - Nếu $\vec{F}$ tác dụng lên dây hướng **xuống** $\Rightarrow \vec{F}'$ hướng **lên** $\Rightarrow$ số chỉ cân **giảm** ($m = m_0 - \frac{NBIL}{g}$).

### C3.3. Từ thông, Hiện tượng Cảm ứng điện từ (Lenz – Faraday) & Dòng Foucault
- **Từ thông qua khung dây $N$ vòng diện tích $S$:**
  $$\Phi = N \cdot B \cdot S \cdot \cos\alpha \quad (\text{đơn vị: Wb — Weber, } 1\text{ Wb} = 1\text{ T}\cdot\text{m}^2)$$
  trong đó $\alpha = \widehat{(\vec{n}, \vec{B})}$ là góc giữa **vectơ pháp tuyến $\vec{n}$** của mặt phẳng khung dây và $\vec{B}$.
  - *Bẫy kinh điển:* Nếu đề cho góc $\beta$ giữa $\vec{B}$ và **mặt phẳng khung dây**, bắt buộc đổi $\alpha = 90^\circ - \beta \Rightarrow \cos\alpha = \sin\beta$!
- **Điều kiện xuất hiện dòng điện cảm ứng:** Từ thông $\Phi$ qua **mạch kín** phải **biến thiên** ($\Delta\Phi \ne 0$). Nếu mạch hở (vòng cắt khe như Câu 146) thì vẫn có suất điện động cảm ứng $e_c$ ở hai đầu khe nhưng **không có dòng điện cảm ứng** ($I_c = 0$) và **không có lực từ cản trở**.
- **Định luật Faraday:** Độ lớn suất điện động cảm ứng tỉ lệ với tốc độ biến thiên từ thông:
  $$e_c = -N\frac{\Delta\Phi}{\Delta t} \implies |e_c| = N\left|\frac{\Delta\Phi}{\Delta t}\right|$$
- **Thanh dẫn thẳng $MN$ chuyển động cắt đường sức từ trường đều:**
  $$|e_c| = B \cdot v \cdot l \cdot \sin\theta \quad (\theta = \widehat{(\vec{v}, \vec{B})})$$
  Khi thanh trượt trên ray khép kín tổng điện trở $R$: $I_c = \frac{|e_c|}{R}$, chịu lực từ **hãm** ngược chiều chuyển động $F_{\text{hãm}} = B I_c l = \frac{B^2 l^2 v}{R}$ (khi $\vec{v} \perp \vec{B} \perp \vec{l}$), công suất cơ cần kéo đều bằng công suất tỏa nhiệt Joule $P_{\text{cơ}} = F_{\text{hãm}} v = I_c^2 R = \frac{B^2 l^2 v^2}{R}$.
- **Dòng điện Foucault (dòng xoáy):** Dòng cảm ứng sinh ra trong khối kim loại đặt trong từ trường biến thiên hoặc chuyển động trong từ trường.
  - *Có hại:* gây nóng lõi máy biến áp, động cơ $\Rightarrow$ khắc phục bằng cách ghép **nhiều lá thép kỹ thuật điện mỏng có sơn cách điện** song song với đường sức từ để tăng điện trở mạch xoáy.
  - *Có ích:* bếp từ (đáy nồi nhiễm từ nóng lên trực tiếp, mặt kính không tự nóng do cảm ứng mà chỉ nóng gián tiếp do dẫn nhiệt từ đáy nồi), phanh điện từ tàu cao tốc/xe tải nặng, lò nung cảm ứng.

### C3.4. Dòng điện Xoay chiều, Máy phát điện & Máy biến áp
- **Tạo dòng xoay chiều:** Khung dây $N$ vòng diện tích $S$ quay đều tốc độ góc $\omega = 2\pi f = \frac{2\pi}{T}$ quanh trục vuông góc với $\vec{B}$:
  $$\Phi(t) = \Phi_0\cos(\omega t + \varphi_0) \quad (\Phi_0 = NBS)$$
  $$e(t) = -\Phi'(t) = E_0\cos\left(\omega t + \varphi_0 - \frac{\pi}{2}\right) \quad (E_0 = \omega N B S)$$
  $\Rightarrow$ Suất điện động $e(t)$ **trễ pha $\frac{\pi}{2}$** so với từ thông $\Phi(t)$.
- **Giá trị cực đại & hiệu dụng:** $I = \frac{I_0}{\sqrt{2}}$, $U = \frac{U_0}{\sqrt{2}}$, $E = \frac{E_0}{\sqrt{2}}$.
  - Công suất tỏa nhiệt trên điện trở thuần $R$: $P = I^2 R = \frac{U^2}{R} = \frac{U_0^2}{2R}$ *(nhớ số 2 ở mẫu khi dùng cực đại $U_0$ hay $E_0$ — mấu chốt giải câu Bếp từ Đà Nẵng 2025!)*.
  - Mạng điện sinh hoạt Việt Nam: $U = 220\text{ V}$ ($U_0 \approx 311\text{ V}$), $f = 50\text{ Hz}$ ($T = 0,02\text{ s} = 20\text{ ms}$, đổi chiều $100$ lần/giây).
- **Máy phát điện xoay chiều:** $f = n p$ (với $n$ là tốc độ quay vòng/giây, $p$ là số cặp cực từ; nếu $n$ tính bằng vòng/phút thì $f = \frac{np}{60}$).
- **Máy biến áp lí tưởng (không hao phí, hoạt động dựa trên cảm ứng điện từ — CHỈ dùng với dòng xoay chiều, KHÔNG biến đổi dòng 1 chiều không đổi, KHÔNG đổi tần số $f$):**
  $$\frac{U_1}{U_2} = \frac{N_1}{N_2} = \frac{I_2}{I_1} \qquad (P_1 = P_2 \Leftrightarrow U_1 I_1 = U_2 I_2)$$
  - $N_2 > N_1 \Rightarrow U_2 > U_1$: máy tăng áp (giảm dòng $I$ khi truyền tải đi xa để giảm công suất hao phí $\Delta P = I^2 R_{\text{dây}} = \frac{P^2}{U^2} R_{\text{dây}}$ — tăng $U$ lên $k$ lần thì $\Delta P$ giảm $k^2$ lần!).

### C3.5. Điện từ trường, Sóng điện từ & Ứng dụng Thực tế
- **Liên hệ điện – từ (Maxwell):** Từ trường biến thiên sinh ra **điện trường xoáy** (đường sức là đường cong kín); điện trường biến thiên sinh ra từ trường biến thiên. Hai trường thống nhất thành **điện từ trường**, lan truyền trong không gian thành **sóng điện từ**.
- **5 tính chất vàng của sóng điện từ:**
  1. Truyền được trong **chân không** (vận tốc lớn nhất $c = 3\cdot 10^8\text{ m/s}$, bước sóng $\lambda = \frac{c}{f} = cT$) và trong các điện môi ($v < c$).
  2. Là **sóng ngang**: tại mọi điểm, $\vec{E} \perp \vec{B} \perp \vec{v}$ tạo thành **tam diện thuận $(\vec{E}, \vec{B}, \vec{v})$**.
  3. Tại cùng một điểm, dao động của $\vec{E}$ và $\vec{B}$ luôn **cùng pha** (đạt cực đại cùng lúc, bằng $0$ cùng lúc — *khác hẳn $\Phi$ và $e$ vuông pha!*).
  4. Tuân theo các quy luật truyền thẳng, phản xạ, khúc xạ, giao thoa, nhiễu xạ và mang năng lượng.
  5. Mạch thu/ứng dụng: Guitar điện (dây **sắt từ** + pickup cảm ứng), Micro điện động (cơ $\to$ điện bằng cảm ứng), Loa điện động (điện $\to$ cơ bằng lực từ Ampere), Sạc không dây & Thẻ NFC (cảm ứng điện từ / máy biến áp lõi không khí), MRI (từ trường mạnh + sóng vô tuyến), Đèn pin lắc tay (nam châm chuyển động trong cuộn dây).

---

## PHẦN 2. BỘ 5 QUY TẮC HÌNH HỌC & VECTOR 3D CHUẨN XÁC 100% (KHÔNG BAO GIỜ NHẦM TAY)

Quy ước hệ tọa độ chuẩn mặt phẳng trang giấy (hệ trục thuận $Oxyz$):
- $+\hat{x}$: sang **Phải** (Đông) | $+\hat{y}$: hướng **Lên** (Bắc) | $+\hat{z}$ ($\odot$): đi **Ra** khỏi trang giấy | $-\hat{z}$ ($\otimes$): đi **Vào** trang giấy.

| STT | Tên Quy tắc | Dùng để tìm đại lượng nào? | Thao tác Bàn tay Chuẩn GDPT 2018 | Biểu thức Vector 3D Kiểm chứng (Python-Exact) | Bẫy hay nhầm nhất |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1a** | **Nắm tay phải (Dây thẳng)** | Chiều đường sức từ $\vec{B}$ quanh dây thẳng mang dòng $I$ | Nắm bàn tay **PHẢI**: **ngón cái** chỉ chiều dòng $I$ $\Rightarrow$ **4 ngón khum** chỉ chiều đường sức từ $\vec{B}$. | $\vec{B} \parallel \vec{I} \times \vec{r}$ | Nhầm chiều nhìn đầu dây $\otimes$ (cùng chiều kim đồng hồ) vs $\odot$ (ngược chiều kim đồng hồ). |
| **1b** | **Nắm tay phải (Dây tròn / Ống dây)** | Chiều $\vec{B}$ trong lòng vòng dây / ống dây & cực `N–S` | Nắm bàn tay **PHẢI**: **4 ngón khum** theo chiều dòng $I$ ở mặt trước ống dây $\Rightarrow$ **ngón cái** chỉ chiều $\vec{B}$ trong lòng ống dây (chỉ ra cực **Bắc N**). | $\vec{B}_{\text{tâm}} \parallel \vec{n}_{\text{khum}}$ | Quên xem nét liền (mặt trước) hay nét đứt (mặt sau) của vòng dây quấn trên ống. |
| **2** | **Bàn tay TRÁI (Fleming)** | Chiều **Lực từ $\vec{F}$** lên đoạn dây mang dòng $I$ (hoặc lực Lorentz $\vec{F}_L$ lên hạt $q$) | Xòe bàn tay **TRÁI**:<br>• $\vec{B}$ **đâm vào lòng bàn tay**;<br>• Cổ tay $\to$ 4 ngón theo chiều **$I$** (hoặc $\vec{v}$ của $q>0$);<br>• **Ngón cái choãi $90^\circ$** chỉ chiều **$\vec{F}$**. | $\vec{F} = I\vec{L} \times \vec{B}$<br>$\vec{F}_L = q(\vec{v} \times \vec{B})$ | 1) Quên đảo chiều ngón cái khi hạt điện tích âm ($q < 0$).<br>2) Dùng tay phải thay tay trái.<br>3) Quên định luật III Newton khi hỏi lực tác dụng lên **nam châm đặt trên cân**. |
| **3** | **Bàn tay PHẢI (Thanh dẫn chuyển động)** | Chiều **dòng cảm ứng $I_c$** trong thanh dẫn `MN` chuyển động vận tốc $\vec{v}$ | Xòe bàn tay **PHẢI**:<br>• $\vec{B}$ **đâm vào lòng bàn tay**;<br>• **Ngón cái choãi $90^\circ$** theo chiều chuyển động **$\vec{v}$**;<br>• Cổ tay $\to$ 4 ngón chỉ chiều **$I_c$** (đi từ cực $-$ sang cực $+$ *bên trong* thanh). | $\vec{E}_m = \vec{v} \times \vec{B}$ | Nhầm cực nguồn: bên trong thanh `MN`, dòng cảm ứng đi từ **cực âm sang cực dương** (đầu mũi tên là cực dương `+` nối ra mạch ngoài). |
| **4** | **Định luật Lenz (3 bước bất bại)** | Chiều **dòng cảm ứng $I_c$** trong vòng dây / ống dây khi nam châm chuyển động hoặc $B$ đổi | **B1:** Xác định chiều $\vec{B}$ ban đầu xuyên qua khung.<br>**B2:** Xem $\Phi$ **tăng** ($\Rightarrow \vec{B}_c \uparrow\downarrow \vec{B}$) hay **giảm** ($\Rightarrow \vec{B}_c \uparrow\uparrow \vec{B}$).<br>**B3:** Dùng **Nắm tay phải** với ngón cái theo $\vec{B}_c \Rightarrow$ 4 ngón khum chỉ chiều $I_c$. | $\vec{B}_c \cdot \Delta\vec{\Phi} < 0$ | Nhầm nét vẽ 3D (nét liền ở gần mắt nhìn, nét đứt ở phía xa) khi chọn hình A/B/C/D như Câu 144–145. |
| **5** | **Tam diện thuận $(\vec{E}, \vec{B}, \vec{v})$** | Chiều truyền sóng điện từ $\vec{v}$ (hoặc $\vec{E}, \vec{B}$ còn thiếu) | Đặt 3 ngón vuông góc bàn tay **PHẢI** theo đúng thứ tự vòng tròn $(\vec{E} \to \vec{B} \to \vec{v})$:<br>• **Cách dễ nhớ nhất (khum tay phải):** 4 ngón duỗi theo $\vec{E}$, khum $90^\circ$ sang $\vec{B}$ $\Rightarrow$ **ngón cái** chỉ **$\vec{v}$**.<br>• **Cách 3 ngón tay phải:** Ngón **trỏ** = $\vec{E}$, ngón **giữa** = $\vec{B}$, ngón **cái** = $\vec{v}$ *(hoặc xoay vòng: cái $\vec{E}$, trỏ $\vec{B}$, giữa $\vec{v}$ — đều là hoán vị chẵn thuận!)*. | $\vec{E} \times \vec{B} \parallel \vec{v}$<br>$\det[\vec{E}, \vec{B}, \vec{v}] > 0$ | **Bẫy cực nguy hiểm:** Đổi thứ tự $\vec{E}$ và $\vec{B}$ ($\vec{B} \times \vec{E} = -\vec{v}$) sẽ ngược $180^\circ$! Luôn kiểm tra bằng quy tắc vòng thuận $\hat{x}\times\hat{y}=\hat{z}$. |

> **Mẹo nhớ 3 giây phân biệt Trái – Phải:**
> - **Lực** $\to$ chữ **L** (*Left* — Bàn tay **TRÁI**).
> - **Nguồn cảm ứng / Đường sức từ / Sóng điện từ** $\to$ Bàn tay **PHẢI**.

---

## PHẦN 3. KHO CÔNG THỨC THỰC DỤNG + MIỀN ÁP DỤNG (APPLY-IMMEDIATELY TABLE)

| Công thức chuẩn & Biến đổi nhanh | Ý nghĩa & Đơn vị SI từng đại lượng | Điều kiện áp dụng bắt buộc (ĐƯỢC / KHÔNG ĐƯỢC dùng) | Sai lầm kinh điển cần tránh |
| :--- | :--- | :--- | :--- |
| $F = B I l \sin\alpha$<br>$B = \dfrac{F}{I l \sin\alpha}$ | $F$: lực từ ($\text{N}$); $B$: cảm ứng từ ($\text{T}$); $I$: cường độ dòng ($\text{A}$); $l$: chiều dài đoạn dây trong từ trường ($\text{m}$); $\alpha = (\vec{I}, \vec{B})$ | **ĐƯỢC:** Đoạn dây **thẳng** đặt trong **từ trường đều**.<br>**KHÔNG:** Dây cong bất kỳ hoặc từ trường không đều (khi đó phải chia vi phân). | Quên đổi $l$ từ `cm` $\to$ `m`; dùng chiều dài toàn bộ dây thay vì phần nằm **trong** khe từ trường. |
| $F_{\text{khung}} = N B I L \sin\alpha$<br>$B = \dfrac{\Delta m \cdot g}{N I L}$ | $N$: số vòng dây; $\Delta m = |m - m_0|$ ($\text{kg}$); $g$: gia tốc trọng trường ($\text{m/s}^2$) | **ĐƯỢC:** Thí nghiệm cân dòng điện, cạnh $L$ đặt vuông góc $\vec{B}$ ($\sin\alpha = 1$).<br>**KHÔNG:** Quên hệ số $N$ nếu khung gồm nhiều vòng dây quấn chồng. | Quên đổi $\Delta m$ từ `g` $\to$ `kg` ($10^{-3}$); lấy luôn số chỉ $m$ của cân thay vì hiệu $|m - m_0|$. |
| $\tan\theta = \dfrac{F_{\text{từ}}}{P} = \dfrac{B I l}{m g}$ | $\theta$: góc lệch dây treo so với phương thẳng đứng; $m$: khối lượng thanh dây ($\text{kg}$) | **ĐƯỢC:** Thanh dây treo nằm ngang trong từ trường **thẳng đứng** ($\vec{F}_{\text{từ}}$ nằm ngang $\perp \vec{P}$).<br>**KHÔNG:** Nếu $\vec{B}$ nằm ngang $\Rightarrow \vec{F}_{\text{từ}}$ thẳng đứng, khi đó $2T = mg \mp BIl$ (không dùng $\tan\theta$!). | Nhầm hướng $\vec{B}$ thẳng đứng vs nằm ngang dẫn đến cộng đại số thay vì cộng vector vuông góc. |
| $\Phi = N B S \cos\alpha$ | $\Phi$: từ thông ($\text{Wb}$); $S$: diện tích 1 vòng ($\text{m}^2$); $\alpha = (\vec{n}, \vec{B})$ | **ĐƯỢC:** Khung phẳng đặt trong từ trường đều.<br>**KHÔNG:** Lấy $\alpha$ là góc giữa $\vec{B}$ và mặt phẳng khung! | Quên đổi $S$ từ $\text{cm}^2 \to \text{m}^2$ (phải nhân $10^{-4}$, không phải $10^{-2}$!); dùng $\cos\beta$ thay vì $\sin\beta$ khi đề cho góc hợp với mặt phẳng khung. |
| $|e_c| = N\left|\dfrac{\Delta\Phi}{\Delta t}\right| = N S \left|\dfrac{\Delta B}{\Delta t}\right|\cos\alpha$<br>$I_c = \dfrac{|e_c|}{R}$ | $e_c$: suất điện động cảm ứng ($\text{V}$); $\Delta t$: thời gian biến thiên ($\text{s}$); $R$: điện trở kín ($\Omega$) | **ĐƯỢC:** $B$ hoặc $S$ hoặc $\cos\alpha$ biến thiên đều theo thời gian (hoặc tính giá trị trung bình).<br>**KHÔNG:** Biến thiên điều hòa tức thời (phải lấy đạo hàm $e = -\Phi'(t)$). | Bỏ quên số vòng $N$; quên lấy trị tuyệt đối khi đề hỏi "độ lớn". |
| $|e_c| = B v l \sin\theta$<br>$I_c = \dfrac{Bvl}{R}$; $F_{\text{hãm}} = \dfrac{B^2 l^2 v}{R}$; $P = \dfrac{B^2 l^2 v^2}{R}$ | $v$: tốc độ thanh ($\text{m/s}$); $\theta = (\vec{v}, \vec{B})$ (thường $\theta = 90^\circ$); $R$: điện trở mạch kín ($\Omega$) | **ĐƯỢC:** Thanh thẳng dài $l$ chuyển động tịnh tiến trong từ trường đều ($\vec{l} \perp \vec{B}, \vec{l} \perp \vec{v}$).<br>**KHÔNG:** Mạch hở thì có $e_c$ nhưng $I_c = 0, F_{\text{hãm}} = 0$. | Nhầm đơn vị `mT` $\to$ `T` ($10^{-3}$) và `cm` $\to$ `m` ($10^{-2}$) làm kết quả lệch $10^2$–$10^3$ lần. |
| $i = I_0\cos(\omega t + \varphi_i)$<br>$I = \dfrac{I_0}{\sqrt{2}}$; $U = \dfrac{U_0}{\sqrt{2}}$; $T = \dfrac{2\pi}{\omega} = \dfrac{1}{f}$ | $I_0, U_0$: cực đại; $I, U$: hiệu dụng; $\omega$: tần số góc ($\text{rad/s}$); $f$: tần số ($\text{Hz}$); $T$: chu kì ($\text{s}$) | **ĐƯỢC:** Dòng điện xoay chiều hình sin.<br>**KHÔNG:** Dùng $I = I_0/\sqrt{2}$ cho dòng xung vuông hoặc tam giác! | Đọc biên độ $U_0$ trên đồ thị rồi ghi nhầm là điện áp hiệu dụng $U$ (quên chia $\sqrt{2}$). |
| $E_0 = \omega N B S = 2\pi f N B S$<br>$E = \dfrac{E_0}{\sqrt{2}}$; $P = \dfrac{E^2}{R} = \dfrac{E_0^2}{2R}$ | $E_0, E$: suất điện động cực đại / hiệu dụng ($\text{V}$); $P$: công suất tỏa nhiệt ($\text{W}$) | **ĐƯỢC:** Khung quay đều trong từ trường đều hoặc từ thông điều hòa $\Phi = \Phi_0\cos(\omega t)$ qua mạch thuần trở $R$.<br>**KHÔNG:** Quên hệ số $2$ ở mẫu khi thay $E_0$ vào công suất $P$. | Thay $E_0^2/R$ thay vì $E_0^2/(2R)$ $\Rightarrow$ tính sai tần số bếp từ lệch hệ số $\sqrt{2}$! |
| $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2} = \dfrac{I_2}{I_1}$ | Chỉ số `1`: sơ cấp; chỉ số `2`: thứ cấp | **ĐƯỢC:** Máy biến áp **lí tưởng** (hiệu suất $100\%$), điện áp **xoay chiều**.<br>**KHÔNG:** Dùng cho điện áp một chiều $U_{\text{DC}}$ (khi đó $U_2 = 0$!). | Viết ngược tỉ số dòng điện thành $I_1/I_2 = N_1/N_2$ (sai! Tăng áp thì phải **giảm** dòng để bảo toàn công suất $U_1 I_1 = U_2 I_2$). |
| $c = \lambda f = \dfrac{\lambda}{T} \Rightarrow \lambda = \dfrac{c}{f} = \dfrac{2\pi c}{\omega}$ | $c = 3\cdot 10^8\text{ m/s}$; $\lambda$: bước sóng ($\text{m}$); $f$: tần số ($\text{Hz}$) | **ĐƯỢC:** Sóng điện từ truyền trong **chân không** (hoặc không khí gần đúng $n \approx 1$).<br>**KHÔNG:** Trong môi trường chiết suất $n > 1$, tốc độ giảm còn $v = c/n$. | Quên đổi $\text{kHz} = 10^3\text{ Hz}$, $\text{MHz} = 10^6\text{ Hz}$, $\text{GHz} = 10^9\text{ Hz}$; nhầm $\omega$ với $f$ (thiếu $2\pi$). |

### Bảng Chuyển đổi Đơn vị SI Sống còn (Chống lệch bậc $10^k$)

| Đại lượng | Đơn vị hay gài trong đề | Quy đổi chuẩn SI | Bẫy thường gặp |
| :--- | :--- | :--- | :--- |
| Chiều dài $l$ | `mm`, `cm` | $1\text{ cm} = 10^{-2}\text{ m}$; $1\text{ mm} = 10^{-3}\text{ m}$ | Quên đổi khi tính $F = BIl$ hoặc $e_c = Bvl$ |
| Diện tích $S$ | $\text{cm}^2$, $\text{mm}^2$ | $1\text{ cm}^2 = 10^{-4}\text{ m}^2$; $1\text{ mm}^2 = 10^{-6}\text{ m}^2$ | Nhân $10^{-2}$ thay vì $10^{-4}$ (sai 100 lần!) |
| Khối lượng $m$ | `g`, `mg` | $1\text{ g} = 10^{-3}\text{ kg}$; $1\text{ mg} = 10^{-6}\text{ kg}$ | Tính $P = mg$ bằng `g` |
| Cảm ứng từ $B$ | `mT`, $\mu\text{T}$ | $1\text{ mT} = 10^{-3}\text{ T}$; $1\ \mu\text{T} = 10^{-6}\text{ T}$ | Nhầm `mT` với `T` |
| Từ thông $\Phi$ | `mWb`, $\mu\text{Wb}$ | $1\text{ mWb} = 10^{-3}\text{ Wb}$; $1\ \mu\text{Wb} = 10^{-6}\text{ Wb}$ | Nhầm $10^{-3}$ khi tính $e_c$ |
| Thời gian $t, T$ | `ms`, $\mu\text{s}$ | $1\text{ ms} = 10^{-3}\text{ s}$; $1\ \mu\text{s} = 10^{-6}\text{ s}$ | Đọc trục hoành ghi $t\ (\times 10^{-3}\text{ s})$ rồi quên nhân $10^{-3}$ |
| Tần số $f$ / Tốc độ quay | `kHz`, `MHz`, `vòng/phút` | $1\text{ kHz}=10^3\text{ Hz}$; $1\text{ MHz}=10^6\text{ Hz}$; $n\text{ (vòng/s)} = \frac{\text{rpm}}{60}$ | Quên chia 60 khi đề cho tốc độ máy phát theo `vòng/phút` |

---

## PHẦN 4. KỸ NĂNG ĐỌC ĐỒ THỊ 3 BƯỚC & PHÂN TÍCH SAI SỐ THỰC NGHIỆM

### Quy trình 3 bước đọc MỌI đồ thị Chương III
1. **Bước 1 — Soi Trục & Hệ số Nhân (Axis & Scale Audit):** Đọc kỹ tên đại lượng và đơn vị trên **cả 2 trục** (đặc biệt các hệ số bẫy như $t\ (\times 10^{-3}\text{ s})$, $F\ (\times 10^{-2}\text{ N})$, $B\ (\text{mT})$, $\Phi\ (\text{mWb})$).
2. **Bước 2 — Khai thác Độ dốc (`Slope`), Điểm đặc biệt & Chu kì:**
   - **Đồ thị $F(I)$ (Thí nghiệm đo $B$):** Đường thẳng qua gốc tọa độ $F = (NBL)\cdot I \Rightarrow$ **Độ dốc** $k = \frac{\Delta F}{\Delta I} = NBL \implies B = \frac{k}{NL}$.
   - **Đồ thị $B(t)$ hoặc $\Phi(t)$ nhiều đoạn thẳng:**
     - Độ dốc $|\text{slope}| = \left|\frac{\Delta B}{\Delta t}\right|$ tỉ lệ trực tiếp với độ lớn suất điện động cảm ứng $|e_c| = NS\cos\alpha \cdot |\text{slope}|$.
     - **Đoạn nằm ngang** ($\text{slope} = 0$) $\Rightarrow B = \text{const} \Rightarrow e_c = 0, I_c = 0$!
     - Đoạn dốc **lên** ($B$ tăng) và đoạn dốc **xuống** ($B$ giảm) tạo ra dòng cảm ứng có **chiều ngược nhau**!
   - **Đồ thị sóng sin $u(t), i(t), e(t)$:**
     - Đỉnh đồ thị = giá trị **cực đại** $U_0, I_0$ (muốn tìm hiệu dụng phải chia $\sqrt{2}$).
     - Khoảng cách giữa 2 đỉnh liên tiếp = $1T$; giữa 2 điểm cắt trục hoành liên tiếp = $\frac{T}{2}$; từ đỉnh đến điểm cắt kế tiếp = $\frac{T}{4}$.
     - Tìm pha ban đầu $\varphi$ từ giá trị tại $t=0$ và chiều đi lên/xuống của đồ thị ($u(0) = U_0\cos\varphi$: đi lên $\Rightarrow \varphi < 0$, đi xuống $\Rightarrow \varphi > 0$).
3. **Bước 3 — Kiểm tra Giới hạn & Sai số Thực hành:**
   - Giá trị trung bình qua $n$ lần đo: $\overline{B} = \frac{B_1 + B_2 + \dots + B_n}{n}$.
   - Sai số ngẫu nhiên trung bình: $\overline{\Delta B} = \frac{|B_1 - \overline{B}| + \dots + |B_n - \overline{B}|}{n}$.
   - Sai số tuyệt đối phép đo: $\Delta B = \overline{\Delta B} + \Delta B_{\text{dụng cụ}}$ (hoặc quy tắc truyền sai số tỉ đối khi tính từ $B = \frac{F}{NIL}$: $\delta B = \frac{\Delta B}{\overline{B}} = \frac{\Delta F}{\overline{F}} + \frac{\Delta I}{\overline{I}} + \frac{\Delta L}{\overline{L}}$).
   - Viết kết quả chuẩn: $B = \overline{B} \pm \Delta B$ ($\Delta B$ làm tròn tối đa 1–2 chữ số có nghĩa; $\overline{B}$ lấy cùng bậc thập phân với $\Delta B$).

---

## PHẦN 5. PHỤ LỤC TRA CỨU NHANH CHƯƠNG I & II (LIÊN THÔNG HK1 — TỪ NGUỒN `#32`, `#36`)

*(Lưu ý: 3 mã đề thi thử `101–103` khóa 100% Chương III theo xác nhận người dùng; bảng dưới chỉ dùng tra cứu nhanh toàn HK1.)*
- **Chương I — Vật lí nhiệt:** $\Delta U = A + Q$ ($Q>0$ nhận nhiệt, $A>0$ nhận công); $T(\text{K}) = t(^\circ\text{C}) + 273$; $Q = mc\Delta T$; nóng chảy $Q = \lambda m$; hóa hơi $Q = Lm$.
- **Chương II — Khí lí tưởng:** Đẳng nhiệt (Boyle) $p_1V_1 = p_2V_2$; Đẳng áp (Charles) $\frac{V_1}{T_1} = \frac{V_2}{T_2}$; Phương trình trạng thái $\frac{p_1V_1}{T_1} = \frac{p_2V_2}{T_2}$; Clapeyron $pV = nRT = \frac{m}{M}RT$ ($R = 8,31\text{ J/(mol}\cdot\text{K)}$); Áp suất ĐHPT $p = \frac{1}{3}\mu m\overline{v^2} = \frac{2}{3}\mu\overline{E_d}$; Động năng trung bình $\overline{E_d} = \frac{3}{2}kT$ ($k = 1,38\cdot 10^{-23}\text{ J/K}$).
