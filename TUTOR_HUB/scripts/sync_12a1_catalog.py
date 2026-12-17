"""scan 12a1/ ecosystem (2627-HCMC-T12 & 2627-HCMC-VL12) strictly read-only on 00_ground_truth."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
TUTOR_HUB_DIR = Path(__file__).resolve().parent.parent
SYNC_DIR = TUTOR_HUB_DIR / "01_knowledge_sync"


def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _extract_headings_and_formulas(md_path: Path, max_headings: int = 30, max_formulas: int = 25) -> dict[str, Any]:
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    headings = [line.lstrip("#").strip() for line in text.splitlines() if line.startswith(("# ", "## ", "### "))][:max_headings]
    formulas: list[str] = []
    for m in re.finditer(r"\$\$([^$]{4,180})\$\$|\$([^$\n]{4,120})\$", text):
        expr = (m.group(1) or m.group(2) or "").strip()
        if any(ch in expr for ch in ("=", r"\frac", r"\dfrac", r"\vec", r"\Phi", r"\Delta", r"\sum")):
            if expr not in formulas:
                formulas.append(expr)
        if len(formulas) >= max_formulas:
            break
    return {
        "file": md_path.name,
        "rel_path": md_path.relative_to(WORKSPACE_ROOT).as_posix(),
        "headings": headings,
        "sample_formulas": formulas,
    }


def _scan_subject(subject_code: str, subject_dir_name: str, topics_map: dict[str, str]) -> tuple[dict[str, Any], dict[str, str]]:
    root = WORKSPACE_ROOT / subject_dir_name / "CHK1"
    gt_dir = root / "00_ground_truth"
    deliv = root / "deliverables"
    hashes: dict[str, str] = {}

    def _track(p: Path) -> str:
        rel = p.relative_to(WORKSPACE_ROOT).as_posix()
        hashes[rel] = _file_sha256(p)
        return rel

    gt_files: list[dict[str, Any]] = []
    if gt_dir.exists():
        # strictly read-only inspection of 00_ground_truth
        for p in sorted(gt_dir.rglob("*")):
            if p.is_file():
                gt_files.append({"name": p.name, "rel_path": _track(p), "bytes": p.stat().st_size})

    mock_exams: list[dict[str, Any]] = []
    mock_dir = deliv / "03_mock_exams"
    if mock_dir.exists():
        for md in sorted(mock_dir.rglob("*.md")):
            text = md.read_text(encoding="utf-8", errors="ignore")
            code_m = re.search(r"(\d{3})", md.stem)
            mock_exams.append(
                {
                    "file": md.name,
                    "rel_path": _track(md),
                    "exam_code": code_m.group(1) if code_m else md.stem,
                    "pdf_exists": md.with_suffix(".pdf").exists(),
                    "q_count_est": len(re.findall(r"(?m)^\*\*Câu\s+\d+", text)),
                }
            )

    outlines: list[dict[str, Any]] = []
    out_dir = deliv / "01_review_outlines"
    if out_dir.exists():
        for md in sorted(out_dir.rglob("*.md")):
            _track(md)
            outlines.append(_extract_headings_and_formulas(md))

    drills: list[dict[str, Any]] = []
    drill_dir = deliv / "02_topic_drills"
    if drill_dir.exists():
        for md in sorted(drill_dir.rglob("*.md")):
            _track(md)
            drills.append(_extract_headings_and_formulas(md))

    solutions: list[str] = []
    sol_dir = deliv / "04_solutions_and_qa"
    if sol_dir.exists():
        for md in sorted(sol_dir.glob("*.md")):
            solutions.append(_track(md))

    fig_dir = deliv / "assets" / "figures"
    png_count = len(list(fig_dir.rglob("*.png"))) if fig_dir.exists() else 0
    svg_count = len(list(fig_dir.rglob("*.svg"))) if fig_dir.exists() else 0

    index_payload = {
        "subject": subject_code,
        "source_root": root.relative_to(WORKSPACE_ROOT).as_posix(),
        "synced_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "topics": topics_map,
        "ground_truth_readonly_files": gt_files,
        "mock_exams": mock_exams,
        "review_outlines": outlines,
        "topic_drills": drills,
        "solution_files": solutions,
        "figures_summary": {"png_count": png_count, "svg_count": svg_count},
    }
    return index_payload, hashes


def sync_catalog(workspace_root: Path | None = None, sync_dir: Path | None = None) -> dict[str, Any]:
    """scan T12 and VL12 directories and update T12_INDEX.json, VL12_INDEX.json, SYNC_STATE.json."""
    global WORKSPACE_ROOT
    if workspace_root is not None:
        WORKSPACE_ROOT = workspace_root.resolve()
    out_dir = (sync_dir or SYNC_DIR).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    exam_sources_path = WORKSPACE_ROOT / "TEST" / "config" / "exam_sources.json"
    t12_topics: dict[str, str] = {}
    vl12_topics: dict[str, str] = {}
    if exam_sources_path.exists():
        cfg = json.loads(exam_sources_path.read_text(encoding="utf-8"))
        t12_topics = cfg.get("subjects", {}).get("T12", {}).get("topics", {})
        vl12_topics = cfg.get("subjects", {}).get("VL12", {}).get("topics", {})

    t12_idx, t12_hashes = _scan_subject("T12", "2627-HCMC-T12", t12_topics)
    vl12_idx, vl12_hashes = _scan_subject("VL12", "2627-HCMC-VL12", vl12_topics)

    all_hashes = {**t12_hashes, **vl12_hashes}
    state_path = out_dir / "SYNC_STATE.json"
    prev_hashes: dict[str, str] = {}
    if state_path.exists():
        try:
            prev_hashes = json.loads(state_path.read_text(encoding="utf-8")).get("file_hashes", {})
        except json.JSONDecodeError:
            prev_hashes = {}

    added = sorted(k for k in all_hashes if k not in prev_hashes)
    removed = sorted(k for k in prev_hashes if k not in all_hashes)
    modified = sorted(k for k in all_hashes if k in prev_hashes and prev_hashes[k] != all_hashes[k])

    (out_dir / "T12_INDEX.json").write_text(json.dumps(t12_idx, ensure_ascii=False, indent=2), encoding="utf-8")
    (out_dir / "VL12_INDEX.json").write_text(json.dumps(vl12_idx, ensure_ascii=False, indent=2), encoding="utf-8")

    state_payload = {
        "last_sync_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "workspace_root": str(WORKSPACE_ROOT),
        "ground_truth_policy": "READ_ONLY",
        "tracked_files_count": len(all_hashes),
        "diff_since_last_sync": {
            "added": added,
            "modified": modified,
            "removed": removed,
        },
        "file_hashes": all_hashes,
    }
    state_path.write_text(json.dumps(state_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "t12_exams": len(t12_idx["mock_exams"]),
        "vl12_exams": len(vl12_idx["mock_exams"]),
        "tracked_files": len(all_hashes),
        "changed": len(added) + len(modified) + len(removed),
    }


if __name__ == "__main__":
    summary = sync_catalog()
    print(f"SYNC_12A1_CATALOG_OK: {json.dumps(summary, ensure_ascii=False)}")
