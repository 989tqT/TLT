"""shared typst vector and true-3d helpers for vl12 physics diagrams and waveforms."""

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

C_B = "#1d4ed8"      # magnetic field B
C_I = "#dc2626"      # current I
C_F = "#059669"      # force F
C_V = "#d97706"      # velocity / wave v
C_E = "#7c3aed"      # electric field E / emf e
C_DARK = "#0f172a"   # wire / frame / axis
C_GRAY = "#64748b"   # guide
C_BG = "#f8fafc"     # panel fill
C_CU = "#b45309"     # copper rod / coil

VL12_ROOT = Path(__file__).resolve().parent.parent
VL12_FIG_DIR = VL12_ROOT / "deliverables" / "assets" / "figures"
VL12_NBM_DIR = VL12_FIG_DIR / "nbm_authentic"
VL12_PHOTO_DIR = VL12_NBM_DIR / "real_photos"
VL12_FIG_DIR.mkdir(parents=True, exist_ok=True)
VL12_NBM_DIR.mkdir(parents=True, exist_ok=True)


def make_clean_canvas(
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    width_pt: float = 250.0,
    height_pt: float = 185.0,
    bg: str = "white",
    pad: tuple[float, float, float, float] = (8.0, 8.0, 8.0, 8.0),
) -> TypstCanvas:
    return TypstCanvas(
        width_pt=width_pt,
        height_pt=height_pt,
        xlim=xlim,
        ylim=ylim,
        equal_aspect=True,
        pad=pad,
        font="New Computer Modern",
        font_size_pt=9.2,
        bg=bg,
    )


def draw_odot(c: TypstCanvas, x: float, y: float, r: float = 0.12, color: str = C_B, lw: float = 1.0, zorder: int = 4) -> None:
    c.ellipse_data(x, y, r, r, fill="white", edge=color, lw=lw, zorder=zorder)
    c.ellipse_data(x, y, r * 0.28, r * 0.28, fill=color, edge=color, lw=0.4, zorder=zorder + 1)


def draw_otimes(c: TypstCanvas, x: float, y: float, r: float = 0.12, color: str = C_B, lw: float = 1.0, zorder: int = 4) -> None:
    c.ellipse_data(x, y, r, r, fill="white", edge=color, lw=lw, zorder=zorder)
    d = r * 0.65
    c.line((x - d, y - d), (x + d, y + d), color=color, lw=lw, zorder=zorder + 1)
    c.line((x - d, y + d), (x + d, y - d), color=color, lw=lw, zorder=zorder + 1)


def draw_b_symbol(c: TypstCanvas, x: float, y: float, kind: str = "odot", r: float = 0.13, color: str = C_B, lw: float = 1.0) -> None:
    if kind == "odot":
        draw_odot(c, x, y, r=r, color=color, lw=lw)
    else:
        draw_otimes(c, x, y, r=r, color=color, lw=lw)


def draw_physics_plot(
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    xlabel: str,
    ylabel: str,
    xticks: Sequence[tuple[float, str]] | Sequence[float] | None = None,
    yticks: Sequence[tuple[float, str]] | Sequence[float] | None = None,
    width_pt: float = 285.0,
    height_pt: float = 185.0,
    zero_axis_x: bool = True,
    zero_axis_y: bool = False,
) -> TypstCanvas:
    """create clean print-grade physics graph canvas with optional origin-crossing axes."""
    c = TypstCanvas(
        width_pt=width_pt,
        height_pt=height_pt,
        xlim=xlim,
        ylim=ylim,
        equal_aspect=False,
        pad=(46.0, 14.0, 14.0, 30.0),
        font="New Computer Modern",
        font_size_pt=9.0,
    )
    x0, x1 = xlim
    y0, y1 = ylim
    # subtle grid at ticks
    if xticks:
        for item in xticks:
            xv = float(item[0] if isinstance(item, tuple) else item)
            c.line((xv, y0), (xv, y1), color="#e2e8f0", lw=0.55, ls="--", zorder=1)
    if yticks:
        for item in yticks:
            yv = float(item[0] if isinstance(item, tuple) else item)
            c.line((x0, yv), (x1, yv), color="#e2e8f0", lw=0.55, ls="--", zorder=1)

    # outer left & bottom frame + arrowheads
    c.arrow((x0, y0), (x1, y0), color=BLACK, lw=0.85, head_len_pt=5.2, head_hw_pt=1.8, zorder=3)
    c.arrow((x0, y0), (x0, y1), color=BLACK, lw=0.85, head_len_pt=5.2, head_hw_pt=1.8, zorder=3)
    if zero_axis_x and y0 < 0 < y1:
        c.line((x0, 0.0), (x1, 0.0), color=C_DARK, lw=0.85, zorder=2)
    if zero_axis_y and x0 < 0 < x1:
        c.line((0.0, y0), (0.0, y1), color=C_DARK, lw=0.85, zorder=2)

    if xticks:
        for item in xticks:
            xv, lbl = (float(item[0]), item[1]) if isinstance(item, tuple) else (float(item), f"${fmt_num_vn(float(item))}$")
            c.text(xv, y0, lbl, ha="center", va="top", dy_pt=4.0, size_pt=8.2, zorder=8)
    if yticks:
        for item in yticks:
            yv, lbl = (float(item[0]), item[1]) if isinstance(item, tuple) else (float(item), f"${fmt_num_vn(float(item))}$")
            c.text(x0, yv, lbl, ha="right", va="center", dx_pt=-4.5, size_pt=8.2, zorder=8)

    c.text(0.5 * (x0 + x1), y0, xlabel, ha="center", va="top", dy_pt=16.0, size_pt=8.8, bold=True, zorder=9)
    c.text(x0, 0.5 * (y0 + y1), ylabel, ha="center", va="center", dx_pt=-32.0, rotation_deg=90.0, size_pt=8.8, bold=True, zorder=9)
    return c


def draw_resistor_box(c: TypstCanvas, cx: float, cy: float, w: float, h: float, label: str = "R") -> None:
    c.rect(cx - w * 0.5, cy - h * 0.5, w, h, fill="white", edge=C_DARK, lw=1.15, zorder=5)
    c.text(cx, cy, label, ha="center", va="center", bold=True, size_pt=8.2, zorder=7)
