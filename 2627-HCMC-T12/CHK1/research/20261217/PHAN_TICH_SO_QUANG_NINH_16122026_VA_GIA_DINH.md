# PHÂN TÍCH CHUYÊN SÂU: ĐỀ THI THẬT SỞ GD&ĐT QUẢNG NINH (16/12/2026) & BỘ 5 ĐỀ ÔN TẬP THPT GIA ĐỊNH TP.HCM (2026–2027)

> **Ngày cập nhật:** `2026-12-17`
> **Nguồn xác thực trực tiếp (`FULL CONTENT INSPECTED`):**
> 1. **Đề kiểm tra Cuối HK1 Toán 12 — Sở GD&ĐT (TP.) Quảng Ninh (thi ngày 16/12/2026):** Toàn văn **Mã đề `0101`** (tr. 1–4), **Mã đề `0102`** (tr. 5–8), **Bảng đáp án 24 mã đề `0101–0124`** (tr. 9–11), và **12 ảnh lời giải chi tiết FlashStudy Mã đề `0104`**.
> 2. **Ôn tập HK1 Khối 12 — Tổ Toán Trường THPT Gia Định TP.HCM (2026–2027):** Toàn văn **5 đề `SỐ 01`, `SỐ 02`, `SỐ 03`, `SỐ 09`, `SỐ 10`** (20 trang PDF).
> **Kiểm chứng toán học:** Toàn bộ bài toán định lượng, bảng đáp án và bẫy đã đối chiếu song song bằng **Python (`SymPy` / `SciPy` / `Fraction`) + Wolfram Cloud MCP (`WolframLanguageEvaluator`)** — kết quả khớp **`100% PASS`**.

---

## 1. Kiến trúc Ma trận: Sở Quảng Ninh vs. THPT Gia Định vs. Sở TP.HCM (`00_MATRIX_SPEC.md`)

| Tiêu chí | Sở GD&ĐT Quảng Ninh (16/12/2026 — `0101/0102/0104`) | THPT Gia Định TP.HCM (`SỐ 01, 02, 03, 09, 10`) | Chuẩn Ma trận TP.HCM (`00_MATRIX_SPEC.md`) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc QĐ 764** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** |
| **Chương I (Đạo hàm & Hàm số)** | `4 TN + 1 Đ/S + 2 TLN` = **`3,00 đ` (30,0%)** | `6 TN + 2 Đ/S + 3 TLN` = **`5,00 đ` (50,0%)** | `6 TN + 2 Đ/S + 3 TLN` = **`5,00 đ` (50,0%)** |
| **Chương II (Vectơ & $Oxyz$)** | `6 TN + 2 Đ/S + 3 TLN` = **`5,00 đ` (50,0%)** *(tăng mạnh tỷ trọng!)* | `3 TN + 1 Đ/S + 2 TLN` = **`2,75 đ` (27,5%)** | `3 TN + 1 Đ/S + 2 TLN` = **`2,75 đ` (27,5%)** |
| **Chương III (Thống kê ghép nhóm)** | `2 TN + 1 Đ/S + 1 TLN` = **`2,00 đ` (20,0%)** | `3 TN + 1 Đ/S + 1 TLN` = **`2,25 đ` (22,5%)** | `3 TN + 1 Đ/S + 1 TLN` = **`2,25 đ` (22,5%)** |
| **Cơ chế phân đề 24 mã** | Chia **2 ngân hàng song song theo tính chẵn/lẻ mã đề** (lẻ: `0101, 0103...`; chẵn: `0102, 0104...`) + tráo vị trí câu & phương án | 5 đề độc lập hoàn toàn (`01, 02, 03, 09, 10`) | 10 đề cũ (`101–110`) + Batch 4 mới (`111–113`) |

> **Kết luận chiến lược:** Đề **THPT Gia Định TP.HCM** bám sát **từng ô (`100%`)** Ma trận `00_MATRIX_SPEC.md` của Sở TP.HCM, trong khi **Đề thật Sở Quảng Ninh 16/12/2026** đẩy **Chương II ($Oxyz$)** lên tới **50% tổng điểm (`5,00đ`)** với **2 bài VDC kinh điển mới** ở TLN (`tứ diện gần đều hàn 4 thanh MA+MB+MC+MD min` + `drone bay trên đường thẳng Δ mặt biển AM+MB min`) và **bẫy giảm 20%/25% phương sai**. Do đó:
> - **Đề chuẩn gốc Quảng Ninh (`Mã 114 / gốc 0101`)** phải giữ **nguyên văn 100%** ma trận `3,0 – 5,0 – 2,0` và toàn bộ 22 câu của Sở Quảng Ninh.
> - **Bộ Đề thi thử `111, 112, 113`** giữ nguyên **khung điểm `5,00 – 2,75 – 2,25` của Sở TP.HCM** để an toàn cho thi TP.HCM, đồng thời **bơm trực tiếp toàn bộ kỹ thuật phân loại mới** của Quảng Ninh 16/12 và Gia Định `SỐ 01–10` vào các ô tương ứng (`Đ/S 1–4`, `TLN C1–C6`)!

---

## 2. Cơ chế Mã Chẵn/Lẻ & Kiểm chứng Song song Python + Wolfram Cloud Đề Sở Quảng Ninh (`16/12/2026`)

Đối chiếu bảng đáp án 24 mã (`0101–0124`) với toàn văn `0101`, `0102` và lời giải FlashStudy `0104` chứng minh:
- **Nhóm Mã lẻ (`0101, 0103, ..., 0123`) dùng Ngân hàng Số A:** Phần III chuẩn hóa tập giá trị `{14,2; 0,57; 4,47; 25; 124; 146}`.
- **Nhóm Mã chẵn (`0102, 0104, ..., 0124`) dùng Ngân hàng Số B:** Phần III chuẩn hóa tập giá trị `{15,1; 4,52; 8,25; 30; 148; 136}`. *(Mã `0104` là hoán vị của Mã `0102` — khớp 100% ảnh đáp án FlashStudy!)*

| Hạng mục kiểm chứng | Bài toán (`0101` / `0102–0104`) | Kết quả Python (`SymPy/SciPy/Fraction`) | Kết quả Wolfram Cloud (`WolframLanguageEvaluator`) | Khớp Đáp án Sở & FlashStudy |
| :--- | :--- | :--- | :--- | :---: |
| **`0101` II.Q3d** | $\min_{M\in(Oxy)} (MA^2+MB^2+MC^2)$ với $A(2;1;-1),B(0;3;2),C(4;-1;5)$ | `46` (`GA^2+GB^2+GC^2=34`, $3z_G^2=12$) | `{{46, {x -> 2, y -> 1}}}` | **PASS** (đề nói `34` $\Rightarrow$ **Sai**) |
| **`0101` II.Q4** | Lượng điện `[100;350)`, $n=40$; giảm 20% lượng điện | $R=250$, $\Delta_Q=82{,}5$, $s^2=3118{,}75$; $s^2_{\text{mới}}=0{,}64s^2$ (giảm 36%) | Đồng nhất ($\text{Var}(kX)=k^2\text{Var}(X)$) | **PASS** (`Đ – Đ – Đ – S`) |
| **`0101` III.4** | Thủy triều $h(t)=-\frac{t^3}{432}+\frac{t^2}{24}+\frac{1}{2}$ ($0\le t\le 12$), hỏi $\max h'(t)$ bằng **cm/giờ** | `0,25 m/h = 25 cm/giờ` (tại $t=6$) | `25` | **PASS** (`25`) |
| **`0101` III.5** | Tứ diện gần đều `40–50–60 cm`, hàn `MA+MB+MC+MD` min | $\sqrt{2(40^2+50^2+60^2)} = \sqrt{15400} \approx 124{,}10$ | `124.096736...` | **PASS** (`124`) |
| **`0101` III.6** | Drone $A(78;4;25) \to M\in OQ\to B(58;144;9)$, $Q(60;80;0)$ | $145{,}7258$ (tại $t=1180/53$) | `2 Sqrt[5309] ≈ 145.72577` | **PASS** (`146`) |
| **`0102/0104` III.4** | $h(t)=-\frac{t^3}{250}+\frac{3t^2}{50}+\frac{1}{2}$ ($0\le t\le 10$), hỏi **cm/giờ** | `0,30 m/h = 30 cm/giờ` (tại $t=5$) | `30` | **PASS** (`30`) |
| **`0102/0104` III.5** | Tứ diện gần đều `50–60–70 cm` | $\sqrt{2(50^2+60^2+70^2)} = 20\sqrt{55} \approx 148{,}32$ | `148.323970...` | **PASS** (`148`) |
| **`0102/0104` III.6** | Drone $A(62;16;30)\to M\in OQ\to B(65;145;12)$, $Q(45;60;0)$ | $136{,}3598$ (tại $t=640/29$) | `3 Sqrt[2066] ≈ 136.35982` | **PASS** (`136`) |

---

## 3. Tinh hoa Dạng bài Mới từ THPT Gia Định (`SỐ 01, 02, 03, 09, 10` — Đã kiểm chứng kép)

1. **Cực trị hiệu 2 môđun kết hợp phản xạ mặt phẳng (`Gia Định SỐ 10 — III.5`):**
   - $T = \big|\,|\overrightarrow{MA}+2\overrightarrow{MB}| - |4\overrightarrow{MC}-\overrightarrow{MD}|\,\big| = 3|MI_1 - MI_2|$ với $I_1(1;-2;8)$ và $I_2(2;6;-4)$ **nằm khác phía** $(Oxy)$.
   - **Bẫy chết người:** Nếu lấy thẳng $3\cdot I_1I_2$ thì dấu bằng đòi $M = I_1I_2 \cap (Oxy)$ phải nằm **ngoài** đoạn $I_1I_2$ (bất khả thi vì $z_{I_1}\cdot z_{I_2} < 0$!). Phải **lấy đối xứng** $I_2 \to I_2'(2;6;4)$ để đưa $I_1, I_2'$ về **cùng phía** $(Oxy)$, khi đó $T_{\max} = 3 I_1I_2' = 3\sqrt{1+64+16} = \mathbf{27}$ (`Python: 27.0000` | `Wolfram NMaximize: 27.0000`).
2. **Khoảng cách ngắn nhất (chiếc cầu) nối 2 nhánh hàm phân thức bậc 2/bậc 1 (`Gia Định SỐ 10 — III.3`):**
   - Tìm tham số từ cực trị $(1;3) \Rightarrow y = \frac{x^2+x-8}{x-3}$. Tối ưu $AB = \sqrt{(u-v)^2 + (f(u)-f(v))^2}$ với $u<3<v$ cho $d_{\min} \approx 8{,}7895$ đơn vị ($10\text{ m/đv}$) $= \mathbf{87{,}9\text{ m}}$ (`Python: 87.8947` | `Wolfram: 87.8947`).
3. **Tổng 2 môđun quy về $k(MG+MD)$ qua phản xạ $(Oxy)$ (`Gia Định SỐ 09 — III.5`):**
   - $\left|\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}\right| + 3\left|\overrightarrow{MD}\right| = 3(MG+MD)$; đối xứng khi $z_G\cdot z_D > 0$.
4. **Hộp/máng/bồn cầu/nón tối ưu (`SỐ 01 III.2–3`, `SỐ 02 III.2–3`, `SỐ 03 III.3`, `SỐ 10 III.2`):**
   - Máng thoát nước hình thang cân đáy $10$, bên $10$, góc nghiêng $\theta$: $S(\theta) = 100(1+\cos\theta)\sin\theta$ đạt max tại $\theta = 60^\circ \Rightarrow S_{\max} = 75\sqrt{3} \approx \mathbf{130\text{ cm}^2}$.
   - Thuế kinh doanh **10% trên doanh thu** (`SỐ 10 II.3`): $L(x) = 0{,}9\cdot B(x) - C(x)$ (lưu ý `SỐ 10 II.3b` ghi $256x$ tức cộng $250+6$ mà **quên trừ 10% thuế** $25x \Rightarrow$ mệnh đề b **Sai**, phải là $231x$!).
5. **Thống kê biểu đồ cột Histogram tìm $Q_1$ (`SỐ 10 — III.6`) & Bài toán ngược / tỷ lệ giảm % phương sai (`QN II.4d`):**
   - Quy tắc vàng: nhân toàn bộ giá trị với $k = 1-r \Rightarrow \bar{x}, R, \Delta_Q, s$ đều nhân $k$ (giảm $r$), nhưng **phương sai $s^2$ nhân $k^2$** (giảm $1 - k^2$, **KHÔNG** giảm $r$!).

---

## 4. Tác động Trực tiếp lên Sản phẩm Mới (`Batch 4: 111–113`, `Đề Ôn Tập`, `Đề Chuẩn Gốc 114/0101`)
1. Xuất bản nguyên vẹn **Đề chuẩn gốc Sở GD&ĐT Quảng Ninh (`114` — Mã gốc `0101`)** kèm bảng đáp án 24 mã và phân tích song song `0102/0104`.
2. Xuất bản **01 Đề Ôn Tập Trọng Điểm (`03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217`)** phủ toàn bộ tinh hoa + phản bẫy của cả 2 nguồn mới.
3. Xuất bản **03 Đề Thi Thử Mới (`111`, `112`, `113`)** chuẩn **100% Ma trận Sở TP.HCM** nhưng thiết kế bài toán gốc mới kế thừa trực tiếp toàn bộ cấu trúc phân loại của Quảng Ninh 16/12/2026 & Gia Định 26–27 (0% trùng lặp với `101–110`).
