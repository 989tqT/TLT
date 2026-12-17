from __future__ import annotations

import random
from typing import Any

LAST_NAMES = [
    "Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ",
    "Đặng", "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý", "Trương", "Đinh", "Lưu",
]

MALE_MIDDLES = ["Minh", "Quốc", "Gia", "Đức", "Hoàng", "Tuấn", "Anh", "Thành", "Nhật", "Hữu", "Khánh", "Bảo"]
FEMALE_MIDDLES = ["Ngọc", "Thị", "Thanh", "Phương", "Khánh", "Minh", "Gia", "Bảo", "Thảo", "Hoài", "Tường", "Ánh"]

MALE_FIRSTS = [
    "Khang", "Huy", "Khoa", "Phúc", "Long", "Nam", "Quân", "Đạt", "Dũng", "Trung",
    "Hải", "Tài", "Thịnh", "An", "Bình", "Kiên", "Tùng", "Vinh", "Sơn", "Phong",
]
FEMALE_FIRSTS = [
    "Anh", "Linh", "Vy", "Nhi", "Ngân", "Trang", "Hân", "Thư", "Quỳnh", "My",
    "Châu", "Hà", "Yến", "Tâm", "Trâm", "Mai", "Lan", "Hương", "Phương", "Thảo",
]

# skill tier distribution: top 10%, good 35%, average 40%, weak 15%
TIER_PROFILES: dict[str, dict[str, float]] = {
    "excellent": {"p1": 0.94, "p2": 0.90, "p3": 0.85, "blank": 0.005},
    "good": {"p1": 0.82, "p2": 0.76, "p3": 0.62, "blank": 0.02},
    "average": {"p1": 0.64, "p2": 0.60, "p3": 0.36, "blank": 0.06},
    "weak": {"p1": 0.40, "p2": 0.45, "p3": 0.14, "blank": 0.14},
}


def _build_unique_vietnamese_name(used: set[str], rng: random.Random) -> tuple[str, str]:
    for _ in range(100):
        gender = rng.choice(["Nam", "Nữ"])
        last = rng.choice(LAST_NAMES)
        if gender == "Nam":
            name = f"{last} {rng.choice(MALE_MIDDLES)} {rng.choice(MALE_FIRSTS)}"
        else:
            name = f"{last} {rng.choice(FEMALE_MIDDLES)} {rng.choice(FEMALE_FIRSTS)}"
        if name not in used:
            used.add(name)
            return name, gender
    fallback = f"Nguyễn Minh Khôi {len(used) + 1}"
    used.add(fallback)
    return fallback, "Nam"


def _assign_tiers(count: int, rng: random.Random) -> list[str]:
    if count <= 0:
        return []
    n_exc = max(1, round(count * 0.10))
    n_good = max(1, round(count * 0.35))
    n_weak = max(1, round(count * 0.15))
    n_avg = max(0, count - n_exc - n_good - n_weak)
    tiers = (
        ["excellent"] * n_exc
        + ["good"] * n_good
        + ["average"] * n_avg
        + ["weak"] * n_weak
    )
    while len(tiers) < count:
        tiers.append("average")
    tiers = tiers[:count]
    rng.shuffle(tiers)
    return tiers


def _mutate_short_answer(correct: str, rng: random.Random) -> str:
    # produce plausible nearby numeric distractor <= 4 chars
    try:
        val = float(correct.replace(",", "."))
        factor = rng.choice([0.5, 2.0, 1.1, 0.9, -1.0])
        wrong = val * factor if val != 0 else rng.choice([1.0, 2.0, -1.0])
        if abs(wrong - round(wrong)) < 1e-6:
            cand = str(int(round(wrong)))
        else:
            cand = f"{wrong:.1f}".replace(".", ",")
        if len(cand) <= 4 and cand != correct:
            return cand
    except ValueError:
        pass
    for fallback in ["1", "2", "0,5", "10", "-1", "4"]:
        if fallback != correct:
            return fallback
    return "0"


def generate_bot_answers(
    answer_key: dict[str, Any],
    tier: str,
    rng: random.Random,
) -> dict[str, Any]:
    prof = TIER_PROFILES.get(tier, TIER_PROFILES["average"])
    # slight individual variance around tier mean
    jitter = rng.uniform(-0.06, 0.06)
    p1_acc = min(0.99, max(0.20, prof["p1"] + jitter))
    p2_acc = min(0.98, max(0.30, prof["p2"] + jitter))
    p3_acc = min(0.95, max(0.05, prof["p3"] + jitter))
    blank_rate = prof["blank"]

    p1_ans: dict[str, list[str]] = {}
    for q_no, q_info in answer_key["part1"].items():
        if rng.random() < blank_rate:
            p1_ans[q_no] = []
        elif rng.random() < p1_acc:
            p1_ans[q_no] = [q_info["answer"]]
        else:
            wrong_opts = [o for o in ["A", "B", "C", "D"] if o != q_info["answer"]]
            p1_ans[q_no] = [rng.choice(wrong_opts)]

    p2_ans: dict[str, dict[str, str | None]] = {}
    for q_no, q_info in answer_key["part2"].items():
        p2_ans[q_no] = {}
        for sub_lbl, sub_info in q_info["subitems"].items():
            if rng.random() < blank_rate * 0.7:
                p2_ans[q_no][sub_lbl] = None
            elif rng.random() < p2_acc:
                p2_ans[q_no][sub_lbl] = sub_info["answer"]
            else:
                p2_ans[q_no][sub_lbl] = "S" if sub_info["answer"] == "Đ" else "Đ"

    p3_ans: dict[str, str] = {}
    for q_no, q_info in answer_key["part3"].items():
        if rng.random() < blank_rate * 1.5:
            p3_ans[q_no] = ""
        elif rng.random() < p3_acc:
            p3_ans[q_no] = q_info["answer"]
        else:
            p3_ans[q_no] = _mutate_short_answer(q_info["answer"], rng)

    return {"part1": p1_ans, "part2": p2_ans, "part3": p3_ans}


def build_room_roster(
    user_profile: dict[str, str],
    variant_keys: dict[str, dict[str, Any]],
    started_at: float,
    ends_at: float,
    bot_count: int | None = None,
    rng: random.Random | None = None,
) -> list[dict[str, Any]]:
    # generate 0..1000 bots + 1 real user with unique sequential 6-digit sbd
    r = rng or random.Random()
    n_bots = bot_count if bot_count is not None else r.randint(24, 42)
    n_bots = max(0, min(1000, n_bots))
    total = n_bots + 1

    base_sbd = r.randint(20101, 28000)
    user_idx = r.randint(0, total - 1)

    ma_de_pool = sorted(variant_keys.keys())
    tiers = _assign_tiers(n_bots, r)
    user_name = str(user_profile.get("full_name", "") or "").strip()
    used_names: set[str] = {user_name} if user_name else set()

    duration = max(1.0, ends_at - started_at)
    roster: list[dict[str, Any]] = []
    tier_cursor = 0

    for idx in range(total):
        sbd = f"{base_sbd + idx:06d}"
        seat_no = idx + 1
        ma_de = ma_de_pool[idx % len(ma_de_pool)] if idx < len(ma_de_pool) else r.choice(ma_de_pool)

        if idx == user_idx:
            roster.append(
                {
                    "sbd": sbd,
                    "full_name": user_name,
                    "gender": str(user_profile.get("gender", "") or "").strip(),
                    "dob": str(user_profile.get("dob", "") or "").strip(),
                    "class_name": str(user_profile.get("class_name", "") or "").strip(),
                    "seat_no": seat_no,
                    "is_user": 1,
                    "tier": "user",
                    "ma_de": ma_de,
                    "planned_submit_at": ends_at,
                    "answers": {"part1": {}, "part2": {}, "part3": {}},
                    "omr_sbd_filled": "",
                    "omr_made_filled": "",
                }
            )
        else:
            tier = tiers[tier_cursor]
            tier_cursor += 1
            full_name, gender = _build_unique_vietnamese_name(used_names, r)
            dob = f"{r.randint(1, 28):02d}/{r.randint(1, 12):02d}/2009"
            class_name = f"12A{r.randint(1, 12)}"
            # ~55% bots submit between 66% and 98% of exam duration; ~45% submit right at bell
            if r.random() < 0.55:
                frac = r.uniform(0.66, 0.98)
                planned_submit = started_at + duration * frac
            else:
                planned_submit = ends_at
            answers = generate_bot_answers(variant_keys[ma_de], tier, r)
            roster.append(
                {
                    "sbd": sbd,
                    "full_name": full_name,
                    "gender": gender,
                    "dob": dob,
                    "class_name": class_name,
                    "seat_no": seat_no,
                    "is_user": 0,
                    "tier": tier,
                    "ma_de": ma_de,
                    "planned_submit_at": planned_submit,
                    "answers": answers,
                    "omr_sbd_filled": sbd,
                    "omr_made_filled": ma_de,
                }
            )

    roster.sort(key=lambda c: c["sbd"])
    return roster
