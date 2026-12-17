"""render 25 t12 exam 106-110 figures via typst vector + true-3d engine."""

from __future__ import annotations

import math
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
    draw_smooth_extrema_graph,
    draw_vertical_asymptote,
    make_exam_graph,
    make_parallelepiped_scene,
)


# ========================== EXAM 106 ==========================
def fig_e106_c2() -> None:
    c = make_exam_graph((-2.5, 2.7), (-2.2, 4.4), xticks=[-1, 1], yticks=[-1, 1, 3])
    c.plot_function(lambda x: -(x**3) + 3 * x + 1, (-2.1, 2.2), ylim_clip=(-2.1, 4.3))
    c.dashed_proj(-1, -1)
    c.dashed_proj(1, 3)
    c.dot(0, 1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e106_c2.png")


def fig_e106_c3() -> None:
    c = make_exam_graph((-1.7, 4.7), (-2.9, 5.9), xticks=[-1, 2, 4], yticks=[-2, 2, 3, 5])
    draw_smooth_extrema_graph(c, [(-1, 2), (0, 5), (2, -2), (4, 3)])
    c.render(T12_FIG_DIR / "fig_e106_c3.png")


def fig_e106_c5() -> None:
    c = make_exam_graph((-1.6, 3.6), (-3.0, 3.5), xticks=[1, 2], yticks=[-2, 2])
    c.plot_function(lambda x: x**3 - 3 * x**2 + 2, (-1.05, 3.05), ylim_clip=(-2.9, 3.4))
    c.dashed_proj(2, -2)
    c.dot(0, 2, r_pt=1.8)
    c.dot(1, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e106_c5.png")


def fig_e106_c6() -> None:
    s3, verts = make_parallelepiped_scene((2.2, 2.5, 2.2), width_pt=225.0, height_pt=185.0)
    A, _, C, _, _, Bp, _, Dp = verts
    s3.add_vector(A, C, color=RED, lw=1.45)
    s3.add_vector(Bp, Dp, color=BLUE, lw=1.45)
    s3.render(T12_FIG_DIR / "fig_e106_c6.png")


def fig_e106_tln3() -> None:
    c = make_exam_graph((-100, 950), (-120, 1220), width_pt=255.0, height_pt=190.0)
    c.line((0, 1000), (750, 0), color=RED, lw=1.5, zorder=5)
    c.dashed_proj(270, 640, color=SLATE, dot_color=BLUE)
    c.dot(750, 0, r_pt=2.0, color=NAVY)
    c.dot(0, 1000, r_pt=2.0, color=NAVY)
    c.text(295, 675, "$M$", ha="left", va="bottom", color=BLUE, bold=True, size_pt=9.8)
    c.text(135, 680, r"$270\text{ m}$", ha="center", va="bottom", color=TEAL, size_pt=8.8)
    c.text(310, 320, r"$640\text{ m}$", ha="left", va="center", color=TEAL, size_pt=8.8)
    c.text(755, -80, "$A(x; 0)$", ha="center", va="top", color=NAVY, size_pt=9.0)
    c.text(85, 1020, "$B(0; y)$", ha="left", va="center", color=NAVY, size_pt=9.0)
    c.text(535, 515, "Đoạn đường $AB$", ha="center", va="center", color=RED, rotation_deg=-48.0, size_pt=9.0)
    c.render(T12_FIG_DIR / "fig_e106_tln3.png")


# ========================== EXAM 107 ==========================
def fig_e107_c1() -> None:
    c = make_exam_graph((-1.6, 3.6), (-2.4, 4.2), xticks=[2], yticks=[-1, 3])
    c.plot_function(lambda x: -(x**3) + 3 * x**2 - 1, (-1.05, 3.1), ylim_clip=(-2.3, 4.1))
    c.dashed_proj(2, 3)
    c.dot(0, -1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e107_c1.png")


def fig_e107_c2() -> None:
    c = make_exam_graph((-1.9, 4.9), (-2.6, 2.8), xticks=[-1, 2, 4])
    c.plot_function(lambda x: 0.05 * (x + 1) * (x - 2) ** 2 * (x - 4), (-1.45, 4.45), ylim_clip=(-2.5, 2.7))
    for xv in (-1, 2, 4):
        c.dot(xv, 0.0, r_pt=1.8)
    c.text(2.8, 1.9, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e107_c2.png")


def fig_e107_c5() -> None:
    c = make_exam_graph((-4.5, 4.2), (-4.2, 4.2), xticks=[-1, 2], yticks=[-1, 2])
    draw_vertical_asymptote(c, -1.0)
    draw_horizontal_asymptote(c, -1.0)
    draw_rational_branches(c, lambda x: (-x + 2) / (x + 1), -1.0, gap=0.22)
    c.dot(0, 2, r_pt=1.8)
    c.dot(2, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e107_c5.png")


def fig_e107_tln3() -> None:
    s = 5.0
    r = 2.0 * math.sqrt(2.0)
    c = TypstCanvas(width_pt=235.0, height_pt=235.0, xlim=(-6.2, 6.2), ylim=(-6.4, 6.0), equal_aspect=True, pad=(10, 10, 10, 10))
    A, B, C, D = (-s, -s), (s, -s), (s, s), (-s, s)
    E, F, G, H = (0.0, -r), (r, 0.0), (0.0, r), (-r, 0.0)
    for tri in ([A, B, E], [B, C, F], [C, D, G], [D, A, H]):
        c.polygon(tri, fill="#e2e8f0", fill_alpha=0.68, edge=None, zorder=1)
    c.polygon([E, F, G, H], fill="#dbeafe", fill_alpha=0.85, edge=BLUE, lw=1.3, zorder=2)
    c.polygon([A, B, C, D], fill=None, edge=BLACK, lw=1.15, zorder=3)
    for p, q in [(A, E), (B, E), (B, F), (C, F), (C, G), (D, G), (D, H), (A, H)]:
        c.line(p, q, color=RED, lw=0.95, ls="--", zorder=4)
    c.text(-s - 0.3, -s - 0.3, "$A$", ha="right", va="top", size_pt=9.5)
    c.text(s + 0.3, -s - 0.3, "$B$", ha="left", va="top", size_pt=9.5)
    c.text(s + 0.3, s + 0.3, "$C$", ha="left", va="bottom", size_pt=9.5)
    c.text(-s - 0.3, s + 0.3, "$D$", ha="right", va="bottom", size_pt=9.5)
    c.text(0.0, -r - 0.35, "$E$", ha="center", va="top", color=BLUE, bold=True, size_pt=9.5)
    c.text(r + 0.35, 0.0, "$F$", ha="left", va="center", color=BLUE, bold=True, size_pt=9.5)
    c.text(0.0, r + 0.35, "$G$", ha="center", va="bottom", color=BLUE, bold=True, size_pt=9.5)
    c.text(-r - 0.35, 0.0, "$H$", ha="right", va="center", color=BLUE, bold=True, size_pt=9.5)
    c.text(0.0, 0.0, "Đáy $EFGH$\ncạnh $x$", ha="center", va="center", color=NAVY, size_pt=9.0)
    c.text(0.0, -s - 0.65, r"$10\text{ cm}$", ha="center", va="top", size_pt=9.5)
    c.render(T12_FIG_DIR / "fig_e107_tln3.png")


def fig_e107_tln6() -> None:
    edges = [10, 20, 30, 40, 50, 60]
    freqs = [5, 12, 18, 10, 5]
    centers = [15, 25, 35, 45, 55]
    draw_bar_or_hist(
        T12_FIG_DIR / "fig_e107_tln6.png",
        title="Biểu đồ tần số ghép nhóm thời gian tự học ($n = 50$)",
        xlabel="Thời gian tự học (phút/ngày)",
        ylabel="Số học sinh",
        ylim_max=21.5,
        yticks=[0, 5, 10, 15, 20],
        series=[("Số học sinh", freqs, "#60a5fa")],
        x_centers=centers,
        bar_width=10.0,
        xtick_positions=edges,
        xtick_labels=[str(e) for e in edges],
        xlim=(7.0, 63.0),
    )


# ========================== EXAM 108 ==========================
def fig_e108_c3() -> None:
    c = make_exam_graph((-1.7, 3.7), (-4.9, 4.0), xticks=[-1, 2, 3], yticks=[-4, -2, 1, 3])
    draw_smooth_extrema_graph(c, [(-1, -2), (0, 3), (2, -4), (3, 1)])
    c.render(T12_FIG_DIR / "fig_e108_c3.png")


def fig_e108_c5() -> None:
    c = make_exam_graph((-2.5, 2.8), (-2.0, 5.2), xticks=[-1, 1], yticks=[2, 4])
    c.plot_function(lambda x: -(x**3) + 3 * x + 2, (-2.05, 2.25), ylim_clip=(-1.9, 5.1))
    c.dashed_proj(1, 4)
    c.dot(-1, 0, r_pt=1.8)
    c.dot(0, 2, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e108_c5.png")


def fig_e108_ds1() -> None:
    c = make_exam_graph((-1.8, 5.8), (-5.2, 5.2), xticks=[1, 2, 3], yticks=[-2, 2])
    draw_vertical_asymptote(c, 2.0)
    draw_oblique_asymptote(c, 1.0, -2.0)
    draw_rational_branches(c, lambda x: (x**2 - 4 * x + 5) / (x - 2), 2.0, gap=0.22)
    c.dashed_proj(1, -2)
    c.dashed_proj(3, 2)
    c.dot(2, 0, r_pt=1.8, color=TEAL)
    c.text(4.2, 1.45, "$y = x - 2$", ha="left", va="top", color=SLATE, halo=True, size_pt=8.8)
    c.render(T12_FIG_DIR / "fig_e108_ds1.png")


def fig_e108_ds3() -> None:
    # 3D container crane 4 cables SA, SB, SC, SD; A(3,0,0), B(0,3,0), C(-3,0,0), D(0,-3,0), S(0,0,4)
    s3 = Scene3D(width_pt=265.0, height_pt=210.0, mode="camera", elev_deg=22.0, azim_deg=38.0)
    pts = {"A": (3.0, 0.0, 0.0), "B": (0.0, 3.0, 0.0), "C": (-3.0, 0.0, 0.0), "D": (0.0, -3.0, 0.0), "S": (0.0, 0.0, 4.0)}
    # pyramid S.ABCD with automatic HLR
    verts = [pts["S"], pts["A"], pts["B"], pts["C"], pts["D"]]
    faces = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (1, 4, 3, 2)]
    s3.add_polyhedron(verts, faces, edge_color=NAVY, hidden_color=SLATE, solid_lw=1.1, dashed_lw=0.8)
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (4.0, 4.0, 4.8), color=GRAY, lw=0.8, origin_label="$O$")
    for k in ("A", "B", "C", "D"):
        s3.add_line(pts[k], pts["S"], color=RED, lw=1.2, depth_bias=0.3)
    s3.add_line((0.0, 0.0, 0.0), (0.0, 0.0, 4.0), color=SLATE, lw=0.85, ls="--")
    s3.add_vector((0.0, 0.0, 0.0), (0.0, 0.0, -1.6), color=TEAL, lw=1.55)
    s3.add_label((0.0, 0.0, -1.6), r"$\vec{P}$", dx_pt=8.0, dy_pt=0.0, ha="left", color=TEAL, bold=True, size_pt=9.8)
    s3.add_label(pts["A"], "$A(3;0;0)$", dx_pt=-6.0, dy_pt=9.0, ha="right", size_pt=8.6)
    s3.add_label(pts["B"], "$B(0;3;0)$", dx_pt=7.0, dy_pt=6.0, ha="left", size_pt=8.6)
    s3.add_label(pts["C"], "$C$", dx_pt=8.0, dy_pt=-4.0, size_pt=9.2)
    s3.add_label(pts["D"], "$D$", dx_pt=-8.0, dy_pt=-4.0, size_pt=9.2)
    s3.add_label(pts["S"], "$S(0;0;4)$", dx_pt=6.0, dy_pt=-9.0, ha="left", color=RED, bold=True, size_pt=9.0)
    s3.render(T12_FIG_DIR / "fig_e108_ds3.png")


def fig_e108_tln3() -> None:
    s3 = Scene3D(width_pt=245.0, height_pt=215.0, mode="camera", elev_deg=22.0, azim_deg=-55.0)
    A, B, C, D = (-30, -40, 90), (30, -40, 90), (30, 40, 90), (-30, 40, 90)
    O, I, M = (0, 0, 90), (0, 0, 58), (0, 0, 0)
    s3.add_polygon_3d([A, B, C, D], fill="#e2e8f0", fill_alpha=0.45, edge=NAVY, lw=1.1)
    for p in (A, B, C, D):
        s3.add_line(p, I, color=AMBER, lw=1.35)
    s3.add_line(O, I, color=SLATE, lw=0.85, ls="--")
    s3.add_line(I, M, color=AMBER, lw=1.55)
    s3.add_point(I, color=RED, r_pt=2.3)
    s3.add_point(M, color=BLUE, r_pt=2.8)
    s3.add_label(A, "$A$", dx_pt=-7.0, dy_pt=5.0, size_pt=9.2)
    s3.add_label(B, "$B$", dx_pt=7.0, dy_pt=5.0, size_pt=9.2)
    s3.add_label(C, "$C$", dx_pt=7.0, dy_pt=-5.0, size_pt=9.2)
    s3.add_label(D, "$D$", dx_pt=-7.0, dy_pt=-5.0, size_pt=9.2)
    s3.add_label(O, "$O$", dx_pt=6.0, dy_pt=-6.0, size_pt=8.8)
    s3.add_label(I, "$I$", dx_pt=8.0, dy_pt=0.0, color=RED, bold=True, size_pt=9.5)
    s3.add_label(M, "$M$ (Đèn)", dx_pt=8.0, dy_pt=0.0, ha="left", color=BLUE, bold=True, size_pt=9.2)
    s3.add_label((0, -40, 90), r"$60\text{ cm}$", dx_pt=0.0, dy_pt=9.0, color=NAVY, size_pt=8.5)
    s3.add_label((30, 0, 90), r"$80\text{ cm}$", dx_pt=8.0, dy_pt=0.0, ha="left", color=NAVY, size_pt=8.5)
    s3.render(T12_FIG_DIR / "fig_e108_tln3.png")


# ========================== EXAM 109 ==========================
def fig_e109_c1() -> None:
    c = make_exam_graph((-2.2, 2.3), (-2.2, 3.0), xticks=[-1, 1], yticks=[1, 2])
    c.plot_function(lambda x: -(x**4) + 2 * x**2 + 1, (-1.75, 1.75), ylim_clip=(-2.1, 2.9))
    c.dashed_proj(-1, 2)
    c.dashed_proj(1, 2)
    c.dot(0, 1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e109_c1.png")


def fig_e109_c2() -> None:
    c = make_exam_graph((-3.1, 4.1), (-2.2, 3.2), xticks=[-2, 3])
    c.plot_function(lambda x: -0.35 * (x + 2) * (x - 3), (-2.7, 3.7), ylim_clip=(-2.1, 3.1))
    c.dot(-2, 0, r_pt=1.8)
    c.dot(3, 0, r_pt=1.8)
    c.text(1.7, 2.15, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e109_c2.png")


def fig_e109_c5() -> None:
    c = make_exam_graph((-2.6, 4.6), (-4.5, 4.5), xticks=[1, 2], yticks=[-2, 2])
    draw_vertical_asymptote(c, 1.0)
    draw_oblique_asymptote(c, -1.0, 1.0)
    draw_rational_branches(c, lambda x: (-(x**2) + 2 * x - 2) / (x - 1), 1.0, gap=0.22)
    c.dot(0, 2, r_pt=1.8)
    c.dashed_proj(2, -2)
    c.render(T12_FIG_DIR / "fig_e109_c5.png")


def fig_e109_ds1() -> None:
    c = make_exam_graph((-2.7, 2.7), (-1.8, 5.4), xticks=[-2, -1, 1], yticks=[2, 4])
    c.plot_function(lambda x: x**3 - 3 * x + 2, (-2.25, 2.15), ylim_clip=(-1.7, 5.3))
    c.dashed_proj(-1, 4)
    for px, py in [(-2, 0), (0, 2), (1, 0)]:
        c.dot(px, py, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e109_ds1.png")


def fig_e109_tln3() -> None:
    # right circular cylinder inscribed in cone R=9, H=12 using exact 3D ellipses + silhouette tangents
    R, H, r, h = 9.0, 12.0, 6.0, 4.0
    c = TypstCanvas(width_pt=235.0, height_pt=225.0, xlim=(-11.0, 11.0), ylim=(-2.6, 13.5), equal_aspect=True, pad=(10, 10, 10, 10))
    # cylinder shaded cross-section + ellipses
    c.rect(-r, 0.0, 2 * r, h, fill="#bfdbfe", fill_alpha=0.5, edge=None, zorder=1)
    # cone base back dashed, front solid
    th_back = np.linspace(0.0, math.pi, 100)
    th_front = np.linspace(math.pi, 2.0 * math.pi, 100)
    c.polyline(R * np.cos(th_back), 1.6 * np.sin(th_back), color=BLACK, lw=0.85, ls="--", zorder=2)
    c.polyline(R * np.cos(th_front), 1.6 * np.sin(th_front), color=BLACK, lw=1.1, ls="-", zorder=3)
    c.polyline([-R, 0.0, R], [0.0, H, 0.0], color=BLACK, lw=1.15, zorder=3)
    # cylinder sides & ellipses
    c.line((-r, 0.0), (-r, h), color=BLUE, lw=1.35, zorder=4)
    c.line((r, 0.0), (r, h), color=BLUE, lw=1.35, zorder=4)
    c.ellipse_data(0.0, h, r, 1.1, edge=BLUE, lw=1.2, zorder=5)
    c.polyline(r * np.cos(th_back), 1.1 * np.sin(th_back), color=BLUE, lw=0.85, ls="--", zorder=4)
    c.polyline(r * np.cos(th_front), 1.1 * np.sin(th_front), color=BLUE, lw=1.1, ls="-", zorder=4)
    # axis + labels
    c.line((0.0, 0.0), (0.0, H), color=RED, lw=0.9, ls="-.", zorder=5)
    c.line((0.0, 0.0), (R, 0.0), color=BLACK, lw=0.75, ls="--", zorder=2)
    c.line((0.0, h), (r, h), color=BLUE, lw=0.8, ls="--", zorder=5)
    c.text(0.3, H + 0.3, "$S$", ha="left", va="bottom", bold=True, size_pt=9.8)
    c.text(0.35, 7.3, r"$H = 12\text{ cm}$", ha="left", va="center", color=RED, halo=True, size_pt=8.8)
    c.text(4.5, -1.65, r"$R = 9\text{ cm}$", ha="center", va="top", halo=True, size_pt=8.8)
    c.text(-r - 0.6, h / 2, "$h$", ha="right", va="center", color=BLUE, bold=True, size_pt=9.5)
    c.text(r / 2, h + 1.25, "$r$", ha="center", va="bottom", color=BLUE, bold=True, size_pt=9.5)
    c.render(T12_FIG_DIR / "fig_e109_tln3.png")


# ========================== EXAM 110 ==========================
def fig_e110_c2() -> None:
    c = make_exam_graph((-1.6, 3.6), (-2.0, 4.4), xticks=[2], yticks=[-1, 3])
    c.plot_function(lambda x: x**3 - 3 * x**2 + 3, (-1.0, 3.05), ylim_clip=(-1.9, 4.3))
    c.dashed_proj(2, -1)
    c.dot(0, 3, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e110_c2.png")


def fig_e110_c3() -> None:
    c = make_exam_graph((-2.7, 4.7), (-3.9, 5.9), xticks=[-2, 1, 3, 4], yticks=[-3, -1, 2, 5])
    draw_smooth_extrema_graph(c, [(-2, -3), (1, 5), (3, -1), (4, 2)])
    c.render(T12_FIG_DIR / "fig_e110_c3.png")


def fig_e110_c5() -> None:
    c = make_exam_graph((-4.2, 4.6), (-4.2, 4.8), xticks=[-2, 1], yticks=[-2, 1])
    draw_vertical_asymptote(c, 1.0)
    draw_horizontal_asymptote(c, 1.0)
    draw_rational_branches(c, lambda x: (x + 2) / (x - 1), 1.0, gap=0.25)
    c.dot(0, -2, r_pt=1.8)
    c.dot(-2, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e110_c5.png")


def fig_e110_ds1() -> None:
    c = make_exam_graph((-0.8, 6.7), (-3.5, 5.2), xticks=[1, 3, 5], yticks=[4])
    c.plot_function(lambda x: -(x - 1) * (x - 5), (-0.2, 6.2), ylim_clip=(-3.4, 5.1))
    c.dashed_proj(3, 4)
    c.dot(1, 0, r_pt=1.8)
    c.dot(5, 0, r_pt=1.8)
    c.text(4.3, 3.6, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e110_ds1.png")


def fig_e110_ds3() -> None:
    # 3D gallery room 10x12x6 m; S(5,6,6), P(10,5,2), optimal M(10, 50/12, 0)
    s3 = Scene3D(width_pt=275.0, height_pt=210.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    A, B, C, D = (0.0, 0.0, 0.0), (10.0, 0.0, 0.0), (10.0, 12.0, 0.0), (0.0, 12.0, 0.0)
    S, P, M = (5.0, 6.0, 6.0), (10.0, 5.0, 2.0), (10.0, 50.0 / 12.0, 0.0)
    s3.add_box((0.0, 0.0, 0.0), (10.0, 12.0, 6.0))
    s3.add_oxyz_axes(A, (12.2, 14.5, 7.6), solid_from=(10.0, 12.0, 6.0), origin_label=None)
    s3.add_line(A, M, color=RED, lw=1.45)
    s3.add_line(M, P, color=RED, lw=1.45)
    s3.add_line(S, P, color=BLUE, lw=1.15, ls="--")
    for pt, col in [(S, BLUE), (P, RED), (M, AMBER)]:
        s3.add_point(pt, color=col, r_pt=2.3)
    s3.add_label(A, "$A(O)$", dx_pt=-6.0, dy_pt=-6.0, ha="right", size_pt=8.6)
    s3.add_label(B, "$B(10;0;0)$", dx_pt=8.0, dy_pt=9.0, ha="left", size_pt=8.4)
    s3.add_label(C, "$C$", dx_pt=7.0, dy_pt=7.0, size_pt=9.0)
    s3.add_label(D, "$D$", dx_pt=7.0, dy_pt=-2.0, size_pt=9.0)
    s3.add_label(S, "$S(5;6;6)$", dx_pt=0.0, dy_pt=-9.0, color=BLUE, bold=True, size_pt=8.8)
    s3.add_label(P, "$P(10;5;2)$", dx_pt=8.0, dy_pt=-2.0, ha="left", color=RED, bold=True, size_pt=8.6)
    s3.add_label(M, "$M$", dx_pt=7.0, dy_pt=8.0, color=AMBER, bold=True, size_pt=9.4)
    s3.render(T12_FIG_DIR / "fig_e110_ds3.png")


def main() -> None:
    funcs = [
        fig_e106_c2, fig_e106_c3, fig_e106_c5, fig_e106_c6, fig_e106_tln3,
        fig_e107_c1, fig_e107_c2, fig_e107_c5, fig_e107_tln3, fig_e107_tln6,
        fig_e108_c3, fig_e108_c5, fig_e108_ds1, fig_e108_ds3, fig_e108_tln3,
        fig_e109_c1, fig_e109_c2, fig_e109_c5, fig_e109_ds1, fig_e109_tln3,
        fig_e110_c2, fig_e110_c3, fig_e110_c5, fig_e110_ds1, fig_e110_ds3,
    ]
    for fn in funcs:
        fn()
    print(f"RENDER_BATCH3_OK: {len(funcs)} figures (+SVG) rendered at 300 DPI")


if __name__ == "__main__":
    main()
