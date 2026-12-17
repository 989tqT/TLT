# ĐỀ CƯƠNG ÔN TẬP LÝ THUYẾT & CÔNG THỨC THỰC DỤNG VẬT LÍ 12 — CHƯƠNG III: TỪ TRƯỜNG

> **Kỳ thi:** Kiểm tra Cuối Học kỳ I — Năm học 2026–2027 (Sở GD&ĐT TP.HCM)  
> **Thời lượng:** 50 phút | **Cấu trúc:** 18 TN (4,5đ) + 4 Đúng/Sai (4,0đ) + 6 Trả lời ngắn 4 ký tự (1,5đ)  
> **Nguồn kiểm chứng:** `#12a1/SN-vật lý` (`VERIFIED_NLM`) + 3D Vector Audit (`PASS 100%`)

---

## I. TÓM TẮT LÝ THUYẾT TINH GỌN 5 CHUYÊN ĐỀ (ĐỌC 10 PHÚT NHỚ TRỌN CHƯƠNG)

### 1. Từ trường, Từ phổ & Đường sức từ (`C3.1`)
- **Nguồn gốc:** Xung quanh nam châm và **dòng điện (điện tích chuyển động)** tồn tại từ trường. *Điện tích đứng yên KHÔNG tạo từ trường.*
- **Tương tác từ:** Nam châm: cùng cực đẩy, khác cực hút. Hai dây dẫn thẳng song song mang dòng điện: **cùng chiều HÚT nhau, ngược chiều ĐẨY nhau**.
- **Đường sức từ:** Đường cong khép kín, không cắt nhau; **ngoài** nam châm đi từ `N → S`, **trong** nam châm/ống dây đi từ `S → N`. Nơi từ trường mạnh vẽ mau (dày), yếu vẽ thưa.

### 2. Lực từ, Cảm ứng từ $B$ & Cân dòng điện (`C3.2`)
- **Độ lớn lực từ lên đoạn dây thẳng:** $F = B I l \sin\alpha$ với $\alpha = \widehat{(\vec{I}, \vec{B})}$.
  - $\vec{I} \perp \vec{B} \Rightarrow F_{\max} = BIl$; $\vec{I} \parallel \vec{B} \Rightarrow F = 0$.
- **Khung dây $N$ vòng trong cân dòng điện:** $F = N B I L = \Delta m \cdot g \implies B = \dfrac{\Delta m \cdot g}{N I L}$.
- **Bẫy Định luật III Newton:** Bàn tay trái cho lực $\vec{F}$ tác dụng lên **dây dẫn**. Lực lên **nam châm đặt trên cân** là phản lực $\vec{F}' = -\vec{F}$: $\vec{F}$ hướng lên $\Rightarrow$ số chỉ cân **tăng**; $\vec{F}$ hướng xuống $\Rightarrow$ số chỉ cân **giảm**.

### 3. Từ thông, Cảm ứng điện từ & Thanh dẫn chuyển động (`C3.3`)
- **Từ thông:** $\Phi = N B S \cos\alpha$ (Wb), với $\alpha = \widehat{(\vec{n}, \vec{B})}$. *(Cho góc $\beta$ hợp với mặt phẳng khung $\Rightarrow \alpha = 90^\circ - \beta$!)*
- **Định luật Faraday:** $|e_c| = N\left|\dfrac{\Delta\Phi}{\Delta t}\right|$; mạch kín có $I_c = \dfrac{|e_c|}{R}$. *(Mạch hở: có $e_c$, $I_c = 0$, không có lực hãm!)*
- **Thanh dẫn thẳng `MN` chuyển động:** $|e_c| = B v l \sin\theta$; khi trượt đều vuông góc $\vec{B}$: $I_c = \dfrac{Bvl}{R}$, lực hãm $F_{\text{hãm}} = \dfrac{B^2 l^2 v}{R}$ ngược chiều $\vec{v}$, công suất $P = F_{\text{hãm}} v = I_c^2 R$.
- **Dòng Foucault:** Có hại trong lõi máy biến áp (giảm bằng **lá thép mỏng ghép cách điện**); có ích trong **bếp từ, phanh điện từ, lò nung cảm ứng**.

### 4. Dòng điện Xoay chiều, Máy phát điện & Máy biến áp (`C3.4`)
- **Khung quay đều:** $\Phi = \Phi_0\cos(\omega t + \varphi_0)$, $e = E_0\cos(\omega t + \varphi_0 - \frac{\pi}{2})$ ($e$ **trễ pha $\pi/2$** so với $\Phi$), $E_0 = \omega N B S = 2\pi f N B S$.
- **Hiệu dụng:** $I = \dfrac{I_0}{\sqrt{2}}$, $U = \dfrac{U_0}{\sqrt{2}}$, $E = \dfrac{E_0}{\sqrt{2}}$. Công suất thuần trở: $P = I^2 R = \dfrac{U^2}{R} = \dfrac{U_0^2}{2R}$.
- **Máy phát điện:** $f = n p$ ($n$: vòng/s) $= \dfrac{np}{60}$ ($n$: vòng/phút).
- **Máy biến áp lí tưởng (CHỈ dùng dòng AC, KHÔNG đổi $f$):** $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2} = \dfrac{I_2}{I_1}$; hao phí truyền tải $\Delta P = \dfrac{P^2}{U^2} R_{\text{dây}}$.

### 5. Điện từ trường, Sóng điện từ & Ứng dụng Thực tế (`C3.5`)
- **Sóng điện từ:** Sóng **ngang**, truyền được trong **chân không** ($c = 3\cdot 10^8\text{ m/s}$, $\lambda = c/f = cT$), $\vec{E} \perp \vec{B} \perp \vec{v}$ theo **tam diện thuận**, và $\vec{E}, \vec{B}$ luôn **CÙNG PHA**.
- **Ứng dụng:** Guitar điện (dây **thép sắt từ** + pickup cảm ứng), Micro điện động (cơ $\to$ điện bằng cảm ứng), Loa điện động (điện $\to$ cơ bằng lực từ), Sạc không dây & NFC (cảm ứng điện từ không lõi sắt), MRI (từ trường mạnh + sóng vô tuyến).

---

## II. SƠ ĐỒ HÌNH HỌC 5 QUY TẮC BÀN TAY & TAM DIỆN THUẬN (MINH HỌA 300 DPI)

![Bộ 4 quy tắc bàn tay chuẩn](../assets/figures/fig01_hand_rules_master_4in1.png)

![Sóng điện từ và quy tắc tam diện thuận 3D](../assets/figures/fig02_tam_dien_thuan_emw_3d.png)

![Định luật Lenz 4 trường hợp chuẩn xác](../assets/figures/fig03_lenz_4cases_magnet_loop.png)

---

## III. BẢNG QUY ĐỔI ĐƠN VỊ & CHECKLIST 60 GIÂY TRƯỚC KHI NỘP BÀI

| Quy đổi bắt buộc về SI | Công thức bẫy số 1 | Quy tắc tô Phần III (4 ký tự) |
| :--- | :--- | :--- |
| $1\text{ cm} = 10^{-2}\text{ m}$; $1\text{ cm}^2 = 10^{-4}\text{ m}^2$ | $\Phi = NBS\cos\alpha$ ($\alpha = 90^\circ - \beta$) | Tối đa **4 ký tự** gồm dấu `-` và dấu phẩy `,` |
| $1\text{ g} = 10^{-3}\text{ kg}$; $1\text{ mT} = 10^{-3}\text{ T}$ | $P_{\text{bếp từ}} = \dfrac{E_0^2}{2R} = \dfrac{(2\pi f \Phi_0)^2}{2R}$ | Không ghi đơn vị vào phiếu tô |
| $1\text{ ms} = 10^{-3}\text{ s}$; $1\ \mu\text{s} = 10^{-6}\text{ s}$ | $F_{\text{cân}} = |m - m_0| \cdot g = NBIL$ | Làm tròn **1 lần ở bước cuối cùng** |
| $1\text{ kHz} = 10^3\text{ Hz}$; $1\text{ MHz} = 10^6\text{ Hz}$ | $n\text{ (vòng/s)} = \text{vòng/phút} \div 60$ | Kiểm tra: $B, F, |e_c|, f, \lambda > 0$; $\eta \le 100\%$ |
