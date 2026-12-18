"""render 300 dpi typst vector figures for batch 5: hanoi 1205 (115) and mock 116."""

from __future__ import annotations

import math
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from t12_plot_helpers import (  # noqa: E402
    AMBER,
    BLACK,
    BLUE,
    GRAY,
    NAVY,
    RED,
    SLATE,
    T12_FIG_DIR,
    TEAL,
    Scene3D,
    TypstCanvas,
    draw_bar_or_hist,
    draw_horizontal_asymptote,
    draw_oblique_asymptote,
    draw_rational_branches,
    draw_vertical_asymptote,
    make_exam_graph,
)


def _draw_triangular_prism(out_png: Path) -> None:
    s3 = Scene3D(width_pt=200.0, height_pt=195.0, mode="oblique", oblique_alpha=0.40, oblique_beta=0.35)
    ap = (0.0, 0.0, 0.0)
    cp = (3.4, 0.3, 0.0)
    bp = (1.1, -1.9, 0.0)
    a = (0.3, 0.0, 3.2)
    c = (3.7, 0.3, 3.2)
    b = (1.4, -1.9, 3.2)
    for p, q, ls in [
        (a, b, "-"), (b, c, "-"), (c, a, "-"),
        (a, ap, "-"), (b, bp, "-"), (c, cp, "-"),
        (ap, bp, "-"), (bp, cp, "-"), (ap, cp, "--"),
    ]:
        s3.add_line(p, q, color=BLACK, lw=1.15, ls=ls)
    s3.add_label(a, "$A$", dx_pt=-6.0, dy_pt=-5.0, size_pt=9.5, bold=True)
    s3.add_label(b, "$B$", dx_pt=-2.0, dy_pt=9.0, size_pt=9.5, bold=True)
    s3.add_label(c, "$C$", dx_pt=7.0, dy_pt=-4.0, size_pt=9.5, bold=True)
    s3.add_label(ap, "$A'$", dx_pt=-8.0, dy_pt=4.0, size_pt=9.5, bold=True)
    s3.add_label(bp, "$B'$", dx_pt=-2.0, dy_pt=10.0, size_pt=9.5, bold=True)
    s3.add_label(cp, "$C'$", dx_pt=8.0, dy_pt=4.0, size_pt=9.5, bold=True)
    s3.render(out_png)


def _draw_right_prism_oxyz(
    b_len: float,
    c_len: float,
    h_len: float,
    out_png: Path,
    show_g: bool = False,
) -> None:
    s3 = Scene3D(width_pt=245.0, height_pt=210.0, mode="oblique", oblique_alpha=0.52, oblique_beta=0.45)
    a = (0.0, 0.0, 0.0)
    b = (b_len, 0.0, 0.0)
    c = (0.0, c_len, 0.0)
    ap = (0.0, 0.0, h_len)
    bp = (b_len, 0.0, h_len)
    cp = (0.0, c_len, h_len)

    # draw coordinate rays from origin a
    s3.add_line(a, (b_len + 1.8, 0.0, 0.0), color=BLACK, lw=0.95)
    s3.add_line(a, (0.0, c_len + 1.5, 0.0), color=BLACK, lw=0.95)
    s3.add_line(a, (0.0, 0.0, h_len + 1.3), color=BLACK, lw=0.95)
    s3.add_label((b_len + 1.9, 0.0, 0.0), "$x$", dx_pt=-6.0, dy_pt=6.0, size_pt=9.4)
    s3.add_label((0.0, c_len + 1.6, 0.0), "$y$", dx_pt=4.0, dy_pt=-2.0, size_pt=9.4)
    s3.add_label((0.0, 0.0, h_len + 1.4), "$z$", dx_pt=-6.0, dy_pt=-2.0, size_pt=9.4)

    for p, q, ls in [
        (b, c, "-"), (bp, cp, "-"), (ap, bp, "-"), (ap, cp, "-"),
        (b, bp, "-"), (c, cp, "-"), (a, b, "--"), (a, c, "--"), (a, ap, "--"),
    ]:
        s3.add_line(p, q, color=NAVY, lw=1.15, ls=ls)

    s3.add_label(a, "$A$", dx_pt=-10.0, dy_pt=-4.0, size_pt=9.2, bold=True)
    s3.add_label(b, "$B$", dx_pt=-8.0, dy_pt=7.0, size_pt=9.2, bold=True)
    s3.add_label(c, "$C$", dx_pt=6.0, dy_pt=8.0, size_pt=9.2, bold=True)
    s3.add_label(ap, "$A'$", dx_pt=6.0, dy_pt=-6.0, size_pt=9.2, bold=True)
    s3.add_label(bp, "$B'$", dx_pt=-9.0, dy_pt=-4.0, size_pt=9.2, bold=True)
    s3.add_label(cp, "$C'$", dx_pt=8.0, dy_pt=-4.0, size_pt=9.2, bold=True)

    # side length hints
    s3.add_label((b_len / 2, 0.0, 0.0), f"${int(b_len)}$", dx_pt=-6.0, dy_pt=-7.0, color=SLATE, size_pt=8.8)
    s3.add_label((0.0, c_len / 2, 0.0), f"${int(c_len)}$", dx_pt=0.0, dy_pt=-8.0, color=SLATE, size_pt=8.8)
    s3.add_label((0.0, 0.0, h_len / 2), f"${int(h_len)}$", dx_pt=7.0, dy_pt=0.0, color=SLATE, size_pt=8.8)

    if show_g:
        g = (b_len / 3.0, c_len / 3.0, h_len / 3.0)
        s3.add_line(ap, b, color=TEAL, lw=0.85, ls="--")
        s3.add_line(ap, c, color=TEAL, lw=0.85, ls="--")
        s3.add_line(a, g, color=RED, lw=1.25, ls="-")
        s3.add_point(g, color=RED, r_pt=2.3)
        s3.add_label(g, "$G$", dx_pt=7.0, dy_pt=-2.0, color=RED, bold=True, size_pt=9.2)

    s3.render(out_png)


def _draw_square_frustum(out_png: Path, label_dims: bool = False) -> None:
    s3 = Scene3D(width_pt=225.0, height_pt=195.0, mode="oblique", oblique_alpha=0.42, oblique_beta=0.35)
    # bottom 3x3 centered at origin, top 1.2x1.2 shifted up
    a = (0.0, 0.0, 0.0)
    b = (3.6, 0.0, 0.0)
    c = (3.6, 3.6, 0.0)
    d = (0.0, 3.6, 0.0)
    ap = (1.1, 1.1, 2.5)
    bp = (2.5, 1.1, 2.5)
    cp = (2.5, 2.5, 2.5)
    dp = (1.1, 2.5, 2.5)

    for p, q, ls in [
        (b, c, "-"), (c, d, "-"), (a, b, "--"), (a, d, "--"),
        (ap, bp, "-"), (bp, cp, "-"), (cp, dp, "-"), (dp, ap, "-"),
        (b, bp, "-"), (c, cp, "-"), (d, dp, "-"), (a, ap, "--"),
    ]:
        s3.add_line(p, q, color=BLACK, lw=1.18, ls=ls)

    if label_dims:
        o = (1.8, 1.8, 0.0)
        op = (1.8, 1.8, 2.5)
        s3.add_line(o, op, color=RED, lw=1.0, ls="--")
        s3.add_point(o, color=NAVY, r_pt=2.0)
        s3.add_point(op, color=NAVY, r_pt=2.0)
        s3.add_label(o, "$O$", dx_pt=7.0, dy_pt=4.0, color=NAVY, size_pt=8.8)
        s3.add_label(op, "$O'$", dx_pt=7.0, dy_pt=-4.0, color=NAVY, size_pt=8.8)
        s3.add_label((3.6, 1.8, 0.0), "$3x$", dx_pt=0.0, dy_pt=10.0, color=BLUE, bold=True, size_pt=9.2)
        s3.add_label((2.5, 1.8, 2.5), "$x$", dx_pt=0.0, dy_pt=9.0, color=BLUE, bold=True, size_pt=9.0)
        s3.add_label(b, "$B$", dx_pt=-8.0, dy_pt=4.0, size_pt=8.8)
        s3.add_label(c, "$C$", dx_pt=8.0, dy_pt=4.0, size_pt=8.8)
        s3.add_label(d, "$D$", dx_pt=8.0, dy_pt=-3.0, size_pt=8.8)
        s3.add_label(bp, "$B'$", dx_pt=-8.0, dy_pt=-4.0, size_pt=8.8)
        s3.add_label(cp, "$C'$", dx_pt=8.0, dy_pt=-4.0, size_pt=8.8)

    s3.render(out_png)


# ========================== HANOI 1205 (115) ==========================
def render_hn1205() -> None:
    # c1: y = x^3 - 3x, extrema (-1,2) and (1,-2)
    c1 = make_exam_graph((-2.5, 2.5), (-3.2, 3.2), xticks=[-1, 1], yticks=[-2, 2])
    c1.plot_function(lambda x: x**3 - 3 * x, (-2.15, 2.15), ylim_clip=(-3.0, 3.0))
    c1.dashed_proj(-1, 2)
    c1.dashed_proj(1, -2)
    c1.render(T12_FIG_DIR / "fig_hn1205_c1.png")

    # c3: y = -x^3 + 3x^2 - 1 on [-1; 2]
    c3 = make_exam_graph((-1.6, 2.8), (-1.9, 4.1), xticks=[-1, 2], yticks=[-1, 3])
    c3.plot_function(lambda x: -(x**3) + 3 * x**2 - 1, (-1.15, 2.75), ylim_clip=(-1.7, 3.9))
    c3.dashed_proj(-1, 3)
    c3.dashed_proj(2, 3)
    c3.dot(0, -1, r_pt=1.8)
    c3.render(T12_FIG_DIR / "fig_hn1205_c3.png")

    _draw_triangular_prism(T12_FIG_DIR / "fig_hn1205_c5.png")

    # c12: y = (2x - 1)/(x - 1), va x=1, ha y=2
    c12 = make_exam_graph((-2.4, 4.2), (-2.2, 5.2), xticks=[1], yticks=[2])
    draw_vertical_asymptote(c12, 1.0)
    draw_horizontal_asymptote(c12, 2.0)
    draw_rational_branches(c12, lambda x: (2 * x - 1) / (x - 1), 1.0, gap=0.26)
    c12.dot(0, 1, r_pt=1.6)
    c12.render(T12_FIG_DIR / "fig_hn1205_c12.png")

    _draw_right_prism_oxyz(6.0, 3.0, 3.0, T12_FIG_DIR / "fig_hn1205_ii3.png", show_g=False)

    # iii3: y = (x^2 - x + 1)/(x - 1) = x + 1/(x - 1), va x=1, sa y=x, point (0,-1)
    ci3 = make_exam_graph((-2.8, 4.5), (-3.2, 5.5), xticks=[1], yticks=[-1])
    draw_vertical_asymptote(ci3, 1.0)
    draw_oblique_asymptote(ci3, 1.0, 0.0)
    draw_rational_branches(ci3, lambda x: (x**2 - x + 1) / (x - 1), 1.0, gap=0.28)
    ci3.dot(0, -1, r_pt=1.8)
    ci3.render(T12_FIG_DIR / "fig_hn1205_iii3.png")

    _draw_square_frustum(T12_FIG_DIR / "fig_hn1205_iii5.png", label_dims=False)


# ========================== MOCK EXAM 116 ==========================
def render_e116() -> None:
    # c4: y = (x^2 - 3x + 3)/(x - 2) = x - 1 + 1/(x - 2), va x=2, sa y=x-1
    c4 = make_exam_graph((-2.2, 5.2), (-3.2, 5.0), xticks=[1, 2], yticks=[-1, 1])
    draw_vertical_asymptote(c4, 2.0)
    draw_oblique_asymptote(c4, 1.0, -1.0)
    draw_rational_branches(c4, lambda x: (x**2 - 3 * x + 3) / (x - 2), 2.0, gap=0.28)
    c4.dot(1, 0, r_pt=1.7)
    c4.dot(2, 1, r_pt=1.7)
    c4.render(T12_FIG_DIR / "fig_e116_c4.png")

    # c5: y = -x^3 + 3x + 1, extrema (-1,-1) and (1,3)
    c5 = make_exam_graph((-2.6, 2.6), (-2.6, 4.3), xticks=[-1, 1], yticks=[-1, 1, 3])
    c5.plot_function(lambda x: -(x**3) + 3 * x + 1, (-2.1, 2.2), ylim_clip=(-2.4, 4.1))
    c5.dashed_proj(-1, -1)
    c5.dashed_proj(1, 3)
    c5.dot(0, 1, r_pt=1.7)
    c5.render(T12_FIG_DIR / "fig_e116_c5.png")

    _draw_right_prism_oxyz(6.0, 3.0, 6.0, T12_FIG_DIR / "fig_e116_ii3.png", show_g=True)

    # iii1: y = (x^2 + x + 2)/(x - 2) = x + 3 + 8/(x - 2), va x=2, sa y=x+3 through (-3,0), (0,3)
    ci1 = make_exam_graph((-4.6, 7.6), (-5.2, 11.5), xticks=[-3, 2], yticks=[-1, 3])
    draw_vertical_asymptote(ci1, 2.0)
    draw_oblique_asymptote(ci1, 1.0, 3.0)
    draw_rational_branches(ci1, lambda x: (x**2 + x + 2) / (x - 2), 2.0, gap=0.65)
    ci1.dot(0, -1, r_pt=1.9)
    ci1.dot(0, 3, r_pt=1.7)
    ci1.dot(-3, 0, r_pt=1.7)
    ci1.render(T12_FIG_DIR / "fig_e116_iii1.png")

    _draw_square_frustum(T12_FIG_DIR / "fig_e116_iii3.png", label_dims=True)

    # iii5: reflection diagram across (Oxy) for I1, C, C', M
    s3 = Scene3D(width_pt=275.0, height_pt=205.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.35)
    for p, q in [((0, 0, 0), (8.0, 0, 0)), ((8.0, 0, 0), (8.0, 8.0, 0)), ((8.0, 8.0, 0), (0, 8.0, 0)), ((0, 8.0, 0), (0, 0, 0))]:
        s3.add_line(p, q, color=SLATE, lw=0.8)
    s3.add_line((0, 0, 0), (8.8, 0, 0), color=BLACK, lw=0.9)
    s3.add_line((0, 0, 0), (0, 9.0, 0), color=BLACK, lw=0.9)
    s3.add_line((0, 0, 0), (0, 0, 4.8), color=BLACK, lw=0.9)
    s3.add_label((9.0, 0, 0), "$x$", dx_pt=2.0, dy_pt=4.0, size_pt=9.2)
    s3.add_label((0, 9.2, 0), "$y$", dx_pt=4.0, dy_pt=0.0, size_pt=9.2)
    s3.add_label((0, 0, 5.0), "$z$", dx_pt=-6.0, dy_pt=-2.0, size_pt=9.2)
    s3.add_label((0, 0, 0), "$O$", dx_pt=-7.0, dy_pt=-5.0, size_pt=9.0)

    cp = (6.0, 6.2, 3.8)
    c_neg = (6.0, 6.2, -3.2)
    m_pt = (1.6, 1.4, 0.0)
    # collinear alignment m -> i1 -> c' where i1 is midpoint of m-c'
    i1 = (0.5 * (m_pt[0] + cp[0]), 0.5 * (m_pt[1] + cp[1]), 0.5 * (m_pt[2] + cp[2]))
    s3.add_line(c_neg, cp, color=GRAY, lw=0.9, ls="--")
    s3.add_line(m_pt, cp, color=BLUE, lw=1.35, ls="-")
    s3.add_line(m_pt, c_neg, color=TEAL, lw=1.15, ls="--")
    s3.add_point(i1, color=BLUE, r_pt=2.5)
    s3.add_point(cp, color=BLUE, r_pt=2.5)
    s3.add_point(c_neg, color=NAVY, r_pt=2.5)
    s3.add_point(m_pt, color=RED, r_pt=2.6)
    s3.add_label(i1, "$I_1$", dx_pt=-8.0, dy_pt=-7.0, color=BLUE, bold=True, size_pt=9.2)
    s3.add_label(cp, "$C'$", dx_pt=8.0, dy_pt=-4.0, color=BLUE, bold=True, size_pt=9.2)
    s3.add_label(c_neg, "$C$", dx_pt=8.0, dy_pt=5.0, color=NAVY, bold=True, size_pt=9.2)
    s3.add_label(m_pt, "$M$", dx_pt=-8.0, dy_pt=8.0, color=RED, bold=True, size_pt=9.2)
    s3.add_label((7.2, 1.4, 0.0), "$(Oxy)$", dx_pt=0.0, dy_pt=0.0, color=SLATE, size_pt=8.8)
    s3.render(T12_FIG_DIR / "fig_e116_iii5.png")

    # iii6: histogram for daily distance of 40 staff
    draw_bar_or_hist(
        T12_FIG_DIR / "fig_e116_iii6.png",
        title="Quãng đường đi bộ mỗi ngày của 40 nhân viên",
        xlabel="Quãng đường (km)",
        ylabel="Số nhân viên",
        ylim_max=15.0,
        yticks=[0, 4, 8, 12],
        series=[("Số nhân viên", [4, 10, 12, 10, 4], TEAL)],
        x_centers=[2.0, 4.0, 6.0, 8.0, 10.0],
        bar_width=1.8,
        xtick_positions=[1.0, 3.0, 5.0, 7.0, 9.0, 11.0],
        xtick_labels=["1", "3", "5", "7", "9", "11"],
        xlim=(0.2, 11.8),
    )


if __name__ == "__main__":
    render_hn1205()
    render_e116()
    print("RENDER_BATCH5_HN: PASS (14 figures)")
