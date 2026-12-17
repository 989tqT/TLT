"""core typst vector canvas, latex-to-typst math converter, and 2d exam graph helpers."""

from __future__ import annotations

import math
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np
from PIL import Image
from scipy.interpolate import CubicSpline, PchipInterpolator

_TYPST_BIN: str | None = None

# authentic monochrome/print exam ink + subtle pedagogical accents
INK = "#0f172a"
BLACK = "#000000"
NAVY = "#0f3d75"
BLUE = "#1d4ed8"
RED = "#dc2626"
TEAL = "#0f766e"
AMBER = "#b45309"
GRAY = "#64748b"
SLATE = "#475569"
LIGHT_GRAY = "#94a3b8"


def find_typst() -> str:
    """locate typst executable on PATH or winget package directory."""
    global _TYPST_BIN
    if _TYPST_BIN and Path(_TYPST_BIN).exists():
        return _TYPST_BIN
    found = shutil.which("typst")
    if found:
        _TYPST_BIN = found
        return found
    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates = [
        Path(local_app)
        / "Microsoft"
        / "WinGet"
        / "Packages"
        / "Typst.Typst_Microsoft.Winget.Source_8wekyb3d8bbwe"
        / "typst-x86_64-pc-windows-msvc"
        / "typst.exe",
        Path(local_app) / "Microsoft" / "WinGet" / "Links" / "typst.exe",
    ]
    for cand in candidates:
        if cand.exists():
            _TYPST_BIN = str(cand)
            return _TYPST_BIN
    winget_root = Path(local_app) / "Microsoft" / "WinGet" / "Packages"
    if winget_root.exists():
        for match in winget_root.rglob("typst.exe"):
            _TYPST_BIN = str(match)
            return _TYPST_BIN
    raise FileNotFoundError("typst.exe not found; install Typst.Typst via winget or PATH")


def fmt_num_vn(val: float, comma_decimal: bool = True) -> str:
    """format number in vietnamese textbook style using comma decimal separator."""
    if abs(val) < 1e-12:
        return "0"
    if float(val).is_integer():
        return str(int(round(val)))
    s = f"{val:g}"
    return s.replace(".", ",") if comma_decimal else s


def _parse_braced_arg(s: str, pos: int) -> tuple[str | None, int]:
    """extract content inside balanced {...} starting at pos."""
    while pos < len(s) and s[pos] == " ":
        pos += 1
    if pos >= len(s) or s[pos] != "{":
        return None, pos
    depth = 0
    start = pos + 1
    i = pos
    while i < len(s):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[start:i], i + 1
        i += 1
    return s[start:], len(s)


def _replace_cmd_1(s: str, cmd: str, fn) -> str:
    out = s
    for _ in range(16):
        idx = out.find(cmd)
        if idx == -1:
            break
        after = idx + len(cmd)
        if after < len(out) and out[after].isalpha():
            # avoid prefix match like \vec matching \overrightarrow
            break
        arg, end_pos = _parse_braced_arg(out, after)
        if arg is None:
            break
        out = out[:idx] + fn(arg) + out[end_pos:]
    return out


def _replace_cmd_2(s: str, cmd: str, fn) -> str:
    out = s
    for _ in range(16):
        idx = out.find(cmd)
        if idx == -1:
            break
        after = idx + len(cmd)
        if after < len(out) and out[after].isalpha():
            break
        a1, p2 = _parse_braced_arg(out, after)
        a2, p3 = _parse_braced_arg(out, p2)
        if a1 is None or a2 is None:
            break
        out = out[:idx] + fn(a1, a2) + out[p3:]
    return out


def _space_caps(expr: str) -> str:
    # space adjacent uppercase letters so typst treats AB or AA' as A B or A A'
    return re.sub(r"([A-Z])(?=[A-Z])", r"\1 ", expr.strip())


def latex_math_to_typst(expr: str) -> str:
    """convert a single latex math expression (without $) into valid typst math."""
    s = expr.strip()
    s = s.replace("{,}", ",")
    s = s.replace(r"\ ", " ").replace(r"\,", " ")
    if s.endswith("\\"):
        s = s[:-1].strip()
    s = _replace_cmd_2(s, r"\dfrac", lambda a, b: f" frac({a}, {b}) ")
    s = _replace_cmd_2(s, r"\frac", lambda a, b: f" frac({a}, {b}) ")
    s = _replace_cmd_1(s, r"\sqrt", lambda a: f" sqrt({a}) ")
    s = _replace_cmd_1(s, r"\overrightarrow", lambda a: f" arrow({_space_caps(a)}) ")
    s = _replace_cmd_1(s, r"\vec", lambda a: f" arrow({a}) ")
    s = _replace_cmd_1(s, r"\overline", lambda a: f" overline({a}) ")
    s = _replace_cmd_1(s, r"\bar", lambda a: f" overline({a}) ")
    s = _replace_cmd_1(s, r"\widehat", lambda a: f" hat({_space_caps(a)}) ")
    s = _replace_cmd_1(s, r"\text", lambda a: f' "{a}" ')
    s = _replace_cmd_1(s, r"\mathrm", lambda a: f' "{a}" ')
    s = _replace_cmd_1(s, r"\mathbf", lambda a: f' bold("{a}") ')
    s = _replace_cmd_1(s, r"\mathbb", lambda a: f" bb({a}) ")
    # preserve escaped literal braces \{ \} before converting grouping braces
    s = s.replace(r"\{", " @@LBRACE@@ ").replace(r"\}", " @@RBRACE@@ ")

    # longest commands first (prevent \le matching inside \left or \leq)
    repl = [
        (r"\Leftrightarrow", " <=> "),
        (r"\Rightarrow", " => "),
        (r"\rightarrow", " -> "),
        (r"\parallel", " parallel "),
        (r"\nearrow", " arrow.tr "),
        (r"\searrow", " arrow.br "),
        (r"\setminus", " without "),
        (r"\union", " union "),
        (r"\cup", " union "),
        (r"\cap", " sect "),
        (r"\approx", " approx "),
        (r"\otimes", " times.o "),
        (r"\equiv", " equiv "),
        (r"\notin", " in.not "),
        (r"\infty", " infinity "),
        (r"\times", " times "),
        (r"\right|", " | "),
        (r"\right)", " ) "),
        (r"\right]", " ] "),
        (r"\right.", " "),
        (r"\right", " "),
        (r"\left|", " | "),
        (r"\left(", " ( "),
        (r"\left[", " [ "),
        (r"\left.", " "),
        (r"\left", " "),
        (r"\cdot", " dot "),
        (r"\perp", " perp "),
        (r"\Vert", " || "),
        (r"\circ", " degree "),
        (r"\leq", " <= "),
        (r"\geq", " >= "),
        (r"\neq", " != "),
        (r"\le", " <= "),
        (r"\ge", " >= "),
        (r"\pm", " plus.minus "),
        (r"\odot", " dot.o "),
        (r"\in", " in "),
        (r"\to", " -> "),
        (r"\Phi", " Phi "),
        (r"\Delta", " Delta "),
        (r"\Omega", " Omega "),
        (r"\Sigma", " Sigma "),
        (r"\alpha", " alpha "),
        (r"\beta", " beta "),
        (r"\gamma", " gamma "),
        (r"\theta", " theta "),
        (r"\lambda", " lambda "),
        (r"\mu", " mu "),
        (r"\pi", " pi "),
        (r"\sigma", " sigma "),
        (r"\omega", " omega "),
        (r"\sin", " sin "),
        (r"\cos", " cos "),
        (r"\tan", " tan "),
        (r"\min", " min "),
        (r"\max", " max "),
    ]
    for old, new in repl:
        s = s.replace(old, new)

    # convert _{abc} and ^{abc} braces to typst parens _(abc) and ^(abc)
    s = re.sub(r"_\{([^{}]+)\}", r"_(\1)", s)
    s = re.sub(r"\^\{([^{}]+)\}", r"^(\1)", s)
    # clean leftover single-letter braces then restore escaped literal set braces
    s = s.replace("{", "(").replace("}", ")")
    s = s.replace("@@LBRACE@@", "{").replace("@@RBRACE@@", "}")
    # space adjacent uppercase letters outside quoted strings (AB -> A B, EFGH -> E F G H, Oxyz -> O x y z)
    parts_q = re.split(r'("[^"]*")', s)
    for qi in range(0, len(parts_q), 2):
        seg = parts_q[qi]
        for multi, spaced in [("Oxyz", "O x y z"), ("Oxy", "O x y"), ("Oxz", "O x z"), ("Oyz", "O y z")]:
            seg = re.sub(rf"\b{multi}\b", spaced, seg)
        seg = re.sub(r"([A-Z])(?=[A-Z])", r"\1 ", seg)
        parts_q[qi] = seg
    s = "".join(parts_q)
    # fix "^degree" -> "degree"
    s = s.replace("^degree", "degree")
    # ensure typst doesn't see multi-letter subscript words without quotes
    s = re.sub(r'_\("([^"]+)"\)', r'_("\1")', s)
    # strip outer spaces so typst renders $...$ inline instead of block display equation
    return re.sub(r" +", " ", s).strip()


def latex_to_typst_text(text: str) -> str:
    """convert mixed prose + $...$ latex math string into typst markup."""
    if not text:
        return ""
    out: list[str] = []
    pos = 0
    for m in re.finditer(r"\$([^\$]+)\$", text):
        if m.start() > pos:
            plain = text[pos : m.start()]
            plain = plain.replace("\\n", "\n")
            plain = _escape_typst_prose(plain)
            out.append(plain)
        math_typ = latex_math_to_typst(m.group(1))
        out.append(f"${math_typ}$")
        pos = m.end()
    if pos < len(text):
        tail = text[pos:].replace("\\n", "\n")
        out.append(_escape_typst_prose(tail))
    return "".join(out)


def _escape_typst_prose(s: str) -> str:
    s = s.replace("\\", "\\\\")
    s = s.replace("#", "\\#")
    s = s.replace("[", "\\[").replace("]", "\\]")
    s = s.replace("@", "\\@")
    s = s.replace("<", "\\<").replace(">", "\\>")
    s = s.replace("*", "\\*")
    s = s.replace("_", "\\_")
    s = s.replace("\n", " \\\n ")
    return s


def _typ_color(col: str) -> str:
    if col.startswith("#"):
        return f'rgb("{col}")'
    named = {
        "k": "black",
        "black": "black",
        "white": "white",
        "red": f'rgb("{RED}")',
        "blue": f'rgb("{BLUE}")',
        "navy": f'rgb("{NAVY}")',
        "teal": f'rgb("{TEAL}")',
        "gray": f'rgb("{GRAY}")',
        "none": "none",
    }
    return named.get(col.lower(), f'rgb("{col}")')


def _typ_stroke(color: str = BLACK, lw: float = 1.0, ls: str = "-", alpha: float = 1.0) -> str:
    col_expr = _typ_color(color)
    if alpha < 0.999:
        a_pct = int(round(alpha * 100))
        col_expr = f"{col_expr}.transparentize({100 - a_pct}%)"
    dash_part = ""
    if ls in ("--", "dashed"):
        dash_part = ', dash: (array: (3.6pt, 2.6pt))'
    elif ls in (":", "dotted"):
        dash_part = ', dash: (array: (1.2pt, 2.2pt))'
    elif ls in ("-.", "dashdot"):
        dash_part = ', dash: (array: (4.5pt, 2.0pt, 1.2pt, 2.0pt))'
    return f'(paint: {col_expr}, thickness: {lw:.2f}pt, cap: "round", join: "round"{dash_part})'


def compile_typst(
    typ_source: str,
    out_png: Path,
    dpi: int = 300,
    also_svg: bool = True,
    root_dir: Path | None = None,
) -> tuple[Path, Path | None]:
    """compile typst source to 300-dpi png (with pHYs dpi metadata) and optional svg."""
    exe = find_typst()
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    svg_path = out_png.with_suffix(".svg") if also_svg else None

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".typ",
        encoding="utf-8",
        dir=str(out_png.parent),
        delete=False,
    ) as tmp:
        tmp.write(typ_source)
        tmp_path = Path(tmp.name)

    try:
        base_cmd = [exe, "compile"]
        if root_dir is not None:
            base_cmd.extend(["--root", str(root_dir)])

        if svg_path is not None:
            res_svg = subprocess.run(
                [*base_cmd, str(tmp_path), str(svg_path)],
                capture_output=True,
                text=True,
                timeout=30,
            )
            if res_svg.returncode != 0:
                raise RuntimeError(f"typst svg compile failed for {out_png.name}:\n{res_svg.stderr}")

        res_png = subprocess.run(
            [*base_cmd, "--ppi", str(dpi), str(tmp_path), str(out_png)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if res_png.returncode != 0:
            raise RuntimeError(f"typst png compile failed for {out_png.name}:\n{res_png.stderr}")

        # stamp png dpi chunk so pillow/qa gates verify >= 300 dpi
        with Image.open(out_png) as im:
            im.load()
            im.save(out_png, dpi=(dpi, dpi))
    finally:
        if tmp_path.exists():
            tmp_path.unlink()

    return out_png, svg_path


def compile_typst_pdf(
    typ_source: str,
    out_pdf: Path,
    root_dir: Path | None = None,
) -> Path:
    """compile typst markup directly to a vector pdf document."""
    exe = find_typst()
    out_pdf = Path(out_pdf).resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".typ",
        encoding="utf-8",
        dir=str(out_pdf.parent),
        delete=False,
    ) as tmp:
        tmp.write(typ_source)
        tmp_path = Path(tmp.name)

    try:
        cmd = [exe, "compile"]
        if root_dir is not None:
            cmd.extend(["--root", str(Path(root_dir).resolve())])
        cmd.extend([str(tmp_path), str(out_pdf)])
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
        if res.returncode != 0:
            raise RuntimeError(f"typst pdf compile failed for {out_pdf.name}:\n{res.stderr}")
    finally:
        if tmp_path.exists():
            tmp_path.unlink()

    return out_pdf


def fit_smooth_extrema_curve(points: Sequence[tuple[float, float]]) -> tuple[np.ndarray, np.ndarray]:
    """build shape-preserving smooth c1 curve without overshoot so extrema stay exact."""
    pts = sorted(points, key=lambda p: p[0])
    xs = np.array([p[0] for p in pts], dtype=float)
    ys = np.array([p[1] for p in pts], dtype=float)
    cs = PchipInterpolator(xs, ys) if len(xs) >= 3 else CubicSpline(xs, ys)
    x_dense = np.linspace(xs[0], xs[-1], 400)
    return x_dense, cs(x_dense)


class TypstCanvas:
    """vector 2d drawing canvas backed by typst primitives."""

    def __init__(
        self,
        width_pt: float = 280.0,
        height_pt: float = 220.0,
        xlim: tuple[float, float] = (-5.0, 5.0),
        ylim: tuple[float, float] = (-5.0, 5.0),
        equal_aspect: bool = False,
        pad: tuple[float, float, float, float] = (14.0, 14.0, 14.0, 14.0),
        font: str = "New Computer Modern",
        font_size_pt: float = 9.5,
        bg: str = "white",
    ) -> None:
        self.width_pt = float(width_pt)
        self.height_pt = float(height_pt)
        self.xlim = (float(xlim[0]), float(xlim[1]))
        self.ylim = (float(ylim[0]), float(ylim[1]))
        self.equal_aspect = equal_aspect
        self.pad = pad  # left, right, top, bottom
        self.font = font
        self.font_size_pt = float(font_size_pt)
        self.bg = bg
        self._items: list[tuple[int, str]] = []
        self._compute_transform()

    def _compute_transform(self) -> None:
        pl, pr, pt, pb = self.pad
        dw = max(10.0, self.width_pt - pl - pr)
        dh = max(10.0, self.height_pt - pt - pb)
        span_x = max(1e-9, self.xlim[1] - self.xlim[0])
        span_y = max(1e-9, self.ylim[1] - self.ylim[0])
        if self.equal_aspect:
            s = min(dw / span_x, dh / span_y)
            self._sx = s
            self._sy = s
            self._ox = pl + (dw - span_x * s) * 0.5
            self._oy = pt + (dh - span_y * s) * 0.5
            self._draw_h = span_y * s
        else:
            self._sx = dw / span_x
            self._sy = dh / span_y
            self._ox = pl
            self._oy = pt
            self._draw_h = dh

    def set_limits(self, xlim: tuple[float, float], ylim: tuple[float, float]) -> None:
        self.xlim = (float(xlim[0]), float(xlim[1]))
        self.ylim = (float(ylim[0]), float(ylim[1]))
        self._compute_transform()

    def to_px(self, x: float, y: float) -> tuple[float, float]:
        px = self._ox + (float(x) - self.xlim[0]) * self._sx
        py = self._oy + (self.ylim[1] - float(y)) * self._sy
        return px, py

    def _emit(self, item: str, zorder: int = 1) -> None:
        self._items.append((zorder, item))

    def line(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: str = BLACK,
        lw: float = 0.9,
        ls: str = "-",
        alpha: float = 1.0,
        zorder: int = 2,
    ) -> None:
        x1, y1 = self.to_px(*p1)
        x2, y2 = self.to_px(*p2)
        st = _typ_stroke(color, lw, ls, alpha)
        self._emit(
            f"#place(top + left)[#line(start: ({x1:.2f}pt, {y1:.2f}pt), end: ({x2:.2f}pt, {y2:.2f}pt), stroke: {st})]",
            zorder,
        )

    def polyline(
        self,
        xs: Iterable[float],
        ys: Iterable[float],
        color: str = BLACK,
        lw: float = 1.35,
        ls: str = "-",
        alpha: float = 1.0,
        zorder: int = 3,
    ) -> None:
        pts = list(zip(xs, ys))
        if len(pts) < 2:
            return
        pxs = [self.to_px(x, y) for x, y in pts]
        cmds = [f"curve.move(({pxs[0][0]:.2f}pt, {pxs[0][1]:.2f}pt))"]
        cmds.extend(f"curve.line(({px:.2f}pt, {py:.2f}pt))" for px, py in pxs[1:])
        st = _typ_stroke(color, lw, ls, alpha)
        self._emit(f"#place(top + left)[#curve(stroke: {st}, {', '.join(cmds)})]", zorder)

    def polygon(
        self,
        points: Sequence[tuple[float, float]],
        fill: str | None = None,
        fill_alpha: float = 1.0,
        edge: str | None = BLACK,
        lw: float = 0.9,
        ls: str = "-",
        zorder: int = 1,
    ) -> None:
        if len(points) < 3:
            return
        pxs = [self.to_px(x, y) for x, y in points]
        pts_str = ", ".join(f"({x:.2f}pt, {y:.2f}pt)" for x, y in pxs)
        fill_str = "none"
        if fill:
            c = _typ_color(fill)
            fill_str = f"{c}.transparentize({int(round((1.0 - fill_alpha) * 100))}%)" if fill_alpha < 0.999 else c
        stroke_str = _typ_stroke(edge, lw, ls) if edge else "none"
        self._emit(f"#place(top + left)[#polygon(fill: {fill_str}, stroke: {stroke_str}, {pts_str})]", zorder)

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str | None = None,
        fill_alpha: float = 1.0,
        edge: str | None = BLACK,
        lw: float = 0.9,
        ls: str = "-",
        radius: float = 0.0,
        zorder: int = 1,
    ) -> None:
        x0, y0 = self.to_px(x, y + h)
        x1, y1 = self.to_px(x + w, y)
        rw = max(0.5, x1 - x0)
        rh = max(0.5, y1 - y0)
        fill_str = "none"
        if fill:
            c = _typ_color(fill)
            fill_str = f"{c}.transparentize({int(round((1.0 - fill_alpha) * 100))}%)" if fill_alpha < 0.999 else c
        stroke_str = _typ_stroke(edge, lw, ls) if edge else "none"
        rad_str = f", radius: {radius:.2f}pt" if radius > 0 else ""
        self._emit(
            f"#place(top + left, dx: {x0:.2f}pt, dy: {y0:.2f}pt)"
            f"[#rect(width: {rw:.2f}pt, height: {rh:.2f}pt, fill: {fill_str}, stroke: {stroke_str}{rad_str})]",
            zorder,
        )

    def circle_px(
        self,
        cx: float,
        cy: float,
        r_pt: float,
        fill: str | None = BLACK,
        edge: str | None = BLACK,
        lw: float = 0.8,
        zorder: int = 6,
    ) -> None:
        px, py = self.to_px(cx, cy)
        fill_str = _typ_color(fill) if fill else "none"
        stroke_str = _typ_stroke(edge, lw) if edge else "none"
        self._emit(
            f"#place(top + left, dx: {px - r_pt:.2f}pt, dy: {py - r_pt:.2f}pt)"
            f"[#circle(radius: {r_pt:.2f}pt, fill: {fill_str}, stroke: {stroke_str})]",
            zorder,
        )

    def ellipse_data(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        fill: str | None = None,
        fill_alpha: float = 1.0,
        edge: str | None = BLACK,
        lw: float = 0.9,
        ls: str = "-",
        zorder: int = 2,
    ) -> None:
        th = np.linspace(0, 2 * math.pi, 160)
        xs = cx + rx * np.cos(th)
        ys = cy + ry * np.sin(th)
        if fill:
            self.polygon(list(zip(xs, ys)), fill=fill, fill_alpha=fill_alpha, edge=edge, lw=lw, ls=ls, zorder=zorder)
        elif edge:
            self.polyline(xs, ys, color=edge, lw=lw, ls=ls, zorder=zorder)

    def arc_data(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        theta1_deg: float,
        theta2_deg: float,
        color: str = BLACK,
        lw: float = 1.0,
        ls: str = "-",
        zorder: int = 3,
    ) -> None:
        th = np.linspace(math.radians(theta1_deg), math.radians(theta2_deg), 90)
        self.polyline(cx + rx * np.cos(th), cy + ry * np.sin(th), color=color, lw=lw, ls=ls, zorder=zorder)

    def arrow(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        color: str = BLACK,
        lw: float = 1.1,
        ls: str = "-",
        head_len_pt: float = 6.2,
        head_hw_pt: float = 2.2,
        double_head: bool = False,
        zorder: int = 4,
    ) -> None:
        x1, y1 = self.to_px(*p1)
        x2, y2 = self.to_px(*p2)
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy)
        if dist < 1e-4:
            return
        ux, uy = dx / dist, dy / dist
        nx, ny = -uy, ux
        notch = head_len_pt * 0.78

        sx1, sy1 = (x1 + ux * notch, y1 + uy * notch) if double_head else (x1, y1)
        sx2, sy2 = x2 - ux * notch, y2 - uy * notch
        st = _typ_stroke(color, lw, ls)
        if math.hypot(sx2 - sx1, sy2 - sy1) > 0.5:
            self._emit(
                f"#place(top + left)[#line(start: ({sx1:.2f}pt, {sy1:.2f}pt), end: ({sx2:.2f}pt, {sy2:.2f}pt), stroke: {st})]",
                zorder,
            )

        def _head(tx: float, ty: float, dirx: float, diry: float) -> str:
            px_l = tx - dirx * head_len_pt + nx * head_hw_pt
            py_l = ty - diry * head_len_pt + ny * head_hw_pt
            px_n = tx - dirx * notch
            py_n = ty - diry * notch
            px_r = tx - dirx * head_len_pt - nx * head_hw_pt
            py_r = ty - diry * head_len_pt - ny * head_hw_pt
            col = _typ_color(color)
            return (
                f"#place(top + left)[#polygon(fill: {col}, stroke: none, "
                f"({tx:.2f}pt, {ty:.2f}pt), ({px_l:.2f}pt, {py_l:.2f}pt), "
                f"({px_n:.2f}pt, {py_n:.2f}pt), ({px_r:.2f}pt, {py_r:.2f}pt))]"
            )

        self._emit(_head(x2, y2, ux, uy), zorder)
        if double_head:
            self._emit(_head(x1, y1, -ux, -uy), zorder)

    def dot(self, x: float, y: float, r_pt: float = 2.0, color: str = BLACK, hollow: bool = False, zorder: int = 6) -> None:
        fill = "white" if hollow else color
        self.circle_px(x, y, r_pt=r_pt, fill=fill, edge=color, lw=0.9, zorder=zorder)

    def text(
        self,
        x: float,
        y: float,
        content: str,
        ha: str = "center",
        va: str = "center",
        size_pt: float | None = None,
        color: str = BLACK,
        bold: bool = False,
        italic: bool = False,
        halo: bool = False,
        dx_pt: float = 0.0,
        dy_pt: float = 0.0,
        rotation_deg: float = 0.0,
        zorder: int = 8,
    ) -> None:
        px, py = self.to_px(x, y)
        px += dx_pt
        py += dy_pt
        fs = size_pt if size_pt is not None else self.font_size_pt
        typ_body = latex_to_typst_text(content)
        if bold:
            typ_body = f"#strong[{typ_body}]"
        if italic:
            typ_body = f"#emph[{typ_body}]"

        col_expr = _typ_color(color)
        inner = f'#text(size: {fs:.2f}pt, fill: {col_expr})[{typ_body}]'
        if halo:
            inner = f'#box(fill: rgb(255, 255, 255, 228), inset: (x: 1.4pt, y: 0.8pt), radius: 1.5pt)[{inner}]'
        if abs(rotation_deg) > 0.1:
            inner = f'#rotate({-rotation_deg:.1f}deg)[{inner}]'

        bw = max(240.0, self.width_pt * 0.96)
        bh = 56.0
        h_map = {"left": ("left", px), "center": ("center", px - bw * 0.5), "right": ("right", px - bw)}
        v_map = {"top": ("top", py), "center": ("horizon", py - bh * 0.5), "bottom": ("bottom", py - bh)}
        h_align, bx = h_map.get(ha, ("center", px - bw * 0.5))
        v_align, by = v_map.get(va, ("horizon", py - bh * 0.5))
        self._emit(
            f"#place(top + left, dx: {bx:.2f}pt, dy: {by:.2f}pt)"
            f"[#box(width: {bw:.1f}pt, height: {bh:.1f}pt)[#align({h_align} + {v_align})[{inner}]]]",
            zorder,
        )

    def image_box(
        self,
        img_rel_path: str,
        x: float,
        y: float,
        w: float,
        h: float,
        zorder: int = 1,
    ) -> None:
        x0, y0 = self.to_px(x, y + h)
        x1, y1 = self.to_px(x + w, y)
        rw = max(4.0, x1 - x0)
        rh = max(4.0, y1 - y0)
        safe_p = img_rel_path.replace("\\", "/")
        self._emit(
            f'#place(top + left, dx: {x0:.2f}pt, dy: {y0:.2f}pt)'
            f'[#image("{safe_p}", width: {rw:.2f}pt, height: {rh:.2f}pt, fit: "contain")]',
            zorder,
        )

    def right_angle_2d(
        self,
        vertex: tuple[float, float],
        p1: tuple[float, float],
        p2: tuple[float, float],
        size_pt: float = 6.5,
        color: str = BLACK,
        lw: float = 0.75,
    ) -> None:
        vx, vy = self.to_px(*vertex)
        ax, ay = self.to_px(*p1)
        bx, by = self.to_px(*p2)
        u1x, u1y = ax - vx, ay - vy
        u2x, u2y = bx - vx, by - vy
        d1, d2 = math.hypot(u1x, u1y), math.hypot(u2x, u2y)
        if d1 < 1e-4 or d2 < 1e-4:
            return
        u1x, u1y = (u1x / d1) * size_pt, (u1y / d1) * size_pt
        u2x, u2y = (u2x / d2) * size_pt, (u2y / d2) * size_pt
        q1 = (vx + u1x, vy + u1y)
        q2 = (vx + u1x + u2x, vy + u1y + u2y)
        q3 = (vx + u2x, vy + u2y)
        st = _typ_stroke(color, lw)
        self._emit(
            f"#place(top + left)[#curve(stroke: {st}, "
            f"curve.move(({q1[0]:.2f}pt, {q1[1]:.2f}pt)), "
            f"curve.line(({q2[0]:.2f}pt, {q2[1]:.2f}pt)), "
            f"curve.line(({q3[0]:.2f}pt, {q3[1]:.2f}pt)))]",
            zorder=4,
        )

    def setup_exam_axes(
        self,
        xticks: Sequence[float | tuple[float, str]] | None = None,
        yticks: Sequence[float | tuple[float, str]] | None = None,
        x_label: str = "$x$",
        y_label: str = "$y$",
        origin_label: str = "$O$",
        origin_ha: str = "right",
        origin_va: str = "top",
        comma_decimal: bool = True,
        axis_lw: float = 0.9,
        tick_len_pt: float = 2.6,
    ) -> None:
        """draw traditional vietnamese exam cartesian axes crossing at origin."""
        x0, x1 = self.xlim
        y0, y1 = self.ylim
        self.arrow((x0, 0.0), (x1, 0.0), color=BLACK, lw=axis_lw, head_len_pt=5.6, head_hw_pt=2.0, zorder=3)
        self.arrow((0.0, y0), (0.0, y1), color=BLACK, lw=axis_lw, head_len_pt=5.6, head_hw_pt=2.0, zorder=3)

        self.text(x1, 0.0, x_label, ha="right", va="top", dx_pt=-2.0, dy_pt=4.0, size_pt=10.0, zorder=9)
        self.text(0.0, y1, y_label, ha="left", va="top", dx_pt=4.5, dy_pt=1.0, size_pt=10.0, zorder=9)
        if origin_label:
            odx = -3.5 if origin_ha == "right" else 3.5
            ody = 3.5 if origin_va == "top" else -3.5
            self.text(0.0, 0.0, origin_label, ha=origin_ha, va=origin_va, dx_pt=odx, dy_pt=ody, size_pt=9.5, halo=True, zorder=9)

        if xticks:
            for item in xticks:
                if isinstance(item, tuple):
                    xv, lbl = item
                else:
                    xv = float(item)
                    if abs(xv) < 1e-12:
                        continue
                    lbl = f"${fmt_num_vn(xv, comma_decimal)}$"
                px, py = self.to_px(xv, 0.0)
                st = _typ_stroke(BLACK, 0.75)
                self._emit(
                    f"#place(top + left)[#line(start: ({px:.2f}pt, {py - tick_len_pt:.2f}pt), end: ({px:.2f}pt, {py + tick_len_pt:.2f}pt), stroke: {st})]",
                    zorder=4,
                )
                self.text(xv, 0.0, lbl, ha="center", va="top", dy_pt=4.5, size_pt=9.0, halo=True, zorder=9)

        if yticks:
            for item in yticks:
                if isinstance(item, tuple):
                    yv, lbl = item
                else:
                    yv = float(item)
                    if abs(yv) < 1e-12:
                        continue
                    lbl = f"${fmt_num_vn(yv, comma_decimal)}$"
                px, py = self.to_px(0.0, yv)
                st = _typ_stroke(BLACK, 0.75)
                self._emit(
                    f"#place(top + left)[#line(start: ({px - tick_len_pt:.2f}pt, {py:.2f}pt), end: ({px + tick_len_pt:.2f}pt, {py:.2f}pt), stroke: {st})]",
                    zorder=4,
                )
                self.text(0.0, yv, lbl, ha="right", va="center", dx_pt=-4.5, size_pt=9.0, halo=True, zorder=9)

    def dashed_proj(
        self,
        px: float,
        py: float,
        color: str = SLATE,
        dot_color: str = BLACK,
        draw_dot: bool = True,
        hollow: bool = False,
    ) -> None:
        if abs(py) > 1e-9:
            self.line((px, 0.0), (px, py), color=color, lw=0.72, ls="--", zorder=2)
        if abs(px) > 1e-9:
            self.line((0.0, py), (px, py), color=color, lw=0.72, ls="--", zorder=2)
        if draw_dot:
            self.dot(px, py, r_pt=1.8, color=dot_color, hollow=hollow, zorder=6)

    def plot_function(
        self,
        fn,
        x_range: tuple[float, float],
        ylim_clip: tuple[float, float] | None = None,
        n_samples: int = 400,
        color: str = BLACK,
        lw: float = 1.35,
        ls: str = "-",
        zorder: int = 5,
    ) -> None:
        """sample continuous function and clip cleanly without vertical jumps."""
        xs = np.linspace(x_range[0], x_range[1], n_samples)
        ys = np.array([fn(float(x)) for x in xs], dtype=float)
        y0, y1 = ylim_clip if ylim_clip else self.ylim
        seg_x: list[float] = []
        seg_y: list[float] = []
        for x, y in zip(xs, ys):
            if np.isfinite(y) and y0 <= y <= y1:
                seg_x.append(float(x))
                seg_y.append(float(y))
            else:
                if len(seg_x) >= 2:
                    self.polyline(seg_x, seg_y, color=color, lw=lw, ls=ls, zorder=zorder)
                seg_x, seg_y = [], []
        if len(seg_x) >= 2:
            self.polyline(seg_x, seg_y, color=color, lw=lw, ls=ls, zorder=zorder)

    def fill_between(
        self,
        xs: Sequence[float],
        y_lower: Sequence[float],
        y_upper: Sequence[float],
        fill: str = BLUE,
        alpha: float = 0.25,
        zorder: int = 1,
    ) -> None:
        pts = list(zip(xs, y_upper)) + list(reversed(list(zip(xs, y_lower))))
        self.polygon(pts, fill=fill, fill_alpha=alpha, edge=None, zorder=zorder)

    def to_box_markup(self, title: str | None = None, title_size_pt: float = 10.0, title_color: str = NAVY) -> str:
        """return typst #box[...] markup so this canvas can be embedded in a multi-panel grid."""
        sorted_items = [item for _, item in sorted(self._items, key=lambda it: it[0])]
        body = "\n  ".join(sorted_items)
        box = (
            f'#box(width: {self.width_pt:.2f}pt, height: {self.height_pt:.2f}pt, clip: true, fill: {_typ_color(self.bg)})[\n'
            f'  {body}\n'
            f']'
        )
        if title:
            t_typ = latex_to_typst_text(title)
            return (
                f'#stack(dir: ttb, spacing: 4pt, '
                f'[#align(center)[#text(size: {title_size_pt:.2f}pt, weight: "bold", fill: {_typ_color(title_color)})[{t_typ}]]], '
                f'[{box}])'
            )
        return box

    def to_typst(self) -> str:
        return (
            f'#set page(width: {self.width_pt:.2f}pt, height: {self.height_pt:.2f}pt, margin: 0pt, fill: {_typ_color(self.bg)})\n'
            f'#set text(font: "{self.font}", size: {self.font_size_pt:.2f}pt, fill: {_typ_color(BLACK)})\n'
            f'#set math.equation(numbering: none)\n'
            f'{self.to_box_markup()}\n'
        )

    def render(self, out_png: Path, dpi: int = 300, also_svg: bool = True, root_dir: Path | None = None) -> tuple[Path, Path | None]:
        return compile_typst(self.to_typst(), out_png, dpi=dpi, also_svg=also_svg, root_dir=root_dir)


def render_panel_grid(
    panels: Sequence[tuple[TypstCanvas, str | None]],
    out_png: Path,
    cols: int = 2,
    suptitle: str | None = None,
    suptitle_color: str = INK,
    suptitle_size_pt: float | None = None,
    col_gutter_pt: float = 12.0,
    row_gutter_pt: float = 12.0,
    pad_pt: float = 8.0,
    font: str = "New Computer Modern",
    dpi: int = 300,
    also_svg: bool = True,
    root_dir: Path | None = None,
) -> tuple[Path, Path | None]:
    """compose multiple TypstCanvas objects into a grid and compile to svg + 300-dpi png."""
    cells = [f"[{c.to_box_markup(title=ttl)}]" for c, ttl in panels]
    grid_args = ", ".join(cells)
    col_spec = ", ".join(["auto"] * cols)
    body = f'#grid(columns: ({col_spec}), column-gutter: {col_gutter_pt:.1f}pt, row-gutter: {row_gutter_pt:.1f}pt, {grid_args})'
    if suptitle:
        st_typ = latex_to_typst_text(suptitle)
        est_w = cols * max((c.width_pt for c, _ in panels), default=300.0) + max(0, cols - 1) * col_gutter_pt
        st_sz = suptitle_size_pt if suptitle_size_pt is not None else (10.0 if len(suptitle) > 62 else 11.2)
        body = (
            f'#stack(dir: ttb, spacing: 8pt, '
            f'[#box(width: {max(est_w, 300.0):.1f}pt)[#align(center)[#text(size: {st_sz:.1f}pt, weight: "bold", fill: {_typ_color(suptitle_color)})[{st_typ}]]]], '
            f'[{body}])'
        )
    typ_src = (
        f'#set page(width: auto, height: auto, margin: {pad_pt:.1f}pt, fill: white)\n'
        f'#set text(font: "{font}", size: 9.5pt, fill: black)\n'
        f'#set math.equation(numbering: none)\n'
        f'{body}\n'
    )
    return compile_typst(typ_src, out_png, dpi=dpi, also_svg=also_svg, root_dir=root_dir)
