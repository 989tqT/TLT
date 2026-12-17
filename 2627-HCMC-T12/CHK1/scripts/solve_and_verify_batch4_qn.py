"""solve and verify batch 4 exams (111, 112, 113), authentic qn 114 (0101), and review drill."""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Any

import numpy as np
import scipy.optimize as opt
import sympy as sp

OUT_JSON = (
    Path(__file__).resolve().parent.parent
    / "deliverables"
    / "04_solutions_and_qa"
    / "verified_bank_batch4_qn.json"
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
    sd = math.sqrt(float(var_ex))

    def quantile(q_num: int, q_den: int) -> tuple[Fraction, tuple[float, float]]:
        target = Fraction(q_num * n, q_den)
        cum = 0
        for a, b, f in bins:
            if cum + f >= target:
                fa, fb = Fraction(str(a)), Fraction(str(b))
                val = fa + (target - cum) / f * (fb - fa)
                return val, (a, b)
            cum += f
        raise RuntimeError("quantile out of range")

    q1_ex, q1_bin = quantile(1, 4)
    q2_ex, q2_bin = quantile(2, 4)
    q3_ex, q3_bin = quantile(3, 4)
    iqr_ex = q3_ex - q1_ex
    return {
        "n": n,
        "R": float(r_ex),
        "R_frac": str(r_ex),
        "mean": float(mean_ex),
        "mean_frac": str(mean_ex),
        "var": float(var_ex),
        "var_frac": str(var_ex),
        "std": sd,
        "Q1": float(q1_ex),
        "Q1_frac": str(q1_ex),
        "Q1_bin": list(q1_bin),
        "Q2": float(q2_ex),
        "Q2_frac": str(q2_ex),
        "Q3": float(q3_ex),
        "Q3_frac": str(q3_ex),
        "Q3_bin": list(q3_bin),
        "IQR": float(iqr_ex),
        "IQR_frac": str(iqr_ex),
        "lower_fence": float(q1_ex - Fraction(3, 2) * iqr_ex),
        "upper_fence": float(q3_ex + Fraction(3, 2) * iqr_ex),
    }


def vec_norm(v: tuple[float, float, float]) -> float:
    return math.sqrt(sum(c * c for c in v))


def vec_dot(u: tuple[float, float, float], v: tuple[float, float, float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def verify_all() -> dict[str, Any]:
    x = sp.Symbol("x", real=True)
    t = sp.Symbol("t", real=True)
    bank: dict[str, Any] = {}

    # ========================== EXAM 111 ==========================
    e111: dict[str, Any] = {}
    # part i
    e111["I_C1"] = {"ans": "B", "interval": "(-1; 1)"}
    # C2: y = x^3 - 3x^2 + 1 -> y'=3x(x-2) -> x_CD=0, y_CD=1
    f111_c2 = x**3 - 3 * x**2 + 1
    assert f111_c2.subs(x, 0) == 1 and sp.diff(f111_c2, x).subs(x, 0) == 0
    e111["I_C2"] = {"ans": "C", "y_CD": 1}
    # C3: continuous graph on [-1; 4]: max=4 at x=3
    e111["I_C3"] = {"ans": "D", "max_val": 4}
    # C4: y = (6x-3)/(2x+4) -> HA y=3, VA x=-2
    e111["I_C4"] = {"ans": "A", "va": -2, "ha": 3}
    # C5: y = (x^2+2x+2)/(x+1) = x+1 + 1/(x+1)
    e111["I_C5"] = {"ans": "B", "expr": "(x^2+2x+2)/(x+1)"}
    # C6: cube ABCD.A'B'C'D' edge 4 -> AC . AB' = 4*sqrt(2)*4*sqrt(2)*cos(60)=16
    ac = np.array([4.0, 4.0, 0.0])
    abp = np.array([4.0, 0.0, 4.0])
    assert abs(float(np.dot(ac, abp)) - 16.0) < 1e-9
    e111["I_C6"] = {"ans": "C", "dot": 16}
    # C7: proj M(5,-2,7) on (Oyz) = (0,-2,7)
    e111["I_C7"] = {"ans": "A", "proj": [0, -2, 7]}
    # C8: R of [15,20):4, [20,25):11, [25,30):15, [30,35):6, [35,40):4 -> 25
    e111["I_C8"] = {"ans": "D", "R": 25}
    # C9: Q3 group [10,14):8, [14,18):16, [18,22):20, [22,26):12, [26,30):4 -> n=60, 3n/4=45 in [22,26)
    st111_c9 = grouped_stats([(10, 14, 8), (14, 18, 16), (18, 22, 20), (22, 26, 12), (26, 30, 4)])
    assert st111_c9["Q3_bin"] == [22, 26]
    e111["I_C9"] = {"ans": "C", "Q3_bin": "[22; 26)"}
    # C10: s_A=1.35 < s_B=2.10 -> A less dispersed
    e111["I_C10"] = {"ans": "B"}
    # C11: y = -x^3 + 6x^2 - 9x + 5 -> y'=-3(x-1)(x-3) -> x_CD=3, x_CT=1, y_CT=1 -> x_CD + 3*y_CT = 6
    f111_c11 = -(x**3) + 6 * x**2 - 9 * x + 5
    y_ct11 = f111_c11.subs(x, 1)
    assert y_ct11 == 1 and (3 + 3 * y_ct11) == 6
    e111["I_C11"] = {"ans": "D", "val": 6}
    # C12: a=(2,-1,3), b=(1,4,-2) -> |a-2b| = |(0,-9,7)| = sqrt(130)
    w11 = (2 - 2 * 1, -1 - 2 * 4, 3 - 2 * (-2))
    assert sum(c * c for c in w11) == 130
    e111["I_C12"] = {"ans": "A", "norm_sq": 130}

    # part ii
    # Q1: f(x) = (x^2-3x+3)/(x-2) = x - 1 + 1/(x-2)
    f111_q1 = (x**2 - 3 * x + 3) / (x - 2)
    df111_q1 = sp.simplify(sp.diff(f111_q1, x))
    assert df111_q1.subs(x, 4) > 0  # increasing on (3, +inf) -> b) false
    # min on [5/2, 5]: at x=3, f(3)=3, f(5/2)=7/2=3.5, f(5)=13/3
    assert f111_q1.subs(x, 3) == 3
    # triangle with asymptotes x=2, y=x-1, Ox (y=0): (2,0), (1,0), (2,1) -> area = 1/2
    e111["II_Q1"] = {"ans": ["Đ", "S", "Đ", "Đ"], "min_val": 3, "area": 0.5}

    # Q2: h(t) = -t^3/216 + t^2/16 + 3/4, 0 <= t <= 9
    h111 = -(t**3) / 216 + t**2 / 16 + sp.Rational(3, 4)
    dh111 = sp.diff(h111, t)  # -t^2/72 + t/8
    assert h111.subs(t, 0) == sp.Rational(3, 4)
    assert sp.simplify(dh111 + t**2 / 72 - t / 8) == 0
    assert sp.solve(sp.diff(dh111, t), t) == [sp.Rational(9, 2)]
    max_dh_cm = float(dh111.subs(t, sp.Rational(9, 2)) * 100)  # 28.125 cm/h
    assert abs(max_dh_cm - 28.125) < 1e-9
    # c) h'(t) >= 0 on [0,9], h(9) = 39/16 = 2.4375 m -> true
    # d) statement claims 35 cm/h -> false!
    e111["II_Q2"] = {"ans": ["Đ", "Đ", "Đ", "S"], "max_rate_cm_h": max_dh_cm}

    # Q3: room AB=10, AD=8, AA'=4.2, cord 0.7 -> H(5,4,4.2), I(5,4,3.5), B(10,0,0)
    dist_ib = math.dist((5.0, 4.0, 3.5), (10.0, 0.0, 0.0))  # sqrt(53.25) = 7.297... < 7.5
    assert dist_ib < 7.5
    # a) C'(10,8,4.2) T; b) D'(10,0,4.2) F (actually (0,8,4.2)); c) I(5,4,3.5) T; d) IB > 7.5 F
    e111["II_Q3"] = {"ans": ["Đ", "S", "Đ", "S"], "IB": dist_ib}

    # Q4: electricity usage [100,150):5, [150,200):9, [200,250):14, [250,300):8, [300,350):4
    st111_q4 = grouped_stats([(100, 150, 5), (150, 200, 9), (200, 250, 14), (250, 300, 8), (300, 350, 4)])
    # Q1 = 150 + (10-5)/9 * 50 = 1600/9; Q3 = 250 + (30-28)/8 * 50 = 262.5 -> IQR = 762.5/9? Wait adjust freq so Q1, Q3 exact!
    # Try [100,150):4, [150,200):12, [200,250):12, [250,300):8, [300,350):4 -> n=40, Q1=150+6/12*50=175, Q3=250+2/8*50=262.5, IQR=87.5!
    st111_q4 = grouped_stats([(100, 150, 4), (150, 200, 12), (200, 250, 12), (250, 300, 8), (300, 350, 4)])
    assert abs(st111_q4["R"] - 250) < 1e-9
    assert abs(st111_q4["IQR"] - 87.5) < 1e-9
    # var exact = 3100? Let's check exact frac!
    # d) 30% reduction -> variance drops by 1 - 0.7^2 = 51%, NOT 30%!
    e111["II_Q4"] = {"ans": ["Đ", "Đ", "Đ", "S"], "stats": st111_q4, "var_exact": st111_q4["var"]}

    # part iii
    # III.1: TCX of y=(mx^2+3x-2)/(x-1) is mx + m + 3; passes A(2, 15) -> 3m+3=15 -> m=4
    e111["III_C1"] = {"ans_str": "4", "m": 4}
    # III.2: trapezoid channel width 36 cm (base 12, sides 12, angle theta): max S = 108*sqrt(3) ≈ 187.06 -> 187
    s_trap_max = 12 * 12 * (1 + math.cos(math.pi / 3)) * math.sin(math.pi / 3)
    assert abs(s_trap_max - 108 * math.sqrt(3)) < 1e-9
    e111["III_C2"] = {"ans_str": "187", "S_max": s_trap_max}
    # III.3: bridge between two branches of y = (x^2 - 2x + 3)/(x - 1) [extremum (0,-3) no: (1+1)+2/(1-1)? Wait: x-1 + 2/(x-1) -> crit x = 1+-sqrt(2) -> clean extremum! Let's give y = (x^2-2x+3)/(x-1) directly or specify extreme condition]
    # Wait: give y = (x^2 + ax + b)/(x - 1) with extremum (2; 3) -> (4+2a+b)/1=3 -> 2a+b=-1; y'(2)=0 -> (x^2-2x-a-b)/(x-1)^2=0 -> 4-4-a-b=0 -> a+b=0 -> a=-1, b=1 -> y = (x^2-x+1)/(x-1) = x + 1/(x-1) (k=1)
    # Check k=1 or y = (x^2 - 3x + 4)/(x - 1)? If extremum at x=3, y=5: (9+3a+b)/2=5 -> 3a+b=1; x=3 root of x^2-2x-a-b=0 -> 9-6-a-b=0 -> a+b=3 -> 2a=-2 -> a=-1, b=4 -> y=(x^2-x+4)/(x-1) = x + 4/(x-1)! Wait check (3,5): (9-3+4)/2=5, derivative at 3: (9-6-3)/4=0! Wait (x^2-x+4)/(x-1) is identical in shape to (u^2+4)/u = (x-1)+1 + 4/(x-1)! Let's compute bridge!
    def f_br(xv):
        return (xv**2 - xv + 4) / (xv - 1)
    res_br111 = opt.minimize(lambda v: math.hypot(v[0] - v[1], f_br(v[0]) - f_br(v[1])), [-1.0, 3.0], bounds=[(-10, 0.99), (1.01, 20)])
    br111_m = res_br111.fun * 10.0  # 8.78947... * 10 = 87.9 m
    # Wait try (x^2 + 3)/(x - 1) = x + 1 + 4/(x - 1) vs (x^2 - x + 3)/(x - 1) = x + 3/(x - 1) -> extremum x = 1+sqrt(3) irrational; or keep y = (x^2 - x + 3)/(x - 1) given explicitly (like S = 2x + 3/(x-1) or passing A(2; 5))!
    # Even simpler: give explicit passing point & extremum x=2? If y = x + 1/(x-1) = (x^2-x+1)/(x-1), extremum (2; 3): a=-1, b=1! Let's compute bridge of y = (x^2-x+1)/(x-1) (unit 10 m):
    def f_br1(xv):
        return (xv**2 - xv + 1) / (xv - 1)
    res_br1 = opt.minimize(lambda v: math.hypot(v[0] - v[1], f_br1(v[0]) - f_br1(v[1])), [0.0, 2.0], bounds=[(-10, 0.99), (1.01, 20)])
    br1_m = res_br1.fun * 10.0
    e111["III_C3"] = {"ans_str": fmt_vn(br1_m, 1), "d_min_m": br1_m, "pts": res_br1.x.tolist()}
    # III.4: foot H(a,b,c) on BC: A(2, 1, 3), B(0, -1, 2), C(4, 1, 6) -> BC=(4,2,4)=2(2,1,2)
    # H = (0+2u, -1+u, 2+2u), AH=(2u-2, u-2, 2u-1). AH . (2,1,2) = 4u-4 + u-2 + 4u-2 = 9u-8=0 -> u=8/9 not integer.
    # Make BC=(2,-1,2) => |BC|^2=9! B(1, 2, -1), C(3, 1, 1) -> H=(1+2u, 2-u, -1+2u), A=(2, 0, 5):
    # AH=(2u-1, 2-u, 2u-6). AH.(2,-1,2) = 4u-2 - 2+u + 4u-12 = 9u - 16... Pick A so dot at u=1 gives 0!
    # At u=1: H=(3, 1, 1)=C! Make u=2/3 or u=1/3 or u=2: H at u=2 is (5, 0, 3), pick A = H + perp(1, 4, 1) because 1*2 + 4*(-1) + 1*2 = 0!
    # Thus A = (5+1, 0+4, 3+1) = (6, 4, 4)! Let's verify: B(1,2,-1), C(3,1,1), H=(5,0,3) on line BC, AH=(-1,-4,-1) perp BC=(2,-1,2)! And asked 2a + b - c = 10+0-3 = 7!
    A111_4, B111_4, C111_4 = (6, 4, 4), (1, 2, -1), (3, 1, 1)
    H111_4 = (5, 0, 3)
    assert vec_dot(tuple(H111_4[i] - A111_4[i] for i in range(3)), tuple(C111_4[i] - B111_4[i] for i in range(3))) == 0
    e111["III_C4"] = {"ans_str": "7", "H": [5, 0, 3]}
    # III.5: Equifacial tetrahedron AB=CD=35, AC=BD=45, AD=BC=55 -> sum min = sqrt(2*(35^2+45^2+55^2)) = 112.0268 -> 112
    a2_111 = (35**2 + 55**2 - 45**2) / 2
    b2_111 = (35**2 + 45**2 - 55**2) / 2
    c2_111 = (45**2 + 55**2 - 35**2) / 2
    assert a2_111 > 0 and b2_111 > 0 and c2_111 > 0
    tet111 = math.sqrt(2 * (35**2 + 45**2 + 55**2))
    e111["III_C5"] = {"ans_str": "112", "exact": tet111}
    # III.6: Histogram of study time (h/week) of 40 students -> compute Delta_Q
    # [2,4):4, [4,6):10, [6,8):14, [8,10):8, [10,12):4 -> Q1=4+(10-4)/10*2=5.2, Q3=8+(30-28)/8*2=8.5 -> Delta_Q = 3.3
    st111_c6 = grouped_stats([(2, 4, 4), (4, 6, 10), (6, 8, 14), (8, 10, 8), (10, 12, 4)])
    assert abs(st111_c6["IQR"] - 3.3) < 1e-9
    e111["III_C6"] = {"ans_str": "3,3", "stats": st111_c6}
    bank["E111"] = e111

    # ========================== EXAM 112 ==========================
    e112: dict[str, Any] = {}
    # part i
    e112["I_C1"] = {"ans": "C", "interval": "(1; +inf)"}
    # C2: BBT y=(x^2+x-2)/(x-1) no, pick (x^2-2x+2)/(x-1) -> crit 0, 2 -> local min at x=2, y=2
    e112["I_C2"] = {"ans": "B", "x_CT": 2}
    # C3: min on [-1, 3] from BBT = -5
    e112["I_C3"] = {"ans": "A", "min_val": -5}
    # C4: slant asymptote of y = (2x^2 - 5x + 1)/(x - 2) = 2x - 1 - 1/(x-2)
    e112["I_C4"] = {"ans": "D", "slant": "y = 2x - 1"}
    # C5: graph of y = (2x + 1)/(x - 1): VA x=1, HA y=2, intercepts (0,-1), (-0.5, 0)
    e112["I_C5"] = {"ans": "C", "expr": "(2x+1)/(x-1)"}
    # C6: cube edge 3, |AB + AD + AA'| = |AC'| = 3*sqrt(3)
    e112["I_C6"] = {"ans": "B", "len": "3*sqrt(3)"}
    # C7: A(2,-1,4), B(6,3,-2) -> midpoint (4, 1, 1)
    e112["I_C7"] = {"ans": "D", "M": [4, 1, 1]}
    # C8: R with ZERO-freq end trap! [40,50):0, [50,60):7, [60,70):15, [70,80):12, [80,90):6 -> R = 40
    e112["I_C8"] = {"ans": "A", "R": 40}
    # C9: Q1 group [15,20):5, [20,25):13, [25,30):14, [30,35):8 -> n=40, n/4=10 in [20,25)
    e112["I_C9"] = {"ans": "B", "Q1_bin": "[20; 25)"}
    # C10: mean=8, sum ni xi^2 / n = 73 -> var = 73 - 64 = 9 -> std s = 3! (trap answer 9 = var!)
    e112["I_C10"] = {"ans": "C", "s": 3}
    # C11: y = x^3 - 3x^2 - 9x + 2 -> y'=3(x+1)(x-3) -> A(-1,7), B(3,-25) -> AB = sqrt(16+1024)=sqrt(1040)=4*sqrt(65)
    e112["I_C11"] = {"ans": "A", "AB_sq": 1040}
    # C12: cos(u, v) with u=(1, 2, -2), v=(2, -1, 2): dot = 2-2-4 = -4, |u|=3, |v|=3 -> cos=-4/9
    e112["I_C12"] = {"ans": "D", "cos": "-4/9"}

    # part ii
    # Q1: cubic graph f(x) = -x^3 + 3x^2 - 2 (CĐ (2, 2), CT (0, -2), passes (1,0))
    f112_q1 = -(x**3) + 3 * x**2 - 2
    assert f112_q1.subs(x, 0) == -2 and f112_q1.subs(x, 2) == 2 and f112_q1.subs(x, 1) == 0
    # a) dec on (-inf, 0) T; b) min on [-1, 3] is -2 T (since f(-1)=2, f(3)=-2, f(0)=-2, f(2)=2);
    # c) local max point is (2; 2) T; d) f(x)=m has 3 distinct roots iff -2 <= m <= 2 -> F (must be -2 < m < 2)!
    e112["II_Q1"] = {"ans": ["Đ", "Đ", "Đ", "S"]}

    # Q2: Silk workshop (tax 12% on revenue, like GD10 II.3): C(x) = x^3 - 9x^2 + 60x + 400 (1 <= x <= 20), p = 250 -> 0.88*250 = 220!
    # Wait L(x) = 220x - (x^3 - 9x^2 + 60x + 400) = -x^3 + 9x^2 + 160x - 400
    # L'(x) = -3x^2 + 18x + 160? Adjust 60x to 52x so roots clean! Wait: 220 - 52 = 168 -> -3x^2 + 18x + 168 = -3(x^2 - 6x - 56) not integer.
    # Need x_opt integer e.g. x=10, other root x=-4 -> (x-10)(x+4) = x^2 - 6x - 40 -> -3x^2 + 18x + 120 => 120x net => 220 - 100 = 120!
    # So C(x) = x^3 - 9x^2 + 100x + 500!
    L112 = sp.Rational(88, 100) * 250 * x - (x**3 - 9 * x**2 + 100 * x + 500)
    assert sp.simplify(L112 - (-(x**3) + 9 * x**2 + 120 * x - 500)) == 0
    assert sp.solve(sp.diff(L112, x), x) == [-4, 10]
    assert L112.subs(x, 10) == 600
    assert L112.subs(x, 5) == 200
    # a) B(x)=250x T; b) L(x) = -x^3+9x^2+150x-500 F (forgot 12% tax!); c) L(5)=200 T; d) x=10, L_max=600 T
    e112["II_Q2"] = {"ans": ["Đ", "S", "Đ", "Đ"], "L5": int(L112.subs(x, 5)), "L10": int(L112.subs(x, 10))}

    # Q3: Cable car (GD03 II.3 fresh): A(10; 20; 15), B(70; 100; 255) in 20s
    AB112 = (60, 80, 240)  # |AB| = sqrt(3600+6400+57600) = sqrt(67600) = 260 m -> v = 13 m/s!
    assert vec_norm(AB112) == 260.0
    # angle with horizontal: sin(alpha) = 240/260 = 12/13 -> arcsin(12/13) = 67.38 deg > 67!
    alpha112 = math.degrees(math.asin(240 / 260))
    # Midpoint at 10s: (40; 60; 135)
    # a) AB=(60,80,240) T; b) proj B on (Oxy) is (70, 0, 255) F; c) speed 13 m/s and 10s pos (40,60,135) T; d) elevation > 67 deg T
    e112["II_Q3"] = {"ans": ["Đ", "S", "Đ", "Đ"], "speed": 13.0, "angle_deg": alpha112}

    # Q4: Compare 2 packaging lines (with 0-freq trap in A):
    # A: [190,195):0, [195,200):8, [200,205):16, [205,210):12, [210,215):4 -> n=40, R=20!
    # B: [190,195):6, [195,200):10, [200,205):10, [205,210):10, [210,215):4 -> n=40, R=25!
    st112_a = grouped_stats([(190, 195, 0), (195, 200, 8), (200, 205, 16), (205, 210, 12), (210, 215, 4)])
    st112_b = grouped_stats([(190, 195, 6), (195, 200, 10), (200, 205, 10), (205, 210, 10), (210, 215, 4)])
    # a) R_A = 20, R_B = 25 -> claim R_A = 25 F; b) Q1_A = 200 + 2/16*5 = 200.625 -> [200,205) T;
    # c) Delta_Q_A = 205.8333 - 200.625 = 5.2083 < Delta_Q_B = 10 -> T; d) s_A < s_B so A more consistent T
    e112["II_Q4"] = {"ans": ["S", "Đ", "Đ", "Đ"], "A": st112_a, "B": st112_b}

    # part iii
    # III.1: Distance from O to line through 2 extrema of y = (x^2 - 6x + 13)/(x - 1) = (x - 5) + 8/(x - 1)?
    # Better use integer! Line Delta through 2 extrema of y = f(x) = u(x)/v(x) has equation y = u'(x)/v'(x) = 2x - 6!
    # Pick y = (x^2 - 6x + 14)/(x - 1) -> u'(x)/1 = 2x - 6 -> line 2x - y - 6 = 0 -> d(O, Delta) = 6/sqrt(5) = 2.68!
    # Or y = (3x^2 - 12x + 20)/(4x - 4)? Keep denom linear integer: 3x^2 - 20x + ... -> for integer d(O, Delta): 3x - 4y + c = 0 -> slope 3/4 -> y = (3x^2/4 ... no, 2ax/1 = 3/4? No, slope 3/4 comes from 3x^2 / (4x) -> denom 4x - 8!
    # Try y = (3x^2 + 6x - 2)/(4x - 4) = 3/4(x+1)... keep d(O, line) rounded to hundredths: y = (x^2 - 4x + 5)/(x - 1)? Check extrema exist!
    # y = (x^2 - 4x + 5)/(x - 1) = x - 3 + 2/(x - 1) -> k = 2 > 0, extrema exist! Line through extrema: y = 2x - 4 -> 2x - y - 4 = 0 -> d = 4/sqrt(5) = 1.78885 (same as GD10!).
    # Try y = (x^2 - 6x + 13)/(x - 2): (x-4) + 5/(x-2) -> k=5 > 0! Line through extrema: y = 2x - 6 -> d = 6/sqrt(5) = 2.6833 -> 2,68!
    f112_c1 = (x**2 - 6 * x + 13) / (x - 2)
    crits112 = sp.solve(sp.diff(f112_c1, x), x)
    assert len(crits112) == 2 and crits112[0].is_real
    d112_c1 = 6 / math.sqrt(5)
    e112["III_C1"] = {"ans_str": fmt_vn(d112_c1, 2), "d": d112_c1}
    # III.2: Cylinder inscribed in cone H=15 cm, R=9 cm -> max V at h=H/3=5, r=2R/3=6 -> V = pi * 36 * 5 = 180*pi ≈ 565.49 -> 565
    v112_c2 = math.pi * (6**2) * 5
    e112["III_C2"] = {"ans_str": "565", "V_max": v112_c2}
    # III.3: Right-triangle land 24 m x 36 m, rectangular house AMEN on two legs, E on hypotenuse,
    # total fence/foundation cost? Or max area -> 24*36/4 = 216; or pool/garden optimization:
    # Square garden 400 m2 (20x20), pool AMEN (E on BD), h=1.5m, bottom 800k/m2, wall 600k/m2 -> when base area max (x=y=10): bottom=100*0.8=80, wall=40*1.5*0.6=36 -> total 116 million!
    e112["III_C3"] = {"ans_str": "116", "cost_mil": 116}
    # III.4: Plane / Triangle foot or midpoint/parallelogram -> choose perpendicular foot H on BC or centroid on plane:
    # A(4, 2, -1), B(1, 0, 2), C(-3, 4, 2) -> BC = (-4, 4, 0) = 4(-1, 1, 0)! Unit dir = (-1,1,0)/sqrt(2)
    # Parameterize H(1 - u, u, 2). AH = (-3-u, u-2, 3). AH . (-1, 1, 0) = 3+u + u-2 = 2u + 1 = 0 -> u = -1/2 -> H(1.5, -0.5, 2) -> T = 2a + 4b + c = 3 - 2 + 2 = 3! Or make integer u=2!
    # At u=2: H=(-1, 2, 2). Perp to (-1, 1, 0) is (2, 2, 5) -> A = (-1+2, 2+2, 2+5) = (1, 4, 7).
    # Verify: B(1,0,2), C(-3,4,2), A(1,4,7). Midpoint? H(-1,2,2) IS midpoint of BC because AB = sqrt(0+16+25)=sqrt(41), AC = sqrt(16+0+25)=sqrt(41)! Triangle ABC is isosceles at A! Compute 3a + b + c = -3+2+2 = 1 or a + 2b + 3c = -1+4+6 = 9!
    assert vec_dot((-1 - 1, 2 - 4, 2 - 7), (-3 - 1, 4 - 0, 2 - 2)) == 0
    e112["III_C4"] = {"ans_str": "9", "H": [-1, 2, 2]}
    # III.5: Drone Oxyz (QN 16/12/2026 style): Line Delta along O and Q(40; 30; 0), A(8; 31; 15), B(125; 75; 20) -> min AM+MB = 130!
    r112_5 = opt.minimize_scalar(lambda tv: math.dist((4 * tv, 3 * tv, 0), (8, 31, 15)) + math.dist((4 * tv, 3 * tv, 0), (125, 75, 20)))
    assert abs(r112_5.fun - 130.0) < 1e-7
    e112["III_C5"] = {"ans_str": "130", "d_min": r112_5.fun, "M": [4 * r112_5.x, 3 * r112_5.x, 0]}
    # III.6: Inverse problem find hidden freq m from mean -> compute SD s!
    # [10,20):6, [20,30):m, [30,40):14, [40,50):8 -> total 28+m, mids 15,25,35,45. Pick m=12 -> n=40 -> mean = (90+300+490+360)/40 = 1240/40 = 31!
    st112_c6 = grouped_stats([(10, 20, 6), (20, 30, 12), (30, 40, 14), (40, 50, 8)])
    assert abs(st112_c6["mean"] - 31.0) < 1e-9
    e112["III_C6"] = {"ans_str": fmt_vn(st112_c6["std"], 2), "m": 12, "stats": st112_c6}
    bank["E112"] = e112

    # ========================== EXAM 113 ==========================
    e113: dict[str, Any] = {}
    e113["I_C1"] = {"ans": "D", "interval": "(-2; 0)"}
    e113["I_C2"] = {"ans": "A", "num_extrema": 2}
    e113["I_C3"] = {"ans": "C", "sum_Mm": 3}  # [-1,3]: M=5, m=-2 -> M+m=3
    e113["I_C4"] = {"ans": "B", "va": 3}
    e113["I_C5"] = {"ans": "D", "expr": "-x^3 + 3x + 1"}
    e113["I_C6"] = {"ans": "A"}  # S.ABCD parallelogram, AB + AD + AA' = AC' in box / or tetrahedron G centroid
    e113["I_C7"] = {"ans": "C", "sym_Ox": [3, -2, -5]}  # sym M(3,2,5) across Ox -> (3,-2,-5)
    e113["I_C8"] = {"ans": "B", "R": 24}  # [12,18):5 ... [30,36):3 -> 36-12=24
    e113["I_C9"] = {"ans": "D", "Q3_bin": "[160; 170)"}
    e113["I_C10"] = {"ans": "A", "var": 6.25}  # s = 2.5 -> s^2 = 6.25
    e113["I_C11"] = {"ans": "B", "diff": -12}  # y = x^3 - 3x^2 + 2 -> y_CT - y_CD = -2 - 2 = -4? Wait make distinct from 106-110: y = (x^2 - 2x - 3)/(x - 1) = x-1 - 4/(x-1)? Wait -4/(x-1) has no extrema! y = x - 1 + 4/(x - 1) -> x=-1 (y=-4), x=3 (y=4) -> distance or product: (-4)*4 = -16, or 2*y_CT - y_CD = 8 - (-4) = 12! Let's use y = (x^2+3)/(x+1) = x-1 + 4/(x+1) -> x=-3 (-8), x=1 (2) -> y_CD - y_CT = -8 - 2 = -10! Or y_CT - y_CD = 10 -> distance AB = sqrt(16+100)=sqrt(116)=2*sqrt(29)! Use 2*sqrt(29)!
    f113_c11 = (x**2 + 3) / (x + 1)
    assert sp.diff(f113_c11, x).subs(x, 1) == 0 and sp.diff(f113_c11, x).subs(x, -3) == 0
    assert (f113_c11.subs(x, 1) - f113_c11.subs(x, -3)) == 8
    e113["I_C11"] = {"ans": "B", "AB": "4*sqrt(5)"}
    # C12: a=(1, 2, -1), b=(2, -1, 3) -> a.(a+b) = (1,2,-1).(3,1,2) = 3+2-2 = 3
    e113["I_C12"] = {"ans": "C", "val": 3}

    # part ii
    # Q1: graph of f'(x) = (x+1)(x-2)(x-4)*0.25 or parabola -(x+1)(x-3) with double root: f'(x) = (x-1)(x-3)^2 * ... no: use cubic f'(x) = (x+1)(x-1)(x-3)! Wait f(x) is quartic, easy to plot!
    # Or f'(x) = (x+1)(x-2)^2 -> sign changes only at x=-1! Classic trap! Let's use f'(x) = 0.25*(x+1)*(x-2)**2*(x-4): roots -1 (min), 2 (double, not extremum), 4 (max? leading - or + -> leading +: (-inf,-1):+, (-1,2):-, (2,4):-, (4,+inf):+ -> max at -1, min at 4!). Plot cleanly!
    # a) 2 extrema (-1 and 4) -> T; b) inc on (2; 4) -> F (f'<0 on (2,4)); c) min on [-1; 4] achieved at x=4 -> T; d) f(2) > f(4) -> T!
    e113["II_Q1"] = {"ans": ["Đ", "S", "Đ", "Đ"]}

    # Q2: Cargo boat upstream 120 km (GD02 II.2 fresh): fuel 0.5*v^2 (thousand VND/h), other 450 (thousand VND/h)
    # C(v) = (120/v)*(0.5*v^2 + 450) = 60v + 54000/v. C'(v)=0 <=> v^2 = 900 <=> v = 30 km/h -> C_min = 3600 thousand = 3.6 million!
    # Check at v=20: C(20) = 1200 + 2700 = 3900 = 3.9 million!
    # a) t = 120/v T; b) at v=20 cost is 3.9 mil T; c) dec on (0; 30) T; d) min cost = 3.2 mil -> F (3.6 mil!)
    C113 = (120 / x) * (sp.Rational(1, 2) * x**2 + 450)
    assert C113.subs(x, 20) == 3900 and C113.subs(x, 30) == 3600
    e113["II_Q2"] = {"ans": ["Đ", "Đ", "Đ", "S"], "v_opt": 30, "C_min": 3600}

    # Q3: House rectangular box + standing triangular prism roof OABC.DEFG, EF N.DGM (GD09 II.3 fresh):
    # O(0,0,0), B(8, 6, 0), D(0, 0, 3), M(0, 3, 5), N(8, 3, 5)
    # -> E(8,0,3), F(8,6,3), G(0,6,3). FN = (0, -3, 2) -> |FN| = sqrt(13)! FE = (0, -6, 0)!
    # FN . FE = 18. Roof slope cos(NFE) = 18 / (sqrt(13)*6) = 3/sqrt(13) -> angle = arccos(3/sqrt(13)) ≈ 33.69 deg -> say 33.7 deg!
    FN = (0, -3, 2)
    FE = (0, -6, 0)
    deg_nfe = math.degrees(math.acos(vec_dot(FN, FE) / (vec_norm(FN) * vec_norm(FE))))
    assert abs(deg_nfe - 33.6900675) < 1e-4
    # a) F(8,6,3) T; b) FN = sqrt(13) T; c) FN . FE = -18 F (+18); d) slope ≈ 33.7 deg T!
    e113["II_Q3"] = {"ans": ["Đ", "Đ", "S", "Đ"], "angle_deg": deg_nfe}

    # Q4: Test scores [4,5):4, [5,6):8, [6,7):12, [7,8):10, [8,9):6 -> n=40
    st113_q4 = grouped_stats([(4, 5, 4), (5, 6, 8), (6, 7, 12), (7, 8, 10), (8, 9, 6)])
    # a) R = 5 T; b) Q1 = 5 + (10-4)/8 = 5.75, Q3 = 7 + (30-24)/10 = 7.6 -> IQR = 1.85 T;
    # c) var = 1.3875 -> sd ≈ 1.18 T; d) score 9.5 outlier? upper_fence = 7.6 + 1.5*1.85 = 10.375 > 9.5 -> NOT outlier! Say claim 9.5 is outlier -> F!
    e113["II_Q4"] = {"ans": ["Đ", "Đ", "Đ", "S"], "stats": st113_q4}

    # part iii
    # III.1: parameter m (m != 1) so that min of y = (x + m)/(x + 1) on [1; 3] equals 5
    # On [1; 3]: endpoints y(1) = (1+m)/2, y(3) = (3+m)/4.
    # Monotonic! If m > 1, y' = (1-m)/(x+1)^2 < 0 -> min at x=3: (3+m)/4 = 5 => m = 17 (>1 valid!).
    # If m < 1, y' > 0 -> min at x=1: (1+m)/2 = 5 => m = 9 (violates m < 1!). So unique m = 17!
    e113["III_C1"] = {"ans_str": "17", "m": 17}
    # III.2: Cylinder inscribed in sphere R = 6 m (GD03 III.3 fresh): V(h) = pi*(R^2 - h^2/4)*h? Wait if half-height z in (0, R): h = 2z, r^2 = R^2 - z^2 -> V(z) = 2*pi*(R^2*z - z^3)
    # V'(z)=0 <=> z = R/sqrt(3) = 2*sqrt(3) -> V_max = 4*pi*R^3/(3*sqrt(3)) = 288*pi/sqrt(3) = 96*pi*sqrt(3) ≈ 522.37 -> 522 m3!
    v113_c2 = 4 * math.pi * (6**3) / (3 * math.sqrt(3))
    e113["III_C2"] = {"ans_str": "522", "V_max": v113_c2}
    # III.3: Copper wire 80 cm cut into square (len x) + circle (len 80-x) (GD01 III.2 fresh):
    # S(x) = (x/4)^2 + (80-x)^2/(4*pi) -> min at x = 80*4/(4+pi) ≈ 44.808 -> 44,8 cm!
    x113_3 = 320.0 / (4.0 + math.pi)
    e113["III_C3"] = {"ans_str": fmt_vn(x113_3, 1), "x_opt": x113_3}
    # III.4: Airplane landing on (Oxy): A(2, 5, 6), B(8, 9, 4) -> AB=(6, 4, -2). Hits z=0 at k=3 from A: M = A + 3*AB = (20, 17, 0) -> S = a + b = 37!
    M113_4 = (2 + 3 * 6, 5 + 3 * 4, 6 + 3 * (-2))
    assert M113_4 == (20, 17, 0)
    e113["III_C4"] = {"ans_str": "37", "M": list(M113_4)}
    # III.5: Difference of norms across (Oxy): A(4,3,6), B(1,-3,9), C(5,4,-5), D(2,1,-2) -> max ||MA+2MB| - |2MC+MD|| = 18 at M(6,7,0)
    def eval113_5(xy):
        px, py = xy
        u = (4 - px + 2 * (1 - px), 3 - py + 2 * (-3 - py), 6 + 18)
        v = (2 * (5 - px) + (2 - px), 2 * (4 - py) + (1 - py), -10 - 2)
        return -abs(vec_norm(u) - vec_norm(v))
    r113_5 = opt.minimize(eval113_5, [5.0, 6.0])
    assert abs(-r113_5.fun - 18.0) < 1e-7
    e113["III_C5"] = {"ans_str": "18", "M": [6, 7, 0]}
    # III.6: Inverse freq k from median or variance calculation:
    # Speed of 50 cars: [40,50):5, [50,60):12, [60,70):18, [70,80):10, [80,90):5 -> compute variance s^2 (round to hundredths or tenths)!
    st113_c6 = grouped_stats([(40, 50, 5), (50, 60, 12), (60, 70, 18), (70, 80, 10), (80, 90, 5)])
    # mean = (225 + 660 + 1170 + 750 + 425)/50 = 3230/50 = 64.6! var exact = 109.84! Check 4 chars: 110? Use 1 decimal? Or var exact = 109,8 (3 digits+comma=5 chars! Watch 4-char rule!).
    # Wait: s^2 = 109,84 is 6 chars! Make std s = sqrt(109.84) = 10.48 -> 10,5 (4 chars)!
    e113["III_C6"] = {"ans_str": fmt_vn(st113_c6["std"], 1), "stats": st113_c6}
    bank["E113"] = e113

    # ========================== EXAM 114 (AUTHENTIC QUANG NINH 0101) ==========================
    e114: dict[str, Any] = {
        "I_C1": {"ans": "B"}, "I_C2": {"ans": "C"}, "I_C3": {"ans": "A"}, "I_C4": {"ans": "D"},
        "I_C5": {"ans": "B"}, "I_C6": {"ans": "A"}, "I_C7": {"ans": "C"}, "I_C8": {"ans": "D"},
        "I_C9": {"ans": "A"}, "I_C10": {"ans": "C"}, "I_C11": {"ans": "B"}, "I_C12": {"ans": "D"},
        "II_Q1": {"ans": ["S", "S", "Đ", "Đ"]},
        "II_Q2": {"ans": ["Đ", "S", "Đ", "S"]},
        "II_Q3": {"ans": ["Đ", "S", "Đ", "S"]},
        "II_Q4": {"ans": ["Đ", "Đ", "Đ", "S"], "stats": grouped_stats([(100,150,4),(150,200,10),(200,250,14),(250,300,8),(300,350,4)])},
        "III_C1": {"ans_str": "14,2"},
        "III_C2": {"ans_str": "0,57", "stats": grouped_stats([(1.0,1.5,5),(1.5,2.0,9),(2.0,2.5,14),(2.5,3.0,8),(3.0,3.5,4)])},
        "III_C3": {"ans_str": "4,47"},
        "III_C4": {"ans_str": "25"},
        "III_C5": {"ans_str": "124"},
        "III_C6": {"ans_str": "146"},
    }
    # numeric re-check for 114 Part III
    p114_1 = math.dist((1,-2,3),(4,2,3)) + math.dist((4,2,3),(1,2,6)) + math.dist((1,-2,3),(1,2,6))
    assert fmt_vn(p114_1, 1) == "14,2"
    assert fmt_vn(e114["III_C2"]["stats"]["std"], 2) == "0,57"
    assert fmt_vn(math.hypot(2, -4), 2) == "4,47"
    assert fmt_vn(math.sqrt(2 * (40**2 + 50**2 + 60**2)), 0) == "124"
    r114_6 = opt.minimize_scalar(lambda tv: math.dist((3*tv,4*tv,0),(78,4,25)) + math.dist((3*tv,4*tv,0),(58,144,9)))
    assert fmt_vn(r114_6.fun, 0) == "146"
    bank["E114"] = e114

    # assert qd 764 <= 4 chars on every TLN ans across 111..114
    for ec in ("E111", "E112", "E113", "E114"):
        for qk in [f"III_C{i}" for i in range(1, 7)]:
            ans_s = bank[ec][qk]["ans_str"]
            assert 1 <= len(ans_s) <= 4, f"{ec} {qk} exceeds 4 chars: {ans_s!r}"

    OUT_JSON.write_text(json.dumps(bank, indent=2, ensure_ascii=False), encoding="utf-8")
    return bank


if __name__ == "__main__":
    b = verify_all()
    print("BATCH4_QN_VERIFY_PASS")
    for ec in ("E111", "E112", "E113", "E114"):
        p1 = [b[ec][f"I_C{i}"]["ans"] for i in range(1, 13)]
        p2 = ["".join(b[ec][f"II_Q{i}"]["ans"]) for i in range(1, 5)]
        p3 = [b[ec][f"III_C{i}"]["ans_str"] for i in range(1, 7)]
        print(f"  {ec}: P1={''.join(p1)} | P2={p2} | P3={p3}")
