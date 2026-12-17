"""render 20 authentic 300 dpi + vector svg figures for vl12 nbm bank & exams 201-205."""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from vl12_plot_helpers import (  # noqa: E402
    BLACK,
    C_B,
    C_CU,
    C_DARK,
    C_F,
    C_GRAY,
    C_I,
    C_V,
    TypstCanvas,
    VL12_NBM_DIR,
    VL12_PHOTO_DIR,
    draw_b_symbol,
    draw_physics_plot,
    fmt_num_vn,
    make_clean_canvas,
    render_panel_grid,
)

C_NAVY = "#1b365d"
C_BLUE = "#1d6fa5"
C_RED = "#c0392b"
C_GREEN = "#1e8449"
C_ORANGE = "#d35400"
C_LIGHT = "#ebf5fb"


def fig_mn_rail(filename: str, b_kind: str = "odot", v_dir: str = "right", title: str = "") -> None:
    c = make_clean_canvas((0.0, 10.0), (0.0, 5.6), width_pt=290.0, height_pt=175.0)
    for gx in np.linspace(2.2, 7.8, 5):
        for gy in np.linspace(1.75, 3.85, 3):
            draw_b_symbol(c, float(gx), float(gy), kind=b_kind, r=0.15, color=C_BLUE, lw=0.95)
    sym_txt = r"$\vec{B}\ (\odot)$" if b_kind == "odot" else r"$\vec{B}\ (\otimes)$"
    c.text(8.7, 5.05, sym_txt, color=C_BLUE, bold=True, size_pt=10.0)

    if v_dir == "right":
        c.line((1.4, 4.2), (8.6, 4.2), color="#2c3e50", lw=1.9)
        c.line((1.4, 1.4), (8.6, 1.4), color="#2c3e50", lw=1.9)
        c.line((1.4, 1.4), (1.4, 4.2), color="#2c3e50", lw=1.9)
        c.text(1.05, 4.35, "Q", color=C_NAVY, bold=True, size_pt=10.2)
        c.text(1.05, 1.05, "P", color=C_NAVY, bold=True, size_pt=10.2)
        mx = 5.4
        c.line((mx, 1.15), (mx, 4.45), color=C_RED, lw=3.0, zorder=5)
        c.text(mx - 0.15, 4.7, "M", color=C_RED, bold=True, size_pt=10.2)
        c.text(mx - 0.15, 0.72, "N", color=C_RED, bold=True, size_pt=10.2)
        c.arrow((mx + 0.15, 2.8), (mx + 1.8, 2.8), color=C_GREEN, lw=1.8, head_len_pt=5.8, head_hw_pt=2.1)
        c.text(mx + 1.0, 3.16, r"$\vec{v}$", color=C_GREEN, bold=True, size_pt=10.8)
    else:
        c.line((1.4, 4.2), (8.6, 4.2), color="#2c3e50", lw=1.9)
        c.line((1.4, 1.4), (8.6, 1.4), color="#2c3e50", lw=1.9)
        c.line((8.6, 1.4), (8.6, 4.2), color="#2c3e50", lw=1.9)
        c.text(8.85, 4.35, "Q", color=C_NAVY, bold=True, size_pt=10.2)
        c.text(8.85, 1.05, "P", color=C_NAVY, bold=True, size_pt=10.2)
        mx = 4.6
        c.line((mx, 1.15), (mx, 4.45), color=C_RED, lw=3.0, zorder=5)
        c.text(mx - 0.15, 4.7, "M", color=C_RED, bold=True, size_pt=10.2)
        c.text(mx - 0.15, 0.72, "N", color=C_RED, bold=True, size_pt=10.2)
        c.arrow((mx - 0.15, 2.8), (mx - 1.8, 2.8), color=C_GREEN, lw=1.8, head_len_pt=5.8, head_hw_pt=2.1)
        c.text(mx - 1.0, 3.16, r"$\vec{v}$", color=C_GREEN, bold=True, size_pt=10.8)

    render_panel_grid([(c, title)], VL12_NBM_DIR / filename, cols=1)


def fig_electronic_scale(
    filename: str,
    display_str: str,
    left_pole: str,
    right_pole: str,
    front_lbl: str,
    back_lbl: str,
    b_dir_text: str,
    title: str,
) -> None:
    c = make_clean_canvas((0.0, 10.0), (-0.35, 6.6), width_pt=295.0, height_pt=205.0)
    c.rect(1.4, 0.55, 7.2, 1.55, fill="#eaecee", edge="#34495e", lw=1.15, radius=4.0, zorder=2)
    c.rect(2.8, 0.85, 4.4, 0.88, fill="#d5f5e3", edge="#1e8449", lw=1.0, zorder=3)
    c.text(5.0, 1.29, display_str, color="#145a32", bold=True, size_pt=11.0, zorder=5)
    c.rect(2.0, 2.28, 6.0, 0.26, fill="#bdc3c7", edge="#34495e", lw=1.0, zorder=2)
    c.rect(2.6, 2.54, 4.8, 0.50, fill="#7f8c8d", edge="#2c3e50", lw=1.0, zorder=2)
    c_left = "#e74c3c" if left_pole == "N" else "#2e86c1"
    c_right = "#e74c3c" if right_pole == "N" else "#2e86c1"
    c.rect(2.6, 3.04, 1.25, 2.4, fill=c_left, edge="#2c3e50", lw=1.05, zorder=2)
    c.rect(6.15, 3.04, 1.25, 2.4, fill=c_right, edge="#2c3e50", lw=1.05, zorder=2)
    c.text(3.22, 4.24, left_pole, color="white", bold=True, size_pt=13.0, zorder=4)
    c.text(6.78, 4.24, right_pole, color="white", bold=True, size_pt=13.0, zorder=4)
    for y_arr in (3.55, 4.24, 4.92):
        if left_pole == "N":
            c.arrow((4.05, y_arr), (5.95, y_arr), color=C_BLUE, lw=1.05, ls="--", head_len_pt=4.2, head_hw_pt=1.5)
        else:
            c.arrow((5.95, y_arr), (4.05, y_arr), color=C_BLUE, lw=1.05, ls="--", head_len_pt=4.2, head_hw_pt=1.5)
    c.text(5.0, 5.85, b_dir_text, color=C_BLUE, bold=True, size_pt=9.2)
    c.line((4.35, 5.0), (5.65, 3.45), color=C_ORANGE, lw=3.2, zorder=5)
    c.line((0.7, 5.0), (4.35, 5.0), color="#566573", lw=1.15, ls="-.")
    c.line((5.65, 3.45), (9.3, 3.45), color="#566573", lw=1.15, ls="-.")
    c.text(0.65, 5.25, f"{back_lbl} (sau)", ha="left", color=C_ORANGE, bold=True, halo=True, size_pt=9.0)
    c.text(9.35, 3.72, f"{front_lbl} (trước)", ha="right", color=C_ORANGE, bold=True, halo=True, size_pt=9.0)
    c.text(5.0, -0.05, "Cân điện tử (nam châm đặt trên đĩa cân; dây dẫn cố định độc lập)", color=C_GRAY, size_pt=8.2)

    render_panel_grid([(c, title)], VL12_NBM_DIR / filename, cols=1)


def fig_transformer_u1(filename: str, u0_val: float, t15_ms: float, n1: int, n2: int, title: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=215.0, height_pt=165.0)
    a.rect(1.8, 1.2, 6.4, 4.6, fill="#d6dbdf", edge="#2c3e50", lw=1.25, zorder=2)
    a.rect(3.2, 2.3, 3.6, 2.4, fill="white", edge="#2c3e50", lw=1.05, zorder=3)
    for yy in np.linspace(1.8, 5.2, 8):
        a.line((1.4, float(yy)), (3.4, float(yy) - 0.12), color=C_RED, lw=1.5, zorder=4)
    for yy in np.linspace(2.2, 4.8, 4):
        a.line((6.6, float(yy)), (8.6, float(yy) - 0.12), color=C_BLUE, lw=1.5, zorder=4)
    a.text(2.4, 6.25, f"Cuộn sơ cấp\n($N_1 = {n1}$ vòng)", color=C_RED, bold=True, size_pt=8.4)
    a.text(7.6, 6.25, f"Cuộn thứ cấp\n($N_2 = {n2}$ vòng)", color=C_BLUE, bold=True, size_pt=8.4)
    a.text(5.0, 0.45, "Hình 1: Lõi thép máy biến áp", color=C_NAVY, bold=True, size_pt=8.4)

    T_ms = t15_ms / 1.5
    t = np.linspace(0.0, t15_ms * 1.15, 500)
    u = u0_val * np.sin(2.0 * math.pi * t / T_ms)
    b = draw_physics_plot(
        (0.0, t15_ms * 1.15),
        (-u0_val * 1.22, u0_val * 1.22),
        r"$t\ (\mathrm{ms})$",
        r"$u_1\ (\mathrm{V})$",
        xticks=[0, round(T_ms * 0.5, 1), round(T_ms, 1), t15_ms],
        yticks=[-u0_val, -u0_val / 2, 0, u0_val / 2, u0_val],
        width_pt=275.0,
        height_pt=165.0,
    )
    b.polyline(t, u, color=C_RED, lw=1.5, zorder=5)
    b.dot(t15_ms, 0.0, r_pt=2.3, color=C_NAVY)
    b.arrow((t15_ms - T_ms * 0.25, u0_val * 0.35), (t15_ms, 0.0), color=C_NAVY, lw=0.9)
    b.text(t15_ms - T_ms * 0.25, u0_val * 0.38, f"{int(t15_ms)} ms", va="bottom", color=C_NAVY, bold=True, halo=True, size_pt=8.4)

    render_panel_grid(
        [(a, None), (b, "Hình 2: Đồ thị $u_1(t)$")],
        VL12_NBM_DIR / filename,
        cols=2,
        suptitle=title,
        suptitle_color=C_NAVY,
        col_gutter_pt=10.0,
    )


def fig_guitar_pickup(filename: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=215.0, height_pt=170.0)
    a.image_box("real_photos/guitar_pickup.jpg", 0.2, 0.2, 9.6, 6.6)

    b = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=235.0, height_pt=170.0)
    xs = np.linspace(0.8, 9.2, 200)
    b.polyline(xs, 5.5 + 0.22 * np.sin(2.5 * xs), color="#2c3e50", lw=1.7)
    b.polyline(xs, 5.5 - 0.22 * np.sin(2.5 * xs), color="#7f8c8d", lw=0.85, ls="--")
    b.arrow((6.2, 6.2), (7.5, 5.65), color=C_NAVY, lw=0.9)
    b.text(5.8, 6.35, "(3) Dây đàn thép dao động", ha="center", color=C_NAVY, bold=True, size_pt=8.4)
    b.rect(4.1, 1.3, 1.8, 3.2, fill="#e74c3c", edge="#2c3e50", lw=1.0, zorder=2)
    b.rect(4.1, 1.3, 1.8, 1.5, fill="#2e86c1", edge="#2c3e50", lw=1.0, zorder=2)
    b.text(5.0, 3.7, "N", color="white", bold=True, size_pt=10.5, zorder=4)
    b.text(5.0, 2.0, "S", color="white", bold=True, size_pt=10.5, zorder=4)
    b.arrow((2.2, 0.8), (4.8, 1.3), color=C_RED, lw=0.9)
    b.text(0.4, 0.55, "(1) Nam châm vĩnh cửu", ha="left", color=C_RED, bold=True, size_pt=8.4)
    for yy in np.linspace(1.9, 4.1, 7):
        b.line((3.4, float(yy)), (6.6, float(yy)), color=C_ORANGE, lw=1.5, zorder=5)
    b.line((6.6, 2.4), (8.6, 2.4), color=C_ORANGE, lw=1.2)
    b.line((6.6, 1.9), (8.6, 1.9), color=C_ORANGE, lw=1.2)
    b.rect(7.6, 1.45, 2.1, 1.35, fill=C_LIGHT, edge=C_BLUE, lw=0.95, radius=3.5, zorder=3)
    b.text(8.65, 2.12, "Máy\ntăng âm", color=C_NAVY, bold=True, size_pt=8.0, zorder=5)
    b.arrow((1.5, 4.0), (3.4, 3.2), color=C_ORANGE, lw=0.9)
    b.text(0.15, 4.15, "(2) Cuộn dây\ncảm ứng", ha="left", color=C_ORANGE, bold=True, size_pt=8.2)

    render_panel_grid(
        [
            (a, "Ảnh thực tế bộ thu (pickup) guitar điện"),
            (b, "Sơ đồ phóng to bộ thu pickup (1–2–3)"),
        ],
        VL12_NBM_DIR / filename,
        cols=2,
        col_gutter_pt=10.0,
    )


def fig_speaker_ut(filename: str, T_ms: float, U0_V: float, title: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=210.0, height_pt=170.0)
    a.rect(1.2, 1.6, 2.3, 3.8, fill="#95a5a6", edge="#2c3e50", lw=1.05, zorder=2)
    a.rect(2.5, 2.5, 1.4, 2.0, fill="#e74c3c", edge="#2c3e50", lw=0.95, zorder=3)
    a.text(2.0, 5.75, "Nam châm", color=C_NAVY, bold=True, size_pt=8.2)
    a.rect(3.6, 2.2, 1.2, 2.6, fill=None, edge=C_ORANGE, lw=1.6, zorder=4)
    for yy in np.linspace(2.4, 4.6, 7):
        a.line((3.6, float(yy)), (4.8, float(yy)), color=C_ORANGE, lw=0.95, zorder=4)
    a.arrow((3.1, 1.1), (4.2, 2.2), color=C_ORANGE, lw=0.9)
    a.text(2.8, 0.55, "Cuộn âm\n(Dây cuốn)", color=C_ORANGE, bold=True, size_pt=8.0)
    a.line((4.8, 4.7), (8.0, 6.2), color="#2c3e50", lw=1.6)
    a.line((4.8, 2.3), (8.0, 0.8), color="#2c3e50", lw=1.6)
    a.line((8.0, 0.8), (8.0, 6.2), color="#7f8c8d", lw=0.95, ls="--")
    a.text(6.9, 3.5, "Màng loa\n(dao động)", color=C_NAVY, bold=True, size_pt=8.4)
    a.text(8.5, 6.2, "Viền", color=C_GRAY, size_pt=7.8)
    a.text(5.0, 6.65, "Mô hình loa điện động", color=C_NAVY, bold=True, size_pt=8.6)

    t_max = 30.0
    t = np.linspace(0.0, t_max, 600)
    u = U0_V * np.cos(2.0 * math.pi * t / T_ms)
    b = draw_physics_plot(
        (0.0, t_max),
        (-U0_V * 1.25, U0_V * 1.25),
        r"$t\ (\times 10^{-3}\ \mathrm{s})$",
        r"$u\ (\mathrm{V})$",
        xticks=[0, 5, 10, 15, 20, 25, 30],
        yticks=[-U0_V, -U0_V / 2, 0, U0_V / 2, U0_V],
        width_pt=285.0,
        height_pt=170.0,
    )
    b.polyline(t, u, color=C_BLUE, lw=1.55, zorder=5)
    b.dot(0.0, U0_V, r_pt=2.2, color=C_RED)
    b.dot(T_ms, U0_V, r_pt=2.2, color=C_RED)
    b.arrow((min(T_ms + 3.5, 22.0), U0_V * 1.05), (T_ms, U0_V), color=C_RED, lw=0.9)
    b.text(min(T_ms + 3.5, 22.0), U0_V * 1.05, f"$T = {fmt_num_vn(T_ms)}$ ms", ha="left", color=C_RED, bold=True, halo=True, size_pt=8.4)

    render_panel_grid(
        [(a, None), (b, "Đồ thị điện áp tín hiệu vào loa $u(t)$")],
        VL12_NBM_DIR / filename,
        cols=2,
        suptitle=title,
        suptitle_color=C_NAVY,
        col_gutter_pt=10.0,
    )


def fig_ab_umagnet_202(filename: str) -> None:
    c = make_clean_canvas((0.0, 11.0), (0.0, 6.5), width_pt=300.0, height_pt=185.0)
    c.rect(4.4, 4.9, 2.8, 0.9, fill="#e74c3c", edge="#2c3e50", lw=1.05, zorder=2)
    c.rect(4.4, 1.5, 2.8, 0.9, fill="#2e86c1", edge="#2c3e50", lw=1.05, zorder=2)
    c.rect(7.0, 1.5, 0.7, 4.3, fill="#7f8c8d", edge="#2c3e50", lw=1.05, zorder=2)
    c.text(5.8, 5.35, "N", color="white", bold=True, size_pt=12.0, zorder=4)
    c.text(5.8, 1.95, "S", color="white", bold=True, size_pt=12.0, zorder=4)
    for xx in (4.9, 5.8, 6.6):
        c.arrow((xx, 4.75), (xx, 2.55), color=C_BLUE, lw=1.0, ls="--", head_len_pt=4.2, head_hw_pt=1.5)
    c.text(6.85, 3.65, r"$\vec{B}$", ha="right", color=C_BLUE, bold=True, size_pt=10.2)
    c.line((3.2, 3.95), (8.8, 3.95), color="#34495e", lw=1.5)
    c.line((3.2, 3.15), (8.8, 3.15), color="#34495e", lw=1.5)
    c.line((5.4, 2.95), (5.4, 4.15), color=C_ORANGE, lw=2.8, zorder=5)
    c.text(5.15, 4.25, "A (sau)", ha="right", color=C_ORANGE, bold=True, size_pt=8.8)
    c.text(5.15, 2.68, "B (trước)", ha="right", color=C_ORANGE, bold=True, size_pt=8.8)
    c.polyline([3.2, 1.0, 1.0, 3.2, 3.2], [3.95, 3.95, 1.2, 1.2, 3.15], color="#2c3e50", lw=1.2)
    c.line((0.65, 2.8), (1.35, 2.8), color=C_RED, lw=1.7)
    c.line((0.82, 2.45), (1.18, 2.45), color="#2c3e50", lw=2.5)
    c.text(0.45, 2.95, "+", color=C_RED, bold=True, size_pt=9.8)
    c.text(0.45, 2.32, "−", color="#2c3e50", bold=True, size_pt=9.8)
    c.text(0.35, 2.65, "$E_1$", ha="right", color=C_NAVY, bold=True, size_pt=9.5)
    c.rect(1.4, 0.95, 1.4, 0.5, fill="white", edge=C_NAVY, lw=1.05, zorder=4)
    c.arrow((2.1, 2.0), (2.1, 1.45), color=C_GREEN, lw=1.2)
    c.text(2.1, 0.55, "Biến trở $R_1$ (con chạy)", color=C_NAVY, bold=True, size_pt=8.5)
    c.text(2.1, 4.2, "Khóa K", color=C_NAVY, bold=True, size_pt=8.5)
    render_panel_grid([(c, "Biến thể Câu 154 (Đề 202): Thanh AB trên ray trong nam châm chữ U (N trên, S dưới)")], VL12_NBM_DIR / filename, cols=1)


def fig_mn_friction_202(filename: str) -> None:
    c = make_clean_canvas((0.0, 10.0), (0.0, 5.2), width_pt=290.0, height_pt=170.0)
    for gx in (1.8, 3.2, 7.2, 8.4):
        for gy in np.linspace(1.0, 4.2, 3):
            draw_b_symbol(c, gx, float(gy), kind="otimes", r=0.15, color=C_BLUE, lw=0.95)
    c.text(8.8, 4.75, r"$\vec{B}\ (\otimes)$", color=C_BLUE, bold=True, size_pt=10.0)
    c.line((1.2, 3.8), (8.8, 3.8), color="#2c3e50", lw=1.9)
    c.line((1.2, 1.4), (8.8, 1.4), color="#2c3e50", lw=1.9)
    mx = 4.6
    c.line((mx, 1.1), (mx, 4.1), color=C_RED, lw=3.2, zorder=5)
    c.arrow((mx, 3.3), (mx, 1.9), color="white", lw=1.35, head_len_pt=4.5, head_hw_pt=1.6, zorder=6)
    c.text(mx - 0.12, 4.35, "N", color=C_RED, bold=True, size_pt=10.2)
    c.text(mx - 0.12, 0.65, "M", color=C_RED, bold=True, size_pt=10.2)
    c.text(mx + 0.38, 2.6, r"$I\ (N \to M)$", ha="left", color=C_RED, bold=True, halo=True, size_pt=9.6)
    render_panel_grid([(c, "Biến thể Câu 171 (Đề 202): Thanh MN trên hai ray nằm ngang trong từ trường đều")], VL12_NBM_DIR / filename, cols=1)


def fig_induction_cooker(filename: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=215.0, height_pt=170.0)
    a.image_box("real_photos/induction_cooker.jpg", 0.2, 0.2, 9.6, 6.6)

    b = make_clean_canvas((0.0, 10.8), (0.0, 7.0), width_pt=245.0, height_pt=170.0)
    b.rect(1.9, 4.1, 5.9, 2.2, fill="#d6dbdf", edge="#2c3e50", lw=1.1, zorder=2)
    b.rect(1.9, 3.8, 5.9, 0.35, fill="#e74c3c", edge="#2c3e50", lw=0.95, zorder=3)
    b.text(4.85, 5.2, "Nồi nấu (nước/thức ăn)", color=C_NAVY, bold=True, size_pt=8.4, zorder=5)
    b.text(8.1, 3.98, "Đáy nồi\ncó từ tính", ha="left", color=C_RED, bold=True, size_pt=7.8)
    b.rect(0.8, 3.25, 8.4, 0.45, fill="#aed6f1", edge="#2874a6", lw=0.95, zorder=3)
    b.text(5.0, 3.47, "Mặt bếp thủy tinh chịu nhiệt", color=C_NAVY, bold=True, size_pt=7.8, zorder=5)
    for xx in np.linspace(2.2, 7.8, 9):
        b.ellipse_data(float(xx), 2.55, 0.24, 0.24, fill="#e67e22", edge="#935116", lw=0.85, zorder=4)
    b.text(8.3, 2.55, "Cuộn dây\ncảm ứng", ha="left", color=C_ORANGE, bold=True, size_pt=7.8)
    for xx in (3.2, 5.0, 6.8):
        b.arrow((xx, 2.85), (xx, 4.35), color=C_BLUE, lw=1.05, ls="--", double_head=True, head_len_pt=4.0, head_hw_pt=1.4)
    b.text(1.4, 4.2, "Từ trường\nbiến thiên", color=C_BLUE, bold=True, size_pt=7.6)
    b.rect(2.4, 0.65, 5.2, 1.1, fill="#eaeded", edge="#2c3e50", lw=0.95, radius=3.5, zorder=3)
    b.text(5.0, 1.2, "Mạch điều khiển (AC tần số cao)", color=C_NAVY, bold=True, size_pt=8.2, zorder=5)

    render_panel_grid(
        [
            (a, "Ảnh thực tế mặt bếp từ gia dụng"),
            (b, "Sơ đồ cấu tạo bếp từ (giống Câu 177)"),
        ],
        VL12_NBM_DIR / filename,
        cols=2,
        col_gutter_pt=10.0,
    )


def fig_shake_flashlight(filename: str) -> None:
    c = make_clean_canvas((0.0, 12.0), (0.0, 5.0), width_pt=320.0, height_pt=155.0)
    c.rect(1.2, 1.5, 9.6, 2.0, fill="#f8f9f9", edge="#2c3e50", lw=1.15, radius=4.0, zorder=2)
    c.polygon([(1.2, 1.5), (0.3, 1.0), (0.3, 4.0), (1.2, 3.5)], fill="#f9e79f", edge="#b7950b", lw=1.05, zorder=3)
    c.text(0.75, 4.35, "Bộ đèn LED", color=C_ORANGE, bold=True, size_pt=8.4)
    c.rect(1.5, 1.65, 0.45, 1.7, fill="#566573", edge="#2c3e50", lw=0.9, zorder=3)
    c.rect(10.05, 1.65, 0.45, 1.7, fill="#566573", edge="#2c3e50", lw=0.9, zorder=3)
    c.text(1.72, 0.95, "Đệm cao su", color=C_GRAY, bold=True, size_pt=7.8)
    c.text(10.27, 0.95, "Đệm cao su", color=C_GRAY, bold=True, size_pt=7.8)
    for xx in np.linspace(4.8, 7.2, 10):
        c.line((float(xx), 1.42), (float(xx), 3.58), color=C_ORANGE, lw=1.7, zorder=4)
    c.text(6.0, 4.1, "Cuộn dây đặt cố định", color=C_ORANGE, bold=True, size_pt=8.5)
    c.rect(4.1, 2.05, 1.4, 0.9, fill="#e74c3c", edge="#2c3e50", lw=0.95, zorder=5)
    c.rect(5.5, 2.05, 1.4, 0.9, fill="#2e86c1", edge="#2c3e50", lw=0.95, zorder=5)
    c.text(4.8, 2.5, "N", color="white", bold=True, size_pt=9.5, zorder=6)
    c.text(6.2, 2.5, "S", color="white", bold=True, size_pt=9.5, zorder=6)
    c.arrow((3.0, 2.5), (4.0, 2.5), color=C_GREEN, lw=1.35, double_head=True, head_len_pt=4.5, head_hw_pt=1.6)
    c.arrow((7.0, 2.5), (8.0, 2.5), color=C_GREEN, lw=1.35, double_head=True, head_len_pt=4.5, head_hw_pt=1.6)
    c.text(6.0, 0.65, "Thanh nam châm vĩnh cửu dịch chuyển qua lại giữa hai đệm cao su", color=C_NAVY, bold=True, size_pt=8.4)
    c.rect(2.3, 3.65, 2.1, 0.72, fill=C_LIGHT, edge=C_BLUE, lw=0.9, zorder=4)
    c.text(3.35, 4.01, "Mạch chỉnh lưu\n& Tụ điện", color=C_NAVY, bold=True, size_pt=7.4, zorder=5)
    render_panel_grid([(c, "Sơ đồ cấu tạo đèn pin lắc tay (Câu 170 & Câu 175 – Đề 203 & 204)")], VL12_NBM_DIR / filename, cols=1)


def fig_mic_dynamic(filename: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=195.0, height_pt=165.0)
    a.image_box("real_photos/microphone.jpg", 0.2, 0.2, 9.6, 6.6)

    b = make_clean_canvas((0.0, 10.5), (0.0, 6.5), width_pt=255.0, height_pt=165.0)
    for r in (0.6, 1.1, 1.6):
        b.arc_data(0.6, 3.25, r, r * 1.1, -45, 45, color=C_GREEN, lw=1.25)
    b.text(1.0, 5.2, "Sóng âm\ntác động", color=C_GREEN, bold=True, size_pt=8.4)
    b.polyline([2.8, 3.3, 2.8], [1.2, 3.25, 5.3], color="#2c3e50", lw=2.0)
    b.text(2.9, 5.65, "Màng rung", color=C_NAVY, bold=True, size_pt=8.4)
    b.rect(3.3, 2.45, 1.8, 1.6, fill=None, edge=C_ORANGE, lw=1.5, zorder=4)
    for xx in np.linspace(3.5, 4.9, 6):
        b.line((float(xx), 2.45), (float(xx), 4.05), color=C_ORANGE, lw=1.15, zorder=4)
    b.text(4.2, 4.5, "Cuộn dây\n(di chuyển)", color=C_ORANGE, bold=True, size_pt=8.0)
    b.rect(4.5, 2.8, 2.8, 0.9, fill="#e74c3c", edge="#2c3e50", lw=1.0, zorder=3)
    b.text(5.9, 3.25, "Nam châm (N)", color="white", bold=True, size_pt=8.2, zorder=5)
    b.polyline([4.2, 4.2, 7.8], [2.45, 1.2, 1.2], color=C_BLUE, lw=1.2)
    b.polyline([4.7, 4.7, 7.8], [2.45, 1.7, 1.7], color=C_BLUE, lw=1.2)
    b.text(7.5, 1.9, "A", color=C_BLUE, bold=True, size_pt=8.6)
    b.text(7.5, 0.88, "B", color=C_BLUE, bold=True, size_pt=8.6)
    b.rect(7.8, 0.85, 2.3, 1.25, fill=C_LIGHT, edge=C_BLUE, lw=0.95, radius=3.5, zorder=3)
    b.text(8.95, 1.47, "Mạch\nkhuếch đại\n→ Loa", color=C_NAVY, bold=True, size_pt=7.8, zorder=5)

    render_panel_grid(
        [
            (a, "Ảnh thực tế micro điện động"),
            (b, "Sơ đồ nguyên lý micro điện động (giống Câu 174)"),
        ],
        VL12_NBM_DIR / filename,
        cols=2,
        col_gutter_pt=10.0,
    )


def fig_nfc_pos(filename: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 6.5), width_pt=215.0, height_pt=165.0)
    a.image_box("real_photos/nfc_pos.jpg", 0.2, 0.2, 9.6, 6.1)

    b = make_clean_canvas((0.0, 10.0), (0.0, 6.5), width_pt=235.0, height_pt=165.0)
    b.rect(1.4, 1.5, 7.2, 3.6, fill="#fef9e7", edge="#b7950b", lw=1.15, radius=4.5, zorder=2)
    for pad in (0.25, 0.5, 0.75):
        b.rect(1.4 + pad, 1.5 + pad, 7.2 - 2 * pad, 3.6 - 2 * pad, fill=None, edge=C_ORANGE, lw=0.95, zorder=3)
    b.rect(4.2, 2.8, 1.6, 1.0, fill="#2c3e50", edge=BLACK, lw=0.8, zorder=4)
    b.text(5.0, 3.3, "Chip\nNFC", color="white", bold=True, size_pt=7.8, zorder=5)
    for gx in (2.6, 7.4):
        for gy in (2.4, 4.2):
            draw_b_symbol(b, gx, gy, kind="otimes", r=0.22, color=C_BLUE, lw=0.95)
    b.text(5.0, 5.65, r"Từ trường máy POS: $\vec{B}(t) \perp S$ biến thiên", color=C_BLUE, bold=True, size_pt=8.4)
    b.text(5.0, 0.75, r"$|e_c| = N\cdot S\cdot \left|\dfrac{\Delta B}{\Delta t}\right| \Rightarrow I_c = \dfrac{|e_c|}{R}$", color=C_NAVY, bold=True, size_pt=8.8)

    render_panel_grid(
        [
            (a, "Ảnh thực tế cuộn dây anten bên trong thẻ NFC"),
            (b, "Nguyên lý cảm ứng điện từ trên thẻ NFC (Câu 166)"),
        ],
        VL12_NBM_DIR / filename,
        cols=2,
        col_gutter_pt=10.0,
    )


def fig_wireless_charger(filename: str) -> None:
    c = make_clean_canvas((0.0, 10.5), (0.0, 6.8), width_pt=295.0, height_pt=195.0)
    c.rect(1.6, 3.9, 6.8, 2.2, fill="#eaeded", edge="#2c3e50", lw=1.15, radius=4.5, zorder=2)
    c.rect(3.0, 5.15, 4.0, 0.65, fill="#abebc6", edge="#1e8449", lw=0.95, zorder=3)
    c.text(5.0, 5.47, "Pin điện thoại (Li-ion)", color="#145a32", bold=True, size_pt=8.8, zorder=5)
    for xx in np.linspace(2.6, 7.4, 9):
        c.ellipse_data(float(xx), 4.35, 0.18, 0.18, fill=C_BLUE, edge=C_NAVY, lw=0.8, zorder=4)
    c.text(8.55, 4.35, "Cuộn thứ cấp\n(trong ĐT)", ha="left", color=C_BLUE, bold=True, size_pt=8.2)
    c.rect(1.2, 0.8, 7.6, 2.2, fill="#d6dbdf", edge="#2c3e50", lw=1.15, radius=4.5, zorder=2)
    c.line((1.2, 2.85), (8.8, 2.85), color="#566573", lw=1.7)
    c.text(5.0, 3.28, "Mặt trên của đế sạc không dây", color=C_GRAY, bold=True, size_pt=8.2)
    for xx in np.linspace(2.4, 7.6, 10):
        c.ellipse_data(float(xx), 1.9, 0.19, 0.19, fill=C_ORANGE, edge="#935116", lw=0.8, zorder=4)
    c.text(8.9, 1.9, "Cuộn sơ cấp\n(trong đế sạc)", ha="left", color=C_ORANGE, bold=True, size_pt=8.2)
    c.text(5.0, 1.15, "Nguồn điện xoay chiều tần số cao", color=C_NAVY, bold=True, size_pt=8.4)
    for xx in (3.4, 5.0, 6.6):
        c.arrow((xx, 2.15), (xx, 4.15), color=C_RED, lw=1.1, ls="--", double_head=True, head_len_pt=4.0, head_hw_pt=1.4)

    render_panel_grid([(c, "Sơ đồ cấu tạo sạc điện không dây (Câu 54 & Câu 176 – Đề 204)")], VL12_NBM_DIR / filename, cols=1)


def fig_dynamo_real(filename: str) -> None:
    a = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=215.0, height_pt=165.0)
    a.image_box("real_photos/bicycle_dynamo.jpg", 0.2, 0.2, 9.6, 6.6)

    b = make_clean_canvas((0.0, 10.0), (0.0, 7.0), width_pt=235.0, height_pt=165.0)
    b.ellipse_data(5.0, 6.1, 1.2, 0.35, fill="#566573", edge="#2c3e50", lw=1.0, zorder=3)
    b.line((5.0, 3.6), (5.0, 5.75), color="#2c3e50", lw=1.9)
    b.text(7.7, 6.1, "Núm dẫn động\n(tiếp xúc lốp)", color=C_NAVY, bold=True, size_pt=8.0)
    b.rect(3.6, 2.6, 1.4, 1.2, fill="#e74c3c", edge="#2c3e50", lw=1.0, zorder=3)
    b.rect(5.0, 2.6, 1.4, 1.2, fill="#2e86c1", edge="#2c3e50", lw=1.0, zorder=3)
    b.text(4.3, 3.2, "N", color="white", bold=True, size_pt=10.0, zorder=5)
    b.text(5.7, 3.2, "S", color="white", bold=True, size_pt=10.0, zorder=5)
    b.text(1.7, 3.2, "Nam châm\n(Roto quay)", color=C_RED, bold=True, size_pt=8.2)
    b.rect(3.4, 0.8, 3.2, 1.15, fill="#fad7a0", edge=C_ORANGE, lw=1.15, zorder=3)
    b.text(5.0, 1.38, "Cuộn dây dẫn\n(Stato đứng yên)", color=C_NAVY, bold=True, size_pt=8.2, zorder=5)
    b.line((6.6, 1.6), (8.8, 1.6), color=C_ORANGE, lw=1.2)
    b.line((6.6, 1.1), (8.8, 1.1), color=C_ORANGE, lw=1.2)
    b.text(9.0, 1.35, "Ra\nđèn", ha="left", color=C_GREEN, bold=True, size_pt=8.2)

    render_panel_grid(
        [
            (a, "Ảnh thực tế dynamo gắn bánh xe đạp"),
            (b, "Sơ đồ cấu tạo dynamo xe đạp (giống Câu 80)"),
        ],
        VL12_NBM_DIR / filename,
        cols=2,
        col_gutter_pt=10.0,
    )


def fig_real_devices_atlas(filename: str) -> None:
    items = [
        ("electric_bell.jpg", "Chuông điện (Câu 118, 151)\nNguyên lý: Tương tác từ (nam châm điện hút búa)"),
        ("maglev_train.jpg", "Tàu đệm từ Maglev (Câu 62, 75, 94)\nNguyên lý: Tương tác từ (đẩy nâng & kéo đẩy)"),
        ("induction_heating.jpg", "Nung cảm ứng kim loại (Câu 139)\nNguyên lý: Cảm ứng điện từ (dòng Foucault AC)"),
        ("radar_gun.jpg", "Súng bắn tốc độ Radar (Câu 9, 52)\nNguyên lý: Thu – phát sóng vô tuyến điện từ"),
    ]
    panels = []
    for fname, cap in items:
        c = make_clean_canvas((0.0, 10.0), (0.0, 6.8), width_pt=240.0, height_pt=165.0)
        c.image_box(f"real_photos/{fname}", 0.2, 0.2, 9.6, 6.4)
        panels.append((c, cap))

    render_panel_grid(
        panels,
        VL12_NBM_DIR / filename,
        cols=2,
        suptitle="Tập ảnh thực tế các thiết bị trọng tâm trong bộ đề 178 câu GV Nguyễn Ban Mai",
        suptitle_color=C_NAVY,
        col_gutter_pt=12.0,
        row_gutter_pt=10.0,
    )


def main() -> None:
    fig_mn_rail("nbm_01_mn_rail_201.png", b_kind="odot", v_dir="right",
                title="Biến thể Câu 153 (Đề 201): Thanh MN trượt sang phải trong từ trường đều")
    fig_electronic_scale("nbm_02_scale_up_201.png", "000.000 g", "N", "S", "P", "Q",
                         r"$\vec{B}$ hướng sang phải (N → S)",
                         "Biến thể Câu 155 (Đề 201): Cân điện tử đo cảm ứng từ B (số chỉ cân tăng)")
    fig_transformer_u1("nbm_03_transformer_u1_201.png", u0_val=300, t15_ms=60, n1=800, n2=120,
                       title="Biến thể Câu 157 (Đề 201): Máy biến áp lí tưởng & đồ thị điện áp sơ cấp")
    fig_guitar_pickup("nbm_04_guitar_pickup_201.png")
    fig_speaker_ut("nbm_05_speaker_ut_201.png", T_ms=16.0, U0_V=4.0,
                   title="Biến thể Câu 178 (Đề 201): Loa điện động và đồ thị u(t) (T = 16 ms)")

    fig_ab_umagnet_202("nbm_06_ab_umagnet_202.png")
    fig_electronic_scale("nbm_07_scale_down_202.png", "420.600 g", "S", "N", "P", "Q",
                         r"$\vec{B}$ hướng sang trái (N → S)",
                         "Biến thể Câu 156 (Đề 202): Cân điện tử đo cảm ứng từ B (số chỉ cân giảm)")
    fig_mn_friction_202("nbm_08_mn_friction_202.png")
    fig_induction_cooker("nbm_09_induction_cooker_202.png")
    fig_speaker_ut("nbm_10_speaker_ut_202.png", T_ms=12.5, U0_V=4.0,
                   title="Biến thể Câu 178 (Đề 202): Loa điện động và đồ thị u(t) (T = 12,5 ms)")

    fig_shake_flashlight("nbm_11_shake_flashlight_203.png")
    fig_mic_dynamic("nbm_12_mic_dynamic_203.png")
    fig_nfc_pos("nbm_13_nfc_pos_203.png")

    fig_wireless_charger("nbm_14_wireless_charger_204.png")
    fig_speaker_ut("nbm_15_speaker_ut_204.png", T_ms=14.0, U0_V=4.0,
                   title="Biến thể Câu 178 (Đề 204): Loa điện động và đồ thị u(t) (T = 14 ms)")

    fig_mn_rail("nbm_16_mn_left_205.png", b_kind="otimes", v_dir="left",
                title="Biến thể Câu 153 (Đề 205): Thanh MN trượt sang trái trong từ trường hướng vào")
    fig_transformer_u1("nbm_17_transformer_u1_205.png", u0_val=60, t15_ms=30, n1=200, n2=1000,
                       title="Biến thể Câu 157 (Đề 205): Máy tăng áp lí tưởng & đồ thị điện áp sơ cấp")
    fig_speaker_ut("nbm_18_speaker_ut_205.png", T_ms=11.0, U0_V=4.0,
                   title="Biến thể Câu 178 (Đề 205): Loa điện động và đồ thị u(t) (T = 11 ms)")

    fig_dynamo_real("nbm_19_dynamo_real_ref.png")
    fig_real_devices_atlas("nbm_20_real_devices_atlas.png")

    files = sorted([p for p in VL12_NBM_DIR.glob("nbm_*.png")])
    print(f"NBM_AUTHENTIC_FIGURES_RENDERED: PASS | COUNT={len(files)} (+SVG)")


if __name__ == "__main__":
    main()
