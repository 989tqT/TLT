"""analyze TEST/reports/ snapshots and solo homework reports to update MASTERY_MATRIX, ERROR_PATTERNS_LOG, and tutor reviews."""

from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
TUTOR_HUB_DIR = Path(__file__).resolve().parent.parent
DEFAULT_REPORTS_DIR = WORKSPACE_ROOT / "TEST" / "reports"
DEFAULT_PROFILE_DIR = TUTOR_HUB_DIR / "00_student_profile"
DEFAULT_REVIEWS_DIR = TUTOR_HUB_DIR / "03_tutor_reviews"


def _load_default_topics(workspace_root: Path) -> dict[str, dict[str, str]]:
    cfg_path = workspace_root / "TEST" / "config" / "exam_sources.json"
    if not cfg_path.exists():
        return {"T12": {}, "VL12": {}}
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    return {
        code: entry.get("topics", {})
        for code, entry in cfg.get("subjects", {}).items()
    }


def _mastery_tier(attempts: int, acc: float) -> str:
    if attempts == 0:
        return "unassessed"
    if acc < 55.0:
        return "critical"
    if acc < 75.0:
        return "developing"
    if acc < 90.0:
        return "proficient"
    return "mastered"


def _collect_report_jsons(reports_dir: Path) -> list[dict[str, Any]]:
    records_by_room: dict[str, dict[str, Any]] = {}
    if not reports_dir.exists():
        return []

    # read user_snapshots first, then overlay solo_homework (which includes detailed question diagnostics)
    snap_root = reports_dir / "user_snapshots"
    if snap_root.exists():
        for jf in sorted(snap_root.rglob("metrics_*.json")):
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
                rid = str(data.get("room_id") or jf.stem)
                data["_report_file"] = str(jf)
                records_by_room[rid] = data
            except (json.JSONDecodeError, OSError):
                continue

    solo_root = reports_dir / "solo_homework"
    if solo_root.exists():
        for jf in sorted(solo_root.rglob("*.json")):
            try:
                data = json.loads(jf.read_text(encoding="utf-8"))
                rid = str(data.get("room_id") or jf.stem)
                data["_report_file"] = str(jf)
                records_by_room[rid] = data
            except (json.JSONDecodeError, OSError):
                continue

    return sorted(records_by_room.values(), key=lambda r: str(r.get("generated_at", "")))


def _extract_wrong_items(rec: dict[str, Any]) -> list[dict[str, Any]]:
    wrong: list[dict[str, Any]] = []
    details = rec.get("details")
    if not isinstance(details, dict):
        return wrong

    for q_no, item in (details.get("part1") or {}).items():
        if not item.get("is_correct"):
            wrong.append(
                {
                    "part": "I",
                    "question": f"P.I C{q_no}",
                    "topic": item.get("topic", "UNKNOWN"),
                    "student": ",".join(item.get("selected") or []) or "(Trống)",
                    "correct": item.get("correct", ""),
                    "explanation": item.get("explanation", ""),
                }
            )
    for q_no, item in (details.get("part2") or {}).items():
        if int(item.get("correct_count", 0)) < 4:
            subs = item.get("subitems") or {}
            u_str = "-".join((subs.get(k, {}).get("selected") or "_") for k in ("a", "b", "c", "d"))
            k_str = "-".join(str(subs.get(k, {}).get("correct", "")) for k in ("a", "b", "c", "d"))
            wrong.append(
                {
                    "part": "II",
                    "question": f"P.II C{q_no}",
                    "topic": item.get("topic", "UNKNOWN"),
                    "student": u_str,
                    "correct": k_str,
                    "explanation": item.get("explanation", ""),
                }
            )
    for q_no, item in (details.get("part3") or {}).items():
        if not item.get("is_correct"):
            wrong.append(
                {
                    "part": "III",
                    "question": f"P.III C{q_no}",
                    "topic": item.get("topic", "UNKNOWN"),
                    "student": item.get("input") or "(Trống)",
                    "correct": item.get("correct", ""),
                    "explanation": item.get("explanation", ""),
                }
            )
    return wrong


def _write_homework_review(rec: dict[str, Any], reviews_dir: Path, topic_catalog: dict[str, str]) -> Path:
    hw_id = str(rec.get("homework_id") or rec.get("source_exam_id") or rec.get("room_id"))
    gen_iso = str(rec.get("generated_at") or datetime.now(timezone.utc).isoformat(timespec="seconds"))
    date_slug = gen_iso[:10].replace("-", "")
    out_dir = reviews_dir / date_slug
    out_dir.mkdir(parents=True, exist_ok=True)
    review_path = out_dir / f"review_{hw_id}.md"

    wrong_items = _extract_wrong_items(rec)
    weak_topics = [
        (code, info)
        for code, info in (rec.get("topic_accuracy") or {}).items()
        if float(info.get("accuracy", 100.0)) < 80.0
    ]
    weak_topics.sort(key=lambda kv: float(kv[1].get("accuracy", 0.0)))

    lines: list[str] = [
        f"# Báo Cáo Chẩn Đoán Gia Sư — `{hw_id}`",
        "",
        f"- **Thời điểm chấm:** `{gen_iso}`",
        f"- **Môn:** `{rec.get('subject', '')}` | **Chế độ:** `{'Solo Homework' if rec.get('is_solo') else 'Phòng thi'}` | **Mã đề:** `{rec.get('ma_de', '')}`",
        f"- **Tổng điểm:** **{rec.get('total_score', 0.0):.2f} / 10,00** (P.I: `{rec.get('score_p1', 0.0):.2f}` | P.II: `{rec.get('score_p2', 0.0):.2f}` | P.III: `{rec.get('score_p3', 0.0):.2f}`)",
        f"- **Thời gian làm bài:** `{rec.get('elapsed_sec', 0)} giây`",
        "",
        "## 1. Bản Đồ Chuyên Đề Trong Đợt Bài",
        "",
        "| Mã | Chuyên đề | Đúng / Tổng | Tỉ lệ (%) | Mức độ |",
        "| :--- | :--- | :---: | :---: | :--- |",
    ]
    for code, info in sorted((rec.get("topic_accuracy") or {}).items()):
        acc = float(info.get("accuracy", 0.0))
        tier = _mastery_tier(int(info.get("total", 0)), acc)
        name = info.get("name") or topic_catalog.get(code, code)
        lines.append(f"| `{code}` | {name} | {info.get('correct', 0)}/{info.get('total', 0)} | {acc:.1f}% | `{tier}` |")

    omr_warns = rec.get("omr_warnings") or []
    lines.extend(["", "## 2. Cảnh Báo Quy Chuẩn OMR & Kỷ Luật Làm Bài", ""])
    if omr_warns:
        for w in omr_warns:
            lines.append(f"- {w}")
    else:
        lines.append("- Không phát hiện lỗi tô OMR (SBD, Mã đề và định dạng Phần III hợp lệ).")

    lines.extend(["", f"## 3. Chẩn Đoán Lỗ Hổng Bản Chất ({len(wrong_items)} câu sai / chưa trọn điểm)", ""])
    if not wrong_items:
        lines.append("- Học sinh đạt điểm tối đa ở mọi câu trong gói bài này. Đề xuất chuyển sang biến thể nâng cao / ngược dấu / liên chuyên đề.")
    else:
        for wi in wrong_items:
            lines.append(f"### {wi['question']} — Chuyên đề `{wi['topic']}`")
            lines.append(f"- **Bài làm:** `{wi['student']}` | **Đáp án chuẩn:** `{wi['correct']}`")
            if wi["explanation"]:
                lines.append(f"- **Gốc bản chất & hướng dẫn giải:** {wi['explanation']}")
            lines.append("")

    lines.extend(["## 4. Khuyến Nghị Đợt Bài Vá Lỗi Tiếp Theo", ""])
    if weak_topics:
        for code, info in weak_topics:
            name = info.get("name") or topic_catalog.get(code, code)
            lines.append(f"- Ưu tiên vá chuyên đề **`{code}` ({name})** — hiện đạt `{info.get('accuracy', 0.0):.1f}%` (lùi về trực giác First-Principles + 2 biến thể ngụy trang).")
    else:
        lines.append("- Tăng độ sâu vận dụng cao (Phần II ý d & Phần III tối ưu thực tiễn) kèm giới hạn thời gian.")

    review_path.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")
    return review_path


def analyze_reports(
    *,
    reports_dir: Path | None = None,
    profile_dir: Path | None = None,
    reviews_dir: Path | None = None,
    workspace_root: Path | None = None,
) -> dict[str, Any]:
    """read TEST/reports/, rebuild MASTERY_MATRIX.json & ERROR_PATTERNS_LOG.md, write solo homework reviews."""
    ws = (workspace_root or WORKSPACE_ROOT).resolve()
    rep_dir = (reports_dir or DEFAULT_REPORTS_DIR).resolve()
    prof_dir = (profile_dir or DEFAULT_PROFILE_DIR).resolve()
    rev_dir = (reviews_dir or DEFAULT_REVIEWS_DIR).resolve()
    prof_dir.mkdir(parents=True, exist_ok=True)
    rev_dir.mkdir(parents=True, exist_ok=True)

    topics_by_subj = _load_default_topics(ws)
    records = _collect_report_jsons(rep_dir)

    agg: dict[str, dict[str, dict[str, Any]]] = {}
    for subj, tmap in topics_by_subj.items():
        agg[subj] = {
            code: {
                "code": code,
                "name": name,
                "correct": 0,
                "total": 0,
                "attempts": 0,
                "accuracy": 0.0,
                "mastery_tier": "unassessed",
                "last_tested": None,
            }
            for code, name in tmap.items()
        }

    omr_error_counts: dict[str, int] = defaultdict(int)
    topic_wrong_examples: dict[str, list[dict[str, Any]]] = defaultdict(list)
    reviews_written: list[str] = []

    for rec in records:
        subj = str(rec.get("subject", "T12"))
        agg.setdefault(subj, {})
        gen_at = rec.get("generated_at")

        for code, info in (rec.get("topic_accuracy") or {}).items():
            entry = agg[subj].setdefault(
                code,
                {
                    "code": code,
                    "name": info.get("name", code),
                    "correct": 0,
                    "total": 0,
                    "attempts": 0,
                    "accuracy": 0.0,
                    "mastery_tier": "unassessed",
                    "last_tested": None,
                },
            )
            entry["correct"] += int(info.get("correct", 0))
            entry["total"] += int(info.get("total", 0))
            entry["attempts"] += 1
            entry["last_tested"] = gen_at

        for w in rec.get("omr_warnings") or []:
            omr_error_counts[str(w)] += 1

        for wi in _extract_wrong_items(rec):
            key = f"{subj}:{wi['topic']}"
            topic_wrong_examples[key].append(
                {
                    "date": str(gen_at or "")[:10],
                    "source": rec.get("homework_id") or rec.get("source_exam_id"),
                    **wi,
                }
            )

        if rec.get("homework_id") or rec.get("is_solo"):
            rp = _write_homework_review(rec, rev_dir, topics_by_subj.get(subj, {}))
            reviews_written.append(str(rp))

    priority_weak: list[dict[str, Any]] = []
    for subj, tdict in agg.items():
        for code, entry in tdict.items():
            tot = entry["total"]
            acc = round((entry["correct"] / tot) * 100.0, 1) if tot > 0 else 0.0
            entry["accuracy"] = acc
            entry["mastery_tier"] = _mastery_tier(tot, acc)
            if tot > 0 and acc < 80.0:
                priority_weak.append({"subject": subj, "code": code, "name": entry["name"], "accuracy": acc})

    priority_weak.sort(key=lambda x: x["accuracy"])

    matrix_payload = {
        "updated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "reports_analyzed": len(records),
        "subjects": agg,
        "priority_remediation_queue": priority_weak,
    }
    (prof_dir / "MASTERY_MATRIX.json").write_text(
        json.dumps(matrix_payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    err_lines: list[str] = [
        "# ERROR PATTERNS LOG — Nhật Ký Bẫy Sai Cá Nhân",
        "",
        f"> Tự động tổng hợp từ `{rep_dir}` | Cập nhật: `{matrix_payload['updated_at_utc']}` | Tổng số lượt phân tích: `{len(records)}`",
        "",
        "## 1. Hàng Đợi Vá Lỗ Hổng Ưu Tiên (Accuracy < 80%)",
        "",
    ]
    if not priority_weak:
        err_lines.append("- Chưa ghi nhận chuyên đề nào dưới 80% (hoặc chưa có lượt nộp bài nào).")
    else:
        err_lines.append("| Môn | Mã | Chuyên đề | Tỉ lệ đúng (%) |")
        err_lines.append("| :--- | :--- | :--- | :---: |")
        for item in priority_weak:
            err_lines.append(f"| `{item['subject']}` | `{item['code']}` | {item['name']} | **{item['accuracy']:.1f}%** |")

    err_lines.extend(["", "## 2. Bẫy Sai Chi Tiết Theo Chuyên Đề", ""])
    if not topic_wrong_examples:
        err_lines.append("- Chưa có dữ liệu câu sai chi tiết.")
    else:
        for key in sorted(topic_wrong_examples.keys()):
            err_lines.append(f"### `{key}`")
            for ex in topic_wrong_examples[key][-6:]:
                err_lines.append(
                    f"- [{ex['date']}] `{ex['source']}` {ex['question']}: tô `{ex['student']}` vs chuẩn `{ex['correct']}`"
                )
            err_lines.append("")

    err_lines.extend(["## 3. Lỗi Kỷ Luật Phiếu OMR", ""])
    if not omr_error_counts:
        err_lines.append("- Chưa phát hiện lỗi OMR lặp lại.")
    else:
        for msg, cnt in sorted(omr_error_counts.items(), key=lambda kv: -kv[1]):
            err_lines.append(f"- ({cnt} lần) {msg}")

    (prof_dir / "ERROR_PATTERNS_LOG.md").write_text("\n".join(err_lines).strip() + "\n", encoding="utf-8")

    return {
        "reports_analyzed": len(records),
        "priority_weak_count": len(priority_weak),
        "reviews_written": reviews_written,
    }


if __name__ == "__main__":
    out = analyze_reports()
    print(f"ANALYZE_TEST_REPORTS_OK: {json.dumps(out, ensure_ascii=False)}")
