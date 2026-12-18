# 02_TREND_AND_PREDICTION — PHÂN TÍCH TẦN SUẤT & TIÊN TRI DẠNG BÀI TRỌNG TÂM (TOÁN 12 HK1 — TP.HCM / BR-VT 2026–2027)

> **Cơ sở định lượng:** Giao điểm của **Ma trận PDF gốc (`S00`, `VERIFIED_PDF`)** $\cap$ **10 nguồn đề thực tế 2025–2027 đã đọc cấu trúc chi tiết từng câu (`S01, S02, S03, S05, S06, S08, S09, S10, S11, S12, S13`)** cùng đối chứng chéo trên 30 nguồn (`knowledge_base/MASTER_CORPUS_CATALOG.md`).
> **Quy ước nhãn bằng chứng:** `VERIFIED_PDF` (bắt buộc trong Ma trận gốc) | `CORROBORATED` (tần suất thực tế trên nhiều đề độc lập 2025–2027) | `HYPOTHESIS` (dự báo đột phá / biến thể mới).

---

## 1. Nhận diện Đặc thù "Phong cách Ra đề" Sở GD&ĐT TP.HCM & Khu vực BR-VT (2026–2027)

1. **Bám sát 100% cấu trúc định danh câu của Ma trận (`VERIFIED_PDF` + `CORROBORATED` từ S01, S02, S03):**
   - Khác với một số tỉnh còn chia 4 phần kèm Tự luận (Hà Tĩnh, Đà Nẵng), TP.HCM (gồm khu vực BR-VT như THPT Nguyễn Du – BRVT, Phan Chu Trinh, Thủ Đức, Marie Curie) triển khai đồng bộ **100% trắc nghiệm 3 phần — 90 phút — 34 lệnh hỏi**.
   - Đặc biệt, đề thi thử **Phan Chu Trinh TP.HCM (13/12/2026 — S02)** khớp **từng vị trí câu hỏi** với Ma trận `S00`: `C1–C10` toàn bộ NB theo thứ tự Chương I → II → III; `C11 (TH, Ch1)`, `C12 (TH, Ch2)`.
2. **Trọng tâm "Chuyển dịch sang Ngữ cảnh Thực tế" ở Phần II (Câu 2, 3, 4) và Phần III (`C2, C3, C5, C6`) (`CORROBORATED`):**
   - **Chương I (5,0đ — 50% đề):** Hàm phân thức bậc 2/bậc 1 (`y = (ax²+bx+c)/(dx+e)`) trở thành "ngôi sao" mới của GDPT 2018 (xuất hiện ở **9/10** đề đọc toàn văn vì kiểm tra đồng thời cực trị, tiệm cận xiên và tâm đối xứng). Tối ưu thực tế kinh tế (lợi nhuận có thuế, chi phí trung bình, hàm cầu–giá bán) và tối ưu hình học (hộp/bể không nắp, rào đất, đường ống, cổng parabol) chiếm **100%** ở vị trí `TLN C2–C3`.
   - **Chương II (2,75đ — 27,5% đề):** Không dừng ở tính tọa độ thuần túy; Phần II (`Câu 3`) và Phần III (`C5 VDC`) chuyển hẳn sang **mô hình hóa 3D thực tế** (căn phòng, đèn chùm/lực căng 3–4 sợi cáp, radar theo dõi máy bay/drone, tàu biển) và **cực trị tâm tỉ cự** ($|\vec{MA}+k\vec{MB}+m\vec{MC}|_{\min}$ hoặc $MA^2+kMB^2$ với $M \in (Oxy)$ hoặc trục tọa độ).
   - **Chương III (2,25đ — 22,5% đề):** Không ra câu VD/VDC (0 điểm VD/VDC theo `S00`), nhưng cài **bẫy định nghĩa cực hiểm** ở mức NB/TH (nhóm đầu/cuối tần số bằng 0 khi tính $R$, so sánh độ đồng đều giữa 2 lớp/2 nhóm khán giả/2 danh mục đầu tư bằng $s$ và $\Delta_Q$, sai số làm tròn trung gian ở `TLN C6`).

---

## 2. Bảng Xếp hạng Xác suất Xuất hiện theo Từng Ô Ma trận

*Ký hiệu cột Tần suất: số đề có xuất hiện dạng bài tương ứng trên nhóm `N = 10` bộ đề chi tiết 2025–2027 (`S01, S02, S03, S05, S08, S09, S10, S11, S12, S13`).*

| Ô Ma trận & Vị trí cứng | Dạng bài / Mô-típ trọng tâm | Tần suất quan sát (`N=10`) | Xác suất ra đề | Nhãn bằng chứng | Ghi chú bám sát KNTT Toán 12 |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **1.1** (`C1, C2 NB`; `C11 TH`; ý trong `Đ/S 1–2`) | Đọc khoảng ĐB/NB & điểm cực trị từ BBT / đồ thị $f(x)$ hoặc $f'(x)$ | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `C1` đọc đơn điệu, `C2` phân biệt điểm cực trị ($x_0$) vs giá trị cực trị ($y_{CT}$) |
| **1.1** (`C11 TH`) | Tính giá trị biểu thức cực trị ($x_1+x_2$, $y_{CĐ}-y_{CT}$, khoảng cách $AB$ giữa 2 điểm cực trị) của hàm bậc 3 hoặc bậc 2/bậc 1 | 9/10 (90%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | Bẫy nhầm tọa độ $x$ với tung độ $y$ |
| **1.2** (`C3 NB`; ý `Đ/S 1–2`) | Đọc GTLN/GTNN trên đoạn $[a;b]$ từ BBT hoặc đồ thị | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | Bẫy hỏi tại $x_0$ thay vì giá trị $M, m$ |
| **1.3** (`C4 NB`; `TLN C1 TH`) | Tiệm cận đứng/ngang/xiên từ BBT hoặc công thức; tìm tham số $m$ (hoặc hệ số $a, b$ của tiệm cận xiên $y=ax+b$) | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | Đặc trưng GDPT 2018: **tiệm cận xiên** (tỉ lệ 9/10 đề) |
| **1.4** (`C5 NB`; `Đ/S 1`) | Nhận dạng đồ thị/BBT hàm bậc 3, nhất biến, bậc 2/bậc 1; khảo sát toàn diện hàm phân thức bậc 2/bậc 1 (tâm đối xứng, cực trị, GTLN trên đoạn) | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `Câu 1 Đ/S` xác suất rất cao rơi vào hàm bậc 2/bậc 1 hoặc bậc 3 có tham số/đồ thị |
| **1.4 + 1.1 + 1.2** (`Đ/S 2`; `TLN C2 VD`, `C3 VDC`) | **Tối ưu thực tế kinh tế** (lợi nhuận sau thuế, hàm cầu $p(x)$, chi phí trung bình $\overline{C}(x)$) & **Tối ưu hình học/vật lý** (bể/hộp không nắp, kéo cáp qua sông, rào đất, cổng parabol, nồng độ thuốc, vận tốc) | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `TLN C2 (VD)` thường là kinh tế/chuyển động; `TLN C3 (VDC)` kết hợp hình học tối ưu |
| **2.1** (`C6 NB`; ý `3a NB`) | Quy tắc hình hộp, quy tắc 3 điểm/trung điểm/trọng tâm tứ diện; góc & tích vô hướng trong hình lập phương / tứ diện đều | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `C6` gần như chắc chắn là hình hộp hoặc góc vectơ trong lập phương |
| **2.2** (`C7 NB`; ý `3b NB, 3c TH`; `TLN C4 TH`) | Tọa độ điểm/vectơ qua $\vec{i},\vec{j},\vec{k}$, hình chiếu lên trục/mặt phẳng tọa độ, đối xứng; tìm đỉnh thứ 4 hình bình hành, trọng tâm, chia đoạn thẳng theo tỉ số, ba điểm thẳng hàng | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `TLN C4 (TH)` hay gài điều kiện hình bình hành / trực tâm / điểm thuộc trục $Ox, Oy, Oz$ hoặc vị trí máy bay chuyển động thẳng đều |
| **2.3** (`C12 TH`; ý `3d VD`) | Độ dài vectơ, tích vô hướng, vuông góc, góc $\cos(\vec{u},\vec{v})$ bằng tọa độ; ứng dụng 3D thực tế (căn phòng, đèn chùm/lực căng dây, drone/khinh khí cầu) | 9/10 (90%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `Câu 3 Đ/S` đặc trưng TP.HCM: gắn hệ trục $Oxyz$ vào phòng học / mái nhà / sân bay / hệ cáp treo |
| **2.3** (`TLN C5 VDC`) | **Cực trị độ dài tổng/hiệu vectơ** ($|\vec{MA}+k\vec{MB}+m\vec{MC}|_{\min}$ với $M \in (Oxy)$ hoặc trục tọa độ) HOẶC **mô hình hóa 3D** (khoảng cách min 2 máy bay/tàu, lực căng 3–4 sợi cáp không gian, tổng độ dài dây cáp min qua đối xứng) | 9/10 (90%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `S00` ghi đích danh: *"Bài toán thực tiễn, mô hình hóa. Cực trị độ dài tổng/hiệu vectơ trong không gian Oxyz"* |
| **3.1** (`C8, C9 NB`; ý `4a, 4b, 4c`) | Cỡ mẫu $n$, giá trị đại diện $x_i$, khoảng biến thiên $R$ (bẫy nhóm tần số 0), nhóm chứa $Q_1, Q_3$, tính chính xác $Q_1, Q_3, \Delta_Q$ | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | Bắt buộc xuất hiện ở `C8, C9` và phần lớn `Câu 4 Đ/S` |
| **3.2** (`C10 NB`; ý `4d TH`; `TLN C6 TH`) | Công thức/ý nghĩa $s^2, s$; tính $s$ từ $s^2$ (và ngược lại); so sánh độ đồng đều của 2 mẫu số liệu ghép nhóm; tính $s^2$ hoặc $s$ / $\Delta_Q$ làm tròn ở `TLN C6` | 10/10 (100%) | **HIGH** | `VERIFIED_PDF` + `CORROBORATED` | `C10 NB` thường hỏi $s = \sqrt{s^2}$ hoặc ý nghĩa rủi ro/đồng đều; `TLN C6` tính $\Delta_Q$ hoặc $s$ |
| **Biến thể phụ (1.1–1.4)** | Biện luận số nghiệm $f(x)=m$ / tiếp tuyến / hàm chứa căn có tiệm cận ngang 2 phía | 4/10 (40%) | **MEDIUM** | `CORROBORATED` | Có thể xuất hiện làm 1 ý trong `Câu 1 Đ/S` hoặc `TLN C1` |
| **Biến thể phụ (2.3)** | Tích có hướng / thể tích tứ diện bằng tọa độ | 1/10 (10%) | **LOW** | `HYPOTHESIS` | **Tránh lạm dụng** vì không yêu cầu trong HK1 KNTT; giữ nguyên phạm vi tích vô hướng & độ dài |

---

## 3. Các Điểm rơi Đột phá (High-Impact Differentiators — 2026–2027)

1. **"Ngụy trang" bài toán đại số thuần thành bài toán liên môn thực tế (`CORROBORATED` + `HYPOTHESIS`):**
   - Thay vì hỏi trực tiếp *"Tìm GTLN của $f(x) = -2x^2 + 60x - 300$"*, đề TP.HCM 2026–2027 bọc trong bối cảnh **doanh nghiệp thu thuế theo sản phẩm**, **giá vé tour du lịch giảm theo số khách vượt ngưỡng**, **nồng độ thuốc/chất gây ô nhiễm $C(t) = \frac{at}{t^2+b}$**, **chi phí kéo cáp điện/ống nước xuyên sông (chi phí dưới nước đắt gấp $k$ lần trên bờ)**, hoặc **thiết kế bao bì/bể chứa tiết kiệm vật liệu**.
   - Trong Chương II, thay vì cho sẵn tọa độ $A, B, C$ khô khan, đề cho **bản vẽ căn phòng / nhà kính / trạm radar hàng hải Vũng Tàu – Côn Đảo / hệ 3 dây cáp treo đèn chùm / 2 UAV giao hàng** buộc thí sinh tự đọc tọa độ từ hình vẽ 3D rồi mới tính góc, lực căng hoặc cực trị tâm tỉ cự.
2. **Tích hợp 2 tầng tư duy trong 1 câu Đúng/Sai (`CORROBORATED` từ S01, S02, S05, S09):**
   - `a), b)` (NB): kiểm tra đọc dữ kiện trực tiếp / công thức cơ bản (gỡ điểm 0,25đ).
   - `c)` (TH): yêu cầu tính toán 1–2 bước (tiệm cận xiên, trung bình, tứ phân vị, tích vô hướng).
   - `d)` (TH/VD): yêu cầu kết luận định tính từ số liệu (`lớp A đồng đều hơn lớp B`), hoặc tối ưu 1 ẩn / điều kiện hình học nâng cao (góc nhọn–tù, điểm cực trị trên đoạn, tổng khoảng cách đến 2 tiệm cận).
3. **Bổ sung 4 Mũi nhọn Mới Xác thực từ 11 Tệp Nguồn Người dùng Nhập (`VERIFIED_PDF`, 15/12/2026):**
   - **Phân biệt Thuế trên Doanh thu vs Thuế trên Lợi nhuận (`S03 Thủ Đức 1202/1203/1205`, `S11 Phú Thọ`):** Thuế $r\%$ đánh trên doanh thu làm $L(x) = (1-r)R(x) - C(x)$ **dịch chuyển sản lượng tối ưu $x_{\text{opt}}$**; thuế đánh trên lợi nhuận $L_{\text{sau}} = (1-r)[R(x)-C(x)]$ **KHÔNG làm đổi $x_{\text{opt}}$**!
   - **Tiệm cận xiên có tham số $m$ (`U03`, `U05 Phần II`):** Điều kiện TCX song song / vuông góc / qua điểm / tạo tam giác diện tích $S$ / khoảng cách từ $O$ lớn nhất.
   - **Cực trị $Oxyz$ nâng cao (`S03 Thủ Đức`, `U07 Lê Hồng Phong`, `S11 Phú Thọ`):** Tổng hai môđun $\left|\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}\right|+3\left|\overrightarrow{MD}\right|$ (quy về phản xạ $3(MG+MD)$), chân đường vuông góc $H \in BC$ bằng tích vô hướng $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$, phạm vi radar mặt cầu $x^2+y^2+z^2 \le R^2$, trải phẳng cạnh $AM+MK$ (`Phú Thọ`).
   - **Chương III dạng Biểu đồ cột (Histogram) & Bài toán ngược tìm tần số ẩn (`S03 Thủ Đức 1204/1205`, `S13 Phạm Phú Thứ Đề 1–2`):** Đọc tần số trực tiếp từ cột histogram hoặc giải ngược tần số $x, (m,n)$ từ $\bar{x}$ / $Q_2$ trước khi tính $\Delta_Q$!

---

## 4. Top 12 Bẫy Tư duy Kinh điển Cần Khắc phục (Đã kiểm chứng từ Đề thật)

| # | Chương | Tên bẫy | Cơ chế sập bẫy của thí sinh | Nguồn đối chứng |
| :-: | :-: | :--- | :--- | :--- |
| 1 | I | **Điểm cực trị vs. Giá trị cực trị vs. Điểm cực trị của đồ thị** | Nhầm $x_{CĐ}$ với $y_{CĐ}$ hoặc nhầm tọa độ $(x_0; y_0)$. | `S01, S02, S03` |
| 2 | I | **Quên điều kiện mẫu khác $0$ khi xét đơn điệu / tiệm cận** | Kết luận hàm đồng biến trên $(-\infty; 1) \cup (1; +\infty)$ bằng dấu $\cup$ (SAI — phải dùng "và"); hoặc quên rút gọn nghiệm chung tử–mẫu khiến đếm thừa tiệm cận đứng! | `S02, S03, S11` |
| 3 | I | **Đồ thị $f'(x)$ giả dạng đồ thị $f(x)$** | Nhìn cực đại của đồ thị $f'(x)$ rồi kết luận đó là cực đại của $f(x)$ (thực tế phải nhìn giao điểm $f'(x)$ cắt trục $Ox$ và đổi dấu!). | `S02, S03` |
| 4 | I | **Quên kiểm tra nghiệm biên / điều kiện nguyên $x \in \mathbb{N}^*$ trong bài toán tối ưu** | Giải ra $x = 12{,}4$ sản phẩm rồi kết luận luôn mà quên so sánh $L(12)$ và $L(13)$, hoặc quên miền xác định $0 < x < x_{\max}$. | `S05, S12` |
| 5 | I | **Nhầm dấu hệ số $b$ trong tiệm cận xiên $y = ax + b$** | Chia đa thức sai dấu dư, đặc biệt với mẫu dạng $c - dx$ ($d > 0$). | `S01, S02` |
| 6 | II | **Nhầm góc giữa hai vectơ với góc giữa hai đường thẳng / hai cạnh tam giác** | Tính $(\overrightarrow{AB}, \overrightarrow{BC})$ trong tam giác đều bằng $60^\circ$ thay vì $120^\circ$ (quên đưa về chung gốc!). | `S02, S03, S11` |
| 7 | II | **Nhầm thứ tự đỉnh hình bình hành $ABCD$** | Dùng $\overrightarrow{AB} = \overrightarrow{CD}$ thay vì $\overrightarrow{AB} = \overrightarrow{DC}$ khi tìm đỉnh $D$. | `S03, S13` |
| 8 | II | **Đổi đơn vị tọa độ thực tế trong $Oxyz$ (km ↔ m, phút ↔ giờ)** | Vận tốc cho theo $\text{km/h}$ nhưng thời gian bay cho theo phút ($10$ phút $= \frac{1}{6}$ giờ), hoặc trục $Oz$ tính theo mét trong khi $Ox, Oy$ tính theo km. | `S01, S09` |
| 9 | II | **Bỏ quên điều kiện tổng hệ số tâm tỉ cự & trị tuyệt đối** | Trong $\left|\overrightarrow{MA} + k\overrightarrow{MB}\right| = |1+k|\cdot MI$, quên nhân hệ số $|1+k|$ vào độ dài $MI_{\min}$! | `S01, S02` |
| 10 | III | **Nhóm đầu / nhóm cuối có tần số bằng $0$ khi tính $R$** | Lấy $a_{k+1} - a_1$ máy móc mà không bỏ nhóm tần số $0$ ở hai đầu (bẫy kinh điển đề Marie Curie TP.HCM `S05`!). | `S05` (`FULL`) |
| 11 | III | **Dùng sai mẫu số $n-1$ thay vì $n$ cho $s^2$ (hoặc bấm nhầm $s_x$ thay vì $\sigma_x$ trên Casio)** | Chương trình GDPT 2018 (KNTT) định nghĩa phương sai mẫu ghép nhóm chia cho **$n$** (`\sigma_x^2` trên Casio fx-580VNX/880BTG), KHÔNG chia $n-1$! | `S05, S09, S10` |
| 12 | III | **Làm tròn số trung bình $\bar{x}$ ở bước trung gian & nhầm $s^2$ với $s$ ở `TLN C6`** | Làm tròn $\bar{x}$ sớm gây lệch chữ số hàng phần trăm của $s^2, s$; hoặc đề hỏi phương sai $s^2$ nhưng thí sinh điền độ lệch chuẩn $s$. | `S09, S10` |

---

## 5. Cập nhật Thực chiến sau Đề Thi Thật Sở Quảng Ninh (`16/12/2026`) & THPT Gia Định (`S31–S32`)

1. **Tứ diện gần đều $AB=CD=d_1, AC=BD=d_2, AD=BC=d_3$ (`S31 QN III.5`):** Đặt vào hình hộp chữ nhật kích thước $(a,b,c)$ với $a^2+b^2=d_1^2,\ b^2+c^2=d_2^2,\ c^2+a^2=d_3^2 \Rightarrow (MA+MB+MC+MD)_{\min} = 4R = \sqrt{2(d_1^2+d_2^2+d_3^2)}$, đạt tại tâm hình hộp $O \equiv G$.
2. **Biến đổi tỉ lệ dữ liệu ghép nhóm $x_i' = (1-r)x_i$ (`S31 QN II.4d`):** Khi mọi đầu mút/giá trị giảm $r\%$ ($r=20\%$ hoặc $25\%$), độ lệch chuẩn $s$ và khoảng tứ phân vị $\Delta_Q$ giảm $r\%$, nhưng **phương sai $s^2$ giảm $1-(1-r)^2$** (`36%` hoặc `43,75%`), **KHÔNG giảm $r\%$**.
3. **Đạo hàm tốc độ thực tế & bẫy đổi đơn vị `m/giờ -> cm/giờ` (`S31 QN III.4`):** Độ cao mực nước $h(t)$ tính bằng `m` nhưng hỏi tốc độ dâng lớn nhất $h'(t)_{\max}$ tính bằng **`cm/giờ`** ($\times 100$).
4. **Cực trị hiệu 2 môđun $\big|\,|\overrightarrow{MA}+k\overrightarrow{MB}| - |m\overrightarrow{MC}+n\overrightarrow{MD}|\,\big|_{\max}$ trên $(Oxy)$ (`S32 Gia Định SỐ 10 III.5`):** Quy về $|p\cdot MI_1 - q\cdot MI_2|$ (với $p=q$); nếu $I_1, I_2$ nằm **khác phía** $(Oxy)$, bắt buộc **lấy đối xứng** $I_2 \to I_2'$ về cùng phía để đạt dấu bằng thẳng hàng $M = I_1I_2' \cap (Oxy)$ với $\max = p\cdot I_1I_2'$.
5. **Khoảng cách ngắn nhất nối 2 nhánh hàm phân thức bậc 2/bậc 1 (`S32 Gia Định SỐ 10 III.3`):** Tìm tham số từ điểm cực trị rồi tối ưu $\sqrt{(u-v)^2 + (f(u)-f(v))^2}$ với $u < x_{\text{TCĐ}} < v$ (cặp tiếp tuyến song song tại $u, v$ đối xứng qua tâm đối xứng $I$!).

---

## 6. Cập nhật Thực chiến sau Đề Thi Thật Sở GD&ĐT Hà Nội (`18/12/2026` — `S33`)

1. **Tối ưu Thể tích Chóp cụt Tứ giác đều từ Ngân sách Chiều dài 12 Cạnh (`S33 Hà Nội III.5`):** Tổng $4(3x) + 4x + 4AA' = L \implies AA' = \frac{L}{4} - 4x$. Dùng hình thang vuông $OAA'O'$ với $OA - O'A' = x\sqrt{2}$ tìm $h^2 = AA'^2 - 2x^2$ trên miền $AA' > x\sqrt{2}$, sau đó tối đa hóa $V^2 \propto x^4 h^2$ (thay vì đạo hàm căn thức trực tiếp!).
2. **Mô hình Máy bay Chuyển động `t1 + t2` phút & Đài kiểm soát Cao độ lẻ (`S33 Hà Nội III.1`):** Dùng tỉ lệ vectơ $\overrightarrow{CD} = \frac{t_2}{t_1}\overrightarrow{BC}$ giữ nguyên hướng–tốc độ, và cẩn trọng cao độ đài $A(0;0;\frac{h}{1000})$ theo đơn vị $\text{km}$.
3. **Lăng trụ Đứng $ABC.A'B'C'$ Gắn Trục $Oxyz$ & Góc Trọng tâm (`S33 Hà Nội II.3`):** Khác với hình hộp phòng học quen thuộc ở TP.HCM/QN, Hà Nội gắn $Oxyz$ vào **lăng trụ đứng đáy tam giác vuông**, kiểm tra tốc độ tính trọng tâm $\triangle A'BC$ và $\cos(\overrightarrow{AG}, \overrightarrow{AB'})$.
4. **Cặp Bẫy Mệnh đề Đúng/Sai Tinh vi (`S33 Hà Nội II.1d & II.2b`):** Phân biệt **dấu `>` vs `≥`** tại giá trị cực đại ($\max P = 550 \Rightarrow$ *"có thể lớn hơn 550"* là **SAI**) và phân biệt **trung điểm lớp `[500;502) -> 501`** với **đầu mút trái `500`**.
