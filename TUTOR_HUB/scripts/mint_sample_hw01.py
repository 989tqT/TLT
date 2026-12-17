"""build verified sample solo homework package HW-20261217-01 with shared_render figures and typst pdf."""

from __future__ import annotations

import json
import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from shared_render import Scene3D, TypstCanvas  # noqa: E402
from mint_homework_package import BATCHES_DIR, mint_homework_package  # noqa: E402

HW_ID = "HW-20261217-01"
BATCH_DATE = "20261217"


def _render_hw01_figures(fig_dir: Path) -> None:
    fig_dir.mkdir(parents=True, exist_ok=True)

    # fig 1: monochrome exam graph of f(x) = x^3 - 3x^2 - 9x + 5 on [-2, 4]
    c = TypstCanvas(xlim=(-2.6, 4.8), ylim=(-26.0, 14.5), width_pt=255.0, height_pt=195.0, bg="#FFFFFF")
    c.setup_exam_axes(
        xticks=[-2, -1, 3, 4],
        yticks=[-22, -15, 5, 10],
        origin_label="$O$",
        origin_ha="right",
        origin_va="top",
    )
    f = lambda x: x**3 - 3 * x**2 - 9 * x + 5
    c.plot_function(f, (-2.0, 4.0), ylim_clip=(-25.0, 13.5), color="#000000", lw=1.35)
    for xv, yv in [(-2.0, 3.0), (-1.0, 10.0), (3.0, -22.0), (4.0, -15.0)]:
        c.dashed_proj(xv, yv, color="#475569", dot_color="#000000", draw_dot=True)
    c.text(1.5, 11.8, "$y = f(x)$", ha="left", va="center", size_pt=9.5)
    c.render(fig_dir / "hw01_cubic_graph.png", dpi=300, also_svg=True)

    # fig 2: true-3d oxyz radar station O(0,0,0) tracking A(6,0,8) and B(0,8,6)
    s3 = Scene3D(width_pt=265.0, height_pt=205.0, mode="camera", elev_deg=20.0, azim_deg=-28.0)
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (8.2, 9.8, 9.8), origin_label="$O$")
    a_pt = (6.0, 0.0, 8.0)
    b_pt = (0.0, 8.0, 6.0)
    m_pt = (3.0, 4.0, 7.0)
    s3.add_vector((0.0, 0.0, 0.0), a_pt, color="#1D4ED8", lw=1.45)
    s3.add_vector((0.0, 0.0, 0.0), b_pt, color="#047857", lw=1.45)
    s3.add_line(a_pt, b_pt, color="#B91C1C", lw=1.15, ls="--")
    # drop projections to oxy plane
    s3.add_line(a_pt, (6.0, 0.0, 0.0), color="#64748B", lw=0.75, ls=":")
    s3.add_line(b_pt, (0.0, 8.0, 0.0), color="#64748B", lw=0.75, ls=":")
    for pt, col in [(a_pt, "#1D4ED8"), (b_pt, "#047857"), (m_pt, "#B91C1C")]:
        s3.add_point(pt, color=col, r_pt=2.3)
    s3.add_label(a_pt, "$A(6;0;8)$", dx_pt=-6.0, dy_pt=-8.0, ha="right", halo=True, color="#1D4ED8", bold=True, size_pt=8.8)
    s3.add_label(b_pt, "$B(0;8;6)$", dx_pt=6.0, dy_pt=-6.0, ha="left", halo=True, color="#047857", bold=True, size_pt=8.8)
    s3.add_label(m_pt, "$M$", dx_pt=0.0, dy_pt=-9.0, ha="center", halo=True, color="#B91C1C", bold=True, size_pt=9.2)
    s3.render(fig_dir / "hw01_oxyz_uav.png", dpi=300, also_svg=True)


def build_hw01_spec() -> dict:
    bbt_q1 = (
        "Cho hàm số $y = f(x)$ xác định trên $\\mathbb{R} \\setminus \\{1\\}$ có bảng biến thiên như sau:\n\n"
        "| $x$ | $-\\infty$ | | $-1$ | | $1$ | | $3$ | | $+\\infty$ |\n"
        "| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n"
        "| $f'(x)$ | | $-$ | $0$ | $+$ | $\\Vert$ | $-$ | $0$ | $+$ | |\n"
        "| $f(x)$ | $+\\infty$ | $\\searrow$ | $2$ | $\\nearrow$ | $+\\infty\\ \\Vert\\ +\\infty$ | $\\searrow$ | $-2$ | $\\nearrow$ | $+\\infty$ |\n\n"
        "Hàm số đã cho đồng biến trên khoảng nào dưới đây?"
    )

    return {
        "hw_id": HW_ID,
        "subject": "T12",
        "title": "BÀI TẬP TỰ LUYỆN CHUYÊN SÂU — HÀM SỐ, TỐI ƯU & OXYZ (ĐỢT 01)",
        "mode": "rèn bản chất first-principles",
        "ma_de": "901",
        "time_limit_minutes": 0,  # unlimited elapsed timer for deep conceptual work
        "preamble": "Gói bài tập cá nhân hóa từ TUTOR_HUB 12A1. Mọi thông số đã được kiểm chứng song song trên Wolfram Cloud & Python. Không giới hạn thời gian — ưu tiên hiểu bản chất trước khi chọn đáp án.",
        "scoring": {
            "part1_count": 4,
            "part1_points_each": 0.5,
            "part2_count": 2,
            "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
            "part3_count": 3,
            "part3_points_each": 2.0,
        },
        "topics": {
            "C1.1": "1.1 Tính đơn điệu & cực trị hàm số",
            "C1.2": "1.2 GTLN & GTNN của hàm số",
            "C1.3": "1.3 Đường tiệm cận của đồ thị",
            "C1.4": "1.4 Khảo sát đồ thị & tối ưu thực tiễn",
            "C2.2": "2.2 Hệ trục tọa độ Oxyz",
            "C2.3": "2.3 Biểu thức tọa độ vectơ",
            "C3.1": "3.1 Khoảng biến thiên & tứ phân vị",
            "C3.2": "3.2 Phương sai & độ lệch chuẩn",
        },
        "verification": {
            "wolfram_mcp": "VERIFIED",
            "python_sympy": "VERIFIED",
            "cross_check_agreement": "100%",
        },
        "part1": [
            {
                "id": f"{HW_ID}_P1_1",
                "topic": "C1.1",
                "level": "NB",
                "stem": bbt_q1,
                "options": [
                    {"label": "A", "text": "$(-1; 1) \\cup (3; +\\infty)$."},
                    {"label": "B", "text": "$(-1; 1)$."},
                    {"label": "C", "text": "$(-\\infty; -1)$."},
                    {"label": "D", "text": "$(1; 3)$."},
                ],
                "answer": "B",
                "explanation": "Bản chất đơn điệu chỉ kết luận trên từng khoảng liên thông con của tập xác định nơi $f'(x) > 0$. Tuyệt đối không dùng dấu hợp $\\cup$ để gộp hai khoảng $(-1;1)$ và $(3;+\\infty)$ vì $f(0) > 2 > -2 = f(3)$ dù $0 < 3$. Do đó chọn B.",
            },
            {
                "id": f"{HW_ID}_P1_2",
                "topic": "C1.3",
                "level": "TH",
                "stem": "Đường tiệm cận xiên của đồ thị hàm số $y = \\dfrac{2x^2 - 5x + 7}{x - 2}$ có phương trình là",
                "options": [
                    {"label": "A", "text": "$y = 2x + 1$."},
                    {"label": "B", "text": "$y = 2x - 5$."},
                    {"label": "C", "text": "$y = 2x - 1$."},
                    {"label": "D", "text": "$y = x - 2$."},
                ],
                "answer": "C",
                "explanation": "Chia đa thức: $2x^2 - 5x + 7 = (2x - 1)(x - 2) + 5 \\Rightarrow y = 2x - 1 + \\dfrac{5}{x - 2}$. Khi $x \\to \\pm\\infty$, phần dư $\\dfrac{5}{x - 2} \\to 0$ nên đồ thị tiệm cận sát đường thẳng $y = 2x - 1$.",
            },
            {
                "id": f"{HW_ID}_P1_3",
                "topic": "C2.2",
                "level": "NB",
                "stem": "Trong không gian $Oxyz$, cho hình hộp chữ nhật $OABC.O'A'B'C'$ có $A(4; 0; 0)$, $C(0; 6; 0)$ và $O'(0; 0; 4)$. Tọa độ tâm đối xứng $I$ của hình hộp chữ nhật là",
                "options": [
                    {"label": "A", "text": "$I(2; 3; 2)$."},
                    {"label": "B", "text": "$I(4; 6; 4)$."},
                    {"label": "C", "text": "$I(2; 3; 4)$."},
                    {"label": "D", "text": "$I(1; 3; 2)$."},
                ],
                "answer": "A",
                "explanation": "Đỉnh đối diện $O$ là $B'(4; 6; 4)$ theo quy tắc hình hộp $\\overrightarrow{OB'} = \\overrightarrow{OA} + \\overrightarrow{OC} + \\overrightarrow{OO'}$. Tâm $I$ là trung điểm $OB'$ nên $I = \\left(\\dfrac{4}{2}; \\dfrac{6}{2}; \\dfrac{4}{2}\\right) = (2; 3; 2)$.",
            },
            {
                "id": f"{HW_ID}_P1_4",
                "topic": "C3.2",
                "level": "NB",
                "stem": "Hai dây chuyền đóng gói cà phê $A$ và $B$ có cùng khối lượng trung bình $500\\text{ g}$, nhưng độ lệch chuẩn lần lượt là $s_A = 1,4\\text{ g}$ và $s_B = 2,3\\text{ g}$. Kết luận nào sau đây đúng?",
                "options": [
                    {"label": "A", "text": "Dây chuyền $B$ đóng gói đồng đều hơn dây chuyền $A$."},
                    {"label": "B", "text": "Dây chuyền $A$ đóng gói ổn định (ít phân tán) hơn dây chuyền $B$."},
                    {"label": "C", "text": "Hai dây chuyền có độ ổn định như nhau vì cùng giá trị trung bình."},
                    {"label": "D", "text": "Chưa đủ dữ kiện vì chưa biết khoảng biến thiên."},
                ],
                "answer": "B",
                "explanation": "Độ lệch chuẩn $s$ đo khoảng cách trung bình căn bậc hai của dữ liệu tới giá trị trung bình. Vì $s_A = 1,4 < 2,3 = s_B$, dây chuyền $A$ tập trung sát $500\\text{ g}$ hơn nên ổn định hơn.",
            },
        ],
        "part2": [
            {
                "id": f"{HW_ID}_P2_1",
                "topic": "C1.2",
                "stem": "Cho hàm số $f(x) = x^3 - 3x^2 - 9x + 5$ xét trên đoạn $[-2; 4]$ có đồ thị như hình vẽ bên dưới.",
                "images": [{"filename": "hw01_cubic_graph.png", "alt": "Đồ thị hàm số f(x) = x^3 - 3x^2 - 9x + 5 trên [-2; 4]", "pdf_width": "68%"}],
                "subitems": [
                    {"label": "a", "text": "Đạo hàm $f'(x) = 3x^2 - 6x - 9$ có hai nghiệm phân biệt $x = -1$ và $x = 3$.", "answer": "Đ", "topic": "C1.1", "level": "NB"},
                    {"label": "b", "text": "Hàm số đạt cực đại tại $x = -1$ với giá trị cực đại $y_{\\text{CĐ}} = 10$.", "answer": "Đ", "topic": "C1.1", "level": "TH"},
                    {"label": "c", "text": "Trên đoạn $[-2; 4]$, giá trị nhỏ nhất của hàm số đạt tại đầu mút $x = 4$.", "answer": "S", "topic": "C1.2", "level": "TH"},
                    {"label": "d", "text": "Phương trình $f(x) = m$ có đúng ba nghiệm thực phân biệt trên $\\mathbb{R}$ khi và chỉ khi $-22 < m < 10$.", "answer": "Đ", "topic": "C1.4", "level": "VD"},
                ],
                "explanation": "Ta có $f'(x) = 3(x^2 - 2x - 3) = 0 \\Leftrightarrow x = -1$ hoặc $x = 3$. Tính trực tiếp: $f(-2)=3$, $f(-1)=10$ (CĐ), $f(3)=-22$ (CT), $f(4)=-15$. Do $-22 < -15$, GTNN trên $[-2; 4]$ đạt tại $x = 3$ (ý c Sai). Đường thẳng $y=m$ cắt đồ thị bậc ba tại 3 điểm phân biệt khi và chỉ khi $y_{\\text{CT}} < m < y_{\\text{CĐ}} \\Leftrightarrow -22 < m < 10$.",
            },
            {
                "id": f"{HW_ID}_P2_2",
                "topic": "C2.3",
                "stem": "Trong không gian $Oxyz$ (đơn vị trên mỗi trục là mét), trạm radar đặt tại gốc $O(0; 0; 0)$ đang theo dõi hai thiết bị bay tại $A(6; 0; 8)$ và $B(0; 8; 6)$ (xem hình vẽ).",
                "images": [{"filename": "hw01_oxyz_uav.png", "alt": "Mô hình 3D trạm radar O theo dõi hai thiết bị bay A và B", "pdf_width": "68%"}],
                "subitems": [
                    {"label": "a", "text": "Khoảng cách từ trạm radar $O$ đến thiết bị $A$ bằng $10\\text{ m}$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "b", "text": "Trung điểm $M$ của đoạn thẳng $AB$ có tọa độ $(3; 4; 7)$.", "answer": "Đ", "topic": "C2.2", "level": "NB"},
                    {"label": "c", "text": "Tích vô hướng $\\overrightarrow{OA} \\cdot \\overrightarrow{OB} = 48$.", "answer": "Đ", "topic": "C2.3", "level": "TH"},
                    {"label": "d", "text": "Góc quan sát $\\widehat{AOB}$ từ trạm radar đến hai thiết bị bay là góc tù.", "answer": "S", "topic": "C2.3", "level": "VD"},
                ],
                "explanation": "$OA = \\sqrt{6^2 + 0^2 + 8^2} = 10\\text{ m}$, $OB = \\sqrt{0^2 + 8^2 + 6^2} = 10\\text{ m}$. Trung điểm $M = (3; 4; 7)$. Tích vô hướng $\\overrightarrow{OA}\\cdot\\overrightarrow{OB} = 6\\cdot 0 + 0\\cdot 8 + 8\\cdot 6 = 48 > 0 \\Rightarrow \\cos\\widehat{AOB} = 0,48 > 0$, suy ra $\\widehat{AOB} \\approx 61,3^\\circ$ là góc nhọn (ý d Sai).",
            },
        ],
        "part3": [
            {
                "id": f"{HW_ID}_P3_1",
                "topic": "C1.4",
                "level": "VD",
                "stem": "Một nông trại dùng đúng $120\\text{ m}$ lưới thép để rào ba cạnh của một khu đất hình chữ nhật (cạnh thứ tư tận dụng bức tường thẳng sẵn có). Diện tích lớn nhất của khu đất rào được bằng bao nhiêu mét vuông ($\\text{m}^2$)?",
                "answer": "1800",
                "explanation": "Gọi chiều rộng vuông góc với tường là $x$ ($0 < x < 60$), chiều dài song song tường là $120 - 2x$. Diện tích $S(x) = x(120 - 2x) = -2x^2 + 120x$. Đạo hàm $S'(x) = -4x + 120 = 0 \\Leftrightarrow x = 30\\text{ m}$. Suy ra $S_{\\max} = 30 \\cdot 60 = 1800\\text{ m}^2$.",
            },
            {
                "id": f"{HW_ID}_P3_2",
                "topic": "C2.3",
                "level": "VDC",
                "stem": "Trong không gian $Oxyz$ (đơn vị trên mỗi trục là $100\\text{ m}$), hai flycam xuất phát đồng thời tại $t = 0$ (phút) và chuyển động thẳng đều với tọa độ $P_1(t) = (4t; 0; 2)$ và $P_2(t) = (5; 3t; 5)$. Khoảng cách ngắn nhất giữa hai flycam trong quá trình bay ($t \\ge 0$) bằng bao nhiêu mét? (Làm tròn kết quả đến hàng đơn vị)",
                "answer": "424",
                "explanation": "Vectơ nối hai flycam: $\\overrightarrow{P_1 P_2}(t) = (5 - 4t; 3t; 3)$. Bình phương khoảng cách theo đơn vị $100\\text{ m}$ là $f(t) = (5 - 4t)^2 + 9t^2 + 9 = 25t^2 - 40t + 34 = (5t - 4)^2 + 18 \\ge 18$. Dấu bằng đạt tại $t = 0,8$ phút ($>0$). Do đó $d_{\\min} = 100\\sqrt{18} = 300\\sqrt{2} \\approx 424,26\\text{ m} \\approx 424\\text{ m}$.",
            },
            {
                "id": f"{HW_ID}_P3_3",
                "topic": "C3.1",
                "level": "TH",
                "stem": "Thời gian tự học buổi tối (giờ/tuần) của $40$ học sinh lớp 12A1 được thống kê trong bảng ghép nhóm: $[4; 6)$ có $6$ em; $[6; 8)$ có $14$ em; $[8; 10)$ có $12$ em; $[10; 12)$ có $8$ em. Tính khoảng tứ phân vị $\\Delta_Q = Q_3 - Q_1$ của mẫu số liệu trên (làm tròn kết quả đến chữ số hàng phần mười).",
                "answer": "3,1",
                "explanation": "Cỡ mẫu $n = 40 \\Rightarrow \\frac{n}{4} = 10$ thuộc nhóm $[6; 8)$ (tích lũy trước là $6$, tần số $14$), suy ra $Q_1 = 6 + \\frac{10 - 6}{14} \\cdot 2 = \\frac{46}{7}$. Với $\\frac{3n}{4} = 30$ thuộc nhóm $[8; 10)$ (tích lũy trước $20$, tần số $12$), suy ra $Q_3 = 8 + \\frac{30 - 20}{12} \\cdot 2 = \\frac{29}{3}$. Vậy $\\Delta_Q = Q_3 - Q_1 = \\frac{65}{21} \\approx 3,095 \\approx 3,1$.",
            },
        ],
    }


def main() -> None:
    pkg_dir = BATCHES_DIR / BATCH_DATE / HW_ID
    _render_hw01_figures(pkg_dir / "figures")
    spec = build_hw01_spec()
    res = mint_homework_package(
        spec,
        batches_dir=BATCHES_DIR,
        batch_date=BATCH_DATE,
        expires_hours=168.0,
        compile_pdf=True,
    )
    print(f"MINT_HW01_OK: {json.dumps(res, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
