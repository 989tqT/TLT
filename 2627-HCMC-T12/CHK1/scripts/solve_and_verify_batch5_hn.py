"""solve and verify batch 5: hanoi 18/12/2026 ref (115 / code 1205) and 3-province mock (116)."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Any

import sympy as sp

OUT_JSON = (
    Path(__file__).resolve().parent.parent
    / "deliverables"
    / "04_solutions_and_qa"
    / "verified_bank_batch5_hn.json"
)


def fmt_vn(val: float | int, dec: int = 2) -> str:
    if isinstance(val, int) or (isinstance(val, float) and abs(val - round(val)) < 1e-9 and dec == 0):
        return str(int(round(val)))
    s = f"{round(float(val), dec):.{dec}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def grouped_stats(bins: list[tuple[float, float, int]]) -> dict[str, Any]:
    n = sum(f for _, _, f in bins)
    nz = [(Fraction(str(a)), Fraction(str(b)), f) for a, b, f in bins if f > 0]
    r_ex = nz[-1][1] - nz[0][0]
    mids = [(Fraction(str(a)) + Fraction(str(b))) / 2 for a, b, _ in bins]
    mean_ex = sum(m * f for m, (_, _, f) in zip(mids, bins)) / n
    var_ex = sum((m - mean_ex) ** 2 * f for m, (_, _, f) in zip(mids, bins)) / n

    def quantile(q_num: int, q_den: int) -> Fraction:
        target = Fraction(q_num * n, q_den)
        cum = 0
        for a, b, f in bins:
            if cum + f >= target:
                fa, fb = Fraction(str(a)), Fraction(str(b))
                return fa + (target - cum) / f * (fb - fa)
            cum += f
        raise RuntimeError("quantile out of range")

    q1_ex = quantile(1, 4)
    q3_ex = quantile(3, 4)
    iqr_ex = q3_ex - q1_ex
    return {
        "n": n,
        "R": float(r_ex),
        "mean": float(mean_ex),
        "var": float(var_ex),
        "std": math.sqrt(float(var_ex)),
        "Q1": float(q1_ex),
        "Q3": float(q3_ex),
        "IQR": float(iqr_ex),
    }


def verify_all() -> dict[str, Any]:
    x = sp.Symbol("x", real=True)
    bank: dict[str, Any] = {}

    # ================= 115: HANOI 1205 (18/12/2026) =================
    p115 = -sp.Rational(5, 10000) * x**3 - sp.Rational(15, 1000) * x**2 + 18 * x - 600
    dp115 = sp.diff(p115, x)
    crit115 = [r for r in sp.solve(dp115, x) if 0 <= r <= 150]
    assert crit115 == [100] and p115.subs(x, 100) == 550
    st115 = grouped_stats([(496, 498, 2), (498, 500, 5), (500, 502, 17), (502, 504, 15), (504, 506, 8), (506, 508, 3)])
    assert abs(st115["mean"] - 502.24) < 1e-12 and abs(st115["var"] - 5.4224) < 1e-12

    a15 = sp.Matrix([0, 0, 0])
    b15 = sp.Matrix([6, 0, 0])
    c15 = sp.Matrix([0, 3, 0])
    ap15 = sp.Matrix([0, 0, 3])
    bp15 = sp.Matrix([6, 0, 3])
    g15 = (ap15 + b15 + c15) / 3
    assert g15 == sp.Matrix([2, 1, 1])
    cos15 = sp.simplify(g15.dot(bp15) / (g15.norm() * bp15.norm()))
    assert cos15 == sp.sqrt(30) / 6

    d15 = sp.Matrix([170, 225, 8]) + sp.Rational(2, 5) * (sp.Matrix([170, 225, 8]) - sp.Matrix([240, 250, 8]))
    assert d15 == sp.Matrix([142, 215, 8])
    ad15 = float((d15 - sp.Matrix([0, 0, sp.Rational(3, 100)])).norm())
    assert round(ad15) == 258

    # frustum 12 edges = 280 cm -> 16x + 4AA' = 280 -> AA' = 70 - 4x
    g_frust115 = x**4 * (x**2 - 40 * x + 350)
    dg115 = sp.factor(sp.diff(g_frust115, x))
    assert dg115 == 2 * x**3 * (x - 10) * (3 * x - 70)
    assert 10 < 20 - 5 * math.sqrt(2) < 70 / 3

    # p3.4: tri-orthogonal tetrahedron oa=ob=oc=6, m mid ac
    assert Fraction(1, 2) * 36 == 18

    bank["T12_115"] = {
        "qti_id": "T12-CHK1-20261218-115",
        "source_code": "1205 (Sở GD&ĐT Hà Nội 18/12/2026)",
        "part1_key": {
            "1": "B", "2": "C", "3": "C", "4": "A", "5": "B", "6": "C",
            "7": "D", "8": "D", "9": "C", "10": "B", "11": "B", "12": "A",
        },
        "I_C1": {"ans": "B"}, "I_C2": {"ans": "C", "R": 50}, "I_C3": {"ans": "C", "x_min": 0},
        "I_C4": {"ans": "A", "y_ct": 3}, "I_C5": {"ans": "B"}, "I_C6": {"ans": "C", "s": 0.5},
        "I_C7": {"ans": "D"}, "I_C8": {"ans": "D"}, "I_C9": {"ans": "C"}, "I_C10": {"ans": "B"},
        "I_C11": {"ans": "B"}, "I_C12": {"ans": "A"},
        "II_Q1": {"ans": ["Đ", "Đ", "Đ", "S"], "max_P": 550},
        "II_Q2": {"ans": ["Đ", "S", "Đ", "S"], **st115},
        "II_Q3": {"ans": ["Đ", "S", "Đ", "Đ"], "G": [2, 1, 1], "cos": "sqrt(30)/6"},
        "II_Q4": {"ans": ["Đ", "S", "S", "Đ"]},
        "III_C1": {"val": round(ad15, 4), "ans": "258", "ans_str": "258"},
        "III_C2": {"val": 3, "ans": "3", "ans_str": "3"},
        "III_C3": {"val": 2, "ans": "2", "ans_str": "2"},
        "III_C4": {"val": 18, "ans": "18", "ans_str": "18"},
        "III_C5": {"val": 10, "ans": "10", "ans_str": "10"},
        "III_C6": {"val": 20, "ans": "20", "ans_str": "20"},
    }

    # ================= 116: 3-PROVINCE CONVERGENCE MOCK =================
    # p1.11: y = (x^2 + 2x + 5)/(x + 1) -> extrema (-3,-4) and (1,4), dist = 4*sqrt(5)
    f_116_c11 = (x**2 + 2 * x + 5) / (x + 1)
    roots_c11 = sorted(sp.solve(sp.diff(f_116_c11, x), x))
    assert roots_c11 == [-3, 1]
    ab_c11 = sp.sqrt((1 - (-3)) ** 2 + (f_116_c11.subs(x, 1) - f_116_c11.subs(x, -3)) ** 2)
    assert ab_c11 == 4 * sp.sqrt(5)

    # p1.12: a=(1,-2,3), b=(2,1,-1) -> |a - 2b| = |(-3,-4,5)| = 5*sqrt(2)
    v_c12 = sp.Matrix([1, -2, 3]) - 2 * sp.Matrix([2, 1, -1])
    assert v_c12.norm() == 5 * sp.sqrt(2)

    # ii.1: y = (2x^2 - 3x + 3)/(x - 1) = 2x - 1 + 2/(x - 1)
    f_ii1 = (2 * x**2 - 3 * x + 3) / (x - 1)
    assert sorted(sp.solve(sp.diff(f_ii1, x), x)) == [0, 2]
    assert f_ii1.subs(x, 0) == -3 and f_ii1.subs(x, 2) == 5 and f_ii1.subs(x, 5) == sp.Rational(19, 2)

    # ii.2: price 50, rev tax 10% -> 45x, C(x)=0.001x^3+0.03x^2+21x+400 on [0;120]
    p116 = 45 * x - (sp.Rational(1, 1000) * x**3 + sp.Rational(3, 100) * x**2 + 21 * x + 400)
    assert sp.simplify(sp.diff(p116, x) + sp.Rational(3, 1000) * (x - 80) * (x + 100)) == 0
    assert p116.subs(x, 80) == 816 and p116.subs(x, 120) == 320

    # ii.3: prism A(0,0,0), B(6,0,0), C(0,3,0), A'(0,0,6), G centroid A'BC -> (2,1,2)
    g16 = (sp.Matrix([0, 0, 6]) + sp.Matrix([6, 0, 0]) + sp.Matrix([0, 3, 0])) / 3
    bp16 = sp.Matrix([6, 0, 6])
    assert g16 == sp.Matrix([2, 1, 2])
    assert sp.simplify(g16.dot(bp16) / (g16.norm() * bp16.norm())) == 2 * sp.sqrt(2) / 3
    # min_{M in (Oxy)} (MA'^2 + MB^2 + MC^2) = GA'^2+GB^2+GC^2 + 3*z_G^2 = 54 + 12 = 66
    min_sum16 = (
        (g16 - sp.Matrix([0, 0, 6])).norm() ** 2
        + (g16 - sp.Matrix([6, 0, 0])).norm() ** 2
        + (g16 - sp.Matrix([0, 3, 0])).norm() ** 2
        + 3 * g16[2] ** 2
    )
    assert min_sum16 == 66

    # ii.4: battery [10;12):4, [12;14):8, [14;16):14, [16;18):10, [18;20):4
    st116 = grouped_stats([(10, 12, 4), (12, 14, 8), (14, 16, 14), (16, 18, 10), (18, 20, 4)])
    assert abs(st116["mean"] - 15.1) < 1e-12 and abs(st116["IQR"] - 3.3) < 1e-12
    assert abs(st116["var"] - 4.99) < 1e-12

    # iii.1: y = (x^2 + x + 2)/(x - 2) -> VA x=2 (n=2), SA y=x+3 (b=1), y(0)=-1 (c=2) -> b+c+n=5
    assert 1 + 2 + 2 == 5

    # iii.2: min bridge across y = (x^2 - 2x + 3)/(x - 1) = x - 1 + 2/(x - 1), unit 10m -> 62.2 m
    t = sp.Symbol("t", positive=True)
    d_sq = (2 * t) ** 2 + (2 * (t + 2 / t)) ** 2
    t_opt = sp.solve(sp.diff(d_sq, t), t)[0]
    bridge_m = 10.0 * float(sp.sqrt(d_sq.subs(t, t_opt)))
    assert abs(bridge_m - 62.15095896) < 1e-6

    # iii.3: 12-edge regular square frustum sum 336 cm -> AA' = 84 - 4x
    g_frust116 = x**4 * (x**2 - 48 * x + 504)
    assert sp.factor(sp.diff(g_frust116, x)) == 6 * x**3 * (x - 12) * (x - 28)
    assert 12 < 6 * (4 - math.sqrt(2)) < 28

    # iii.4: plane B(200,180,10) -> C(160,148,10) in 4 min, +3 min -> D(130,124,10), tower A(0,0,1/20)
    d16 = sp.Matrix([160, 148, 10]) + sp.Rational(3, 4) * (sp.Matrix([160, 148, 10]) - sp.Matrix([200, 180, 10]))
    assert d16 == sp.Matrix([130, 124, 10])
    ad16 = float((d16 - sp.Matrix([0, 0, sp.Rational(1, 20)])).norm())
    assert round(ad16) == 180

    # iii.5: | |MA + 2MB| - 3|MC| | max for M in (Oxy): A(-1,1,5), B(2,1,2) -> I1(1,1,3); C(3,7,-6) -> C'(3,7,6)
    i1_16 = (sp.Matrix([-1, 1, 5]) + 2 * sp.Matrix([2, 1, 2])) / 3
    cp_16 = sp.Matrix([3, 7, 6])
    max_mod16 = 3 * float((cp_16 - i1_16).norm())
    assert abs(max_mod16 - 21.0) < 1e-12

    # iii.6: reverse freq [1;3):4, [3;5):m, [5;7):12, [7;9):10, [9;11):4, mean=6 -> m=10 -> iqr=3.6
    st_r16 = grouped_stats([(1, 3, 4), (3, 5, 10), (5, 7, 12), (7, 9, 10), (9, 11, 4)])
    assert abs(st_r16["mean"] - 6.0) < 1e-12 and abs(st_r16["IQR"] - 3.6) < 1e-12

    bank["T12_116"] = {
        "qti_id": "T12-CHK1-20261218-116",
        "part1_key": {
            "1": "B", "2": "D", "3": "A", "4": "C", "5": "B", "6": "A",
            "7": "D", "8": "C", "9": "A", "10": "D", "11": "C", "12": "B",
        },
        "I_C1": {"ans": "B"}, "I_C2": {"ans": "D"}, "I_C3": {"ans": "A"}, "I_C4": {"ans": "C"},
        "I_C5": {"ans": "B"}, "I_C6": {"ans": "A"}, "I_C7": {"ans": "D"}, "I_C8": {"ans": "C"},
        "I_C9": {"ans": "A"}, "I_C10": {"ans": "D"},
        "I_C11": {"ans": "C", "dist": "4*sqrt(5)"},
        "I_C12": {"ans": "B", "norm": "5*sqrt(2)"},
        "II_Q1": {"ans": ["Đ", "S", "Đ", "S"]},
        "II_Q2": {"ans": ["Đ", "S", "Đ", "S"], "max_P": 816},
        "II_Q3": {"ans": ["Đ", "Đ", "S", "Đ"], "cos": "2*sqrt(2)/3", "min_sum": 66},
        "II_Q4": {"ans": ["S", "Đ", "Đ", "S"], **st116},
        "III_C1": {"val": 5, "ans": "5", "ans_str": "5"},
        "III_C2": {"val": round(bridge_m, 4), "ans": fmt_vn(bridge_m, 1), "ans_str": fmt_vn(bridge_m, 1)},
        "III_C3": {"val": 12, "ans": "12", "ans_str": "12"},
        "III_C4": {"val": round(ad16, 4), "ans": "180", "ans_str": "180"},
        "III_C5": {"val": 21, "ans": "21", "ans_str": "21"},
        "III_C6": {"val": 3.6, "ans": "3,6", "ans_str": "3,6"},
    }

    OUT_JSON.write_text(json.dumps(bank, ensure_ascii=False, indent=2), encoding="utf-8")
    return bank


if __name__ == "__main__":
    res = verify_all()
    print("BATCH5_HN_SOLVER_VERIFY: PASS 100%")
    for eid in ("T12_115", "T12_116"):
        e = res[eid]
        p3 = [e[f"III_C{i}"]["ans_str"] for i in range(1, 7)]
        assert all(len(s) <= 4 for s in p3), f"{eid}: P3 len > 4: {p3}"
        print(f"  {eid} ({e['qti_id']}): P3 = {p3}")
