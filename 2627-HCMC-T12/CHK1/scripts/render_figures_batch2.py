"""render 15 t12 exam 104-105 figures via typst vector + true-3d engine."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from t12_plot_helpers import (  # noqa: E402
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
    draw_oblique_asymptote,
    draw_rational_branches,
    draw_smooth_extrema_graph,
    draw_vertical_asymptote,
    make_exam_graph,
    make_parallelepiped_scene,
)


def fig_e104_c2() -> None:
    c = make_exam_graph((-2.8, 4.4), (-2.6, 3.6), xticks=[-2, 1, 3])
    c.plot_function(lambda x: -0.1 * (x + 2) * (x - 1) * (x - 3) ** 2, (-2.55, 4.15), ylim_clip=(-2.5, 3.5))
    for xv in (-2, 1, 3):
        c.dot(xv, 0.0, r_pt=1.8)
    c.text(2.2, 2.35, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e104_c2.png")


def fig_e104_c3() -> None:
    c = make_exam_graph((-2.7, 3.7), (-3.9, 4.8), xticks=[-2, -1, 1, 3], yticks=[-3, 1, 2, 4])
    draw_smooth_extrema_graph(c, [(-2, 1), (-1, 4), (1, -3), (3, 2)])
    c.render(T12_FIG_DIR / "fig_e104_c3.png")


def fig_e104_c5() -> None:
    c = make_exam_graph((-2.8, 4.8), (-2.5, 6.2), xticks=[1, (1.5, r"$\frac{3}{2}$")], yticks=[2, 3])
    draw_vertical_asymptote(c, 1.0)
    c.line((-2.7, 2.0), (4.7, 2.0), color=SLATE, lw=0.85, ls="--", zorder=2)
    draw_rational_branches(c, lambda x: (2 * x - 3) / (x - 1), 1.0, gap=0.22)
    c.dot(0, 3, r_pt=1.8)
    c.dot(1.5, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e104_c5.png")


def fig_e104_c6() -> None:
    s3, verts = make_parallelepiped_scene((2.2, 2.5, 2.2), width_pt=225.0, height_pt=185.0)
    A, B, C, D, _, Bp, Cp, _ = verts
    # highlight vec DB and vec B'C'
    s3.add_vector(D, B, color=RED, lw=1.45)
    s3.add_vector(Bp, Cp, color=BLUE, lw=1.45)
    s3.render(T12_FIG_DIR / "fig_e104_c6.png")


def fig_e104_ds3() -> None:
    # 3D house OABC.O'A'B'C' (6x8x4) + pyramid roof S(3,4,7)
    s3 = Scene3D(width_pt=275.0, height_pt=215.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    O, A, B, C = (0.0, 0.0, 0.0), (6.0, 0.0, 0.0), (6.0, 8.0, 0.0), (0.0, 8.0, 0.0)
    Op, Ap, Bp, Cp = (0.0, 0.0, 4.0), (6.0, 0.0, 4.0), (6.0, 8.0, 4.0), (0.0, 8.0, 4.0)
    S = (3.0, 4.0, 7.0)
    # base box + roof pyramid with true HLR
    s3.add_box((0.0, 0.0, 0.0), (6.0, 8.0, 4.0))
    for corner, col in [(Op, RED), (Ap, BLUE), (Bp, RED), (Cp, BLUE)]:
        s3.add_line(S, corner, color=col, lw=1.35)
    s3.add_oxyz_axes(O, (7.6, 9.8, 7.6), solid_from=(6.0, 8.0, 4.0), origin_label="$O$")
    for pt in (S, Bp, Op):
        s3.add_point(pt, color=RED, r_pt=2.1)
    s3.add_label(S, "$S(3;4;7)$", dx_pt=0.0, dy_pt=-10.0, color=RED, bold=True, size_pt=9.0)
    s3.add_label(A, "$A(6;0;0)$", dx_pt=8.0, dy_pt=9.0, ha="left", size_pt=8.5)
    s3.add_label(C, "$C(0;8;0)$", dx_pt=6.0, dy_pt=10.0, ha="left", size_pt=8.5)
    s3.add_label(Bp, "$B'$", dx_pt=8.0, dy_pt=-4.0, bold=True, size_pt=9.2)
    s3.add_label(Op, "$O'(0;0;4)$", dx_pt=-8.0, dy_pt=-2.0, ha="right", size_pt=8.5)
    s3.render(T12_FIG_DIR / "fig_e104_ds3.png")


def fig_e104_ds4() -> None:
    edges = [20, 40, 60, 80, 100, 120]
    freqs = [6, 14, 18, 9, 3]
    centers = [30, 50, 70, 90, 110]
    draw_bar_or_hist(
        T12_FIG_DIR / "fig_e104_ds4.png",
        title="Biểu đồ tần số ghép nhóm thời gian dùng điện thoại ($n = 50$)",
        xlabel="Thời gian sử dụng điện thoại (phút/ngày)",
        ylabel="Số học sinh",
        ylim_max=21.5,
        yticks=[0, 5, 10, 15, 20],
        series=[("Số học sinh", freqs, "#3b82f6")],
        x_centers=centers,
        bar_width=20.0,
        xtick_positions=edges,
        xtick_labels=[str(e) for e in edges],
        xlim=(15.0, 125.0),
    )


def fig_e104_tln3() -> None:
    c = make_exam_graph((-2.5, 7.2), (-6.2, 8.8), width_pt=245.0, height_pt=195.0)
    xl = np.linspace(-2.2, 1.35, 300)
    xr = np.linspace(2.65, 6.8, 300)
    yl = (xl**2 - 3 * xl + 6) / (xl - 2)
    yr = (xr**2 - 3 * xr + 6) / (xr - 2)
    c.fill_between(xr, yr, np.full_like(xr, 8.8), fill="#99f6e4", alpha=0.55)
    c.fill_between(xl, np.full_like(xl, -6.2), yl, fill="#99f6e4", alpha=0.55)
    c.polyline(xl, yl, color=TEAL, lw=1.4)
    c.polyline(xr, yr, color=TEAL, lw=1.4)
    draw_vertical_asymptote(c, 2.0, color=SLATE)
    draw_oblique_asymptote(c, 1.0, -1.0, color=SLATE)
    u = 8.0**0.25
    B = (2 + u, 1 + u + 4 / u)
    A = (2 - u, 1 - u - 4 / u)
    c.line(A, B, color=RED, lw=1.55, zorder=6)
    for pt in (A, B, (2.0, 1.0)):
        c.dot(pt[0], pt[1], r_pt=2.1, color=RED)
    c.text(A[0] - 0.3, A[1] + 0.4, "$A$", ha="right", va="bottom", color=RED, bold=True, size_pt=9.5)
    c.text(B[0] + 0.2, B[1] - 0.4, "$B$", ha="left", va="top", color=RED, bold=True, size_pt=9.5)
    c.text(2.2, 0.35, "$I(2;1)$", ha="left", va="top", color=NAVY, halo=True, size_pt=8.8)
    c.text(4.5, 7.6, "Đất liền xã B", ha="center", va="center", color=TEAL, bold=True, size_pt=8.8)
    c.text(-1.2, -5.0, "Đất liền xã A", ha="center", va="center", color=TEAL, bold=True, size_pt=8.8)
    c.render(T12_FIG_DIR / "fig_e104_tln3.png")


def fig_e104_tln5() -> None:
    s3 = Scene3D(width_pt=265.0, height_pt=205.0, mode="camera", elev_deg=18.0, azim_deg=-48.0)
    B, C, A = (-2.0, 0.0, 5.0), (2.0, 4.0, 9.0), (2.0, 0.0, 3.0)
    H = (-4 / 3, 2 / 3, 17 / 3)
    s3.add_oxyz_axes((-2.5, -1.0, 2.0), (5.5, 5.5, 7.5), labels=("$x$", "$y$", "$z$"), origin_label=None)
    s3.add_line(B, C, color=BLUE, lw=1.6)
    s3.add_line(A, H, color=RED, lw=1.4, ls="--")
    s3.add_right_angle(H, A, C, size_3d=0.45, color=RED)
    for pt, col in [(B, BLUE), (C, BLUE), (A, TEAL), (H, RED)]:
        s3.add_point(pt, color=col, r_pt=2.2)
    s3.add_label(B, "$B(-2;0;5)$", dx_pt=-6.0, dy_pt=8.0, ha="right", size_pt=8.6)
    s3.add_label(C, "$C(2;4;9)$", dx_pt=7.0, dy_pt=-4.0, ha="left", size_pt=8.6)
    s3.add_label(A, "$A(2;0;3)$", dx_pt=7.0, dy_pt=7.0, ha="left", color=TEAL, bold=True, size_pt=8.8)
    s3.add_label(H, "$H$", dx_pt=-7.0, dy_pt=-8.0, color=RED, bold=True, size_pt=9.5)
    s3.render(T12_FIG_DIR / "fig_e104_tln5.png")


def fig_e105_c1() -> None:
    c = make_exam_graph((-2.1, 2.1), (-1.7, 2.6), xticks=[-1, 1], yticks=[-1])
    c.plot_function(lambda x: x**4 - 2 * x**2, (-1.58, 1.58), ylim_clip=(-1.6, 2.5))
    c.dashed_proj(-1, -1)
    c.dashed_proj(1, -1)
    c.dot(0, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e105_c1.png")


def fig_e105_c5() -> None:
    c = make_exam_graph((-2.5, 4.8), (-5.2, 5.5), xticks=[1, 2], yticks=[-2, 2])
    draw_vertical_asymptote(c, 1.0)
    draw_oblique_asymptote(c, 1.0, -1.0)
    draw_rational_branches(c, lambda x: (x**2 - 2 * x + 2) / (x - 1), 1.0, gap=0.22)
    c.dashed_proj(2, 2)
    c.dot(0, -2, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e105_c5.png")


def fig_e105_ds1() -> None:
    c = make_exam_graph((-0.8, 4.5), (-1.6, 4.2), xticks=[1, 2, 3], yticks=[-1, 3])
    c.plot_function(lambda x: (x - 1) * (x - 3), (-0.2, 4.15), ylim_clip=(-1.5, 4.1))
    c.dashed_proj(2, -1)
    for px, py in [(0, 3), (1, 0), (3, 0)]:
        c.dot(px, py, r_pt=1.8)
    c.text(3.35, 2.6, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e105_ds1.png")


def fig_e105_ds2() -> None:
    c = TypstCanvas(width_pt=265.0, height_pt=185.0, xlim=(0.0, 14.5), ylim=(0.0, 565.0), pad=(36, 12, 16, 28), font_size_pt=9.0)
    c.line((0.0, 0.0), (14.5, 0.0), color=BLACK, lw=0.85, zorder=3)
    c.line((0.0, 0.0), (0.0, 565.0), color=BLACK, lw=0.85, zorder=3)
    for yv in (100, 200, 300, 400, 500):
        c.line((0.0, yv), (14.5, yv), color="#cbd5e1", lw=0.55, ls="--", zorder=1)
        c.text(0.0, yv, f"${yv}$", ha="right", va="center", dx_pt=-4.0, size_pt=8.2)
    for xv in (0, 3, 6, 9, 12, 14):
        c.text(xv, 0.0, f"${xv}$", ha="center", va="top", dy_pt=4.0, size_pt=8.2)
    c.plot_function(lambda t: -(t**3) + 12 * t**2 + 27 * t + 8, (0.0, 14.0), ylim_clip=(0.0, 560.0), color=BLUE, lw=1.45)
    c.line((9.0, 0.0), (9.0, 494.0), color=RED, lw=0.85, ls="--", zorder=2)
    c.dot(0, 8, r_pt=2.0, color=RED)
    c.dot(9, 494, r_pt=2.2, color=RED)
    c.arrow((5.5, 490.0), (8.7, 494.0), color=RED, lw=0.9)
    c.text(5.2, 490.0, "Đỉnh quỹ đạo ($t = 9$ s)", ha="right", va="center", color=RED, bold=True, size_pt=8.6)
    c.text(7.2, 0.0, "Thời gian $t$ (giây)", ha="center", va="top", dy_pt=16.0, size_pt=8.8)
    c.text(0.0, 282.0, "Độ cao $h(t)$ (m)", ha="center", va="center", dx_pt=-26.0, rotation_deg=90.0, size_pt=8.8)
    c.render(T12_FIG_DIR / "fig_e105_ds2.png")


def fig_e105_ds3() -> None:
    # 3D room ABCD.A'B'C'D' (8x6x4) with ceiling light I(4,3,4), camera K(8,6,2), wire A->M->K
    s3 = Scene3D(width_pt=275.0, height_pt=210.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    A, B, C, D = (0.0, 0.0, 0.0), (8.0, 0.0, 0.0), (8.0, 6.0, 0.0), (0.0, 6.0, 0.0)
    A1, B1, C1, D1 = (0.0, 0.0, 4.0), (8.0, 0.0, 4.0), (8.0, 6.0, 4.0), (0.0, 6.0, 4.0)
    I, K, M = (4.0, 3.0, 4.0), (8.0, 6.0, 2.0), (8.0, 4.8, 0.0)
    s3.add_box((0.0, 0.0, 0.0), (8.0, 6.0, 4.0))
    s3.add_oxyz_axes(A, (9.8, 7.6, 5.2), solid_from=(8.0, 6.0, 4.0), origin_label=None)
    s3.add_line(A1, C1, color=GRAY, lw=0.75, ls=":")
    s3.add_line(B1, D1, color=GRAY, lw=0.75, ls=":")
    s3.add_line(A, M, color=RED, lw=1.45)
    s3.add_line(M, K, color=RED, lw=1.45)
    for pt, col in [(I, BLUE), (K, TEAL), (M, RED)]:
        s3.add_point(pt, color=col, r_pt=2.3)
    s3.add_label(I, "$I(4;3;4)$", dx_pt=0.0, dy_pt=-9.0, color=BLUE, bold=True, size_pt=8.8)
    s3.add_label(K, "$K(8;6;2)$", dx_pt=8.0, dy_pt=0.0, ha="left", color=TEAL, bold=True, size_pt=8.8)
    s3.add_label(M, "$M$", dx_pt=0.0, dy_pt=9.0, color=RED, bold=True, size_pt=9.4)
    s3.add_label(A, r"$A \equiv O$", dx_pt=-6.0, dy_pt=-6.0, ha="right", size_pt=8.6)
    s3.add_label(B, "$B$", dx_pt=-7.0, dy_pt=7.0, size_pt=9.0)
    s3.add_label(C, "$C$", dx_pt=8.0, dy_pt=7.0, size_pt=9.0)
    s3.add_label(D, "$D$", dx_pt=8.0, dy_pt=-2.0, size_pt=9.0)
    s3.render(T12_FIG_DIR / "fig_e105_ds3.png")


def fig_e105_tln3() -> None:
    L, W, b = 12.0, 8.0, 6.0
    a = 6.0 * math.sqrt(2.0)
    P = (L - a, W)
    Q = (L, W - b)
    Cp = (L - 4.0 * math.sqrt(2.0), 0.0)
    c = TypstCanvas(width_pt=265.0, height_pt=185.0, xlim=(-1.4, 13.0), ylim=(-1.2, 9.0), equal_aspect=True, pad=(10, 10, 10, 10))
    c.rect(0, 0, L, W, fill="white", edge=BLACK, lw=1.1, zorder=1)
    c.polygon([P, Cp, Q], fill="#dbeafe", fill_alpha=0.85, edge=NAVY, lw=1.1, zorder=3)
    c.polyline([P[0], L, Q[0]], [W, W, Q[1]], color=SLATE, lw=0.85, ls="--", zorder=2)
    c.line(P, Q, color=RED, lw=1.6, zorder=5)
    c.dot(Cp[0], Cp[1], r_pt=2.1, color=RED)
    c.text((P[0] + Q[0]) / 2 + 0.35, (P[1] + Q[1]) / 2 + 0.35, "Nếp gấp $y$", ha="left", va="bottom", color=RED, bold=True, size_pt=9.2)
    c.text(L / 2, -0.65, r"$12\text{ cm}$", ha="center", va="top", size_pt=9.5)
    c.text(-0.8, W / 2, r"$8\text{ cm}$", ha="center", va="center", rotation_deg=90.0, size_pt=9.5)
    c.render(T12_FIG_DIR / "fig_e105_tln3.png")


def fig_e105_tln5() -> None:
    s3 = Scene3D(width_pt=265.0, height_pt=210.0, mode="camera", elev_deg=16.0, azim_deg=-52.0)
    G, D, Dp = (1.0, 1.0, 2.0), (4.0, 5.0, 10.0), (4.0, 5.0, -10.0)
    M = (1.5, 5.0 / 3.0, 0.0)
    s3.add_polygon_3d([(0.0, 0.0, 0.0), (5.5, 0.0, 0.0), (5.5, 6.0, 0.0), (0.0, 6.0, 0.0)], fill="#dbeafe", fill_alpha=0.55, edge=NAVY, lw=0.85)
    s3.add_line(G, M, color=RED, lw=1.45)
    s3.add_line(M, D, color=RED, lw=1.45)
    s3.add_line(M, Dp, color=RED, lw=1.15, ls="--")
    s3.add_line(D, Dp, color=SLATE, lw=0.9, ls=":")
    for pt, col in [(G, BLUE), (D, TEAL), (Dp, SLATE), (M, RED)]:
        s3.add_point(pt, color=col, r_pt=2.1)
    s3.add_label(G, "$G(1;1;2)$", dx_pt=-7.0, dy_pt=-8.0, ha="right", color=BLUE, bold=True, size_pt=8.8)
    s3.add_label(D, "$D(4;5;10)$", dx_pt=7.0, dy_pt=-6.0, ha="left", color=TEAL, bold=True, size_pt=8.8)
    s3.add_label(Dp, "$D'(4;5;-10)$", dx_pt=7.0, dy_pt=6.0, ha="left", color=SLATE, size_pt=8.6)
    s3.add_label(M, r"$M \in (Oxy)$", dx_pt=7.0, dy_pt=8.0, ha="left", color=RED, bold=True, size_pt=8.8)
    s3.render(T12_FIG_DIR / "fig_e105_tln5.png")


if __name__ == "__main__":
    fns = [
        fig_e104_c2, fig_e104_c3, fig_e104_c5, fig_e104_c6,
        fig_e104_ds3, fig_e104_ds4, fig_e104_tln3, fig_e104_tln5,
        fig_e105_c1, fig_e105_c5, fig_e105_ds1, fig_e105_ds2,
        fig_e105_ds3, fig_e105_tln3, fig_e105_tln5,
    ]
    for fn in fns:
        fn()
        print("RENDERED:", fn.__name__)
    print(f"BATCH2_RENDER_PASS: {len(fns)} figures (+SVG) at 300 DPI")
