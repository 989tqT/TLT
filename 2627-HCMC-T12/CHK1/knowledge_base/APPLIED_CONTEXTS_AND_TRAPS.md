# APPLIED_CONTEXTS_AND_TRAPS — KHO NGỮ CẢNH THỰC TẾ & 12 BẪY TƯ DUY KINH ĐIỂN (TOÁN 12 HK1 — KNTT)

> Hợp nhất từ `00_ground_truth/00_MATRIX_SPEC.md` (`VERIFIED_PDF`) và 30 nguồn đề 2024–2027 (`knowledge_base/MASTER_CORPUS_CATALOG.md`, `CORROBORATED`).

---

## 1. Danh mục Ngữ cảnh Thực tế Tần suất Cao (2025–2027)

| Nhóm mạch kiến thức | Ngữ cảnh thực tế phổ biến trong đề TP.HCM / BR-VT | Mô hình toán học lõi | Yêu cầu kiểm soát biên & đơn vị |
| :--- | :--- | :--- | :--- |
| **Ch. I — Kinh tế** | Doanh thu & lợi nhuận sau thuế, định giá tour du lịch/căn hộ, chi phí trung bình sản xuất | $R(x)=x\cdot p(x)$, $L(x)=R(x)-C(x)-tx$, $\overline{C}(x)=\frac{C(x)}{x}$ | $x > 0$ (kiểm tra $x\in\mathbb{N}^*$ nếu là số sản phẩm/khách); phân biệt hỏi **giá bán $p$** vs **sản lượng $x$** |
| **Ch. I — Kĩ thuật & Hình học** | Kéo cáp quang/ống nước qua sông, gấp hộp/xây bể không nắp, khung kính cổng Parabol, cửa sổ vòm Norman, cứu hộ bãi biển | $T(x)=c_1\sqrt{x^2+d^2}+c_2(L-x)$; $V(x)=x(a-2x)(b-2x)$; $S(x)=2x(h-kx^2)$ | Bắt buộc khóa miền vật lí $0 < x < x_{\max}$ (đặc biệt khi cạnh $a-2x>0$) |
| **Ch. I — Y-Sinh & Chuyển động** | Nồng độ thuốc trong máu $C(t)=\frac{kt}{t^2+a}$, vận tốc/gia tốc tàu cao tốc hoặc chất điểm | $v(t)=s'(t)$, $a(t)=v'(t)$, TCN $y=\lim_{t\to+\infty}C(t)=0$ | $t \ge 0$; kiểm tra đơn vị giây/phút/giờ |
| **Ch. II — Oxyz 3D Thực tế** | Phòng học/hội trường hình hộp, radar theo dõi máy bay, 2 UAV bay thẳng đều, trạm tiếp sóng trên $(Oxy)$, hệ 3–4 dây cáp treo đèn chùm/container | $\overrightarrow{P_1P_2}(t)$, $\sum \vec{F}_i + \vec{P} = \vec{0}$, tâm tỉ cự $\left|\sum\alpha_i\overrightarrow{MA_i}\right|=\left|\sum\alpha_i\right|MI$, đối xứng qua $(Oxy)$ | Đổi đơn vị trục (`10 m`, `100 m`, `km` $\leftrightarrow$ `m`); đổi phút $\leftrightarrow$ giờ; phân biệt góc với trần ngang ($\sin$) vs phương đứng ($\cos$) |
| **Ch. III — Thống kê Ghép nhóm** | Thời gian đi học 2 lớp, dây chuyền đóng gói hạt điều, doanh thu 2 cửa hàng, tốc độ gió Vũng Tàu, chiều cao cây/khối lượng nông sản | $R$, $Q_1, Q_3, \Delta_Q$, $\bar{x}$, $s^2=\frac{1}{n}\sum m_i(x_i-\bar{x})^2$, $s=\sqrt{s^2}$ | Bỏ nhóm tần số $0$ ở hai đầu khi tính $R$; chia **$n$** (KHÔNG chia $n-1$); không làm tròn $\bar{x}$ trung gian |

---

## 2. Danh mục 12 Bẫy Tư duy Kinh điển & Cách Phòng Tránh

1. **Điểm cực trị ($x_0$) vs Giá trị cực trị ($y_0$) vs Điểm cực trị của đồ thị ($(x_0; y_0)$):** Luôn gạch chân danh từ đứng trước "cực đại / cực tiểu".
2. **Dấu hợp $\cup$ trên khoảng đơn điệu:** Hàm gián đoạn tại $x_0$ không đồng biến trên $(-\infty; x_0) \cup (x_0; +\infty)$; phải dùng từ "và".
3. **Đồ thị $f'(x)$ giả dạng $f(x)$:** Số cực trị của $f(x)$ là số lần $f'(x)$ **cắt xuyên** $Ox$ (đổi dấu), KHÔNG tính điểm tiếp xúc (nghiệm bội chẵn).
4. **Đếm thừa tiệm cận đứng:** Phải kiểm tra tử số tại nghiệm mẫu $x_0$; nếu tử triệt tiêu cùng mẫu thì rút gọn trước khi kết luận TCĐ.
5. **Sai dấu tiệm cận xiên $y = ax + b$:** Khi chia đa thức với mẫu dạng $c - dx$, luôn đưa về dạng $-dx + c$ hoặc tính trực tiếp $b = \lim[f(x)-ax]$.
6. **Góc giữa hai vectơ nối đuôi nhau:** Phải tịnh tiến về chung gốc; $(\overrightarrow{AB}, \overrightarrow{BD}) = 180^\circ - \widehat{ABD}$ (ví dụ $135^\circ$ thay vì $45^\circ$ trong hình lập phương).
7. **Thứ tự đỉnh hình bình hành $ABCD$:** $ABCD$ là hình bình hành $\Leftrightarrow \overrightarrow{AB} = \overrightarrow{DC} \Leftrightarrow D = A + C - B$ (KHÔNG dùng $\overrightarrow{AB} = \overrightarrow{CD}$).
8. **Quên hệ số $|\sum \alpha_i|$ trong cực trị tâm tỉ cự:** $\left|\overrightarrow{MA} + 2\overrightarrow{MB} + \overrightarrow{MC}\right| = 4MI$ (phải nhân $4$ vào khoảng cách $d(I, (Oxy))$).
9. **Đổi đơn vị ẩn ở câu TLN Oxyz:** Đề cho hệ trục đơn vị $10\text{ m}$ hoặc $100\text{ m}$ nhưng hỏi đáp số theo **mét** $\Rightarrow$ phải nhân hệ số quy đổi cuối cùng!
10. **Bẫy nhóm tần số bằng $0$ khi tính $R$:** Gạch bỏ mọi nhóm có $m_i = 0$ ở đầu/cuối bảng trước khi lấy $u_{\text{cuối}} - u_{\text{đầu}}$.
11. **Nhầm mẫu số $n-1$ thay vì $n$ (và nhầm phím `sx` thay vì `σx` trên máy tính):** Chuẩn KNTT dùng $\sigma^2 x$ (chia $n$).
12. **Làm tròn $\bar{x}$ trung gian & nhầm hỏi $s^2$ với $s$ ở `TLN C6`:** Lưu nguyên giá trị phân số/biến nhớ $\bar{x}$, chỉ làm tròn ở kết quả cuối cùng sau khi kiểm tra kỹ đề hỏi $s^2$ hay $s$.
13. **Nhầm Thuế trên Doanh thu vs Thuế trên Lợi nhuận (`S03 Thủ Đức 1202/1203/1205`, `S11 Phú Thọ`):** Thuế $r\%$ trên doanh thu nhân $(1-r)$ vào $R(x)$ trước khi trừ $C(x)$; thuế $r\%$ trên lợi nhuận nhân $(1-r)$ vào $[R(x)-C(x)]$ (không làm thay đổi nghiệm $x_{\text{opt}}$).
14. **Quên trừ trọng lượng khung/bộ phận phụ trong bài toán lực 3D (`S13 Phạm Phú Thứ Đề 3 C18`):** Tổng lực nâng thẳng đứng $= P_{\text{xe}} + P_{\text{khung}}$, phải trừ $P_{\text{khung}}$ mới ra trọng lượng vật cần tìm.
15. **Đọc nhầm dấu tọa độ theo 4 hướng Đông – Tây – Nam – Bắc (`S13 Phạm Phú Thứ Đề 3 C21`):** Phải kiểm tra đúng hướng dương tia $Ox, Oy$ đề quy ước (ví dụ $Ox$ hướng Nam thì hướng Bắc có hoành độ âm!).
16. **Biểu đồ cột (Histogram) & Bài toán ngược tìm tần số ẩn ở Ch. III (`S03 Thủ Đức 1204/1205`, `S13 Phạm Phú Thứ Đề 1–2`):** Đọc đúng chiều cao từng cột trước khi cộng $n$; khi biết $Q_2$ hoặc $\bar{x}$, lập phương trình tìm đúng tần số ẩn $m, n$ rồi mới tính $\Delta_Q$ / $s$.
17. **Bẫy Kiểm tra Giá trị Ngoại lệ (`S16 Bùi Thị Xuân TP.HCM`):** Ngưỡng ngoại lệ là $x < Q_1 - 1{,}5\Delta_Q$ hoặc $x > Q_3 + 1{,}5\Delta_Q$ — bắt buộc tính đúng $Q_1, Q_3$ ghép nhóm trước khi kết luận một điểm có phải ngoại lệ hay không.
18. **Bẫy Vectơ Chỉ phương Chưa Chuẩn hóa trong Bài toán Vận tốc 3D (`S16 Bùi Thị Xuân TP.HCM`):** Khi máy bay bay theo hướng $\vec{u}$ với tốc độ $v$, vectơ vận tốc là $\vec{v} = v\cdot\dfrac{\vec{u}}{|\vec{u}|}$ (KHÔNG nhân trực tiếp $v\cdot\vec{u}$!), đồng thời phải đổi thời gian từ phút sang giờ.
19. **Bẫy Điều kiện Hình học Miền Xác định khi Gấp Chóp / Đặt Điểm Nút Steiner (`S19 Lương Thế Vinh`, `S20 Trần Cao Vân`):** Khi gấp hình vuông cạnh $a$ thành chóp tứ giác đều đáy $x$, bắt buộc kiểm tra điều kiện chiều cao thực $h^2 = d_{\text{bên}}^2 - \left(\frac{x}{2}\right)^2 > 0$; khi tối ưu $4IA + IM$, kiểm tra điểm dừng $z_0 \in [0; h]$ trước khi thay vào hàm.
20. **Bẫy Kết luận Ngược chiều giữa $R$ và $\Delta_Q$ (`S15 Nguyễn Thượng Hiền TP.HCM`):** Mẫu A có thể có $R_A > R_B$ do 1–2 giá trị biên cực đoan, nhưng $\Delta_{Q,A} < \Delta_{Q,B}$ — phải đọc kỹ đề hỏi tiêu chí nào ($R$, $\Delta_Q$, hay $s$).
21. **Bẫy Phương sai khi Co giãn Dữ liệu theo Phần trăm (`S31 Sở Quảng Ninh 16/12/2026`):** Khi mọi số liệu giảm $p\%$ ($x_i' = (1-p)x_i$), $\Delta_Q$ và $s$ giảm $p\%$, nhưng **phương sai $s^2$ nhân với $(1-p)^2$**, tức giảm $1-(1-p)^2$ (ví dụ giảm $20\%$ số liệu $\Rightarrow$ phương sai giảm $36\%$, KHÔNG phải $20\%$).
22. **Bẫy Hiệu Hai Môđun Vectơ trên $(Oxy)$ khác phía (`S32 THPT Gia Định SỐ 10`):** Để tối đa hóa $\big|p\cdot MI_1 - p\cdot MI_2\big|$ với $M \in (Oxy)$, nếu $I_1, I_2$ nằm **cùng phía** $(Oxy)$ thì $\max = p\cdot I_1I_2$; nếu $I_1, I_2$ nằm **khác phía** $(Oxy)$, bắt buộc lấy đối xứng $I_2'$ qua $(Oxy)$ để đưa về cùng phía $\Rightarrow \max = p\cdot I_1I_2'$ (nếu không lấy đối xứng sẽ mắc kẹt trên đoạn $I_1I_2$!).
23. **Bẫy Đổi đơn vị Vận tốc / Tốc độ biến thiên $h'(t)$ (`S31 Sở Quảng Ninh 16/12/2026`):** Hàm độ cao $h(t)$ cho theo **mét (m)** nhưng đề hỏi tốc độ dâng lớn nhất $h'(t)_{\max}$ theo **`cm/giờ`** ($\times 100$); luôn gạch chân đơn vị đầu ra trong câu hỏi.
24. **Bẫy Đếm thiếu Điểm Cố định Tứ diện Gần đều (`S31 Sở Quảng Ninh 16/12/2026`):** Khi hàn 4 thanh $MA, MB, MC, MD$ trong tứ diện có 3 cặp cạnh đối bằng nhau $(d_1, d_2, d_3)$, dùng ngay công thức cầu ngoại tiếp hình hộp chữ nhật: $(MA+MB+MC+MD)_{\min} = 4R = \sqrt{2(d_1^2+d_2^2+d_3^2)}$.
25. **Bẫy Miền Chiều cao Thực & Tỉ lệ Cạnh Chóp cụt 12 Cạnh (`S33 Sở Hà Nội 18/12/2026`):** Khi khung chóp cụt đều dựng từ tổng $12$ cạnh ($4a_{\text{lớn}} + 4a_{\text{nhỏ}} + 4AA' = L$), phải đặt điều kiện cạnh bên lớn hơn hiệu bán kính đáy $AA' > OA - O'A' = x\sqrt{2}$ trước khi xét $g'(x) = 0$, và tối đa hóa $V^2$ để triệt tiêu căn thức.
26. **Bẫy Chênh lệch Cao độ Đài Radar & Tỉ số Thời gian Bay (`S33 Sở Hà Nội 18/12/2026`):** Giữ đúng tỉ lệ $\overrightarrow{CD} = \frac{t_2}{t_1}\overrightarrow{BC}$, đổi chính xác cao độ đài kiểm soát từ mét sang ki-lô-mét (VD: $30\text{ m} = \frac{3}{100}\text{ km}$) thay vì coi bằng $0$.
27. **Bẫy Bất đẳng thức Chặt `> M` vs `≤ M` & Đầu mút Lớp Ghép Nhóm (`S33 Sở Hà Nội 18/12/2026`):** Nếu $\max P(x) = 550$ thì khẳng định *"lớn hơn 550"* là **Sai**; giá trị đại diện lớp $[500;502)$ là $501$, không phải $500$.
