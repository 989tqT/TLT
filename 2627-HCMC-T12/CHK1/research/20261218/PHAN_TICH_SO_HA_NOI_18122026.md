# PHÂN TÍCH CHUYÊN SÂU: ĐỀ THI THẬT SỞ GD&ĐT HÀ NỘI (18/12/2026 — MÃ 1205 & 24 MÃ 1201–1224)

> **Ngày cập nhật:** `2026-12-18`
> **Nguồn xác thực trực tiếp (`FULL CONTENT INSPECTED`):**
> - **Đề kiểm tra Định kỳ Cuối Học kỳ I Toán 12 — Sở GD&ĐT Hà Nội (`18/12/2026`):** Toàn văn **Mã đề `1205`** (`04` trang gốc, tr. 1–4), **Bảng đáp án chính thức 24 mã đề `1201–1224`** của Sở GD&ĐT Hà Nội (tr. 5), và lời giải tham khảo đối chứng (tr. 6–9).
> - **Kiểm chứng toán học:** Toàn bộ câu hỏi định lượng, đồ thị, bất đẳng thức miền xác định và đáp án 24 mã đã được kiểm chứng song song bằng **Python (`SymPy` / `Fraction`) + Wolfram Cloud MCP (`WolframLanguageEvaluator`)** — kết quả khớp **`100% PASS`**.

---

## 1. Đối chiếu Kiến trúc 3 Sở Trọng điểm (Hà Nội 18/12 vs. Quảng Ninh 16/12 vs. TP.HCM `00_MATRIX_SPEC.md`)

| Tiêu chí | Sở GD&ĐT Hà Nội (`18/12/2026` — `1205`) | Sở GD&ĐT Quảng Ninh (`16/12/2026` — `0101`) | Chuẩn Ma trận TP.HCM (`00_MATRIX_SPEC.md`) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc QĐ 764** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** | 12 TN (`3,0đ`) + 4 Đ/S (`4,0đ`) + 6 TLN (`3,0đ`) = **90 phút** |
| **Chương I (Đạo hàm & Hàm số)** | `5 TN + 2 Đ/S + 2 TLN` = **`4,25 đ` (42,5%)** *(hoặc `4,25–4,75đ` tính theo phân loại bài)* | `4 TN + 1 Đ/S + 2 TLN` = **`3,00 đ` (30,0%)** | `6 TN + 2 Đ/S + 3 TLN` = **`5,00 đ` (50,0%)** |
| **Chương II (Vectơ & $Oxyz$)** | `4 TN + 1 Đ/S + 3 TLN` = **`3,50 đ` (35,0%)** *(gồm `II.3` + `III.1, 4, 6`)* | `6 TN + 2 Đ/S + 3 TLN` = **`5,00 đ` (50,0%)** | `3 TN + 1 Đ/S + 2 TLN` = **`2,75 đ` (27,5%)** |
| **Chương III (Thống kê ghép nhóm)** | `3 TN + 1 Đ/S + 0 TLN` = **`1,75 đ` (17,5%)** *(không đặt vào Phần III)* | `2 TN + 1 Đ/S + 1 TLN` = **`2,00 đ` (20,0%)** | `3 TN + 1 Đ/S + 1 TLN` = **`2,25 đ` (22,5%)** |
| **Bài tối ưu hình học nổi bật** | **Chóp cụt tứ giác đều dựng từ đoạn dây thép `280 cm` (tổng 12 cạnh)** | Tứ diện gần đều hàn 4 thanh + Drone mặt biển $\Delta$ | Bể/máng/cổng parabol + Tâm tỉ cự phản xạ $(Oxy)$ |
| **Cơ chế phân đề 24 mã** | **Cùng 1 ngân hàng** tráo thứ tự câu & đáp án cho cả `1201–1224` (tất cả 24 mã có **cùng tập TLN `{2, 3, 10, 18, 20, 258}`** và cùng 4 chuỗi Đ/S `{ĐĐĐS, ĐSĐĐ, ĐSĐS, ĐSSĐ}`!) | Chia 2 ngân hàng A (lẻ `0101–0123`) & B (chẵn `0102–0124`) | 10 đề cũ (`101–110`), Batch 4 QN (`111–114`), Batch 5 HN (`115–116`) |

> **Phát hiện chiến lược từ 3 Sở (`16–18/12/2026`):**
> - **Điểm chung tuyệt đối:** Cả Hà Nội, Quảng Ninh và TP.HCM đều dùng đúng form `12 TN + 4 Đ/S + 6 TLN` (`90 phút`), đều đánh mạnh vào **hàm phân thức bậc 2/bậc 1 có tiệm cận xiên** (từ đọc đồ thị tìm `m+n` đến bài toán kinh tế), **mẫu số liệu ghép nhóm** (bẫy giá trị đại diện/tính chất phương sai/khoảng tứ phân vị), và **$Oxyz$ thực tế / lăng trụ đứng**.
> - **Điểm mới riêng của Sở Hà Nội (`18/12/2026`):**
>   1. **Chóp cụt tứ giác đều với ngân sách chiều dài `12` cạnh dây thép (`III.5`):** Học sinh phải lập đúng phương trình `4·3x + 4x + 4AA' = 280` $\Rightarrow AA' = 70 - 4x$, dùng hình thang vuông $OAA'O'$ tính $h = \sqrt{(70-4x)^2 - 2x^2} = \sqrt{14(x^2 - 40x + 350)}$ trên miền $0 < x < 20 - 5\sqrt{2}$, và tối ưu $V = \frac{13}{3}x^2 h$ bằng cách đạo hàm $g(x) = x^4(x^2-40x+350)$.
>   2. **Máy bay bay thẳng đều theo tỉ lệ thời gian `5 phút + 2 phút` & đài kiểm soát có cao độ `3/100 km` (`III.1`):** Gài hai bẫy liên hoàn: tỉ lệ vectơ $\overrightarrow{CD} = \frac{2}{5}\overrightarrow{BC}$ (không đổi đơn vị sai) và cao độ đài kiểm soát là $30\text{ m} = \frac{3}{100}\text{ km}$ (nếu quên thành `0` sẽ lệch số thập phân trước khi làm tròn!).
>   3. **Bẫy bất đẳng thức chặt ở `II.1d` (`> 550` vs `max = 550`):** $\max_{[0;150]} P(x) = P(100) = 550$, nên khẳng định *"có thể **lớn hơn** $550$ triệu đồng"* là **SAI**.
>   4. **Bẫy giá trị đại diện ghép nhóm ở `II.2b`:** Viết giá trị đại diện của `[500; 502)` là `500` (lấy đầu mút trái thay vì trung bình cộng `501`) $\Rightarrow$ **SAI**.

---

## 2. Bảng Kiểm chứng Song song Python + Wolfram Cloud MCP (`Mã 1205`)

| Câu (`Mã 1205`) | Mô tả bài toán gốc Hà Nội (`18/12/2026`) | Kết quả Python (`SymPy / Fraction`) | Kết quả Wolfram Cloud (`WolframLanguageEvaluator`) | Đáp án Sở Hà Nội (`tr. 5`) |
| :--- | :--- | :--- | :--- | :---: |
| **`I.1 – I.12`** | Đọc ĐB/NB, $R=80-30=50$, $\min_{[-1;2]}$ tại $x=0$, $y_{\text{CT}}=3$, $\overrightarrow{BC}=\overrightarrow{B'C'}$, $s=\sqrt{0,25}=0,5$, $\Delta_Q=Q_3-Q_1$, $M(2;3;-1)$, $\vec{a}-\vec{b}=(1;2;1)$, TCX $y=x+1$, $I(1;-1;3)$, TCĐ $x=1$ | Khớp 12/12 mệnh đề | Đồng nhất | **`B C C A B C D D C B B A`** (`PASS`) |
| **`II.1`** | $R(x)=40x$, $C(x)=0,0005x^3+0,015x^2+22x+600$ ($0\le x\le 150$) | $P(100) = 550$ (max) | `{550., {x -> 100.}}` | **`Đ – Đ – Đ – S`** (`PASS`) |
| **`II.2`** | `50` gói cà phê `[496;498):2 .. [506;508):3` | $\bar{x} = 502,24$; $s^2 = 5,4224 < 5,5$ | `mean = 502.24`, `var = 5.4224` | **`Đ – S – Đ – S`** (`PASS`) |
| **`II.3`** | Lăng trụ đứng `ABC.A'B'C'` vuông $A$, $AB=6, AC=3, AA'=3$, $G$ trọng tâm $\triangle A'BC$ | $G(2;1;1)$, $\cos(\overrightarrow{AG},\overrightarrow{AB'}) = \frac{15}{\sqrt{6}\sqrt{45}} = \frac{\sqrt{30}}{6}$ | `Sqrt[5/6]` | **`Đ – S – Đ – Đ`** (`PASS`) |
| **`II.4`** | $y = \frac{x+1}{x-5}$ | $y' = \frac{-6}{(x-5)^2} < 0$ trên từng khoảng $\mathbb{R}\setminus\{5\}$ | Khớp giải tích | **`Đ – S – S – Đ`** (`PASS`) |
| **`III.1`** | Máy bay $B(240;250;8) \xrightarrow{5'} C(170;225;8) \xrightarrow{2'} D(142;215;8)$, đài $A(0;0;3/100)$ | $AD = \sqrt{66452{,}5209} \approx 257{,}7839$ | `257.7838647` | **`258`** (`PASS`) |
| **`III.2`** | $f'(x) = x(x^2-25) = x(x-5)(x+5)$ | $3$ điểm cực trị ($-5; 0; 5$) | `3` | **`3`** (`PASS`) |
| **`III.3`** | Đồ thị $y=\frac{x^2-x+m}{x-n}$ có TCĐ $x=1$ và qua $(0;-1)$ | $n=1, m=1 \implies m+n=2$ | `2` | **`2`** (`PASS`) |
| **`III.4`** | Tứ diện $OA=OB=OC=6$ đôi một vuông góc, $M$ trung điểm $AC$; tính $\overrightarrow{OA}\cdot\overrightarrow{BM}$ | $\frac{1}{2}OA^2 = 18$ | `18` | **`18`** (`PASS`) |
| **`III.5`** | Chóp cụt tứ giác đều, $12$ cạnh $=280\text{ cm}$, $a_{\text{lớn}}=3x, a_{\text{nhỏ}}=x$ | $g'(x)=2x^3(x-10)(3x-70) \implies x_{\text{opt}}=10$ | `10` | **`10`** (`PASS`) |
| **`III.6`** | $\vec{u}=(1;1;2)$ cùng phương $\vec{v}=(2;y;z)$ | $y=2, z=4 \implies y^2+z^2 = 20$ | `20` | **`20`** (`PASS`) |

---

## 3. Tích hợp vào Hệ thống `2627-HCMC-T12/CHK1`
1. **Đề Chuẩn Gốc Chính thức Sở GD&ĐT Hà Nội (`17_DE_CHUAN_GOC_HA_NOI_115.md` / `T12-CHK1-20261218-115`):** Giữ nguyên 100% nội dung `ĐỀ CHÍNH THỨC` `Mã 1205`, tái dựng 7 hình vẽ vector chuẩn `300 DPI` (`fig_hn1205_*`) kèm bảng đáp án đầy đủ `1201–1224`.
2. **Đề Dự đoán Hội tụ 3 Sở (`18_DE_THI_THU_116.md` / `T12-CHK1-20261218-116`):** Khớp 100% Ma trận Sở TP.HCM (`5,00đ + 2,75đ + 2,25đ`), kết hợp tinh hoa phân loại của Hà Nội (chóp cụt 12 cạnh `336 cm`, lăng trụ đứng $Oxyz$, máy bay `4+3` phút), Quảng Ninh (bẫy co giãn phương sai `20%`) và TP.HCM/Gia Định (thuế 10% doanh thu, cầu nối 2 nhánh, hiệu 2 môđun phản xạ $(Oxy)$, bài toán ngược tìm tần số ẩn từ $\bar{x}$).
