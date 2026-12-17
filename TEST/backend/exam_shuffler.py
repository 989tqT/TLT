from __future__ import annotations

import copy
import random
import re
from typing import Any

OPTION_LETTERS = ["A", "B", "C", "D"]
SUBITEM_LABELS = ["a", "b", "c", "d"]

# regex detecting option text that references another option letter or fixed image label (Hình A/B/C/D)
_OPT_CROSSREF_RE = re.compile(
    r"\b(?:cả\s+[a-d]|phương án\s+[a-d]|đáp án\s+[a-d]|[a-d]\s+và\s+[a-d]|tất cả\s+(?:các|đều)|hình\s+[a-d])\b",
    re.IGNORECASE,
)

# regex detecting part2 subitems that depend sequentially on an earlier subitem
_SUBITEM_DEP_RE = re.compile(
    r"\b(?:ý\s+[a-d]|câu\s+[a-d]|ở\s+trên|từ\s+kết\s+quả|khi\s+đó|sau\s+đó|suy\s+ra\s+từ)\b",
    re.IGNORECASE,
)


def generate_ma_de_codes(count: int, rng: random.Random | None = None) -> list[str]:
    if count < 1 or count > 899:
        raise ValueError("variant count must be in 1..899")
    r = rng or random.Random()
    chosen = r.sample(range(101, 1000), count)
    return [f"{c:03d}" for c in sorted(chosen)]


def _can_shuffle_options(options: list[dict[str, str]]) -> bool:
    for opt in options:
        if _OPT_CROSSREF_RE.search(opt.get("text", "")):
            return False
    return True


def _can_shuffle_subitems(subitems: list[dict[str, Any]]) -> bool:
    for sub in subitems:
        if _SUBITEM_DEP_RE.search(sub.get("text", "")):
            return False
    return True


def shuffle_exam_variant(
    base_exam: dict[str, Any],
    ma_de: str,
    seed: int | None = None,
    preserve_order: bool = False,
) -> tuple[dict[str, Any], dict[str, Any]]:
    # return (public_payload_without_answers, exact_answer_key_with_explanations)
    rng = random.Random(seed)
    exam_copy = copy.deepcopy(base_exam)

    p1_orig = exam_copy["part1"]
    if not preserve_order:
        rng.shuffle(p1_orig)

    public_p1: list[dict[str, Any]] = []
    key_p1: dict[str, dict[str, Any]] = {}

    for new_num, q in enumerate(p1_orig, start=1):
        opts = list(q["options"])
        orig_ans_letter = q["answer"]
        orig_accepted = list(q.get("accepted_answers") or [orig_ans_letter])
        correct_text = next(o["text"] for o in opts if o["label"] == orig_ans_letter)
        accepted_texts = {o["text"] for o in opts if o["label"] in orig_accepted}

        if not preserve_order and _can_shuffle_options(opts):
            rng.shuffle(opts)

        remapped_opts: list[dict[str, str]] = []
        new_ans_letter = ""
        new_accepted: list[str] = []
        for idx, opt in enumerate(opts):
            new_lbl = OPTION_LETTERS[idx]
            remapped_opts.append({"label": new_lbl, "text": opt["text"]})
            if opt["text"] == correct_text and not new_ans_letter:
                new_ans_letter = new_lbl
            if opt["text"] in accepted_texts:
                new_accepted.append(new_lbl)

        if not new_ans_letter:
            raise RuntimeError(f"failed to preserve correct answer during shuffle for {q['id']}")
        if new_ans_letter not in new_accepted:
            new_accepted.insert(0, new_ans_letter)

        public_p1.append(
            {
                "id": q["id"],
                "number": new_num,
                "orig_label": q.get("orig_label", f"C{new_num}"),
                "stem": q["stem"],
                "images": q["images"],
                "options": remapped_opts,
                "topic": q["topic"],
                "level": q["level"],
            }
        )
        raw_expl = q.get("explanation", "")
        if not raw_expl or re.fullmatch(r"Đáp án chuẩn:\s*[A-D]\.?", raw_expl.strip()):
            final_expl = f"Đáp án đúng: {new_ans_letter} ({correct_text})."
        else:
            final_expl = raw_expl

        key_p1[str(new_num)] = {
            "id": q["id"],
            "answer": new_ans_letter,
            "accepted_answers": new_accepted,
            "topic": q["topic"],
            "level": q["level"],
            "explanation": final_expl,
        }

    p2_orig = exam_copy["part2"]
    if not preserve_order:
        rng.shuffle(p2_orig)

    public_p2: list[dict[str, Any]] = []
    key_p2: dict[str, dict[str, Any]] = {}

    for new_num, q in enumerate(p2_orig, start=1):
        subs = list(q["subitems"])
        if not preserve_order and _can_shuffle_subitems(subs):
            rng.shuffle(subs)

        public_subs: list[dict[str, Any]] = []
        key_subs: dict[str, dict[str, Any]] = {}
        for idx, sub in enumerate(subs):
            new_lbl = SUBITEM_LABELS[idx]
            public_subs.append(
                {
                    "label": new_lbl,
                    "text": sub["text"],
                    "topic": sub["topic"],
                    "level": sub["level"],
                }
            )
            key_subs[new_lbl] = {
                "answer": sub["answer"],
                "topic": sub["topic"],
                "level": sub["level"],
            }

        public_p2.append(
            {
                "id": q["id"],
                "number": new_num,
                "orig_label": q.get("orig_label", f"II.{new_num}"),
                "stem": q["stem"],
                "images": q["images"],
                "subitems": public_subs,
                "topic": q["topic"],
            }
        )
        key_p2[str(new_num)] = {
            "id": q["id"],
            "subitems": key_subs,
            "topic": q["topic"],
            "explanation": q.get("explanation", ""),
        }

    p3_orig = exam_copy["part3"]
    if not preserve_order:
        rng.shuffle(p3_orig)

    public_p3: list[dict[str, Any]] = []
    key_p3: dict[str, dict[str, Any]] = {}

    for new_num, q in enumerate(p3_orig, start=1):
        public_p3.append(
            {
                "id": q["id"],
                "number": new_num,
                "orig_label": q.get("orig_label", f"III.{new_num}"),
                "stem": q["stem"],
                "images": q["images"],
                "topic": q["topic"],
                "level": q["level"],
            }
        )
        key_p3[str(new_num)] = {
            "id": q["id"],
            "answer": q["answer"],
            "topic": q["topic"],
            "level": q["level"],
            "explanation": q.get("explanation", ""),
        }

    public_payload = {
        "exam_id": exam_copy["exam_id"],
        "source_code": exam_copy["source_code"],
        "series": exam_copy.get("series", ""),
        "is_comprehensive": bool(exam_copy.get("is_comprehensive", False)),
        "is_mutated": bool(exam_copy.get("is_mutated", False)),
        "mutated_question_count": int(exam_copy.get("mutated_question_count", 0)),
        "source_pdf_name": exam_copy.get("source_pdf_name", ""),
        "source_pdf_url": exam_copy.get("source_pdf_url", ""),
        "exam_stamp": exam_copy.get("exam_stamp", f"{exam_copy['subject']}-CHK1-{ma_de}"),
        "ma_de": ma_de,
        "subject": exam_copy["subject"],
        "subject_name": exam_copy["subject_name"],
        "full_title": exam_copy["full_title"],
        "duration_minutes": exam_copy["duration_minutes"],
        "preamble": exam_copy["preamble"],
        "scoring": exam_copy["scoring"],
        "topics": exam_copy["topics"],
        "part1": public_p1,
        "part2": public_p2,
        "part3": public_p3,
    }

    answer_key = {
        "ma_de": ma_de,
        "subject": exam_copy["subject"],
        "scoring": exam_copy["scoring"],
        "topics": exam_copy["topics"],
        "part1": key_p1,
        "part2": key_p2,
        "part3": key_p3,
    }

    return public_payload, answer_key


def generate_room_variants(
    base_exam: dict[str, Any],
    variant_count: int = 6,
    rng: random.Random | None = None,
    preserve_order: bool = False,
) -> list[tuple[str, dict[str, Any], dict[str, Any]]]:
    r = rng or random.Random()
    codes = generate_ma_de_codes(variant_count, r)
    variants: list[tuple[str, dict[str, Any], dict[str, Any]]] = []
    for idx, code in enumerate(codes):
        seed = r.randint(1, 2**31 - 1)
        payload, key = shuffle_exam_variant(
            base_exam,
            code,
            seed=seed,
            preserve_order=preserve_order and idx == 0,
        )
        variants.append((code, payload, key))
    return variants
