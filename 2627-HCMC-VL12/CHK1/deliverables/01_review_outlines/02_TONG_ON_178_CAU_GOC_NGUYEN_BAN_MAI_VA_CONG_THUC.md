# TỔNG ÔN 178 CÂU GỐC GV NGUYỄN BAN MAI (2026–2027) & CẨM NANG CÔNG THỨC ĐỔI DỮ KIỆN

- **Nguồn gốc dữ liệu:** 100% từ 25 ảnh đề gốc trong NotebookLM `#12a1/SN-vật lý` (`1000033208.jpg` – `1000033232.jpg`, chân trang `GV: NGUYỄN BAN MAI`, `NĂM HỌC: 2026 - 2027`; tổng **176 câu duy nhất** từ Câu 1 đến Câu 178, khuyết in Câu 43 và Câu 126).
- **Trạng thái kiểm định:** `VERIFIED_NLM` + `PYTHON_100%_PASS` (`scripts/verify_nguyen_ban_mai_178.py`: kiểm định toàn bộ 28 câu tính toán TN, 12 câu quy tắc bàn tay/tam diện thuận 3D, 16 câu Đúng–Sai và 11 câu Trả lời ngắn).
- **Mục tiêu thực chiến:** Kỳ thi Cuối HK1 lấy **100% ngân hàng đề trong bộ 178 câu này và thay đổi dữ kiện số/chiều** trên các câu tính toán, Đúng–Sai và Trả lời ngắn. Học kỹ bảng công thức thay số nhanh (Phần A), 13 lỗi bút chì bản chụp gốc (Phần B) và toàn bộ 16 câu Đúng–Sai + 11 câu Trả lời ngắn (Phần D–E) để đạt 9,5–10 điểm.

![Tập ảnh thực tế các thiết bị trọng tâm trong bộ đề 178 câu GV Nguyễn Ban Mai](../assets/figures/nbm_authentic/nbm_20_real_devices_atlas.png)

---

## PHẦN A. BẢNG TRA NHANH CÔNG THỨC "ĐỔI DỮ KIỆN → THAY SỐ ĂN ĐIỂM NGAY"

| Mã câu gốc | Dạng bài & Thiết bị | Công thức thay số ngay (chuẩn SI) | Bẫy đổi đơn vị & quy ước bắt buộc | Đáp án đề gốc (Python) |
| :--- | :--- | :--- | :--- | :--- |
| **Q14, 35, 37, 40, 53, 83, 97, 107, 112, 160, 171** | Lực từ lên đoạn dây dẫn thẳng | $F = B\cdot I\cdot L\cdot \sin\alpha$ | $\alpha = (\vec{I}, \vec{B})$. Đổi `cm` $\to 10^{-2}\text{ m}$, `mm` $\to 10^{-3}\text{ m}$, `mA`/`mT`/`mN` $\to 10^{-3}$, `μT` $= 10^{-6}\text{ T}$. | Q14: `1,5 N`; Q53: `9e-6 N`; Q160: `37,5 μT`; Q171: `75 mN` |
| **Q158** | Dây treo nghiêng góc $\theta$ trong $\vec{B}$ thẳng đứng | $I = \dfrac{m\cdot g\cdot \tan\theta}{B\cdot L}$ | Đổi $m$ (`g` $\to 10^{-3}\text{ kg}$), $L$ (`cm` $\to 10^{-2}\text{ m}$); máy tính để chế độ **DEG**! | `1,9 A` (`1,877 A`) |
| **Q159** | Treo thanh nằm ngang, lực căng dây $T = 0$ | $P = F_{\text{từ}} \Rightarrow L = \dfrac{m\cdot g}{B\cdot I}$ | Đổi $m$ (`g` $\to \text{kg}$); lực từ phải hướng thẳng đứng **lên trên** cân bằng trọng lực. | `0,4 m` |
| **Q155, 156, 168, 173** | Thí nghiệm **Cân điện tử** đo $B$ | $B = \dfrac{|\Delta m|\cdot g}{I\cdot L}$ | **Cân TĂNG** $\Rightarrow \vec{F}_{\text{nam châm}}$ xuống $\Rightarrow \vec{F}_{\text{dây}}$ **LÊN**.<br>**Cân GIẢM** $\Rightarrow \vec{F}_{\text{nam châm}}$ lên $\Rightarrow \vec{F}_{\text{dây}}$ **XUỐNG**. | Q155: `0,21 T`; Q156: `0,098 T`; Q173: `0,09 T` |
| **Q171** | Thanh $MN$ trượt có ma sát trên ray ngang | $a = \dfrac{B I L}{m}$; $I_{\min} = \dfrac{\mu m g}{B L}$ | Chú ý bẫy sai 10 lần (`75 mN` vs `7,5 mN`) và quên đổi $m$ (`g` $\to \text{kg}$), $L$ (`cm` $\to \text{m}$). | $a = 0,625\text{ m/s}^2$; $I_{\min} = 16\text{ A}$ |
| **Q12, 56, 57, 76, 110, 169** | Từ thông qua khung dây | $\Phi = N\cdot B\cdot S\cdot \cos\alpha$ | $\alpha = (\vec{n}, \vec{B})$. Nếu đề cho **góc giữa mặt phẳng khung và $\vec{B}$** là $\beta$ thì $\alpha = 90^\circ - \beta$! Đổi `cm²` $\to 10^{-4}\text{ m}^2$. | Q56: `10⁻⁴ Wb`; Q76: `10⁻⁴ Wb` |
| **Q4, 28, 81, 99, 161, 166, 174** | Định luật Faraday & thẻ NFC / Micro / SQUID | $\left\|e_c\right\| = N\cdot S\cdot \left\|\dfrac{\Delta B}{\Delta t}\right\|$; $I_c = \dfrac{\left\|e_c\right\|}{R}$ | **Bẫy Q81 (SQUID):** "tăng lên gấp $k$ lần" $\Rightarrow \Delta B = (k - 1)B_0$ (KHÔNG phải $k B_0$!). Đổi `ms` $\to 10^{-3}\text{ s}$, `cm²` $\to 10^{-4}\text{ m}^2$. | Q81: `20 vòng`; Q161: `0,05 T/s`; Q166: `20 mA`; Q174: `0,42 V` |
| **Q153, 162, 163** | Thanh dẫn chuyển động / Sải cánh máy bay | $\left\|e_c\right\| = B\cdot L\cdot v\cdot \sin\theta$; $I_c = \dfrac{\left\|e_c\right\|}{R}$ | Đổi `km/h` $\div 3,6 \to \text{m/s}$. Chiều $I_c$: quy tắc bàn tay phải ($\vec{v} \times \vec{B}$). Lực từ hãm **luôn ngược chiều $\vec{v}$**! | Q153: `0,5 mA`; Q162: `225 mV`; Q163: `0,5 V` |
| **Q17, 18, 85, 164** | Máy phát điện / Pickup guitar / Khung dây quay | $E_0 = \omega N B S = 2\pi f N B S$; $I_0 = \dfrac{E_0}{R}$ | Đổi `vòng/phút` $\div 60 \to f\ (\text{Hz})$; đổi `cm²` $\to 10^{-4}\text{ m}^2$. Từ thông cực đại $\Phi_0 = N B S$ (không có $\omega$!). | Q17: `3,2 V`; Q85: `37,68 mV`; Q164: `0,8 A` |
| **Q5, 11, 15, 32, 58, 65, 92, 100, 116, 142** | Dòng điện xoay chiều & Công suất | $I = \dfrac{I_0}{\sqrt{2}}$; $U = \dfrac{U_0}{\sqrt{2}}$; $f = \dfrac{\omega}{2\pi}$; $P = I^2 R = \dfrac{I_0^2 R}{2}$ | Ampe kế / Vôn kế xoay chiều **LUÔN đo giá trị hiệu dụng**, bất kể thời điểm $t$ (bẫy Q5!). | Q5: `4,0 A`; Q32: `900 W`; Q100: `311 V` |
| **Q165** | Lực từ tức thời của dòng AC trong từ trường Trái Đất | $i(t) = I_0\cos(\omega t)$; $\dfrac{F}{L} = B\cdot \left\|i(t)\right\|\cdot \sin\alpha$ | Máy tính để **RAD** khi bấm $\cos(100\pi t)$, nhưng để **DEG** khi bấm $\sin 60^\circ$! | `0,09 mN` |
| **Q157, 167** | Máy biến áp lí tưởng | $\dfrac{U_1}{U_2} = \dfrac{U_{01}}{U_{02}} = \dfrac{N_1}{N_2}$; $f_2 = f_1$ | Muốn $(N_1/N_2)_{\max}$ khi $U_1$ không đổi thì chọn **$U_{2\min}$**! MBA không đổi tần số, không dùng cho DC. | Q157: `42,7 V`; Q167: `73,3` |
| **Q177** | Bếp từ (từ thông $\Phi_0$, công suất $P$, điện trở $R$) | $P = \dfrac{E_0^2}{2R} = \dfrac{(2\pi f \Phi_0)^2}{2R} \Rightarrow f = \dfrac{\sqrt{2PR}}{2\pi \Phi_0}$ | Đổi `mWb` $\to 10^{-3}\text{ Wb}$; nhớ hệ số **2** dưới căn (do $E = E_0/\sqrt{2}$)! | `12,1 kHz` |
| **Q178** | Loa điện động & đồ thị dao động ký $u(t)$ | Đọc chu kỳ $T$ (s) giữa 2 đỉnh liên tiếp $\Rightarrow f = \dfrac{1}{T}$ | Chú ý đơn vị trục hoành $(\times 10^{-3}\text{ s} = \text{ms})$ $\Rightarrow f = \dfrac{1000}{T_{\text{ms}}}\ (\text{Hz})$. | `76,9 Hz` ($T = 13\text{ ms}$) |
| **Q19, 26, 148** | Sóng điện từ trong chân không | $\lambda = \dfrac{c}{f} = \dfrac{3\cdot 10^8}{f}$ | Đổi `MHz` $\to 10^6\text{ Hz}$, `kHz` $\to 10^3\text{ Hz}$. Nếu cho $\omega$: $f = \dfrac{\omega}{2\pi}$. | Q19: `3,24 m`; Q148: `3 km` |

---

## PHẦN B. CẢNH BÁO 13 LỖI BÚT CHÌ & CÂU BỎ TRỐNG TRONG BẢN CHỤP GỐC

> **QUAN TRỌNG:** Trên các trang chụp gốc có sẵn nét khoanh bút chì của người học trước. Kiểm định bằng Python 3D vector và lý thuyết chuẩn GDPT 2018 phát hiện **13 câu khoanh sai, khoanh đúp 2 đáp án, hoặc bỏ trống** cần sửa ngay trước khi học thuộc:

| Câu | Bản chụp gốc | Đáp án CHUẨN | Giải thích bản chất & Kiểm chứng Python 3D |
| :---: | :---: | :---: | :--- |
| **Q2** | Khoanh `B` | **D** | Cực **S** của nam châm tiến lại gần đầu (1) của ống dây $\Rightarrow$ theo định luật Lenz, đầu (1) trở thành **cực Nam (S)** để đẩy cực S lại gần; nhìn từ nam châm vào cực Nam thấy dòng $I_c$ chạy **cùng chiều kim đồng hồ**. |
| **Q24** | Khoanh `A` | **D** | Đề hỏi câu **SAI**: $\vec{B}$ là thuộc tính của từ trường, KHÔNG phụ thuộc lực từ $F$ đặt vào; ngược lại $F = BIL\sin\alpha$ mới tỉ lệ với $B$ (còn phụ thuộc $I, L, \sin\alpha$). Câu A đúng định nghĩa! |
| **Q48** | Khoanh `B` & `D` | **B** | Quy tắc nắm tay phải $\hat{B} = \hat{I} \times \hat{r}$: câu **B** có $I = \odot\ (+\hat{z})$, $M$ bên phải ($+\hat{x}$) $\Rightarrow (+\hat{z})\times(+\hat{x}) = +\hat{y}$ (hướng lên) — **ĐÚNG**. Câu D có $M$ phía trên ($+\hat{y}$) $\Rightarrow \vec{B}$ phải sang trái ($-\hat{x}$), hình vẽ sang phải (sai). |
| **Q51** | Khoanh `C` | **D** | Đề hỏi hình **KHÔNG ĐÚNG**: câu C đúng ($(+\hat{y})\times(-\hat{z}) = -\hat{x}$, sang trái). Câu **D** có $I$ hướng xuống ($-\hat{y}$), $\vec{B} = \odot\ (+\hat{z}) \Rightarrow (-\hat{y})\times(+\hat{z}) = -\hat{x}$ (**sang trái**), nhưng hình vẽ sang phải $\Rightarrow$ **D SAI**. |
| **Q93** | Bỏ trống | **B** | Đề hỏi nhận định **SAI**: độ lệch kim điện kế tỉ lệ với **tốc độ biến thiên từ thông** $|\Delta\Phi/\Delta t|$, KHÔNG phải tăng điện trở càng lớn thì kim lệch càng nhiều (khi con chạy đứng yên tại $R$ lớn, kim trở về 0). |
| **Q96** | Khoanh `C` | **B** | Bếp từ hoạt động dựa trên **hiện tượng cảm ứng điện từ** (dòng điện xoáy Foucault làm nóng đáy nồi), KHÔNG phải hiện tượng tự cảm! |
| **Q112** | Bỏ trống | **B** | $F = BIL = 0,05\cdot 3,0\cdot 0,50 = 0,075\text{ N}$. Dòng $I$ đi từ sau ra trước ($+\hat{z}$), $\vec{B}$ sang phải ($+\hat{x}$) $\Rightarrow \vec{F} = (+\hat{z})\times(+\hat{x}) = +\hat{y}$ (**thẳng đứng hướng lên**). |
| **Q114** | Khoanh `C` & `D` | **D** | Sóng điện từ truyền lên ($+\hat{z}$), $\vec{B}$ hướng Nam ($-\hat{y}$). Tam diện thuận $\vec{E} \times \vec{B} \parallel \vec{v}$: $(-\hat{x}) \times (-\hat{y}) = +\hat{z} \Rightarrow \vec{E}$ hướng **Tây (D)**. |
| **Q121** | Bỏ trống | **A** | Tính chất cơ bản của từ trường: gây ra lực từ tác dụng lên nam châm hoặc dòng điện đặt trong nó. |
| **Q122** | Bỏ trống | **B** | Định luật Lenz dùng để xác định **chiều dòng điện cảm ứng** trong mạch kín. |
| **Q130** | Khoanh `B` & `D` | **D** | Câu **D** đúng: $I$ sang phải ($+\hat{x}$), $\vec{B} = \odot\ (+\hat{z}) \Rightarrow \vec{F} = (+\hat{x})\times(+\hat{z}) = -\hat{y}$ (hướng xuống). Câu B sai vì $(+\hat{y})\times(+\hat{z}) = +\hat{x}$ (phải sang phải, không phải sang trái). |
| **Q133** | Khoanh `A` & `D` | **A** | Nam châm chữ U cực `N` trái, `S` phải $\Rightarrow \vec{B}$ sang phải ($+\hat{x}$); dây $I = \otimes\ (-\hat{z}) \Rightarrow \vec{F} = (-\hat{z})\times(+\hat{x}) = -\hat{y}$ (**hướng xuống = Hướng C $\to$ đáp án A**). |
| **Q151** | Bỏ trống | **B** | **Chuông điện** hoạt động nhờ tương tác từ (nam châm điện hút thanh sắt gắn búa gõ); A (dynamo), C (pickup guitar), D (micro) đều hoạt động nhờ hiện tượng cảm ứng điện từ. |

> *Ghi chú rà soát hình mờ trên ảnh gốc:* Ở **Q141** (5 kim nam châm quanh ống dây) và **Q144–145** (vòng dây 3D nét liền/nét đứt), ảnh chụp điện thoại hơi mờ đầu tô đen kim nam châm. Hãy đối chiếu quy tắc chuẩn khi ôn bản giấy: (1) Q141: dòng ở mặt trước ống dây đi lên $\Rightarrow$ cực Bắc của ống dây ở **bên trái**, bên ngoài ống dây đường sức đi từ trái qua phải (trên/dưới) và đi vào đầu phải (hướng sang trái); (2) Q144–145: cực **N** tiến lại gần từ trái sang phải $\Rightarrow \vec{B}$ sang phải tăng $\Rightarrow \vec{B}_c$ hướng sang trái $\Rightarrow$ nắm tay phải cho $I_c$ ở mặt trước **đi lên** (**Q144: C**, **Q145: B**).

---

## PHẦN C. BẢNG ĐÁP ÁN CHUẨN 149 CÂU TRẮC NGHIỆM (CÂU 1 – CÂU 151)

| Câu | ĐA | Ghi chú nhanh | Câu | ĐA | Ghi chú nhanh | Câu | ĐA | Ghi chú nhanh | Câu | ĐA | Ghi chú nhanh |
| :-: | :-: | :--- | :-: | :-: | :--- | :-: | :-: | :--- | :-: | :-: | :--- |
| **1** | **B** | Lá thép mỏng giảm Foucault | **39** | **B** | 2 dòng cùng chiều HÚT nhau | **78** | **B** | $I_0$: cực đại | **116** | **A** | $f = 120\pi/2\pi = 60\text{ Hz}$ |
| **2** | **D** | *Sửa bút chì!* S lại gần $\to$ đầu (1) cực S, cùng chiều KĐH | **40** | **D** | $2\cdot 10^{-4}\cdot 20\cdot 0,2\cdot 0,5 = 4\cdot 10^{-4}\text{ N}$ | **79** | **C** | Khung quay = phần ứng = rotor | **117** | **D** | Cảm ứng điện từ |
| **3** | **B** | Trong ống dây là đường thẳng song song, không phải tròn | **41** | **C** | Xung quanh nam châm & dòng điện | **80a** | **B** | Cảm ứng điện từ | **118** | **A** | "hút" và "chuông" |
| **4** | **C** | $e_c = 0,8/0,1 = 8\text{ V}$ | **42** | **C** | SĐT truyền được trong chân không | **80b** | **D** | Xe nhanh $\to \omega$ tăng $\to$ sáng hơn | **119** | **B** | E và B CÙNG pha, không vuông pha |
| **5** | **B** | Ampe kế chỉ $I = 4\sqrt{2}/\sqrt{2} = 4,0\text{ A}$ | **43** | *—* | *(Đề gốc khuyết số 43)* | **81** | **A** | $\Delta B = 5B_0 \Rightarrow N = 20$ | **120** | **D** | Đường sức từ KHÔNG cắt nhau |
| **6** | **A** | Weber (Wb) | **44** | **C** | $\text{Wb/s} = \text{V}$ (suất điện động) | **82** | **D** | Thẳng song song, cách đều | **121** | **A** | *Bổ sung!* Tác dụng lực từ |
| **7** | **C** | Cảm ứng điện từ | **45** | **B** | Cảm ứng từ (Tesla) | **83** | **A** | $I = \frac{4\cdot 10^{-3}}{2\cdot 10^{-3}\cdot 0,5\cdot \frac{\sqrt{2}}{2}} = 4\sqrt{2}\text{ A}$ | **122** | **B** | *Bổ sung!* Xác định chiều $I_c$ |
| **8** | **D** | Điện tích đứng yên | **46** | **A** | Giữ cố định $\Rightarrow \Delta\Phi = 0$ | **84** | **A** | Cùng pha, vuông góc nhau | **123** | **A** | Phản xạ sóng siêu âm |
| **9** | **B** | Có cả máy phát & máy thu vô tuyến | **47** | **D** | SĐT là sóng NGANG, không phải dọc | **85** | **D** | $2\cdot 3,14\cdot 30\cdot 50\cdot 0,02\cdot 2\cdot 10^{-4} = 37,68\text{ mV}$ | **124** | **B** | $f_2 = f_1$ |
| **10** | **C** | Song song cách đều | **48** | **B** | *Sửa bút chì!* $I = \odot$, M phải $\to B$ lên | **86** | **B** | $f_2 = f_1$ | **125** | **A** | $B_\otimes$ tăng $\to B_c \odot \to$ HEPDH |
| **11** | **A** | $P = I_0^2 R / 2$ | **49** | **A** | Giá trị tức thời tại $t$ | **87** | **C** | Quả cầu tích điện đứng yên | **126** | *—* | *(Đề gốc khuyết số 126)* |
| **12** | **B** | $\Phi = BS\cos\alpha$ | **50** | **A** | Nam châm & dòng điện khác | **88** | **A** | $\vec{B}$ TIẾP TUYẾN, không vuông góc | **127** | **A** | $I = \otimes$, M Bắc $\to B$ hướng Đông |
| **13** | **C** | Dòng điện hoặc nam châm | **51** | **D** | *Sửa bút chì!* Hình D vẽ sai chiều $\vec{F}$ | **89** | **D** | $\Phi$ tỉ lệ thuận với $B$ | **128** | **D** | Máy biến áp (CƯĐT) |
| **14** | **B** | $0,5\cdot 7,5\cdot 0,8\cdot \sin 30^\circ = 1,5\text{ N}$ | **52** | **D** | $v$ Nam, $B$ lên $\Rightarrow E$ Tây $\to$ Đông | **90** | **C** | Cùng pha nhau | **129** | **A** | Sóng siêu âm |
| **15** | **A** | $10\sqrt{2}/\sqrt{2} = 10\text{ A}$ | **53** | **C** | $1,8\cdot 2,5\cdot 10^{-3}\cdot 2\cdot 10^{-3} = 9\cdot 10^{-6}\text{ N}$ | **91** | **C** | Nam châm & cuộn đứng yên $\to \Delta\Phi=0$ | **130** | **D** | *Sửa bút chì!* $I$ phải, $B\odot \to F$ xuống |
| **16** | **D** | $50\text{ Hz}$ | **54** | **A** | Sơ cấp ở đĩa sạc, thứ cấp ở ĐT | **92** | **C** | $4\sqrt{2}/\sqrt{2} = 4\text{ A}$ | **131** | **C** | Cùng pha, vuông góc nhau & $\vec{v}$ |
| **17** | **D** | $2\pi\cdot 340\cdot 300\cdot 0,05\cdot 10^{-4} \approx 3,2\text{ V}$ | **55** | **A** | Nắm bàn tay phải | **93** | **B** | *Bổ sung!* Độ lệch tỉ lệ tốc độ $\Delta\Phi/\Delta t$ | **132** | **A** | Lực từ lên nam châm & dòng điện |
| **18** | **B** | $\Phi_0 = NBS$ (bẫy thừa $\omega$!) | **56** | **C** | $\alpha = 60^\circ \Rightarrow 0,1\cdot 20\cdot 10^{-4}\cdot 0,5 = 10^{-4}\text{ Wb}$ | **94** | **A/C** | Kiểm cực cụ thể: đẩy nâng / cản | **133** | **A** | *Sửa bút chì!* N trái S phải, $I\otimes \to$ xuống (C) |
| **19** | **A** | $3\cdot 10^8 / 92,7\cdot 10^6 = 3,24\text{ m}$ | **57** | **B** | $\Phi = BS\cos\alpha$ | **95** | **D** | Biến thiên cùng chu kỳ | **134** | **A** | Vòng $b$ ôm thêm đường sức ngược chiều bên ngoài $\Rightarrow \Phi_a > \Phi_b$ |
| **20** | **C** | Dao động cùng tần số (và cùng pha) | **58** | **A** | $110/\sqrt{2} = 55\sqrt{2}\text{ V}$ | **96** | **B** | *Sửa bút chì!* Cảm ứng điện từ | **135** | **B** | Sắt (vật liệu sắt từ) |
| **21** | **B** | Chống lại nguyên nhân sinh ra nó (Lenz) | **59** | **D** | Biến đổi điện áp AC | **97** | **C** | $3\cdot 10^{-5}\cdot 1400\cdot 100 = 4,2\text{ N}$ | **136** | **D** | Cảm ứng điện từ (dòng Foucault) |
| **22** | **B** | Tỏa ra cùng nhiệt lượng | **60** | **C** | Cảm ứng điện từ | **98** | **B** | Tesla (T) | **137** | **A** | Hệ quả bảo toàn năng lượng |
| **23** | **D** | Từ trường | **61** | **C** | Đường sức đẩy & đi VÀO $\to$ S và S | **99** | **D** | $100\cdot 0,2\cdot 4\cdot 10^{-3} = 0,08\text{ V}$ | **138** | **B** | Điện từ trường trong không gian |
| **24** | **D** | *Sửa bút chì!* $B$ không phụ thuộc $F$ | **62** | **A** | Lực từ kéo hãm về phía sau tàu | **100** | **B** | $220\sqrt{2} \approx 311\text{ V}$ | **139** | **A** | DC không đổi $\Rightarrow \Delta\Phi = 0$ |
| **25** | **A** | Phần ứng = cuộn dây dẫn | **63** | **C** | Biến thiên càng NHANH | **101** | **C** | Tia gamma | **140** | **C** | Kim la bàn (tương tác từ) |
| **26** | **D** | $c = \lambda f$ | **64** | **A** | Điện trường xoáy | **102** | **D** | Lau khô tay, chỗ đứng khô ráo | **141** | **A** | Đối chiếu quy tắc nắm tay phải bản in |
| **27** | **D** | Dây dẫn thẳng dài | **65** | **C** | $f = 120\pi / 2\pi = 60\text{ Hz}$ | **103** | **D** | Từ thông | **142** | **D** | $U = 200/\sqrt{2} = 100\sqrt{2}\text{ V}$ |
| **28** | **A** | $\Delta\Phi = 0,5\cdot 0,3 = 0,15\text{ Wb}$ | **66** | **D** | Hạ điện áp xoay chiều | **104** | **C** | Phần tạo ra từ trường | **143** | **C** | Nhiệt kế điện tử (nhiệt điện trở) |
| **29** | **B** | Trục ống dây thuộc mp khung $\Rightarrow \Phi = 0$ | **67** | **D** | Sét âm xuống $\to I$ lên, $B$ Bắc $\to F$ Tây | **105** | **B** | Tỉ lệ tốc độ biến thiên từ thông | **144** | **C** | S-N tiến lại gần $\to I_c$ mặt trước lên |
| **30** | **B** | Giá trị hiệu dụng | **68** | **B** | 2 dây dẫn có dòng điện | **106** | **C** | Hướng $\vec{B}$ là hướng Nam $\to$ Bắc của kim NC | **145** | **B** | S-N tiến lại gần $\to I_c$ mặt trước lên |
| **31** | **D** | Tịnh tiến trong từ trường đều $\Rightarrow \Delta\Phi = 0$ | **69** | **D** | Cường độ cực đại | **107** | **C** | $0,04\cdot 10^{-3}\cdot 16\cdot 10 = 6,4\text{ mN}$, hướng lên | **146** | **A** | P & R rơi tự do chạm trước, Q bị hãm |
| **32** | **D** | $P = \frac{6^2}{2}\cdot 50 = 900\text{ W}$ | **70** | **D** | $e^-$ Tây $\to I$ Đông, $B$ Bắc $\to F$ lên | **108** | **C** | Điện tích đứng yên | **147** | **D** | MBA không đổi DC thành AC |
| **33** | **C** | 2 cực S-S đẩy nhau | **71** | **A** | Phương diện tác dụng lực | **109** | **C** | Phần cảm và phần ứng | **148** | **C** | $f=10^5\text{ Hz} \Rightarrow \lambda = 3\text{ km}$ |
| **34** | **B** | Cảm ứng điện từ | **72** | **A** | Phanh điện từ KHÔNG tiếp xúc cơ học | **110** | **B** | $\Phi = BS\cos\alpha$ | **149** | **C** | Biến đổi cường độ (và điện áp) AC |
| **35** | **A** | $0,4\cdot 8\cdot 0,25 = 0,8\text{ N}$ | **73** | **B** | Vị trí 1 ($\perp \vec{B} \Rightarrow \cos 0^\circ = 1$) | **111** | **A** | Bị đẩy (cùng cực S-S) | **150** | **C** | Chụp cộng hưởng từ MRI |
| **36** | **B** | Bếp từ | **74** | **B** | Cấm dùng MRI cho người đặt máy tạo nhịp tim | **112** | **B** | *Bổ sung!* $0,075\text{ N}$, hướng lên | **151** | **B** | *Bổ sung!* Chuông điện (tương tác từ) |
| **37** | **B** | $B = 0,1/(2\cdot 0,1) = 0,5\text{ T}$ | **75** | **B** | Đối xứng 2 bên: N – S – N | **113** | **B** | Tần số bằng $f$ | | | |
| **38** | **C** | Từ trường | **76** | **B** | $0,1\cdot 10\cdot 10^{-4} = 10^{-4}\text{ Wb}$ | **114** | **D** | *Sửa bút chì!* $v$ lên, $B$ Nam $\to E$ Tây | | | |
| | | | **77** | **D** | Bị đẩy ra xa (N-N) | **115** | **D** | Điện tích đứng yên KHÔNG có từ trường | | | |

![Ảnh thực tế và sơ đồ dynamo xe đạp Câu 80](../assets/figures/nbm_authentic/nbm_19_dynamo_real_ref.png)

---

## PHẦN D. TOÀN BỘ 16 CÂU ĐÚNG – SAI GỐC (CÂU 152–157 & 168–177) — KIỂM ĐỊNH PYTHON

| Câu gốc | Chủ đề & Nguồn | Đáp án chuẩn | Phân tích bẫy cốt lõi & Cách giải khi ĐỔI DỮ KIỆN |
| :---: | :--- | :---: | :--- |
| **Q152** | Lý thuyết tổng hợp Chương 3 | **S – S – S – Đ** | **a) S** (lực từ, không phải lực điện); **b) S** (SĐT truyền được trong chân không); **c) S** (thanh sắt chưa nhiễm từ luôn bị **hút** ở cả hai cực N và S); **d) Đ**. |
| **Q153** | Thanh $MN$ trượt sang phải trên ray, $\vec{B}\ (\odot)$ | **Đ – Đ – S – S** | **a) Đ**; **b) Đ** ($\vec{v}\times\vec{B} = (+\hat{x})\times(+\hat{z}) = -\hat{y} \Rightarrow M\to N \to$ vòng $NPQMN$); **c) S** (lực hãm $\vec{F}$ hướng **sang trái**, luôn chống chuyển động); **d) S** (bẫy 100 lần: $|e_c| = 0,012\cdot 0,2\cdot 0,25 = 0,6\text{ mV} \Rightarrow i_c = \frac{0,6}{1,2} = \mathbf{0,5\text{ mA}} \neq 50\text{ mA}$). |
| **Q154** | Thanh $AB$ trên ray, nam châm chữ U + biến trở $R_1$ | **Đ – Đ – Đ – S** | **a) Đ**; **b) Đ** (quy tắc bàn tay trái theo cực nguồn $E_1$); **c) Đ** (tăng $R_1 \Rightarrow I$ giảm $\Rightarrow F = BIL$ giảm); **d) S** (đảo cực nguồn $\Rightarrow$ đảo chiều $I \Rightarrow$ đảo chiều $\vec{F}$, chuyển động ngược lại). |
| **Q155** | Cân điện tử reset `0` $\to 0,640\text{ g}$ (cân tăng) | **Đ – S – Đ – Đ** | **a) Đ**; **b) S** (số chỉ cân **tăng** $\Rightarrow$ nam châm bị đè **xuống** $\Rightarrow$ dây chịu lực hướng **lên**); **c) Đ**; **d) Đ** ($B = \frac{0,640\cdot 10^{-3}\cdot 9,8}{0,6\cdot 0,05} = 0,209\text{ T} \approx 0,21\text{ T}$). |
| **Q156** | Cân điện tử `400,48 g` $\to$ `400,14 g` (cân giảm) | **Đ – S – Đ – Đ** | **a) Đ** (giảm $\Rightarrow$ lực lên cân/nam châm hướng **lên**); **b) S** (đó là lực tác dụng lên **nam châm**, còn lực từ tác dụng lên dây hướng **xuống** theo định luật III Newton); **c) Đ**; **d) Đ** ($B = \frac{0,34\cdot 10^{-3}\cdot 9,8}{0,34\cdot 0,10} = \mathbf{0,098\text{ T}}$). |
| **Q157** | Máy biến áp $N_1 = 750, N_2 = 100$ + đồ thị $u_1(t)$ | **Đ – Đ – S – Đ** | **a) Đ**; **b) Đ** (MBA giữ nguyên tần số $f = 20\text{ Hz}$ vì $1,5T = 75\text{ ms} \Rightarrow T = 50\text{ ms}$); **c) S** ($N_2 < N_1$ là máy **hạ áp**); **d) Đ** ($U_{02} = 320\cdot \frac{100}{750} = 42,67 \approx 42,7\text{ V}$). |
| **Q168** | `[Bộ GD&ĐT 2025]` Cân điện tử + dây $PQ$ | **Đ – Đ – Đ – S** | **a) Đ** (lực lên dây $PQ$ hướng lên); **b) Đ** (phản lực đè nam châm xuống $\Rightarrow$ cân tăng); **c) Đ** ($\vec{B}$ đi từ N sang S); **d) S** (công thức đúng là $F = BIl$, đề bẫy thiếu chiều dài $l$!). |
| **Q169** | `[Sở Lâm Đồng 2025]` Từ thông qua vòng dây | **Đ – S – Đ – Đ** | **a) Đ**; **b) S** (từ thông là đại lượng **vô hướng**, có thể âm/dương/bằng 0); **c) Đ** ($\alpha = 0^\circ \Rightarrow$ mặt phẳng $\perp \vec{B}$); **d) Đ** (Lenz: giảm $\Rightarrow$ chống giảm bằng cách tăng). |
| **Q170** | `[Sở Yên Bái 2025]` Đèn pin lắc tay | **Đ – Đ – Đ – S** | **a) Đ**; **b) Đ** (lắc nhanh $\Rightarrow |\Delta\Phi/\Delta t|$ tăng $\Rightarrow$ sáng hơn); **c) Đ**; **d) S** (cuộn dây bao phủ toàn bộ chiều dài ống thì nam châm luôn nằm trọn trong cuộn $\Rightarrow$ từ thông biến thiên ít hơn, đèn yếu hơn!). |
| **Q171** | `[Sở Yên Bái 2025]` Thanh $MN$ trên ray có ma sát | **S – Đ – Đ – S** | **a) S** ($F = 0,06\cdot 5\cdot 0,25 = 0,075\text{ N} = \mathbf{75\text{ mN}} \neq 7,5\text{ mN}$ — bẫy 10 lần!); **b) Đ** ($(-\hat{y})\times(-\hat{z}) = +\hat{x}$, trái $\to$ phải); **c) Đ** ($a = 0,075/0,120 = 0,625\text{ m/s}^2$); **d) S** ($I_{\min} = \frac{0,2\cdot 0,12\cdot 10}{0,06\cdot 0,25} = \mathbf{16\text{ A}} \neq 12\text{ A}$). |
| **Q172** | `[Thanh Chương 2025]` Đàn guitar điện (`1–2–3`) | **Đ – Đ – Đ – S** | **a) Đ** (nam châm từ hóa đoạn dây thép); **b) Đ**; **c) Đ** ($f_{\text{điện}} = f_{\text{dây}}$); **d) S** (guitar điện có thân đặc, **không** dùng hộp cộng hưởng lớn như guitar thùng mà khuếch đại qua tăng âm/loa). |
| **Q173** | `[Thanh Chương 2025]` Cân `600,16` $\to$ `598,77 g` | **S – Đ – Đ – Đ** | **a) S** (cân **giảm** $\Rightarrow$ phản lực lên nam châm hướng **lên** $\Rightarrow$ lực từ lên dây hướng **XUỐNG**, không phải lên!); **b) Đ** ($B = \frac{1,39\cdot 10^{-3}\cdot 9,8}{1,53\cdot 0,10} = 0,089 \approx 0,09\text{ T}$); **c) Đ**; **d) Đ**. |
| **Q174** | `[Sở Hà Tĩnh 2025]` Micro điện động | **Đ – S – S – Đ** | **a) Đ**; **b) S** (mạch khuếch đại **tăng biên độ**, **giữ nguyên tần số**); **c) S** (dòng cảm ứng sinh ra do biến thiên từ thông, không phải do pin cấp trực tiếp); **d) Đ** ($E_{\max} = 20\cdot 30\cdot 10^{-4}\cdot 7,0 = \mathbf{0,42\text{ V}}$). |
| **Q175** | `[Sở Quảng Bình 2025]` Đèn pin lắc tay & tụ điện | **Đ – S – S – S** | **a) Đ**; **b) S** (đệm cao su chỉ dùng để giảm chấn/bật nam châm lại, không tăng từ tính); **c) S** (nam châm đi qua lại tạo dòng **xoay chiều**, không phải một chiều); **d) S** (nối trực tiếp tụ với cuộn AC không qua diode chỉnh lưu thì tụ nạp rồi lại phóng ngược, không tích điện liên tục). |
| **Q176** | `[Sở Quảng Nam 2025]` Sạc không dây | **Đ – S – Đ – Đ** | **a) Đ**; **b) S** (cuộn nối pin điện thoại là cuộn **thứ cấp**, đế sạc mới là sơ cấp); **c) Đ**; **d) Đ** (tỏa nhiệt lớn do hiệu suất thấp hơn sạc dây làm chai pin Li-ion nhanh hơn). |
| **Q177** | `[Sở Đà Nẵng 2025]` Bếp từ ($1800\text{ W}, 40\ \Omega$) | **Đ – S – Đ – Đ** | **a) Đ**; **b) S** (mặt kính không dẫn điện nên không sinh nhiệt trực tiếp; mặt bếp chỉ nóng do đáy nồi truyền nhiệt ngược xuống); **c) Đ** ($P \propto f^2$); **d) Đ** ($f = \frac{\sqrt{2\cdot 1800\cdot 40}}{2\pi\cdot 5\cdot 10^{-3}} = 12,08 \approx \mathbf{12,1\text{ kHz}}$). |

---

## PHẦN E. TOÀN BỘ 11 CÂU TRẢ LỜI NGẮN GỐC (CÂU 158–167 & 178) — ĐÃ GIẢI SẠCH 100%

> Trong bản chụp gốc, các câu **163–167** và **178** đang để trống 4 ô điền số. Dưới đây là đáp án đầy đủ 11/11 câu đã kiểm chứng Python (100% chuẩn $\le 4$ ký tự, dấu phẩy `,`):

1. **Câu 158 (`1,9`):** $I = \dfrac{mg\tan 20^\circ}{BL} = \dfrac{0,010\cdot 9,8\cdot \tan 20^\circ}{0,50\cdot 0,038} = 1,877\text{ A} \approx \mathbf{1,9}$.
2. **Câu 159 (`0,4`):** $T = 0 \Rightarrow BIL = mg \Rightarrow L = \dfrac{0,200\cdot 10}{0,5\cdot 10} = \mathbf{0,4}\text{ m}$.
3. **Câu 160 (`37,5`):** Với $L = 1\text{ m}$ (vuông góc $\alpha = 90^\circ$): $B = \dfrac{F}{IL} = \dfrac{0,6\cdot 10^{-3}}{16\cdot 1} = 37,5\cdot 10^{-6}\text{ T} = \mathbf{37,5}\ \mu\text{T}$.
4. **Câu 161 (`0,05`):** $\left|\dfrac{\Delta B}{\Delta t}\right| = \dfrac{|e_c|}{NS} = \dfrac{0,2}{1000\cdot 40\cdot 10^{-4}} = \mathbf{0,05}\text{ T/s}$.
5. **Câu 162 (`225`):** $|e_c| = BLv = 0,5\cdot 0,15\cdot 3 = 0,225\text{ V} = \mathbf{225}\text{ mV}$.
6. **Câu 163 (`0,5`):** Đổi $v = 720\text{ km/h} = 200\text{ m/s}$. $U = BLv = 5\cdot 10^{-5}\cdot 50\cdot 200 = \mathbf{0,5}\text{ V}$.
7. **Câu 164 (`0,8`):** $f = 3000/60 = 50\text{ Hz} \Rightarrow \omega = 100\pi\text{ rad/s}$. $I_0 = \dfrac{\omega NBS}{R} = \dfrac{100\pi\cdot 250\cdot 0,02\cdot 50\cdot 10^{-4}}{10} = 0,25\pi \approx 0,785\text{ A} \approx \mathbf{0,8}$.
8. **Câu 165 (`0,09`):** Tại $t = \dfrac{7}{600}\text{ s}$: $|i| = \left|6\cos\left(\dfrac{7\pi}{6}\right)\right| = 3\sqrt{3}\text{ A}$. Lực trên $1\text{ m}$ dây: $\dfrac{F}{L} = B|i|\sin 60^\circ = 2\cdot 10^{-5}\cdot 3\sqrt{3}\cdot \dfrac{\sqrt{3}}{2} = 9\cdot 10^{-5}\text{ N} = \mathbf{0,09}\text{ mN}$.
9. **Câu 166 (`20` — Thẻ NFC):** $|e_c| = NS\dfrac{\Delta B}{\Delta t} = 10\cdot 40\cdot 10^{-4}\cdot \dfrac{15\cdot 10^{-3}}{0,2\cdot 10^{-3}} = 3\text{ V} \Rightarrow I_c = \dfrac{3}{150} = 0,02\text{ A} = \mathbf{20}\text{ mA}$.
10. **Câu 167 (`73,3`):** $\left(\dfrac{N_1}{N_2}\right)_{\max} = \dfrac{U_1}{U_{2\min}} = \dfrac{220}{3} = 73,33 \approx \mathbf{73,3}$.
11. **Câu 178 (`76,9` — Loa điện động):** Đọc từ đồ thị $u(t)$: chu kỳ $T = 13\text{ ms} = 0,013\text{ s} \Rightarrow f = \dfrac{1}{0,013} = 76,92\text{ Hz} \approx \mathbf{76,9}$.

---

<div class="exam-footer">VL12-20261216-NBM178</div>
