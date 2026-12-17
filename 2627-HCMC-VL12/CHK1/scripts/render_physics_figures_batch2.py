"""render 14 vl12 exam 104-110 physics figures (fig13-fig26) via typst vector engine."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from vl12_plot_helpers import (  # noqa: E402
    BLACK,
    C_B,
    C_CU,
    C_DARK,
    C_E,
    C_F,
    C_GRAY,
    C_I,
    C_V,
    TypstCanvas,
    VL12_FIG_DIR,
    draw_odot,
    draw_otimes,
    draw_physics_plot,
    draw_resistor_box,
    fmt_num_vn,
    make_clean_canvas,
    render_panel_grid,
)


def fig13_exam104() -> None:
    a = make_clean_canvas((-2.8, 2.8), (-1.9, 1.9), width_pt=255.0, height_pt=175.0)
    a.rect(-1.5, -1.6, 3.0, 0.55, fill="#ef4444", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(-1.5, 1.05, 3.0, 0.55, fill="#3b82f6", edge=C_DARK, lw=1.0, zorder=2)
    a.text(0.0, -1.32, "Cực N", color="white", bold=True, size_pt=9.5, zorder=4)
    a.text(0.0, 1.32, "Cực S", color="white", bold=True, size_pt=9.5, zorder=4)
    for gx in (-1.1, -0.4, 0.4, 1.1):
        a.arrow((gx, -1.0), (gx, 1.0), color=C_B, lw=1.0, ls=":", head_len_pt=4.2, head_hw_pt=1.5)
    a.text(1.55, 0.4, r"$\vec{B}=0,25$ T", ha="left", color=C_B, bold=True, size_pt=8.5)
    a.line((-2.3, -0.25), (2.3, -0.25), color=C_DARK, lw=2.0)
    draw_odot(a, 0.0, -0.05, r=0.20, color=C_I, lw=1.5)
    a.text(0.55, -0.05, r"Thanh AB ($I\ \odot$)", ha="left", color=C_I, bold=True, size_pt=8.5)
    a.arrow((-0.25, -0.05), (-1.65, -0.05), color=C_F, lw=1.8)
    a.text(-1.65, 0.24, r"$\vec{F}_{\mathrm{từ}}$", color=C_F, bold=True, size_pt=9.5)

    b = make_clean_canvas((-3.0, 3.2), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    b.rect(-1.2, -1.2, 3.0, 2.4, fill="#eff6ff", edge=C_B, lw=1.0, ls="--", zorder=1)
    for gx in (-0.7, 0.3, 1.3):
        for gy in (-0.75, 0.0, 0.75):
            draw_otimes(b, gx, gy, r=0.11, color=C_B, lw=0.85)
    b.rect(-2.2, -0.5, 1.0, 1.0, fill=None, edge=C_CU, lw=2.1, zorder=5)
    b.text(-1.7, 0.74, "a = 20 cm", color="#92400e", bold=True, size_pt=8.4)
    b.arrow((-1.6, 0.0), (-0.7, 0.0), color=C_V, lw=1.7, zorder=7)
    b.text(-1.15, 0.24, r"$\vec{v}=1$ m/s", color=C_V, bold=True, size_pt=8.4)
    b.text(0.3, 1.44, r"Vùng $\vec{B}=0,5$ T ($\otimes$), rộng $d = 60$ cm", color=C_B, bold=True, size_pt=8.5)

    render_panel_grid(
        [
            (a, "Đề 104 — Câu II.1: Thanh AB trên ray trong nam châm chữ U"),
            (b, "Đề 104 — Câu II.2: Khung vuông đi qua vùng từ trường rộng 60 cm"),
        ],
        VL12_FIG_DIR / "fig13_exam104_railgun_AB_and_frame.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig14_exam104() -> None:
    t_ms = np.linspace(0.0, 80.0, 400)
    i_vals = 0.6 * math.sqrt(2.0) * np.cos(2.0 * math.pi * t_ms / 40.0)
    c = draw_physics_plot(
        (0.0, 80.0),
        (-0.98, 0.98),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        "Cường độ dòng điện $i$ (A)",
        xticks=[0, 10, 20, 30, 40, 50, 60, 70, 80],
        yticks=[(-0.6 * math.sqrt(2), r"$-0,6\sqrt{2}$"), (-0.6, "$-0,6$"), (0, "$0$"), (0.6, "$0,6$"), (0.6 * math.sqrt(2), r"$0,6\sqrt{2}$")],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_ms, i_vals, color=C_I, lw=1.55, zorder=5)
    render_panel_grid([(c, r"Đề 104 — Câu II.3: Đồ thị dòng điện $i(t)$ từ dynamo xe đạp ($R = 10\ \Omega$)")], VL12_FIG_DIR / "fig14_exam104_dynamo_it.png", cols=1)


def fig15_exam105() -> None:
    s = [0.0, 0.25, 0.50, 0.75, 1.00]
    F = [0.60 * x for x in s]
    a = draw_physics_plot(
        (0.0, 1.12),
        (0.0, 0.68),
        r"$\sin\alpha$",
        "Lực từ $F$ (N)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[0.0, 0.15, 0.30, 0.45, 0.60],
        width_pt=255.0,
        height_pt=180.0,
        zero_axis_x=False,
    )
    a.polyline(s, F, color=C_B, lw=1.5, zorder=4)
    for si, fi in zip(s, F):
        a.dot(si, fi, r_pt=2.2, color=C_I)
        if si > 0:
            a.text(si - 0.04, fi + 0.025, f"({fmt_num_vn(si)}; {fmt_num_vn(round(fi, 2))})", ha="right", va="bottom", bold=True, halo=True, size_pt=8.0)

    b = make_clean_canvas((-2.6, 2.6), (-1.95, 1.95), width_pt=255.0, height_pt=180.0)
    for gx in (-1.6, 1.6):
        for gy in (-1.2, 0.0, 1.2):
            draw_otimes(b, gx, gy, r=0.12, color=C_B, lw=0.9)
    b.line((-0.9, -1.7), (-0.9, 1.5), color=C_DARK, lw=1.5)
    b.line((0.9, -1.7), (0.9, 1.5), color=C_DARK, lw=1.5)
    b.line((-0.9, 1.5), (0.9, 1.5), color=C_DARK, lw=1.5)
    draw_resistor_box(b, 0.0, 1.5, 0.70, 0.48, "R")
    b.line((-1.05, -0.15), (1.05, -0.15), color=C_CU, lw=3.0, zorder=5)
    b.text(-1.25, -0.15, "M", ha="right", bold=True, size_pt=9.5)
    b.text(1.25, -0.15, "N", ha="left", bold=True, size_pt=9.5)
    b.arrow((0.0, -0.25), (0.0, -1.35), color=C_V, lw=1.8)
    b.text(0.22, -1.15, r"$\vec{v}$", ha="left", color=C_V, bold=True, size_pt=9.8)
    b.arrow((0.0, -0.05), (0.0, 0.85), color=C_F, lw=1.7)
    b.text(0.22, 0.65, r"$\vec{F}_{\mathrm{hãm}}$", ha="left", color=C_F, bold=True, size_pt=9.2)
    b.text(1.6, 1.65, r"$\vec{B}=0,4$ T ($\otimes$)", color=C_B, bold=True, size_pt=8.6)

    render_panel_grid(
        [
            (a, r"Đề 105 — Câu II.1: Đồ thị $F(\sin\alpha)$ ($N=50, L=10$ cm, $I=0,8$ A)"),
            (b, "Đề 105 — Câu II.2: Thanh MN rơi thẳng đứng trong từ trường đều"),
        ],
        VL12_FIG_DIR / "fig15_exam105_F_sinalpha_and_vert_rod.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig16_exam105() -> None:
    t_ms = np.linspace(0.0, 40.0, 400)
    u2 = 24.0 * math.sqrt(2.0) * np.sin(2.0 * math.pi * t_ms / 20.0)
    c = draw_physics_plot(
        (0.0, 40.0),
        (-38.0, 38.0),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        r"Điện áp thứ cấp $u_2$ (V)",
        xticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
        yticks=[(-24 * math.sqrt(2), r"$-24\sqrt{2}$"), (-24, "$-24$"), (0, "$0$"), (24, "$24$"), (24 * math.sqrt(2), r"$24\sqrt{2}$")],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_ms, u2, color=C_B, lw=1.55, zorder=5)
    render_panel_grid([(c, "Đề 105 — Câu II.3: Đồ thị $u_2(t)$ tại nấc c của máy biến áp ($N_1=2200, U_1=220$ V)")], VL12_FIG_DIR / "fig16_exam105_multitap_u2t.png", cols=1)


def fig17_exam106() -> None:
    a = make_clean_canvas((-2.6, 2.6), (-1.9, 1.9), width_pt=255.0, height_pt=175.0)
    for gy in (-1.3, 0.0, 1.3):
        a.arrow((-2.2, gy), (2.2, gy), color=C_B, lw=0.95, ls=":", head_len_pt=4.2, head_hw_pt=1.5)
    a.text(2.1, 1.56, r"$\vec{B}=0,20$ T", ha="right", color=C_B, bold=True, size_pt=8.6)
    a.rect(-0.9, -1.0, 1.8, 2.0, fill=None, edge=C_DARK, lw=1.8, zorder=4)
    a.arrow((-0.4, 1.0), (0.45, 1.0), color=C_I, lw=1.8, zorder=6)
    a.arrow((0.9, 0.45), (0.9, -0.45), color=C_I, lw=1.8, zorder=6)
    a.arrow((0.45, -1.0), (-0.4, -1.0), color=C_I, lw=1.8, zorder=6)
    a.arrow((-0.9, -0.45), (-0.9, 0.45), color=C_I, lw=1.8, zorder=6)
    a.text(-1.12, 1.15, "A", bold=True, size_pt=9.5)
    a.text(1.05, 1.15, "B", bold=True, size_pt=9.5)
    a.text(1.05, -1.22, "C", bold=True, size_pt=9.5)
    a.text(-1.12, -1.22, "D", bold=True, size_pt=9.5)
    a.text(0.0, 1.28, "10 cm", halo=True, size_pt=8.4)
    a.text(1.45, 0.0, "20 cm", halo=True, size_pt=8.4)

    t = [0.0, 0.2, 0.4]
    phi = [0.0, 0.6, 0.0]
    b = draw_physics_plot(
        (0.0, 0.44),
        (0.0, 0.70),
        "Thời gian $t$ (s)",
        r"Từ thông toàn phần $\Phi$ (Wb)",
        xticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        yticks=[0.0, 0.2, 0.4, 0.6],
        width_pt=255.0,
        height_pt=175.0,
        zero_axis_x=False,
    )
    b.fill_between(t, [0.0] * 3, phi, fill=C_E, alpha=0.12)
    b.polyline(t, phi, color=C_E, lw=1.6, zorder=4)
    for ti, pi in zip(t, phi):
        b.dot(ti, pi, r_pt=2.3, color=C_I)

    render_panel_grid(
        [
            (a, r"Đề 106 — Câu II.1: Khung dây ABCD mang dòng $I=3$ A trong $\vec{B}$"),
            (b, r"Đề 106 — Câu II.2: Đồ thị từ thông $\Phi(t)$ dạng tam giác ($R = 2\ \Omega$)"),
        ],
        VL12_FIG_DIR / "fig17_exam106_loop_ABCD_and_Phi_tri.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig18_exam106() -> None:
    a = make_clean_canvas((-2.6, 2.6), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    a.rect(-0.55, -1.1, 1.1, 2.2, fill="#fca5a5", edge=C_I, lw=1.3, zorder=2)
    a.text(0.0, 0.0, "Phôi thép\n(Foucault)", color="#7f1d1d", bold=True, size_pt=8.6, zorder=4)
    for y in np.linspace(-0.85, 0.85, 6):
        a.ellipse_data(-1.05, float(y), 0.13, 0.13, fill="#f59e0b", edge=C_DARK, lw=0.85, zorder=5)
        a.ellipse_data(1.05, float(y), 0.13, 0.13, fill="#f59e0b", edge=C_DARK, lw=0.85, zorder=5)
    a.text(0.0, -1.5, "Cuộn cảm AC cao tần → từ trường biến thiên mạnh", bold=True, size_pt=8.2)

    b = make_clean_canvas((-2.6, 2.6), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    b.ellipse_data(0.0, -0.55, 1.4, 0.9, fill="#fde68a", edge="#92400e", lw=1.2, zorder=2)
    b.text(0.0, -0.55, "Vỏ não & nơ-ron\n(Dòng điện cảm ứng)", color="#78350f", bold=True, size_pt=8.4, zorder=4)
    b.rect(-1.1, 0.55, 2.2, 0.42, fill="#cbd5e1", edge=C_DARK, lw=1.2, zorder=3)
    b.text(0.0, 0.76, "Cuộn phát xung TMS", bold=True, size_pt=8.4, zorder=5)
    for gx in (-0.5, 0.0, 0.5):
        b.arrow((gx, 0.52), (gx, -0.05), color=C_B, lw=1.4, ls="--", head_len_pt=4.6, head_hw_pt=1.7)
    b.text(1.45, 0.22, r"$\vec{B}(t)$ xung", ha="left", color=C_B, bold=True, size_pt=8.6)

    render_panel_grid(
        [
            (a, "Đề 106 — Câu II.3: Lò nung cảm ứng cao tần ($f = 20$ kHz)"),
            (b, "Đề 106 — Câu II.4: Kích thích từ xuyên sọ TMS ($B = 1,8$ T)"),
        ],
        VL12_FIG_DIR / "fig18_exam106_tms_and_furnace.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig19_exam107() -> None:
    a = make_clean_canvas((-2.6, 2.6), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    a.line((-2.3, -0.55), (2.3, -0.55), color=C_DARK, lw=2.0)
    for gx in (-1.6, -0.8, 0.8, 1.6):
        a.arrow((gx, -0.50), (gx, 1.25), color=C_B, lw=0.95, ls=":", head_len_pt=4.2, head_hw_pt=1.5)
    a.text(1.85, 0.85, r"$\vec{B}$", color=C_B, bold=True, size_pt=9.8)
    draw_otimes(a, 0.0, -0.32, r=0.22, color=C_I, lw=1.4)
    a.arrow((0.25, -0.32), (1.45, -0.32), color=C_F, lw=1.8)
    a.text(1.35, -0.02, r"$\vec{F}_{\mathrm{từ}}$", color=C_F, bold=True, size_pt=9.2)
    a.arrow((-0.25, -0.32), (-1.45, -0.32), color=C_V, lw=1.7)
    a.text(-1.5, -0.02, r"$\vec{f}_{\mathrm{ms}}$", color=C_V, bold=True, size_pt=9.2)
    a.text(0.0, -1.15, r"Thanh MN ($m=100$ g, $l=25$ cm, $I\ \otimes$)", bold=True, size_pt=8.4)

    b = make_clean_canvas((-2.6, 2.6), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    for gx in (-1.8, -0.6, 0.6, 1.8):
        draw_odot(b, gx, 1.15, r=0.11, color=C_B, lw=0.85)
    draw_odot(b, -1.8, 0.0, r=0.11, color=C_B, lw=0.85)
    draw_odot(b, 1.8, 0.0, r=0.11, color=C_B, lw=0.85)
    b.line((-2.2, -0.9), (2.2, -0.9), color=C_DARK, lw=1.9)
    b.arc_data(0.0, -0.9, 1.2, 1.2, 0, 180, color=C_I, lw=1.85)
    b.arrow((-1.2, -1.55), (-1.2, -0.92), color=C_V, lw=1.7)
    b.text(-1.58, -1.4, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.5)
    b.line((0.0, -0.9), (0.85, -0.05), color=C_F, lw=1.1, ls="--")
    b.text(0.55, -0.58, "$R = 2$ cm", ha="left", color=C_F, bold=True, size_pt=8.6)
    b.text(1.3, -1.28, "Đầu dò ion", bold=True, size_pt=8.4)
    b.text(1.65, 1.52, r"$\vec{B}=0,4$ T ($\odot$)", color=C_B, bold=True, size_pt=8.5)

    render_panel_grid(
        [
            (a, r"Đề 107 — Câu II.1: Thanh MN có ma sát ($\mu=0,2$) trong $\vec{B}$ lên"),
            (b, "Đề 107 — Câu II.4: Khối phổ kế (Quỹ đạo tròn của ion $q>0$)"),
        ],
        VL12_FIG_DIR / "fig19_exam107_friction_rod_and_mass_spec.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig20_exam107() -> None:
    t_ms = np.linspace(0.0, 30.0, 400)
    e_v = 5.0 * math.pi * np.sin(2.0 * math.pi * t_ms / 20.0)
    c = draw_physics_plot(
        (0.0, 30.0),
        (-18.5, 18.5),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        "Suất điện động $e$ (V)",
        xticks=[0, 5, 10, 15, 20, 25, 30],
        yticks=[(-5 * math.pi, r"$-5\pi$"), (0, "$0$"), (5 * math.pi, r"$5\pi$")],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_ms, e_v, color=C_E, lw=1.55, zorder=5)
    render_panel_grid([(c, r"Đề 107 — Câu II.2: Đồ thị $e(t)$ khung dây quay $3000$ vòng/phút ($N=250, S=50\ \mathrm{cm}^2$)")], VL12_FIG_DIR / "fig20_exam107_rot_coil_et.png", cols=1)


def fig21_exam108() -> None:
    I = [0.0, 0.25, 0.50, 0.75, 1.00]
    Flk = [0.50 + 0.40 * x for x in I]
    a = draw_physics_plot(
        (0.0, 1.12),
        (0.0, 1.05),
        "Cường độ dòng điện $I$ (A)",
        r"Số chỉ lực kế $F_{\mathrm{lk}}$ (N)",
        xticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        yticks=[0.0, 0.25, 0.5, 0.75, 1.0],
        width_pt=255.0,
        height_pt=175.0,
        zero_axis_x=False,
    )
    a.polyline(I, Flk, color=C_F, lw=1.55, zorder=4)
    for xi, fi in zip(I, Flk):
        a.dot(xi, fi, r_pt=2.2, color=C_I)
    a.text(0.08, 0.44, "(0; 0,50)", ha="left", va="top", bold=True, halo=True, size_pt=8.2)
    a.text(0.95, 0.94, "(1,0; 0,90)", ha="right", va="bottom", bold=True, halo=True, size_pt=8.2)

    b = make_clean_canvas((-2.6, 2.6), (-1.7, 1.9), width_pt=255.0, height_pt=175.0)
    b.line((-2.1, -1.2), (2.1, -1.2), color=C_DARK, lw=1.4)
    b.line((-2.1, 1.2), (2.1, -1.2), color=C_DARK, lw=2.0)
    b.arc_data(2.1, -1.2, 0.8, 0.8, 150, 180, color=C_V, lw=1.35)
    b.text(0.9, -1.02, r"$30^\circ$", color=C_V, bold=True, size_pt=9.2)
    b.ellipse_data(0.0, 0.0, 0.18, 0.18, fill=C_CU, edge=C_DARK, lw=1.0, zorder=6)
    for t_pos in (-1.0, 0.9):
        bx, by = t_pos, -t_pos * math.tan(math.radians(30.0))
        b.arrow((bx, by), (bx + 0.55, by + 0.95), color=C_B, lw=1.25, ls=":", head_len_pt=4.5, head_hw_pt=1.6)
    b.text(1.5, 0.9, r"$\vec{B}\perp$ mặt nghiêng", color=C_B, bold=True, size_pt=8.4)
    b.arrow((0.18, -0.10), (1.15, -0.66), color=C_V, lw=1.8)
    b.text(1.05, -0.32, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.5)
    b.arrow((-0.18, 0.10), (-1.05, 0.60), color=C_F, lw=1.7)
    b.text(-1.15, 0.85, r"$\vec{F}_{\mathrm{hãm}}$", color=C_F, bold=True, size_pt=9.2)

    render_panel_grid(
        [
            (a, r"Đề 108 — Câu II.1: Đồ thị $F_{\mathrm{lk}}(I)$ ($N=50, L=10$ cm)"),
            (b, r"Đề 108 — Câu II.2: Thanh MN trượt trên ray nghiêng $30^\circ$"),
        ],
        VL12_FIG_DIR / "fig21_exam108_spring_FI_and_incline.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig22_exam108() -> None:
    t_us = np.linspace(0.0, 80.0, 400)
    i_vals = 12.0 * math.sqrt(2.0) * np.cos(2.0 * math.pi * t_us / 40.0)
    c = draw_physics_plot(
        (0.0, 80.0),
        (-19.0, 19.0),
        r"Thời gian $t$ ($\mu\mathrm{s}$)",
        "Cường độ dòng điện $i$ (A)",
        xticks=[0, 10, 20, 30, 40, 50, 60, 70, 80],
        yticks=[(-12 * math.sqrt(2), r"$-12\sqrt{2}$"), (-12, "$-12$"), (0, "$0$"), (12, "$12$"), (12 * math.sqrt(2), r"$12\sqrt{2}$")],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_us, i_vals, color=C_I, lw=1.55, zorder=5)
    render_panel_grid([(c, "Đề 108 — Câu II.3: Đồ thị dòng cao tần $i(t)$ trong cuộn dây bếp từ ($f=25$ kHz)")], VL12_FIG_DIR / "fig22_exam108_stove_it.png", cols=1)


def fig23_exam109() -> None:
    L_cm = [0, 2, 4, 6, 8, 10]
    F_mN = [2.4 * x for x in L_cm]
    a = draw_physics_plot(
        (0.0, 11.2),
        (0.0, 28.0),
        "Chiều dài đoạn dây $L$ (cm)",
        "Độ lớn lực từ $F$ (mN)",
        xticks=[0, 2, 4, 6, 8, 10],
        yticks=[0, 6, 12, 18, 24],
        width_pt=255.0,
        height_pt=175.0,
        zero_axis_x=False,
    )
    a.polyline(L_cm, F_mN, color=C_B, lw=1.5, zorder=4)
    for li, fi in zip(L_cm, F_mN):
        a.dot(li, fi, r_pt=2.2, color=C_I)
        if li > 0:
            a.text(li - 0.3, fi + 1.0, f"({li}; {fmt_num_vn(round(fi, 1))})", ha="right", va="bottom", bold=True, halo=True, size_pt=7.8)

    t = np.linspace(0.0, 0.30, 500)
    s1 = 0.022
    s2 = s1 * (0.40 / 0.75)
    ec = 0.40 * np.exp(-0.5 * ((t - 0.10) / s1) ** 2) - 0.75 * np.exp(-0.5 * ((t - 0.20) / s2) ** 2)
    b = draw_physics_plot(
        (0.0, 0.30),
        (-0.92, 0.62),
        "Thời gian $t$ (s)",
        "Suất điện động cảm ứng $e_c$ (V)",
        xticks=[0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3],
        yticks=[-0.8, -0.4, 0.0, 0.4],
        width_pt=255.0,
        height_pt=175.0,
    )
    b.polyline(t, ec, color=C_I, lw=1.55, zorder=5)
    b.text(0.075, 0.44, "+0,40 V\n(vào ống)", color=C_B, bold=True, halo=True, size_pt=8.0)
    b.text(0.245, -0.68, "−0,75 V\n(ra khỏi ống)", color=C_I, bold=True, halo=True, size_pt=8.0)

    render_panel_grid(
        [
            (a, "Đề 109 — Câu II.1: Đồ thị $F(L)$ khi giữ cố định $I = 2,0$ A"),
            (b, "Đề 109 — Câu II.2: Xung $e_c(t)$ khi thả nam châm rơi xuyên ống dây"),
        ],
        VL12_FIG_DIR / "fig23_exam109_FL_graph_and_magnet_pulse.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig24_exam109() -> None:
    t_ms = np.linspace(0.0, 40.0, 400)
    u = 380.0 * math.sqrt(2.0) * np.cos(2.0 * math.pi * t_ms / 20.0)
    c = draw_physics_plot(
        (0.0, 40.0),
        (-590.0, 590.0),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        "Điện áp phát $u$ (V)",
        xticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
        yticks=[(-380 * math.sqrt(2), r"$-380\sqrt{2}$"), (-380, "$-380$"), (0, "$0$"), (380, "$380$"), (380 * math.sqrt(2), r"$380\sqrt{2}$")],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_ms, u, color=C_F, lw=1.55, zorder=5)
    render_panel_grid([(c, "Đề 109 — Câu II.3: Đồ thị điện áp $u(t)$ máy phát công nghiệp ($p=6, n=500$ vòng/phút)")], VL12_FIG_DIR / "fig24_exam109_gen_ut.png", cols=1)


def fig25_exam110() -> None:
    a = make_clean_canvas((-2.8, 2.8), (-1.8, 1.8), width_pt=255.0, height_pt=175.0)
    for gx in (-0.6, 0.8, 2.0):
        for gy in (-1.2, 1.2):
            draw_odot(a, gx, gy, r=0.11, color=C_B, lw=0.85)
    a.line((-2.1, 0.85), (2.2, 0.85), color=C_DARK, lw=1.5)
    a.line((-2.1, -0.85), (2.2, -0.85), color=C_DARK, lw=1.5)
    for rx, lbl in ((-2.1, r"$R_1=2\Omega$"), (-1.15, r"$R_2=6\Omega$")):
        a.line((rx, -0.85), (rx, 0.85), color=C_DARK, lw=1.4)
        draw_resistor_box(a, rx, 0.0, 0.56, 0.72, lbl)
    a.line((0.55, -1.0), (0.55, 1.0), color=C_CU, lw=3.0, zorder=5)
    a.text(0.55, 1.20, "M", bold=True, size_pt=9.5)
    a.text(0.55, -1.28, "N", bold=True, size_pt=9.5)
    a.arrow((0.65, 0.0), (1.95, 0.0), color=C_V, lw=1.8)
    a.text(1.55, 0.28, r"$\vec{v}=3$ m/s", color=C_V, bold=True, size_pt=8.8)
    a.text(1.80, 1.50, r"$\vec{B}=0,25$ T ($\odot$)", color=C_B, bold=True, size_pt=8.6)

    # right: 3-trial bar chart
    b = TypstCanvas(width_pt=255.0, height_pt=175.0, xlim=(-0.6, 2.6), ylim=(90.0, 107.0), pad=(40, 12, 14, 28), font_size_pt=8.8)
    b.line((-0.6, 90.0), (2.6, 90.0), color=BLACK, lw=0.85)
    b.line((-0.6, 90.0), (-0.6, 107.0), color=BLACK, lw=0.85)
    for yv in (92, 96, 100, 104):
        b.line((-0.6, yv), (2.6, yv), color="#e2e8f0", lw=0.55, ls="--", zorder=1)
        b.text(-0.6, yv, f"${yv}$", ha="right", va="center", dx_pt=-4.0, size_pt=8.0)
    b.line((-0.6, 100.0), (2.6, 100.0), color=C_I, lw=1.25, ls="--", zorder=5)
    cols = ["#60a5fa", "#3b82f6", "#2563eb"]
    for idx, (lbl, val, col) in enumerate(zip(["Lần 1", "Lần 2", "Lần 3"], [98.0, 102.0, 100.0], cols)):
        b.rect(idx - 0.24, 90.0, 0.48, val - 90.0, fill=col, fill_alpha=0.88, edge=C_DARK, lw=0.9, zorder=3)
        b.text(idx, val + 0.4, f"{val:.1f} mT", va="bottom", bold=True, size_pt=8.0, zorder=6)
        b.text(idx, 90.0, lbl, va="top", dy_pt=4.0, size_pt=8.2)
    b.text(1.5, 92.0, r"$\overline{B} = 100,0$ mT", color=C_I, bold=True, halo=True, size_pt=8.4)
    b.text(-0.6, 98.5, "Cảm ứng từ $B$ (mT)", rotation_deg=90.0, dx_pt=-28.0, bold=True, size_pt=8.4)

    render_panel_grid(
        [
            (a, r"Đề 110 — Câu II.2: Thanh MN trượt nối $R_1 \parallel R_2$ trong $\vec{B}\ (\odot)$"),
            (b, "Đề 110 — Câu II.1: Kết quả 3 lần đo cảm ứng từ bằng cân điện tử"),
        ],
        VL12_FIG_DIR / "fig25_exam110_rod_parallel_R_and_balance.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig26_exam110() -> None:
    t_ms = np.linspace(0.0, 30.0, 400)
    i1 = 1.0 * np.cos(2.0 * math.pi * t_ms / 20.0)
    i2 = 4.0 * np.cos(2.0 * math.pi * t_ms / 20.0)
    c = draw_physics_plot(
        (0.0, 30.0),
        (-4.6, 4.6),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        "Cường độ dòng điện $i$ (A)",
        xticks=[0, 5, 10, 15, 20, 25, 30],
        yticks=[-4, -2, -1, 0, 1, 2, 4],
        width_pt=305.0,
        height_pt=195.0,
    )
    c.polyline(t_ms, i2, color=C_I, lw=1.55, zorder=5)
    c.polyline(t_ms, i1, color=C_B, lw=1.45, ls="--", zorder=5)
    c.text(29.2, 4.25, r"— $i_2(t)$ ($I_{02}=4$ A)   --- $i_1(t)$ ($I_{01}=1$ A)", ha="right", va="top", halo=True, size_pt=8.2, zorder=8)
    render_panel_grid([(c, "Đề 110 — Câu II.3: Đồ thị $i_1(t)$ và $i_2(t)$ của máy biến áp ($U_1 = 220$ V)")], VL12_FIG_DIR / "fig26_exam110_transformer_i1_i2.png", cols=1)


def main() -> None:
    for fn in (
        fig13_exam104, fig14_exam104, fig15_exam105, fig16_exam105,
        fig17_exam106, fig18_exam106, fig19_exam107, fig20_exam107,
        fig21_exam108, fig22_exam108, fig23_exam109, fig24_exam109,
        fig25_exam110, fig26_exam110,
    ):
        fn()
    files = sorted(VL12_FIG_DIR.glob("fig1[3-9]*.png")) + sorted(VL12_FIG_DIR.glob("fig2[0-6]*.png"))
    print(f"RENDER_BATCH2_OK: {len(files)} figures (+SVG) saved at 300 DPI")


if __name__ == "__main__":
    main()
