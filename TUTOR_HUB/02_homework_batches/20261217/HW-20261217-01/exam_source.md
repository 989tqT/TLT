# BÀI TẬP TỰ LUYỆN CHUYÊN SÂU — HÀM SỐ, TỐI ƯU & OXYZ (ĐỢT 01)

**Mã gói bài tập:** `HW-20261217-01` | **Môn:** TOÁN 12 | **Chế độ:** rèn bản chất first-principles
**Thời gian làm bài:** Không giới hạn thời gian (Chế độ rèn tư duy sâu — đồng hồ đếm xuôi)

Gói bài tập cá nhân hóa từ TUTOR_HUB 12A1. Mọi thông số đã được kiểm chứng song song trên Wolfram Cloud & Python. Không giới hạn thời gian — ưu tiên hiểu bản chất trước khi chọn đáp án.

## PHẦN I. CÂU TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN

**Câu 1.** Cho hàm số $y = f(x)$ xác định trên $\mathbb{R} \setminus \{1\}$ có bảng biến thiên như sau:

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $3$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(x)$ | | $-$ | $0$ | $+$ | $\Vert$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $2$ | $\nearrow$ | $+\infty\ \Vert\ +\infty$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

Hàm số đã cho đồng biến trên khoảng nào dưới đây?
- **A.** $(-1; 1) \cup (3; +\infty)$.
- **B.** $(-1; 1)$.
- **C.** $(-\infty; -1)$.
- **D.** $(1; 3)$.

**Câu 2.** Đường tiệm cận xiên của đồ thị hàm số $y = \dfrac{2x^2 - 5x + 7}{x - 2}$ có phương trình là
- **A.** $y = 2x + 1$.
- **B.** $y = 2x - 5$.
- **C.** $y = 2x - 1$.
- **D.** $y = x - 2$.

**Câu 3.** Trong không gian $Oxyz$, cho hình hộp chữ nhật $OABC.O'A'B'C'$ có $A(4; 0; 0)$, $C(0; 6; 0)$ và $O'(0; 0; 4)$. Tọa độ tâm đối xứng $I$ của hình hộp chữ nhật là
- **A.** $I(2; 3; 2)$.
- **B.** $I(4; 6; 4)$.
- **C.** $I(2; 3; 4)$.
- **D.** $I(1; 3; 2)$.

**Câu 4.** Hai dây chuyền đóng gói cà phê $A$ và $B$ có cùng khối lượng trung bình $500\text{ g}$, nhưng độ lệch chuẩn lần lượt là $s_A = 1,4\text{ g}$ và $s_B = 2,3\text{ g}$. Kết luận nào sau đây đúng?
- **A.** Dây chuyền $B$ đóng gói đồng đều hơn dây chuyền $A$.
- **B.** Dây chuyền $A$ đóng gói ổn định (ít phân tán) hơn dây chuyền $B$.
- **C.** Hai dây chuyền có độ ổn định như nhau vì cùng giá trị trung bình.
- **D.** Chưa đủ dữ kiện vì chưa biết khoảng biến thiên.

## PHẦN II. CÂU TRẮC NGHIỆM ĐÚNG SAI

**Câu 1.** Cho hàm số $f(x) = x^3 - 3x^2 - 9x + 5$ xét trên đoạn $[-2; 4]$ có đồ thị như hình vẽ bên dưới.
![Đồ thị hàm số f(x) = x^3 - 3x^2 - 9x + 5 trên [-2; 4]](figures/hw01_cubic_graph.png)
- **a)** Đạo hàm $f'(x) = 3x^2 - 6x - 9$ có hai nghiệm phân biệt $x = -1$ và $x = 3$.
- **b)** Hàm số đạt cực đại tại $x = -1$ với giá trị cực đại $y_{\text{CĐ}} = 10$.
- **c)** Trên đoạn $[-2; 4]$, giá trị nhỏ nhất của hàm số đạt tại đầu mút $x = 4$.
- **d)** Phương trình $f(x) = m$ có đúng ba nghiệm thực phân biệt trên $\mathbb{R}$ khi và chỉ khi $-22 < m < 10$.

**Câu 2.** Trong không gian $Oxyz$ (đơn vị trên mỗi trục là mét), trạm radar đặt tại gốc $O(0; 0; 0)$ đang theo dõi hai thiết bị bay tại $A(6; 0; 8)$ và $B(0; 8; 6)$ (xem hình vẽ).
![Mô hình 3D trạm radar O theo dõi hai thiết bị bay A và B](figures/hw01_oxyz_uav.png)
- **a)** Khoảng cách từ trạm radar $O$ đến thiết bị $A$ bằng $10\text{ m}$.
- **b)** Trung điểm $M$ của đoạn thẳng $AB$ có tọa độ $(3; 4; 7)$.
- **c)** Tích vô hướng $\overrightarrow{OA} \cdot \overrightarrow{OB} = 48$.
- **d)** Góc quan sát $\widehat{AOB}$ từ trạm radar đến hai thiết bị bay là góc tù.

## PHẦN III. CÂU TRẮC NGHIỆM TRẢ LỜI NGẮN

**Câu 1.** Một nông trại dùng đúng $120\text{ m}$ lưới thép để rào ba cạnh của một khu đất hình chữ nhật (cạnh thứ tư tận dụng bức tường thẳng sẵn có). Diện tích lớn nhất của khu đất rào được bằng bao nhiêu mét vuông ($\text{m}^2$)?

**Câu 2.** Trong không gian $Oxyz$ (đơn vị trên mỗi trục là $100\text{ m}$), hai flycam xuất phát đồng thời tại $t = 0$ (phút) và chuyển động thẳng đều với tọa độ $P_1(t) = (4t; 0; 2)$ và $P_2(t) = (5; 3t; 5)$. Khoảng cách ngắn nhất giữa hai flycam trong quá trình bay ($t \ge 0$) bằng bao nhiêu mét? (Làm tròn kết quả đến hàng đơn vị)

**Câu 3.** Thời gian tự học buổi tối (giờ/tuần) của $40$ học sinh lớp 12A1 được thống kê trong bảng ghép nhóm: $[4; 6)$ có $6$ em; $[6; 8)$ có $14$ em; $[8; 10)$ có $12$ em; $[10; 12)$ có $8$ em. Tính khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ của mẫu số liệu trên (làm tròn kết quả đến chữ số hàng phần mười).

---
*TUTOR_HUB 12A1 — `HW-20261217-01`*
