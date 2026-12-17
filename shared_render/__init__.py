"""shared typst vector and true-3d rendering engine for 12a1."""

from .typst_core import (
    TypstCanvas,
    compile_typst,
    compile_typst_pdf,
    find_typst,
    fit_smooth_extrema_curve,
    fmt_num_vn,
    latex_to_typst_text,
    render_panel_grid,
)
from .scene3d import Scene3D
from .bbt_engine import (
    BbtSpec,
    parse_bbt_markdown_table,
    render_bbt_html_katex,
    render_bbt_typst,
)

__all__ = [
    "TypstCanvas",
    "Scene3D",
    "BbtSpec",
    "compile_typst",
    "compile_typst_pdf",
    "find_typst",
    "fit_smooth_extrema_curve",
    "fmt_num_vn",
    "latex_to_typst_text",
    "render_panel_grid",
    "parse_bbt_markdown_table",
    "render_bbt_html_katex",
    "render_bbt_typst",
]
