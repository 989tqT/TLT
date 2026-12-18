"""compile t12 markdown deliverables into vector-grade pdf (katex + tkz-tab + svg) and docx."""

from __future__ import annotations

import base64
import hashlib
import html
import os
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SHARED_PARENT = Path(__file__).resolve().parents[3]
if str(SHARED_PARENT) not in sys.path:
    sys.path.insert(0, str(SHARED_PARENT))

from shared_render import parse_bbt_markdown_table, render_bbt_html_katex, render_bbt_typst  # noqa: E402

DELIV = ROOT / "deliverables"
SOL_DIR = DELIV / "04_solutions_and_qa"
HTML_TMP = SOL_DIR / "_html_build"
BBT_TMP = HTML_TMP / "_bbt_pngs"
HTML_TMP.mkdir(parents=True, exist_ok=True)
BBT_TMP.mkdir(parents=True, exist_ok=True)

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(CHROME):
    CHROME = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

DOCS = [
    (DELIV / "01_review_outlines/01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT.md", DELIV / "01_review_outlines/01_DE_CUONG_ON_TAP_TOAN12_HK1_KNTT"),
    (DELIV / "02_topic_drills/02_BO_CHUYEN_DE_TU_LUYEN_3_TANG.md", DELIV / "02_topic_drills/02_BO_CHUYEN_DE_TU_LUYEN_3_TANG"),
    (DELIV / "02_topic_drills/03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217.md", DELIV / "02_topic_drills/03_DE_ON_TAP_CHUYEN_SAU_QUANG_NINH_GIA_DINH_20261217"),
    (DELIV / "03_mock_exams/batch_20261215/03_DE_THI_THU_101.md", DELIV / "03_mock_exams/batch_20261215/03_DE_THI_THU_101"),
    (DELIV / "03_mock_exams/batch_20261215/04_DE_THI_THU_102.md", DELIV / "03_mock_exams/batch_20261215/04_DE_THI_THU_102"),
    (DELIV / "03_mock_exams/batch_20261215/05_DE_THI_THU_103.md", DELIV / "03_mock_exams/batch_20261215/05_DE_THI_THU_103"),
    (DELIV / "03_mock_exams/batch_20261216/06_DE_THI_THU_104.md", DELIV / "03_mock_exams/batch_20261216/06_DE_THI_THU_104"),
    (DELIV / "03_mock_exams/batch_20261216/07_DE_THI_THU_105.md", DELIV / "03_mock_exams/batch_20261216/07_DE_THI_THU_105"),
    (DELIV / "03_mock_exams/batch_20261216/08_DE_THI_THU_106.md", DELIV / "03_mock_exams/batch_20261216/08_DE_THI_THU_106"),
    (DELIV / "03_mock_exams/batch_20261216/09_DE_THI_THU_107.md", DELIV / "03_mock_exams/batch_20261216/09_DE_THI_THU_107"),
    (DELIV / "03_mock_exams/batch_20261216/10_DE_THI_THU_108.md", DELIV / "03_mock_exams/batch_20261216/10_DE_THI_THU_108"),
    (DELIV / "03_mock_exams/batch_20261216/11_DE_THI_THU_109.md", DELIV / "03_mock_exams/batch_20261216/11_DE_THI_THU_109"),
    (DELIV / "03_mock_exams/batch_20261216/12_DE_THI_THU_110.md", DELIV / "03_mock_exams/batch_20261216/12_DE_THI_THU_110"),
    (DELIV / "03_mock_exams/batch_20261217_QN/13_DE_THI_THU_111.md", DELIV / "03_mock_exams/batch_20261217_QN/13_DE_THI_THU_111"),
    (DELIV / "03_mock_exams/batch_20261217_QN/14_DE_THI_THU_112.md", DELIV / "03_mock_exams/batch_20261217_QN/14_DE_THI_THU_112"),
    (DELIV / "03_mock_exams/batch_20261217_QN/15_DE_THI_THU_113.md", DELIV / "03_mock_exams/batch_20261217_QN/15_DE_THI_THU_113"),
    (DELIV / "03_mock_exams/batch_20261217_QN/16_DE_CHUAN_GOC_QUANG_NINH_114.md", DELIV / "03_mock_exams/batch_20261217_QN/16_DE_CHUAN_GOC_QUANG_NINH_114"),
    (DELIV / "03_mock_exams/batch_20261218_HN/17_DE_CHUAN_GOC_HA_NOI_115.md", DELIV / "03_mock_exams/batch_20261218_HN/17_DE_CHUAN_GOC_HA_NOI_115"),
    (DELIV / "03_mock_exams/batch_20261218_HN/18_DE_THI_THU_116.md", DELIV / "03_mock_exams/batch_20261218_HN/18_DE_THI_THU_116"),
    (SOL_DIR / "01_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103.md", SOL_DIR / "06_DAP_AN_VA_LOI_GIAI_CHI_TIET_101_102_103"),
    (SOL_DIR / "02_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105.md", SOL_DIR / "07_DAP_AN_VA_LOI_GIAI_CHI_TIET_104_105"),
    (SOL_DIR / "03_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110.md", SOL_DIR / "08_DAP_AN_VA_LOI_GIAI_CHI_TIET_106_110"),
    (SOL_DIR / "04_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN.md", SOL_DIR / "09_DAP_AN_VA_LOI_GIAI_CHI_TIET_111_114_QN"),
    (SOL_DIR / "05_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN.md", SOL_DIR / "10_DAP_AN_VA_LOI_GIAI_CHI_TIET_115_116_HN"),
    (DELIV / "05_master_handbook/HANDBOOK_TOAN12_HK1_FULL.md", DELIV / "05_master_handbook/HANDBOOK_TOAN12_HK1_FULL"),
]

TKZ_BBT_CSS = """
.tkz-bbt {
  display: grid;
  width: 90%;
  max-width: 155mm;
  margin: 7pt auto 9pt auto;
  border: 0.85pt solid #0f172a;
  background: #ffffff;
  font-size: 10.2pt;
  page-break-inside: avoid;
}
.tkz-lbl, .tkz-cell {
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  background: #ffffff;
  padding: 2pt 4pt;
  box-sizing: border-box;
}
.tkz-lbl {
  border-right: 0.75pt solid #0f172a;
}
.tkz-r1 {
  min-height: 21pt;
  border-bottom: 0.75pt solid #0f172a;
}
.tkz-r2 {
  min-height: 21pt;
  border-bottom: 0.75pt solid #0f172a;
}
.tkz-r2.tkz-last {
  border-bottom: none;
}
.tkz-r3 {
  height: 54pt;
  padding: 0 3pt;
}
.tkz-last {
  border-bottom: none;
}
.tkz-arrow-cell {
  padding: 0;
}
.tkz-arrow {
  width: 100%;
  height: 100%;
  display: block;
}
.tkz-dbar-cell {
  padding: 0;
}
.tkz-dbar {
  width: 10pt;
  height: 100%;
  display: block;
}
.tkz-val-cell {
  justify-content: center;
}
.tkz-tier-top {
  position: absolute;
  top: 4pt;
}
.tkz-tier-bottom {
  position: absolute;
  bottom: 4pt;
}
.tkz-tier-mid {
  position: relative;
}
.tkz-lim-l {
  right: calc(50% + 5pt);
}
.tkz-lim-r {
  left: calc(50% + 5pt);
}
"""


def img_to_data_uri(md_path: Path, rel_img: str) -> str:
    """prefer vector svg sidecar when present; fallback to raster png."""
    img_path = (md_path.parent / rel_img).resolve()
    assert img_path.exists(), f"missing figure: {img_path}"
    svg_path = img_path.with_suffix(".svg")
    if svg_path.exists():
        b64 = base64.b64encode(svg_path.read_bytes()).decode("ascii")
        return f"data:image/svg+xml;base64,{b64}"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def split_md_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]
    cells = []
    cur = []
    in_math = False
    in_code = False
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n and s[i + 1] == "|" and not in_code:
            cur.append("|")
            i += 2
            continue
        if ch == "`" and not in_math:
            in_code = not in_code
            cur.append(ch)
            i += 1
            continue
        if ch == "$" and not in_code:
            in_math = not in_math
            cur.append(ch)
            i += 1
            continue
        if ch == "|" and not in_math and not in_code:
            cells.append("".join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def inline_md_to_html(text: str) -> str:
    math_tokens = []
    code_tokens = []

    def stash_math(m):
        idx = len(math_tokens)
        math_tokens.append(m.group(0))
        return f"@@MATH{idx}@@"

    def stash_code(m):
        idx = len(code_tokens)
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{idx}@@"

    text = re.sub(r"\$\$.*?\$\$", stash_math, text, flags=re.S)
    text = re.sub(r"\$[^\$]+?\$", stash_math, text)
    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^\*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^\*]+)\*", r"<em>\1</em>", text)
    for idx, tok in enumerate(code_tokens):
        text = text.replace(f"@@CODE{idx}@@", tok)
    for idx, tok in enumerate(math_tokens):
        text = text.replace(f"@@MATH{idx}@@", tok)
    return text


def md_to_html(md_path: Path) -> str:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    out = []
    i = 0
    in_ul = False

    def close_ul() -> None:
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            close_ul()
            i += 1
            continue
        if s == "---":
            close_ul()
            out.append("<hr/>")
            i += 1
            continue
        m_stamp = re.match(r'^<div align="right">(.*)</div>$', s)
        if m_stamp:
            close_ul()
            inner = re.sub(r"</?strong>", "", m_stamp.group(1)).strip()
            out.append(f'<div class="exam-stamp-wrap"><span class="exam-stamp">{html.escape(inner)}</span></div>')
            i += 1
            continue
        m_img = re.match(r"^!\[([^\]]*)\]\(([^\)]+)\)$", s)
        if m_img:
            close_ul()
            alt, rel = m_img.group(1), m_img.group(2)
            uri = img_to_data_uri(md_path, rel)
            out.append(f'<div class="fig"><img src="{uri}" alt="{html.escape(alt)}"/><div class="cap">{html.escape(alt)}</div></div>')
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip()):
            close_ul()
            headers = split_md_table_row(s)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_md_table_row(lines[i]))
                i += 1
            bbt = parse_bbt_markdown_table(headers, rows)
            if bbt is not None:
                out.append(render_bbt_html_katex(bbt))
            else:
                out.append("<table><thead><tr>" + "".join(f"<th>{inline_md_to_html(h)}</th>" for h in headers) + "</tr></thead><tbody>")
                for r in rows:
                    out.append("<tr>" + "".join(f"<td>{inline_md_to_html(c)}</td>" for c in r) + "</tr>")
                out.append("</tbody></table>")
            continue
        if s.startswith("> "):
            close_ul()
            bq_lines = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                bq_lines.append(inline_md_to_html(lines[i].strip()[2:]))
                i += 1
            out.append("<blockquote>" + "<br/>".join(bq_lines) + "</blockquote>")
            continue
        if s.startswith("$$"):
            close_ul()
            buf = [line]
            if not (len(s) > 2 and s.endswith("$$")):
                i += 1
                while i < len(lines):
                    buf.append(lines[i])
                    if lines[i].strip().endswith("$$"):
                        break
                    i += 1
            out.append('<div class="math-block">' + "\n".join(buf) + "</div>")
            i += 1
            continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m_h:
            close_ul()
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{inline_md_to_html(m_h.group(2))}</h{lvl}>")
            i += 1
            continue
        if s.startswith("- "):
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            item_txt = s[2:]
            if item_txt.startswith("[ ] "):
                item_txt = "☐ " + item_txt[4:]
            out.append(f"<li>{inline_md_to_html(item_txt)}</li>")
            i += 1
            continue
        close_ul()
        out.append(f"<p>{inline_md_to_html(s)}</p>")
        i += 1

    close_ul()
    body = "\n".join(out)
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8"/>
<title>{html.escape(md_path.stem)}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}], throwOnError:false}});"></script>
<style>
@page {{ size: A4; margin: 16mm 16mm 16mm 16mm; }}
body {{ font-family: 'Times New Roman', 'DejaVu Serif', serif; font-size: 11.2pt; line-height: 1.48; color: #0f172a; max-width: 100%; }}
h1 {{ font-size: 14.5pt; text-align: center; color: #0f3d75; margin: 0 0 4pt 0; letter-spacing: 0.3px; }}
h2 {{ font-size: 12.2pt; color: #0f3d75; border-bottom: 1.2pt solid #0f3d75; padding-bottom: 2pt; margin: 12pt 0 6pt 0; page-break-after: avoid; }}
h3 {{ font-size: 11.2pt; color: #1e3a8a; margin: 9pt 0 4pt 0; page-break-after: avoid; }}
p {{ margin: 4pt 0; text-align: justify; }}
ul {{ margin: 3pt 0 6pt 18pt; padding: 0; }}
li {{ margin: 2pt 0; }}
hr {{ border: none; border-top: 0.8pt solid #94a3b8; margin: 8pt 0; }}
table {{ border-collapse: collapse; width: 100%; margin: 6pt 0 8pt 0; font-size: 10.2pt; page-break-inside: avoid; }}
th, td {{ border: 0.7pt solid #475569; padding: 4pt 6pt; text-align: center; }}
th {{ background-color: #e2e8f0; font-weight: bold; color: #0f172a; }}
td:first-child {{ text-align: left; }}
{TKZ_BBT_CSS}
.fig {{ text-align: center; margin: 7pt 0 9pt 0; page-break-inside: avoid; }}
.fig img {{ max-width: 78%; max-height: 76mm; height: auto; }}
.cap {{ font-size: 9.2pt; font-style: italic; color: #475569; margin-top: 2pt; }}
.math-block {{ text-align: center; margin: 6pt 0; }}
blockquote {{ margin: 6pt 0 8pt 0; padding: 6pt 10pt; background: #eff6ff; border-left: 3pt solid #0f3d75; color: #0f172a; font-size: 10.6pt; }}
.exam-stamp-wrap {{ text-align: right; margin-top: 10pt; page-break-inside: avoid; }}
.exam-stamp {{ display: inline-block; border: 1pt solid #0f3d75; background: #f8fafc; color: #0f3d75; font-weight: bold; font-size: 9.8pt; padding: 3pt 9pt; border-radius: 3pt; letter-spacing: 0.4px; }}
code {{ font-family: 'Consolas', monospace; background: #f1f5f9; padding: 1pt 3pt; border-radius: 2pt; font-size: 10pt; }}
</style>
</head>
<body>
{body}
</body>
</html>"""


def clean_latex_for_docx(text: str) -> str:
    s = text.replace("$$", "").replace("$", "")
    for _ in range(4):
        s = re.sub(r"\\d?frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", s)
        s = re.sub(r"\\sqrt\{([^{}]+)\}", r"√(\1)", s)
        s = re.sub(r"\\overrightarrow\{([^{}]+)\}", r"vec(\1)", s)
        s = re.sub(r"\\vec\{([^{}]+)\}", r"vec(\1)", s)
        s = re.sub(r"\\widehat\{([^{}]+)\}", r"∠\1", s)
        s = re.sub(r"\\overline\{([^{}]+)\}", r"\1̄", s)
        s = re.sub(r"\\bar\{([^{}]+)\}", r"\1̄", s)
        s = re.sub(r"\\text\{([^{}]+)\}", r"\1", s)
    repl = [
        (r"\lim\limits_", "lim_"), (r"\sum\limits_", "Σ_"), (r"\max\limits_", "max_"),
        (r"\min\limits_", "min_"), (r"\lim", "lim"), (r"\sum", "Σ"),
        (r"\infty", "∞"), (r"\neq", "≠"), (r"\le", "≤"), (r"\ge", "≥"),
        (r"\approx", "≈"), (r"\pm", "±"), (r"\times", "×"), (r"\cdot", "·"),
        (r"\Leftrightarrow", "⇔"), (r"\Rightarrow", "⇒"), (r"\rightarrow", "→"), (r"\to", "→"),
        (r"\nearrow", "↗"), (r"\searrow", "↘"), (r"\Vert", "||"), (r"\in", "∈"), (r"\notin", "∉"),
        (r"\cup", "∪"), (r"\perp", "⊥"), (r"\forall", "∀"), (r"\Delta", "Δ"),
        (r"\alpha", "α"), (r"\beta", "β"), (r"\gamma", "γ"), (r"\pi", "π"), (r"\sigma", "σ"),
        (r"\triangle", "△"), (r"\circ", "°"), (r"\mathbb{R}", "ℝ"), (r"\mathbb{N}", "ℕ"),
        (r"\left|", "|"), (r"\right|", "|"), (r"\left\lvert", "|"), (r"\right\rvert", "|"),
        (r"\lvert", "|"), (r"\rvert", "|"), (r"\left(", "("), (r"\right)", ")"),
        (r"\left[", "["), (r"\right]", "]"), (r"\big[", "["), (r"\big]", "]"),
        (r"\lfloor", "⌊"), (r"\rfloor", "⌋"), (r"\lceil", "⌈"), (r"\rceil", "⌉"),
        (r"\dots", "…"), (r"\quad", "  "), (r"\qquad", "   "), (r"\,", " "), (r"\ ", " "),
        ("{,}", ","), ("^\\circ", "°"), ("^2", "²"), ("^3", "³"),
    ]
    for old, new in repl:
        s = s.replace(old, new)
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    return s


def add_formatted_runs(p, text: str) -> None:
    parts = re.split(r"(\*\*[^\*]+\*\*)", text)
    for part in parts:
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**")
        txt = part[2:-2] if is_bold else part
        txt = txt.replace("`", "")
        txt = re.sub(r"\*([^\*]+)\*", r"\1", txt)
        run = p.add_run(clean_latex_for_docx(txt))
        run.bold = is_bold
        run.font.name = "Times New Roman"
        run.font.size = Pt(11.5)


def set_cell_shading(cell, fill_hex: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def _bbt_png_for_docx(headers: list[str], rows: list[list[str]], spec) -> Path:
    sig = "|".join(headers) + "||" + "||".join("|".join(r) for r in rows)
    key = hashlib.sha1(sig.encode("utf-8")).hexdigest()[:12]
    out_png = BBT_TMP / f"bbt_{key}.png"
    if not out_png.exists():
        render_bbt_typst(spec, out_png, dpi=300, also_svg=False)
    return out_png


def md_to_docx(md_path: Path, out_docx: Path) -> None:
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.7)
    sec.bottom_margin = Inches(0.7)
    sec.left_margin = Inches(0.75)
    sec.right_margin = Inches(0.75)

    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s or s == "---":
            i += 1
            continue
        m_stamp = re.match(r'^<div align="right">(.*)</div>$', s)
        if m_stamp:
            inner = re.sub(r"</?strong>", "", m_stamp.group(1)).strip()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            run = p.add_run(inner)
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(10.5)
            run.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
            i += 1
            continue
        m_img = re.match(r"^!\[([^\]]*)\]\(([^\)]+)\)$", s)
        if m_img:
            alt, rel = m_img.group(1), m_img.group(2)
            img_path = (md_path.parent / rel).resolve()
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run()
            run.add_picture(str(img_path), width=Inches(4.7))
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rc = cap.add_run(alt)
            rc.italic = True
            rc.font.name = "Times New Roman"
            rc.font.size = Pt(9.5)
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip()):
            headers = split_md_table_row(s)
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_md_table_row(lines[i]))
                i += 1
            bbt = parse_bbt_markdown_table(headers, rows)
            if bbt is not None:
                bbt_png = _bbt_png_for_docx(headers, rows, bbt)
                with Image.open(bbt_png) as im:
                    w_px = im.size[0]
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run().add_picture(str(bbt_png), width=Inches(min(5.6, w_px / 300.0 * 1.15)))
            else:
                tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
                tbl.style = "Table Grid"
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                for ci, h in enumerate(headers):
                    cell = tbl.cell(0, ci)
                    set_cell_shading(cell, "E2E8F0")
                    p = cell.paragraphs[0]
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    add_formatted_runs(p, f"**{h}**")
                for ri, r in enumerate(rows, start=1):
                    for ci in range(min(len(r), len(headers))):
                        p = tbl.cell(ri, ci).paragraphs[0]
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
                        add_formatted_runs(p, r[ci])
            continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m_h:
            lvl = len(m_h.group(1))
            p = doc.add_paragraph()
            if lvl == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(clean_latex_for_docx(m_h.group(2).replace("**", "")))
            run.bold = True
            run.font.name = "Times New Roman"
            run.font.size = Pt(14 if lvl == 1 else (12.5 if lvl == 2 else 11.5))
            run.font.color.rgb = RGBColor(0x0F, 0x3D, 0x75)
            i += 1
            continue
        if s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            add_formatted_runs(p, s[2:])
            i += 1
            continue
        if s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_formatted_runs(p, s[2:])
            i += 1
            continue
        p = doc.add_paragraph()
        add_formatted_runs(p, s)
        i += 1

    doc.save(str(out_docx))


def compile_all() -> None:
    for md_path, out_base in DOCS:
        stem = out_base.name
        html_path = HTML_TMP / f"{stem}.html"
        pdf_path = Path(str(out_base) + ".pdf")
        html_path.write_text(md_to_html(md_path), encoding="utf-8")
        cmd = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--virtual-time-budget=8000",
            f"--print-to-pdf={pdf_path}",
            "--no-pdf-header-footer",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        assert res.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 10000, f"pdf failed: {stem} | {res.stderr}"

        docx_path = Path(str(out_base) + ".docx")
        md_to_docx(md_path, docx_path)
        assert docx_path.exists() and docx_path.stat().st_size > 5000, f"docx failed: {stem}"
        print(f"EXPORT PASS: {stem} | PDF={pdf_path.stat().st_size // 1024}KB | DOCX={docx_path.stat().st_size // 1024}KB")


if __name__ == "__main__":
    compile_all()
