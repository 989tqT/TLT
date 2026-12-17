# CẨM NANG MASTER ÔN THI CUỐI HỌC KỲ I — VẬT LÍ 12 (2026–2027)
## CHƯƠNG III: TỪ TRƯỜNG & CẢM ỨNG ĐIỆN TỪ — CHUẨN SỞ GD&ĐT TP.HCM

> **Biên soạn & Kiểm chứng:** Hệ thống Khảo thí & Mô phỏng Vật lý `2627-HCMC-VL12/CHK1/`  
> **Nguồn chuẩn hóa:** 36/36 nguồn `#12a1/SN-vật lý` (`VERIFIED_NLM`) + 21 nguồn đề 2025–2026 (`CORROBORATED`)  
> **Kiểm định kỹ thuật:** 100% lời giải, vector 3D và đồ thị 300 DPI đã xác thực bằng Python (`PASS`)

---

## PHẦN 1. LÝ THUYẾT BẢN CHẤT CỐT LÕI & BỘ 5 QUY TẮC HÌNH HỌC 3D

### 1.1. Bản đồ 5 Chuyên đề Cốt lõi (Ma trận 40 lệnh hỏi — 50 phút)
1. **C3.1 — Từ trường & Đường sức từ (15,0%):** Tồn tại quanh nam châm và **điện tích chuyển động (dòng điện)** (*điện tích đứng yên không gây từ trường*). Hai dòng song song **cùng chiều HÚT, ngược chiều ĐẨY**. Đường sức từ là đường cong kín, không cắt nhau; **ngoài** nam châm đi `N → S`, **trong** nam châm/ống dây đi `S → N`.
2. **C3.2 — Lực từ, Cảm ứng từ $B$ & Cân dòng điện (22,5%):** $F = BIl\sin\alpha$ ($\alpha = (\vec{I}, \vec{B})$). Trong cân dòng điện $N$ vòng cạnh $L$: $F = NBIL = \Delta m \cdot g$. Luôn kiểm tra **Định luật III Newton**: lực lên dây hướng lên $\Rightarrow$ phản lực lên nam châm hướng xuống $\Rightarrow$ số chỉ cân **tăng** (và ngược lại!).
3. **C3.3 — Từ thông, Cảm ứng điện từ (Lenz – Faraday) & Thanh dẫn MN (30,0%):** $\Phi = NBS\cos\alpha$ ($\alpha = (\vec{n}, \vec{B})$; nếu cho góc $\beta$ hợp với mặt phẳng khung $\Rightarrow \alpha = 90^\circ - \beta$). $|e_c| = N\left|\dfrac{\Delta\Phi}{\Delta t}\right|$. Thanh dẫn trượt: $|e_c| = Bvl\sin\theta$, $I_c = \dfrac{Bvl}{R}$, lực hãm $F_{\text{hãm}} = \dfrac{B^2 l^2 v}{R}$ luôn ngược chiều $\vec{v}$, công suất $P = F_{\text{hãm}}v = I_c^2 R$. Dòng Foucault: giảm bằng lá thép ghép cách điện trong máy biến áp; ứng dụng hữu ích trong bếp từ, phanh điện từ.
4. **C3.4 — Dòng điện Xoay chiều, Máy phát & Máy biến áp (17,5%):** $e(t)$ **trễ pha $\pi/2$** so với $\Phi(t)$; $E_0 = 2\pi f N B S$; $I = I_0/\sqrt{2}$, $U = U_0/\sqrt{2}$; $P = I^2 R = U^2/R = U_0^2/(2R)$. Máy phát $f = np = \dfrac{n_{\text{rpm}}\cdot p}{60}$. Máy biến áp lí tưởng (chỉ dùng AC, không đổi $f$): $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2} = \dfrac{I_2}{I_1}$; hao phí truyền tải $\Delta P = \dfrac{P^2 R_{\text{dây}}}{U^2}$.
5. **C3.5 — Điện từ trường, Sóng điện từ & Ứng dụng thực tế (15,0%):** Sóng **ngang**, truyền trong chân không với $c = 3\cdot 10^8\text{ m/s}$, $\lambda = c/f$. Ba vectơ $(\vec{E}, \vec{B}, \vec{v})$ đôi một vuông góc lập thành **tam diện thuận**, $\vec{E}$ và $\vec{B}$ luôn **cùng pha**.

### 1.2. Hệ thống 5 Quy tắc Bàn tay & Tam diện thuận (Minh họa Chuẩn 300 DPI)

![Bộ 4 quy tắc bàn tay chuẩn](../assets/figures/fig01_hand_rules_master_4in1.png)

![Sóng điện từ và quy tắc tam diện thuận 3D](../assets/figures/fig02_tam_dien_thuan_emw_3d.png)

![Định luật Lenz 4 trường hợp chuẩn xác](../assets/figures/fig03_lenz_4cases_magnet_loop.png)

| Quy tắc | Mục tiêu | Thao tác tay chuẩn | Kiểm chứng tích có hướng 3D |
| :--- | :--- | :--- | :--- |
| **Nắm tay phải (Dây thẳng)** | Chiều $\vec{B}$ quanh dây | Ngón cái tay phải theo $\vec{I}$ $\Rightarrow$ 4 ngón khum theo $\vec{B}$ ($\otimes$: cùng chiều KĐH; $\odot$: ngược chiều KĐH) | $\vec{B} \parallel \vec{I} \times \vec{r}$ |
| **Nắm tay phải (Ống dây)** | Cực `N–S` & $\vec{B}$ trong lòng | 4 ngón khum theo dòng $I$ ở mặt trước $\Rightarrow$ ngón cái chỉ cực Bắc `N` | $\vec{B}_{\text{trong}}$: `S → N` |
| **Bàn tay TRÁI (Fleming)** | Chiều lực từ $\vec{F}$ & $\vec{F}_L$ | $\vec{B}$ đâm lòng tay trái, 4 ngón theo $\vec{I}$ (hoặc $\vec{v}$ của $q>0$) $\Rightarrow$ ngón cái chỉ $\vec{F}$ *(đảo chiều nếu $q<0$!)* | $\vec{F} = I\vec{L}\times\vec{B}$; $\vec{F}_L = q(\vec{v}\times\vec{B})$ |
| **Bàn tay PHẢI (Thanh trượt)** | Chiều $I_c$ trong thanh `MN` | $\vec{B}$ đâm lòng tay phải, ngón cái theo $\vec{v}$ $\Rightarrow$ 4 ngón chỉ $I_c$ (từ cực $-$ sang cực $+$ bên trong thanh) | $\vec{E}_m = \vec{v}\times\vec{B}$ |
| **Tam diện thuận $(\vec{E}, \vec{B}, \vec{v})$** | Chiều truyền sóng điện từ | 4 ngón tay phải duỗi theo $\vec{E}$, khum $90^\circ$ sang $\vec{B}$ $\Rightarrow$ ngón cái chỉ $\vec{v}$ | $\vec{E}\times\vec{B} \parallel \vec{v}$ ($\det > 0$) |

---

## PHẦN 2. KHO CÔNG THỨC THỰC DỤNG, MIỀN ÁP DỤNG & QUY ĐỔI ĐƠN VỊ SI

| Công thức giải nhanh | Đại lượng & Đơn vị SI | Điều kiện áp dụng bắt buộc | Bẫy sai kinh điển |
| :--- | :--- | :--- | :--- |
| $F = BIl\sin\alpha$ | $F$ (N), $B$ (T), $I$ (A), $l$ (m) | Dây thẳng trong từ trường đều | Quên đổi `cm -> m`; dùng sai chiều dài phần nằm ngoài khe từ |
| $B = \dfrac{\Delta m \cdot g}{N I L}$ | $\Delta m = |m-m_0|$ (kg), $N$ vòng | Cân dòng điện, cạnh $L \perp \vec{B}$ | Quên $N$ hoặc quên đổi `g -> kg` |
| $\tan\theta = \dfrac{BIl}{mg}$ | $\theta$: góc lệch dây treo | $\vec{B}$ **thẳng đứng** ($\vec{F}_{\text{từ}}$ ngang $\perp \vec{P}$) | Dùng khi $\vec{B}$ nằm ngang (sai! Phải dùng $2T = mg \mp BIl$) |
| $\Phi = NBS\cos\alpha$ | $\Phi$ (Wb), $S$ ($\text{m}^2$) | $\alpha = (\vec{n}, \vec{B})$ | Nhầm với góc hợp với mặt phẳng khung $\beta = 90^\circ - \alpha$; đổi $\text{cm}^2$ nhân $10^{-2}$ thay vì $10^{-4}$ |
| $|e_c| = N\left|\dfrac{\Delta\Phi}{\Delta t}\right|$ | $e_c$ (V), $\Delta t$ (s) | Biến thiên đều hoặc tính trung bình | Quên $N$; không phát hiện đoạn đồ thị nằm ngang ($e_c = 0$) |
| $e_c = Bvl\sin\theta$; $F_{\text{hãm}} = \dfrac{B^2 l^2 v}{R}$ | $v$ (m/s), $R$ ($\Omega$) | Thanh thẳng trượt trong từ trường đều kín mạch | Mạch hở vẫn có $e_c$ nhưng $I_c = 0, F_{\text{hãm}} = 0$ |
| $I = \dfrac{I_0}{\sqrt{2}}$; $P = \dfrac{E_0^2}{2R} = \dfrac{(2\pi f\Phi_0)^2}{2R}$ | $f$ (Hz), $P$ (W) | Dòng xoay chiều hình sin thuần trở | Thiếu hệ số `2` ở mẫu khi tính bếp từ bằng $\Phi_0, E_0$ |
| $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2} = \dfrac{I_2}{I_1}$ | Sơ cấp (1), Thứ cấp (2) | Máy biến áp lí tưởng, **điện áp AC** | Viết ngược tỉ số $I_1/I_2$; dùng cho điện áp 1 chiều ($U_2 = 0$!) |
| $\lambda = \dfrac{c}{f} = \dfrac{2\pi c}{\omega}$ | $c = 3\cdot 10^8\text{ m/s}$, $\lambda$ (m) | Chân không / không khí | Nhầm $\omega$ với $f$ (quên chia $2\pi$); nhầm MHz ($10^6$) vs kHz ($10^3$) |

### Bảng Quy đổi Đơn vị SI Sống còn
- $1\text{ cm} = 10^{-2}\text{ m}$ | $1\text{ cm}^2 = 10^{-4}\text{ m}^2$ | $1\text{ mm}^2 = 10^{-6}\text{ m}^2$
- $1\text{ g} = 10^{-3}\text{ kg}$ | $1\text{ mT} = 10^{-3}\text{ T}$ | $1\ \mu\text{T} = 10^{-6}\text{ T}$
- $1\text{ ms} = 10^{-3}\text{ s}$ | $1\ \mu\text{s} = 10^{-6}\text{ s}$ | $1\text{ vòng/phút} = \dfrac{1}{60}\text{ vòng/s}$

---

## PHẦN 3. KỸ NĂNG ĐỌC ĐỒ THỊ, THÍ NGHIỆM THỰC HÀNH & 4 THIẾT BỊ THỰC TẾ

### 3.1. Thí nghiệm Cân dòng điện, Đồ thị $F(I)$ & Xử lý Sai số

![Sơ đồ thí nghiệm cân dòng điện và đồ thị thực nghiệm F(I)](../assets/figures/fig04_lab_current_balance_FI_graph.png)

- **Quy trình đọc 3 bước:** (1) Kiểm tra đơn vị và hệ số nhân trên 2 trục; (2) Tính độ dốc $k = \dfrac{\Delta F}{\Delta I} = NBL \implies B = \dfrac{k}{NL}$; (3) Tính sai số phép đo $B = \overline{B} \pm \Delta B$ với $\overline{B} = \dfrac{1}{n}\sum B_i$ và $\Delta B = \overline{\Delta B} + \Delta B_{\text{dụng cụ}}$.
- **Đồ thị $B(t)$ nhiều giai đoạn:** Độ lớn $|e_c|$ tỉ lệ độ dốc $|\Delta B/\Delta t|$; đoạn nằm ngang có $e_c = 0$; đoạn dốc lên và dốc xuống cho dòng cảm ứng ngược chiều nhau.
- **Đồ thị sóng sin $u(t), i(t)$:** Đỉnh là giá trị **cực đại** ($U_0, I_0$); khoảng cách 2 đỉnh liên tiếp = $1T$; tìm $f = 1/T$ và $U = U_0/\sqrt{2}$.

### 3.2. Giải phẫu 4 Ứng dụng Thực tế Trọng tâm Đề Sở TP.HCM 2025–2027

![4 ứng dụng thực tế cốt lõi Chương III](../assets/figures/fig05_real_devices_4in1.png)

---

## PHẦN 4. KHO BÀI TẬP MẪU & LỜI GIẢI BẢN CHẤT TỪNG BƯỚC (PYTHON VERIFIED)

### Mẫu 1 — Thí nghiệm Cân dòng điện & Định luật III Newton (Chuẩn Bộ GD&ĐT 2025)
- **Đề bài:** Nam châm chữ U (`N` trái, `S` phải $\Rightarrow \vec{B}$ hướng sang phải $+\hat{x}$) đặt trên cân điện tử chỉ $m_0 = 500,00\text{ g}$. Đoạn dây `PQ` cố định dài $l = 10\text{ cm}$ mang dòng $I = 2,5\text{ A}$ đi vào mặt phẳng ($\otimes$, $-\hat{z}$). Cân đổi thành $496,43\text{ g}$ ($g = 9,8\text{ m/s}^2$).
- **Giải từng bước:**
  1. Bàn tay trái cho dây `PQ`: $\vec{F}_{\text{dây}} = I\vec{L}\times\vec{B} = (-\hat{z})\times(+\hat{x}) = -\hat{y}$ (hướng **xuống dưới**).
  2. Định luật III Newton cho nam châm: $\vec{F}'_{\text{nam châm}} = -\vec{F}_{\text{dây}} = +\hat{y}$ (hướng **lên trên**) $\Rightarrow$ nhấc nhẹ nam châm làm số chỉ cân **giảm** $\Delta m = 500,00 - 496,43 = 3,57\text{ g} = 3,57\cdot 10^{-3}\text{ kg}$.
  3. Tính $B$: $F = \Delta m\cdot g \approx 0,035\text{ N} \Rightarrow B = \dfrac{F}{Il} = \dfrac{0,035}{2,5\times 0,10} = 0,14\text{ T}$.

### Mẫu 2 — Thanh dẫn `MN` trượt trên ray (Kết hợp Bàn tay phải + Bàn tay trái + Bảo toàn Năng lượng)
- **Đề bài:** Thanh `MN` dài $l = 25\text{ cm}$ trượt đều sang phải ($v = 0,8\text{ m/s}$) trong từ trường $\vec{B} = 0,20\text{ T}\ (\otimes)$, mạch kín $R = 0,5\ \Omega$.
- **Giải từng bước:**
  1. Bàn tay phải ($\vec{v}\times\vec{B} = (+\hat{x})\times(-\hat{z}) = +\hat{y}$): $I_c$ chạy từ `N` lên `M` (ngược chiều kim đồng hồ).
  2. $e_c = Bvl = 0,20\times 0,8\times 0,25 = 0,04\text{ V} = 40\text{ mV} \Rightarrow I_c = \dfrac{0,04}{0,5} = 0,08\text{ A} = 80\text{ mA}$.
  3. Lực hãm (bàn tay trái: $(+\hat{y})\times(-\hat{z}) = -\hat{x}$, hướng sang trái): $F_{\text{hãm}} = B I_c l = 4\text{ mN}$.
  4. Kiểm chứng bảo toàn năng lượng: $P_{\text{cơ}} = F_{\text{hãm}} v = 0,004\times 0,8 = 3,2\text{ mW} = I_c^2 R = 0,08^2\times 0,5 = 3,2\text{ mW}$ (**KHỚP 100%**).

### Mẫu 3 — Bếp từ tần số cao (Chuẩn Sở GD&ĐT Đà Nẵng 2025)
- **Đề bài:** Bếp từ công suất $P = 1600\text{ W}$, đáy nồi $R = 32\ \Omega$, từ thông $\Phi = 4\cdot 10^{-3}\cos(2\pi f t)\text{ Wb}$. Tìm $f$ (`kHz`, làm tròn hàng phần mười).
- **Giải từng bước:**
  1. $E_0 = \omega\Phi_0 = 2\pi f\Phi_0 \Rightarrow E = \dfrac{E_0}{\sqrt{2}}$.
  2. $P = \dfrac{E^2}{R} = \dfrac{E_0^2}{2R} \Rightarrow E_0 = \sqrt{2PR} = \sqrt{2\times 1600\times 32} = 320\text{ V}$.
  3. $f = \dfrac{E_0}{2\pi\Phi_0} = \dfrac{320}{2\pi\times 4\cdot 10^{-3}} \approx 12732,4\text{ Hz} \approx 12,7\text{ kHz}$ $\Rightarrow$ Tô Phần III: **`12,7`** (đúng 4 ký tự).

### Mẫu 4 — Bài tập Phản xạ 6 Hình 3D (Tự kiểm tra tốc độ 90 giây)

![Bài tập luyện phản xạ 6 tình huống 3D](../assets/figures/fig12_drill_3d_vector_practice.png)

*(Đáp án nhanh: H1: $\vec{F}$ sang Phải | H2: $\vec{F}_L$ xuống Dưới vì $q<0$ | H3: Đẩy nhau | H4: $I_c$ từ `M → N` | H5: $\vec{B}$ đi ra $\odot$ | H6: Phải `N`, Trái `S`.)*

---

## PHẦN 5. CHECKLIST 15 PHÚT CUỐI GIỜ PHÒNG THI (CHỐNG MẤT ĐIỂM OAN)

1. **[ ] Rà Quy tắc Bàn tay (3 phút):** Nhẩm lại câu thần chú *"Lực = Tay TRÁI; Cảm ứng / Đường sức / Tam diện = Tay PHẢI"*. Kiểm tra lại các câu có hạt điện tích âm ($e^-$ phải đảo chiều!) và câu cân điện tử (phản lực lên nam châm ngược chiều lực lên dây!).
2. **[ ] Rà Góc & Đơn vị SI (4 phút):** Soi lại từng câu có `cm` ($10^{-2}$), `cm²` ($10^{-4}$), `g` ($10^{-3}$), `mT` ($10^{-3}$), `ms` ($10^{-3}$), `vòng/phút` ($\div 60$). Kiểm tra câu từ thông xem đề cho góc hợp với **pháp tuyến $\vec{n}$** hay **mặt phẳng khung dây**!
3. **[ ] Rà Giá trị Hiệu dụng vs Cực đại (3 phút):** Đồ thị $u(t), i(t)$ luôn hiển thị **cực đại** ($U_0, I_0$); công suất tỏa nhiệt dùng cực đại bắt buộc có số **2** ở mẫu ($U_0^2/(2R)$).
4. **[ ] Rà Định dạng Tô Phần III — 4 Ký tự (5 phút):**
   - Đếm đúng $\le 4$ ký tự mỗi câu (tính cả dấu `,` và dấu `-`).
   - Đối chiếu đúng **đơn vị câu hỏi đòi hỏi** (`mT` vs `T`, `mN` vs `N`, `kHz` vs `Hz`) và **hàng làm tròn** (hàng đơn vị / hàng phần mười / hàng phần trăm).
   - Loại ngay mọi nghiệm phi vật lý (độ lớn âm, $\eta > 100\%$, $v > 3\cdot 10^8\text{ m/s}$).


---

## PHỤ LỤC CẬP NHẬT TRỌNG TÂM (2026-12-16): 178 CÂU GỐC GV NGUYỄN BAN MAI & 5 ĐỀ BIẾN THỂ ĐỔI DỮ KIỆN (201 – 205)

> **CẬP NHẬT CẤU TRÚC THI THỰC TẾ:** Đề thi Cuối HK1 không thi theo đề ngoài của Sở mà lấy **100% từ ngân hàng 178 câu gốc của GV Nguyễn Ban Mai trong NotebookLM `#12a1/SN-vật lý`** (`1000033208.jpg`–`1000033232.jpg`) và **thay đổi dữ kiện số/chiều** trên các câu tính toán, Đúng–Sai và Trả lời ngắn.

![Tập ảnh thực tế thiết bị trọng tâm trong bộ đề 178 câu GV Nguyễn Ban Mai](../assets/figures/nbm_authentic/nbm_20_real_devices_atlas.png)

### 1. Tài liệu ưu tiên số 1 cần học trước khi vào phòng thi
1. **Tổng ôn 178 câu gốc + 13 lỗi bút chì bản chụp + Bảng công thức thay số ngay:** `deliverables/01_review_outlines/02_TONG_ON_178_CAU_GOC_NGUYEN_BAN_MAI_VA_CONG_THUC.pdf`
2. **Bộ 5 đề biến thể đổi dữ kiện sát đề thi nhất (`Mã 201 – 205`):** `deliverables/03_mock_exams/batch_20261216_NBM/DE_THI_THU_NBM_MA_201..205.pdf`
3. **Đáp án & lời giải Python 100% cho 5 đề biến thể:** `deliverables/04_solutions_and_qa/03_DAP_AN_BIEN_THE_NGUYEN_BAN_MAI_201_205.pdf`

### 2. 13 câu khoanh sai / bỏ trống trên bản chụp gốc cần sửa ngay
- **Khoanh sai:** `Q2` (**D**, không phải B), `Q24` (**D**, không phải A), `Q51` (**D**, không phải C), `Q96` (**B** – cảm ứng điện từ, không phải tự cảm C).
- **Khoanh đúp 2 đáp án:** `Q48` (**B**), `Q114` (**D** – Tây), `Q130` (**D**), `Q133` (**A** – Hướng C).
- **Chưa khoanh / bỏ trống:** `Q93` (**B**), `Q112` (**B** – `0,075 N` hướng lên), `Q121` (**A**), `Q122` (**B**), `Q151` (**B** – chuông điện), cùng các câu Trả lời ngắn trống ô `Q163` (`0,5`), `Q164` (`0,8`), `Q165` (`0,09`), `Q166` (`20`), `Q167` (`73,3`), `Q178` (`76,9`).

<div class="exam-footer">VL12-20261216-HB01-thiquocthuan</div>
