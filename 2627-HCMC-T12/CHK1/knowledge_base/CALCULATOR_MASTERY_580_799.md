# CALCULATOR_MASTERY_580_799 — NGHIÊN CỨU TOÀN DIỆN & ĐỘT PHÁ KỸ THUẬT CASIO FX-580VN X & FLEXIO FX-799VN

> **Nguyên tắc chống ảo giác phần cứng:** Cả Casio fx-580VN X và Thiên Long Flexio Fx-799VN đều sử dụng **firmware thương mại đóng**. Tuyệt đối không bịa đặt mã nguồn nội bộ; mọi thông số đều gắn nhãn `VERIFIED_MANUAL` (tài liệu chính hãng Casio/Thiên Long), `CORROBORATED` (đối chứng đa nguồn kỹ thuật), hoặc `UNVERIFIED_SKIPPED` (không công bố chính thức — không tự đoán).
> **Kiểm chứng toán học:** Toàn bộ kỹ thuật và bẫy thuật toán trong tài liệu này đã được kiểm chứng thực thi bằng Python tại [`scripts/verify_calculator_techniques.py`](../scripts/verify_calculator_techniques.py) (log: [`calculator_tech_verify.json`](../research/20261215/04_verification_logs/calculator_tech_verify.json) — trạng thái **`PASS`**).

---

## 1. Bảng Đối chiếu Kỹ thuật Rạch ròi: Casio fx-580VN X vs. Thiên Long Flexio Fx-799VN

| Hạng mục đối chiếu | Casio fx-580VN X (ClassWiz) | Thiên Long Flexio Fx-799VN (Ver 2025/2026) | Nhãn kiểm chứng |
| :--- | :--- | :--- | :---: |
| **Phê duyệt phòng thi & số tính năng** | Được phép mang vào phòng thi; **521** tính năng | Được phép mang vào phòng thi (chuẩn Quatest 3); **529** tính năng; bảo hành 7 năm | `VERIFIED_MANUAL` |
| **Bố cục phím điều hướng & lệnh mở rộng** | `MENU` (lưới 12 icon `1–9, A–C`), `SHIFT`, `ALPHA`, `OPTN`, `CALC`, `STO`, `S⇔D` *(Không có phím `HOME`/`CATALOG`/`FORMAT` — đó là dòng fx-880BTG)* | `HOME`/`MODE`, `OPTN`, `SHIFT`, `ALPHA`, **phím Gán – Gọi nhanh tính năng** độc lập bên sườn máy; lưu biến `dAns`, `PAns` (Ver 2026) *(Lưu ý: `CATALOG`/`FORMAT` chỉ có ở bản giao diện mới — đối chiếu mặt phím thực tế máy đang dùng)* | `VERIFIED_MANUAL` / `CORROBORATED` |
| **Hệ thống Menu cốt lõi** | `MENU 1` Tính toán \| `2` Số phức \| `3` Hệ cơ số \| `4` Ma trận \| `5` Vectơ \| `6` Thống kê \| `7` Phân phối \| `8` Bảng giá trị \| `9` PT/Hệ PT \| `A` BPT \| `B` Đúng/Sai \| `C` Tỉ lệ thức *(Lưu ý: 580VN X **không có** Spreadsheet như 991EX/880BTG)* | Menu icon/danh sách gồm: Tính toán, Thống kê (hỗ trợ ghép nhóm), Bảng giá trị, PT/Hệ PT/BPT, Ma trận, Vectơ, Số phức, và **Mode Hình học / Hình học không gian (~30 tính năng, nâng cấp Ver 2026)** | `VERIFIED_MANUAL` |
| **Độ chính xác nội bộ & hiển thị** | **15 chữ số có nghĩa nội bộ** (xử lý thập phân/BCD), hiển thị **10 chữ số + 2 chữ số mũ** | `UNVERIFIED_SKIPPED` *(Thiên Long không công bố công khai độ rộng thanh ghi BCD nội bộ trong tài liệu mở)* | `VERIFIED_MANUAL` (580) / `UNVERIFIED_SKIPPED` (799) |
| **Giới hạn Vector & Ma trận** | **Vector (`MENU 5`):** 4 biến (`VctA..VctD`), **tối đa 3 chiều (2D/3D — KHÔNG PHẢI 4D!)**.<br>**Ma trận (`MENU 4`):** 4 biến (`MatA..MatD`), tối đa **`4 × 4`**. | Hỗ trợ Vector 2D/3D (Ver 2026 tối ưu tích hợp thao tác Hình học) + Ma trận; đặc biệt có **Mode Hình học Oxyz** nhập trực tiếp điểm, đường thẳng, mặt phẳng, mặt cầu, khoảng cách, góc. | `VERIFIED_MANUAL` |
| **Giới hạn Bảng giá trị (`TABLE`)** | `MENU 8`: tối đa **45 dòng** (1 hàm $f(x)$) hoặc **30 dòng** (2 hàm $f(x), g(x)$) | Hỗ trợ 1 hoặc 2 hàm $f(x), g(x)$; trần số dòng cứng không công bố rõ trong tài liệu văn bản mở (`UNVERIFIED_SKIPPED` — kiểm tra trực tiếp trên máy bằng `Start=0, End=50, Step=1`) | `VERIFIED_MANUAL` (580) / `UNVERIFIED_SKIPPED` (799) |
| **Gọi `SOLVE` / `CALC` / Đạo hàm số / Tích phân số** | `CALC` (gán giá trị); `SHIFT`+`CALC` (`SOLVE`); `SHIFT`+`∫` ($\frac{d}{dx}|_{x=x_0}$); phím `∫` ($\int_a^b$ — *thuộc HK2*) | `CALC` / `SHIFT`+`CALC` (`SOLVE` cải thiện tốc độ bản 2026); `d/dx` & `∫` trực tiếp hoặc qua phím gán nhanh | `VERIFIED_MANUAL` / `CORROBORATED` |
| **Thống kê mẫu ghép nhóm (Ch. III HK1)** | `MENU 6` → `1-Var` (bật `Frequency: On` trong `SHIFT`+`MENU` ↓ `3: Thống kê` → `1: Bật`). **CẢNH BÁO:** `σ²x, σx` **CHÍNH XÁC 100%**, nhưng `Q1, Q3` trên màn hình là **tứ phân vị rời rạc trên giá trị đại diện — SAI SO VỚI CÔNG THỨC KNTT!** | Có hỗ trợ thống kê dữ liệu ghép nhóm (tính $\bar{x}$, phương sai, độ lệch chuẩn, tứ phân vị, mốt). **Quy tắc an toàn:** luôn đối chiếu 1 bài mẫu xem `Q1, Q3` của máy dùng nội suy liên tục KNTT hay rời rạc trước khi tin dùng! | `VERIFIED_MANUAL` + Python `PASS` |
| **Số phức & Tích phân & Mặt phẳng/Mặt cầu** | Có trên máy (`MENU 2`, `∫`), **NGOÀI PHẠM VI MA TRẬN HK1** (`00_MATRIX_SPEC.md`) | Có mạnh (giải PT số phức chứa $\bar{z}$, PT mặt phẳng/đường thẳng/mặt cầu), **NGOÀI PHẠM VI MA TRẬN HK1** (dùng cho HK2 & THPT Quốc gia) | `VERIFIED_PDF` (Scope Gate) |

---

## 2. Giải phẫu Cơ chế Tính toán & 5 Bẫy Thuật toán Khiến Học sinh Mất điểm

### 2.1. Độ chính xác 15 chữ số & Thảm họa Triệt tiêu chữ số (Catastrophic Cancellation)
- Máy tính lưu nội bộ 15 chữ số thập phân (trên 580VN X) và hiển thị 10 chữ số (`VERIFIED_MANUAL`).
- Khi dùng mẹo `CALC` với $X$ quá lớn để tìm tiệm cận xiên $b = \lim[f(x) - ax]$, nếu chọn $X = 10^{15}$, số hạng $2X^2 = 2\cdot 10^{30}$ lớn hơn $5X = 5\cdot 10^{15}$ đúng 15 bậc độ lớn nên **toàn bộ hệ số $b$ bị xóa sạch thành $0$**!
- **Chứng minh Python (`verify_calculator_techniques.py` trên $y = \frac{2x^2-5x+7}{x-1}$, TCX đúng $y = 2x - 3$):**
  - Tại $X = 10^5$: $b_{\text{ước lượng}} = -2{,}99996$ (sai số $4 \times 10^{-5}$ → đọc ngay $b = -3$).
  - Tại $X = 10^6$: $b_{\text{ước lượng}} = -2{,}999996$ (sai số $4 \times 10^{-6}$ → **tối ưu nhất**).
  - Tại $X = 10^{15}$: $b_{\text{ước lượng}} = 0{,}0$ (**sai số $3{,}0$ — SAI HOÀN TOÀN!**).
- **Quy tắc vàng:** Chỉ dùng $X = 10^5$ hoặc $10^6$ (tối đa $10^7$), **TUYỆT ĐỐI KHÔNG** nhập $10^{10}$–$10^{15}$ cho bài hàm phân thức bậc cao!

### 2.2. Thuật toán Newton-Raphson trong `SHIFT SOLVE` & Kỹ thuật Khử nghiệm (Deflation)
- Cơ chế (`VERIFIED_MANUAL`): Từ giá trị đoán ban đầu $X_0$, máy lặp $X_{k+1} = X_k - \dfrac{f(X_k)}{f'(X_k)}$ cho đến khi $|L - R| \approx 0$.
- **3 trường hợp `SOLVE` đứng máy (`Can't Solve`) hoặc sót nghiệm:**
  1. **Khởi tạo gần cực trị ($f'(X_0) \approx 0$):** Bước nhảy $f(X_0)/f'(X_0)$ văng ra vô cực hoặc cần hàng chục vòng lặp (Python ghi nhận **56 vòng lặp** khi khởi tạo gần cực trị của $x^3-6x^2+11x-6=0$).
  2. **Nghiệm bội chẵn (ví dụ $(x - 2)^2 = 0$):** Tốc độ hội tụ giảm từ bậc hai xuống tuyến tính (**21 vòng lặp**), đôi khi dừng sớm với $X = 1{,}999998$.
  3. **Băng qua tiệm cận đứng:** Hàm đổi dấu qua TCĐ kéo $X_k$ nhảy về nhánh sai.
- **Kỹ thuật Khử nghiệm (Deflation) để tìm đủ mọi nghiệm:**
  - Tìm nghiệm thứ nhất $x_1$ bằng `SHIFT SOLVE` → lưu `STO A`.
  - Bấm `←` sửa phương trình thành $\dfrac{f(x)}{x - A} = 0$ → tiếp tục `SHIFT SOLVE` (đoán $X_0$ mới) → tìm được $x_2$, lưu `STO B`.
  - Lặp lại $\dfrac{f(x)}{(x - A)(x - B)} = 0$ → tìm được $x_3$ (Python đã kiểm chứng thu đủ đúng `[1, 2, 3]` chính xác tới $10^{-9}$!).

### 2.3. Giới hạn Bước nhảy `Step` trong `TABLE` (Bẫy nhảy cóc cực trị)
- Trên 580VN X (`MENU 8`), chế độ 1 hàm chỉ cho **45 dòng** (tắt `g(x)` bằng `SHIFT`+`MENU` ↓ `1: Bảng giá trị` → `1: f(x)` để tối đa hóa từ 30 lên **45 dòng**!).
- Nếu quét $[0; 10]$ trong 1 lượt (`Step = 10/44 ≈ 0,227`), đỉnh cực đại hẹp nằm giữa hai nút lưới bị nhảy cóc!
- **Chứng minh Python trên $g(x) = -20(x - 2{,}16)^2 + 5$ trên $[0; 10]$ ($G_{\max} = 5{,}0$):**
  - Lượt 1 (45 dòng trên $[0; 10]$): đọc được $4{,}7459$ → **sai số `0,2541`** (chắc chắn sai ở câu TLN!).
  - **Combo 2-Pass Zoom (BẮT BUỘC cho TLN):** Lượt 2 đặt `Start = x_best - Step`, `End = x_best + Step`, `Step_mới = (2·Step)/44` → đọc được $4{,}99998$ (sai số **`0,00002`**, giảm sai số **>12.000 lần**!).

### 2.4. Bẫy Đạo hàm Trung tâm $\left.\frac{d}{dx}\right|_{x=x_0}$ tại Điểm gãy (Không khả vi)
- Máy tính xấp xỉ đạo hàm bằng sai phân trung tâm $\dfrac{f(x_0 + h) - f(x_0 - h)}{2h}$ (`VERIFIED_MANUAL`).
- **Phản ví dụ đã chứng minh bằng Python:**
  - Với $f(x) = |x|$ tại $x_0 = 0$: máy trả về **`0`** (vì $\frac{|h| - |-h|}{2h} = 0$), dù thực tế $f'(0)$ **KHÔNG TỒN TẠI**!
  - Với $f(x) = |x| + 2x$ tại $x_0 = 0$: máy trả về **`2`** (trung bình cộng đạo hàm trái $1$ và đạo hàm phải $3$), dù đạo hàm **KHÔNG TỒN TẠI**!
- **Điều kiện áp dụng:** Chỉ tin kết quả $\left.\frac{d}{dx}\right|_{x=x_0}$ khi chắc chắn hàm **liên tục và khả vi** tại $x_0$ (đa thức, phân thức tại $x_0 \neq x_{\text{mẫu}}$, hàm chứa căn tại biểu thức trong căn $> 0$).

### 2.5. BẪY CHÍ MẠNG NHẤT HK1 (CHƯƠNG III): `Q1, Q3` TRÊN CASIO `MENU 6` vs. CÔNG THỨC KNTT!
> **Phát hiện đã chứng minh tuyệt đối bằng Python (`verify_calculator_techniques.py`):**

Khi nhập **giá trị đại diện $x_i$** và **tần số $m_i$** vào `MENU 6` (`1-Var`, `Freq On`) của Casio fx-580VN X:
- **`x̄` (trung bình), `σ²x` (phương sai $s^2$ chia $n$), `σx` (độ lệch chuẩn $s$):** **CHÍNH XÁC 100%** theo SGK Toán 12 KNTT!
- **`s²x` và `sx` (chia $n - 1$):** **SAI** so với chương trình GDPT 2018! (Ví dụ Đề 101 TLN C6: $\sigma^2 x = 4{,}84$ ĐÚNG vs $s^2 x = 4{,}9641$ SAI).
- **`Q1`, `Med`, `Q3` trên màn hình Casio `MENU 6`:** **SAI HOÀN TOÀN CHO MẪU SỐ LIỆU GHÉP NHÓM!** Vì máy tính coi các giá trị đại diện là dữ liệu rời rạc thay vì nội suy tuyến tính trên nửa khoảng $[u_p; u_{p+1})$:
  - Trên **Đề 101 – Phần II Câu 4c** (`Lớp 12A: [4, 10, 12, 10, 4]`): Casio `1-Var` báo $\Delta_Q = 22{,}5 - 12{,}5 = \mathbf{10{,}0}$ (**DÍNH ĐÚNG BẪY SAI!**), trong khi công thức KNTT cho $\Delta_Q = 22 - 13 = \mathbf{9{,}0}$!
  - Trên **Đề 101 – Phần III Câu 6** (`[5, 11, 14, 7, 3]`): Casio `1-Var` báo $\Delta_Q = 16 - 13 = \mathbf{3{,}00}$ (**SAI!**), trong khi đáp án đúng KNTT là $\frac{34}{11} \approx \mathbf{3{,}09}$!

---

## 3. Bộ Combo Bấm máy Đột phá Chuẩn Ma trận HK1 Toán 12 (Đã Kiểm chứng Python)

### Combo 1 — Cực trị & Khảo sát nhanh Hàm Bậc 3 (ĐVKT 1.1, 1.4)
- **Casio fx-580VN X:** `MENU` → `9` (`PT/Hệ PT`) → `2` (`PT đa thức`) → `3` (`Bậc 3`) → nhập $a, b, c, d$ → bấm `=` liên tiếp qua các nghiệm: máy **TỰ ĐỘNG XUẤT LUÔN** `Cực đại (x_CĐ, y_CĐ)` và `Cực tiểu (x_CT, y_CT)`!
- **Flexio Fx-799VN:** `HOME` → `Phương trình` → `Đa thức bậc 3` → nhập $a, b, c, d$ → bấm `=` để xem nghiệm và tọa độ cực đại/cực tiểu (hoặc gán phím tắt gọi nhanh).
- **Lợi ích:** Giải `Câu 11 (TH)` và `Câu 1 Đ/S` trong **15 giây**, tránh 100% lỗi nhầm $x_{\text{CĐ}}$ với $y_{\text{CĐ}}$.
- **Ngoại lệ:** Nếu $b^2 - 3ac \le 0$ (hàm không có cực trị), máy sẽ không hiện màn hình cực trị.

### Combo 2 — Tiệm cận Đứng, Ngang, Xiên siêu tốc trong 10 giây (ĐVKT 1.3)
- **Đứng (`TCĐ`):** Nhập biểu thức $f(x)$ ở `MENU 1` (`Calculate`), bấm `CALC` tại $x_0 + 10^{-6}$ và $x_0 - 10^{-6}$. Nếu kết quả nổ lớn ($\pm 10^5..\pm 10^9$) $\Rightarrow x = x_0$ là TCĐ; nếu ra số hữu hạn đẹp $\Rightarrow$ **nghiệm mẫu đã triệt tiêu với tử (KHÔNG phải TCĐ!)**.
- **Ngang (`TCN`):** `CALC` tại $X = 10^6$ và $X = -10^6$ (luôn kiểm tra **cả 2 phía** để không sót trường hợp có 2 TCN như Đề 103 Câu 4!).
- **Xiên (`TCX: y = ax + b`):**
  1. Nhập $\dfrac{f(x)}{x}$ → `CALC` tại $X = 10^6$ → đọc ngay hệ số góc $a$ (nhớ kiểm tra cả $-10^6$ nếu có căn thức!).
  2. Nhập $f(x) - a \cdot x$ → `CALC` tại $X = 10^6$ → đọc ngay tung độ gốc $b$.
  - *Miền áp dụng:* $X \in [10^5; 10^6]$ (tránh $X \ge 10^{12}$ gây triệt tiêu 15 chữ số).

### Combo 3 — Tìm GTLN / GTNN & Kiểm chứng Bài toán Tối ưu Thực tế (ĐVKT 1.2, 1.4 — `TLN C2, C3`)
- **Bước 1 (Tắt $g(x)$ trên 580VN X):** `SHIFT` → `MENU` → `↓` → `1` (`Bảng giá trị`) → `1` (`f(x)`) để mở full **45 dòng**.
- **Bước 2 (Quét thô 45 dòng):** `MENU` → `8` → nhập hàm mục tiêu $f(x)$ → `Start = a`, `End = b`, `Step = (b - a)/44` → tìm vị trí $x_{\text{best}}$ đạt đỉnh/đáy.
- **Bước 3 (Zoom chính xác 2-Pass hoặc giải $f'(x) = 0$):**
  - Hoặc `MENU 8` quét lại trên $[x_{\text{best}} - \text{Step};\ x_{\text{best}} + \text{Step}]$ với bước mới `(2·Step)/44`.
  - Hoặc về `MENU 1`, nhập `SHIFT`+`∫` ($\frac{d}{dx}(f(x))|_{x=X}$) `= 0` → `SHIFT`+`CALC` (`SOLVE`) với `X_0 = x_best` để thu nghiệm cực trị chính xác tới 9 chữ số thập phân, rồi `STO A` → thế ngược vào $f(A)$!
- **Kiểm soát bẫy:** Luôn so sánh thêm $f(a), f(b)$ tại hai đầu mút và kiểm tra $\lfloor A \rfloor, \lceil A \rceil$ nếu ẩn là số nguyên!

### Combo 4 — Hình học Không gian `Oxyz`: Tích vô hướng, Độ dài, Góc & Cực trị (ĐVKT 2.2, 2.3)
- **Casio fx-580VN X (`MENU 5: Vector`):**
  - Tạo 3D: `1` (`VctA`) → `3` (`3 chiều`) → nhập tọa độ. Bấm `OPTN` → `1` (`Tạo Vectơ`) → `2` (`VctB`) → `3`.
  - Bấm `AC` ra màn hình tính toán → dùng `OPTN` gọi:
    - Tích vô hướng: `OPTN` → `3` (`VctA`) → `OPTN` → `↓` → `2` (`Tích vô hướng`) → `OPTN` → `4` (`VctB`) → `=`.
    - Độ dài $|\vec{u}|$: `SHIFT`+`(` (`Abs`) → `OPTN` → `3` (`VctA`) → `)` → `=`.
    - Góc $(\vec{u}, \vec{v})$: `OPTN` → `↓` → `3` (`Góc`) → `VctA` `,` `VctB` `)` → `=`. *(Lưu ý kiểm tra đơn vị `Deg` / `Rad` trên thanh trạng thái!)*
- **Flexio Fx-799VN (Ưu thế vượt trội cho Oxyz):**
  - Vào `HOME` → **Hình học không gian** (hoặc `Vector` bản nâng cấp 2026): nhập trực tiếp tọa độ điểm $A, B, C$ để tính khoảng cách, trung điểm, góc giữa hai vectơ mà không cần trừ tọa độ thủ công.
  - *Cảnh báo phạm vi HK1:* Không dùng nhầm các lệnh mặt phẳng/mặt cầu/đường thẳng (chỉ áp dụng HK2) làm rối câu hỏi HK1; tập trung vào tọa độ điểm, độ dài, tích vô hướng, góc và kiểm tra tâm tỉ cự!
- **Cực trị khoảng cách 2 UAV (`TLN C5`):** Rút ra hàm bình phương khoảng cách $d^2(t) = At^2 + Bt + C$ → bấm `MENU 9` → `2` → `2` (`PT bậc 2`) để máy tự xuất luôn tọa độ đỉnh `(t_min, d²_min)`, rồi lấy $\sqrt{d^2_{\min}}$ nhân hệ số đổi đơn vị!

### Combo 5 — Thống kê Mẫu Ghép nhóm Chuẩn xác 100% & An toàn Làm tròn (ĐVKT 3.1, 3.2)
- **Tính $\bar{x},\ s^2,\ s$ (15 giây — KHÔNG BAO GIỜ sai số làm tròn trung gian):**
  1. Bật cột tần số: `SHIFT` → `MENU` → `↓` → `3` (`Thống kê`) → `1` (`Bật`).
  2. `MENU` → `6` → `1` (`1-Biến`). Nhập **giá trị đại diện** $x_i = \frac{a_i+b_i}{2}$ vào cột `x`, nhập **tần số** $m_i$ vào cột `Freq`.
  3. Bấm `OPTN` → `3` (`Tính 1-Biến`) → Đọc **`x̄`**, **`σ²x`** ($= s^2$), **`σx`** ($= s$). **CẤM đọc `s²x` và `sx`!**
- **Tính $Q_1, Q_3, \Delta_Q$ (KHÔNG ĐỌC từ `MENU 6` Casio!):**
  - Dùng `MENU 1` (`Calculate`), gõ thẳng nguyên biểu thức phân số công thức KNTT:
    $$Q_3 - Q_1 = \left(u_q + \frac{\frac{3n}{4} - C_q}{m_q}\cdot L_q\right) - \left(u_p + \frac{\frac{n}{4} - C_p}{m_p}\cdot L_p\right)$$
  - Bấm `=` ra phân số tối giản → bấm `S⇔D` (hoặc `FORMAT` trên Fx-799VN) → làm tròn đúng yêu cầu đề (hàng phần mười / hàng phần trăm) ở **bước duy nhất cuối cùng**.

---

## 4. Chiến thuật Bấm máy theo 3 Định dạng Đề thi Mới (2025–2027)

1. **Phần I (TN 4 lựa chọn — 12 câu):** Dùng `MENU 9` (cực trị bậc 3), `CALC` $10^{\pm 6}$ (tiệm cận), `MENU 5` (tích vô hướng/góc), `MENU 6` (`σ²x/σx`) để chốt 12 câu trong **≤ 12 phút**.
2. **Phần II (Đúng/Sai 4 ý — 4 câu):** Tuyệt đối không đoán theo cảm tính; với mỗi ý `c), d)` có tính toán, dùng `CALC` / `TABLE 2-Pass` / `MENU 5` / `MENU 6` kiểm chứng độc lập lại kết quả giải tay để bảo toàn mốc `1,0 điểm/câu` (mất 1 ý là rớt từ `1,0đ` xuống `0,5đ`!).
3. **Phần III (Trả lời ngắn — 6 câu):** Vì không có phương án A/B/C/D để loại trừ, bắt buộc chạy **Kiểm chứng 2 luồng**: Giải tự luận ra biểu thức chính xác $\rightarrow$ kiểm tra lại bằng `TABLE 2-Pass` hoặc `SOLVE` + kiểm soát quy tắc làm tròn (tối đa 4 ký tự gồm `-` và `,`).
