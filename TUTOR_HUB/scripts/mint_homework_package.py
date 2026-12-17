"""mint sealed solo homework packages with typst printable pdf, shared_render figures, and aes-256-gcm vault."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
TUTOR_HUB_DIR = Path(__file__).resolve().parent.parent
BATCHES_DIR = TUTOR_HUB_DIR / "02_homework_batches"

if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))
if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from shared_render import (  # noqa: E402
    compile_typst_pdf,
    latex_to_typst_text,
    parse_bbt_markdown_table,
    render_bbt_typst,
)
from crypto_vault import save_sealed_package, seal_answer_key  # noqa: E402


def _default_scoring(subject: str, n_p1: int, n_p2: int, n_p3: int) -> dict[str, Any]:
    # compute proportional points summing to 10.0 for custom solo sets or standard moe weights
    if subject == "T12" and n_p1 == 12 and n_p2 == 4 and n_p3 == 6:
        return {
            "part1_count": 12,
            "part1_points_each": 0.25,
            "part2_count": 4,
            "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
            "part3_count": 6,
            "part3_points_each": 0.5,
        }
    if subject == "VL12" and n_p1 == 18 and n_p2 == 4 and n_p3 == 6:
        return {
            "part1_count": 18,
            "part1_points_each": 0.25,
            "part2_count": 4,
            "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
            "part3_count": 6,
            "part3_points_each": 0.25,
        }

    # balanced 10-point distribution for custom targeted solo homework sets
    p2_max = float(n_p2) * 1.0
    rem = max(0.0, 10.0 - p2_max)
    weight_units = n_p1 + 2 * n_p3
    if weight_units > 0:
        unit = rem / weight_units
        p1_each = round(unit, 4)
        p3_each = round(2 * unit, 4)
    else:
        p1_each = 0.0
        p3_each = 0.0
    return {
        "part1_count": n_p1,
        "part1_points_each": p1_each,
        "part2_count": n_p2,
        "part2_progressive": {"0": 0.0, "1": 0.1, "2": 0.25, "3": 0.5, "4": 1.0},
        "part3_count": n_p3,
        "part3_points_each": p3_each,
    }


def _build_exam_markdown(spec: dict[str, Any]) -> str:
    """emit answer-free exam_source.md compatible with TEST parser and pdf renderer."""
    hw_id = spec["hw_id"]
    subject_name = "TOÁN 12" if spec["subject"] == "T12" else "VẬT LÍ 12"
    t_lim = int(spec.get("time_limit_minutes", 0))
    time_line = (
        "Không giới hạn thời gian (Chế độ rèn tư duy sâu — đồng hồ đếm xuôi)"
        if t_lim <= 0
        else f"{t_lim} phút (không kể thời gian phát đề)"
    )

    lines: list[str] = [
        f"# {spec['title']}",
        "",
        f"**Mã gói bài tập:** `{hw_id}` | **Môn:** {subject_name} | **Chế độ:** {spec.get('mode', 'luyện tập')}",
        f"**Thời gian làm bài:** {time_line}",
        "",
    ]
    if spec.get("preamble"):
        lines.extend([spec["preamble"].strip(), ""])

    part1 = spec.get("part1", [])
    if part1:
        lines.append("## PHẦN I. CÂU TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN")
        lines.append("")
        for idx, q in enumerate(part1, start=1):
            lines.append(f"**Câu {idx}.** {q['stem'].strip()}")
            for img in q.get("images", []):
                lines.append(f"![{img.get('alt', f'Hình Câu {idx}')}](figures/{img['filename']})")
            for opt in q["options"]:
                lines.append(f"- **{opt['label']}.** {opt['text']}")
            lines.append("")

    part2 = spec.get("part2", [])
    if part2:
        lines.append("## PHẦN II. CÂU TRẮC NGHIỆM ĐÚNG SAI")
        lines.append("")
        for idx, q in enumerate(part2, start=1):
            lines.append(f"**Câu {idx}.** {q['stem'].strip()}")
            for img in q.get("images", []):
                lines.append(f"![{img.get('alt', f'Hình Phần II Câu {idx}')}](figures/{img['filename']})")
            for sub in q["subitems"]:
                lines.append(f"- **{sub['label']})** {sub['text']}")
            lines.append("")

    part3 = spec.get("part3", [])
    if part3:
        lines.append("## PHẦN III. CÂU TRẮC NGHIỆM TRẢ LỜI NGẮN")
        lines.append("")
        for idx, q in enumerate(part3, start=1):
            lines.append(f"**Câu {idx}.** {q['stem'].strip()}")
            for img in q.get("images", []):
                lines.append(f"![{img.get('alt', f'Hình Phần III Câu {idx}')}](figures/{img['filename']})")
            lines.append("")

    lines.append("---")
    lines.append(f"*TUTOR_HUB 12A1 — `{hw_id}`*")
    return "\n".join(lines).strip() + "\n"


def _stem_to_typst_blocks(stem: str, pkg_dir: Path, bbt_counter: list[int]) -> str:
    """convert markdown stem (including optional bbt pipe tables) to typst blocks."""
    lines = stem.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        ln = lines[i].strip()
        if ln.startswith("|") and i + 1 < len(lines) and "---" in lines[i + 1]:
            tbl_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            parse_row = lambda r: [c.strip() for c in r.strip("|").split("|")]
            hdr = parse_row(tbl_lines[0])
            body = [parse_row(r) for r in tbl_lines[2:]]
            bbt = parse_bbt_markdown_table(hdr, body)
            if bbt is not None:
                bbt_counter[0] += 1
                fig_dir = pkg_dir / "figures"
                fig_dir.mkdir(parents=True, exist_ok=True)
                bbt_png = fig_dir / f"_bbt_auto_{bbt_counter[0]}.png"
                _, bbt_svg = render_bbt_typst(bbt, bbt_png, dpi=300, also_svg=True)
                rel = f"figures/{(bbt_svg or bbt_png).name}"
                out.append(f'#align(center)[#image("{rel}", width: 88%)]')
            else:
                cols = len(hdr)
                cells = [f"[#strong[{latex_to_typst_text(h)}]]" for h in hdr]
                for row in body:
                    cells.extend(f"[{latex_to_typst_text(c)}]" for c in row[:cols])
                out.append(
                    f'#align(center)[#table(columns: {cols}, align: center + horizon, stroke: 0.5pt + rgb("#334155"), inset: 5pt, {", ".join(cells)})]'
                )
            continue

        if not ln:
            i += 1
            continue
        out.append(latex_to_typst_text(ln))
        i += 1
    return "\n\n".join(out)


def _compile_homework_pdf(spec: dict[str, Any], pkg_dir: Path) -> Path:
    """compile exam_printable.pdf natively via typst (shared_render/typst_core.py)."""
    hw_id = spec["hw_id"]
    subject_name = "TOÁN HỌC — LỚP 12" if spec["subject"] == "T12" else "VẬT LÍ — LỚP 12"
    t_lim = int(spec.get("time_limit_minutes", 0))
    time_label = "Không giới hạn (Đếm xuôi)" if t_lim <= 0 else f"{t_lim} phút"
    bbt_counter = [0]

    body: list[str] = [
        '#set page(paper: "a4", margin: (x: 18mm, y: 18mm), footer: context [#align(center)[#text(size: 8.5pt, fill: rgb("#64748b"))[Trang #counter(page).display("1 / 1", both: true) — ' + hw_id + ']]])',
        '#set text(font: ("Times New Roman", "New Computer Modern"), size: 11pt, fill: rgb("#0f172a"), lang: "vi")',
        '#set par(leading: 0.65em, justify: false)',
        '#set math.equation(numbering: none)',
        "",
        '#box(width: 100%, stroke: 0.9pt + rgb("#1e3a8a"), radius: 3pt, inset: 9pt, fill: rgb("#f8fafc"))[',
        '  #grid(columns: (1fr, auto), gutter: 8pt,',
        f'    [#text(size: 10pt, weight: "bold", fill: rgb("#1e3a8a"))[HỆ THỐNG GIA SƯ TUTOR_HUB — 12A1]\\ #text(size: 12.5pt, weight: "bold")[{latex_to_typst_text(spec["title"])}]\\ #text(size: 9.8pt)[Môn: {subject_name} | Chế độ: {latex_to_typst_text(spec.get("mode", "luyện tập"))}]],',
        f'    [#align(right)[#box(stroke: 0.7pt + rgb("#1e3a8a"), inset: 5pt, fill: white)[#text(size: 9.5pt, weight: "bold")[MÃ GÓI: {hw_id}]\\ #text(size: 9pt)[Thời lượng: {time_label}]]]]',
        '  )',
        ']',
        '#v(6pt)',
        '#grid(columns: (1fr, 1fr), gutter: 10pt, [Họ và tên học sinh: #box(width: 45mm, stroke: (bottom: 0.5pt + black))[]], [Ngày làm bài: #box(width: 35mm, stroke: (bottom: 0.5pt + black))[]])',
        '#v(6pt)',
        '#line(length: 100%, stroke: 0.6pt + rgb("#94a3b8"))',
        '#v(4pt)',
    ]

    if spec.get("preamble"):
        body.append(f'#emph[{latex_to_typst_text(spec["preamble"])}]')
        body.append('#v(4pt)')

    def _emit_images(imgs: list[dict[str, Any]]) -> None:
        for img in imgs:
            fname = img["filename"]
            svg_cand = pkg_dir / "figures" / Path(fname).with_suffix(".svg").name
            use_name = svg_cand.name if svg_cand.exists() else Path(fname).name
            width_pct = img.get("pdf_width", "76%")
            body.append(f'#align(center)[#image("figures/{use_name}", width: {width_pct})]')
            if img.get("alt"):
                body.append(f'#align(center)[#text(size: 9pt, style: "italic", fill: rgb("#475569"))[{latex_to_typst_text(img["alt"])}]]')

    if spec.get("part1"):
        body.append('#text(size: 11.5pt, weight: "bold", fill: rgb("#1e3a8a"))[PHẦN I. CÂU TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN]')
        body.append('#v(3pt)')
        for idx, q in enumerate(spec["part1"], start=1):
            stem_typ = _stem_to_typst_blocks(q["stem"], pkg_dir, bbt_counter)
            body.append(f'#strong[Câu {idx}.] {stem_typ}')
            _emit_images(q.get("images", []))
            opts_cells = [f'[#strong[{o["label"]}.] {latex_to_typst_text(o["text"])}]' for o in q["options"]]
            body.append(f'#grid(columns: (1fr, 1fr), column-gutter: 12pt, row-gutter: 4pt, {", ".join(opts_cells)})')
            body.append('#v(5pt)')

    if spec.get("part2"):
        body.append('#v(4pt)')
        body.append('#text(size: 11.5pt, weight: "bold", fill: rgb("#1e3a8a"))[PHẦN II. CÂU TRẮC NGHIỆM ĐÚNG SAI]')
        body.append('#v(3pt)')
        for idx, q in enumerate(spec["part2"], start=1):
            stem_typ = _stem_to_typst_blocks(q["stem"], pkg_dir, bbt_counter)
            body.append(f'#strong[Câu {idx}.] {stem_typ}')
            _emit_images(q.get("images", []))
            for sub in q["subitems"]:
                body.append(f'#pad(left: 10pt)[#strong[{sub["label"]})] {latex_to_typst_text(sub["text"])}]')
            body.append('#v(5pt)')

    if spec.get("part3"):
        body.append('#v(4pt)')
        body.append('#text(size: 11.5pt, weight: "bold", fill: rgb("#1e3a8a"))[PHẦN III. CÂU TRẮC NGHIỆM TRẢ LỜI NGẮN]')
        body.append('#v(3pt)')
        for idx, q in enumerate(spec["part3"], start=1):
            stem_typ = _stem_to_typst_blocks(q["stem"], pkg_dir, bbt_counter)
            body.append(f'#strong[Câu {idx}.] {stem_typ}')
            _emit_images(q.get("images", []))
            body.append('#pad(left: 10pt)[#text(size: 9.5pt, fill: rgb("#475569"))[Đáp số (tối đa 4 ký tự): #box(width: 28mm, height: 14pt, stroke: 0.6pt + rgb("#334155"))[]]]')
            body.append('#v(5pt)')

    body.append('#v(8pt)')
    body.append('#align(center)[#text(size: 10pt, style: "italic")[--- HẾT ---]]')

    typ_src = "\n".join(body) + "\n"
    out_pdf = pkg_dir / "exam_printable.pdf"
    return compile_typst_pdf(typ_src, out_pdf, root_dir=pkg_dir)


def _build_answer_key(spec: dict[str, Any], scoring: dict[str, Any]) -> dict[str, Any]:
    """extract structured answer_key compatible with TEST/backend/grader.py."""
    key_p1: dict[str, Any] = {}
    for idx, q in enumerate(spec.get("part1", []), start=1):
        key_p1[str(idx)] = {
            "id": q.get("id", f"{spec['hw_id']}_P1_{idx}"),
            "answer": str(q["answer"]).strip().upper(),
            "accepted_answers": [str(a).strip().upper() for a in (q.get("accepted_answers") or [q["answer"]])],
            "topic": q["topic"],
            "level": q.get("level", "TH"),
            "explanation": q.get("explanation", ""),
        }

    key_p2: dict[str, Any] = {}
    for idx, q in enumerate(spec.get("part2", []), start=1):
        subs: dict[str, Any] = {}
        for sub in q["subitems"]:
            subs[sub["label"]] = {
                "answer": sub["answer"],
                "topic": sub.get("topic", q["topic"]),
                "level": sub.get("level", "TH"),
            }
        key_p2[str(idx)] = {
            "id": q.get("id", f"{spec['hw_id']}_P2_{idx}"),
            "topic": q["topic"],
            "subitems": subs,
            "explanation": q.get("explanation", ""),
        }

    key_p3: dict[str, Any] = {}
    for idx, q in enumerate(spec.get("part3", []), start=1):
        key_p3[str(idx)] = {
            "id": q.get("id", f"{spec['hw_id']}_P3_{idx}"),
            "answer": str(q["answer"]).strip(),
            "topic": q["topic"],
            "level": q.get("level", "VD"),
            "explanation": q.get("explanation", ""),
        }

    return {
        "exam_id": spec["hw_id"],
        "ma_de": spec.get("ma_de", "901"),
        "subject": spec["subject"],
        "scoring": scoring,
        "topics": spec.get("topics", {}),
        "part1": key_p1,
        "part2": key_p2,
        "part3": key_p3,
    }


def _strip_public_spec(spec: dict[str, Any], scoring: dict[str, Any], expires_at: str | None) -> dict[str, Any]:
    """produce sanitized homework_spec.json with zero plaintext answers or explanations."""
    pub_p1 = [
        {
            "id": q.get("id", f"{spec['hw_id']}_P1_{i}"),
            "number": i,
            "stem": q["stem"],
            "images": q.get("images", []),
            "options": q["options"],
            "topic": q["topic"],
            "level": q.get("level", "TH"),
        }
        for i, q in enumerate(spec.get("part1", []), start=1)
    ]
    pub_p2 = [
        {
            "id": q.get("id", f"{spec['hw_id']}_P2_{i}"),
            "number": i,
            "stem": q["stem"],
            "images": q.get("images", []),
            "subitems": [
                {"label": s["label"], "text": s["text"], "topic": s.get("topic", q["topic"]), "level": s.get("level", "TH")}
                for s in q["subitems"]
            ],
            "topic": q["topic"],
        }
        for i, q in enumerate(spec.get("part2", []), start=1)
    ]
    pub_p3 = [
        {
            "id": q.get("id", f"{spec['hw_id']}_P3_{i}"),
            "number": i,
            "stem": q["stem"],
            "images": q.get("images", []),
            "topic": q["topic"],
            "level": q.get("level", "VD"),
        }
        for i, q in enumerate(spec.get("part3", []), start=1)
    ]

    return {
        "hw_id": spec["hw_id"],
        "subject": spec["subject"],
        "title": spec["title"],
        "mode": spec.get("mode", "luyện tập"),
        "ma_de": spec.get("ma_de", "901"),
        "is_solo": True,
        "time_limit_minutes": int(spec.get("time_limit_minutes", 0)),
        "preamble": spec.get("preamble", ""),
        "scoring": scoring,
        "topics": spec.get("topics", {}),
        "verification": spec.get("verification", {}),
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "expires_at": expires_at,
        "part1": pub_p1,
        "part2": pub_p2,
        "part3": pub_p3,
    }


def mint_homework_package(
    spec: dict[str, Any],
    *,
    batches_dir: Path | None = None,
    batch_date: str | None = None,
    expires_hours: float | None = 168.0,
    expires_at_override: str | None = None,
    access_code: str | None = None,
    compile_pdf: bool = True,
) -> dict[str, Any]:
    """mint full homework directory, compile typst pdf, seal answer key, return package info + one-time access_code."""
    hw_id = str(spec["hw_id"]).strip()
    date_slug = batch_date or datetime.now().strftime("%Y%m%d")
    root = (batches_dir or BATCHES_DIR).resolve()
    pkg_dir = root / date_slug / hw_id
    (pkg_dir / "figures").mkdir(parents=True, exist_ok=True)

    scoring = spec.get("scoring") or _default_scoring(
        spec["subject"],
        len(spec.get("part1", [])),
        len(spec.get("part2", [])),
        len(spec.get("part3", [])),
    )

    if expires_at_override is not None:
        expires_at = expires_at_override
    elif expires_hours is not None and expires_hours > 0:
        expires_at = (datetime.now(timezone.utc) + timedelta(hours=expires_hours)).isoformat(timespec="seconds")
    else:
        expires_at = None

    # write answer-free markdown and sanitized spec
    md_text = _build_exam_markdown(spec)
    md_path = pkg_dir / "exam_source.md"
    md_path.write_text(md_text, encoding="utf-8")

    public_spec = _strip_public_spec(spec, scoring, expires_at)
    spec_path = pkg_dir / "homework_spec.json"
    spec_path.write_text(json.dumps(public_spec, ensure_ascii=False, indent=2), encoding="utf-8")

    pdf_path: Path | None = None
    if compile_pdf:
        pdf_path = _compile_homework_pdf(spec, pkg_dir)

    answer_key = _build_answer_key(spec, scoring)
    code, ciphertext, manifest = seal_answer_key(
        hw_id=hw_id,
        subject=spec["subject"],
        title=spec["title"],
        mode=spec.get("mode", "luyện tập"),
        time_limit_minutes=int(spec.get("time_limit_minutes", 0)),
        answer_key=answer_key,
        expires_at=expires_at,
        access_code=access_code,
        extra_meta={"batch_date": date_slug, "is_solo": True},
    )
    enc_path, man_path = save_sealed_package(pkg_dir, ciphertext=ciphertext, manifest=manifest)

    return {
        "hw_id": hw_id,
        "pkg_dir": str(pkg_dir),
        "access_code": code,
        "access_code_sha256": manifest["access_code_sha256"],
        "exam_md": str(md_path),
        "exam_pdf": str(pdf_path) if pdf_path else None,
        "sealed_enc": str(enc_path),
        "manifest": str(man_path),
        "expires_at": expires_at,
        "time_limit_minutes": int(spec.get("time_limit_minutes", 0)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Mint a sealed TUTOR_HUB homework package.")
    parser.add_argument("--spec", required=True, help="Path to full input JSON specification with verified answers.")
    parser.add_argument("--expires-hours", type=float, default=168.0, help="Expiration window in hours (0 = no expiry).")
    parser.add_argument("--no-pdf", action="store_true", help="Skip Typst PDF compilation.")
    args = parser.parse_args()

    spec_data = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    res = mint_homework_package(
        spec_data,
        expires_hours=args.expires_hours if args.expires_hours > 0 else None,
        compile_pdf=not args.no_pdf,
    )
    print(f"MINT_HOMEWORK_OK: {json.dumps(res, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
