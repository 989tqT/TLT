"""authentic vietnamese traditional tkz-tab variation table (bbt) parser & renderer."""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from pathlib import Path

from .typst_core import BLACK, compile_typst, latex_math_to_typst


@dataclass
class BbtSpec:
    x_label: str
    fprime_label: str
    fx_label: str | None
    x_cells: list[str]
    fprime_cells: list[str]
    fx_cells: list[str] | None
    fx_tiers: list[tuple[str, str | None]]  # per-column (tier_left, tier_right_if_split)
    discontinuity_cols: set[int]


def _strip_dollar(cell: str) -> str:
    s = cell.strip()
    if s.startswith("$") and s.endswith("$") and len(s) >= 2:
        return s[1:-1].strip()
    return s


def _is_double_bar(tok: str) -> bool:
    t = _strip_dollar(tok).replace(" ", "")
    return t in {r"\Vert", r"\parallel", r"\|\|", "||"}


def _split_discontinuity_value(raw: str) -> tuple[str, str] | None:
    s = _strip_dollar(raw)
    for sep in (r"\Vert", r"\parallel", r"\|\|", "||"):
        if sep in s:
            parts = s.split(sep, 1)
            l_part = parts[0].replace(r"\ ", " ").strip().rstrip("\\").strip()
            r_part = parts[1].replace(r"\ ", " ").strip().lstrip("\\").strip()
            return l_part, r_part
    return None


def parse_bbt_markdown_table(headers: list[str], rows: list[list[str]]) -> BbtSpec | None:
    """detect and parse a markdown table representing a variation table or sign table."""
    if len(headers) < 4 or len(rows) < 1 or len(rows) > 2:
        return None
    h0 = _strip_dollar(headers[0]).replace(" ", "").lower()
    r1_0 = _strip_dollar(rows[0][0]).replace(" ", "").lower()
    if h0 != "x":
        return None
    if not any(k in r1_0 for k in ("f'(x)", "y'", "g'(x)", "h'(x)")):
        return None

    ncols = len(headers)
    fprime_cells = [_strip_dollar(c) for c in rows[0][1 : ncols]]
    while len(fprime_cells) < ncols - 1:
        fprime_cells.append("")

    x_cells = [_strip_dollar(c) for c in headers[1:ncols]]
    disc_cols = {idx for idx, val in enumerate(fprime_cells) if _is_double_bar(val)}

    fx_label: str | None = None
    fx_cells: list[str] | None = None
    fx_tiers: list[tuple[str, str | None]] = []

    if len(rows) == 2:
        fx_label = _strip_dollar(rows[1][0])
        fx_cells = [_strip_dollar(c) for c in rows[1][1:ncols]]
        while len(fx_cells) < ncols - 1:
            fx_cells.append("")

        # infer vertical tier (top / bottom / mid) from adjacent ne/se arrows
        n_data = len(fx_cells)
        for idx in range(n_data):
            cell = fx_cells[idx]
            if cell in {r"\nearrow", r"\searrow"}:
                fx_tiers.append(("arrow", None))
                continue

            left_arrow = fx_cells[idx - 1] if idx > 0 else ""
            right_arrow = fx_cells[idx + 1] if idx + 1 < n_data else ""

            def _tier_from_incoming(arr: str) -> str:
                if arr == r"\nearrow":
                    return "top"
                if arr == r"\searrow":
                    return "bottom"
                return "mid"

            def _tier_from_outgoing(arr: str) -> str:
                if arr == r"\searrow":
                    return "top"
                if arr == r"\nearrow":
                    return "bottom"
                return "mid"

            if idx in disc_cols:
                t_left = _tier_from_incoming(left_arrow)
                t_right = _tier_from_outgoing(right_arrow)
                fx_tiers.append((t_left, t_right))
            else:
                t_in = _tier_from_incoming(left_arrow)
                t_out = _tier_from_outgoing(right_arrow)
                tier = t_in if t_in != "mid" else t_out
                fx_tiers.append((tier, None))

    return BbtSpec(
        x_label=_strip_dollar(headers[0]),
        fprime_label=_strip_dollar(rows[0][0]),
        fx_label=fx_label,
        x_cells=x_cells,
        fprime_cells=fprime_cells,
        fx_cells=fx_cells,
        fx_tiers=fx_tiers,
        discontinuity_cols=disc_cols,
    )


def render_bbt_html_katex(spec: BbtSpec) -> str:
    """render BbtSpec as authentic tkz-tab-styled html+katex+svg block for pdf & web."""
    n_data = len(spec.x_cells)
    col_widths = []
    for idx in range(n_data):
        is_arrow = (
            (spec.fx_cells is not None and spec.fx_cells[idx] in {r"\nearrow", r"\searrow"})
            or (not spec.x_cells[idx] and spec.fprime_cells[idx] in {"+", "-"})
        )
        if is_arrow:
            col_widths.append("minmax(48px, 1fr)")
        elif idx in spec.discontinuity_cols:
            col_widths.append("minmax(62px, auto)")
        else:
            col_widths.append("minmax(28px, auto)")

    grid_cols = "48px " + " ".join(col_widths)
    parts: list[str] = [f'<div class="tkz-bbt" style="grid-template-columns: {grid_cols};">']

    # row 1: x
    parts.append(f'<div class="tkz-lbl tkz-r1">${html.escape(spec.x_label)}$</div>')
    for idx, xval in enumerate(spec.x_cells):
        cls = "tkz-cell tkz-r1"
        content = f"${html.escape(xval)}$" if xval else ""
        parts.append(f'<div class="{cls}">{content}</div>')

    # row 2: f'(x)
    r2_cls = "tkz-lbl tkz-r2" if spec.fx_cells is not None else "tkz-lbl tkz-r2 tkz-last"
    parts.append(f'<div class="{r2_cls}">${html.escape(spec.fprime_label)}$</div>')
    for idx, fp in enumerate(spec.fprime_cells):
        cls = "tkz-cell tkz-r2" + (" tkz-last" if spec.fx_cells is None else "")
        if idx in spec.discontinuity_cols:
            inner = (
                '<svg class="tkz-dbar" viewBox="0 0 12 30" preserveAspectRatio="none" aria-hidden="true">'
                '<line x1="4.5" y1="0" x2="4.5" y2="30" stroke="#0f172a" stroke-width="1"/>'
                '<line x1="7.5" y1="0" x2="7.5" y2="30" stroke="#0f172a" stroke-width="1"/>'
                '</svg>'
            )
            parts.append(f'<div class="{cls} tkz-dbar-cell">{inner}</div>')
        else:
            content = f"${html.escape(fp)}$" if fp else ""
            parts.append(f'<div class="{cls}">{content}</div>')

    # row 3: f(x)
    if spec.fx_cells is not None and spec.fx_label is not None:
        parts.append(f'<div class="tkz-lbl tkz-r3 tkz-last">${html.escape(spec.fx_label)}$</div>')
        for idx, fv in enumerate(spec.fx_cells):
            if fv == r"\nearrow":
                svg = (
                    '<svg class="tkz-arrow" viewBox="0 0 100 68" preserveAspectRatio="none" aria-hidden="true">'
                    '<line x1="6" y1="56" x2="90" y2="14" stroke="#0f172a" stroke-width="1.25" vector-effect="non-scaling-stroke"/>'
                    '<polygon points="95,11.5 85.5,12.2 88.2,15.0 88.7,18.8" fill="#0f172a"/>'
                    '</svg>'
                )
                parts.append(f'<div class="tkz-cell tkz-r3 tkz-last tkz-arrow-cell">{svg}</div>')
            elif fv == r"\searrow":
                svg = (
                    '<svg class="tkz-arrow" viewBox="0 0 100 68" preserveAspectRatio="none" aria-hidden="true">'
                    '<line x1="6" y1="12" x2="90" y2="54" stroke="#0f172a" stroke-width="1.25" vector-effect="non-scaling-stroke"/>'
                    '<polygon points="95,56.5 88.7,49.2 88.2,53.0 85.5,55.8" fill="#0f172a"/>'
                    '</svg>'
                )
                parts.append(f'<div class="tkz-cell tkz-r3 tkz-last tkz-arrow-cell">{svg}</div>')
            elif idx in spec.discontinuity_cols:
                split = _split_discontinuity_value(fv)
                t_l, t_r = spec.fx_tiers[idx]
                l_txt = f"${html.escape(split[0])}$" if split else ""
                r_txt = f"${html.escape(split[1])}$" if split else ""
                dbar = (
                    '<svg class="tkz-dbar" viewBox="0 0 12 68" preserveAspectRatio="none" aria-hidden="true">'
                    '<line x1="4.5" y1="0" x2="4.5" y2="68" stroke="#0f172a" stroke-width="1"/>'
                    '<line x1="7.5" y1="0" x2="7.5" y2="68" stroke="#0f172a" stroke-width="1"/>'
                    '</svg>'
                )
                parts.append(
                    f'<div class="tkz-cell tkz-r3 tkz-last tkz-dbar-cell">'
                    f'{dbar}'
                    f'<span class="tkz-lim-l tkz-tier-{t_l}">{l_txt}</span>'
                    f'<span class="tkz-lim-r tkz-tier-{t_r or "mid"}">{r_txt}</span>'
                    f'</div>'
                )
            else:
                t_node = spec.fx_tiers[idx][0]
                content = f"${html.escape(fv)}$" if fv else ""
                parts.append(
                    f'<div class="tkz-cell tkz-r3 tkz-last tkz-val-cell">'
                    f'<span class="tkz-tier-{t_node}">{content}</span>'
                    f'</div>'
                )

    parts.append("</div>")
    return "\n".join(parts)


def render_bbt_typst(spec: BbtSpec, out_png: Path, dpi: int = 300, also_svg: bool = True) -> tuple[Path, Path | None]:
    """render BbtSpec as crisp tkz-tab-grade vector svg + 300-dpi png via typst."""
    n_data = len(spec.x_cells)
    lbl_w = 34.0
    col_ws: list[float] = []
    for idx in range(n_data):
        is_arrow = (
            (spec.fx_cells is not None and spec.fx_cells[idx] in {r"\nearrow", r"\searrow"})
            or (not spec.x_cells[idx] and spec.fprime_cells[idx] in {"+", "-"})
        )
        if is_arrow:
            col_ws.append(56.0)
        elif idx in spec.discontinuity_cols:
            col_ws.append(48.0)
        else:
            col_ws.append(24.0)

    total_w = lbl_w + sum(col_ws)
    r1_h = 22.0
    r2_h = 22.0
    r3_h = 56.0 if spec.fx_cells is not None else 0.0
    total_h = r1_h + r2_h + r3_h
    pad = 4.0
    pw = total_w + 2 * pad
    ph = total_h + 2 * pad

    col_centers: list[float] = []
    cx = pad + lbl_w
    for w in col_ws:
        col_centers.append(cx + w * 0.5)
        cx += w

    lines: list[str] = [
        f'#set page(width: {pw:.2f}pt, height: {ph:.2f}pt, margin: 0pt, fill: white)',
        '#set text(font: "New Computer Modern", size: 9.5pt, fill: black)',
    ]

    def place_math(x: float, y: float, expr: str, w: float = 64.0, h: float = 20.0, align_h: str = "center") -> None:
        if not expr:
            return
        t_expr = latex_math_to_typst(expr)
        lines.append(
            f'#place(top + left, dx: {x - w * 0.5:.2f}pt, dy: {y - h * 0.5:.2f}pt)'
            f'[#box(width: {w:.2f}pt, height: {h:.2f}pt)[#align({align_h} + horizon)[${t_expr}$]]]'
        )

    def hline(y: float, thick: float = 0.75) -> None:
        lines.append(
            f'#place(top + left)[#line(start: ({pad:.2f}pt, {y:.2f}pt), end: ({pad + total_w:.2f}pt, {y:.2f}pt), stroke: {thick:.2f}pt + black)]'
        )

    def vline(x: float, y0: float, y1: float, thick: float = 0.75) -> None:
        lines.append(
            f'#place(top + left)[#line(start: ({x:.2f}pt, {y0:.2f}pt), end: ({x:.2f}pt, {y1:.2f}pt), stroke: {thick:.2f}pt + black)]'
        )

    def stealth_arrow(x1: float, y1: float, x2: float, y2: float) -> None:
        dx, dy = x2 - x1, y2 - y1
        dist = (dx * dx + dy * dy) ** 0.5
        if dist < 1e-4:
            return
        ux, uy = dx / dist, dy / dist
        nx, ny = -uy, ux
        hl, hw, notch = 5.4, 1.9, 4.2
        sx2, sy2 = x2 - ux * notch, y2 - uy * notch
        lines.append(
            f'#place(top + left)[#line(start: ({x1:.2f}pt, {y1:.2f}pt), end: ({sx2:.2f}pt, {sy2:.2f}pt), stroke: 0.8pt + black)]'
        )
        p1 = (x2 - ux * hl + nx * hw, y2 - uy * hl + ny * hw)
        pn = (x2 - ux * notch, y2 - uy * notch)
        p2 = (x2 - ux * hl - nx * hw, y2 - uy * hl - ny * hw)
        lines.append(
            f'#place(top + left)[#polygon(fill: black, stroke: none, '
            f'({x2:.2f}pt, {y2:.2f}pt), ({p1[0]:.2f}pt, {p1[1]:.2f}pt), ({pn[0]:.2f}pt, {pn[1]:.2f}pt), ({p2[0]:.2f}pt, {p2[1]:.2f}pt))]'
        )

    # outer frame + internal row dividers + column 1 divider ONLY
    lines.append(
        f'#place(top + left, dx: {pad:.2f}pt, dy: {pad:.2f}pt)'
        f'[#rect(width: {total_w:.2f}pt, height: {total_h:.2f}pt, stroke: 0.8pt + black, fill: none)]'
    )
    vline(pad + lbl_w, pad, pad + total_h, 0.75)
    hline(pad + r1_h, 0.75)
    if spec.fx_cells is not None:
        hline(pad + r1_h + r2_h, 0.75)

    # row 1: x
    y1 = pad + r1_h * 0.5
    place_math(pad + lbl_w * 0.5, y1, spec.x_label)
    for idx, xv in enumerate(spec.x_cells):
        place_math(col_centers[idx], y1, xv)

    # row 2: f'(x)
    y2_top = pad + r1_h
    y2 = y2_top + r2_h * 0.5
    place_math(pad + lbl_w * 0.5, y2, spec.fprime_label)
    for idx, fp in enumerate(spec.fprime_cells):
        if idx in spec.discontinuity_cols:
            vline(col_centers[idx] - 1.3, y2_top, pad + total_h, 0.7)
            vline(col_centers[idx] + 1.3, y2_top, pad + total_h, 0.7)
        else:
            place_math(col_centers[idx], y2, fp)

    # row 3: f(x)
    if spec.fx_cells is not None and spec.fx_label is not None:
        y3_top = pad + r1_h + r2_h
        y_top = y3_top + 11.0
        y_bot = y3_top + r3_h - 11.0
        y_mid = y3_top + r3_h * 0.5
        place_math(pad + lbl_w * 0.5, y_mid, spec.fx_label)

        def _y_for_tier(t: str) -> float:
            return {"top": y_top, "bottom": y_bot}.get(t, y_mid)

        for idx, fv in enumerate(spec.fx_cells):
            if fv == r"\nearrow":
                x_s = col_centers[idx] - col_ws[idx] * 0.42
                x_e = col_centers[idx] + col_ws[idx] * 0.42
                stealth_arrow(x_s, y_bot - 2.0, x_e, y_top + 2.0)
            elif fv == r"\searrow":
                x_s = col_centers[idx] - col_ws[idx] * 0.42
                x_e = col_centers[idx] + col_ws[idx] * 0.42
                stealth_arrow(x_s, y_top + 2.0, x_e, y_bot - 2.0)
            elif idx in spec.discontinuity_cols:
                split = _split_discontinuity_value(fv)
                t_l, t_r = spec.fx_tiers[idx]
                if split:
                    place_math(col_centers[idx] - 12.0, _y_for_tier(t_l), split[0], w=26.0)
                    place_math(col_centers[idx] + 12.0, _y_for_tier(t_r or "mid"), split[1], w=26.0)
            else:
                place_math(col_centers[idx], _y_for_tier(spec.fx_tiers[idx][0]), fv, w=32.0)

    typ_src = "\n".join(lines) + "\n"
    return compile_typst(typ_src, out_png, dpi=dpi, also_svg=also_svg)
