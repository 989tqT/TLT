"""render all vector 300 dpi figures for batch 4 (111-113) and authentic qn 0101 (114)."""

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
    draw_smooth_extrema_graph,
    draw_vertical_asymptote,
    make_exam_graph,
    make_parallelepiped_scene,
)


# helper for classroom lamp 3d diagram
def _draw_room_lamp(
    dims: tuple[float, float, float],
    h_pt: tuple[float, float, float],
    i_pt: tuple[float, float, float],
    out_png: Path,
) -> None:
    lx, ly, lz = dims
    s3 = Scene3D(width_pt=260.0, height_pt=205.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.35)
    verts = s3.add_box((0.0, 0.0, 0.0), (lx, ly, lz))
    a_p, b_p, c_p, d_p, ap, bp, cp, dp = verts
    # extend axes beyond a(0,0,0) = origin
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (lx + 2.2, ly + 2.2, lz + 1.4), solid_from=(lx, ly, lz), origin_label=None)
    # ceiling diagonals + hanging cord hi
    s3.add_line(ap, cp, color=SLATE, lw=0.75, ls="-")
    s3.add_line(bp, dp, color=SLATE, lw=0.75, ls="-")
    s3.add_line(h_pt, i_pt, color=RED, lw=1.35, ls="-")
    s3.add_point(h_pt, color=NAVY, r_pt=2.1)
    s3.add_point(i_pt, color=AMBER, r_pt=2.8)
    s3.add_label(a_p, "$O \\equiv A$", dx_pt=-14.0, dy_pt=-5.0, size_pt=8.8)
    s3.add_label(b_p, "$B$", dx_pt=-8.0, dy_pt=7.0, size_pt=9.2)
    s3.add_label(c_p, "$C$", dx_pt=7.0, dy_pt=7.0, size_pt=9.2)
    s3.add_label(d_p, "$D$", dx_pt=7.0, dy_pt=-2.0, size_pt=9.2)
    s3.add_label(ap, "$A'$", dx_pt=-8.0, dy_pt=-6.0, size_pt=9.2)
    s3.add_label(bp, "$B'$", dx_pt=-9.0, dy_pt=-6.0, size_pt=9.2)
    s3.add_label(cp, "$C'$", dx_pt=8.0, dy_pt=-6.0, size_pt=9.2)
    s3.add_label(dp, "$D'$", dx_pt=8.0, dy_pt=-6.0, size_pt=9.2)
    s3.add_label(h_pt, "$H$", dx_pt=7.0, dy_pt=-6.0, color=NAVY, bold=True, size_pt=9.0)
    s3.add_label(i_pt, "$I$", dx_pt=8.0, dy_pt=2.0, color=RED, bold=True, size_pt=9.2)
    s3.render(out_png)


# helper for sea drone reflection oxyz diagram
def _draw_sea_drone(
    q_xy: tuple[float, float],
    a_lbl: str,
    b_lbl: str,
    q_lbl: str,
    out_png: Path,
) -> None:
    # canonical clean 3d visual matching sea plane (oxy), line delta=oq, island a, boat b, sample point m
    s3 = Scene3D(width_pt=285.0, height_pt=195.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.35)
    # sea plane (oxy) outline on z=0
    p00, p10, p11, p01 = (0.0, 0.0, 0.0), (8.2, 0.0, 0.0), (8.2, 9.6, 0.0), (0.0, 9.6, 0.0)
    s3.add_line(p00, p10, color=SLATE, lw=0.8)
    s3.add_line(p10, p11, color=SLATE, lw=0.8)
    s3.add_line(p11, p01, color=SLATE, lw=0.8)
    s3.add_line(p01, p00, color=SLATE, lw=0.8)
    # coordinate axes at o(0,0,0)
    s3.add_line((0.0, 0.0, 0.0), (9.0, 0.0, 0.0), color=BLACK, lw=0.95)
    s3.add_line((0.0, 0.0, 0.0), (0.0, 10.6, 0.0), color=BLACK, lw=0.95)
    s3.add_line((0.0, 0.0, 0.0), (0.0, 0.0, 4.4), color=BLACK, lw=0.95)
    s3.add_label((9.2, 0.0, 0.0), "$x$", dx_pt=2.0, dy_pt=4.0, size_pt=9.5)
    s3.add_label((0.0, 10.8, 0.0), "$y$", dx_pt=4.0, dy_pt=0.0, size_pt=9.5)
    s3.add_label((0.0, 0.0, 4.6), "$z$", dx_pt=-6.0, dy_pt=-2.0, size_pt=9.5)
    s3.add_label((0.0, 0.0, 0.0), "$O$", dx_pt=-7.0, dy_pt=-5.0, size_pt=9.2)
    # line delta through o -> q -> m -> end
    q_pt = (3.4, 4.5, 0.0)
    m_pt = (4.8, 6.35, 0.0)
    d_end = (6.3, 8.35, 0.0)
    s3.add_line((0.0, 0.0, 0.0), d_end, color=TEAL, lw=1.25)
    s3.add_label(d_end, "$\\Delta$", dx_pt=6.0, dy_pt=4.0, color=TEAL, bold=True, size_pt=9.6)
    # island station a and boat deck b
    a_pt = (6.3, 1.8, 2.3)
    b_pt = (2.7, 8.2, 1.3)
    s3.add_line((6.3, 1.8, 0.0), a_pt, color=GRAY, lw=0.85, ls="--")
    s3.add_line((2.7, 8.2, 0.0), b_pt, color=GRAY, lw=0.85, ls="--")
    # flight path a -> m -> b
    s3.add_line(a_pt, m_pt, color=RED, lw=1.45)
    s3.add_line(m_pt, b_pt, color=RED, lw=1.45)
    s3.add_point(q_pt, color=NAVY, r_pt=2.1)
    s3.add_point(m_pt, color=RED, r_pt=2.5)
    s3.add_point(a_pt, color=BLUE, r_pt=2.5)
    s3.add_point(b_pt, color=BLUE, r_pt=2.5)
    s3.add_label(q_pt, q_lbl, dx_pt=-6.0, dy_pt=9.0, ha="right", color=NAVY, size_pt=8.6)
    s3.add_label(m_pt, "$M$", dx_pt=4.0, dy_pt=13.0, color=RED, bold=True, size_pt=9.4)
    s3.add_label(a_pt, a_lbl, dx_pt=-8.0, dy_pt=-5.0, ha="right", color=BLUE, bold=True, size_pt=8.6)
    s3.add_label(b_pt, b_lbl, dx_pt=6.0, dy_pt=-8.0, ha="left", color=BLUE, bold=True, size_pt=8.6)
    s3.add_label((7.7, 2.2, 0.0), "$(Oxy)$", dx_pt=0.0, dy_pt=0.0, color=SLATE, size_pt=8.8)
    s3.render(out_png)


# helper for equifacial tetrahedron abcd with interior point m
def _draw_tetra_m(out_png: Path, side_lbls: bool = False) -> None:
    s3 = Scene3D(width_pt=220.0, height_pt=205.0, mode="oblique", oblique_alpha=0.42, oblique_beta=0.30)
    c_p = (0.0, 0.0, 0.0)
    d_p = (3.6, 0.5, 0.0)
    b_p = (1.6, 3.0, 0.0)
    a_p = (1.7, 1.3, 3.3)
    m_p = (1.72, 1.2, 0.88)
    # base edges (bd solid or dashed: c-b hidden back edge)
    s3.add_line(c_p, d_p, color=BLACK, lw=1.2)
    s3.add_line(d_p, b_p, color=BLACK, lw=1.2)
    s3.add_line(c_p, b_p, color=BLACK, lw=0.95, ls="--")
    # slant edges
    s3.add_line(a_p, c_p, color=BLACK, lw=1.25)
    s3.add_line(a_p, d_p, color=BLACK, lw=1.25)
    s3.add_line(a_p, b_p, color=BLACK, lw=1.25)
    # inner reinforcement rods ma, mb, mc, md
    for p in (a_p, b_p, c_p, d_p):
        s3.add_line(m_p, p, color=BLUE, lw=0.95, ls="--")
    s3.add_point(m_p, color=RED, r_pt=2.4)
    s3.add_label(a_p, "$A$", dx_pt=0.0, dy_pt=-8.0, size_pt=9.6, bold=True)
    s3.add_label(b_p, "$B$", dx_pt=7.0, dy_pt=-4.0, size_pt=9.6, bold=True)
    s3.add_label(c_p, "$C$", dx_pt=-8.0, dy_pt=3.0, size_pt=9.6, bold=True)
    s3.add_label(d_p, "$D$", dx_pt=7.0, dy_pt=6.0, size_pt=9.6, bold=True)
    s3.add_label(m_p, "$M$", dx_pt=9.0, dy_pt=-2.0, color=RED, bold=True, size_pt=9.4)
    s3.render(out_png)


# ========================== EXAM 111 ==========================
def fig_e111_c2() -> None:
    c = make_exam_graph((-1.5, 3.5), (-3.8, 2.5), xticks=[2], yticks=[-3, 1])
    c.plot_function(lambda x: x**3 - 3 * x**2 + 1, (-1.1, 3.15), ylim_clip=(-3.7, 2.4))
    c.dashed_proj(2, -3)
    c.dot(0, 1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e111_c2.png")


def fig_e111_c3() -> None:
    c = make_exam_graph((-1.7, 4.7), (-2.8, 4.9), xticks=[-1, 1, 3, 4], yticks=[-2, 1, 3, 4])
    draw_smooth_extrema_graph(c, [(-1, 3), (1, -2), (3, 4), (4, 1)])
    c.render(T12_FIG_DIR / "fig_e111_c3.png")


def fig_e111_c5() -> None:
    c = make_exam_graph((-4.4, 2.6), (-4.4, 4.6), xticks=[-2, -1], yticks=[-2, 2])
    draw_vertical_asymptote(c, -1.0)
    draw_oblique_asymptote(c, 1.0, 1.0)
    draw_rational_branches(c, lambda x: (x**2 + 2 * x + 2) / (x + 1), -1.0, gap=0.22)
    c.dashed_proj(-2, -2)
    c.dot(0, 2, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e111_c5.png")


def fig_e111_ds2() -> None:
    c = TypstCanvas(width_pt=255.0, height_pt=178.0, xlim=(-0.9, 11.2), ylim=(-0.3, 3.0), pad=(16.0, 14.0, 12.0, 14.0), font_size_pt=9.5)
    c.setup_exam_axes(
        xticks=[3, 6, 9],
        yticks=[(0.75, "0,75"), (1.5, "1,5"), (2.4375, "2,44")],
        x_label=r"$t\text{ (giờ)}$",
        y_label=r"$h\text{ (m)}$",
        axis_lw=0.88,
    )
    c.plot_function(lambda x: -(x**3) / 216.0 + x**2 / 16.0 + 0.75, (0.0, 9.0), ylim_clip=(-0.2, 2.9), color=BLUE, lw=1.45)
    c.dashed_proj(9.0, 2.4375, color=SLATE, dot_color=BLUE)
    c.dot(0.0, 0.75, r_pt=1.9, color=BLUE)
    c.render(T12_FIG_DIR / "fig_e111_ds2.png")


def fig_e111_ds3() -> None:
    _draw_room_lamp((6.0, 8.0, 3.5), (3.0, 4.0, 3.5), (3.0, 4.0, 2.5), T12_FIG_DIR / "fig_e111_ds3.png")


def fig_e111_tln2() -> None:
    c = TypstCanvas(width_pt=255.0, height_pt=170.0, xlim=(-11.5, 11.5), ylim=(-3.0, 12.0), equal_aspect=True, pad=(10, 10, 10, 10))
    th = math.pi / 3.0
    b = 5.0
    dx = b * math.cos(th)
    h = b * math.sin(th)
    # 3d extruded trapezoid channel
    off_x, off_y = 3.2, 3.6
    # front face
    fx = [-b / 2 - dx, -b / 2, b / 2, b / 2 + dx]
    fy = [h, 0.0, 0.0, h]
    c.polygon(list(zip(fx, fy)), fill="#dbeafe", fill_alpha=0.55, edge=BLUE, lw=1.35, zorder=3)
    c.arc_data(b / 2, 0.0, 1.35, 1.35, 0.0, 60.0, color=RED, lw=1.05, zorder=4)
    # horizontal dashed guide at bottom right
    c.line((b / 2, 0.0), (b / 2 + dx + 1.8, 0.0), color=SLATE, lw=0.85, ls="--", zorder=2)
    # back extruded ribs
    for x0, y0 in zip(fx, fy):
        c.line((x0, y0), (x0 + off_x, y0 + off_y), color=BLACK, lw=0.95, ls="-" if y0 > 0 or x0 > 0 else "--", zorder=2)
    c.polyline([x + off_x for x in fx], [y + off_y for y in fy], color=BLACK, lw=1.0, zorder=2)
    c.text(0.0, -0.5, r"$12\text{ cm}$", ha="center", va="top", size_pt=9.2, bold=True)
    c.text(-b / 2 - dx / 2 - 0.7, h / 2, r"$12\text{ cm}$", ha="right", va="center", size_pt=9.0, bold=True)
    c.text(b / 2 + dx / 2 + 0.7, h / 2, r"$12\text{ cm}$", ha="left", va="center", size_pt=9.0, bold=True)
    c.text(b / 2 + 1.8, 0.85, r"$\theta$", ha="center", va="center", color=RED, bold=True, size_pt=9.8)
    c.render(T12_FIG_DIR / "fig_e111_tln2.png")


def fig_e111_tln5() -> None:
    _draw_tetra_m(T12_FIG_DIR / "fig_e111_tln5.png")


def fig_e111_tln6() -> None:
    draw_bar_or_hist(
        T12_FIG_DIR / "fig_e111_tln6.png",
        title="Thời gian tự học trong tuần của 40 học sinh",
        xlabel="Thời gian (giờ)",
        ylabel="Số học sinh",
        ylim_max=16.5,
        yticks=[0, 4, 8, 12, 16],
        series=[("Số học sinh", [4, 10, 14, 8, 4], BLUE)],
        x_centers=[3.0, 5.0, 7.0, 9.0, 11.0],
        bar_width=1.8,
        xtick_positions=[2.0, 4.0, 6.0, 8.0, 10.0, 12.0],
        xtick_labels=["2", "4", "6", "8", "10", "12"],
        xlim=(1.0, 13.0),
    )


# ========================== EXAM 112 ==========================
def fig_e112_c5() -> None:
    c = make_exam_graph((-3.2, 4.5), (-3.0, 6.2), xticks=[1], yticks=[-1, 2])
    draw_vertical_asymptote(c, 1.0)
    draw_horizontal_asymptote(c, 2.0)
    draw_rational_branches(c, lambda x: (2 * x + 1) / (x - 1), 1.0, gap=0.28)
    c.dot(0, -1, r_pt=1.8)
    c.dot(-0.5, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e112_c5.png")


def fig_e112_ds1() -> None:
    c = make_exam_graph((-1.6, 3.6), (-3.0, 3.2), xticks=[2], yticks=[-2, 2])
    c.plot_function(lambda x: -(x**3) + 3 * x**2 - 2, (-1.1, 3.1), ylim_clip=(-2.9, 3.1))
    c.dashed_proj(2, 2)
    c.dot(0, -2, r_pt=1.8)
    c.dot(1, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e112_ds1.png")


def fig_e112_ds3() -> None:
    c = TypstCanvas(width_pt=255.0, height_pt=165.0, xlim=(-1.0, 11.0), ylim=(-0.8, 7.0), pad=(10, 10, 10, 10))
    # ground horizon & slope hill
    c.line((0.0, 0.5), (10.5, 0.5), color=TEAL, lw=1.0, ls="--", zorder=2)
    c.polyline([0.2, 2.2, 7.2, 10.2], [0.5, 1.3, 4.8, 5.2], color=SLATE, lw=1.1, zorder=2)
    # cable line a -> b
    ax, ay = 1.8, 1.4
    bx, by = 8.4, 5.6
    c.line((ax, ay), (bx, by), color=BLUE, lw=1.45, zorder=4)
    # stations & cabin
    c.rect(1.0, 0.8, 1.2, 0.9, fill="#dbeafe", edge=NAVY, lw=0.9, zorder=5)
    c.rect(8.0, 5.1, 1.3, 1.0, fill="#dbeafe", edge=NAVY, lw=0.9, zorder=5)
    mx, my = (ax + bx) / 2, (ay + by) / 2
    c.rect(mx - 0.55, my - 0.55, 1.1, 0.7, fill="#fef3c7", edge=AMBER, lw=1.0, zorder=6)
    c.dot(ax, ay, r_pt=2.0, color=RED)
    c.dot(bx, by, r_pt=2.0, color=RED)
    c.dot(mx, my, r_pt=2.0, color=NAVY)
    c.text(1.6, 0.3, "Ga đi $A$", ha="center", va="top", size_pt=8.8, bold=True)
    c.text(8.7, 6.3, "Ga đến $B$", ha="center", va="bottom", size_pt=8.8, bold=True)
    c.text(mx, my - 0.95, "$M$", ha="center", va="top", color=NAVY, bold=True, size_pt=9.0)
    c.render(T12_FIG_DIR / "fig_e112_ds3.png")


def fig_e112_tln2() -> None:
    r_cone, h_cone, r_cyl, h_cyl = 9.0, 15.0, 6.0, 5.0
    c = TypstCanvas(width_pt=230.0, height_pt=225.0, xlim=(-11.0, 11.0), ylim=(-2.8, 16.5), equal_aspect=True, pad=(10, 10, 10, 10))
    c.rect(-r_cyl, 0.0, 2 * r_cyl, h_cyl, fill="#bfdbfe", fill_alpha=0.5, edge=None, zorder=1)
    th_back = np.linspace(0.0, math.pi, 100)
    th_front = np.linspace(math.pi, 2.0 * math.pi, 100)
    c.polyline(r_cone * np.cos(th_back), 1.6 * np.sin(th_back), color=BLACK, lw=0.85, ls="--", zorder=2)
    c.polyline(r_cone * np.cos(th_front), 1.6 * np.sin(th_front), color=BLACK, lw=1.1, ls="-", zorder=3)
    c.polyline([-r_cone, 0.0, r_cone], [0.0, h_cone, 0.0], color=BLACK, lw=1.15, zorder=3)
    c.line((-r_cyl, 0.0), (-r_cyl, h_cyl), color=BLUE, lw=1.35, zorder=4)
    c.line((r_cyl, 0.0), (r_cyl, h_cyl), color=BLUE, lw=1.35, zorder=4)
    c.ellipse_data(0.0, h_cyl, r_cyl, 1.1, edge=BLUE, lw=1.2, zorder=5)
    c.polyline(r_cyl * np.cos(th_back), 1.1 * np.sin(th_back), color=BLUE, lw=0.85, ls="--", zorder=4)
    c.polyline(r_cyl * np.cos(th_front), 1.1 * np.sin(th_front), color=BLUE, lw=1.1, ls="-", zorder=4)
    c.line((0.0, 0.0), (0.0, h_cone), color=RED, lw=0.9, ls="-.", zorder=5)
    c.line((0.0, 0.0), (r_cone, 0.0), color=BLACK, lw=0.75, ls="--", zorder=2)
    c.line((0.0, h_cyl), (r_cyl, h_cyl), color=BLUE, lw=0.8, ls="--", zorder=5)
    c.text(0.4, h_cone + 0.3, "$S$", ha="left", va="bottom", bold=True, size_pt=9.6)
    c.text(0.4, 9.2, r"$H = 15\text{ cm}$", ha="left", va="center", color=RED, halo=True, size_pt=8.8)
    c.text(4.5, -1.75, r"$R = 9\text{ cm}$", ha="center", va="top", halo=True, size_pt=8.8)
    c.text(-r_cyl - 0.6, h_cyl / 2, "$h$", ha="right", va="center", color=BLUE, bold=True, size_pt=9.5)
    c.text(r_cyl / 2, h_cyl + 1.25, "$r$", ha="center", va="bottom", color=BLUE, bold=True, size_pt=9.5)
    c.render(T12_FIG_DIR / "fig_e112_tln2.png")


def fig_e112_tln3() -> None:
    c = TypstCanvas(width_pt=210.0, height_pt=210.0, xlim=(-2.5, 22.5), ylim=(-2.5, 22.5), equal_aspect=True, pad=(10, 10, 10, 10))
    # square abcd (20x20), diagonal bd, pool amen (e at (10,10))
    c.rect(0.0, 0.0, 20.0, 20.0, fill=None, edge=BLACK, lw=1.2, zorder=2)
    c.rect(0.0, 10.0, 10.0, 10.0, fill="#bae6fd", fill_alpha=0.75, edge=BLUE, lw=1.3, zorder=3)
    c.line((0.0, 0.0), (20.0, 20.0), color=RED, lw=1.1, zorder=4)
    for px, py in [(0, 20), (0, 0), (20, 0), (20, 20), (0, 10), (10, 20), (10, 10)]:
        c.dot(px, py, r_pt=2.0, color=NAVY)
    c.text(-0.6, 20.5, "$A$", ha="right", va="bottom", bold=True, size_pt=9.4)
    c.text(-0.6, -0.5, "$B$", ha="right", va="top", bold=True, size_pt=9.4)
    c.text(20.6, -0.5, "$C$", ha="left", va="top", bold=True, size_pt=9.4)
    c.text(20.6, 20.5, "$D$", ha="left", va="bottom", bold=True, size_pt=9.4)
    c.text(-0.8, 10.0, "$M$", ha="right", va="center", color=BLUE, bold=True, size_pt=9.4)
    c.text(10.0, 20.7, "$N$", ha="center", va="bottom", color=BLUE, bold=True, size_pt=9.4)
    c.text(10.8, 9.6, "$E$", ha="left", va="top", color=RED, bold=True, size_pt=9.4)
    c.text(5.0, 15.0, r"$\text{Bể bơi}$" + "\n" + r"$h=1{,}5\text{ m}$", ha="center", va="center", color=NAVY, size_pt=8.8, bold=True)
    c.render(T12_FIG_DIR / "fig_e112_tln3.png")


def fig_e112_tln5() -> None:
    _draw_sea_drone((40, 30), "$A(8;31;15)$", "$B(125;75;20)$", "$Q(40;30;0)$", T12_FIG_DIR / "fig_e112_tln5.png")


# ========================== EXAM 113 ==========================
def fig_e113_c1() -> None:
    c = make_exam_graph((-3.2, 2.2), (-2.2, 4.4), xticks=[-2, 0], yticks=[-1, 3])
    draw_smooth_extrema_graph(c, [(-2.6, 3.0), (-2, -1), (0, 3), (1.3, -1.2)], show_dots=False, show_proj=False)
    c.dashed_proj(-2, -1)
    c.dot(0, 3, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e113_c1.png")


def fig_e113_c3() -> None:
    c = make_exam_graph((-1.8, 3.8), (-2.8, 5.8), xticks=[-1, 1, 2, 3], yticks=[-2, 1, 5])
    draw_smooth_extrema_graph(c, [(-1, 1), (0.5, 5), (2, -2), (3, 3)])
    c.render(T12_FIG_DIR / "fig_e113_c3.png")


def fig_e113_c5() -> None:
    c = make_exam_graph((-2.4, 2.4), (-2.2, 4.2), xticks=[-1, 1], yticks=[-1, 1, 3])
    c.plot_function(lambda x: -(x**3) + 3 * x + 1, (-2.05, 2.05), ylim_clip=(-2.1, 4.1))
    c.dashed_proj(-1, -1)
    c.dashed_proj(1, 3)
    c.dot(0, 1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_e113_c5.png")


def fig_e113_ds1() -> None:
    c = make_exam_graph((-1.8, 4.8), (-3.2, 2.8), xticks=[-1, 2, 4])
    c.plot_function(lambda x: 0.14 * (x + 1) * (x - 2) ** 2 * (x - 4), (-1.45, 4.42), ylim_clip=(-3.1, 2.7))
    for xv in (-1, 2, 4):
        c.dot(xv, 0.0, r_pt=1.8)
    c.text(2.9, 1.9, r"$y = f'(x)$", ha="left", va="center", bold=True, size_pt=9.6)
    c.render(T12_FIG_DIR / "fig_e113_ds1.png")


def fig_e113_ds3() -> None:
    # house box oabc.defg (8x6x3) + standing prism roof efn.dgm (m=(0,3,5), n=(8,3,5))
    s3 = Scene3D(width_pt=275.0, height_pt=215.0, mode="oblique", oblique_alpha=0.45, oblique_beta=0.35)
    o, a, b, cc = (0.0, 0.0, 0.0), (8.0, 0.0, 0.0), (8.0, 6.0, 0.0), (0.0, 6.0, 0.0)
    d, e, f, g = (0.0, 0.0, 3.0), (8.0, 0.0, 3.0), (8.0, 6.0, 3.0), (0.0, 6.0, 3.0)
    m, n = (0.0, 3.0, 5.0), (8.0, 3.0, 5.0)
    s3.add_box((0.0, 0.0, 0.0), (8.0, 6.0, 3.0))
    # roof prism lines
    for p1, p2 in [(d, m), (g, m), (e, n), (f, n), (m, n)]:
        s3.add_line(p1, p2, color=BLUE, lw=1.25)
    s3.add_oxyz_axes((0.0, 0.0, 0.0), (10.5, 8.2, 6.2), solid_from=(8.0, 6.0, 5.0), origin_label=None)
    s3.add_label(o, "$O(0;0;0)$", dx_pt=4.0, dy_pt=8.0, ha="left", size_pt=8.2)
    s3.add_label(a, "$A$", dx_pt=-8.0, dy_pt=6.0, size_pt=9.0)
    s3.add_label(b, "$B(8;6;0)$", dx_pt=8.0, dy_pt=7.0, size_pt=8.4)
    s3.add_label(cc, "$C$", dx_pt=7.0, dy_pt=-2.0, size_pt=9.0)
    s3.add_label(d, "$D(0;0;3)$", dx_pt=-8.0, dy_pt=-4.0, ha="right", size_pt=8.4)
    s3.add_label(e, "$E$", dx_pt=-8.0, dy_pt=2.0, size_pt=9.0)
    s3.add_label(f, "$F$", dx_pt=7.0, dy_pt=3.0, size_pt=9.0)
    s3.add_label(g, "$G$", dx_pt=7.0, dy_pt=-4.0, size_pt=9.0)
    s3.add_point(m, color=RED, r_pt=2.2)
    s3.add_point(n, color=RED, r_pt=2.2)
    s3.add_label(m, "$M(0;3;5)$", dx_pt=6.0, dy_pt=-9.0, ha="left", color=RED, bold=True, size_pt=8.5)
    s3.add_label(n, "$N(8;3;5)$", dx_pt=-7.0, dy_pt=-8.0, ha="right", color=RED, bold=True, size_pt=8.5)
    s3.render(T12_FIG_DIR / "fig_e113_ds3.png")


def fig_e113_tln2() -> None:
    # cylinder inscribed in sphere r=6
    r_sph = 6.0
    z_opt = r_sph / math.sqrt(3.0)
    r_cyl = math.sqrt(r_sph**2 - z_opt**2)
    c = TypstCanvas(width_pt=220.0, height_pt=220.0, xlim=(-7.5, 7.5), ylim=(-7.5, 7.5), equal_aspect=True, pad=(10, 10, 10, 10))
    c.rect(-r_cyl, -z_opt, 2 * r_cyl, 2 * z_opt, fill="#bfdbfe", fill_alpha=0.45, edge=None, zorder=1)
    th = np.linspace(0.0, 2.0 * math.pi, 160)
    c.polyline(r_sph * np.cos(th), r_sph * np.sin(th), color=BLACK, lw=1.2, zorder=3)
    c.line((-r_cyl, -z_opt), (-r_cyl, z_opt), color=BLUE, lw=1.35, zorder=4)
    c.line((r_cyl, -z_opt), (r_cyl, z_opt), color=BLUE, lw=1.35, zorder=4)
    c.ellipse_data(0.0, z_opt, r_cyl, 0.95, edge=BLUE, lw=1.2, zorder=5)
    c.ellipse_data(0.0, -z_opt, r_cyl, 0.95, edge=BLUE, lw=1.0, zorder=4)
    c.line((0.0, 0.0), (r_cyl, z_opt), color=RED, lw=1.1, ls="--", zorder=5)
    c.dot(0.0, 0.0, r_pt=1.8, color=BLACK)
    c.text(-0.5, -0.4, "$O$", ha="right", va="top", bold=True, size_pt=9.4)
    c.text(r_cyl * 0.46, z_opt * 0.12, r"$R=6\text{ m}$", ha="center", va="center", color=RED, size_pt=8.8)
    c.render(T12_FIG_DIR / "fig_e113_tln2.png")


def fig_e113_tln3() -> None:
    c = TypstCanvas(width_pt=245.0, height_pt=145.0, xlim=(0.0, 12.0), ylim=(0.0, 7.0), equal_aspect=True, pad=(8, 8, 8, 8))
    c.rect(1.0, 2.4, 3.6, 3.6, fill="#fef3c7", fill_alpha=0.65, edge=AMBER, lw=1.4, zorder=3)
    c.ellipse_data(8.4, 4.2, 1.85, 1.85, fill="#dbeafe", fill_alpha=0.65, edge=BLUE, lw=1.4, zorder=3)
    c.line((1.5, 1.0), (10.5, 1.0), color=RED, lw=1.8, zorder=4)
    c.dot(6.0, 1.0, r_pt=2.1, color=BLACK)
    c.text(2.8, 4.2, "Hình vuông", ha="center", va="center", size_pt=8.6, color=INK)
    c.text(8.4, 4.2, "Đường tròn", ha="center", va="center", size_pt=8.6, color=INK)
    c.text(6.0, 0.45, r"Sợi dây đồng dài $80\text{ cm}$", ha="center", va="top", size_pt=8.8, bold=True)
    c.render(T12_FIG_DIR / "fig_e113_tln3.png")


# ========================== EXAM 114 (AUTHENTIC QUANG NINH 0101) ==========================
def fig_qn0101_c1() -> None:
    # local min (-1,0), local max (1,4), passes (0,2), (2,0)
    c = make_exam_graph((-1.8, 2.8), (-1.2, 4.6), xticks=[-1, 1, 2], yticks=[2, 4])
    c.plot_function(lambda x: -(x**3) + 3 * x + 2, (-1.65, 2.25), ylim_clip=(-1.1, 4.5))
    c.dashed_proj(1, 4)
    c.dot(-1, 0, r_pt=1.8)
    c.dot(0, 2, r_pt=1.8)
    c.dot(2, 0, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_qn0101_c1.png")


def fig_qn0101_c4() -> None:
    c = make_exam_graph((-2.2, 3.6), (-3.5, 5.2), xticks=[1, 2], yticks=[3])
    draw_vertical_asymptote(c, 1.0)
    draw_oblique_asymptote(c, 1.0, 0.0)
    draw_rational_branches(c, lambda x: (x**2 - x + 1) / (x - 1), 1.0, gap=0.22)
    c.dashed_proj(2, 3)
    c.dot(0, -1, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_qn0101_c4.png")


def fig_qn0101_ds2() -> None:
    _draw_room_lamp((6.0, 8.0, 3.6), (3.0, 4.0, 3.6), (3.0, 4.0, 2.8), T12_FIG_DIR / "fig_qn0101_ds2.png")


def fig_qn0101_tln4() -> None:
    c = TypstCanvas(width_pt=255.0, height_pt=178.0, xlim=(-1.1, 14.8), ylim=(-0.2, 2.85), pad=(16.0, 14.0, 12.0, 14.0), font_size_pt=9.5)
    c.setup_exam_axes(
        xticks=[2, 4, 6, 8, 10, 12],
        yticks=[(0.5, "0,5"), 1, (1.5, "1,5"), 2, (2.5, "2,5")],
        x_label=r"$t\text{ (giờ)}$",
        y_label=r"$h\text{ (m)}$",
        axis_lw=0.88,
    )
    c.plot_function(lambda x: -(x**3) / 432.0 + x**2 / 24.0 + 0.5, (0.0, 12.0), ylim_clip=(-0.15, 2.7), color=BLACK, lw=1.45)
    c.dashed_proj(12.0, 2.5, color=SLATE, dot_color=BLACK)
    c.dot(0.0, 0.5, r_pt=1.8)
    c.render(T12_FIG_DIR / "fig_qn0101_tln4.png")


def fig_qn0101_tln5() -> None:
    _draw_tetra_m(T12_FIG_DIR / "fig_qn0101_tln5.png")


def fig_qn0101_tln6() -> None:
    _draw_sea_drone((60, 80), "$A(78;4;25)$", "$B(58;144;9)$", "$Q(60;80;0)$", T12_FIG_DIR / "fig_qn0101_tln6.png")


def main() -> None:
    funcs = [
        fig_e111_c2, fig_e111_c3, fig_e111_c5, fig_e111_ds2, fig_e111_ds3, fig_e111_tln2, fig_e111_tln5, fig_e111_tln6,
        fig_e112_c5, fig_e112_ds1, fig_e112_ds3, fig_e112_tln2, fig_e112_tln3, fig_e112_tln5,
        fig_e113_c1, fig_e113_c3, fig_e113_c5, fig_e113_ds1, fig_e113_ds3, fig_e113_tln2, fig_e113_tln3,
        fig_qn0101_c1, fig_qn0101_c4, fig_qn0101_ds2, fig_qn0101_tln4, fig_qn0101_tln5, fig_qn0101_tln6,
    ]
    for fn in funcs:
        fn()
    print(f"RENDER_BATCH4_QN_OK: {len(funcs)} figures (+SVG) rendered at 300 DPI")


if __name__ == "__main__":
    main()
