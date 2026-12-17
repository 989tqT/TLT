"""shared t12 traditional-exam graph, statistical chart, and 3d figure helpers."""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Callable, Sequence

import numpy as np

SHARED_PARENT = Path(__file__).resolve().parents[3]
if str(SHARED_PARENT) not in sys.path:
    sys.path.insert(0, str(SHARED_PARENT))

from shared_render import (  # noqa: E402
    Scene3D,
    TypstCanvas,
    fit_smooth_extrema_curve,
    fmt_num_vn,
    render_panel_grid,
)
from shared_render.typst_core import (  # noqa: E402
    AMBER,
    BLACK,
    BLUE,
    GRAY,
    INK,
    NAVY,
    RED,
    SLATE,
    TEAL,
)

T12_FIG_DIR = Path(__file__).resolve().parent.parent / "deliverables" / "assets" / "figures"
T12_FIG_DIR.mkdir(parents=True, exist_ok=True)


def make_exam_graph(
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    xticks: Sequence[float | tuple[float, str]] | None = None,
    yticks: Sequence[float | tuple[float, str]] | None = None,
    width_pt: float = 235.0,
    height_pt: float = 185.0,
    pad: tuple[float, float, float, float] = (12.0, 12.0, 10.0, 12.0),
) -> TypstCanvas:
    """create a traditional monochrome vietnamese exam cartesian graph canvas."""
    c = TypstCanvas(width_pt=width_pt, height_pt=height_pt, xlim=xlim, ylim=ylim, pad=pad, font_size_pt=9.5)
    c.setup_exam_axes(xticks=xticks, yticks=yticks, axis_lw=0.88)
    return c


def draw_vertical_asymptote(c: TypstCanvas, x0: float, color: str = SLATE, lw: float = 0.85) -> None:
    c.line((x0, c.ylim[0] * 0.98), (x0, c.ylim[1] * 0.98), color=color, lw=lw, ls="--", zorder=2)


def draw_horizontal_asymptote(c: TypstCanvas, y0: float, color: str = SLATE, lw: float = 0.85) -> None:
    c.line((c.xlim[0] * 0.98, y0), (c.xlim[1] * 0.98, y0), color=color, lw=lw, ls="--", zorder=2)


def draw_oblique_asymptote(
    c: TypstCanvas,
    slope: float,
    intercept: float,
    x_range: tuple[float, float] | None = None,
    color: str = SLATE,
    lw: float = 0.85,
) -> None:
    xr = x_range if x_range else (c.xlim[0] * 0.96, c.xlim[1] * 0.96)
    c.plot_function(lambda x: slope * x + intercept, xr, ylim_clip=(c.ylim[0] * 0.98, c.ylim[1] * 0.98), n_samples=60, color=color, lw=lw, ls="--", zorder=2)


def draw_rational_branches(
    c: TypstCanvas,
    fn: Callable[[float], float],
    va_x: float,
    gap: float = 0.16,
    color: str = BLACK,
    lw: float = 1.35,
) -> None:
    x0, x1 = c.xlim
    y0, y1 = c.ylim
    clip = (y0 * 0.98, y1 * 0.98)
    if x0 < va_x - gap:
        c.plot_function(fn, (x0 * 0.96, va_x - gap), ylim_clip=clip, n_samples=320, color=color, lw=lw, zorder=5)
    if x1 > va_x + gap:
        c.plot_function(fn, (va_x + gap, x1 * 0.96), ylim_clip=clip, n_samples=320, color=color, lw=lw, zorder=5)


def draw_smooth_extrema_graph(
    c: TypstCanvas,
    pts: Sequence[tuple[float, float]],
    show_dots: bool = True,
    show_proj: bool = True,
    color: str = BLACK,
) -> None:
    xs, ys = fit_smooth_extrema_curve(pts)
    c.polyline(xs, ys, color=color, lw=1.35, zorder=5)
    for px, py in pts:
        if show_proj:
            c.dashed_proj(px, py, color=SLATE, dot_color=BLACK, draw_dot=show_dots)
        elif show_dots:
            c.dot(px, py, r_pt=1.8, color=BLACK)


def draw_bar_or_hist(
    out_png: Path,
    title: str,
    xlabel: str,
    ylabel: str,
    ylim_max: float,
    yticks: Sequence[float],
    series: Sequence[tuple[str, Sequence[float], str]],
    x_centers: Sequence[float],
    bar_width: float,
    xtick_positions: Sequence[float],
    xtick_labels: Sequence[str],
    xlim: tuple[float, float],
    show_legend: bool = False,
) -> None:
    """render crisp vector statistical bar/histogram chart in typst."""
    c = TypstCanvas(
        width_pt=320.0,
        height_pt=200.0,
        xlim=xlim,
        ylim=(0.0, ylim_max),
        pad=(40.0, 14.0, 26.0, 34.0),
        font_size_pt=9.0,
    )
    # axes frame (left + bottom)
    c.line((xlim[0], 0.0), (xlim[1], 0.0), color=BLACK, lw=0.85, zorder=3)
    c.line((xlim[0], 0.0), (xlim[0], ylim_max), color=BLACK, lw=0.85, zorder=3)

    for yv in yticks:
        if yv > 0:
            c.line((xlim[0], yv), (xlim[1], yv), color="#cbd5e1", lw=0.55, ls="--", zorder=1)
        c.text(xlim[0], yv, f"${fmt_num_vn(yv)}$", ha="right", va="center", dx_pt=-5.0, size_pt=8.5, zorder=8)

    for xp, xlbl in zip(xtick_positions, xtick_labels):
        c.text(xp, 0.0, xlbl, ha="center", va="top", dy_pt=5.5, size_pt=8.5, zorder=8)

    n_series = len(series)
    sub_w = bar_width / n_series
    for si, (s_name, vals, s_col) in enumerate(series):
        offset = (-0.5 * bar_width + si * sub_w) if n_series > 1 else (-0.5 * bar_width)
        for xc, val in zip(x_centers, vals):
            c.rect(xc + offset, 0.0, sub_w, val, fill=s_col, fill_alpha=0.86, edge=INK, lw=0.7, zorder=4)
            c.text(xc + offset + sub_w * 0.5, val, f"{int(round(val))}", ha="center", va="bottom", dy_pt=-3.5, size_pt=8.5, bold=True, color=INK, zorder=8)

    c.text(0.5 * (xlim[0] + xlim[1]), ylim_max, title, ha="center", va="bottom", dy_pt=-6.0, size_pt=9.6, bold=True, color=NAVY)
    c.text(0.5 * (xlim[0] + xlim[1]), 0.0, xlabel, ha="center", va="top", dy_pt=19.0, size_pt=9.0, color=INK)
    c.text(xlim[0], ylim_max * 0.5, ylabel, ha="center", va="center", dx_pt=-26.0, size_pt=9.0, rotation_deg=90.0, color=INK)

    if show_legend and n_series > 1:
        lx = xlim[1] - (xlim[1] - xlim[0]) * 0.24
        ly = ylim_max * 0.92
        for si, (s_name, _, s_col) in enumerate(series):
            yy = ly - si * (ylim_max * 0.09)
            c.rect(lx, yy - ylim_max * 0.025, (xlim[1] - xlim[0]) * 0.04, ylim_max * 0.05, fill=s_col, fill_alpha=0.86, edge=INK, lw=0.6, zorder=7)
            c.text(lx + (xlim[1] - xlim[0]) * 0.055, yy, s_name, ha="left", va="center", size_pt=8.3, color=INK, zorder=8)

    c.render(out_png)


def make_parallelepiped_scene(
    dims: tuple[float, float, float] = (2.4, 3.2, 2.3),
    width_pt: float = 240.0,
    height_pt: float = 200.0,
) -> tuple[Scene3D, list[tuple[float, float, float]]]:
    """create standard textbook parallelepiped ABCD.A'B'C'D' with A at back-left."""
    s3 = Scene3D(width_pt=width_pt, height_pt=height_pt, mode="oblique", oblique_alpha=0.45, oblique_beta=0.34)
    verts = s3.add_box((0.0, 0.0, 0.0), dims)
    # map [D, A, B, C, D', A', B', C'] from add_box -> textbook A=(0,0,0), B=(dx,0,0), C=(dx,dy,0), D=(0,dy,0)
    A, B, C, D, Ap, Bp, Cp, Dp = verts
    lbls = [
        ("A", A, -8.0, 5.0),
        ("B", B, -9.0, 7.0),
        ("C", C, 8.0, 7.0),
        ("D", D, 8.0, 0.0),
        ("A'", Ap, -8.0, -7.0),
        ("B'", Bp, -9.0, -7.0),
        ("C'", Cp, 8.0, -7.0),
        ("D'", Dp, 8.0, -7.0),
    ]
    for name, pt, dx, dy in lbls:
        s3.add_label(pt, f"${name}$", dx_pt=dx, dy_pt=dy, size_pt=9.6, halo=False)
    return s3, verts
