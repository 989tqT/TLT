from fractions import Fraction
import json

# verify section score total
part_i = 12 * Fraction(1, 4)
part_ii = 4 * Fraction(1, 1)
part_iii = 6 * Fraction(1, 2)
assert part_i == Fraction(3, 1)
assert part_ii == Fraction(4, 1)
assert part_iii == Fraction(3, 1)
assert part_i + part_ii + part_iii == Fraction(10, 1)

# verify chapter score distribution from page 1
ch1_p1 = 6 * Fraction(1, 4) + 2 * Fraction(1, 1) + 3 * Fraction(1, 2)
ch2_p1 = 3 * Fraction(1, 4) + 1 * Fraction(1, 1) + 2 * Fraction(1, 2)
ch3_p1 = 3 * Fraction(1, 4) + 1 * Fraction(1, 1) + 1 * Fraction(1, 2)
assert ch1_p1 == Fraction(5, 1)
assert ch2_p1 == Fraction(11, 4)
assert ch3_p1 == Fraction(9, 4)
assert ch1_p1 + ch2_p1 + ch3_p1 == Fraction(10, 1)

# verify lesson proportion from section ii
lessons = {"Ch1": 24, "Ch2": 14, "Ch3": 12}
total_lessons = sum(lessons.values())
assert total_lessons == 50
lesson_pct = {k: Fraction(v, total_lessons) * 100 for k, v in lessons.items()}
assert lesson_pct == {"Ch1": 48, "Ch2": 28, "Ch3": 24}

# verify cognitive level breakdown under qd 764 progressive scoring
# scoring curve: 1->0.10, 2->0.25, 3->0.50, 4->1.00
qd764_curve = {0: Fraction(0), 1: Fraction(1, 10), 2: Fraction(1, 4), 3: Fraction(1, 2), 4: Fraction(1, 1)}
ds_questions = {
    "Q1": ["NB", "NB", "TH", "TH"],
    "Q2": ["NB", "NB", "TH", "VD"],
    "Q3": ["NB", "NB", "TH", "VD"],
    "Q4": ["NB", "NB", "TH", "TH"],
}
ds_marginal_pts = {"NB": Fraction(0), "TH": Fraction(0), "VD": Fraction(0), "VDC": Fraction(0)}
ds_counts = {"NB": 0, "TH": 0, "VD": 0, "VDC": 0}
for q, items in ds_questions.items():
    k = 0
    for lvl in items:
        k += 1
        ds_counts[lvl] += 1
        ds_marginal_pts[lvl] += qd764_curve[k] - qd764_curve[k - 1]

assert ds_counts == {"NB": 8, "TH": 6, "VD": 2, "VDC": 0}
assert ds_marginal_pts == {"NB": Fraction(1), "TH": Fraction(2), "VD": Fraction(1), "VDC": Fraction(0)}

# verify full question map across part i, ii, iii
part_i_items = [
    ("C1", "1.1", "NB"), ("C2", "1.1", "NB"), ("C11", "1.1", "TH"),
    ("C3", "1.2", "NB"), ("C4", "1.3", "NB"), ("C5", "1.4", "NB"),
    ("C6", "2.1", "NB"), ("C7", "2.2", "NB"), ("C12", "2.3", "TH"),
    ("C8", "3.1", "NB"), ("C9", "3.1", "NB"), ("C10", "3.2", "NB"),
]
part_iii_items = [
    ("C1", "Ch1", "TH"), ("C2", "Ch1", "VD"), ("C3", "Ch1", "VDC"),
    ("C4", "Ch2", "TH"), ("C5", "Ch2", "VDC"), ("C6", "Ch3", "TH"),
]

# check uniqueness of question id
assert sorted(int(q[0][1:]) for q in part_i_items) == list(range(1, 13))
assert sorted(int(q[0][1:]) for q in part_iii_items) == list(range(1, 7))

# aggregate total cognitive points and command count
cog_pts = {"NB": Fraction(0), "TH": Fraction(0), "VD": Fraction(0), "VDC": Fraction(0)}
cog_cmds = {"NB": 0, "TH": 0, "VD": 0, "VDC": 0}
for _, _, lvl in part_i_items:
    cog_pts[lvl] += Fraction(1, 4)
    cog_cmds[lvl] += 1
for lvl in cog_pts:
    cog_pts[lvl] += ds_marginal_pts[lvl]
    cog_cmds[lvl] += ds_counts[lvl]
for _, _, lvl in part_iii_items:
    cog_pts[lvl] += Fraction(1, 2)
    cog_cmds[lvl] += 1

assert cog_cmds == {"NB": 18, "TH": 11, "VD": 3, "VDC": 2}
assert sum(cog_cmds.values()) == 34
assert cog_pts == {"NB": Fraction(7, 2), "TH": Fraction(4), "VD": Fraction(3, 2), "VDC": Fraction(1)}
assert sum(cog_pts.values()) == Fraction(10)

# verify unit point totals and residual budget after part i
unit_totals = {
    "1.1": Fraction(7, 4), "1.2": Fraction(1), "1.3": Fraction(3, 4), "1.4": Fraction(3, 2),
    "2.1": Fraction(1, 2), "2.2": Fraction(5, 4), "2.3": Fraction(1),
    "3.1": Fraction(5, 4), "3.2": Fraction(1),
}
assert sum(unit_totals[u] for u in ["1.1", "1.2", "1.3", "1.4"]) == ch1_p1
assert sum(unit_totals[u] for u in ["2.1", "2.2", "2.3"]) == ch2_p1
assert sum(unit_totals[u] for u in ["3.1", "3.2"]) == ch3_p1
assert sum(unit_totals.values()) == Fraction(10)

unit_tn = {u: Fraction(0) for u in unit_totals}
for _, u, _ in part_i_items:
    unit_tn[u] += Fraction(1, 4)
unit_residual = {u: unit_totals[u] - unit_tn[u] for u in unit_totals}

# check chapter ii constraint under both scoring interpretation
# marginal model requires 2.3 to hold 3d(0.50) + c5(0.50) = 1.00 > 0.75 residual
ch2_marginal_conflict = (Fraction(1, 2) + Fraction(1, 2)) > unit_residual["2.3"]
# nominal 0.25 per ds sub-item model satisfies all chapter ii unit budgets
ch2_nominal_ok = (
    unit_residual["2.1"] == Fraction(1, 4)
    and unit_residual["2.2"] == Fraction(1, 4) * 2 + Fraction(1, 2)
    and unit_residual["2.3"] == Fraction(1, 4) + Fraction(1, 2)
)
assert ch2_marginal_conflict is True
assert ch2_nominal_ok is True

report = {
    "status": "PASS",
    "total_score": float(part_i + part_ii + part_iii),
    "total_commands": sum(cog_cmds.values()),
    "lessons_total": total_lessons,
    "cognitive_commands": cog_cmds,
    "cognitive_points": {k: float(v) for k, v in cog_pts.items()},
    "cognitive_pct": {k: float(v * 10) for k, v in cog_pts.items()},
    "unit_residual_after_part_i": {k: float(v) for k, v in unit_residual.items()},
    "ch2_marginal_vs_unit_table_conflict": ch2_marginal_conflict,
    "ch2_nominal_025_per_ds_item_consistent": ch2_nominal_ok,
}
print(json.dumps(report, indent=2))
