from __future__ import annotations

import math
import re
import statistics
from typing import Any

PART2_PROGRESSIVE_DEFAULT: dict[int, float] = {
    0: 0.0,
    1: 0.1,
    2: 0.25,
    3: 0.5,
    4: 1.0,
}

# valid chars per column in moe 2026-2027 part iii omr grid (4 columns)
PART3_ALLOWED_BY_COL: tuple[set[str], set[str], set[str], set[str]] = (
    {"-", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"},
    {",", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"},
    {",", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"},
    {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"},
)


def normalize_part3_value(raw: str | None) -> tuple[str, list[str]]:
    # parse and validate part3 4-char answer string per moe 2026-2027 omr rule
    warnings: list[str] = []
    if raw is None:
        return "", warnings

    s = str(raw).strip().replace(" ", "").replace(".", ",")
    if not s:
        return "", warnings

    if len(s) > 4:
        warnings.append(f"Vượt quá 4 ký tự OMR ('{s}')")
        return s, warnings

    if s.count("-") > 1 or ("-" in s and not s.startswith("-")):
        warnings.append(f"Dấu '-' chỉ hợp lệ ở cột 1 ('{s}')")
    if s.count(",") > 1:
        warnings.append(f"Nhiều hơn 1 dấu phẩy ('{s}')")
    if "," in s:
        comma_idx = s.index(",")
        if comma_idx not in {1, 2}:
            warnings.append(f"Dấu ',' chỉ hợp lệ ở cột 2 hoặc cột 3 ('{s}')")
        if s.startswith("-,") or s.endswith(","):
            warnings.append(f"Sai định dạng số thập phân ('{s}')")

    for idx, ch in enumerate(s):
        if ch not in PART3_ALLOWED_BY_COL[idx]:
            warnings.append(f"Ký tự '{ch}' không hợp lệ tại cột {idx + 1}")

    return s, warnings


def parse_part3_columns(cols: list[str | None]) -> tuple[str, list[str]]:
    # convert 4 omr column values (left-aligned) into canonical string and check gap warnings
    warnings: list[str] = []
    padded = (cols + [None, None, None, None])[:4]
    seen_empty = False
    chars: list[str] = []
    for idx, ch in enumerate(padded):
        if ch is None or ch == "":
            seen_empty = True
        else:
            if seen_empty:
                warnings.append("Phần III bỏ trống cột ở giữa (không căn lề trái)")
            if ch not in PART3_ALLOWED_BY_COL[idx]:
                warnings.append(f"Ký tự '{ch}' không hợp lệ tại cột {idx + 1}")
            chars.append(ch)
    text = "".join(chars)
    norm, str_warnings = normalize_part3_value(text)
    for w in str_warnings:
        if w not in warnings:
            warnings.append(w)
    return norm, warnings


def _numeric_equal(user_str: str, key_str: str, tol: float = 1e-6) -> bool:
    if not user_str or not key_str:
        return False
    if user_str == key_str:
        return True
    try:
        u_val = float(user_str.replace(",", "."))
        k_val = float(key_str.replace(",", "."))
        return math.isclose(u_val, k_val, rel_tol=0.0, abs_tol=tol)
    except ValueError:
        return False


def grade_candidate_submission(
    sbd: str,
    ma_de: str,
    answers: dict[str, Any],
    answer_key: dict[str, Any],
    omr_sbd_filled: str | None = None,
    omr_made_filled: str | None = None,
    is_user: bool = False,
) -> dict[str, Any]:
    scoring = answer_key.get("scoring", {})
    p1_pts = float(scoring.get("part1_points_each", 0.25))
    p3_pts = float(scoring.get("part3_points_each", 0.5 if answer_key.get("subject") == "T12" else 0.25))
    prog_raw = scoring.get("part2_progressive", PART2_PROGRESSIVE_DEFAULT)
    prog_map = {int(k): float(v) for k, v in prog_raw.items()}

    warnings: list[str] = []
    if is_user:
        filled_sbd = (omr_sbd_filled or "").strip()
        filled_made = (omr_made_filled or "").strip()
        if not filled_sbd:
            warnings.append(f"Mục 7 (SBD): Chưa tô ô Số báo danh ({sbd})")
        elif filled_sbd != sbd:
            warnings.append(f"Mục 7 (SBD): Tô '{filled_sbd}' không khớp SBD được cấp '{sbd}'")

        if not filled_made:
            warnings.append(f"Mục 8 (Mã đề): Chưa tô ô Mã đề ({ma_de})")
        elif filled_made != ma_de:
            warnings.append(f"Mục 8 (Mã đề): Tô '{filled_made}' không khớp Mã đề bài thi '{ma_de}'")

    topic_stats: dict[str, dict[str, int]] = {}

    def _rec_topic(topic: str, is_ok: bool) -> None:
        st = topic_stats.setdefault(topic, {"correct": 0, "total": 0})
        st["total"] += 1
        if is_ok:
            st["correct"] += 1

    # part 1
    p1_user = answers.get("part1", {}) if isinstance(answers, dict) else {}
    p1_details: dict[str, dict[str, Any]] = {}
    score_p1 = 0.0
    p1_correct_count = 0

    for q_no in sorted(answer_key["part1"].keys(), key=lambda x: int(x)):
        k_info = answer_key["part1"][q_no]
        raw_choice = p1_user.get(q_no)
        if isinstance(raw_choice, str):
            selected = [raw_choice.upper()] if raw_choice.strip() else []
        elif isinstance(raw_choice, list):
            selected = [str(x).upper() for x in raw_choice if str(x).strip()]
        else:
            selected = []

        accepted = k_info.get("accepted_answers") or [k_info["answer"]]
        if len(selected) > 1:
            is_correct = False
            if is_user:
                warnings.append(f"Phần I Câu {q_no}: Tô {len(selected)} ô ({','.join(selected)}) -> 0đ")
        elif len(selected) == 1:
            is_correct = selected[0] in accepted
        else:
            is_correct = False

        pts = p1_pts if is_correct else 0.0
        score_p1 += pts
        if is_correct:
            p1_correct_count += 1
        _rec_topic(k_info["topic"], is_correct)

        p1_details[q_no] = {
            "id": k_info["id"],
            "selected": selected,
            "correct": k_info["answer"],
            "is_correct": is_correct,
            "points": round(pts, 4),
            "topic": k_info["topic"],
            "level": k_info.get("level", ""),
            "explanation": k_info.get("explanation", ""),
        }

    # part 2
    p2_user = answers.get("part2", {}) if isinstance(answers, dict) else {}
    p2_details: dict[str, dict[str, Any]] = {}
    score_p2 = 0.0
    p2_sub_correct_total = 0
    p2_sub_total = 0

    for q_no in sorted(answer_key["part2"].keys(), key=lambda x: int(x)):
        k_info = answer_key["part2"][q_no]
        u_q = p2_user.get(q_no, {})
        if not isinstance(u_q, dict):
            u_q = {}

        sub_results: dict[str, dict[str, Any]] = {}
        correct_subs = 0
        for sub_lbl in ["a", "b", "c", "d"]:
            sub_key = k_info["subitems"][sub_lbl]
            raw_val = u_q.get(sub_lbl)
            sel: str | None = None
            if isinstance(raw_val, str) and raw_val.strip():
                up = raw_val.strip().upper()
                if up in {"Đ", "D", "TRUE"}:
                    sel = "Đ"
                elif up in {"S", "FALSE"}:
                    sel = "S"

            is_ok = sel == sub_key["answer"]
            if is_ok:
                correct_subs += 1
                p2_sub_correct_total += 1
            p2_sub_total += 1
            _rec_topic(sub_key["topic"], is_ok)

            sub_results[sub_lbl] = {
                "selected": sel,
                "correct": sub_key["answer"],
                "is_correct": is_ok,
                "topic": sub_key["topic"],
                "level": sub_key.get("level", ""),
            }

        q_pts = prog_map.get(correct_subs, 0.0)
        score_p2 += q_pts
        p2_details[q_no] = {
            "id": k_info["id"],
            "correct_count": correct_subs,
            "points": round(q_pts, 4),
            "subitems": sub_results,
            "topic": k_info["topic"],
            "explanation": k_info.get("explanation", ""),
        }

    # part 3
    p3_user = answers.get("part3", {}) if isinstance(answers, dict) else {}
    p3_details: dict[str, dict[str, Any]] = {}
    score_p3 = 0.0
    p3_correct_count = 0

    for q_no in sorted(answer_key["part3"].keys(), key=lambda x: int(x)):
        k_info = answer_key["part3"][q_no]
        raw_val = p3_user.get(q_no, "")
        if isinstance(raw_val, list):
            norm_val, p3_warns = parse_part3_columns(raw_val)
        else:
            norm_val, p3_warns = normalize_part3_value(str(raw_val) if raw_val is not None else "")

        if is_user:
            for w in p3_warns:
                warnings.append(f"Phần III Câu {q_no}: {w}")

        is_valid_omr = len(p3_warns) == 0
        key_ans = k_info["answer"]
        is_correct = bool(norm_val) and is_valid_omr and _numeric_equal(norm_val, key_ans)

        pts = p3_pts if is_correct else 0.0
        score_p3 += pts
        if is_correct:
            p3_correct_count += 1
        _rec_topic(k_info["topic"], is_correct)

        p3_details[q_no] = {
            "id": k_info["id"],
            "input": norm_val,
            "correct": key_ans,
            "is_correct": is_correct,
            "omr_valid": is_valid_omr,
            "omr_warnings": p3_warns,
            "points": round(pts, 4),
            "topic": k_info["topic"],
            "level": k_info.get("level", ""),
            "explanation": k_info.get("explanation", ""),
        }

    total_score = round(score_p1 + score_p2 + score_p3, 2)
    topics_meta = answer_key.get("topics", {})
    topic_accuracy = {
        code: {
            "code": code,
            "name": topics_meta.get(code, code),
            "correct": st["correct"],
            "total": st["total"],
            "accuracy": round((st["correct"] / st["total"]) * 100.0, 1) if st["total"] else 0.0,
        }
        for code, st in sorted(topic_stats.items())
    }

    return {
        "sbd": sbd,
        "ma_de": ma_de,
        "score_p1": round(score_p1, 2),
        "score_p2": round(score_p2, 2),
        "score_p3": round(score_p3, 2),
        "total_score": total_score,
        "summary": {
            "p1_correct": p1_correct_count,
            "p1_total": len(answer_key["part1"]),
            "p2_sub_correct": p2_sub_correct_total,
            "p2_sub_total": p2_sub_total,
            "p3_correct": p3_correct_count,
            "p3_total": len(answer_key["part3"]),
        },
        "omr_warnings": warnings,
        "topic_accuracy": topic_accuracy,
        "details": {
            "part1": p1_details,
            "part2": p2_details,
            "part3": p3_details,
        },
    }


def grade_room_by_sbd(
    candidates: list[dict[str, Any]],
    variant_keys: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    # grade every candidate strictly in ascending sbd order
    ordered = sorted(candidates, key=lambda c: c["sbd"])
    graded_list: list[dict[str, Any]] = []

    for idx, cand in enumerate(ordered, start=1):
        ma_de = cand["ma_de"]
        key = variant_keys[ma_de]
        res = grade_candidate_submission(
            sbd=cand["sbd"],
            ma_de=ma_de,
            answers=cand.get("answers") or {},
            answer_key=key,
            omr_sbd_filled=cand.get("omr_sbd_filled"),
            omr_made_filled=cand.get("omr_made_filled"),
            is_user=bool(cand.get("is_user")),
        )
        graded_list.append(
            {
                "queue_order": idx,
                "sbd": cand["sbd"],
                "full_name": cand["full_name"],
                "class_name": cand.get("class_name", "12A1"),
                "seat_no": cand.get("seat_no", idx),
                "is_user": bool(cand.get("is_user")),
                "tier": cand.get("tier", "user"),
                "ma_de": ma_de,
                "omr_sbd_filled": cand.get("omr_sbd_filled", ""),
                "omr_made_filled": cand.get("omr_made_filled", ""),
                "score_p1": res["score_p1"],
                "score_p2": res["score_p2"],
                "score_p3": res["score_p3"],
                "total_score": res["total_score"],
                "summary": res["summary"],
                "omr_warnings": res["omr_warnings"],
                "topic_accuracy": res["topic_accuracy"],
                "details": res["details"],
            }
        )

    # compute competition rank (1, 2, 2, 4) by total_score desc, then part3 desc, part2 desc
    by_rank = sorted(
        graded_list,
        key=lambda x: (-x["total_score"], -x["score_p3"], -x["score_p2"], x["sbd"]),
    )
    prev_score: float | None = None
    current_rank = 0
    for pos, item in enumerate(by_rank, start=1):
        if prev_score is None or item["total_score"] < prev_score:
            current_rank = pos
            prev_score = item["total_score"]
        item["rank"] = current_rank

    scores = [g["total_score"] for g in graded_list]
    n = len(scores)
    mean_v = round(statistics.mean(scores), 2) if n else 0.0
    median_v = round(statistics.median(scores), 2) if n else 0.0
    stdev_v = round(statistics.pstdev(scores), 2) if n > 1 else 0.0
    max_v = round(max(scores), 2) if n else 0.0
    min_v = round(min(scores), 2) if n else 0.0

    # histogram bins 0..10 in 1.0 intervals
    histogram: list[dict[str, Any]] = []
    for b in range(10):
        lo = float(b)
        hi = float(b + 1)
        if b < 9:
            cnt = sum(1 for s in scores if lo <= s < hi)
            label = f"[{b}; {b+1})"
        else:
            cnt = sum(1 for s in scores if lo <= s <= 10.0)
            label = "[9; 10]"
        histogram.append({"label": label, "min": lo, "max": hi, "count": cnt})

    user_row = next((g for g in graded_list if g["is_user"]), None)
    percentile = 0.0
    if user_row and n > 0:
        percentile = round((user_row["rank"] / n) * 100.0, 1)

    return {
        "graded_by_sbd": graded_list,
        "ranked": by_rank,
        "user": user_row,
        "user_percentile": percentile,
        "stats": {
            "total_candidates": n,
            "mean": mean_v,
            "median": median_v,
            "stdev": stdev_v,
            "max": max_v,
            "min": min_v,
            "histogram": histogram,
        },
    }
