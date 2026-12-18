from __future__ import annotations

import json
import random
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = BASE_DIR / "config" / "exam_sources.json"

# default t12 matrix slot -> topic + level mapping from 00_matrix_spec
T12_PART1_SLOTS: dict[int, tuple[str, str]] = {
    1: ("C1.1", "NB"),
    2: ("C1.1", "NB"),
    3: ("C1.2", "NB"),
    4: ("C1.3", "NB"),
    5: ("C1.4", "NB"),
    6: ("C2.1", "NB"),
    7: ("C2.2", "NB"),
    8: ("C3.1", "NB"),
    9: ("C3.1", "NB"),
    10: ("C3.2", "NB"),
    11: ("C1.1", "TH"),
    12: ("C2.3", "TH"),
}

T12_PART2_SLOTS: dict[int, tuple[str, list[str]]] = {
    1: ("C1.1", ["NB", "NB", "TH", "TH"]),
    2: ("C1.4", ["NB", "NB", "TH", "VD"]),
    3: ("C2.2", ["NB", "NB", "TH", "VD"]),
    4: ("C3.1", ["NB", "NB", "TH", "TH"]),
}

T12_PART3_SLOTS: dict[int, tuple[str, str]] = {
    1: ("C1.3", "TH"),
    2: ("C1.4", "VD"),
    3: ("C1.4", "VDC"),
    4: ("C2.2", "TH"),
    5: ("C2.3", "VDC"),
    6: ("C3.1", "TH"),
}


@dataclass
class SubjectSource:
    code: str
    name: str
    full_title: str
    root_dir: Path
    matrix_spec: Path
    mock_exams_dir: Path
    solutions_dir: Path
    topic_drills_dir: Path
    review_outlines_dir: Path
    figures_dir: Path
    duration_minutes: int
    scoring: dict[str, Any]
    topics: dict[str, str]
    comprehensive_cfg: dict[str, Any] | None = None
    matrix_excerpt: str = ""
    extra_resources: dict[str, list[str]] = field(default_factory=dict)


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    path = config_path or CONFIG_PATH
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def resolve_subject_sources(config_path: Path | None = None) -> dict[str, SubjectSource]:
    cfg_path = config_path or CONFIG_PATH
    cfg = load_config(cfg_path)
    base = cfg_path.parent.parent
    result: dict[str, SubjectSource] = {}
    for code, entry in cfg["subjects"].items():
        root_dir = (base / entry["root_dir"]).resolve()
        matrix_spec = (base / entry["matrix_spec"]).resolve()
        mock_exams_dir = (base / entry["mock_exams_dir"]).resolve()
        solutions_dir = (base / entry["solutions_dir"]).resolve()
        topic_drills_dir = (base / entry["topic_drills_dir"]).resolve()
        review_outlines_dir = (base / entry["review_outlines_dir"]).resolve()
        figures_dir = (base / entry["figures_dir"]).resolve()

        comp_cfg = None
        if entry.get("comprehensive_exam"):
            raw_c = entry["comprehensive_exam"]
            comp_cfg = {
                **raw_c,
                "md_path": (base / raw_c["md_path"]).resolve(),
                "pdf_path": (base / raw_c["pdf_path"]).resolve(),
                "key_md_path": (base / raw_c["key_md_path"]).resolve(),
                "key_json_path": (base / raw_c["key_json_path"]).resolve(),
            }

        excerpt = ""
        if matrix_spec.exists():
            excerpt = "\n".join(matrix_spec.read_text(encoding="utf-8").splitlines()[:25])

        drills = [p.name for p in sorted(topic_drills_dir.glob("*.md"))] if topic_drills_dir.exists() else []
        outlines = [p.name for p in sorted(review_outlines_dir.glob("*.md"))] if review_outlines_dir.exists() else []

        result[code] = SubjectSource(
            code=code,
            name=entry["name"],
            full_title=entry["full_title"],
            root_dir=root_dir,
            matrix_spec=matrix_spec,
            mock_exams_dir=mock_exams_dir,
            solutions_dir=solutions_dir,
            topic_drills_dir=topic_drills_dir,
            review_outlines_dir=review_outlines_dir,
            figures_dir=figures_dir,
            duration_minutes=int(entry["duration_minutes"]),
            scoring=entry["scoring"],
            topics=entry["topics"],
            comprehensive_cfg=comp_cfg,
            matrix_excerpt=excerpt,
            extra_resources={"topic_drills": drills, "review_outlines": outlines},
        )
    return result


def normalize_tf_token(tok: str) -> str:
    clean = tok.strip().upper()
    if clean in {"Đ", "D", "TRUE", "T"}:
        return "Đ"
    if clean in {"S", "FALSE", "F"}:
        return "S"
    raise ValueError(f"invalid tf token: {tok!r}")


def normalize_short_answer(val: Any) -> str:
    if val is None:
        return ""
    s = str(val).strip().replace("`", "").replace(" ", "")
    s = s.replace(".", ",")
    if s.startswith("+"):
        s = s[1:]
    if "," in s:
        whole, frac = s.split(",", 1)
        if frac and set(frac) == {"0"} and len(s) > 4:
            s = whole
    return s


def _infer_vl12_topic(text: str) -> str:
    low = text.lower()
    if any(
        k in low
        for k in [
            "sóng điện từ",
            "radar",
            "guitar",
            "pickup",
            "micro",
            "loa ",
            "loa điện động",
            "nfc",
            "mri",
            "cộng hưởng từ",
            "sạc không dây",
            "sạc điện không dây",
            "tam diện",
            "bước sóng",
            "vô tuyến",
            "điện từ trường",
        ]
    ):
        return "C3.5"
    if any(
        k in low
        for k in [
            "xoay chiều",
            "máy biến áp",
            "bếp từ",
            "máy phát điện",
            "ampe kế",
            "hiệu dụng",
            "công suất tỏa nhiệt",
            "truyền tải điện",
            "tần số 50",
            "tăng áp",
            "hạ áp",
        ]
    ):
        return "C3.4"
    if any(
        k in low
        for k in [
            "từ thông",
            "cảm ứng điện từ",
            "lenz",
            "faraday",
            "foucault",
            "dòng điện xoáy",
            "suất điện động",
            "dynamo",
            "đèn pin",
            "lắc tay",
            "thanh dẫn",
            "thanh mn",
            "cánh máy bay",
            "squid",
            "biến thiên",
        ]
    ):
        return "C3.3"
    if any(
        k in low
        for k in [
            "lực từ",
            "cân điện tử",
            "bàn tay trái",
            "treo",
            "nam châm đặt trên cân",
            "đo cảm ứng từ",
            "đo độ lớn cảm ứng từ",
            "ma sát",
            "thanh kim loại",
            "tàu đệm từ",
            "chuông điện",
        ]
    ):
        return "C3.2"
    return "C3.1"


def _rewrite_images(
    text: str,
    subject: str,
    md_path: Path,
    figures_dir: Path,
) -> tuple[str, list[dict[str, str]]]:
    images: list[dict[str, str]] = []
    fig_root = figures_dir.resolve()

    def repl(match: re.Match[str]) -> str:
        alt = match.group(1).strip()
        raw_path = match.group(2).strip()
        resolved = (md_path.parent / raw_path).resolve()
        svg_sidecar = resolved.with_suffix(".svg")
        if svg_sidecar.exists():
            resolved = svg_sidecar
        try:
            rel_posix = resolved.relative_to(fig_root).as_posix()
        except ValueError:
            rel_posix = Path(raw_path).name
        url = f"/api/assets/{subject}/{rel_posix}"
        images.append({"alt": alt, "url": url, "filename": rel_posix})
        return ""

    cleaned = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl, text)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned, images


def _strip_meta_comment(text: str) -> tuple[str, dict[str, str]]:
    meta: dict[str, str] = {}
    m = re.search(r"<!--\s*META:\s*([^>]+?)-->", text)
    if m:
        parts = [p.strip() for p in m.group(1).split("|")]
        if len(parts) >= 3:
            meta["part"] = parts[0]
            meta["topic"] = parts[1]
            meta["level"] = parts[2]
        for p in parts[3:]:
            if ":" in p:
                k, v = p.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        text = re.sub(r"\s*<!--\s*META:[^>]+?-->\s*", " ", text)
    return text.strip(), meta


def _parse_solution_tables_and_notes(solutions_dir: Path) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, str]]]:
    keys_by_exam: dict[str, dict[str, Any]] = {}
    explanations_by_exam: dict[str, dict[str, str]] = {}

    if not solutions_dir.exists():
        return keys_by_exam, explanations_by_exam

    for md_file in sorted(solutions_dir.glob("*.md")):
        if "QA_GATE" in md_file.name.upper():
            continue
        text = md_file.read_text(encoding="utf-8")
        lines = text.splitlines()

        # pass 1: parse quick answer tables for part 1, 2, 3 (supports 1xx, 2xx, etc.)
        current_table_part: int | None = None
        table_header_cols: list[str] = []
        for line in lines:
            stripped = line.strip()
            low = stripped.lower()
            if stripped.startswith("###") or stripped.startswith("##"):
                if "phần iii" in low or "3. phần iii" in low:
                    current_table_part = 3
                    table_header_cols = []
                elif "phần ii" in low or "2. phần ii" in low:
                    current_table_part = 2
                    table_header_cols = []
                elif "phần i" in low or "1. phần i" in low:
                    current_table_part = 1
                    table_header_cols = []
                elif "lời giải" in low or "hướng dẫn giải" in low:
                    current_table_part = None
                continue

            if current_table_part is None or not stripped.startswith("|"):
                continue

            cells = [c.strip().replace("**", "").replace("`", "") for c in stripped.strip("|").split("|")]
            if not cells or all(set(c) <= {"-", ":", " "} for c in cells):
                continue

            if cells[0].lower() in {"câu", "mã đề"}:
                table_header_cols = cells
                continue

            first_cell = cells[0]
            exam_match = re.search(r"\b([1-9]\d{2})\b", first_cell)

            if current_table_part == 1 and exam_match:
                code = exam_match.group(1)
                entry = keys_by_exam.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})
                for idx, val in enumerate(cells[1:], start=1):
                    v = val.strip().upper()
                    if v in {"A", "B", "C", "D"}:
                        entry["part1"][str(idx)] = v
            elif current_table_part == 2:
                if exam_match:
                    code = exam_match.group(1)
                    entry = keys_by_exam.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})
                    for q_idx, val in enumerate(cells[1:5], start=1):
                        # strip trailing notes like *(Q153v)* before extracting Đ/S tokens
                        clean_val = re.sub(r"\*?\([^)]*\)\*?", "", val)
                        tokens = re.findall(r"[ĐDSđds]", clean_val)
                        if len(tokens) == 4:
                            entry["part2"][str(q_idx)] = [normalize_tf_token(t) for t in tokens]
                elif first_cell.lower().startswith("câu"):
                    q_m = re.search(r"(\d+)", first_cell)
                    if q_m and table_header_cols:
                        q_no = q_m.group(1)
                        for col_idx, val in enumerate(cells[1:], start=1):
                            if col_idx >= len(table_header_cols):
                                break
                            hdr_m = re.search(r"\b([1-9]\d{2})\b", table_header_cols[col_idx])
                            if not hdr_m:
                                continue
                            code = hdr_m.group(1)
                            clean_val = re.sub(r"\*?\([^)]*\)\*?", "", val)
                            tokens = re.findall(r"[ĐDSđds]", clean_val)
                            if len(tokens) == 4:
                                entry = keys_by_exam.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})
                                entry["part2"][q_no] = [normalize_tf_token(t) for t in tokens]
            elif current_table_part == 3:
                if exam_match:
                    code = exam_match.group(1)
                    entry = keys_by_exam.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})
                    for q_idx, val in enumerate(cells[1:7], start=1):
                        norm = normalize_short_answer(val)
                        if norm and re.fullmatch(r"-?[0-9,]+", norm):
                            entry["part3"][str(q_idx)] = norm
                elif first_cell.lower().startswith("câu"):
                    q_m = re.search(r"(\d+)", first_cell)
                    if q_m and table_header_cols:
                        q_no = q_m.group(1)
                        for col_idx, val in enumerate(cells[1:], start=1):
                            if col_idx >= len(table_header_cols):
                                break
                            hdr_m = re.search(r"\b([1-9]\d{2})\b", table_header_cols[col_idx])
                            if not hdr_m:
                                continue
                            code = hdr_m.group(1)
                            norm = normalize_short_answer(val)
                            if norm:
                                entry = keys_by_exam.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})
                                entry["part3"][q_no] = norm

        # pass 2: extract detailed per-question explanation snippets
        current_exam: str | None = None
        current_part: int | None = None
        current_q_key: str | None = None
        for line in lines:
            s = line.strip()
            if s.startswith("## ") or s.startswith("### "):
                m_ex = re.search(r"(?:MÃ ĐỀ|Mã đề|Đề)\s*`?(\d{3})`?", s, re.IGNORECASE)
                if m_ex:
                    current_exam = m_ex.group(1)
                    current_part = None
                    current_q_key = None
                    continue
                if current_exam is not None and s.startswith("### "):
                    low = s.lower()
                    if "phần iii" in low:
                        current_part = 3
                    elif "phần ii" in low:
                        current_part = 2
                    elif "phần i" in low:
                        current_part = 1
                    current_q_key = None
                continue

            if current_exam is None:
                continue

            # inline section switch bullets used in 03_DAP_AN_BIEN_THE_NGUYEN_BAN_MAI_201_205.md
            m_nbm_p1 = re.match(r"^-\s*\*\*Phần I[^*]*:\*\*\s*(.+)$", s)
            if m_nbm_p1:
                current_part = 1
                body = m_nbm_p1.group(1)
                for seg in re.finditer(r"C(\d+):\s*(.+?)(?=(?:\s+C\d+:|$))", body):
                    explanations_by_exam.setdefault(current_exam, {})[f"P1_{seg.group(1)}"] = seg.group(2).strip()
                continue

            m_nbm_p2_hdr = re.match(r"^-\s*\*\*Phần II:\*\*\s*(.*)$", s)
            if m_nbm_p2_hdr:
                current_part = 2
                rest = m_nbm_p2_hdr.group(1).strip()
                if rest:
                    for seg in re.finditer(r"C(\d+)\s*\([^)]*\):?\s*(.+?)(?=(?:\.\s+C\d+|\s+C\d+\s*\(|$))", rest):
                        explanations_by_exam.setdefault(current_exam, {})[f"P2_{seg.group(1)}"] = seg.group(2).strip()
                continue

            m_nbm_p3_hdr = re.match(r"^-\s*\*\*Phần III:\*\*\s*(.*)$", s)
            if m_nbm_p3_hdr:
                current_part = 3
                rest = m_nbm_p3_hdr.group(1).strip()
                if rest:
                    for seg in re.finditer(r"C(\d+)\s*\([^)]*\):\s*(.+?)(?=(?:\s+C\d+\s*\(|$))", rest):
                        explanations_by_exam.setdefault(current_exam, {})[f"P3_{seg.group(1)}"] = seg.group(2).strip()
                continue

            m_ii = re.match(r"^-\s*\*\*II\.(\d+)\s*\([^)]*\):\*\*\s*(.+)$", s)
            if m_ii:
                q_key = f"P2_{m_ii.group(1)}"
                explanations_by_exam.setdefault(current_exam, {})[q_key] = m_ii.group(2).strip()
                current_q_key = q_key
                continue

            m_iii_line = re.match(r"^-\s*\*\*III\s*\(\d{3}\):\*\*\s*(.+)$", s)
            if m_iii_line:
                body = m_iii_line.group(1)
                for idx_m in re.finditer(r"\((\d)\)\s*([^;]+)", body):
                    q_key = f"P3_{idx_m.group(1)}"
                    explanations_by_exam.setdefault(current_exam, {})[q_key] = idx_m.group(2).strip()
                current_q_key = None
                continue

            m_std = re.match(
                r"^(?:[-*]|\d+\.)\s*\*\*(?:Câu\s*(?:III\.|II\.)?|C)(\d+)\s*(?:\([^)]*\))?:?\*\*:?\s*(.+)$",
                s,
            )
            if m_std and current_part in {1, 2, 3}:
                q_num = m_std.group(1)
                q_key = f"P{current_part}_{q_num}"
                explanations_by_exam.setdefault(current_exam, {})[q_key] = m_std.group(2).strip()
                current_q_key = q_key
                continue

            if current_q_key and current_q_key.startswith("P2_") and re.match(r"^\s+-\s+[a-d]\)", line):
                prev = explanations_by_exam.setdefault(current_exam, {}).get(current_q_key, "")
                explanations_by_exam[current_exam][current_q_key] = (prev + "\n" + s).strip()

    return keys_by_exam, explanations_by_exam


def _load_verified_json_fallback(solutions_dir: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    if not solutions_dir.exists():
        return result

    for jf in sorted(solutions_dir.glob("verified_*.json")):
        if "178" in jf.name:
            continue
        data = json.loads(jf.read_text(encoding="utf-8"))
        exam_map = data.get("exams", data) if isinstance(data, dict) else {}
        if not isinstance(exam_map, dict):
            continue
        for raw_key, content in exam_map.items():
            m = re.search(r"\b([1-9]\d{2})\b", str(raw_key))
            if not m or not isinstance(content, dict):
                continue
            code = m.group(1)
            entry = result.setdefault(code, {"part1": {}, "part2": {}, "part3": {}})

            # handle nested part2/part3 schema used in verified_nbm_variants_201_205.json
            if "part2" in content and isinstance(content["part2"], dict):
                for qk, qv in content["part2"].items():
                    m2 = re.match(r"^C(\d+)", qk)
                    if m2 and isinstance(qv, dict) and isinstance(qv.get("ans"), list) and len(qv["ans"]) == 4:
                        entry["part2"][m2.group(1)] = [normalize_tf_token(x) for x in qv["ans"]]
            if "part3" in content and isinstance(content["part3"], dict):
                for qk, qv in content["part3"].items():
                    m3 = re.match(r"^C(\d+)", qk)
                    if m3 and isinstance(qv, dict) and qv.get("ans") is not None:
                        entry["part3"][m3.group(1)] = normalize_short_answer(qv["ans"])

            for qk, qv in content.items():
                if not isinstance(qv, dict):
                    continue
                m1 = re.match(r"^I_C(\d+)$", qk)
                m2 = re.match(r"^II_Q(\d+)$", qk)
                m3 = re.match(r"^III_C(\d+)$", qk)
                if m1 and "ans" in qv:
                    entry["part1"][m1.group(1)] = str(qv["ans"]).strip().upper()
                elif m2:
                    arr = qv.get("ans") or qv.get("key")
                    if isinstance(arr, list) and len(arr) == 4:
                        entry["part2"][m2.group(1)] = [normalize_tf_token(x) for x in arr]
                elif m3:
                    val = qv.get("ans_str")
                    if val is None:
                        val = qv.get("ans")
                    if val is None:
                        for alt_k in qv:
                            if alt_k.startswith("ans_"):
                                val = qv[alt_k]
                                break
                    if val is not None:
                        entry["part3"][m3.group(1)] = normalize_short_answer(val)
    return result


def parse_mock_exam_file(
    md_path: Path,
    subject: str,
    source_meta: SubjectSource,
    sol_keys: dict[str, Any],
    sol_explanations: dict[str, str],
) -> dict[str, Any]:
    raw_text = md_path.read_text(encoding="utf-8")
    code_match = re.search(r"(\d{3})", md_path.stem)
    exam_code = code_match.group(1) if code_match else "101"

    p1_m = re.search(r"^##\s+PHẦN\s+I\b.*$", raw_text, re.MULTILINE | re.IGNORECASE)
    p2_m = re.search(r"^##\s+PHẦN\s+II\b.*$", raw_text, re.MULTILINE | re.IGNORECASE)
    p3_m = re.search(r"^##\s+PHẦN\s+III\b.*$", raw_text, re.MULTILINE | re.IGNORECASE)
    if not (p1_m and p2_m and p3_m):
        raise ValueError(f"missing exam parts in {md_path}")

    header_block = raw_text[: p1_m.start()].strip()
    p1_text = raw_text[p1_m.end() : p2_m.start()].strip()
    p2_text = raw_text[p2_m.end() : p3_m.start()].strip()
    p3_text = raw_text[p3_m.end() :].strip()
    p3_text = re.split(r"\n---\s*\n\*--- HẾT ---\*|\n\*--- HẾT ---\*|\n<div class=\"exam-footer\">", p3_text)[0].strip()

    note_lines = [
        ln.strip()
        for ln in header_block.splitlines()
        if ln.strip().startswith("*")
        and not ln.strip().startswith("**")
        and "thời gian" not in ln.lower()
        and "môn:" not in ln.lower()
    ]
    preamble = " ".join(note_lines)

    stamp_m = re.search(r'<div (?:align="right"|class="exam-footer")>(?:<strong>)?([^<]+)(?:</strong>)?</div>', raw_text)
    if not stamp_m:
        stamp_m = re.search(r"([A-Z0-9]+-(?:CHK1-)?\d{8}-[A-Z0-9]+(?:-[a-zA-Z0-9_-]+)?)", raw_text)
    raw_stamp = stamp_m.group(1).strip() if stamp_m else f"{subject}-CHK1-{exam_code}"
    exam_stamp = re.sub(r"-thiquocthuan$", "", raw_stamp)

    pdf_path = md_path.with_suffix(".pdf")

    part1_items = _parse_part1(
        p1_text, subject, exam_code, md_path, source_meta.figures_dir, sol_keys.get("part1", {}), sol_explanations
    )
    part2_items = _parse_part2(
        p2_text, subject, exam_code, md_path, source_meta.figures_dir, sol_keys.get("part2", {}), sol_explanations
    )
    part3_items = _parse_part3(
        p3_text, subject, exam_code, md_path, source_meta.figures_dir, sol_keys.get("part3", {}), sol_explanations
    )

    if "NBM" in md_path.parent.name.upper() or int(exam_code) >= 200:
        series = "Biến thể GV Nguyễn Ban Mai"
    elif "QUANG_NINH" in md_path.name.upper():
        series = "Đề chính thức Quảng Ninh (16/12/2026)"
    elif "QN" in md_path.parent.name.upper():
        series = "Biến thể Quảng Ninh"
    elif "HA_NOI" in md_path.name.upper():
        series = "Đề chính thức Hà Nội (18/12/2026)"
    elif "HN" in md_path.parent.name.upper():
        series = "Biến thể Hà Nội & Hội tụ"
    else:
        series = "Đề Dự đoán Chuẩn cấu trúc"

    return {
        "exam_id": f"{subject}_{exam_code}",
        "source_code": exam_code,
        "series": series,
        "is_comprehensive": False,
        "subject": subject,
        "subject_name": source_meta.name,
        "full_title": source_meta.full_title,
        "file_path": str(md_path),
        "source_pdf_path": str(pdf_path) if pdf_path.exists() else "",
        "source_pdf_name": pdf_path.stem if pdf_path.exists() else "",
        "source_pdf_url": f"/api/source-pdf/{subject}/{exam_code}" if pdf_path.exists() else "",
        "exam_stamp": exam_stamp,
        "batch": md_path.parent.name,
        "duration_minutes": source_meta.duration_minutes,
        "preamble": preamble,
        "scoring": source_meta.scoring,
        "topics": source_meta.topics,
        "part1": part1_items,
        "part2": part2_items,
        "part3": part3_items,
    }


def _split_questions(section_text: str) -> list[tuple[int, str]]:
    matches = list(re.finditer(r"^\*\*Câu\s+(\d+)\.\*\*\s*", section_text, re.MULTILINE))
    blocks: list[tuple[int, str]] = []
    for i, m in enumerate(matches):
        q_num = int(m.group(1))
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(section_text)
        block = section_text[start:end].strip()
        block = re.sub(r"\n---\s*$", "", block).strip()
        blocks.append((q_num, block))
    return blocks


def _parse_part1(
    section_text: str,
    subject: str,
    exam_code: str,
    md_path: Path,
    figures_dir: Path,
    key_map: dict[str, str],
    explanations: dict[str, str],
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for q_num, block in _split_questions(section_text):
        cleaned_block, meta = _strip_meta_comment(block)
        lines = cleaned_block.splitlines()
        stem_lines: list[str] = []
        options: dict[str, str] = {}
        current_opt: str | None = None

        for ln in lines:
            opt_m = re.match(r"^\s*-\s*(?:\*\*)?([A-D])\.(?:\*\*)?\s*(.+)$", ln)
            if opt_m:
                current_opt = opt_m.group(1).upper()
                options[current_opt] = opt_m.group(2).strip()
            elif current_opt is not None and ln.strip():
                options[current_opt] += " " + ln.strip()
            else:
                stem_lines.append(ln)

        stem_md, images = _rewrite_images("\n".join(stem_lines).strip(), subject, md_path, figures_dir)
        ans = meta.get("ans", "").upper() or key_map.get(str(q_num), "")
        if ans not in {"A", "B", "C", "D"}:
            raise ValueError(f"missing part1 answer for {subject}_{exam_code} Q{q_num}")

        if subject == "T12":
            topic, level = T12_PART1_SLOTS.get(q_num, ("C1.1", "NB"))
        else:
            topic = meta.get("topic") or _infer_vl12_topic(stem_md + " " + " ".join(options.values()))
            level = meta.get("level") or ("NB" if q_num <= 12 else "TH")

        items.append(
            {
                "id": f"{subject}_{exam_code}_P1_{q_num}",
                "number": q_num,
                "orig_label": f"C{q_num}",
                "stem": stem_md,
                "images": images,
                "options": [{"label": lbl, "text": options.get(lbl, "")} for lbl in ["A", "B", "C", "D"]],
                "answer": ans,
                "accepted_answers": [ans],
                "topic": topic,
                "level": level,
                "explanation": explanations.get(f"P1_{q_num}", f"Đáp án chuẩn: {ans}."),
            }
        )
    return items


def _parse_part2(
    section_text: str,
    subject: str,
    exam_code: str,
    md_path: Path,
    figures_dir: Path,
    key_map: dict[str, list[str]],
    explanations: dict[str, str],
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for q_num, block in _split_questions(section_text):
        lines = block.splitlines()
        stem_lines: list[str] = []
        subitems: list[dict[str, Any]] = []
        current_sub: dict[str, Any] | None = None

        for ln in lines:
            sub_m = re.match(r"^\s*-\s*(?:\*\*)?([a-d])\)(?:\*\*)?\s*(.+)$", ln)
            if sub_m:
                label = sub_m.group(1).lower()
                text_clean, meta = _strip_meta_comment(sub_m.group(2))
                current_sub = {
                    "label": label,
                    "text": text_clean,
                    "answer": normalize_tf_token(meta["ans"]) if "ans" in meta else "",
                    "topic": meta.get("topic", ""),
                    "level": meta.get("level", ""),
                }
                subitems.append(current_sub)
            elif current_sub is not None and ln.strip():
                t_extra, _ = _strip_meta_comment(ln)
                current_sub["text"] += " " + t_extra
            else:
                stem_lines.append(ln)

        stem_raw, _ = _strip_meta_comment("\n".join(stem_lines).strip())
        stem_md, images = _rewrite_images(stem_raw, subject, md_path, figures_dir)
        fallback_arr = key_map.get(str(q_num), [])
        t12_topic, t12_levels = T12_PART2_SLOTS.get(q_num, ("C1.1", ["NB", "NB", "TH", "VD"]))

        if len(subitems) != 4:
            raise ValueError(f"expected 4 part2 subitems for {subject}_{exam_code} Q{q_num}, got {len(subitems)}")

        inferred_topic = _infer_vl12_topic(stem_md + " " + " ".join(s["text"] for s in subitems))
        for idx, sub in enumerate(subitems):
            if not sub["answer"]:
                if idx < len(fallback_arr):
                    sub["answer"] = normalize_tf_token(fallback_arr[idx])
                else:
                    raise ValueError(f"missing part2 answer for {subject}_{exam_code} Q{q_num}{sub['label']}")
            if subject == "T12":
                sub["topic"] = t12_topic
                sub["level"] = t12_levels[idx]
            else:
                if not sub["topic"]:
                    sub["topic"] = inferred_topic
                if not sub["level"]:
                    sub["level"] = ["NB", "TH", "TH", "VD"][idx]

        items.append(
            {
                "id": f"{subject}_{exam_code}_P2_{q_num}",
                "number": q_num,
                "orig_label": f"II.{q_num}",
                "stem": stem_md,
                "images": images,
                "subitems": subitems,
                "topic": subitems[0]["topic"],
                "explanation": explanations.get(
                    f"P2_{q_num}",
                    "Đáp án chuẩn: " + " – ".join(f"{s['label']}) {s['answer']}" for s in subitems),
                ),
            }
        )
    return items


def _parse_part3(
    section_text: str,
    subject: str,
    exam_code: str,
    md_path: Path,
    figures_dir: Path,
    key_map: dict[str, str],
    explanations: dict[str, str],
) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for q_num, block in _split_questions(section_text):
        cleaned_block, meta = _strip_meta_comment(block)
        stem_md, images = _rewrite_images(cleaned_block, subject, md_path, figures_dir)
        ans = normalize_short_answer(meta.get("ans", "")) or normalize_short_answer(key_map.get(str(q_num), ""))
        if not ans:
            raise ValueError(f"missing part3 answer for {subject}_{exam_code} Q{q_num}")

        if subject == "T12":
            topic, level = T12_PART3_SLOTS.get(q_num, ("C1.4", "VD"))
        else:
            topic = meta.get("topic") or _infer_vl12_topic(stem_md)
            level = meta.get("level") or "VD"

        items.append(
            {
                "id": f"{subject}_{exam_code}_P3_{q_num}",
                "number": q_num,
                "orig_label": f"III.{q_num}",
                "stem": stem_md,
                "images": images,
                "answer": ans,
                "topic": topic,
                "level": level,
                "explanation": explanations.get(f"P3_{q_num}", f"Đáp án chuẩn: {ans}."),
            }
        )
    return items


def _parse_nbm_178_keys(key_md_path: Path, key_json_path: Path) -> dict[str, Any]:
    # extract all 150 p1 keys+notes, 16 p2 keys+notes, 11 p3 keys+notes from 02_TONG_ON_178 + verified json
    p1_keys: dict[str, tuple[list[str], str]] = {}
    p2_keys: dict[str, tuple[list[str], str]] = {}
    p3_keys: dict[str, tuple[str, str]] = {}

    if key_md_path.exists():
        text = key_md_path.read_text(encoding="utf-8")
        section = ""
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("## PHẦN C"):
                section = "C"
                continue
            elif s.startswith("## PHẦN D"):
                section = "D"
                continue
            elif s.startswith("## PHẦN E"):
                section = "E"
                continue
            elif s.startswith("## "):
                section = ""
                continue

            if section == "C" and s.startswith("|"):
                cells = [c.strip().replace("**", "") for c in s.strip("|").split("|")]
                if len(cells) < 3 or cells[0].lower() == "câu" or all(set(c) <= {"-", ":", " "} for c in cells):
                    continue
                # 4 triples per row: (q, ans, note)
                for off in range(0, len(cells) - 2, 3):
                    q_raw = cells[off].strip()
                    ans_raw = cells[off + 1].strip().upper()
                    note_raw = cells[off + 2].strip()
                    if not q_raw or not re.fullmatch(r"\d+[a-b]?", q_raw):
                        continue
                    letters = re.findall(r"[A-D]", ans_raw)
                    if letters:
                        p1_keys[q_raw] = (letters, note_raw)

            elif section == "D" and s.startswith("|"):
                cells = [c.strip().replace("**", "") for c in s.strip("|").split("|")]
                if len(cells) >= 4 and re.match(r"^Q(\d+)$", cells[0]):
                    q_id = cells[0][1:]
                    tokens = [normalize_tf_token(t) for t in re.findall(r"[ĐDSđds]", cells[2])]
                    if len(tokens) == 4:
                        p2_keys[q_id] = (tokens, cells[3])

            elif section == "E":
                m_e = re.match(r"^\d+\.\s*\*\*Câu\s+(\d+)\s*\(`([^`]+)`[^)]*\):\*\*\s*(.+)$", s)
                if m_e:
                    p3_keys[m_e.group(1)] = (normalize_short_answer(m_e.group(2)), m_e.group(3).strip())

    # cross-check and fill from verified_nbm_178_original.json
    if key_json_path.exists():
        jdata = json.loads(key_json_path.read_text(encoding="utf-8"))
        for qk, qv in (jdata.get("true_false_16") or {}).items():
            q_num = qk.lstrip("Q")
            if isinstance(qv, dict) and isinstance(qv.get("ans"), list) and len(qv["ans"]) == 4:
                arr = [normalize_tf_token(x) for x in qv["ans"]]
                if q_num not in p2_keys:
                    p2_keys[q_num] = (arr, qv.get("note", ""))
        for qk, qv in (jdata.get("short_answer_11") or {}).items():
            q_num = qk.lstrip("Q")
            if isinstance(qv, dict) and qv.get("ans") is not None:
                ans = normalize_short_answer(qv["ans"])
                if q_num not in p3_keys:
                    p3_keys[q_num] = (ans, "")

    return {"part1": p1_keys, "part2": p2_keys, "part3": p3_keys}


def parse_comprehensive_178_exam(src: SubjectSource) -> dict[str, Any]:
    cfg = src.comprehensive_cfg
    if not cfg:
        raise ValueError("subject has no comprehensive_exam configured")
    md_path: Path = cfg["md_path"]
    pdf_path: Path = cfg["pdf_path"]
    if not md_path.exists() or not pdf_path.exists():
        raise FileNotFoundError(f"missing 178q source files: {md_path} / {pdf_path}")

    keys = _parse_nbm_178_keys(cfg["key_md_path"], cfg["key_json_path"])
    raw_text = md_path.read_text(encoding="utf-8")
    raw_text = re.split(r"\n<div class=\"exam-footer\">", raw_text)[0].strip()

    all_blocks = _split_questions(raw_text)

    part1_items: list[dict[str, Any]] = []
    part2_items: list[dict[str, Any]] = []
    part3_items: list[dict[str, Any]] = []

    for q_orig, block in all_blocks:
        # classify by original NBM numbering:
        # 1..151 (except 43, 126; with 80 split into 80a & 80b) -> Part I (150 items)
        # 152..157 & 168..177 -> Part II (16 items)
        # 158..167 & 178 -> Part III (11 items)
        if q_orig <= 151:
            if q_orig == 80:
                # split composite Q80 into 80a and 80b sharing the dynamo intro + image
                m_a = re.search(r"^\*\*a\)\*\*\s*", block, re.MULTILINE)
                m_b = re.search(r"^\*\*b\)\*\*\s*", block, re.MULTILINE)
                if not (m_a and m_b):
                    raise ValueError("failed to split composite Q80 into 80a and 80b")
                shared_intro = block[: m_a.start()].strip()
                sub_parts = [
                    ("80a", shared_intro + "\n\n" + block[m_a.end() : m_b.start()].strip()),
                    ("80b", shared_intro + "\n\n" + block[m_b.end() :].strip()),
                ]
                for sub_key, sub_blk in sub_parts:
                    lines = sub_blk.splitlines()
                    stem_lines: list[str] = []
                    options: dict[str, str] = {}
                    cur_opt: str | None = None
                    for ln in lines:
                        om = re.match(r"^\s*-\s*(?:\*\*)?([A-D])\.(?:\*\*)?\s*(.+)$", ln)
                        if om:
                            cur_opt = om.group(1).upper()
                            options[cur_opt] = om.group(2).strip()
                        elif cur_opt is not None and ln.strip():
                            options[cur_opt] += " " + ln.strip()
                        else:
                            stem_lines.append(ln)
                    stem_md, images = _rewrite_images("\n".join(stem_lines).strip(), src.code, md_path, src.figures_dir)
                    accepted, note = keys["part1"][sub_key]
                    seq_num = len(part1_items) + 1
                    part1_items.append(
                        {
                            "id": f"{src.code}_NBM178_P1_{sub_key}",
                            "number": seq_num,
                            "orig_label": f"Q{sub_key}",
                            "stem": stem_md,
                            "images": images,
                            "options": [{"label": lbl, "text": options.get(lbl, "")} for lbl in ["A", "B", "C", "D"]],
                            "answer": accepted[0],
                            "accepted_answers": accepted,
                            "topic": _infer_vl12_topic(stem_md + " " + " ".join(options.values())),
                            "level": "TH",
                            "explanation": note or f"Đáp án chuẩn: {accepted[0]}.",
                        }
                    )
                continue

            lines = block.splitlines()
            stem_lines = []
            options = {}
            cur_opt = None
            for ln in lines:
                om = re.match(r"^\s*-\s*(?:\*\*)?([A-D])\.(?:\*\*)?\s*(.+)$", ln)
                if om:
                    cur_opt = om.group(1).upper()
                    options[cur_opt] = om.group(2).strip()
                elif cur_opt is not None and ln.strip():
                    options[cur_opt] += " " + ln.strip()
                else:
                    stem_lines.append(ln)

            stem_md, images = _rewrite_images("\n".join(stem_lines).strip(), src.code, md_path, src.figures_dir)
            q_str = str(q_orig)
            if q_str not in keys["part1"]:
                raise ValueError(f"missing 178q part1 key for Q{q_orig}")
            accepted, note = keys["part1"][q_str]
            seq_num = len(part1_items) + 1
            part1_items.append(
                {
                    "id": f"{src.code}_NBM178_P1_Q{q_orig}",
                    "number": seq_num,
                    "orig_label": f"Q{q_orig}",
                    "stem": stem_md,
                    "images": images,
                    "options": [{"label": lbl, "text": options.get(lbl, "")} for lbl in ["A", "B", "C", "D"]],
                    "answer": accepted[0],
                    "accepted_answers": accepted,
                    "topic": _infer_vl12_topic(stem_md + " " + " ".join(options.values())),
                    "level": "NB" if q_orig <= 60 else "TH",
                    "explanation": note or f"Đáp án chuẩn: {accepted[0]}.",
                }
            )

        elif (152 <= q_orig <= 157) or (168 <= q_orig <= 177):
            lines = block.splitlines()
            stem_lines = []
            subitems: list[dict[str, Any]] = []
            cur_sub: dict[str, Any] | None = None
            for ln in lines:
                sm = re.match(r"^\s*-\s*(?:\*\*)?([a-d])\)(?:\*\*)?\s*(.+)$", ln)
                if sm:
                    cur_sub = {"label": sm.group(1).lower(), "text": sm.group(2).strip(), "answer": "", "topic": "", "level": ""}
                    subitems.append(cur_sub)
                elif cur_sub is not None and ln.strip():
                    cur_sub["text"] += " " + ln.strip()
                else:
                    stem_lines.append(ln)

            if len(subitems) != 4:
                raise ValueError(f"expected 4 part2 subitems for 178q Q{q_orig}, got {len(subitems)}")
            stem_md, images = _rewrite_images("\n".join(stem_lines).strip(), src.code, md_path, src.figures_dir)
            arr, note = keys["part2"][str(q_orig)]
            topic = _infer_vl12_topic(stem_md + " " + " ".join(s["text"] for s in subitems))
            for idx, sub in enumerate(subitems):
                sub["answer"] = arr[idx]
                sub["topic"] = topic
                sub["level"] = ["NB", "TH", "TH", "VD"][idx]

            seq_num = len(part2_items) + 1
            part2_items.append(
                {
                    "id": f"{src.code}_NBM178_P2_Q{q_orig}",
                    "number": seq_num,
                    "orig_label": f"Q{q_orig}",
                    "stem": stem_md,
                    "images": images,
                    "subitems": subitems,
                    "topic": topic,
                    "explanation": note or "Đáp án: " + " – ".join(arr),
                }
            )

        else:
            # Part III: 158..167 & 178
            stem_md, images = _rewrite_images(block, src.code, md_path, src.figures_dir)
            ans, note = keys["part3"][str(q_orig)]
            seq_num = len(part3_items) + 1
            part3_items.append(
                {
                    "id": f"{src.code}_NBM178_P3_Q{q_orig}",
                    "number": seq_num,
                    "orig_label": f"Q{q_orig}",
                    "stem": stem_md,
                    "images": images,
                    "answer": ans,
                    "topic": _infer_vl12_topic(stem_md),
                    "level": "VD",
                    "explanation": note or f"Đáp án chuẩn: {ans}.",
                }
            )

    # proportional 10.0-point scale preserving exact 4.5 / 4.0 / 1.5 vl12 ratios
    p1_n = len(part1_items)
    p2_n = len(part2_items)
    p3_n = len(part3_items)
    p2_unit = 4.0 / p2_n  # 0.25 per question for 16 questions
    scoring = {
        "part1_count": p1_n,
        "part1_points_each": round(4.5 / p1_n, 6),  # exact 0.03 for 150 questions
        "part2_count": p2_n,
        "part2_progressive": {
            "0": 0.0,
            "1": round(p2_unit * 0.1, 6),
            "2": round(p2_unit * 0.25, 6),
            "3": round(p2_unit * 0.5, 6),
            "4": round(p2_unit * 1.0, 6),
        },
        "part3_count": p3_n,
        "part3_points_each": 1.5 / p3_n,
    }

    return {
        "exam_id": cfg["exam_id"],
        "source_code": "NBM178",
        "series": "Đề Ôn Tập 178 Câu — GV Nguyễn Ban Mai",
        "is_comprehensive": True,
        "subject": src.code,
        "subject_name": src.name,
        "full_title": cfg["title"],
        "file_path": str(md_path),
        "source_pdf_path": str(pdf_path) if pdf_path.exists() else "",
        "source_pdf_name": pdf_path.stem if pdf_path.exists() else "",
        "source_pdf_url": f"/api/source-pdf/{src.code}/NBM178" if pdf_path.exists() else "",
        "exam_stamp": "VL12-20261216-NBM178",
        "batch": "comprehensive_178",
        "duration_minutes": int(cfg.get("duration_minutes", 150)),
        "preamble": "Ngân hàng đầy đủ 178 câu gốc Chương III – Từ trường (150 câu TN gồm 80a/80b + 16 câu Đúng/Sai + 11 câu Trả lời ngắn, quy đổi chuẩn thang 10,0 điểm).",
        "scoring": scoring,
        "topics": src.topics,
        "part1": part1_items,
        "part2": part2_items,
        "part3": part3_items,
    }


class ExamRepository:
    def __init__(self, config_path: Path | None = None) -> None:
        self.raw_config = load_config(config_path)
        self.sources = resolve_subject_sources(config_path)
        self.exams: dict[str, dict[str, Any]] = {}
        self.by_subject: dict[str, list[dict[str, Any]]] = {k: [] for k in self.sources}
        self.comprehensive_by_subject: dict[str, list[dict[str, Any]]] = {k: [] for k in self.sources}
        self._load_all()

    def _load_all(self) -> None:
        for subject, src in self.sources.items():
            table_keys, explanations = _parse_solution_tables_and_notes(src.solutions_dir)
            json_keys = _load_verified_json_fallback(src.solutions_dir)

            merged_keys: dict[str, dict[str, Any]] = {}
            for code in set(table_keys) | set(json_keys):
                merged_keys[code] = {
                    "part1": {**json_keys.get(code, {}).get("part1", {}), **table_keys.get(code, {}).get("part1", {})},
                    "part2": {**json_keys.get(code, {}).get("part2", {}), **table_keys.get(code, {}).get("part2", {})},
                    "part3": {**json_keys.get(code, {}).get("part3", {}), **table_keys.get(code, {}).get("part3", {})},
                }

            pdf_files = sorted(src.mock_exams_dir.rglob("*.pdf"))
            for pdf_path in pdf_files:
                md_path = pdf_path.with_suffix(".md")
                if not md_path.exists():
                    continue
                m = re.search(r"(\d{3})", pdf_path.stem)
                code = m.group(1) if m else "101"
                exam = parse_mock_exam_file(
                    md_path,
                    subject=subject,
                    source_meta=src,
                    sol_keys=merged_keys.get(code, {}),
                    sol_explanations=explanations.get(code, {}),
                )
                self.exams[exam["exam_id"]] = exam
                self.by_subject[subject].append(exam)

            self.by_subject[subject].sort(key=lambda e: int(e["source_code"]))

            if src.comprehensive_cfg:
                comp_exam = parse_comprehensive_178_exam(src)
                self.exams[comp_exam["exam_id"]] = comp_exam
                self.comprehensive_by_subject[subject].append(comp_exam)

    def list_catalog(self) -> dict[str, Any]:
        subjects_info: dict[str, Any] = {}
        for code, src in self.sources.items():
            subjects_info[code] = {
                "code": code,
                "name": src.name,
                "full_title": src.full_title,
                "duration_minutes": src.duration_minutes,
                "scoring": src.scoring,
                "topics": src.topics,
                "extra_resources": src.extra_resources,
                "exams": [
                    {
                        "exam_id": e["exam_id"],
                        "source_code": e["source_code"],
                        "qti_id": e.get("exam_stamp", ""),
                        "series": e.get("series", ""),
                        "source_pdf_name": e.get("source_pdf_name", ""),
                        "source_pdf_url": e.get("source_pdf_url", ""),
                        "batch": e["batch"],
                        "part1_count": len(e["part1"]),
                        "part2_count": len(e["part2"]),
                        "part3_count": len(e["part3"]),
                    }
                    for e in self.by_subject[code]
                ],
                "comprehensive_exams": [
                    {
                        "exam_id": e["exam_id"],
                        "title": e["full_title"],
                        "source_code": e["source_code"],
                        "qti_id": e.get("exam_stamp", ""),
                        "unlock_cost": 5,
                        "source_pdf_name": e.get("source_pdf_name", ""),
                        "source_pdf_url": e.get("source_pdf_url", ""),
                        "duration_minutes": e["duration_minutes"],
                        "part1_count": len(e["part1"]),
                        "part2_count": len(e["part2"]),
                        "part3_count": len(e["part3"]),
                    }
                    for e in self.comprehensive_by_subject[code]
                ],
            }
        total_mock = sum(len(v) for v in self.by_subject.values())
        total_comp = sum(len(v) for v in self.comprehensive_by_subject.values())
        return {
            "system_name": self.raw_config.get("system_name", "Trạm Luyện Thi"),
            "school_year": self.raw_config.get("school_year", "2026–2027"),
            "exam_periods": self.raw_config.get("exam_periods", []),
            "subjects": subjects_info,
            "quang_ninh_exam": self._build_quang_ninh_summary(),
            "ha_noi_exam": self._build_ha_noi_summary(),
            "total_exams": total_mock,
            "total_comprehensive": total_comp,
        }

    def _build_pack_summary(
        self,
        *,
        exam_id_key: str,
        default_exam_id: str,
        pack_id: str,
        pack_ids_key: str,
        default_pack_ids: list[str],
        cost_key: str,
        title: str,
    ) -> dict[str, Any] | None:
        t12_cfg = self.raw_config.get("subjects", {}).get("T12", {})
        target_id = str(t12_cfg.get(exam_id_key, default_exam_id))
        ex = self.exams.get(target_id)
        if not ex:
            return None
        return {
            "exam_id": ex["exam_id"],
            "pack_id": pack_id,
            "pack_exam_ids": list(t12_cfg.get(pack_ids_key, default_pack_ids)),
            "title": title,
            "source_code": ex["source_code"],
            "qti_id": ex.get("exam_stamp", ""),
            "unlock_cost": int(t12_cfg.get(cost_key, 1)),
            "source_pdf_name": ex.get("source_pdf_name", ""),
            "source_pdf_url": ex.get("source_pdf_url", ""),
            "duration_minutes": ex["duration_minutes"],
            "part1_count": len(ex["part1"]),
            "part2_count": len(ex["part2"]),
            "part3_count": len(ex["part3"]),
        }

    def _build_quang_ninh_summary(self) -> dict[str, Any] | None:
        return self._build_pack_summary(
            exam_id_key="quang_ninh_exam_id",
            default_exam_id="T12_114",
            pack_id="PACK_QN_T12",
            pack_ids_key="quang_ninh_pack_ids",
            default_pack_ids=["T12_111", "T12_112", "T12_113", "T12_114"],
            cost_key="quang_ninh_unlock_cost",
            title="Gói Đề Chính Thức Sở GD&ĐT Quảng Ninh & Biến Thể (111–114)",
        )

    def _build_ha_noi_summary(self) -> dict[str, Any] | None:
        return self._build_pack_summary(
            exam_id_key="ha_noi_exam_id",
            default_exam_id="T12_115",
            pack_id="PACK_HN_T12",
            pack_ids_key="ha_noi_pack_ids",
            default_pack_ids=["T12_115", "T12_116"],
            cost_key="ha_noi_unlock_cost",
            title="Gói Đề Chính Thức Sở GD&ĐT Hà Nội & Biến Thể (115–116)",
        )

    def get_exam(self, exam_id: str) -> dict[str, Any]:
        if exam_id not in self.exams:
            raise KeyError(f"unknown exam_id: {exam_id}")
        return self.exams[exam_id]

    def build_matrix_composite(self, subject: str, rng: random.Random | None = None) -> dict[str, Any]:
        r = rng or random.Random()
        pool = self.by_subject.get(subject, [])
        if not pool:
            raise ValueError(f"no exams available for subject {subject}")
        src = self.sources[subject]

        p1_count = src.scoring["part1_count"]
        p2_count = src.scoring["part2_count"]
        p3_count = src.scoring["part3_count"]

        part1 = []
        for idx in range(p1_count):
            chosen = r.choice(pool)
            q = dict(chosen["part1"][idx])
            q["number"] = idx + 1
            part1.append(q)

        part2 = []
        for idx in range(p2_count):
            chosen = r.choice(pool)
            q = dict(chosen["part2"][idx])
            q["number"] = idx + 1
            part2.append(q)

        part3 = []
        for idx in range(p3_count):
            chosen = r.choice(pool)
            q = dict(chosen["part3"][idx])
            q["number"] = idx + 1
            part3.append(q)

        return {
            "exam_id": f"{subject}_MATRIX_SYNTH",
            "source_code": "SYN",
            "series": "Đề Dự đoán Tổng hợp Ma trận",
            "is_comprehensive": False,
            "subject": subject,
            "subject_name": src.name,
            "full_title": f"{src.full_title} — ĐỀ TỔNG HỢP MA TRẬN",
            "file_path": str(src.matrix_spec),
            "source_pdf_path": "",
            "source_pdf_name": "",
            "source_pdf_url": "",
            "exam_stamp": f"{subject}-CHK1-20261217-MATRIX",
            "batch": "matrix_synthesis",
            "duration_minutes": src.duration_minutes,
            "preamble": pool[0]["preamble"],
            "scoring": src.scoring,
            "topics": src.topics,
            "part1": part1,
            "part2": part2,
            "part3": part3,
        }

    def list_homework_packages(self, batches_dir: Path | None = None) -> list[dict[str, Any]]:
        """return non-secret metadata for registered TUTOR_HUB solo homework packages."""
        root = (batches_dir or (BASE_DIR.parent / "TUTOR_HUB" / "02_homework_batches")).resolve()
        if not root.exists():
            return []
        items: list[dict[str, Any]] = []
        for man_path in sorted(root.rglob("access_manifest.json")):
            try:
                m = json.loads(man_path.read_text(encoding="utf-8"))
                items.append(
                    {
                        "hw_id": m.get("hw_id"),
                        "subject": m.get("subject"),
                        "title": m.get("title"),
                        "mode": m.get("mode"),
                        "time_limit_minutes": int(m.get("time_limit_minutes", 0)),
                        "created_at": m.get("created_at"),
                        "expires_at": m.get("expires_at"),
                    }
                )
            except (OSError, json.JSONDecodeError):
                continue
        return items
