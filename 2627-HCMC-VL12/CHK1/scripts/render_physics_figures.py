"""render 12 publication-grade 300 dpi + vector svg physics figures via typst engine."""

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
    C_BG,
    C_CU,
    C_DARK,
    C_E,
    C_F,
    C_GRAY,
    C_I,
    C_V,
    Scene3D,
    TypstCanvas,
    VL12_FIG_DIR,
    draw_b_symbol,
    draw_odot,
    draw_otimes,
    draw_physics_plot,
    draw_resistor_box,
    fmt_num_vn,
    make_clean_canvas,
    render_panel_grid,
)


def fig01_hand_rules_master() -> None:
    # (a) straight wire right-hand grip
    a = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    draw_otimes(a, -1.6, 0.15, r=0.22, color=C_I, lw=1.4)
    a.text(-1.6, -0.35, r"$\vec{I}\ (\otimes$ đi vào)", ha="center", va="center", color=C_I, bold=True, size_pt=8.4)
    for rad in (0.62, 1.05):
        a.ellipse_data(-1.6, 0.15, rad, rad, edge=C_B, lw=1.1, zorder=3)
    a.arrow((-1.6 + 0.05, 0.15 + 1.05), (-1.6 + 0.25, 0.15 + 1.02), color=C_B, lw=1.3, head_len_pt=4.8, head_hw_pt=1.7)
    a.arrow((-1.6 - 0.05, 0.15 - 1.05), (-1.6 - 0.25, 0.15 - 1.02), color=C_B, lw=1.3, head_len_pt=4.8, head_hw_pt=1.7)
    a.text(-1.6, -1.5, "B cùng chiều kim đồng hồ", ha="center", color=C_B, bold=True, size_pt=8.0)

    draw_odot(a, 1.6, 0.15, r=0.22, color=C_I, lw=1.4)
    a.text(1.6, -0.35, r"$\vec{I}\ (\odot$ đi ra)", ha="center", va="center", color=C_I, bold=True, size_pt=8.4)
    for rad in (0.62, 1.05):
        a.ellipse_data(1.6, 0.15, rad, rad, edge=C_B, lw=1.1, zorder=3)
    a.arrow((1.6 - 0.05, 0.15 + 1.05), (1.6 - 0.25, 0.15 + 1.02), color=C_B, lw=1.3, head_len_pt=4.8, head_hw_pt=1.7)
    a.arrow((1.6 + 0.05, 0.15 - 1.05), (1.6 + 0.25, 0.15 - 1.02), color=C_B, lw=1.3, head_len_pt=4.8, head_hw_pt=1.7)
    a.text(1.6, -1.5, "B ngược chiều kim đồng hồ", ha="center", color=C_B, bold=True, size_pt=8.0)

    # (b) solenoid poles
    b = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    b.rect(-1.5, -0.55, 3.0, 1.1, fill="#e2e8f0", edge=C_DARK, lw=1.1, zorder=2)
    for x in np.linspace(-1.25, 1.25, 7):
        b.line((x - 0.12, -0.58), (x + 0.12, 0.58), color=C_I, lw=1.45, zorder=4)
        b.arrow((x - 0.03, -0.15), (x + 0.05, 0.22), color=C_I, lw=1.25, head_len_pt=4.2, head_hw_pt=1.5, zorder=5)
    for y in (-0.25, 0.0, 0.25):
        b.arrow((2.4, y), (-2.4, y), color=C_B, lw=1.25, head_len_pt=4.5, head_hw_pt=1.6, zorder=3)
    b.arc_data(0.0, 0.55, 2.3, 1.1, 0, 180, color=C_B, lw=1.0, ls="--", zorder=2)
    b.arrow((-0.2, 1.65), (0.3, 1.65), color=C_B, lw=1.25, head_len_pt=4.5, head_hw_pt=1.6)
    b.arc_data(0.0, -0.55, 2.3, 1.1, 180, 360, color=C_B, lw=1.0, ls="--", zorder=2)
    b.arrow((-0.2, -1.65), (0.3, -1.65), color=C_B, lw=1.25, head_len_pt=4.5, head_hw_pt=1.6)
    b.text(-1.55, 0.85, "Cực N", color=C_I, bold=True, size_pt=9.0)
    b.text(1.55, 0.85, "Cực S", color=C_B, bold=True, size_pt=9.0)
    b.text(0.0, -1.25, "Trong lòng: S → N | Bên ngoài: N → S", color=C_DARK, bold=True, size_pt=8.0)

    # (c) left-hand rule
    c = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    for gx in np.linspace(-2.4, 2.4, 5):
        for gy in np.linspace(-1.25, 1.25, 3):
            if abs(gy) < 0.25 or (abs(gx) < 0.35 and gy > 0.2):
                continue
            draw_otimes(c, float(gx), float(gy), r=0.13, color=C_B, lw=0.95)
    c.text(2.35, 1.55, r"$\vec{B}\ (\otimes)$", color=C_B, bold=True, size_pt=9.2)
    c.line((-2.1, 0.0), (2.1, 0.0), color=C_DARK, lw=3.2, zorder=4)
    c.arrow((-1.2, 0.0), (1.3, 0.0), color=C_I, lw=1.8, head_len_pt=5.8, head_hw_pt=2.1, zorder=6)
    c.text(1.55, -0.35, r"$\vec{I}\ (+\hat{x})$", color=C_I, bold=True, size_pt=9.2)
    c.arrow((0.0, 0.05), (0.0, 1.45), color=C_F, lw=2.0, head_len_pt=6.2, head_hw_pt=2.2, zorder=7)
    c.text(0.28, 1.35, r"$\vec{F}\ (+\hat{y})$", ha="left", color=C_F, bold=True, size_pt=9.5)
    c.text(0.0, -1.62, r"B đâm lòng tay trái, 4 ngón theo I $\Rightarrow$ ngón cái chỉ $\vec{F}$", color=C_DARK, bold=True, size_pt=7.9)

    # (d) right-hand rule for moving rod MN
    d = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    for gx in np.linspace(-2.3, 2.3, 5):
        for gy in np.linspace(-1.1, 1.1, 3):
            if gx < -1.5 and abs(gy) < 0.3:
                continue
            draw_otimes(d, float(gx), float(gy), r=0.12, color=C_B, lw=0.9)
    d.line((-2.1, 0.85), (2.2, 0.85), color=C_DARK, lw=1.5, zorder=3)
    d.line((-2.1, -0.85), (2.2, -0.85), color=C_DARK, lw=1.5, zorder=3)
    d.line((-2.1, -0.85), (-2.1, 0.85), color=C_DARK, lw=1.5, zorder=3)
    draw_resistor_box(d, -2.1, 0.0, 0.44, 0.70, "R")
    d.line((0.4, -0.95), (0.4, 0.95), color=C_CU, lw=3.0, zorder=5)
    d.text(0.4, 1.18, "M (+)", color=C_I, bold=True, size_pt=8.8)
    d.text(0.4, -1.25, "N (–)", color=C_DARK, bold=True, size_pt=8.8)
    d.arrow((0.48, 0.15), (1.75, 0.15), color=C_V, lw=1.8, head_len_pt=5.6, head_hw_pt=2.0)
    d.text(1.5, 0.4, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.8)
    d.arrow((0.4, -0.45), (0.4, 0.55), color=C_I, lw=1.7, head_len_pt=5.2, head_hw_pt=1.9, zorder=7)
    d.text(0.62, -0.52, "$I_c$", ha="left", color=C_I, bold=True, size_pt=9.2)
    d.arrow((0.32, -0.15), (-0.85, -0.15), color=C_F, lw=1.7, head_len_pt=5.2, head_hw_pt=1.9)
    d.text(-0.9, -0.48, r"$\vec{F}_{\mathrm{hãm}}$", color=C_F, bold=True, size_pt=8.8)
    d.text(0.0, -1.65, r"B đâm lòng tay phải, ngón cái theo $\vec{v}$ $\Rightarrow$ 4 ngón chỉ $I_c$ (N $\to$ M)", color=C_DARK, bold=True, size_pt=7.8)

    render_panel_grid(
        [
            (a, "(a) Nắm tay phải — Dòng điện thẳng"),
            (b, "(b) Nắm tay phải — Ống dây & cực S – N"),
            (c, r"(c) Bàn tay TRÁI — Lực từ $\vec{F} = I\vec{L}\times\vec{B}$"),
            (d, r"(d) Bàn tay PHẢI — Thanh MN trượt ($\vec{E}_m = \vec{v}\times\vec{B}$)"),
        ],
        VL12_FIG_DIR / "fig01_hand_rules_master_4in1.png",
        cols=2,
        suptitle="BỘ 4 QUY TẮC BÀN TAY CHUẨN GDPT 2018 (KIỂM CHỨNG VECTOR 3D)",
        col_gutter_pt=12.0,
        row_gutter_pt=10.0,
    )


def fig02_tam_dien_thuan_emw_3d() -> None:
    # true clean 3d EM wave via Scene3D (no matplotlib 3d box walls!)
    s3 = Scene3D(width_pt=420.0, height_pt=235.0, mode="camera", elev_deg=20.0, azim_deg=-60.0)
    xs = np.linspace(0.0, 2.2 * 2 * math.pi, 320)
    e_pts = [(float(x), 0.0, math.sin(float(x))) for x in xs]
    b_pts = [(float(x), -math.sin(float(x)), 0.0) for x in xs]
    s3.add_vector((0.0, 0.0, 0.0), (15.4, 0.0, 0.0), color=C_DARK, lw=1.25)
    s3.add_vector((14.2, 0.0, 0.0), (16.0, 0.0, 0.0), color=C_V, lw=1.8)
    s3.add_curve_3d(e_pts, color=C_E, lw=1.6)
    s3.add_curve_3d(b_pts, color=C_B, lw=1.6)
    for xv in np.linspace(0.25 * math.pi, 4.25 * math.pi, 17):
        ev = math.sin(float(xv))
        if abs(ev) > 0.18:
            s3.add_line((float(xv), 0.0, 0.0), (float(xv), 0.0, ev), color=C_E, lw=0.75, alpha=0.8)
            s3.add_line((float(xv), 0.0, 0.0), (float(xv), -ev, 0.0), color=C_B, lw=0.75, alpha=0.8)
    xp = math.pi / 2.0
    s3.add_vector((xp, 0.0, 0.0), (xp, 0.0, 1.3), color=C_E, lw=2.0)
    s3.add_vector((xp, 0.0, 0.0), (xp, -1.3, 0.0), color=C_B, lw=2.0)
    s3.add_vector((xp, 0.0, 0.0), (xp + 1.9, 0.0, 0.0), color=C_V, lw=2.0)
    s3.add_line((xp, 0.0, 1.18), (5.0 * math.pi / 2.0, 0.0, 1.18), color=C_DARK, lw=0.95, ls="--")
    s3.add_label((xp, 0.0, 1.42), r"$\vec{E}$", dy_pt=-5.0, color=C_E, bold=True, size_pt=10.5)
    s3.add_label((xp, -1.42, 0.0), r"$\vec{B}$", dx_pt=-6.0, dy_pt=6.0, color=C_B, bold=True, size_pt=10.5)
    s3.add_label((xp + 1.95, 0.0, 0.15), r"$\vec{v}$", dx_pt=6.0, dy_pt=-6.0, color=C_V, bold=True, size_pt=10.2)
    s3.add_label((3.0 * math.pi / 2.0, 0.0, 1.30), r"$\lambda = c/f$", dy_pt=-6.0, color=C_DARK, bold=True, size_pt=9.5)
    s3.add_label((14.2, 0.0, 0.15), r"$\vec{v}$ (chiều truyền)", dx_pt=0.0, dy_pt=12.0, ha="right", color=C_V, bold=True, size_pt=9.0)
    c = s3.to_canvas(margin_frac=0.22)
    render_panel_grid(
        [(c, None)],
        VL12_FIG_DIR / "fig02_tam_dien_thuan_emw_3d.png",
        cols=1,
        suptitle=r"SÓNG ĐIỆN TỪ & QUY TẮC TAM DIỆN THUẬN $(\vec{E}, \vec{B}, \vec{v})$: $\vec{E} \perp \vec{B} \perp \vec{v}$, $\vec{E} \times \vec{B} \parallel \vec{v}$",
    )


def fig03_lenz_4cases() -> None:
    cases = [
        ("Cực N lại gần vòng dây", "S", "N", +1, +1, -1, r"$\Phi$ tăng $\Rightarrow \vec{B}_c$ trái $\Rightarrow$ mặt trước $I_c$ đi LÊN"),
        ("Cực N ra xa vòng dây", "S", "N", -1, +1, +1, r"$\Phi$ giảm $\Rightarrow \vec{B}_c$ phải $\Rightarrow$ mặt trước $I_c$ đi XUỐNG"),
        ("Cực S lại gần vòng dây", "N", "S", +1, -1, +1, r"$\Phi$ tăng $\Rightarrow \vec{B}_c$ phải $\Rightarrow$ mặt trước $I_c$ đi XUỐNG"),
        ("Cực S ra xa vòng dây", "N", "S", -1, -1, -1, r"$\Phi$ giảm $\Rightarrow \vec{B}_c$ trái $\Rightarrow$ mặt trước $I_c$ đi LÊN"),
    ]
    panels = []
    for title, lp, rp, v_dir, b_dir, bc_dir, cap in cases:
        c = make_clean_canvas((-3.2, 3.4), (-1.9, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
        c.rect(-2.7, -0.35, 1.0, 0.70, fill=("#ef4444" if lp == "N" else "#3b82f6"), edge=C_DARK, lw=1.0, zorder=3)
        c.rect(-1.7, -0.35, 1.0, 0.70, fill=("#ef4444" if rp == "N" else "#3b82f6"), edge=C_DARK, lw=1.0, zorder=3)
        c.text(-2.2, 0.0, lp, color="white", bold=True, size_pt=10.5, zorder=5)
        c.text(-1.2, 0.0, rp, color="white", bold=True, size_pt=10.5, zorder=5)
        if v_dir > 0:
            c.arrow((-2.1, 0.65), (-0.9, 0.65), color=C_V, lw=1.7, head_len_pt=5.4, head_hw_pt=2.0)
        else:
            c.arrow((-0.9, 0.65), (-2.1, 0.65), color=C_V, lw=1.7, head_len_pt=5.4, head_hw_pt=2.0)
        c.text(-1.5, 0.94, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.8)

        rx, ry, cx = 0.42, 1.15, 1.45
        t_back = np.linspace(-math.pi / 2, math.pi / 2, 100)
        t_front = np.linspace(math.pi / 2, 3 * math.pi / 2, 100)
        c.polyline(cx + rx * np.cos(t_back), ry * np.sin(t_back), color=C_DARK, lw=1.2, ls="--", zorder=2)
        c.polyline(cx + rx * np.cos(t_front), ry * np.sin(t_front), color=C_DARK, lw=2.0, ls="-", zorder=6)

        if b_dir > 0:
            c.arrow((0.05, 0.22), (2.75, 0.22), color=C_B, lw=1.5, zorder=4)
        else:
            c.arrow((2.75, 0.22), (0.05, 0.22), color=C_B, lw=1.5, zorder=4)
        c.text(2.65, 0.48, r"$\vec{B}$", color=C_B, bold=True, size_pt=9.5)

        if bc_dir > 0:
            c.arrow((0.35, -0.25), (2.55, -0.25), color=C_F, lw=1.6, zorder=5)
        else:
            c.arrow((2.55, -0.25), (0.35, -0.25), color=C_F, lw=1.6, zorder=5)
        c.text(2.55, -0.58, r"$\vec{B}_c$", color=C_F, bold=True, size_pt=9.5)

        if bc_dir < 0:
            c.arrow((cx - rx, -0.35), (cx - rx, 0.42), color=C_I, lw=2.1, head_len_pt=5.8, head_hw_pt=2.1, zorder=8)
            c.text(cx - rx - 0.32, 0.48, "$I_c$", color=C_I, bold=True, size_pt=10.0)
        else:
            c.arrow((cx - rx, 0.42), (cx - rx, -0.35), color=C_I, lw=2.1, head_len_pt=5.8, head_hw_pt=2.1, zorder=8)
            c.text(cx - rx - 0.32, -0.55, "$I_c$", color=C_I, bold=True, size_pt=10.0)
        c.text(0.1, -1.62, cap, color=C_DARK, bold=True, size_pt=7.8)
        panels.append((c, title))

    render_panel_grid(
        panels,
        VL12_FIG_DIR / "fig03_lenz_4cases_magnet_loop.png",
        cols=2,
        suptitle="ĐỊNH LUẬT LENZ — 4 TRƯỜNG HỢP CHUẨN XÁC ĐỊNH CHIỀU DÒNG CẢM ỨNG $I_c$",
        col_gutter_pt=12.0,
        row_gutter_pt=10.0,
    )


def fig04_lab_current_balance_and_FI() -> None:
    a = make_clean_canvas((-3.2, 3.2), (-2.35, 2.2), width_pt=270.0, height_pt=195.0, bg=C_BG)
    a.rect(-2.1, -1.95, 4.2, 0.85, fill="#cbd5e1", edge=C_DARK, lw=1.2, zorder=2)
    a.rect(-1.0, -1.72, 2.0, 0.42, fill="#0f172a", edge=C_DARK, lw=0.9, zorder=3)
    a.text(0.0, -1.51, "502.45 g", color="#22c55e", bold=True, size_pt=9.0, zorder=5)
    a.rect(-1.6, -1.10, 3.2, 0.16, fill="#94a3b8", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(-1.25, -0.94, 2.5, 0.35, fill="#64748b", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(-1.25, -0.59, 0.55, 1.75, fill="#ef4444", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(0.70, -0.59, 0.55, 1.75, fill="#3b82f6", edge=C_DARK, lw=1.0, zorder=2)
    a.text(-0.97, 0.5, "N", color="white", bold=True, size_pt=11.0, zorder=4)
    a.text(0.97, 0.5, "S", color="white", bold=True, size_pt=11.0, zorder=4)
    for y in (0.15, 0.65, 1.05):
        a.arrow((-0.65, y), (0.65, y), color=C_B, lw=1.1, head_len_pt=4.2, head_hw_pt=1.5)
    a.text(0.42, 1.25, r"$\vec{B}$", color=C_B, bold=True, size_pt=9.8)
    draw_odot(a, 0.0, 0.40, r=0.20, color=C_I, lw=1.5)
    a.text(0.0, -0.04, r"$I\ (\odot)$", color=C_I, bold=True, halo=True, size_pt=8.6)
    a.arrow((0.0, 0.62), (0.0, 1.78), color=C_F, lw=1.8, head_len_pt=5.6, head_hw_pt=2.0, zorder=7)
    a.text(0.18, 1.72, r"$\vec{F}_{\mathrm{lên\ dây}}$ (Lên)", ha="left", color=C_F, bold=True, size_pt=8.5)
    a.arrow((0.0, -0.60), (0.0, -1.05), color="#b91c1c", lw=1.8, head_len_pt=5.2, head_hw_pt=1.9, zorder=7)
    a.text(1.38, -0.82, r"$\vec{F}' = -\vec{F}$ (Xuống)" + "\n" + r"$\Rightarrow$ Số chỉ cân TĂNG", ha="left", color="#b91c1c", bold=True, size_pt=7.8)
    a.text(0.0, -2.18, r"$F = \Delta m\cdot g = N B I L \Rightarrow B = \dfrac{\Delta m \cdot g}{N I L}$", color=C_DARK, bold=True, size_pt=8.8)

    I_exp = np.array([0.2, 0.4, 0.6, 0.8, 1.0])
    F_exp = np.array([0.078, 0.162, 0.238, 0.323, 0.399])
    m_fit, b_fit = np.polyfit(I_exp, F_exp, 1)
    b = draw_physics_plot(
        (0.0, 1.15),
        (0.0, 0.46),
        "Cường độ dòng điện $I$ (A)",
        "Độ lớn lực từ $F$ (N)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        width_pt=270.0,
        height_pt=195.0,
        zero_axis_x=False,
    )
    b.polyline([0.0, 1.1], [b_fit, m_fit * 1.1 + b_fit], color=C_B, lw=1.45, zorder=4)
    for xi, fi in zip(I_exp, F_exp):
        b.line((float(xi), float(fi) - 0.012), (float(xi), float(fi) + 0.012), color=C_GRAY, lw=0.9, zorder=5)
        b.line((float(xi) - 0.02, float(fi) - 0.012), (float(xi) + 0.02, float(fi) - 0.012), color=C_GRAY, lw=0.9, zorder=5)
        b.line((float(xi) - 0.02, float(fi) + 0.012), (float(xi) + 0.02, float(fi) + 0.012), color=C_GRAY, lw=0.9, zorder=5)
        b.dot(float(xi), float(fi), r_pt=2.2, color=C_I)
    b.polyline([0.4, 0.8, 0.8], [m_fit * 0.4 + b_fit, m_fit * 0.4 + b_fit, m_fit * 0.8 + b_fit], color=C_F, lw=1.15, ls="--")
    b.text(0.62, m_fit * 0.4 + b_fit - 0.025, r"$\Delta I$", color=C_F, bold=True, size_pt=9.2)
    b.text(0.84, m_fit * 0.6 + b_fit, r"$\Delta F$", ha="left", color=C_F, bold=True, size_pt=9.2)
    b.text(0.08, 0.40, f"Đường hồi quy: $k = {m_fit:.3f}$ N/A", ha="left", color=C_B, bold=True, size_pt=8.4)

    render_panel_grid(
        [
            (a, "(a) Sơ đồ Thí nghiệm Cân dòng điện & Định luật III Newton"),
            (b, "(b) Đồ thị Thực nghiệm $F(I)$ & Xác định $B$ từ Độ dốc"),
        ],
        VL12_FIG_DIR / "fig04_lab_current_balance_FI_graph.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig05_real_devices_4in1() -> None:
    # (a) Guitar pickup
    a = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    xs = np.linspace(-2.8, 2.8, 120)
    a.polyline(xs, 1.15 + 0.14 * np.sin(1.2 * xs), color=C_DARK, lw=1.7)
    a.polyline(xs, 1.15 - 0.14 * np.sin(1.2 * xs), color=C_GRAY, lw=0.85, ls="--")
    a.text(0.0, 1.54, "Dây đàn BẰNG THÉP (sắt từ) dao động", bold=True, size_pt=8.2)
    a.rect(-0.38, -1.1, 0.76, 1.75, fill="#ef4444", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(-0.38, -1.1, 0.76, 0.85, fill="#3b82f6", edge=C_DARK, lw=1.0, zorder=2)
    a.text(0.0, 0.25, "N", color="white", bold=True, size_pt=9.8, zorder=4)
    a.text(0.0, -0.68, "S", color="white", bold=True, size_pt=9.8, zorder=4)
    a.rect(-0.95, -0.75, 0.57, 1.15, fill="#fde68a", edge=C_CU, lw=1.0, zorder=3)
    a.rect(0.38, -0.75, 0.57, 1.15, fill="#fde68a", edge=C_CU, lw=1.0, zorder=3)
    a.line((0.95, -0.4), (2.0, -0.4), color=C_I, lw=1.2)
    a.line((0.95, -0.7), (2.0, -0.7), color=C_I, lw=1.2)
    a.rect(2.0, -0.95, 0.95, 0.80, fill="#e0e7ff", edge=C_B, lw=1.0, zorder=3)
    a.text(2.47, -0.55, "Tăng âm\n(Ampli)", color=C_B, bold=True, size_pt=7.8, zorder=5)
    a.text(-2.05, -0.2, "Cuộn dây\ncảm ứng", color="#92400e", bold=True, size_pt=8.0)
    a.text(0.0, -1.65, r"Dây thép bị từ hóa $\to$ dao động biến thiên $\Phi$ $\to$ tín hiệu cùng $f$", bold=True, size_pt=7.6)

    # (b) Induction cooker
    b = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    b.rect(-1.8, 0.38, 3.6, 1.15, fill="#e2e8f0", edge=C_DARK, lw=1.1, zorder=2)
    b.rect(-1.8, 0.38, 3.6, 0.32, fill="#fca5a5", edge=C_I, lw=1.1, zorder=3)
    b.text(0.0, 1.15, "Nước / Thực phẩm", bold=True, size_pt=8.5, zorder=5)
    b.text(0.0, 0.54, "Đáy nồi nhiễm từ (Dòng Foucault tỏa nhiệt)", color="#991b1b", bold=True, size_pt=7.8, zorder=5)
    b.rect(-2.6, 0.12, 5.2, 0.24, fill="#bae6fd", edge="#0284c7", lw=0.95, zorder=3)
    b.text(2.5, 0.24, "Kính", ha="right", color="#0369a1", bold=True, size_pt=7.5, zorder=5)
    for cx in np.linspace(-1.6, 1.6, 9):
        b.ellipse_data(float(cx), -0.32, 0.14, 0.14, fill="#f59e0b", edge=C_DARK, lw=0.85, zorder=4)
    for x0 in (-1.0, 0.0, 1.0):
        b.ellipse_data(x0, 0.12, 0.32, 0.67, edge=C_B, lw=0.95, ls="--", zorder=3)
    b.rect(-1.35, -1.35, 2.7, 0.62, fill="#ede9fe", edge=C_E, lw=0.95, zorder=3)
    b.text(0.0, -1.04, "Mạch AC cao tần (10–30 kHz)", color=C_E, bold=True, size_pt=8.0, zorder=5)
    b.text(0.0, -1.72, "Kính cách điện KHÔNG tự sinh Foucault; đáy nồi nóng trực tiếp!", bold=True, size_pt=7.8)

    # (c) Wireless charger & NFC
    c = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    c.rect(-2.1, 0.52, 4.2, 0.92, fill="#f1f5f9", edge=C_DARK, lw=1.1, zorder=2)
    c.text(0.0, 1.18, "Điện thoại / Thẻ NFC (Cuộn thu — Thứ cấp)", bold=True, size_pt=8.0, zorder=5)
    for cx in np.linspace(-1.2, 1.2, 7):
        c.ellipse_data(float(cx), 0.72, 0.11, 0.11, fill="#34d399", edge=C_F, lw=0.85, zorder=4)
    c.rect(-2.3, -1.25, 4.6, 0.95, fill="#e2e8f0", edge=C_DARK, lw=1.1, zorder=2)
    c.text(0.0, -1.02, "Đế sạc / Đầu đọc (Cuộn phát — Sơ cấp AC)", bold=True, size_pt=8.0, zorder=5)
    for cx in np.linspace(-1.2, 1.2, 7):
        c.ellipse_data(float(cx), -0.52, 0.11, 0.11, fill="#f87171", edge=C_I, lw=0.85, zorder=4)
    for x0 in (-0.9, 0.0, 0.9):
        c.arrow((x0, -0.35), (x0, 0.55), color=C_B, lw=1.25, ls="--", head_len_pt=4.6, head_hw_pt=1.7)
    c.text(1.75, 0.08, r"$\vec{B}(t)$ biến thiên", ha="left", color=C_B, bold=True, size_pt=8.4)
    c.text(0.0, -1.68, "Nguyên lý máy biến áp lõi không khí: dòng AC cảm ứng sang cuộn thu", bold=True, size_pt=7.6)

    # (d) Speaker vs Microphone
    d = make_clean_canvas((-3.2, 3.2), (-1.95, 1.85), width_pt=265.0, height_pt=175.0, bg=C_BG)
    d.rect(-2.5, -0.75, 1.35, 1.50, fill="#94a3b8", edge=C_DARK, lw=1.0, zorder=2)
    d.rect(-1.8, -0.32, 0.65, 0.64, fill="#ef4444", edge=C_DARK, lw=0.85, zorder=3)
    d.text(-1.48, 0.0, "N", color="white", bold=True, size_pt=9.2, zorder=5)
    d.text(-2.15, 0.48, "S", color="white", bold=True, size_pt=9.2, zorder=5)
    d.text(-2.15, -0.48, "S", color="white", bold=True, size_pt=9.2, zorder=5)
    d.rect(-1.05, -0.45, 0.55, 0.90, fill="#fde68a", edge=C_I, lw=1.15, zorder=4)
    d.line((-0.50, 0.45), (0.65, 1.25), color=C_DARK, lw=1.7)
    d.line((-0.50, -0.45), (0.65, -1.25), color=C_DARK, lw=1.7)
    d.line((0.65, -1.25), (0.65, 1.25), color=C_GRAY, lw=0.9, ls=":")
    for r in (0.45, 0.85, 1.25):
        d.arc_data(0.85, 0.0, r * 0.7, r * 0.9, -40, 40, color=C_V, lw=1.35)
    d.rect(1.48, 0.28, 1.55, 1.05, fill="#ecfdf5", edge=C_F, lw=0.9, radius=3.5, zorder=3)
    d.text(2.25, 0.80, "Loa:\nĐiện → Lực từ\n→ Âm thanh", color=C_F, bold=True, size_pt=7.7, zorder=5)
    d.rect(1.48, -1.22, 1.55, 1.05, fill="#eff6ff", edge=C_B, lw=0.9, radius=3.5, zorder=3)
    d.text(2.25, -0.70, "Micro:\nÂm thanh → Cơ\n→ Cảm ứng điện", color=C_B, bold=True, size_pt=7.7, zorder=5)
    d.text(0.0, -1.72, "Cùng cấu tạo (Màng + Cuộn dây + Nam châm) nhưng ngược chiều năng lượng!", bold=True, size_pt=7.5)

    render_panel_grid(
        [
            (a, "(a) Đàn Guitar điện — Pickup Cảm ứng điện từ"),
            (b, "(b) Bếp từ — Dòng điện Foucault (Xoáy)"),
            (c, "(c) Sạc không dây & Thẻ NFC — Cảm ứng không tiếp xúc"),
            (d, "(d) Loa điện động (Lực từ) vs Micro điện động (Cảm ứng)"),
        ],
        VL12_FIG_DIR / "fig05_real_devices_4in1.png",
        cols=2,
        suptitle="4 ỨNG DỤNG THỰC TẾ CỐT LÕI CHƯƠNG III TRONG ĐỀ SỞ TP.HCM & BỘ GD&ĐT",
        col_gutter_pt=12.0,
        row_gutter_pt=10.0,
    )


def fig06_exam101_balance_FI() -> None:
    I = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    F = [0.40 * x for x in I]
    c = draw_physics_plot(
        (0.0, 1.15),
        (0.0, 0.46),
        "Cường độ dòng điện $I$ (A)",
        "Độ lớn lực từ $F$ (N)",
        xticks=[0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        yticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        width_pt=295.0,
        height_pt=200.0,
        zero_axis_x=False,
    )
    c.polyline(I, F, color=C_B, lw=1.6, zorder=4)
    for xi, fi in zip(I, F):
        c.dot(xi, fi, r_pt=2.3, color=C_I)
        if xi > 0:
            c.text(xi - 0.04, fi + 0.018, f"({fmt_num_vn(xi)}; {fmt_num_vn(round(fi, 2))})", ha="right", va="bottom", bold=True, halo=True, size_pt=8.2)
    render_panel_grid([(c, "Đề 101 — Câu II.1: Đồ thị $F(I)$ thí nghiệm cân dòng điện ($N=100$ vòng, $L=5$ cm)")], VL12_FIG_DIR / "fig06_exam101_balance_FI.png", cols=1)


def fig07_exam101_rod_and_ut() -> None:
    a = make_clean_canvas((-2.8, 2.8), (-1.8, 1.8), width_pt=255.0, height_pt=180.0)
    for gx in np.linspace(-2.2, 2.2, 5):
        for gy in np.linspace(-1.2, 1.2, 3):
            if (gx < -1.5 and gy >= 0) or (gx > 0.6 and abs(gy) < 0.3):
                continue
            draw_otimes(a, float(gx), float(gy), r=0.12, color=C_B, lw=0.9)
    a.line((-2.0, 0.9), (2.2, 0.9), color=C_DARK, lw=1.5)
    a.line((-2.0, -0.9), (2.2, -0.9), color=C_DARK, lw=1.5)
    a.line((-2.0, -0.9), (-2.0, 0.9), color=C_DARK, lw=1.5)
    draw_resistor_box(a, -2.0, 0.0, 0.5, 0.7, "R")
    a.text(-2.0, 1.12, "Q", bold=True, size_pt=9.2)
    a.text(-2.0, -1.22, "P", bold=True, size_pt=9.2)
    a.line((0.5, -1.05), (0.5, 1.05), color=C_CU, lw=3.0, zorder=5)
    a.text(0.5, 1.24, "M", bold=True, size_pt=9.5)
    a.text(0.5, -1.32, "N", bold=True, size_pt=9.5)
    a.arrow((0.58, 0.0), (1.9, 0.0), color=C_V, lw=1.8, head_len_pt=5.6, head_hw_pt=2.0)
    a.text(1.55, 0.28, r"$\vec{v}=0,8\ \mathrm{m/s}$", color=C_V, bold=True, halo=True, size_pt=8.8)
    a.text(1.72, 1.48, r"$\vec{B}=0,20\ \mathrm{T}\ (\otimes)$", color=C_B, bold=True, size_pt=8.8)

    t_ms = np.linspace(0.0, 40.0, 400)
    u1 = 220.0 * math.sqrt(2.0) * np.cos(2.0 * math.pi * t_ms / 20.0)
    b = draw_physics_plot(
        (0.0, 40.0),
        (-345.0, 345.0),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        r"Điện áp sơ cấp $u_1$ (V)",
        xticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
        yticks=[(-311.1, r"$-220\sqrt{2}$"), (-220, "$-220$"), (0, "$0$"), (220, "$220$"), (311.1, r"$220\sqrt{2}$")],
        width_pt=275.0,
        height_pt=180.0,
    )
    b.line((0.0, 311.1), (40.0, 311.1), color=C_GRAY, lw=0.75, ls=":")
    b.line((0.0, -311.1), (40.0, -311.1), color=C_GRAY, lw=0.75, ls=":")
    b.polyline(t_ms, u1, color=C_I, lw=1.45, zorder=5)

    render_panel_grid(
        [
            (a, "Đề 101 — Câu II.2: Thanh MN trượt trong từ trường đều"),
            (b, r"Đề 101 — Câu II.3: Đồ thị điện áp sơ cấp $u_1(t)$ ($N_1=1100, N_2=100$)"),
        ],
        VL12_FIG_DIR / "fig07_exam101_rod_MN_and_ut.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig08_exam102_Bt_piecewise() -> None:
    t = [0.0, 0.1, 0.3, 0.5]
    B = [0.0, 0.4, 0.4, 0.0]
    c = draw_physics_plot(
        (0.0, 0.54),
        (0.0, 0.48),
        "Thời gian $t$ (s)",
        "Cảm ứng từ $B$ (T)",
        xticks=[0.0, 0.1, 0.2, 0.3, 0.4, 0.5],
        yticks=[0.0, 0.1, 0.2, 0.3, 0.4],
        width_pt=300.0,
        height_pt=200.0,
        zero_axis_x=False,
    )
    c.fill_between(t, [0.0] * 4, B, fill=C_B, alpha=0.10)
    c.polyline(t, B, color=C_B, lw=1.65, zorder=4)
    for ti, bi in zip(t, B):
        c.dot(ti, bi, r_pt=2.3, color=C_I)
    c.text(0.045, 0.31, "Giai đoạn 1\n(tăng đều)", color=C_B, bold=True, size_pt=8.4)
    c.text(0.20, 0.43, "Giai đoạn 2 ($B = 0,4$ T không đổi)", color=C_F, bold=True, size_pt=8.4)
    c.text(0.45, 0.28, "Giai đoạn 3\n(giảm đều)", color=C_I, bold=True, size_pt=8.4)
    render_panel_grid([(c, r"Đề 102 — Câu II.2: Đồ thị $B(t)$ qua khung dây ($N=200, S=50\ \mathrm{cm}^2, R=4\ \Omega$)")], VL12_FIG_DIR / "fig08_exam102_Bt_piecewise.png", cols=1)


def fig09_exam102_wire_and_speaker() -> None:
    a = make_clean_canvas((-2.6, 2.2), (-2.05, 1.95), width_pt=255.0, height_pt=180.0)
    a.line((-1.8, 1.65), (1.5, 1.65), color=C_DARK, lw=2.0)
    a.line((0.0, 1.65), (0.0, -1.6), color=C_GRAY, lw=0.85, ls="--")
    for gx in (-2.0, -1.1, 0.9, 1.6):
        a.arrow((gx, 1.3), (gx, -1.4), color=C_B, lw=0.95, ls=":", head_len_pt=4.2, head_hw_pt=1.5)
    a.text(1.75, 0.8, r"$\vec{B}$", color=C_B, bold=True, size_pt=9.8)
    ang = math.radians(45.0)
    L_vis = 2.0
    wx, wy = -L_vis * math.sin(ang), 1.65 - L_vis * math.cos(ang)
    a.line((0.0, 1.65), (wx, wy), color=C_DARK, lw=1.5)
    a.arc_data(0.0, 1.65, 0.55, 0.55, 225, 270, color=C_V, lw=1.35)
    a.text(-0.32, 0.82, r"$\theta$", color=C_V, bold=True, size_pt=9.8)
    draw_otimes(a, wx, wy, r=0.19, color=C_I, lw=1.35)
    a.text(wx + 0.32, wy + 0.12, r"$I\ (\otimes)$", ha="left", color=C_I, bold=True, size_pt=8.8)
    a.arrow((wx, wy - 0.22), (wx, wy - 1.25), color=C_DARK, lw=1.6)
    a.text(wx + 0.16, wy - 1.15, r"$\vec{P}$", ha="left", bold=True, size_pt=9.5)
    a.arrow((wx - 0.22, wy), (wx - 1.12, wy), color=C_F, lw=1.7)
    a.text(wx - 0.95, wy + 0.24, r"$\vec{F}_{\mathrm{từ}}$", color=C_F, bold=True, size_pt=9.5)
    a.arrow((wx + 0.16, wy + 0.16), (wx + 0.85, wy + 0.85), color=C_V, lw=1.5)
    a.text(wx + 0.85, wy + 0.65, r"$2\vec{T}$", ha="left", color=C_V, bold=True, size_pt=9.2)

    t_ms = np.linspace(0.0, 20.0, 400)
    u = 6.0 * np.cos(2.0 * math.pi * t_ms / 8.0)
    b = draw_physics_plot(
        (0.0, 20.0),
        (-6.8, 6.8),
        r"Thời gian $t$ ($\times 10^{-3}$ s)",
        "Điện áp tín hiệu loa $u$ (V)",
        xticks=[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20],
        yticks=[-6, -3, 0, 3, 6],
        width_pt=275.0,
        height_pt=180.0,
    )
    b.polyline(t_ms, u, color=C_E, lw=1.5, zorder=5)

    render_panel_grid(
        [
            (a, r"Đề 102 — Câu II.1: Thanh dây treo lệch góc $\theta$ trong $\vec{B}$"),
            (b, "Đề 102 — Câu III.6: Đồ thị tín hiệu điện áp $u(t)$ cấp vào loa điện động"),
        ],
        VL12_FIG_DIR / "fig09_exam102_speaker_ut_and_wire.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig10_exam103_balance_and_rod() -> None:
    a = make_clean_canvas((-2.8, 2.8), (-2.05, 2.05), width_pt=255.0, height_pt=180.0)
    a.rect(-1.8, -1.85, 3.6, 0.78, fill="#cbd5e1", edge=C_DARK, lw=1.1, zorder=2)
    a.rect(-0.95, -1.65, 1.9, 0.38, fill="#0f172a", edge=C_DARK, lw=0.9, zorder=3)
    a.text(0.0, -1.46, "496.43 g", color="#38bdf8", bold=True, size_pt=9.0, zorder=5)
    a.rect(-1.45, -1.07, 2.9, 0.14, fill="#94a3b8", edge=C_DARK, lw=0.9, zorder=2)
    a.rect(-1.15, -0.93, 2.3, 0.32, fill="#64748b", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(-1.15, -0.61, 0.50, 1.65, fill="#ef4444", edge=C_DARK, lw=1.0, zorder=2)
    a.rect(0.65, -0.61, 0.50, 1.65, fill="#3b82f6", edge=C_DARK, lw=1.0, zorder=2)
    a.text(-0.90, 0.45, "N", color="white", bold=True, size_pt=10.5, zorder=4)
    a.text(0.90, 0.45, "S", color="white", bold=True, size_pt=10.5, zorder=4)
    for y in (0.05, 0.50, 0.90):
        a.arrow((-0.60, y), (0.60, y), color=C_B, lw=1.1, head_len_pt=4.2, head_hw_pt=1.5)
    draw_otimes(a, 0.0, 0.45, r=0.19, color=C_I, lw=1.5)
    a.text(0.0, 1.25, r"Dây PQ ($l=10$ cm, $I=2,5$ A $\otimes$)", color=C_I, bold=True, size_pt=8.4)
    a.text(0.0, 1.64, r"Khi $I=0$: $m_0 = 500,00$ g", color=C_DARK, bold=True, size_pt=8.4)

    b = make_clean_canvas((-2.8, 2.8), (-1.8, 1.8), width_pt=255.0, height_pt=180.0)
    for gx in np.linspace(-2.2, 2.2, 5):
        for gy in np.linspace(-1.2, 1.2, 3):
            if (gx > 1.4 and abs(gy) < 0.3) or (gx < -0.5 and abs(gy) < 0.3):
                continue
            draw_odot(b, float(gx), float(gy), r=0.12, color=C_B, lw=0.9)
    b.line((-2.1, 0.9), (2.0, 0.9), color=C_DARK, lw=1.5)
    b.line((-2.1, -0.9), (2.0, -0.9), color=C_DARK, lw=1.5)
    b.line((2.0, -0.9), (2.0, 0.9), color=C_DARK, lw=1.5)
    draw_resistor_box(b, 2.0, 0.0, 0.5, 0.7, "R")
    b.line((-0.3, -1.05), (-0.3, 1.05), color=C_CU, lw=3.0, zorder=5)
    b.text(-0.3, 1.24, "A", bold=True, size_pt=9.5)
    b.text(-0.3, -1.32, "B", bold=True, size_pt=9.5)
    b.arrow((-0.38, 0.0), (-1.75, 0.0), color=C_V, lw=1.8, head_len_pt=5.6, head_hw_pt=2.0)
    b.text(-1.4, 0.28, r"$\vec{v}=1,5\ \mathrm{m/s}$", color=C_V, bold=True, halo=True, size_pt=8.8)
    b.text(-1.65, 1.48, r"$\vec{B}=0,30\ \mathrm{T}\ (\odot)$", color=C_B, bold=True, size_pt=8.8)

    render_panel_grid(
        [
            (a, "Đề 103 — Câu II.1: Nam châm chữ U trên cân điện tử"),
            (b, r"Đề 103 — Câu II.2: Thanh AB trượt sang TRÁI trong $\vec{B}\ (\odot)$"),
        ],
        VL12_FIG_DIR / "fig10_exam103_balance_setup_and_rod.png",
        cols=2,
        col_gutter_pt=12.0,
    )


def fig11_exam103_phi_e_wave() -> None:
    t_ms = np.linspace(0.0, 30.0, 400)
    phi = 0.20 * np.cos(2.0 * math.pi * t_ms / 20.0)
    e_v = 20.0 * math.pi * np.sin(2.0 * math.pi * t_ms / 20.0)
    # normalize e_v onto [-0.26, 0.26] via scale (0.26 / 80.0) and label right axis ticks cleanly
    scale = 0.26 / 80.0
    c = TypstCanvas(
        width_pt=330.0,
        height_pt=205.0,
        xlim=(0.0, 30.0),
        ylim=(-0.26, 0.26),
        equal_aspect=False,
        pad=(44.0, 44.0, 14.0, 30.0),
        font="New Computer Modern",
        font_size_pt=9.0,
    )
    for xv in [0, 5, 10, 15, 20, 25, 30]:
        c.line((xv, -0.26), (xv, 0.26), color="#e2e8f0", lw=0.55, ls="--", zorder=1)
        c.text(xv, -0.26, f"${xv}$", ha="center", va="top", dy_pt=4.0, size_pt=8.2)
    for yv in [-0.20, -0.10, 0.0, 0.10, 0.20]:
        c.line((0.0, yv), (30.0, yv), color="#e2e8f0", lw=0.55, ls="--", zorder=1)
        c.text(0.0, yv, f"${fmt_num_vn(yv)}$", ha="right", va="center", dx_pt=-4.5, color=C_B, size_pt=8.2)
    for ev in [-80, -40, 0, 40, 80]:
        c.text(30.0, ev * scale, f"${ev}$", ha="left", va="center", dx_pt=4.5, color=C_I, size_pt=8.2)

    c.line((0.0, 0.0), (30.0, 0.0), color=C_DARK, lw=0.85, zorder=2)
    c.line((0.0, -0.26), (0.0, 0.26), color=C_B, lw=0.9, zorder=3)
    c.line((30.0, -0.26), (30.0, 0.26), color=C_I, lw=0.9, zorder=3)
    c.polyline(t_ms, phi, color=C_B, lw=1.55, zorder=5)
    c.polyline(t_ms, e_v * scale, color=C_I, lw=1.55, ls="--", zorder=5)

    c.text(15.0, -0.26, r"Thời gian $t$ ($\times 10^{-3}$ s)", ha="center", va="top", dy_pt=16.0, bold=True, size_pt=8.8)
    c.text(0.0, 0.0, r"Từ thông $\Phi$ (Wb)", ha="center", va="center", dx_pt=-32.0, rotation_deg=90.0, color=C_B, bold=True, size_pt=8.8)
    c.text(30.0, 0.0, r"Suất điện động $e$ (V)", ha="center", va="center", dx_pt=32.0, rotation_deg=90.0, color=C_I, bold=True, size_pt=8.8)
    c.text(29.2, 0.23, r"— $\Phi(t)$ (Wb)   --- $e(t)$ (V)", ha="right", va="top", halo=True, size_pt=8.2, zorder=8)

    render_panel_grid([(c, r"Đề 103 — Câu II.3: Quan hệ vuông pha giữa $\Phi(t)$ và $e(t)$ ($f=50$ Hz, $\Phi_0=0,20$ Wb)")], VL12_FIG_DIR / "fig11_exam103_ac_generator_phi_e.png", cols=1)


def fig12_drill_3d_vector_practice() -> None:
    p1 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    for x in (-1.2, 1.2):
        for y in (-0.9, 0.9):
            draw_odot(p1, x, y, r=0.12)
    p1.arrow((0, -1.0), (0, 1.0), color=C_I, lw=1.8)
    p1.text(0.24, 0.75, r"$\vec{I}$", ha="left", color=C_I, bold=True, size_pt=9.5)
    p1.text(-1.4, 1.15, r"$\vec{B}\ (\odot)$", color=C_B, bold=True, size_pt=8.8)

    p2 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    for x in (-1.2, 1.2):
        for y in (-0.9, 0.9):
            draw_otimes(p2, x, y, r=0.12)
    p2.ellipse_data(-0.8, 0.0, 0.22, 0.22, fill="#dbeafe", edge=C_DARK, lw=1.1, zorder=6)
    p2.text(-0.8, 0.0, "$e^-$", bold=True, size_pt=8.5, zorder=7)
    p2.arrow((-0.55, 0.0), (1.0, 0.0), color=C_V, lw=1.7)
    p2.text(0.85, 0.28, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.5)
    p2.text(-1.4, 1.15, r"$\vec{B}\ (\otimes)$", color=C_B, bold=True, size_pt=8.8)

    p3 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    p3.arrow((-0.8, -1.05), (-0.8, 1.05), color=C_I, lw=1.8)
    p3.arrow((0.8, 1.05), (0.8, -1.05), color=C_I, lw=1.8)
    p3.text(-1.25, 0.0, "$I_1$", color=C_I, bold=True, size_pt=9.5)
    p3.text(1.25, 0.0, "$I_2$", color=C_I, bold=True, size_pt=9.5)

    p4 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    for x in (-1.2, 1.2):
        for y in (-0.9, 0.9):
            draw_otimes(p4, x, y, r=0.12)
    p4.line((-1.2, 0.2), (1.2, 0.2), color=C_CU, lw=3.0, zorder=5)
    p4.text(-1.45, 0.2, "M", bold=True, size_pt=9.2)
    p4.text(1.45, 0.2, "N", bold=True, size_pt=9.2)
    p4.arrow((0.0, 0.12), (0.0, -1.05), color=C_V, lw=1.7)
    p4.text(0.24, -0.85, r"$\vec{v}$", ha="left", color=C_V, bold=True, size_pt=9.5)

    p5 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    p5.arrow((-0.4, -0.3), (1.3, -0.3), color=C_V, lw=1.8)
    p5.arrow((-0.4, -0.3), (-0.4, 1.15), color=C_E, lw=1.8)
    p5.text(1.2, -0.68, r"$\vec{v}$", color=C_V, bold=True, size_pt=9.5)
    p5.text(-0.78, 1.0, r"$\vec{E}$", color=C_E, bold=True, size_pt=9.5)
    p5.text(0.45, 0.45, r"$\vec{B} = ?$", color=C_B, bold=True, size_pt=9.5)

    p6 = make_clean_canvas((-2.0, 2.0), (-1.4, 1.4), width_pt=180.0, height_pt=135.0, bg=C_BG)
    p6.rect(-1.15, -0.5, 2.3, 1.0, fill="#e2e8f0", edge=C_DARK, lw=1.1, zorder=2)
    for x in np.linspace(-0.9, 0.9, 6):
        p6.line((float(x) - 0.1, 0.52), (float(x) + 0.1, -0.52), color=C_I, lw=1.35, zorder=4)
        p6.arrow((float(x) - 0.03, 0.22), (float(x) + 0.04, -0.22), color=C_I, lw=1.15, head_len_pt=4.0, head_hw_pt=1.4, zorder=5)
    p6.text(-1.55, 0.0, "?", bold=True, size_pt=12.0)
    p6.text(1.55, 0.0, "?", bold=True, size_pt=12.0)

    render_panel_grid(
        [
            (p1, r"Hình 1: Tìm chiều lực từ $\vec{F}$?"),
            (p2, r"Hình 2: Electron ($q<0$) tìm $\vec{F}_L$?"),
            (p3, "Hình 3: Hai dòng ngược chiều hút/đẩy?"),
            (p4, "Hình 4: Thanh trượt XUỐNG, tìm $I_c$?"),
            (p5, r"Hình 5: Sóng ĐT ($\vec{E}$ lên, $\vec{v}$ phải), tìm $\vec{B}$?"),
            (p6, "Hình 6: Xác định cực N – S ống dây?"),
        ],
        VL12_FIG_DIR / "fig12_drill_3d_vector_practice.png",
        cols=3,
        suptitle="BÀI TẬP LUYỆN PHẢN XẠ 6 TÌNH HUỐNG QUY TẮC BÀN TAY & TAM DIỆN THUẬN",
        col_gutter_pt=10.0,
        row_gutter_pt=10.0,
    )


def main() -> None:
    fig01_hand_rules_master()
    fig02_tam_dien_thuan_emw_3d()
    fig03_lenz_4cases()
    fig04_lab_current_balance_and_FI()
    fig05_real_devices_4in1()
    fig06_exam101_balance_FI()
    fig07_exam101_rod_and_ut()
    fig08_exam102_Bt_piecewise()
    fig09_exam102_wire_and_speaker()
    fig10_exam103_balance_and_rod()
    fig11_exam103_phi_e_wave()
    fig12_drill_3d_vector_practice()
    files = sorted(VL12_FIG_DIR.glob("fig*.png"))
    print(f"RENDER_BATCH1_OK: {len(files)} figures (+SVG) at 300 DPI")


if __name__ == "__main__":
    main()
