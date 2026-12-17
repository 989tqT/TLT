"""render 28 t12 study guide, exam 101-103, and handbook figures via typst vector engine."""

from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from t12_plot_helpers import (  # noqa: E402
    AMBER,
    BLACK,
    BLUE,
    GRAY,
    INK,
    NAVY,
    RED,
    SLATE,
    TEAL,
    T12_FIG_DIR,
    Scene3D,
    TypstCanvas,
    draw_bar_or_hist,
    draw_horizontal_asymptote,
    draw_oblique_asymptote,
    draw_rational_branches,
    draw_vertical_asymptote,
    fmt_num_vn,
    make_exam_graph,
    make_parallelepiped_scene,
    render_panel_grid,
)


def make_guide_figures() -> None:
    # 1. 4 cubic shapes (1x4 panel)
    specs = [
        (r"$a > 0$, có 2 cực trị", lambda t: t**3 - 3 * t, (-2.3, 2.3), (-3.5, 3.5)),
        (r"$a < 0$, có 2 cực trị", lambda t: -t**3 + 3 * t, (-2.3, 2.3), (-3.5, 3.5)),
        (r"$a > 0$, không cực trị", lambda t: t**3 + 0.6 * t, (-1.8, 1.8), (-4.0, 4.0)),
        (r"$a < 0$, không cực trị", lambda t: -t**3 - 0.6 * t, (-1.8, 1.8), (-4.0, 4.0)),
    ]
    panels = []
    for ttl, fn, xl, yl in specs:
        c = make_exam_graph(xl, yl, width_pt=145.0, height_pt=130.0)
        c.plot_function(fn, (xl[0] * 0.9, xl[1] * 0.9), ylim_clip=(yl[0] * 0.95, yl[1] * 0.95), color=BLACK, lw=1.3)
        panels.append((c, ttl))
    render_panel_grid(panels, T12_FIG_DIR / "fig_guide_cubic_types.png", cols=4, col_gutter_pt=8.0)

    # 2. rational asymptotes (1/1 and 2/1)
    c1 = make_exam_graph((-3.5, 5.5), (-3.5, 6.0), xticks=[1], yticks=[2], width_pt=225.0, height_pt=185.0)
    draw_vertical_asymptote(c1, 1.0, color=RED)
    draw_horizontal_asymptote(c1, 2.0, color=TEAL)
    draw_rational_branches(c1, lambda x: (2 * x - 1) / (x - 1), 1.0, gap=0.18, color=BLACK)
    c1.dot(1.0, 2.0, r_pt=2.0, color=RED)
    c1.text(1.15, 2.25, r"$I(1;2)$", ha="left", va="bottom", color=RED, bold=True, halo=True, size_pt=9.0)
    c1.text(3.2, 1.55, r"TCN $y=2$", ha="center", va="top", color=TEAL, bold=True, halo=True, size_pt=8.5)
    c1.text(1.15, -2.8, r"TCĐ $x=1$", ha="left", va="center", color=RED, halo=True, size_pt=8.5)

    c2 = make_exam_graph((-3.5, 5.5), (-6.0, 7.0), xticks=[-1, 1, 3], yticks=[-4, 4], width_pt=225.0, height_pt=185.0)
    draw_vertical_asymptote(c2, 1.0, color=RED)
    draw_oblique_asymptote(c2, 1.0, -1.0, color=TEAL)
    draw_rational_branches(c2, lambda x: (x**2 - 2 * x + 5) / (x - 1), 1.0, gap=0.36, color=BLACK)
    c2.dashed_proj(-1.0, -4.0)
    c2.dashed_proj(3.0, 4.0)
    c2.dot(1.0, 0.0, r_pt=2.0, color=RED)
    c2.text(1.2, -0.5, r"$I(1;0)$", ha="left", va="top", color=RED, bold=True, halo=True, size_pt=9.0)
    c2.text(3.5, 1.7, r"TCX $y=x-1$", ha="center", va="top", color=TEAL, halo=True, size_pt=8.5)

    render_panel_grid(
        [
            (c1, r"Hàm $y=\dfrac{2x-1}{x-1}$ (Bậc 1 / Bậc 1)"),
            (c2, r"Hàm $y=\dfrac{x^2-2x+5}{x-1}$ (Bậc 2 / Bậc 1)"),
        ],
        T12_FIG_DIR / "fig_guide_rational_asymptotes.png",
        cols=2,
        col_gutter_pt=14.0,
    )

    # 3. parallelepiped rule & 4-cable equilibrium in Oxyz
    s_left, verts = make_parallelepiped_scene((2.2, 3.0, 2.3), width_pt=215.0, height_pt=185.0)
    A, B, C, D, Ap, Bp, Cp, Dp = verts
    s_left.add_vector(A, B, color=BLUE, lw=1.35)
    s_left.add_vector(A, D, color=TEAL, lw=1.35)
    s_left.add_vector(A, Ap, color=AMBER, lw=1.35)
    s_left.add_vector(A, Cp, color=RED, lw=1.55)

    s_right = Scene3D(width_pt=215.0, height_pt=185.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    S = (0.0, 0.0, 0.0)
    P_end = (0.0, 0.0, -1.6)
    anc = [(2.0, 0.0, 2.6), (0.0, 2.0, 2.6), (-2.0, 0.0, 2.6), (0.0, -2.0, 2.6)]
    for i in range(4):
        s_right.add_line(anc[i], anc[(i + 1) % 4], color=GRAY, lw=0.85)
    for pt in anc:
        s_right.add_line(S, pt, color=BLACK, lw=1.0)
        mid = tuple(0.48 * v for v in pt)
        s_right.add_vector(S, mid, color=BLUE, lw=1.35)
    s_right.add_vector(S, P_end, color=RED, lw=1.55)
    s_right.add_line(S, (0.0, 0.0, 2.6), color=TEAL, lw=0.85, ls="--")
    s_right.add_label(S, "$S(0;0;0)$", dx_pt=10.0, dy_pt=6.0, ha="left", size_pt=8.8)
    s_right.add_label(anc[0], "$A$", dx_pt=-9.0, dy_pt=4.0, size_pt=9.0)
    s_right.add_label(anc[1], "$B$", dx_pt=8.0, dy_pt=-4.0, size_pt=9.0)
    s_right.add_label(anc[2], "$C$", dx_pt=8.0, dy_pt=-6.0, size_pt=9.0)
    s_right.add_label(anc[3], "$D$", dx_pt=-9.0, dy_pt=-4.0, size_pt=9.0)
    s_right.add_label(P_end, r"$\vec{P}$", dx_pt=8.0, dy_pt=0.0, ha="left", color=RED, bold=True, size_pt=9.5)

    render_panel_grid(
        [
            (s_left.to_canvas(), r"Quy tắc hình hộp: $\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AA'}=\overrightarrow{AC'}$"),
            (s_right.to_canvas(), r"Cân bằng lực 3D: $\vec{F}_1+\vec{F}_2+\vec{F}_3+\vec{F}_4+\vec{P}=\vec{0}$"),
        ],
        T12_FIG_DIR / "fig_guide_oxyz_cube_forces.png",
        cols=2,
        col_gutter_pt=14.0,
    )


def make_exam_101_figures() -> None:
    # c2: y = x^3 - 3x + 1
    c = make_exam_graph((-2.6, 2.6), (-2.2, 4.3), xticks=[-1, 1], yticks=[-1, 1, 3])
    c.plot_function(lambda x: x**3 - 3 * x + 1, (-2.1, 2.1), ylim_clip=(-2.0, 4.1))
    c.dashed_proj(-1, 3)
    c.dashed_proj(1, -1)
    c.dot(0, 1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e101_c2.png")

    # c3: y = -x^3 + 3x + 2 on [0; 2]
    c = make_exam_graph((-0.7, 2.8), (-0.8, 4.8), xticks=[1, 2], yticks=[2, 4])
    c.plot_function(lambda x: -x**3 + 3 * x + 2, (0.0, 2.0), ylim_clip=(-0.8, 4.8))
    c.dashed_proj(1, 4)
    c.dot(0, 2, r_pt=1.9)
    c.dot(2, 0, r_pt=1.9)
    c.render(T12_FIG_DIR / "fig_e101_c3.png")

    # c5: y = x^3 - 3x + 2
    c = make_exam_graph((-2.6, 2.6), (-1.5, 5.2), xticks=[-2, -1, 1], yticks=[2, 4])
    c.plot_function(lambda x: x**3 - 3 * x + 2, (-2.15, 2.1), ylim_clip=(-1.3, 5.0))
    c.dashed_proj(-1, 4)
    for px, py in [(1, 0), (0, 2), (-2, 0)]:
        c.dot(px, py, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e101_c5.png")

    # c6: parallelepiped ABCD.A'B'C'D'
    s3, verts = make_parallelepiped_scene((2.4, 3.2, 2.3), width_pt=225.0, height_pt=185.0)
    A, _, _, _, _, _, Cp, _ = verts
    s3.add_vector(A, Cp, color=RED, lw=1.45)
    s3.render(T12_FIG_DIR / "fig_e101_c6.png")

    # ds3: auditorium 6m x 8m x 5m (scaled 3 x 4 x 2.5)
    s3 = Scene3D(width_pt=265.0, height_pt=210.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    s3.add_box((0.0, 0.0, 0.0), (3.0, 4.0, 2.5))
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (4.0, 5.0, 3.3), solid_from=(3.0, 4.0, 2.5), origin_label="$O$")
    O, A, B, C = (0.0, 0.0, 0.0), (3.0, 0.0, 0.0), (3.0, 4.0, 0.0), (0.0, 4.0, 0.0)
    Op, Ap, Bp, Cp = (0.0, 0.0, 2.5), (3.0, 0.0, 2.5), (3.0, 4.0, 2.5), (0.0, 4.0, 2.5)
    I = (1.5, 2.0, 2.5)
    s3.add_line(Op, Bp, color=GRAY, lw=0.75, ls="--")
    s3.add_line(Ap, Cp, color=GRAY, lw=0.75, ls="--")
    s3.add_line(I, (1.5, 2.0, 0.0), color=TEAL, lw=0.85, ls="--")
    s3.add_vector(I, B, color=RED, lw=1.45)
    s3.add_point(I, color=AMBER, r_pt=2.5)
    s3.add_label(A, "$A(6;0;0)$", dx_pt=8.0, dy_pt=9.0, ha="left", size_pt=8.8)
    s3.add_label(C, "$C(0;8;0)$", dx_pt=5.0, dy_pt=10.0, ha="left", size_pt=8.8)
    s3.add_label(B, "$B$", dx_pt=7.0, dy_pt=6.0, size_pt=9.2)
    s3.add_label(Op, "$O'(0;0;5)$", dx_pt=-8.0, dy_pt=-2.0, ha="right", size_pt=8.8)
    s3.add_label(Ap, "$A'$", dx_pt=-8.0, dy_pt=-4.0, size_pt=9.0)
    s3.add_label(Bp, "$B'$", dx_pt=8.0, dy_pt=-6.0, size_pt=9.0)
    s3.add_label(Cp, "$C'$", dx_pt=8.0, dy_pt=-6.0, size_pt=9.0)
    s3.add_label(I, "$I$ (đèn)", dx_pt=-6.0, dy_pt=-10.0, ha="right", color=AMBER, bold=True, size_pt=9.0)
    s3.render(T12_FIG_DIR / "fig_e101_ds3.png")

    # ds4: grouped bar chart 12A vs 12B
    cats = ["[5;10)", "[10;15)", "[15;20)", "[20;25)", "[25;30)"]
    draw_bar_or_hist(
        T12_FIG_DIR / "fig_e101_ds4.png",
        title="Thời gian đi học của học sinh lớp 12A và 12B",
        xlabel="Thời gian đi học (phút)",
        ylabel="Số học sinh",
        ylim_max=15.0,
        yticks=[0, 3, 6, 9, 12, 15],
        series=[("Lớp 12A", [4, 10, 12, 10, 4], BLUE), ("Lớp 12B", [8, 6, 12, 6, 8], AMBER)],
        x_centers=[0, 1, 2, 3, 4],
        bar_width=0.72,
        xtick_positions=[0, 1, 2, 3, 4],
        xtick_labels=cats,
        xlim=(-0.6, 4.6),
        show_legend=True,
    )

    # tln3: fiber cable across river AD=3 km, DB=8 km
    c = TypstCanvas(width_pt=320.0, height_pt=170.0, xlim=(-1.4, 9.0), ylim=(-1.0, 3.8), equal_aspect=True, pad=(10, 10, 10, 10))
    c.rect(-0.6, 0.0, 9.4, 3.0, fill="#dbeafe", fill_alpha=0.85, edge=None, zorder=0)
    c.line((-0.6, 3.0), (8.8, 3.0), color=NAVY, lw=1.05, zorder=2)
    c.line((-0.6, 0.0), (8.8, 0.0), color=NAVY, lw=1.05, zorder=2)
    c.line((0.0, 0.0), (0.0, 3.0), color=BLACK, lw=0.85, ls="--", zorder=2)
    c.right_angle_2d((0.0, 0.0), (0.0, 3.0), (8.0, 0.0), size_pt=7.0)
    c.line((0.0, 3.0), (2.25, 0.0), color=RED, lw=1.6, zorder=4)
    c.line((2.25, 0.0), (8.0, 0.0), color=TEAL, lw=2.0, zorder=4)
    for pt in [(0.0, 3.0), (0.0, 0.0), (2.25, 0.0), (8.0, 0.0)]:
        c.dot(pt[0], pt[1], r_pt=2.1, color=INK)
    c.text(0.22, 3.15, "$A$ (Trạm nguồn)", ha="left", va="bottom", bold=True, size_pt=9.0)
    c.text(-0.1, -0.35, "$D$", ha="center", va="top", bold=True, size_pt=9.2)
    c.text(2.25, -0.35, "$M$", ha="center", va="top", bold=True, size_pt=9.2)
    c.text(8.0, -0.35, "$B$ (Nhà máy)", ha="center", va="top", bold=True, size_pt=9.0)
    c.text(-0.22, 1.5, "3 km", ha="right", va="center", color=NAVY, bold=True, size_pt=9.0)
    c.text(1.12, -0.35, "$x$", ha="center", va="top", color=RED, size_pt=9.5)
    c.text(5.12, -0.35, "$8-x$", ha="center", va="top", color=TEAL, size_pt=9.5)
    c.text(4.6, 1.65, "Lòng sông rộng 3 km", ha="center", va="center", color=NAVY, italic=True, size_pt=9.0)
    c.text(5.5, 3.45, "Cáp dưới nước (50 tr/km)  —  Cáp trên bờ (30 tr/km)", ha="center", va="center", color=INK, size_pt=8.2)
    c.render(T12_FIG_DIR / "fig_e101_tln3.png")


def make_exam_102_figures() -> None:
    # c1: y = -x^3 + 3x^2
    c = make_exam_graph((-1.5, 3.6), (-2.0, 5.0), xticks=[2, 3], yticks=[4])
    c.plot_function(lambda x: -(x**3) + 3 * x**2, (-1.15, 3.25), ylim_clip=(-1.8, 4.8))
    c.dashed_proj(2, 4)
    c.dot(0, 0, r_pt=1.8)
    c.dot(3, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e102_c1.png")

    # c5: y = (2x-1)/(x-1)
    c = make_exam_graph((-3.0, 5.0), (-3.0, 5.5), xticks=[1], yticks=[1, 2])
    draw_vertical_asymptote(c, 1.0)
    draw_horizontal_asymptote(c, 2.0)
    draw_rational_branches(c, lambda x: (2 * x - 1) / (x - 1), 1.0, gap=0.18)
    c.dot(0, 1, r_pt=1.8)
    c.dot(0.5, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e102_c5.png")

    # c6: cube ABCD.A'B'C'D' with vectors AB and B'D'
    s3, verts = make_parallelepiped_scene((2.4, 2.4, 2.4), width_pt=225.0, height_pt=185.0)
    A, B, _, _, _, Bp, _, Dp = verts
    s3.add_vector(A, B, color=BLUE, lw=1.45)
    s3.add_vector(Bp, Dp, color=RED, lw=1.45)
    s3.render(T12_FIG_DIR / "fig_e102_c6.png")

    # ds1: y = x^3 - 3x^2 + 4
    c = make_exam_graph((-1.8, 3.8), (-1.5, 5.5), xticks=[-1, 2, 3], yticks=[4])
    c.plot_function(lambda x: x**3 - 3 * x**2 + 4, (-1.3, 3.25), ylim_clip=(-1.3, 5.3))
    c.dashed_proj(3, 4)
    for px, py in [(-1, 0), (0, 4), (2, 0)]:
        c.dot(px, py, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e102_ds1.png")

    # ds3: Vung Tau port O(0,0,0) and UAV A(10,20,30) -> B(50,60,10)
    s3 = Scene3D(width_pt=265.0, height_pt=205.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    O = (0.0, 0.0, 0.0)
    A = (10 / 15, 20 / 15, 30 / 15)
    B = (50 / 15, 60 / 15, 10 / 15)
    HA = (10 / 15, 20 / 15, 0.0)
    HB = (50 / 15, 60 / 15, 0.0)
    M = (30 / 15, 40 / 15, 20 / 15)
    s3.add_oxyz_axes(O, (4.3, 4.8, 3.0), origin_label=None)
    s3.add_line(A, HA, color=GRAY, lw=0.8, ls="--")
    s3.add_line(B, HB, color=GRAY, lw=0.8, ls="--")
    s3.add_vector(O, A, color=TEAL, lw=1.25)
    s3.add_vector(O, B, color=TEAL, lw=1.25)
    s3.add_vector(A, B, color=RED, lw=1.55)
    for pt, col in [(O, BLACK), (A, BLUE), (B, BLUE), (M, AMBER), (HA, GRAY)]:
        s3.add_point(pt, color=col, r_pt=2.1)
    s3.add_label(O, "$O$ (Đài quan sát)", dx_pt=-8.0, dy_pt=-8.0, ha="right", size_pt=8.6)
    s3.add_label(A, "$A(10;20;30)$", dx_pt=-4.0, dy_pt=-9.0, ha="center", size_pt=8.6)
    s3.add_label(M, "$M$", dx_pt=7.0, dy_pt=-7.0, color=AMBER, bold=True, size_pt=9.2)
    s3.add_label(B, "$B(50;60;10)$", dx_pt=8.0, dy_pt=-3.0, ha="left", size_pt=8.6)
    s3.add_label(HA, "$H(10;20;0)$", dx_pt=-8.0, dy_pt=10.0, ha="right", size_pt=8.5)
    s3.render(T12_FIG_DIR / "fig_e102_ds3.png")

    # tln3: sheet 16 dm x 10 dm with 4 corner squares side x
    W, H, cut = 16.0, 10.0, 2.0
    c = TypstCanvas(width_pt=275.0, height_pt=185.0, xlim=(-1.8, W + 3.4), ylim=(-2.4, H + 1.5), equal_aspect=True, pad=(10, 10, 10, 10))
    c.rect(0, 0, W, H, fill="#eff6ff", fill_alpha=0.85, edge=NAVY, lw=1.1, zorder=1)
    for cx, cy in [(0, 0), (W - cut, 0), (0, H - cut), (W - cut, H - cut)]:
        c.rect(cx, cy, cut, cut, fill="#fecaca", fill_alpha=0.85, edge=RED, lw=0.95, zorder=2)
        c.line((cx, cy), (cx + cut, cy + cut), color=RED, lw=0.6, zorder=3)
        c.line((cx, cy + cut), (cx + cut, cy), color=RED, lw=0.6, zorder=3)
    c.rect(cut, cut, W - 2 * cut, H - 2 * cut, fill=None, edge=BLUE, lw=0.9, ls="--", zorder=3)
    c.arrow((0, -0.9), (W, -0.9), color=BLACK, lw=0.85, double_head=True)
    c.text(W / 2, -1.7, "16 dm", ha="center", va="center", bold=True, size_pt=9.5)
    c.arrow((W + 0.9, 0), (W + 0.9, H), color=BLACK, lw=0.85, double_head=True)
    c.text(W + 1.4, H / 2, "10 dm", ha="left", va="center", bold=True, size_pt=9.5)
    c.text(cut / 2, H + 0.55, "$x$", ha="center", va="bottom", color=RED, bold=True, size_pt=9.5)
    c.text(-0.55, H - cut / 2, "$x$", ha="right", va="center", color=RED, bold=True, size_pt=9.5)
    c.text(W / 2, H / 2, "Đáy hộp\n$(16-2x) \\times (10-2x)$", ha="center", va="center", color=NAVY, bold=True, size_pt=9.0)
    c.render(T12_FIG_DIR / "fig_e102_tln3.png")

    # tln5: 2 UAVs P1(t)=(3t,0,1), P2(t)=(8,4-4t,4) in clean camera 3D (no box walls!)
    s3 = Scene3D(width_pt=275.0, height_pt=210.0, mode="camera", elev_deg=22.0, azim_deg=-58.0)
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (9.2, 5.2, 5.0), origin_label="$O$")
    s3.add_vector((0.0, 0.0, 1.0), (8.2, 0.0, 1.0), color=BLUE, lw=1.35)
    s3.add_vector((8.0, 4.4, 4.0), (8.0, -6.2, 4.0), color=TEAL, lw=1.35)
    s3.add_line((4.8, 0.0, 1.0), (4.8, 0.0, 0.0), color=GRAY, lw=0.7, ls=":")
    s3.add_line((4.8, 0.0, 1.0), (8.0, -2.4, 4.0), color=RED, lw=1.35, ls="--")
    for pt, col in [((0.0, 0.0, 1.0), BLUE), ((8.0, 4.0, 4.0), TEAL), ((4.8, 0.0, 1.0), RED), ((8.0, -2.4, 4.0), RED)]:
        s3.add_point(pt, color=col, r_pt=2.2)
    s3.add_label((0.0, 0.0, 1.0), "$A(0;0;1)$", dx_pt=7.0, dy_pt=-7.0, ha="left", halo=True, color=BLUE, bold=True, size_pt=8.8)
    s3.add_label((8.0, 4.0, 4.0), "$B(8;4;4)$", dx_pt=6.0, dy_pt=-8.0, ha="left", color=TEAL, bold=True, size_pt=8.8)
    s3.add_label((6.4, -1.2, 2.5), r"$d_{\min}$", dx_pt=-6.0, dy_pt=-2.0, ha="right", halo=True, color=RED, bold=True, size_pt=9.6)
    s3.add_label((3.8, 0.0, 1.0), "UAV 1", dx_pt=0.0, dy_pt=10.0, color=BLUE, size_pt=8.4)
    s3.add_label((8.0, -5.2, 4.0), "UAV 2", dx_pt=8.0, dy_pt=-2.0, ha="left", color=TEAL, size_pt=8.4)
    s3.render(T12_FIG_DIR / "fig_e102_tln5.png")


def make_exam_103_figures() -> None:
    # c2: f'(x) = 0.08*(x+2)*(x-1)^2*(x-3)
    c = make_exam_graph((-2.8, 3.8), (-2.2, 2.8), xticks=[-2, 1, 3])
    c.plot_function(lambda x: 0.08 * (x + 2) * (x - 1) ** 2 * (x - 3), (-2.45, 3.35), ylim_clip=(-2.0, 2.6))
    for xv in (-2, 1, 3):
        c.dot(xv, 0.0, r_pt=1.8)
    c.text(2.5, 1.85, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e103_c2.png")

    # c3: y = x^3 - 3x + 3 on [0; 2]
    c = make_exam_graph((-0.6, 2.8), (-0.8, 5.8), xticks=[1, 2], yticks=[1, 3, 5])
    c.plot_function(lambda x: x**3 - 3 * x + 3, (0.0, 2.0), ylim_clip=(-0.8, 5.8))
    c.dashed_proj(1, 1)
    c.dashed_proj(2, 5)
    c.dot(0, 3, r_pt=1.9)
    c.render(T12_FIG_DIR / "fig_e103_c3.png")

    # c5: y = (x^2 - 2x + 2)/(x - 1)
    c = make_exam_graph((-2.8, 4.8), (-5.5, 5.5), xticks=[1, 2], yticks=[-2, 2])
    draw_vertical_asymptote(c, 1.0)
    draw_oblique_asymptote(c, 1.0, -1.0)
    draw_rational_branches(c, lambda x: (x**2 - 2 * x + 2) / (x - 1), 1.0, gap=0.2)
    c.dashed_proj(2, 2)
    c.dot(0, -2, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e103_c5.png")

    # c6: tetrahedron ABCD with centroid G of BCD
    s3 = Scene3D(width_pt=225.0, height_pt=190.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    B = (0.0, 0.0, 0.0)
    C = (2.2, 1.4, 0.0)
    D = (0.3, 3.2, 0.0)
    A = (0.7, 1.4, 2.8)
    G = tuple((b + c + d) / 3.0 for b, c, d in zip(B, C, D))
    M = tuple((c + d) / 2.0 for c, d in zip(C, D))
    s3.add_polyhedron([A, B, C, D], [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)])
    s3.add_line(B, M, color=GRAY, lw=0.8, ls="--")
    s3.add_vector(A, G, color=RED, lw=1.45)
    s3.add_point(G, color=RED, r_pt=2.1)
    s3.add_label(A, "$A$", dx_pt=0.0, dy_pt=-8.0, size_pt=9.8)
    s3.add_label(B, "$B$", dx_pt=-8.0, dy_pt=4.0, size_pt=9.8)
    s3.add_label(C, "$C$", dx_pt=0.0, dy_pt=9.0, size_pt=9.8)
    s3.add_label(D, "$D$", dx_pt=8.0, dy_pt=2.0, size_pt=9.8)
    s3.add_label(G, "$G$", dx_pt=8.0, dy_pt=7.0, color=RED, bold=True, size_pt=9.5)
    s3.render(T12_FIG_DIR / "fig_e103_c6.png")

    # ds1: y = (-x^2 + 2x - 4)/(x - 2)
    c = make_exam_graph((-2.8, 6.8), (-9.5, 6.5), xticks=[2, 4], yticks=[-6, -2, 2])
    draw_vertical_asymptote(c, 2.0)
    draw_oblique_asymptote(c, -1.0, 0.0)
    draw_rational_branches(c, lambda x: (-(x**2) + 2 * x - 4) / (x - 2), 2.0, gap=0.4)
    c.dashed_proj(4, -6)
    c.dot(0, 2, r_pt=1.8)
    c.dot(2, -2, r_pt=2.0, color=RED)
    c.text(2.25, -1.6, r"$I(2;-2)$", ha="left", va="bottom", color=RED, bold=True, halo=True, size_pt=8.8)
    c.render(T12_FIG_DIR / "fig_e103_ds1.png")

    # ds3: 4 symmetric cables SA, SB, SC, SD (height 4m, radius 3m, weight P = 160 N)
    s3 = Scene3D(width_pt=260.0, height_pt=215.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    s = 1.4
    S = (0.0, 0.0, 0.0)
    G = (0.0, 0.0, 4 / s)
    A, B, C, D = (3 / s, 0.0, 4 / s), (0.0, 3 / s, 4 / s), (-3 / s, 0.0, 4 / s), (0.0, -3 / s, 4 / s)
    anc = [A, B, C, D]
    s3.add_oxyz_axes(S, (3.2, 3.2, 3.8), color=GRAY, lw=0.8, origin_label=None)
    for i in range(4):
        s3.add_line(anc[i], anc[(i + 1) % 4], color=NAVY, lw=0.95)
    for pt in anc:
        s3.add_line(S, pt, color=BLACK, lw=1.0)
        s3.add_vector(S, tuple(0.45 * v for v in pt), color=BLUE, lw=1.35)
    s3.add_vector(S, (0.0, 0.0, -1.5), color=RED, lw=1.6)
    s3.add_point(S, color=RED, r_pt=2.2)
    s3.add_point(G, color=RED, r_pt=2.0)
    s3.add_label(S, "$S(0;0;0)$", dx_pt=10.0, dy_pt=9.0, ha="left", size_pt=8.6)
    s3.add_label(A, "$A(3;0;4)$", dx_pt=-8.0, dy_pt=9.0, ha="right", size_pt=8.5)
    s3.add_label(B, "$B(0;3;4)$", dx_pt=7.0, dy_pt=-4.0, ha="left", size_pt=8.5)
    s3.add_label(C, "$C(-3;0;4)$", dx_pt=8.0, dy_pt=-7.0, ha="left", size_pt=8.5)
    s3.add_label(D, "$D(0;-3;4)$", dx_pt=-8.0, dy_pt=-7.0, ha="right", size_pt=8.5)
    s3.add_label(G, "$G$", dx_pt=7.0, dy_pt=-5.0, size_pt=9.0)
    s3.add_label((0.0, 0.0, -1.5), r"$\vec{P}\ (160\text{ N})$", dx_pt=8.0, dy_pt=0.0, ha="left", color=RED, bold=True, size_pt=8.8)
    s3.render(T12_FIG_DIR / "fig_e103_ds3.png")

    # tln1: y = (x^2 + x + 2)/(x - 1)
    c = make_exam_graph((-3.6, 5.8), (-6.5, 11.5), xticks=[-1, 1, 3], yticks=[-2, 2, 7])
    draw_vertical_asymptote(c, 1.0)
    draw_oblique_asymptote(c, 1.0, 2.0)
    draw_rational_branches(c, lambda x: (x**2 + x + 2) / (x - 1), 1.0, gap=0.36)
    c.dashed_proj(-1, -1)
    c.dashed_proj(3, 7)
    c.dot(0, -2, r_pt=1.8)
    c.text(-2.2, 1.3, r"$y=x+2$", ha="center", va="bottom", color=SLATE, halo=True, size_pt=8.6)
    c.text(1.25, -5.3, r"$x=1$", ha="left", va="center", color=SLATE, halo=True, size_pt=8.6)
    c.render(T12_FIG_DIR / "fig_e103_tln1.png")

    # tln3: parabolic arch y = 9 - x^2 with inscribed rectangle
    c = make_exam_graph((-4.0, 4.0), (-1.2, 10.5), xticks=[-3, 3], yticks=[9], width_pt=245.0, height_pt=195.0)
    xs = np.linspace(-3.0, 3.0, 300)
    ys = 9.0 - xs**2
    c.fill_between(xs, np.zeros_like(xs), ys, fill="#e2e8f0", alpha=0.55)
    c.polyline(xs, ys, color=NAVY, lw=1.45, zorder=5)
    x0 = math.sqrt(3.0)
    y0 = 9.0 - x0**2
    c.rect(-x0, 0.0, 2 * x0, y0, fill="#bfdbfe", fill_alpha=0.72, edge=BLUE, lw=1.25, zorder=4)
    for px, py in [(-x0, 0), (x0, 0), (x0, y0), (-x0, y0)]:
        c.dot(px, py, r_pt=2.0, color=RED)
    c.text(x0 + 0.15, y0 + 0.25, r"$M(x; 9-x^2)$", ha="left", va="bottom", color=BLUE, bold=True, size_pt=8.8)
    c.text(0.0, y0 * 0.5, "Khung kính\nhình chữ nhật", ha="center", va="center", color=NAVY, bold=True, size_pt=9.0)
    c.text(-2.7, 7.6, r"$y = 9 - x^2$", ha="right", va="center", color=NAVY, bold=True, size_pt=9.2)
    c.render(T12_FIG_DIR / "fig_e103_tln3.png")

    # tln5: relay station M on (Oxy) with A(1,2,5), B(5,5,7), B'(5,5,-7)
    s3 = Scene3D(width_pt=285.0, height_pt=210.0, mode="camera", elev_deg=18.0, azim_deg=-52.0)
    s3.add_polygon_3d([(0, 0, 0), (6.5, 0, 0), (6.5, 6.5, 0), (0, 6.5, 0)], fill="#e0f2fe", fill_alpha=0.62, edge=NAVY, lw=0.9)
    A, B, Bp = (1, 2, 5), (5, 5, 7), (5, 5, -7)
    M = (8 / 3, 13 / 4, 0)
    HA, HB = (1, 2, 0), (5, 5, 0)
    s3.add_line(A, HA, color=GRAY, lw=0.85, ls="--")
    s3.add_line(B, HB, color=GRAY, lw=0.85, ls="--")
    s3.add_line(HB, Bp, color=GRAY, lw=0.85, ls="--")
    s3.add_line(A, M, color=RED, lw=1.45)
    s3.add_line(M, B, color=RED, lw=1.45)
    s3.add_line(M, Bp, color=BLUE, lw=1.15, ls="--")
    for pt, col in [(A, NAVY), (B, NAVY), (M, RED), (Bp, BLUE), (HA, GRAY), (HB, GRAY)]:
        s3.add_point(pt, color=col, r_pt=2.1)
    s3.add_label(A, "$A(1;2;5)$", dx_pt=-8.0, dy_pt=-5.0, ha="right", color=NAVY, bold=True, size_pt=9.0)
    s3.add_label(B, "$B(5;5;7)$", dx_pt=8.0, dy_pt=-5.0, ha="left", color=NAVY, bold=True, size_pt=9.0)
    s3.add_label(M, r"$M \in (Oxy)$", dx_pt=8.0, dy_pt=9.0, ha="left", color=RED, bold=True, size_pt=9.0)
    s3.add_label(Bp, "$B'(5;5;-7)$", dx_pt=8.0, dy_pt=4.0, ha="left", color=BLUE, bold=True, size_pt=9.0)
    s3.add_label((0.9, 0.7, 0.0), "$(Oxy)$", dx_pt=0.0, dy_pt=9.0, color=NAVY, bold=True, size_pt=8.8)
    s3.render(T12_FIG_DIR / "fig_e103_tln5.png")


def make_handbook_figures() -> None:
    # 1. HK1 Mindmap & Matrix Score Map
    c = TypstCanvas(width_pt=460.0, height_pt=235.0, xlim=(0.0, 10.6), ylim=(0.0, 5.4), pad=(8, 8, 8, 8))

    def box(cx: float, cy: float, w: float, h: float, text: str, fc: str, ec: str, tc: str = INK, fs: float = 8.4, bold: bool = False) -> None:
        c.rect(cx - w * 0.5, cy - h * 0.5, w, h, fill=fc, edge=ec, lw=1.1, radius=5.0, zorder=3)
        c.text(cx, cy, text, ha="center", va="center", color=tc, size_pt=fs, bold=bold, zorder=6)

    box(
        1.55,
        2.7,
        2.55,
        1.45,
        "TOÁN 12 — CUỐI HK1\nSở GD&ĐT TP.HCM (KNTT)\n90 phút | 10,0 điểm\n34 lệnh (35-40-15-10%)",
        "#0f3d75",
        "#0f3d75",
        tc="white",
        fs=8.4,
        bold=True,
    )
    branches = [
        (
            5.05,
            4.45,
            2.85,
            0.98,
            "#dbeafe",
            BLUE,
            "CHƯƠNG I (5,0 đ — 50%)\nỨng dụng đạo hàm (24 tiết)\n6 TN + 2 Đ/S + 3 TLN",
            [
                (8.55, 4.92, "1.1 Đơn điệu & Cực trị (1,75đ)\n1.2 GTLN – GTNN (1,0đ)"),
                (8.55, 3.98, "1.3 Tiệm cận Đ/N/X (0,75đ)\n1.4 Khảo sát & Tối ưu (1,5đ)"),
            ],
        ),
        (
            5.05,
            2.70,
            2.85,
            0.98,
            "#ccfbf1",
            TEAL,
            "CHƯƠNG II (2,75 đ — 27,5%)\nVectơ & Oxyz (14 tiết)\n3 TN + 1 Đ/S + 2 TLN",
            [
                (8.55, 3.05, "2.1 Vectơ không gian (0,5đ)\n2.2 Hệ trục Oxyz (1,25đ)"),
                (8.55, 2.20, "2.3 Biểu thức tọa độ &\nCực trị / Lực 3D (1,0đ)"),
            ],
        ),
        (
            5.05,
            0.95,
            2.85,
            0.98,
            "#fef3c7",
            AMBER,
            "CHƯƠNG III (2,25 đ — 22,5%)\nThống kê ghép nhóm (12 tiết)\n3 TN + 1 Đ/S + 1 TLN (0 VD/VDC)",
            [
                (8.55, 1.32, "3.1 Khoảng biến thiên R &\nKhoảng tứ phân vị ΔQ (1,25đ)"),
                (8.55, 0.52, "3.2 Phương sai s² &\nĐộ lệch chuẩn s (1,0đ)"),
            ],
        ),
    ]
    for cx, cy, w, h, fc, ec, ttl, leaves in branches:
        c.line((2.82, 2.7), (cx - w * 0.5, cy), color=ec, lw=1.35, zorder=1)
        box(cx, cy, w, h, ttl, fc, ec, tc=INK, fs=8.0, bold=True)
        for lx, ly, ltxt in leaves:
            c.line((cx + w * 0.5, cy), (lx - 1.55, ly), color=ec, lw=1.0, zorder=1)
            box(lx, ly, 3.1, 0.66, ltxt, "white", ec, tc=INK, fs=7.7)
    c.render(T12_FIG_DIR / "fig_handbook_hk1_mindmap.png")

    # 2. Calculator algorithmic traps (2-panel)
    c1 = TypstCanvas(width_pt=235.0, height_pt=180.0, xlim=(1.55, 2.75), ylim=(-0.6, 5.7), pad=(32, 10, 14, 26))
    c1.line((1.55, 0.0), (2.75, 0.0), color=BLACK, lw=0.8, zorder=2)
    c1.line((1.55, -0.6), (1.55, 5.7), color=BLACK, lw=0.8, zorder=2)
    xs_true = np.linspace(1.6, 2.7, 300)
    ys_true = -20.0 * (xs_true - 2.16) ** 2 + 5.0
    c1.polyline(xs_true, ys_true, color=BLUE, lw=1.35, zorder=4)
    xs_coarse = np.linspace(0.0, 10.0, 45)
    mask = (xs_coarse >= 1.6) & (xs_coarse <= 2.7)
    xc = xs_coarse[mask]
    yc = -20.0 * (xc - 2.16) ** 2 + 5.0
    c1.line((1.55, 5.0), (2.75, 5.0), color=TEAL, lw=0.8, ls="--", zorder=2)
    c1.line((1.55, float(np.max(yc))), (2.75, float(np.max(yc))), color=RED, lw=0.8, ls=":", zorder=2)
    for xv, yv in zip(xc, yc):
        c1.dot(float(xv), float(yv), r_pt=2.1, color=RED)
    c1.dot(2.16, 5.0, r_pt=2.5, color=TEAL)
    c1.arrow((1.88, 3.85), (2.045, float(np.max(yc))), color=RED, lw=0.9)
    c1.text(1.60, 3.85, "Nhảy cóc\n(sai số 0,254!)", ha="left", va="top", color=RED, bold=True, halo=True, size_pt=8.0)
    for yv in (0, 2, 4, 5):
        c1.text(1.55, yv, f"${yv}$", ha="right", va="center", dx_pt=-4.0, size_pt=8.0)
    for xv in (1.6, 2.0, 2.4):
        c1.text(xv, -0.6, f"${fmt_num_vn(xv)}$", ha="center", va="top", dy_pt=3.0, size_pt=8.0)
    c1.text(2.15, -0.6, "$x$", ha="center", va="top", dy_pt=14.0, size_pt=8.8)
    c1.text(1.55, 2.6, "$g(x)$", ha="center", va="center", dx_pt=-20.0, rotation_deg=90.0, size_pt=8.8)

    c2 = make_exam_graph((-1.6, 1.6), (-2.2, 4.5), xticks=[-1, 1], yticks=[2], width_pt=225.0, height_pt=180.0)
    c2.plot_function(lambda x: abs(x) + 2 * x, (-1.45, 0.0), color=BLUE, lw=1.35)
    c2.plot_function(lambda x: abs(x) + 2 * x, (0.0, 1.45), color=BLUE, lw=1.35)
    h = 0.55
    p1 = (-h, abs(-h) + 2 * (-h))
    p2 = (h, abs(h) + 2 * h)
    c2.line(p1, p2, color=RED, lw=1.15, ls="--", zorder=5)
    c2.dot(p1[0], p1[1], r_pt=2.0, color=RED)
    c2.dot(p2[0], p2[1], r_pt=2.0, color=RED)
    c2.dot(0, 0, r_pt=2.1, color=AMBER)
    c2.text(0.18, -1.5, "Điểm gãy $x=0$:\n$f'(0)$ không tồn tại,\nmáy vẫn báo $2$!", ha="left", va="center", color=RED, bold=True, halo=True, size_pt=8.0)

    render_panel_grid(
        [
            (c1, "Bẫy 1: Nhảy cóc bước nhảy TABLE (45 dòng)"),
            (c2, "Bẫy 2: Sai phân trung tâm tại điểm gãy"),
        ],
        T12_FIG_DIR / "fig_handbook_calc_traps.png",
        cols=2,
        col_gutter_pt=14.0,
    )


if __name__ == "__main__":
    make_guide_figures()
    make_exam_101_figures()
    make_exam_102_figures()
    make_exam_103_figures()
    make_handbook_figures()
    files = sorted(f for f in os.listdir(T12_FIG_DIR) if f.endswith(".png"))
    print(f"GENERATED {len(files)} PNG FIGURES (+SVG) AT 300 DPI")
