"""compile vl12 markdown deliverables into vector-grade vietnamese pdfs via katex + headless edge/chrome."""

from __future__ import annotations

import base64
import html
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BROWSER_CANDIDATES = [
    pathlib.Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    pathlib.Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    pathlib.Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

CSS = """
@page { size: A4; margin: 14mm 15mm 15mm 15mm; }
body {
  font-family: "Times New Roman", "DejaVu Serif", Georgia, serif;
  font-size: 10.6pt;
  line-height: 1.46;
  color: #0f172a;
  max-width: 100%;
}
h1 {
  font-size: 14.8pt; text-align: center; color: #0f3d75;
  border-bottom: 1.6pt solid #0f3d75; padding-bottom: 4pt; margin: 2pt 0 7pt 0;
}
h2 {
  font-size: 12pt; color: #0f3d75; border-left: 3.5pt solid #1d4ed8;
  padding-left: 7pt; margin: 12pt 0 5pt 0; page-break-after: avoid;
}
h3 { font-size: 10.8pt; color: #1e3a8a; margin: 9pt 0 4pt 0; page-break-after: avoid; }
blockquote {
  background: #eff6ff; border-left: 3pt solid #1d4ed8; padding: 6pt 10pt;
  margin: 5pt 0 8pt 0; font-size: 9.6pt; color: #0f172a;
}
table {
  width: 100%; border-collapse: collapse; margin: 6pt 0 10pt 0;
  font-size: 9.5pt; page-break-inside: auto;
}
tr { page-break-inside: avoid; }
th, td {
  padding: 4.5pt 6pt; border: 0.7pt solid #475569; vertical-align: middle; text-align: center;
}
th { background: #e2e8f0; color: #0f172a; font-weight: bold; }
td:first-child { text-align: left; }
pre {
  background: #f1f5f9; border: 0.7pt solid #cbd5e1; border-radius: 3pt;
  padding: 7pt 9pt; font-family: Consolas, "Courier New", monospace;
  font-size: 8.6pt; line-height: 1.35; white-space: pre-wrap; page-break-inside: avoid;
}
code {
  background: #f1f5f9; padding: 1pt 3pt; border-radius: 2pt;
  font-family: Consolas, monospace; font-size: 9.2pt; color: #b91c1c;
}
figure {
  margin: 7pt 0 10pt 0; text-align: center; page-break-inside: avoid;
}
figure img {
  max-width: 92%; max-height: 105mm; height: auto;
  border: 0.6pt solid #cbd5e1; border-radius: 3pt; padding: 2pt; background: white;
}
figcaption { font-size: 8.8pt; color: #475569; margin-top: 3pt; font-style: italic; }
ul, ol { margin: 3pt 0 6pt 0; padding-left: 18pt; }
li { margin-bottom: 2pt; }
p { margin: 3.5pt 0 5.5pt 0; text-align: justify; }
.exam-footer { text-align: right; font-size: 9.2pt; font-weight: bold; color: #0f3d75; margin-top: 10pt; }
hr { border: 0; border-top: 0.8pt solid #94a3b8; margin: 8pt 0; }
"""


def img_to_data_uri(img_path: pathlib.Path) -> tuple[str, bool]:
    """prefer vector svg sidecar when available; fallback to raster png/jpg."""
    svg_path = img_path.with_suffix(".svg")
    if svg_path.exists():
        b64 = base64.b64encode(svg_path.read_bytes()).decode("ascii")
        return f"data:image/svg+xml;base64,{b64}", True
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    mime = "image/jpeg" if img_path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
    return f"data:{mime};base64,{b64}", False


def split_md_table_row(row: str) -> list[str]:
    inner = row.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|") and not inner.endswith(r"\|"):
        inner = inner[:-1]
    cells: list[str] = []
    buf: list[str] = []
    in_math = False
    in_code = False
    i = 0
    while i < len(inner):
        ch = inner[i]
        if ch == "\\" and i + 1 < len(inner) and inner[i + 1] == "|" and not in_code:
            buf.append("|")
            i += 2
            continue
        if ch == "`" and not in_math:
            in_code = not in_code
            buf.append(ch)
        elif ch == "$" and not in_code:
            in_math = not in_math
            buf.append(ch)
        elif ch == "|" and not in_math and not in_code:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def inline_md(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text)
    math_slots: list[str] = []
    code_slots: list[str] = []

    def save_math(m: re.Match[str]) -> str:
        math_slots.append(m.group(0))
        return f"@@MATH{len(math_slots) - 1}@@"

    def save_code(m: re.Match[str]) -> str:
        code_slots.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_slots) - 1}@@"

    text = re.sub(r"\$\$.*?\$\$", save_math, text, flags=re.S)
    text = re.sub(r"\$[^\$]+?\$", save_math, text)
    text = re.sub(r"`([^`]+)`", save_code, text)
    text = html.escape(text)
    text = text.replace("&lt;br&gt;", "<br/>")
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    for idx, chtml in enumerate(code_slots):
        text = text.replace(f"@@CODE{idx}@@", chtml)
    for idx, mhtml in enumerate(math_slots):
        text = text.replace(f"@@MATH{idx}@@", mhtml)
    return text


def md_to_html(md_path: pathlib.Path) -> tuple[str, int]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    in_code = False
    code_buf: list[str] = []
    in_ul = False
    in_ol = False
    in_table = False
    table_rows: list[str] = []
    svg_count = 0

    def flush_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table() -> None:
        nonlocal in_table, table_rows
        if not in_table:
            return
        if len(table_rows) >= 2:
            headers = split_md_table_row(table_rows[0])
            out.append("<table><thead><tr>" + "".join(f"<th>{inline_md(h)}</th>" for h in headers) + "</tr></thead><tbody>")
            for row in table_rows[2:]:
                cols = split_md_table_row(row)
                out.append("<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in cols) + "</tr>")
            out.append("</tbody></table>")
        in_table = False
        table_rows = []

    for line in lines:
        if line.strip().startswith("```"):
            flush_lists()
            flush_table()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append("<pre>" + "\n".join(code_buf) + "</pre>")
            continue
        if in_code:
            code_buf.append(html.escape(line))
            continue

        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            flush_lists()
            in_table = True
            table_rows.append(stripped)
            continue
        flush_table()

        if not stripped:
            flush_lists()
            continue

        img_m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if img_m:
            flush_lists()
            alt, rel = img_m.group(1), img_m.group(2)
            img_path = (md_path.parent / rel).resolve()
            uri, is_svg = img_to_data_uri(img_path)
            if is_svg:
                svg_count += 1
            out.append(f'<figure><img src="{uri}" alt="{html.escape(alt)}"/><figcaption>{html.escape(alt)}</figcaption></figure>')
            continue

        if stripped == "---":
            flush_lists()
            out.append("<hr/>")
            continue
        foot_m = re.match(r'^<div\s+(?:align="right"|class="exam-footer")>(?:<strong>)?(.*?)(?:</strong>)?</div>$', stripped)
        if foot_m:
            flush_lists()
            out.append(f'<div class="exam-footer">{inline_md(foot_m.group(1))}</div>')
            continue
        if stripped.startswith("### "):
            flush_lists()
            out.append(f"<h3>{inline_md(stripped[4:])}</h3>")
            continue
        if stripped.startswith("## "):
            flush_lists()
            out.append(f"<h2>{inline_md(stripped[3:])}</h2>")
            continue
        if stripped.startswith("# "):
            flush_lists()
            out.append(f"<h1>{inline_md(stripped[2:])}</h1>")
            continue
        if stripped.startswith("> "):
            flush_lists()
            out.append(f"<blockquote>{inline_md(stripped[2:])}</blockquote>")
            continue

        ul_m = re.match(r"^-\s+(.*)$", stripped)
        if ul_m:
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_md(ul_m.group(1))}</li>")
            continue

        ol_m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ol_m:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{inline_md(ol_m.group(1))}</li>")
            continue

        flush_lists()
        out.append(f"<p>{inline_md(stripped)}</p>")

    flush_lists()
    flush_table()
    body = "\n".join(out)
    html_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8"/>
<title>{html.escape(md_path.stem)}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}], throwOnError:false}});"></script>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>"""
    return html_doc, svg_count


def find_browser() -> pathlib.Path:
    for b in BROWSER_CANDIDATES:
        if b.exists():
            return b
    raise FileNotFoundError("no edge/chrome browser found for pdf print")


def build_pdf(md_path: pathlib.Path, pdf_path: pathlib.Path) -> None:
    browser = find_browser()
    html_str, svg_cnt = md_to_html(md_path)
    tmp_html = pdf_path.with_suffix(".tmp.html")
    tmp_html.write_text(html_str, encoding="utf-8")
    try:
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--virtual-time-budget=8000",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            tmp_html.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size < 5000:
            raise RuntimeError(f"pdf render failed: rc={res.returncode} stderr={res.stderr}")
    finally:
        if tmp_html.exists():
            tmp_html.unlink()
    print(f"PDF_OK: {pdf_path.name} ({pdf_path.stat().st_size // 1024} KB) | KATEX=ON | VECTOR_SVG={svg_cnt}")


def main() -> None:
    targets = [
        (ROOT / "deliverables/05_master_handbook/HANDBOOK_VL12_HK1_FULL.md",
         ROOT / "deliverables/05_master_handbook/HANDBOOK_VL12_HK1_FULL.pdf"),
        (ROOT / "deliverables/02_topic_drills/02_BO_CHUYEN_DE_LUYEN_SAU_CHUONG3.md",
         ROOT / "deliverables/02_topic_drills/02_BO_CHUYEN_DE_LUYEN_SAU_CHUONG3.pdf"),
        (ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_101.md",
         ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_101.pdf"),
        (ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_102.md",
         ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_102.pdf"),
        (ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_103.md",
         ROOT / "deliverables/03_mock_exams/batch_20261215/DE_THI_THU_VL12_MA_103.pdf"),
    ]
    for code in range(104, 111):
        targets.append((
            ROOT / f"deliverables/03_mock_exams/batch_20261216/DE_THI_THU_VL12_MA_{code}.md",
            ROOT / f"deliverables/03_mock_exams/batch_20261216/DE_THI_THU_VL12_MA_{code}.pdf",
        ))
    nbm_targets = [
        (ROOT / "deliverables/05_master_handbook/HANDBOOK_VL12_HK1_FULL.md",
         ROOT / "deliverables/05_master_handbook/HANDBOOK_VL12_HK1_FULL.pdf"),
        (ROOT / "deliverables/02_topic_drills/DE_TONG_QUAT_178_CAU_NGUYEN_BAN_MAI_CHUONG3.md",
         ROOT / "deliverables/02_topic_drills/DE_TONG_QUAT_178_CAU_NGUYEN_BAN_MAI_CHUONG3.pdf"),
        (ROOT / "deliverables/01_review_outlines/02_TONG_ON_178_CAU_GOC_NGUYEN_BAN_MAI_VA_CONG_THUC.md",
         ROOT / "deliverables/01_review_outlines/02_TONG_ON_178_CAU_GOC_NGUYEN_BAN_MAI_VA_CONG_THUC.pdf"),
        (ROOT / "deliverables/04_solutions_and_qa/03_DAP_AN_BIEN_THE_NGUYEN_BAN_MAI_201_205.md",
         ROOT / "deliverables/04_solutions_and_qa/03_DAP_AN_BIEN_THE_NGUYEN_BAN_MAI_201_205.pdf"),
    ]
    for code in range(201, 206):
        nbm_targets.append((
            ROOT / f"deliverables/03_mock_exams/batch_20261216_NBM/DE_THI_THU_NBM_MA_{code}.md",
            ROOT / f"deliverables/03_mock_exams/batch_20261216_NBM/DE_THI_THU_NBM_MA_{code}.pdf",
        ))
    targets.extend(nbm_targets[1:])
    if len(sys.argv) > 1 and sys.argv[1] == "batch2":
        targets = targets[5:12]
    elif len(sys.argv) > 1 and sys.argv[1] == "nbm":
        targets = nbm_targets
    for md_p, pdf_p in targets:
        build_pdf(md_p, pdf_p)


if __name__ == "__main__":
    main()
