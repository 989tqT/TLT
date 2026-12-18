# BỘ CHUYÊN ĐỀ TỰ LUYỆN SÂU CHƯƠNG III – TỪ TRƯỜNG (VẬT LÍ 12 — TP.HCM 2026–2027)

> Thiết kế theo 4 mũi nhọn phân hóa điểm 8–10 của đề Sở GD&ĐT TP.HCM: **(1) Phản xạ Quy tắc Bàn tay & Tam diện thuận 3D**, **(2) Đồ thị $F(I)$, $B(t)$, $u(t)$**, **(3) Thí nghiệm thực hành & Sai số**, **(4) Đúng/Sai ứng dụng thực tế & Trả lời ngắn 4 ký tự**.

---

## CHUYÊN ĐỀ 1. PHẢN XẠ 6 TÌNH HUỐNG QUY TẮC BÀN TAY & TAM DIỆN THUẬN 3D

Quan sát 6 hình vẽ chuẩn 3D dưới đây và xác định nhanh hướng vectơ / cực từ trong tối đa 15 giây mỗi hình:

![Bài tập luyện phản xạ 6 tình huống quy tắc bàn tay và tam diện thuận](../assets/figures/fig12_drill_3d_vector_practice.png)

### Đáp án & Kiểm chứng Vector 3D (Python Cross-Product Verified)
1. **Hình 1 ($\vec{I} = +\hat{y}$, $\vec{B} = \odot = +\hat{z}$):** Dùng **bàn tay trái** (hoặc $\vec{F} = I\vec{L}\times\vec{B} = (+\hat{y})\times(+\hat{z}) = +\hat{x}$) $\Rightarrow \vec{F}$ **hướng sang PHẢI**.
2. **Hình 2 (Electron $q < 0$, $\vec{v} = +\hat{x}$, $\vec{B} = \otimes = -\hat{z}$):** Với $q > 0$, $\vec{v}\times\vec{B} = (+\hat{x})\times(-\hat{z}) = +\hat{y}$ (lên); nhưng vì $q = -e < 0$ phải đảo chiều $\Rightarrow \vec{F}_L$ **hướng XUỐNG DƯỚI** ($-\hat{y}$).
3. **Hình 3 (Hai dây thẳng song song mang dòng ngược chiều):** Hai dòng điện **ngược chiều ĐẨY nhau** (kiểm chứng: $I_1$ gây tại $I_2$ từ trường $\otimes$, áp bàn tay trái lên $I_2$ đi xuống trong $\otimes$ $\Rightarrow \vec{F}_{12}$ hướng sang phải, đẩy ra xa).
4. **Hình 4 (Thanh `MN` trượt xuống $\vec{v} = -\hat{y}$ trong $\vec{B} = \otimes = -\hat{z}$):** Dùng **bàn tay phải** ($\vec{E}_m = \vec{v}\times\vec{B} = (-\hat{y})\times(-\hat{z}) = +\hat{x}$) $\Rightarrow$ dòng $I_c$ chạy **từ `M` sang `N` (sang PHẢI)**; đầu `N` là cực dương (`+`), đầu `M` là cực âm (`-`).
5. **Hình 5 (Sóng điện từ $\vec{E} = +\hat{y}$, $\vec{v} = +\hat{x}$):** Theo **tam diện thuận** $\vec{E}\times\vec{B} \parallel \vec{v}$: $(+\hat{y})\times(+\hat{z}) = +\hat{x} \Rightarrow \vec{B}$ có chiều **đi RA khỏi mặt phẳng trang giấy ($\odot$, $+\hat{z}$)**.
6. **Hình 6 (Ống dây có dòng mặt trước đi XUỐNG):** Khum 4 ngón tay **phải** ôm mặt trước đi xuống $\Rightarrow$ ngón cái chỉ **sang PHẢI** $\Rightarrow$ đầu bên **PHẢI là cực Bắc (`N`)**, đầu bên **TRÁI là cực Nam (`S`)**.

---

## CHUYÊN ĐỀ 2. THÍ NGHIỆM THỰC HÀNH CÂN DÒNG ĐIỆN, ĐỒ THỊ $F(I)$ & TÍNH SAI SỐ

![Sơ đồ thí nghiệm cân dòng điện và đồ thị thực nghiệm F(I)](../assets/figures/fig04_lab_current_balance_FI_graph.png)

### Bài tập Thực hành Mẫu (Chuẩn SGK CTST Bài 11 & Bộ GD&ĐT 2025)
Một nhóm học sinh dùng khung dây hình chữ nhật gồm $N = 100$ vòng dây, cạnh ngang nằm hoàn toàn trong khe từ trường đều có chiều dài $L = 5,0 \pm 0,1\text{ cm}$ để đo cảm ứng từ $B$ của nam châm chữ U đặt trên cân điện tử (bấm `Tare` về `0,00 g` trước khi bật dòng điện). Kết quả đo ứng với 5 giá trị cường độ dòng điện như bảng:

| Lần đo | $I$ (A) | $F$ (N) | $B_i = \dfrac{F_i}{NIL}$ (T) |
| :---: | :---: | :---: | :---: |
| 1 | 0,20 | 0,078 | 0,0780 |
| 2 | 0,40 | 0,162 | 0,0810 |
| 3 | 0,60 | 0,238 | 0,0793 |
| 4 | 0,80 | 0,323 | 0,0808 |
| 5 | 1,00 | 0,399 | 0,0798 |

- **Yêu cầu 1:** Tính giá trị trung bình $\overline{B}$ và sai số ngẫu nhiên trung bình $\overline{\Delta B}$.
  - **Lời giải:** $\overline{B} = \dfrac{0,0780 + 0,0810 + 0,0793 + 0,0808 + 0,0798}{5} = 0,07978 \approx 0,0798\text{ T}$.
  - $\overline{\Delta B} = \dfrac{|{-0,0018}| + |0,0012| + |{-0,0005}| + |0,0010| + |0,0000|}{5} = 0,0009\text{ T}$.
  - Kết quả: $B = 0,0798 \pm 0,0009\text{ T}$ (hay $79,8 \pm 0,9\text{ mT}$).
- **Yêu cầu 2:** Từ hệ số góc đường hồi quy tuyến tính trên đồ thị $k = 0,401\text{ N/A}$, suy ra $B = \dfrac{k}{NL} = \dfrac{0,401}{100 \times 0,05} = 0,0802\text{ T} \approx 80,2\text{ mT}$ (khớp trong sai số!).
- **Yêu cầu 3 (Bẫy Đúng/Sai):** Nếu đảo cực nguồn điện sao cho dòng $I$ đổi chiều từ $\odot$ sang $\otimes$, lực từ lên dây đổi từ hướng lên sang hướng xuống $\Rightarrow$ phản lực từ lên nam châm đổi từ hướng xuống sang hướng lên $\Rightarrow$ số chỉ cân điện tử chuyển sang **giá trị âm** (hoặc nhỏ hơn $m_0$ nếu không bấm `Tare`).

---

## CHUYÊN ĐỀ 3. GIẢI PHẪU 4 THIẾT BỊ THỰC TẾ TRỌNG TÂM ĐỀ SỞ TP.HCM 2026–2027

![4 ứng dụng thực tế cốt lõi Chương III](../assets/figures/fig05_real_devices_4in1.png)

| Thiết bị | Hiện tượng Vật lí gốc | Cơ chế năng lượng | Điểm bẫy hay bị ra câu SAI ở Phần II |
| :--- | :--- | :--- | :--- |
| **Đàn Guitar điện** | Cảm ứng điện từ | Dao động cơ của dây **sắt từ** $\to$ biến thiên $\Phi$ $\to$ dòng điện cảm ứng | Thay dây thép bằng dây nylon thì **không** phát được tín hiệu; không dùng hộp cộng hưởng cơ học như guitar thùng. |
| **Bếp từ** | Dòng điện Foucault (cảm ứng điện từ) | Điện AC cao tần $\to$ từ trường biến thiên $\to$ dòng Foucault **trong đáy nồi** $\to$ nhiệt | Mặt kính là chất cách điện nên **không** tự sinh dòng Foucault; đáy nồi phải là vật liệu nhiễm từ (thép/gang/inox 430). |
| **Sạc không dây / NFC** | Cảm ứng điện từ (máy biến áp lõi không khí) | AC cuộn phát $\to \vec{B}(t) \to$ $e_c$ ở cuộn thu | Không hoạt động với dòng 1 chiều không đổi ở cuộn phát; vỏ kim loại dày chắn từ trường sẽ cản trở sạc. |
| **Loa điện động** vs **Micro điện động** | **Loa:** Lực từ Ampere<br>**Micro:** Cảm ứng điện từ | **Loa:** Điện $\to$ Cơ $\to$ Âm<br>**Micro:** Âm $\to$ Cơ $\to$ Điện | Hay bị tráo ngược nguyên lý giữa Loa và Micro! |

---

## CHUYÊN ĐỀ 4. BỘ 8 BÀI TẬP TRẢ LỜI NGẮN TÍNH TOÁN NHANH (KHÓA CHUẨN 4 KÝ TỰ)

**Bài 1 (C3.2 — Cân bằng dây treo):** Thanh đồng $l = 40\text{ cm}$, $m = 20\text{ g}$ treo nằm ngang trong từ trường đều nằm ngang $B = 0,25\text{ T}$ vuông góc với thanh ($g = 10\text{ m/s}^2$). Tìm cường độ dòng $I$ (A) để lực căng hai dây treo bằng 0.  
*Giải:* $I = \dfrac{mg}{Bl} = \dfrac{0,02\times 10}{0,25\times 0,4} = 2\text{ A}$ $\Rightarrow$ Tô: **`2`**.

**Bài 2 (C3.2 — Lực từ nghiêng góc):** Đoạn dây dài $l = 30\text{ cm}$ mang dòng $I = 5\text{ A}$ hợp với $\vec{B}$ ($B = 0,4\text{ T}$) một góc $30^\circ$. Độ lớn lực từ bằng bao nhiêu N?  
*Giải:* $F = 0,4 \times 5 \times 0,3 \times \sin 30^\circ = 0,3\text{ N}$ $\Rightarrow$ Tô: **`0,3`**.

**Bài 3 (C3.3 — Từ thông góc bẫy):** Khung $N = 100$ vòng, $S = 25\text{ cm}^2$, $B = 0,2\text{ T}$ hợp với **mặt phẳng khung dây** góc $30^\circ$. Tính từ thông qua khung theo đơn vị `mWb`.  
*Giải:* $\alpha = 90^\circ - 30^\circ = 60^\circ \Rightarrow \Phi = 100 \times 0,2 \times 25\cdot 10^{-4} \times \cos 60^\circ = 0,025\text{ Wb} = 25\text{ mWb}$ $\Rightarrow$ Tô: **`25`**.

**Bài 4 (C3.3 — Định luật Faraday):** Khung $N = 400$ vòng, $S = 50\text{ cm}^2$ đặt vuông góc $\vec{B}$. Trong $\Delta t = 0,1\text{ s}$, $B$ tăng đều từ $0,1\text{ T}$ đến $0,5\text{ T}$. Độ lớn $|e_c|$ bằng bao nhiêu V?  
*Giải:* $|e_c| = 400 \times 50\cdot 10^{-4} \times \dfrac{0,4}{0,1} = 8\text{ V}$ $\Rightarrow$ Tô: **`8`**.

**Bài 5 (C3.3 — Thanh dẫn MN):** Thanh `MN` dài $50\text{ cm}$ trượt vuông góc với $\vec{B}$ ($B = 0,2\text{ T}$) với $v = 6\text{ m/s}$, mạch kín có $R = 1,2\ \Omega$. Tính cường độ dòng cảm ứng $I_c$ (A).  
*Giải:* $e_c = 0,2\times 6\times 0,5 = 0,6\text{ V} \Rightarrow I_c = 0,6/1,2 = 0,5\text{ A}$ $\Rightarrow$ Tô: **`0,5`**.

**Bài 6 (C3.4 — Máy biến áp):** Máy biến áp lí tưởng có $N_1 = 1000$ vòng, $N_2 = 50$ vòng, $U_1 = 220\text{ V}$. Điện áp hiệu dụng $U_2$ ở hai đầu cuộn thứ cấp để hở bằng bao nhiêu V?  
*Giải:* $U_2 = 220 \times \dfrac{50}{1000} = 11\text{ V}$ $\Rightarrow$ Tô: **`11`**.

**Bài 7 (C3.4 — Bếp từ):** Bếp từ có từ thông cực đại qua đáy nồi $\Phi_0 = 5\text{ mWb}$, điện trở đáy nồi $R = 40\ \Omega$, công suất $P = 1800\text{ W}$. Tần số dòng điện trong cuộn dây bằng bao nhiêu `kHz`? (Làm tròn đến hàng phần mười)  
*Giải:* $f = \dfrac{\sqrt{2PR}}{2\pi\Phi_0} = \dfrac{\sqrt{2\times 1800\times 40}}{2\pi\times 5\cdot 10^{-3}} \approx 12079\text{ Hz} \approx 12,1\text{ kHz}$ $\Rightarrow$ Tô: **`12,1`**.

**Bài 8 (C3.5 — Sóng điện từ):** Sóng điện từ có tần số $f = 15\text{ MHz}$ truyền trong chân không ($c = 3\cdot 10^8\text{ m/s}$). Bước sóng bằng bao nhiêu mét?  
*Giải:* $\lambda = \dfrac{3\cdot 10^8}{15\cdot 10^6} = 20\text{ m}$ $\Rightarrow$ Tô: **`20`**.

---
<div align="right"><strong>VL12-20261215-CD01</strong></div>
