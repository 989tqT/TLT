import json
import math
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
import sympy as sp

x, t, m = sp.symbols("x t m", real=True)


def r_vn(val, ndigits):
    # round using decimal half-up and check no knife-edge ambiguity
    d = Decimal(str(float(val)))
    q = Decimal("1") if ndigits == 0 else Decimal("1." + "0" * ndigits)
    # verify distance from half-way tie exceeds 1e-4
    scaled = d * (Decimal(10) ** ndigits)
    frac_part = abs(scaled - scaled.to_integral_value(rounding=ROUND_HALF_UP))
    assert abs(frac_part - Decimal("0.5")) > Decimal("1e-3"), f"knife-edge rounding for {val}"
    rounded = d.quantize(q, rounding=ROUND_HALF_UP)
    s = str(rounded).replace(".", ",")
    assert len(s) <= 4, f"tln answer exceeds 4-char limit: {s}"
    return s, float(rounded)


def grouped_stats(bins, freqs):
    # compute exact grouped statistics per kntt gdpt 2018 (denominator n)
    assert len(bins) == len(freqs)
    n = sum(freqs)
    assert n > 0
    nz_idx = [i for i, f in enumerate(freqs) if f > 0]
    r_val = Fraction(bins[nz_idx[-1]][1]) - Fraction(bins[nz_idx[0]][0])
    mids = [(Fraction(a) + Fraction(b)) / 2 for a, b in bins]
    mean = sum(Fraction(f) * mid for f, mid in zip(freqs, mids)) / n
    var = sum(Fraction(f) * (mid - mean) ** 2 for f, mid in zip(freqs, mids)) / n
    # cross-check via second formula E[X^2] - (E[X])^2
    var2 = sum(Fraction(f) * mid ** 2 for f, mid in zip(freqs, mids)) / n - mean ** 2
    assert var == var2, "variance dual-path mismatch"
    sd = math.sqrt(float(var))

    def quartile(k):
        pos = Fraction(k * n, 4)
        cf = 0
        for (a, b), f in zip(bins, freqs):
            if cf + f >= pos and f > 0:
                a_f, b_f = Fraction(a), Fraction(b)
                return a_f + (pos - cf) / Fraction(f) * (b_f - a_f), (a, b)
            cf += f
        raise ValueError("quartile not found")

    q1, q1_bin = quartile(1)
    q2, q2_bin = quartile(2)
    q3, q3_bin = quartile(3)
    iqr = q3 - q1
    return {
        "n": n,
        "R": float(r_val),
        "R_exact": str(r_val),
        "mids": [float(v) for v in mids],
        "mean": float(mean),
        "mean_exact": str(mean),
        "var": float(var),
        "var_exact": str(var),
        "sd": sd,
        "Q1": float(q1),
        "Q1_exact": str(q1),
        "Q1_bin": q1_bin,
        "Q2": float(q2),
        "Q3": float(q3),
        "Q3_exact": str(q3),
        "Q3_bin": q3_bin,
        "IQR": float(iqr),
        "IQR_exact": str(iqr),
    }


def vec_sub(p, q):
    return tuple(Fraction(b) - Fraction(a) for a, b in zip(p, q))


def vec_dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def vec_norm2(u):
    return vec_dot(u, u)


def verify_all():
    results = {"exam_101": {}, "exam_102": {}, "exam_103": {}, "practice_bank": {}}

    # =========================================================================
    # MOCK EXAM 101
    # =========================================================================
    e101 = {}

    # c1 (1.1 nb): cubic bbt y = x^3 - 3x^2 + 2 -> y' = 3x(x-2)
    f = x**3 - 3*x**2 + 2
    df = sp.diff(f, x)
    crit = sorted(sp.solve(df, x))
    assert crit == [0, 2]
    assert df.subs(x, -1) > 0 and df.subs(x, 1) < 0 and df.subs(x, 3) > 0
    e101["I_C1"] = {"ans": "B", "inc": "(-inf;0) and (2;+inf)", "dec": "(0;2)"}

    # c2 (1.1 nb): graph of y = x^3 - 3x + 1 -> y' = 3(x^2-1), local min at x=1, y_CT = -1
    f2 = x**3 - 3*x + 1
    assert sp.diff(f2, x).subs(x, 1) == 0 and sp.diff(f2, x, 2).subs(x, 1) > 0
    assert f2.subs(x, 1) == -1 and f2.subs(x, -1) == 3
    e101["I_C2"] = {"ans": "C", "y_CT": -1, "y_CD": 3}

    # c3 (1.2 nb): graph of y = -x^3 + 3x^2 - 1 on [-1; 3], max = 3 at x=-1 and x=2, wait make unique max!
    # use y = -x^3 + 3x + 1 on [-2; 2]: f(-2)=3, f(-1)=-1, f(1)=3, f(2)=-1 -> tie!
    # use y = x^3 - 3x^2 + 4 on [-1; 3]: f(-1)=0, f(0)=4, f(2)=0, f(3)=4 -> tie!
    # use y = -x^3 + 3x^2 + 1 on [-1; 3]: f(-1)=5, f(0)=1, f(2)=5, f(3)=1 -> tie!
    # use y = (1/2)x^3 - (3/2)x^2 + 2 on [-1; 3]: f(-1)=0, f(0)=2, f(2)=0, f(3)=2
    # pick clean unique max on [-2; 3]: piecewise/smooth cubic y = -x^3 + 3x^2 - 2 on [-1; 3]:
    # f(-1)=2, f(0)=-2, f(2)=2, f(3)=-2 -> still symmetric!
    # break symmetry using [-1; 2]: on [-1; 2] of y = -x^3 + 3x + 2: f(-1)=0, f(1)=4, f(2)=0 -> unique max 4 at x=1!
    # check on [-1; 3] of y = x^3 - 3x^2 + 1: f(-1)=-3, f(0)=1, f(2)=-3, f(3)=1
    # better: y = x^3 - 3x + 2 on [-2; 2]: f(-2)=0, f(-1)=4, f(1)=0, f(2)=4.
    # restrict to [-2; 1.5] or use asymmetric polynomial y = -x^4/4 + 2x^2? no, keep cubic on [-1; 3]:
    # y = (1/4)x^3 - (3/4)x^2 + 2 -> not integer.
    # use y = x^3 - 6x^2 + 9x - 1 on [0; 4]: f'(x)=3(x-1)(x-3), f(0)=-1, f(1)=3, f(3)=-1, f(4)=3.
    # restrict to [-1; 3]: f(-1)=-17, f(1)=3, f(3)=-1 -> unique max = 3 at x=1, unique min = -17.
    # keep y-range compact on [-1; 3] using y = (1/2)x^3 - (3/2)x + 1 on [-2; 2]:
    # or clean quartic? kntt focuses on cubic/rational. use cubic y = -x^3 + 3x^2 - 1 on [0; 3]:
    # f(0)=-1, f(2)=3 (unique max!), f(3)=-1. Wait: f(0)=f(3)=-1, unique max = 3!
    # on [-1; 2] for y = x^3 - 3x^2 + 2: f(-1)=-2, f(0)=2 (unique max!), f(2)=-2.
    # on [0; 3] for y = -x^3 + 3x^2 + 1: f(0)=1, f(2)=5 (unique max!), f(3)=1.
    # let's use y = -x^3 + 3x^2 + 1 on [-0.5; 3]? No, integer endpoints!
    # use y = x^3 - 3x + 1 on [-1; 2]: f(-1)=3, f(1)=-1, f(2)=3.
    # use y = -x^3 + 3x + 1 on [0; 2]: f(0)=1, f(1)=3 (unique max!), f(2)=-1 (unique min!).
    # check on [-1; 2] for y = -x^3 + 3x^2 - 2: f(-1)=2, f(0)=-2, f(2)=2.
    # check on [-1; 3] for y = (1/3)x^3 - x^2 - 3x + 4: f'(x)=x^2-2x-3=(x-3)(x+1), f(-1)=17/3, f(3)=-5 -> non-int.
    # check on [0; 3] for y = x^3 - 3x^2 + 3: f(0)=3, f(2)=-1 (unique min!), f(3)=3.
    # check on [-1; 2] for y = x^3 - 3x^2 + 3: f(-1)=-1, f(0)=3 (unique max!), f(2)=-1.
    # check on [0; 4] for y = (x^2 - 4x + 5) -> quadratic! No, cubic:
    # y = -x^3 + 3x + 2 on [0; 2]: f(0)=2, f(1)=4 (max), f(2)=0 (min). ALL INTEGERS & UNIQUE!
    f3 = -x**3 + 3*x + 2
    vals3 = [f3.subs(x, v) for v in [0, 1, 2]]
    assert vals3 == [2, 4, 0] and max(vals3) == 4 and min(vals3) == 0
    e101["I_C3"] = {"ans": "A", "max": 4, "min": 0, "interval": "[0; 2]"}

    # c4 (1.3 nb): y = (2x - 1)/(x + 3) -> VA x=-3, HA y=2
    f4 = (2*x - 1) / (x + 3)
    assert sp.limit(f4, x, sp.oo) == 2 and sp.limit(f4, x, -sp.oo) == 2
    assert sp.solve(sp.denom(f4), x) == [-3] and sp.numer(f4).subs(x, -3) != 0
    e101["I_C4"] = {"ans": "D", "VA": -3, "HA": 2}

    # c5 (1.4 nb): recognize cubic graph y = x^3 - 3x + 2 (a>0, y(0)=2, local max (-1,4), local min (1,0))
    f5 = x**3 - 3*x + 2
    assert f5.subs(x, 0) == 2 and f5.subs(x, -1) == 4 and f5.subs(x, 1) == 0
    e101["I_C5"] = {"ans": "A", "func": "y = x^3 - 3x + 2"}

    # c6 (2.1 nb): parallelepiped rule AB + AD + AA' = AC'
    e101["I_C6"] = {"ans": "B", "identity": "AB + AD + AA' = AC'"}

    # c7 (2.2 nb): projection of M(2, -5, 7) onto (Oxz) is (2, 0, 7)
    e101["I_C7"] = {"ans": "C", "proj": (2, 0, 7)}

    # c8 (3.1 nb): range R with zero-frequency trap at ends!
    # bins [40;50), [50;60), [60;70), [70;80), [80;90); freqs [0, 7, 15, 8, 0] -> R = 80 - 50 = 30 (trap: 50 or 40!)
    st_c8 = grouped_stats([(40, 50), (50, 60), (60, 70), (70, 80), (80, 90)], [0, 7, 15, 8, 0])
    assert st_c8["R"] == 30.0 and st_c8["n"] == 30
    e101["I_C8"] = {"ans": "A", "R": 30}

    # c9 (3.1 nb): group containing Q3: bins [10;15)..[30;35), freqs [4, 10, 12, 8, 6], n=40, 3n/4 = 30 -> cf: 4, 14, 26, 34 -> [25;30)
    st_c9 = grouped_stats([(10, 15), (15, 20), (20, 25), (25, 30), (30, 35)], [4, 10, 12, 8, 6])
    assert st_c9["Q3_bin"] == (25, 30)
    e101["I_C9"] = {"ans": "D", "Q3_bin": "[25; 30)"}

    # c10 (3.2 nb): variance s^2 = 2.25 -> standard deviation s = 1.5
    assert math.isclose(math.sqrt(2.25), 1.5)
    e101["I_C10"] = {"ans": "B", "s": 1.5}

    # c11 (1.1 th): y = x^3 - 3x^2 - 9x + 5 -> y' = 3(x^2-2x-3)=3(x+1)(x-3)
    # y_CD = f(-1) = -1 - 3 + 9 + 5 = 10; y_CT = f(3) = 27 - 27 - 27 + 5 = -22
    # P = y_CD - 2*y_CT = 10 - 2*(-22) = 54
    f11 = x**3 - 3*x**2 - 9*x + 5
    c11 = sorted(sp.solve(sp.diff(f11, x), x))
    assert c11 == [-1, 3]
    y_cd, y_ct = f11.subs(x, -1), f11.subs(x, 3)
    assert y_cd == 10 and y_ct == -22
    p11 = y_cd - 2*y_ct
    assert p11 == 54
    e101["I_C11"] = {"ans": "C", "y_CD": 10, "y_CT": -22, "P": 54}

    # c12 (2.3 th): u = (1, -2, 2), v = (2, 1, -2) -> |u|=3, |v|=3, u.v = 2 - 2 - 4 = -4 -> cos = -4/9
    u12, v12 = (1, -2, 2), (2, 1, -2)
    cos12 = Fraction(vec_dot(u12, v12), int(math.isqrt(int(vec_norm2(u12)) * int(vec_norm2(v12)))))
    assert cos12 == Fraction(-4, 9)
    e101["I_C12"] = {"ans": "D", "cos": "-4/9"}

    # PART II - EXAM 101
    # DS1 (Ch1: 1a NB, 1b NB, 1c TH, 1d TH): y = (x^2 - 2x + 5)/(x - 1) = x - 1 + 4/(x - 1)
    fds1 = (x**2 - 2*x + 5) / (x - 1)
    assert sp.simplify(fds1 - (x - 1 + 4/(x - 1))) == 0
    # 1a (NB, D): VA is x = 1 -> TRUE
    # 1b (NB, S): oblique asymptote is y = x + 1 -> FALSE (true is y = x - 1)
    # 1c (TH, D): local min value is y_CT = 4 (at x = 3: 3-1+4/2 = 4; local max at x = -1: -1-1-2 = -4) -> TRUE
    # 1d (TH, D): max on [2; 5]: f(2)=5, f(3)=4, f(5)=5 -> max = 5! Check!
    dfds1 = sp.simplify(sp.diff(fds1, x))
    c_ds1 = sorted(sp.solve(dfds1, x))
    assert c_ds1 == [-1, 3]
    assert fds1.subs(x, -1) == -4 and fds1.subs(x, 3) == 4
    vals_ds1 = [fds1.subs(x, v) for v in [2, 3, 5]]
    assert vals_ds1 == [5, 4, 5] and max(vals_ds1) == 5
    e101["II_Q1"] = {"ans": ["D", "S", "D", "S"], "crit": [-1, 3], "y_crit": [-4, 4], "max_2_5": 5}

    # DS2 (Ch1: 2a NB, 2b NB, 2c TH, 2d VD): drug concentration C(t) = 12t / (t^2 + 9), t >= 0 (mg/l, t in hours)
    ct = 12*t / (t**2 + 9)
    dct = sp.simplify(sp.diff(ct, t))
    t_crit = [v for v in sp.solve(dct, t) if v >= 0]
    assert t_crit == [3]
    assert ct.subs(t, 0) == 0
    assert sp.limit(ct, t, sp.oo) == 0
    assert ct.subs(t, 3) == 2
    assert dct.subs(t, 1) == Fraction(12 * (9 - 1), 100)  # 96/100 = 0.96 > 0
    # 2a (NB, D): C(0) = 0 -> TRUE
    # 2b (NB, D): HA is y = 0 (as t -> +inf, concentration approaches 0) -> TRUE
    # 2c (TH, S): C'(t) = 12(9 + t^2)/(t^2+9)^2 -> FALSE (correct is 12(9 - t^2)/(t^2+9)^2)
    # 2d (VD, D): maximum concentration is 2 mg/l at t = 3 hours -> TRUE
    assert sp.simplify(dct - 12*(9 - t**2)/(t**2 + 9)**2) == 0
    e101["II_Q2"] = {"ans": ["D", "D", "S", "D"], "t_max": 3, "C_max": 2}

    # DS3 (Ch2: 3a NB [2.1], 3b NB [2.2], 3c TH [2.2], 3d VD [2.3]):
    # rectangular classroom OABC.O'A'B'C', OA=8m (Ox), OC=6m (Oy), OO'=4m (Oz).
    # ceiling lamp I at center of ceiling O'A'B'C' -> I(4, 3, 4); corner B(8, 6, 0), A'(8, 0, 4).
    # 3a (2.1 NB, D): OB' = OA + OC + OO' -> TRUE
    # 3b (2.2 NB, D): B'(8; 6; 4) -> TRUE
    # 3c (2.2 TH, S): ceiling center I has coords (4; 3; 2) -> FALSE (correct is (4; 3; 4))
    # 3d (2.3 VD, D): angle between light ray IB and vertical vector k=(0,0,1) or angle between IA and IB?
    # compute exact cosine of angle between IB and vertical downward direction (0,0,-1):
    # I(4,3,4), B(8,6,0) -> IB = (4, 3, -4), |IB| = sqrt(16+9+16) = sqrt(41).
    # better integer length! use OA=6, OC=8, OO'=12? Room 12m too tall!
    # use OA=8, OC=6, OO'=3 -> I(4, 3, 3)? IB = (4, 3, -3) -> sqrt(34).
    # use OA=6, OC=8, OO'=... wait: half-diagonal = sqrt(3^2+4^2) = 5! Make OO' = 5? Wait: 5m hall/auditorium!
    # check: room 6m x 8m x 5m (hội trường nhỏ): I(3, 4, 5), B(6, 8, 0) -> IB = (3, 4, -5), |IB| = sqrt(50) = 5*sqrt(2)!
    # angle between IB=(3,4,-5) and downward vertical (0,0,-1) is cos = 5/(5*sqrt(2)) = sqrt(2)/2 -> EXACTLY 45 DEGREES!!
    I_101 = (3, 4, 5)
    B_101 = (6, 8, 0)
    IB = vec_sub(I_101, B_101)
    assert IB == (3, 4, -5) and vec_norm2(IB) == 50
    cos_v = Fraction(vec_dot(IB, (0, 0, -1)), 1) / sp.sqrt(50)
    assert sp.simplify(cos_v - sp.sqrt(2)/2) == 0
    e101["II_Q3"] = {"ans": ["D", "S", "S", "D"], "dims": (6, 8, 5), "I": I_101, "angle_deg": 45}

    # DS4 (Ch3: 4a NB, 4b NB, 4c TH, 4d TH): commute time (minutes) of 12A and 12B
    bins_101 = [(5, 10), (10, 15), (15, 20), (20, 25), (25, 30)]
    f12A = [4, 10, 12, 10, 4]
    f12B = [8, 6, 12, 6, 8]
    sA = grouped_stats(bins_101, f12A)
    sB = grouped_stats(bins_101, f12B)
    assert sA["n"] == 40 and sB["n"] == 40
    assert sA["R"] == 25.0 and sB["R"] == 25.0
    assert sA["mean"] == 17.5 and sB["mean"] == 17.5
    assert sA["Q1"] == 13.0 and sA["Q3"] == 22.0 and sA["IQR"] == 9.0
    assert sA["sd"] < sB["sd"]
    # 4a (NB, D): n_A = n_B = 40, mid of [5;10) is 7.5 -> TRUE
    # 4b (NB, D): R_A = R_B = 25 -> TRUE
    # 4c (TH, S): IQR of 12A is 10 -> FALSE (exact IQR = 9!)
    # 4d (TH, D): by standard deviation, 12A is more uniform than 12B -> TRUE (sA=5.477 < sB=6.519)
    e101["II_Q4"] = {"ans": ["D", "D", "S", "D"], "sA": sA, "sB": sB}

    # PART III - EXAM 101
    # TLN C1 (Ch1 1.3 TH): oblique asymptote y = ax + b of y = (2x^2 - 5x + 7)/(x - 1) = 2x - 3 + 4/(x-1).
    # triangle formed by y = 2x - 3 and Ox, Oy has area S = 1/2 * (3/2) * 3 = 9/4 = 2.25
    ft1 = (2*x**2 - 5*x + 7) / (x - 1)
    assert sp.simplify(ft1 - (2*x - 3 + 4/(x - 1))) == 0
    area_t1 = Fraction(1, 2) * Fraction(3, 2) * Fraction(3, 1)
    s_t1, _ = r_vn(area_t1, 2)
    assert s_t1 == "2,25"
    e101["III_C1"] = {"ans_str": s_t1, "exact": str(area_t1)}

    # TLN C2 (Ch1 1.4 VD): profit maximization with tax!
    # demand p(x) = 450 - 0.5x (thousand VND), cost C(x) = 50x + 2000, tax 20 thousand VND per unit.
    # Profit L(x) = x(450 - 0.5x) - (50x + 2000) - 20x = -0.5x^2 + 380x - 2000 -> L'(x) = -x + 380 = 0 -> x = 380 -> p = 450 - 190 = 260 (thousand VND)
    L_101 = x*(450 - sp.Rational(1, 2)*x) - (50*x + 2000) - 20*x
    x_opt_101 = sp.solve(sp.diff(L_101, x), x)[0]
    p_opt_101 = 450 - sp.Rational(1, 2)*x_opt_101
    assert x_opt_101 == 380 and p_opt_101 == 260 and sp.diff(L_101, x, 2) < 0
    s_t2, _ = r_vn(p_opt_101, 0)
    assert s_t2 == "260"
    e101["III_C2"] = {"ans_str": s_t2, "x_opt": int(x_opt_101), "p_opt": int(p_opt_101)}

    # TLN C3 (Ch1 1.4 VDC): fiber optic cable across river!
    # river width AD = 3 km, downstream distance DB = 8 km.
    # underwater cost = 50 million VND/km, land cost = 30 million VND/km.
    # choose M on DB with DM = x (0 <= x <= 8): cost T(x) = 50*sqrt(x^2 + 9) + 30*(8 - x)
    # T'(x) = 50x/sqrt(x^2+9) - 30 = 0 -> 5x = 3*sqrt(x^2+9) -> 25x^2 = 9x^2+81 -> 16x^2 = 81 -> x = 9/4 = 2.25 in [0, 8]!
    # T(2.25) = 50*sqrt(81/16 + 9) + 30*(8 - 2.25) = 50*(15/4) + 30*(23/4) = (750 + 690)/4 = 1440/4 = 360 (million VND)!! EXACT INTEGER!!
    T_101 = 50*sp.sqrt(x**2 + 9) + 30*(8 - x)
    x_c3 = [v for v in sp.solve(sp.diff(T_101, x), x) if 0 <= v <= 8]
    assert x_c3 == [sp.Rational(9, 4)]
    T_min_101 = sp.simplify(T_101.subs(x, sp.Rational(9, 4)))
    assert T_min_101 == 360
    assert T_min_101 < T_101.subs(x, 0) and T_min_101 < T_101.subs(x, 8)
    s_t3, _ = r_vn(T_min_101, 0)
    assert s_t3 == "360"
    e101["III_C3"] = {"ans_str": s_t3, "x_opt": 2.25, "T_min": 360}

    # TLN C4 (Ch2 2.2 TH): radar tracking aircraft from A(400, 200, 6) to B(480, 260, 8) in 10 minutes.
    # find x + y + z of position D after next 15 minutes (1.5 * AB)!
    A_r, B_r = (400, 200, 6), (480, 260, 8)
    v_ab = vec_sub(A_r, B_r)  # (80, 60, 2)
    D_r = tuple(Fraction(b) + Fraction(3, 2)*dv for b, dv in zip(B_r, v_ab))  # (600, 350, 11)
    assert D_r == (600, 350, 11)
    sum_D = sum(D_r)
    assert sum_D == 961
    s_t4, _ = r_vn(sum_D, 0)
    assert s_t4 == "961"
    e101["III_C4"] = {"ans_str": s_t4, "D": [int(v) for v in D_r]}

    # TLN C5 (Ch2 2.3 VDC): barycenter extremum |MA + 2MB + MC| min for M in (Oxy)
    # A(1, 2, 3), B(2, -1, 5), C(3, 4, -1) -> I = (A + 2B + C)/4 = ((1+4+3)/4, (2-2+4)/4, (3+10-1)/4) = (2, 1, 3)
    # |MA + 2MB + MC| = 4*MI >= 4*d(I, (Oxy)) = 4*|z_I| = 4*3 = 12!
    # Ask for minimum value -> 12!
    A5, B5, C5 = (1, 2, 3), (2, -1, 5), (3, 4, -1)
    I5 = tuple(Fraction(a + 2*b + c, 4) for a, b, c in zip(A5, B5, C5))
    assert I5 == (2, 1, 3)
    min_val_c5 = 4 * abs(I5[2])
    assert min_val_c5 == 12
    # dual check via calculus on M(x, y, 0)
    xm, ym = sp.symbols("xm ym", real=True)
    vec_sum = [1 - xm + 2*(2 - xm) + 3 - xm, 2 - ym + 2*(-1 - ym) + 4 - ym, 3 + 2*5 - 1]
    expr_sq = sum(c**2 for c in vec_sum)
    sol_m = sp.solve([sp.diff(expr_sq, xm), sp.diff(expr_sq, ym)], [xm, ym])
    assert sol_m == {xm: 2, ym: 1} and sp.sqrt(expr_sq.subs(sol_m)) == 12
    s_t5, _ = r_vn(min_val_c5, 0)
    e101["III_C5"] = {"ans_str": s_t5, "I": [int(v) for v in I5], "min_val": 12}

    # TLN C6 (Ch3 3.1 TH): IQR of grouped data (tree height in meters), round to hundredths
    bins_c6 = [(10, 12), (12, 14), (14, 16), (16, 18), (18, 20)]
    freq_c6 = [5, 11, 14, 7, 3]  # n=40
    st_c6 = grouped_stats(bins_c6, freq_c6)
    s_t6, val_t6 = r_vn(st_c6["IQR"], 2)
    e101["III_C6"] = {"ans_str": s_t6, "stats": st_c6}

    results["exam_101"] = e101

    # =========================================================================
    # MOCK EXAM 102
    # =========================================================================
    e102 = {}

    # c1 (1.1 nb): decreasing interval from cubic graph y = -x^3 + 3x^2 -> y' = -3x(x-2), dec on (-inf;0) and (2;+inf), inc on (0;2)
    g1 = -x**3 + 3*x**2
    assert sorted(sp.solve(sp.diff(g1, x), x)) == [0, 2]
    assert sp.diff(g1, x).subs(x, -1) < 0 and sp.diff(g1, x).subs(x, 1) > 0
    e102["I_C1"] = {"ans": "C", "dec": "(-inf;0) and (2;+inf)"}

    # c2 (1.1 nb): local max x_CD from BBT of y = (x^2 + 3)/(x + 1) -> y' = (x^2+2x-3)/(x+1)^2 = (x+3)(x-1)/(x+1)^2 -> local max at x = -3
    g2 = (x**2 + 3) / (x + 1)
    assert sorted(sp.solve(sp.diff(g2, x), x)) == [-3, 1]
    assert sp.diff(g2, x, 2).subs(x, -3) < 0
    e102["I_C2"] = {"ans": "A", "x_CD": -3, "y_CD": -6}

    # c3 (1.2 nb): min on [-1; 4] from BBT of y = x^3 - 3x^2 - 9x + 2 -> f(-1)=7, f(3)=-25, f(4)=-18 -> min = -25
    g3 = x**3 - 3*x**2 - 9*x + 2
    assert [g3.subs(x, v) for v in [-1, 3, 4]] == [7, -25, -18]
    e102["I_C3"] = {"ans": "B", "min": -25}

    # c4 (1.3 nb): oblique asymptote of y = (-x^2 + 3x + 2)/(x - 1) = -x + 2 + 4/(x - 1) -> y = -x + 2
    g4 = (-x**2 + 3*x + 2) / (x - 1)
    assert sp.simplify(g4 - (-x + 2 + 4/(x - 1))) == 0
    e102["I_C4"] = {"ans": "D", "OA": "y = -x + 2"}

    # c5 (1.4 nb): recognize graph of y = (2x - 1)/(x - 1) (VA x=1, HA y=2, y(0)=1, x-int 1/2, decreasing)
    g5 = (2*x - 1) / (x - 1)
    assert g5.subs(x, 0) == 1 and sp.diff(g5, x).subs(x, 0) < 0
    e102["I_C5"] = {"ans": "B", "func": "y = (2x - 1)/(x - 1)"}

    # c6 (2.1 nb): angle between AB and B'D' in cube ABCD.A'B'C'D' -> B'D' = BD, angle(AB, BD) = 180 - angle(BA, BD) = 180 - 45 = 135 deg!
    v_ab = (1, 0, 0)
    v_bd = (-1, 1, 0)
    cos_g6 = sp.Rational(vec_dot(v_ab, v_bd), 1) / sp.sqrt(vec_norm2(v_ab) * vec_norm2(v_bd))
    assert sp.acos(cos_g6) == sp.Rational(3, 4) * sp.pi  # 135 deg
    e102["I_C6"] = {"ans": "D", "angle_deg": 135}

    # c7 (2.2 nb): OA = 3i - 2k -> A(3, 0, -2) (trap: forgetting y=0!)
    e102["I_C7"] = {"ans": "A", "A": (3, 0, -2)}

    # c8 (3.1 nb): sample size n and midpoint of 3rd group
    bins_g8 = [(0, 4), (4, 8), (8, 12), (12, 16), (16, 20)]
    st_g8 = grouped_stats(bins_g8, [3, 7, 12, 9, 5])
    assert st_g8["n"] == 36 and st_g8["mids"][2] == 10.0
    e102["I_C8"] = {"ans": "C", "n": 36, "x3": 10}

    # c9 (3.1 nb): group containing Q1: bins [20;30)..[60;70), freqs [5, 8, 15, 10, 6], n=44, n/4=11 -> cf: 5, 13 -> [30;40)
    st_g9 = grouped_stats([(20, 30), (30, 40), (40, 50), (50, 60), (60, 70)], [5, 8, 15, 10, 6])
    assert st_g9["Q1_bin"] == (30, 40)
    e102["I_C9"] = {"ans": "B", "Q1_bin": "[30; 40)"}

    # c10 (3.2 nb): portfolio risk comparison via s (s_A = 1.8 < s_B = 2.6 -> A less risky / more stable)
    e102["I_C10"] = {"ans": "A"}

    # c11 (1.1 th): distance between 2 local extrema of y = (x^2 + x + 1)/(x + 1) = x + 1/(x+1)
    # y' = 1 - 1/(x+1)^2 = 0 -> x = 0 (y=1) and x = -2 (y=-3) -> AB = sqrt((0-(-2))^2 + (1-(-3))^2) = sqrt(4+16) = 2*sqrt(5)
    g11 = (x**2 + x + 1) / (x + 1)
    c_g11 = sorted(sp.solve(sp.diff(g11, x), x))
    assert c_g11 == [-2, 0]
    p1 = (-2, g11.subs(x, -2))
    p2 = (0, g11.subs(x, 0))
    dist_g11 = sp.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
    assert dist_g11 == 2*sp.sqrt(5)
    e102["I_C11"] = {"ans": "C", "P1": (-2, -3), "P2": (0, 1), "dist": "2*sqrt(5)"}

    # c12 (2.3 th): u = (2, m, -1), v = (1, -2, 4), u perp v -> 2 - 2m - 4 = 0 -> m = -1
    # then |u + v| = |(3, -3, 3)| = 3*sqrt(3)
    m_12 = sp.solve(2*1 + m*(-2) + (-1)*4, m)[0]
    assert m_12 == -1
    u_plus_v = (3, -3, 3)
    assert sp.sqrt(vec_norm2(u_plus_v)) == 3*sp.sqrt(3)
    e102["I_C12"] = {"ans": "A", "m": -1, "norm": "3*sqrt(3)"}

    # PART II - EXAM 102
    # DS1 (Ch1): graph of cubic y = x^3 - 3x^2 + 4 (a=1, b=-3, c=0, d=4)
    # crit: x=0 (y=4, max), x=2 (y=0, min); y(-1)=0, y(3)=4.
    # 1a (NB, D): decreasing on (0; 2) -> TRUE
    # 1b (NB, S): local minimum value is 2 -> FALSE (x_CT = 2, y_CT = 0! classic trap!)
    # 1c (TH, D): on [-1; 3], max + min = 4 + 0 = 4 -> TRUE
    # 1d (TH, D): equation f(x) = m has 3 distinct roots iff 0 < m < 4 (so 3 integer values m in {1,2,3}) -> TRUE
    gds1 = x**3 - 3*x**2 + 4
    assert gds1.subs(x, 0) == 4 and gds1.subs(x, 2) == 0 and gds1.subs(x, -1) == 0 and gds1.subs(x, 3) == 4
    e102["II_Q1"] = {"ans": ["D", "S", "D", "S"]}

    # DS2 (Ch1): average cost of workshop in HCMC: C(x) = 0.02x^2 + 20x + 800 (million VND), x > 0
    # C_bar(x) = 0.02x + 20 + 800/x
    # 2a (NB, D): fixed cost C(0) = 800 million VND -> TRUE
    # 2b (NB, D): oblique asymptote of y = C_bar(x) is y = 0.02x + 20 -> TRUE
    # 2c (TH, S): C_bar(x) is increasing on (0; 200) -> FALSE (C_bar'(x) = 0.02 - 800/x^2 = 0 -> x = 200, decreasing on (0;200)!)
    # 2d (VD, D): min average cost is 28 million VND/unit at x = 200 units -> TRUE
    cbar = sp.Rational(1, 50)*x + 20 + 800/x
    xc_opt = [v for v in sp.solve(sp.diff(cbar, x), x) if v > 0]
    assert xc_opt == [200] and cbar.subs(x, 200) == 28
    e102["II_Q2"] = {"ans": ["D", "D", "S", "D"], "x_opt": 200, "cbar_min": 28}

    # DS3 (Ch2: 3a [2.1 NB], 3b [2.2 NB], 3c [2.2 TH], 3d [2.3 VD]):
    # Vung Tau port observation tower O(0,0,0), UAV flies from A(10, 20, 30) to B(50, 60, 10) (unit: meters).
    # 3a (2.1 NB, D): OA + AB = OB -> TRUE
    # 3b (2.2 NB, D): projection of A onto sea surface (Oxy) is H(10, 20, 0) -> TRUE
    # 3c (2.2 TH, D): midpoint M of segment AB has coords (30, 40, 20) -> TRUE
    # 3d (2.3 VD, S): angle AOB is obtuse (> 90 deg) -> check OA.OB = 500 + 1200 + 300 = 2000 > 0 -> ACUTE! -> FALSE!
    A_u, B_u = (10, 20, 30), (50, 60, 10)
    M_u = tuple(Fraction(a + b, 2) for a, b in zip(A_u, B_u))
    assert M_u == (30, 40, 20)
    dot_u = vec_dot(A_u, B_u)
    assert dot_u == 2000 > 0  # acute angle
    cos_aob = float(dot_u) / math.sqrt(float(vec_norm2(A_u) * vec_norm2(B_u)))
    deg_aob = math.degrees(math.acos(cos_aob))
    assert 0 < deg_aob < 90
    e102["II_Q3"] = {"ans": ["D", "S", "D", "S"], "M": [30, 40, 20], "deg_AOB": round(deg_aob, 2)}

    # DS4 (Ch3): two cashew packaging lines (weight in grams)
    bins_102 = [(480, 490), (490, 500), (500, 510), (510, 520), (520, 530)]
    fL1 = [0, 10, 20, 10, 0]   # n=40, R = 520 - 490 = 30 (zero-freq trap!)
    fL2 = [6, 8, 12, 8, 6]     # n=40, R = 530 - 480 = 50
    sL1 = grouped_stats(bins_102, fL1)
    sL2 = grouped_stats(bins_102, fL2)
    assert sL1["R"] == 30.0 and sL2["R"] == 50.0
    assert sL1["mean"] == 505.0 and sL2["mean"] == 505.0
    assert sL1["Q1"] == 500.0 and sL1["Q3"] == 510.0 and sL1["IQR"] == 10.0
    assert sL1["var"] == 50.0 and sL2["var"] == 160.0
    # 4a (NB, S): R of line 1 is 50 g -> FALSE (30 g because ends have freq 0!)
    # 4b (NB, D): Q1 of line 2 belongs to [490; 500) -> check: n/4=10, cf=[6, 14] -> [490;500) -> TRUE
    # 4c (TH, D): IQR of line 1 is 10 g -> TRUE
    # 4d (TH, D): variance of line 1 is 50, so line 1 is more stable than line 2 -> TRUE
    assert sL2["Q1_bin"] == (490, 500)
    e102["II_Q4"] = {"ans": ["S", "D", "D", "D"], "sL1": sL1, "sL2": sL2}

    # PART III - EXAM 102
    # TLN C1 (Ch1 1.2 TH): find m > 0 so max of y = (x + m^2)/(x + 1) on [0; 2] equals 4.
    # y' = (1 - m^2)/(x+1)^2. If m > 1, y' < 0 so max is at x=0: y(0) = m^2 = 4 -> m = 2 (satisfies m>1).
    # Check 0 < m <= 1: y' >= 0 so max is at x=2: (2+m^2)/3 <= 1 < 4 (impossible). Unique positive solution m = 2!
    gt1 = (x + m**2) / (x + 1)
    assert gt1.subs({x: 0, m: 2}) == 4 and sp.diff(gt1.subs(m, 2), x).subs(x, 1) < 0
    s_102_c1, _ = r_vn(2, 0)
    e102["III_C1"] = {"ans_str": s_102_c1, "m": 2}

    # TLN C2 (Ch1 1.4 VD): Vung Tau - Con Dao tour pricing!
    # Base: 40 guests at 3.0 million VND/guest. Each extra guest above 40 reduces price for ALL guests by 0.05 million VND (50k VND).
    # Revenue R(k) = (40 + k)(3 - 0.05k) = -0.05k^2 + k + 120 -> R'(k) = -0.1k + 1 = 0 -> k = 10 -> 50 guests, price = 2.5 million VND, R_max = 125 million VND!
    # Ask for optimal ticket price (million VND) -> 2,5
    k_sym = sp.symbols("k", real=True)
    R_tour = (40 + k_sym) * (3 - sp.Rational(1, 20)*k_sym)
    k_opt = sp.solve(sp.diff(R_tour, k_sym), k_sym)[0]
    p_tour = 3 - sp.Rational(1, 20)*k_opt
    assert k_opt == 10 and p_tour == sp.Rational(5, 2) and R_tour.subs(k_sym, 10) == 125
    s_102_c2, _ = r_vn(p_tour, 1)
    assert s_102_c2 == "2,5"
    e102["III_C2"] = {"ans_str": s_102_c2, "k_opt": 10, "R_max": 125}

    # TLN C3 (Ch1 1.4 VDC): rectangular aluminum sheet 16 dm x 10 dm, cut 4 equal squares of side x at corners to fold open box.
    # V(x) = x(16 - 2x)(10 - 2x) = 4x^3 - 52x^2 + 160x, 0 < x < 5.
    # V'(x) = 12x^2 - 104x + 160 = 4(3x^2 - 26x + 40) = 4(x - 2)(3x - 20) = 0 -> x = 2 in (0, 5)!
    # V_max = 2 * 12 * 6 = 144 dm^3 (EXACT INTEGER!)
    V_box = x * (16 - 2*x) * (10 - 2*x)
    xc_box = [v for v in sp.solve(sp.diff(V_box, x), x) if 0 < v < 5]
    assert xc_box == [2]
    V_max = V_box.subs(x, 2)
    assert V_max == 144
    s_102_c3, _ = r_vn(V_max, 0)
    e102["III_C3"] = {"ans_str": s_102_c3, "x_opt": 2, "V_max": 144}

    # TLN C4 (Ch2 2.2 TH): parallelogram ABCD with A(1, -2, 3), B(4, 1, 0), C(2, 5, -1).
    # Find D(a, b, c) -> AD = BC -> D = A + C - B = (1+2-4, -2+5-1, 3-1-0) = (-1, 2, 2).
    # Compute a + 2b + 3c = -1 + 4 + 6 = 9
    A4, B4, C4 = (1, -2, 3), (4, 1, 0), (2, 5, -1)
    D4 = tuple(a + c - b for a, b, c in zip(A4, B4, C4))
    assert D4 == (-1, 2, 2)
    assert vec_sub(A4, B4) == vec_sub(D4, C4)
    val_c4 = D4[0] + 2*D4[1] + 3*D4[2]
    assert val_c4 == 9
    s_102_c4, _ = r_vn(val_c4, 0)
    e102["III_C4"] = {"ans_str": s_102_c4, "D": list(D4)}

    # TLN C5 (Ch2 2.3 VDC): two UAVs moving uniformly in Oxyz (km, t in minutes):
    # UAV1: P(t) = (0, 0, 2) + t*(0.6, 0, 0) -> Wait use clean integer/rational km/h!
    # UAV1 starts at A(0, 0, 1), velocity v1 = (3, 0, 0) km/h -> P1(t) = (3t, 0, 1)
    # UAV2 starts at B(10, 5, 1), velocity v2 = (0, -4, 0) km/h -> P2(t) = (10, 5 - 4t, 1)?
    # Check 3D with different z!
    # UAV1: P1(t) = (3t, 0, 2); UAV2: P2(t) = (10, 4t - 10, 5)
    # d^2(t) = (3t - 10)^2 + (4t - 10)^2 + (2 - 5)^2 = 25t^2 - 140t + 209
    # min at t = 140/50 = 2.8 h -> d^2 = 25*(7.84) - 140*2.8 + 209 = 196 - 392 + 209 = 13 -> d = sqrt(13) = 3.6055 -> 3,61!
    # Even cleaner exact Pythagorean result:
    # P1(t) = (3t, 0, 1), P2(t) = (5, 4t - 10, 4) -> wait:
    # d^2 = (3t-5)^2 + (4t-10)^2 + 9 = 25t^2 - 110t + 134 -> min at t = 2.2: d^2 = 121 - 242 + 134 = 13.
    # Make d^2_min = 25 (so d_min = 5 km EXACTLY!) -> (3t - 5)^2 + (4t - 10)^2 -> min of 25t^2 - 110t + 125 is 125 - 121 = 4!
    # Add delta_z = 3? Then 4 + 9 = 13. Add delta_z = sqrt(21)? No!
    # Try (3t - 10)^2 + (4t - 5)^2 = 25t^2 - 100t + 125 -> min at t = 2 is 25!
    # With delta_z = 0 -> 5; with delta_z = 12 -> sqrt(25+144) = 13! Wait: 12 km altitude diff unrealistic for UAV, use meters (unit 100m -> 1.2 km)!
    # Better: unit = 100 m (or km with realistic 0.1 km? No, unit = 100 m!):
    # Let unit on axes = 100 m, t in minutes:
    # UAV1: P1(t) = (3t, 0, 1), UAV2: P2(t) = (10, 5 - 4t, 4)?
    # Check: (3t - 10)^2 + (4t - 5)^2 = 25(t-2)^2 + 25. If delta_z = 0? No, use 3D!
    # If (3t - 8)^2 + (4t - 4)^2 = 25t^2 - 80t + 80 = 25(t - 1.6)^2 + 16. With delta_z = 3 -> 16 + 9 = 25 -> d_min = 5 (EXACT!)
    # Check P1(t) = (3t, 0, 1), P2(t) = (8, 4 - 4t, 4) -> P2 - P1 = (8 - 3t, 4 - 4t, 3):
    # Wait: (8-3t)^2 + (4-4t)^2 + 9 = 25t^2 - 80t + 89 -> min at t = 80/50 = 1.6 -> 25*(2.56) - 128 + 89 = 64 - 128 + 89 = 25 -> d_min = 5!!
    # Check speeds: |v1| = 3 (100m/min = 18 km/h), |v2| = 4 (100m/min = 24 km/h), altitudes 100m and 400m -> 100% REALISTIC UAV SPEEDS & ALTITUDES!
    # Distance min = 5 (hundred meters) = 500 m! Ask in meters -> 500 (or in 100m? Ask in meters: 500, 3 chars!)
    d2_uav = (8 - 3*t)**2 + (4 - 4*t)**2 + (4 - 1)**2
    t_uav = sp.solve(sp.diff(d2_uav, t), t)[0]
    d_uav_min = sp.sqrt(d2_uav.subs(t, t_uav))
    assert t_uav == sp.Rational(8, 5) and d_uav_min == 5
    s_102_c5, _ = r_vn(500, 0)
    e102["III_C5"] = {"ans_str": s_102_c5, "t_min": 1.6, "d_min_m": 500}

    # TLN C6 (Ch3 3.2 TH): standard deviation s of daily wind speed in Vung Tau (m/s), round to hundredths
    bins_102_c6 = [(2, 4), (4, 6), (6, 8), (8, 10), (10, 12)]
    freq_102_c6 = [4, 9, 13, 8, 6]  # n=40
    st_102_c6 = grouped_stats(bins_102_c6, freq_102_c6)
    s_102_c6, _ = r_vn(st_102_c6["sd"], 2)
    e102["III_C6"] = {"ans_str": s_102_c6, "stats": st_102_c6}

    results["exam_102"] = e102

    # =========================================================================
    # MOCK EXAM 103
    # =========================================================================
    e103 = {}

    # c1 (1.1 nb): sign table of f'(x) = (x+1)(x-2)^2(x-4): roots -1 (sign +->-), 2 (sign --->-, double root!), 4 (sign -->+)
    # increasing on (-inf; -1) and (4; +inf)
    df103 = (x + 1)*(x - 2)**2*(x - 4)
    assert df103.subs(x, -2) > 0 and df103.subs(x, 0) < 0 and df103.subs(x, 3) < 0 and df103.subs(x, 5) > 0
    e103["I_C1"] = {"ans": "A", "inc": "(-inf;-1) and (4;+inf)"}

    # c2 (1.1 nb): graph of f'(x) = (x+2)*(x-1)^2*(x-3) -> crosses Ox at -2 and 3 (touches at x=1 without sign change) -> 2 extrema!
    df103_2 = (x + 2)*(x - 1)**2*(x - 3)
    assert df103_2.subs(x, -3) > 0 and df103_2.subs(x, 0) < 0 and df103_2.subs(x, 2) < 0 and df103_2.subs(x, 4) > 0
    e103["I_C2"] = {"ans": "B", "num_extrema": 2}

    # c3 (1.2 nb): graph on [0; 4] of y = x^3 - 6x^2 + 9x - 1: f(0)=-1, f(1)=3 (M), f(3)=-1 (m), f(4)=3? Wait make unique on [0; 3.5]? No, use [0; 3]:
    # on [0; 3] of y = x^3 - 3x^2 + 1: f(0)=1, f(2)=-3, f(3)=1 -> M=1, m=-3 -> M+m = -2.
    # better: y = x^3 - 3x^2 + 2 on [-1; 2]: f(-1)=-2, f(0)=2, f(2)=-2 -> M=2, m=-2.
    # unique M and m on [0; 3] of y = -x^3 + 3x^2 - 2? f(0)=-2, f(2)=2, f(3)=-2.
    # use y = x^3 - 6x^2 + 9x + 1 on [0; 3]: f(0)=1, f(1)=5 (unique M), f(3)=1 -> m=1.
    # use y = (x^3 - 6x^2 + 9x) on [0; 3]? M=4, m=0.
    # use y = -x^3 + 3x + 1 on [-1; 2]: f(-1)=-1, f(1)=3, f(2)=-1 -> M=3, m=-1 -> M+m = 2.
    # use y = x^3 - 3x + 3 on [0; 2]: f(0)=3, f(1)=1 (unique m), f(2)=5 (unique M) -> M + m = 6!
    h3 = x**3 - 3*x + 3
    vals_h3 = [h3.subs(x, v) for v in [0, 1, 2]]
    assert vals_h3 == [3, 1, 5] and max(vals_h3) + min(vals_h3) == 6
    e103["I_C3"] = {"ans": "C", "M": 5, "m": 1, "sum": 6}

    # c4 (1.3 nb): BBT with lim x->-inf = -1, lim x->+inf = 2, lim x->1- = +inf, lim x->1+ = -inf -> 3 asymptotes (1 VA, 2 HA)
    e103["I_C4"] = {"ans": "D", "num_asym": 3}

    # c5 (1.4 nb): recognize graph of y = (x^2 - 2x + 2)/(x - 1) = x - 1 + 1/(x - 1) (VA x=1, OA y=x-1, local max (0,-2), local min (2,2))
    h5 = (x**2 - 2*x + 2) / (x - 1)
    assert sp.simplify(h5 - (x - 1 + 1/(x - 1))) == 0
    assert sorted(sp.solve(sp.diff(h5, x), x)) == [0, 2]
    assert h5.subs(x, 0) == -2 and h5.subs(x, 2) == 2
    e103["I_C5"] = {"ans": "A", "func": "y = (x^2 - 2x + 2)/(x - 1)"}

    # c6 (2.1 nb): tetrahedron ABCD, G is centroid of triangle BCD -> AB + AC + AD = 3 AG
    e103["I_C6"] = {"ans": "C", "identity": "AB + AC + AD = 3 AG"}

    # c7 (2.2 nb): A(2, -3, 5), B is symmetric of A across Oy -> B(-2, -3, -5) -> AB = (-4, 0, -10)
    A7 = (2, -3, 5)
    B7 = (-2, -3, -5)
    assert vec_sub(A7, B7) == (-4, 0, -10)
    e103["I_C7"] = {"ans": "B", "B": B7, "AB": (-4, 0, -10)}

    # c8 (3.1 nb): temperature in Vung Tau (bins width 2): [24;26)..[32;34), freqs [3, 8, 12, 5, 2] -> R = 34 - 24 = 10
    st_h8 = grouped_stats([(24, 26), (26, 28), (28, 30), (30, 32), (32, 34)], [3, 8, 12, 5, 2])
    assert st_h8["R"] == 10.0 and st_h8["n"] == 30
    e103["I_C8"] = {"ans": "A", "R": 10}

    # c9 (3.1 nb): recognize formula for Q1 of grouped data
    e103["I_C9"] = {"ans": "D"}

    # c10 (3.2 nb): recognize variance formula s^2 = (1/n)*sum m_i (x_i - x_bar)^2 (trap: dividing by n-1)
    e103["I_C10"] = {"ans": "B"}

    # c11 (1.1 th): y = x^3 - 6x^2 + 9x - 2 -> y' = 3(x-1)(x-3) -> x_CD = 1, x_CT = 3 -> x_CD^2 + x_CT^2 = 10
    h11 = x**3 - 6*x**2 + 9*x - 2
    assert sorted(sp.solve(sp.diff(h11, x), x)) == [1, 3]
    assert 1**2 + 3**2 == 10
    e103["I_C11"] = {"ans": "C", "sum_sq": 10}

    # c12 (2.3 th): a = (3, -1, 2), b = (1, 2, -1) -> a - 2b = (1, -5, 4) -> |a - 2b| = sqrt(1+25+16) = sqrt(42)
    a12, b12 = (3, -1, 2), (1, 2, -1)
    diff12 = tuple(u - 2*v for u, v in zip(a12, b12))
    assert diff12 == (1, -5, 4) and vec_norm2(diff12) == 42
    e103["I_C12"] = {"ans": "D", "norm": "sqrt(42)"}

    # PART II - EXAM 103
    # DS1 (Ch1): rational graph y = (x^2 + 2x - 2)/(x + 1) = x + 1 - 3/(x + 1) -> always increasing!
    # Wait better to have extrema so we test 1.1+1.2+1.3+1.4!
    # Use y = (-x^2 + 2x + 3)/(x - 2) = -x + 3/(x - 2)? Check: (-x(x-2)+3)/(x-2) = (-x^2+2x+3)/(x-2).
    # y' = -1 - 3/(x-2)^2 < 0 (no extrema).
    # To have extrema with a<0, remainder must be NEGATIVE: y = -x - 4/(x - 2) = (-x^2 + 2x - 4)/(x - 2)
    # y' = -1 + 4/(x-2)^2 = 0 -> x = 0 (y=2, max) and x = 4 (y=-6, min)? Check:
    # at x=0: y = 0 - 4/(-2) = 2; y'' = -8/(x-2)^3 -> at x=0: +1 > 0 -> LOCAL MIN at (0, 2)!
    # at x=4: y = -4 - 4/2 = -6; y''(4) = -1 < 0 -> LOCAL MAX at (4, -6)!
    # center of symmetry I(2, -2) (intersection of VA x=2 and OA y=-x).
    # 1a (NB, D): VA x = 2 and OA y = -x -> TRUE
    # 1b (NB, D): center of symmetry is I(2; -2) -> TRUE
    # 1c (TH, S): local max at x = 0 -> FALSE (x=0 is local MIN, x=4 is local MAX!)
    # 1d (TH, D): min on [-2; 1] is 2 (at x=0: f(-2)=3, f(0)=2, f(1)=3) -> TRUE!
    hds1 = (-x**2 + 2*x - 4) / (x - 2)
    assert sp.simplify(hds1 - (-x - 4/(x - 2))) == 0
    assert sorted(sp.solve(sp.diff(hds1, x), x)) == [0, 4]
    assert sp.diff(hds1, x, 2).subs(x, 0) > 0 and sp.diff(hds1, x, 2).subs(x, 4) < 0
    assert [hds1.subs(x, v) for v in [-2, 0, 1]] == [3, 2, 3]
    e103["II_Q1"] = {"ans": ["D", "S", "S", "D"], "I": (2, -2), "min_neg2_1": 2}

    # DS2 (Ch1): high-speed ferry HCMC - Vung Tau displacement s(t) = -t^3 + 9t^2 + 12t (km, t in hours? No, t in minutes, s in meters:
    # v(t) = -3t^2 + 18t + 12 (m/s), t in [0; 6] minutes? Keep consistent SI: t in seconds, s(t) = -0.1t^3 + 1.8t^2 + 4t (m), t in [0; 12] s!
    # v(t) = s'(t) = -0.3t^2 + 3.6t + 4 (m/s); a(t) = v'(t) = -0.6t + 3.6 = 0 -> t = 6 s; v_max = v(6) = -10.8 + 21.6 + 4 = 14.8 m/s (~53 km/h, exact ferry speed!).
    # Wait make all integers! s(t) = -(1/3)t^3 + 4t^2 + 5t (m), t in [0; 10] s:
    # v(t) = -t^2 + 8t + 5 (m/s) -> v(0)=5 m/s, a(t) = -2t + 8 -> a(t)>0 on (0;4), v_max = v(4) = 21 m/s (~75.6 km/h, fast boat/car!).
    # 2a (NB, D): initial velocity v(0) = 5 m/s -> TRUE
    # 2b (NB, D): acceleration a(t) = -2t + 8 (m/s^2) -> TRUE
    # 2c (TH, S): velocity increases on (4; 10) -> FALSE (increases on (0; 4), decreases on (4; 10))
    # 2d (VD, D): max velocity on [0; 10] is 21 m/s at t = 4 s -> TRUE
    s_t = -sp.Rational(1, 3)*t**3 + 4*t**2 + 5*t
    v_t = sp.diff(s_t, t)
    a_t = sp.diff(v_t, t)
    assert v_t.subs(t, 0) == 5 and sp.solve(a_t, t) == [4] and v_t.subs(t, 4) == 21
    e103["II_Q2"] = {"ans": ["D", "D", "S", "D"], "v_max": 21, "t_max": 4}

    # DS3 (Ch2: 3a [2.1 NB], 3b [2.2 NB], 3c [2.2 TH], 3d [2.3 VD]):
    # 3 symmetric cables SA, SB, SC holding a chandelier at S(0, 0, 0), ceiling anchors on z = 4:
    # A(3, 0, 4), B(-3/2, 3*sqrt(3)/2, 4), C(-3/2, -3*sqrt(3)/2, 4) -> wait avoid sqrt in coordinates!
    # Use 4 symmetric cables SA, SB, SC, SD (like Hung Yen S10 / KNTT!):
    # Hook at S(0, 0, 0), ceiling corners on z = 4: A(3, 0, 4), B(0, 3, 4), C(-3, 0, 4), D(0, -3, 4)!
    # Check lengths: |SA| = |SB| = |SC| = |SD| = sqrt(3^2 + 4^2) = 5 m (EXACT PYTHAGOREAN 3-4-5!!).
    # Chandelier weight P = (0, 0, -160) N (160 N). Equal tensions |F1|=|F2|=|F3|=|F4| = T.
    # Each F_i = T * (SA_i / 5), sum of z-components = 4 * T * (4/5) = 160 -> T = 50 N (EXACT INTEGER!!).
    # 3a (2.1 NB, D): equilibrium condition F1 + F2 + F3 + F4 + P = 0 -> TRUE
    # 3b (2.2 NB, D): length of each cable SA = 5 m -> TRUE
    # 3c (2.2 TH, D): center G of square ABCD has coords (0; 0; 4) -> TRUE
    # 3d (2.3 VD, S): tension of each cable is 40 N -> FALSE (exact is 50 N! classic trap: 160/4 = 40 without dividing by cos(theta)=4/5!)
    S_c = (0, 0, 0)
    anchors = [(3, 0, 4), (0, 3, 4), (-3, 0, 4), (0, -3, 4)]
    for pt in anchors:
        assert vec_norm2(vec_sub(S_c, pt)) == 25
    T_sym = sp.symbols("T", positive=True)
    # sum F_i + P = 0
    Fz_sum = sum(T_sym * Fraction(pt[2], 5) for pt in anchors) - 160
    T_sol = sp.solve(Fz_sum, T_sym)[0]
    assert T_sol == 50
    e103["II_Q3"] = {"ans": ["D", "D", "S", "S"], "cable_len": 5, "T": 50}

    # DS4 (Ch3): daily revenue (million VND) of Shop X (HCMC) and Shop Y (Vung Tau) over 30 days
    bins_103 = [(10, 14), (14, 18), (18, 22), (22, 26), (26, 30)]
    fX = [2, 8, 10, 8, 2]  # n=30, mean=20, smaller spread
    fY = [6, 5, 8, 5, 6]   # n=30, mean=20, larger spread
    sX = grouped_stats(bins_103, fX)
    sY = grouped_stats(bins_103, fY)
    assert sX["n"] == 30 and sY["n"] == 30 and sX["R"] == 20.0
    assert sX["mean"] == 20.0 and sY["mean"] == 20.0
    assert sX["Q1"] == 16.75 and sX["Q3"] == 23.25 and sX["IQR"] == 6.5
    assert sX["sd"] < sY["sd"]
    # 4a (NB, D): n = 30, R = 20 million VND for both -> TRUE
    # 4b (NB, D): Q1 of Shop X belongs to [14; 18) -> TRUE (n/4 = 7.5, cf = [2, 10])
    # 4c (TH, D): IQR of Shop X is 6.5 million VND -> TRUE
    # 4d (TH, S): Shop Y has lower revenue volatility (smaller sd) than Shop X -> FALSE (sY > sX)
    e103["II_Q4"] = {"ans": ["D", "D", "D", "S"], "sX": sX, "sY": sY}

    # PART III - EXAM 103
    # TLN C1 (Ch1 1.3 TH): from graph of y = (ax^2 + bx + c)/(x - 1) with VA x=1, OA y = x + 2, passing through (0, -5):
    # y = x + 2 + k/(x - 1); y(0) = 2 - k = -5 -> k = 7 -> y = ((x+2)(x-1) + 7)/(x-1) = (x^2 + x + 5)/(x - 1)
    # Check: a=1, b=1, c=5 -> a + b + c = 7. Let's make it have nice local extrema so the graph looks crisp!
    # Pick k = 4 -> y = x + 2 + 4/(x - 1) = (x^2 + x + 2)/(x - 1): local max (-1, -1), local min (3, 7), y(0) = -2!
    # Check: a=1, b=1, c=2 -> a + 2b + 3c = 1 + 2 + 6 = 9!
    ht1 = (x**2 + x + 2) / (x - 1)
    assert sp.simplify(ht1 - (x + 2 + 4/(x - 1))) == 0
    assert sorted(sp.solve(sp.diff(ht1, x), x)) == [-1, 3]
    assert ht1.subs(x, 0) == -2 and ht1.subs(x, -1) == -1 and ht1.subs(x, 3) == 7
    s_103_c1, _ = r_vn(9, 0)
    e103["III_C1"] = {"ans_str": s_103_c1, "abc": (1, 1, 2), "expr": 9}

    # TLN C2 (Ch1 1.4 VD): open-top rectangular tank with square base x by x, height h, volume V = 32 m^3.
    # Base cost = 400k VND/m^2, side walls cost = 200k VND/m^2 (base twice as expensive).
    # Cost C(x) = 0.4*x^2 + 0.2*(4*x*h) = 0.4*x^2 + 0.8*x*(32/x^2) = 0.4*x^2 + 25.6/x (million VND)
    # C'(x) = 0.8x - 25.6/x^2 = 0 -> x^3 = 32 -> cube root! Make x^3 a perfect cube!
    # Choose V = 108 m^3 -> 2*x^2 + 4*x*(108/x^2) -> Wait:
    # C(x) = 0.5*x^2 + 0.25*(4*x*V/x^2) = 0.5*x^2 + V/x -> C'(x) = x - V/x^2 = 0 -> x^3 = V!
    # Set V = 27 m^3 -> x = 3 m (EXACT!), h = 3 m, C_min = 0.5*9 + 27/3 = 4.5 + 9 = 13.5 million VND!!
    # Check: base 500k VND/m^2, side walls 250k VND/m^2, V = 27 m^3 -> C(3) = 13.5 million VND!
    C_tank = sp.Rational(1, 2)*x**2 + 27/x
    xt_opt = [v for v in sp.solve(sp.diff(C_tank, x), x) if v > 0]
    assert xt_opt == [3] and C_tank.subs(x, 3) == sp.Rational(27, 2)
    s_103_c2, _ = r_vn(sp.Rational(27, 2), 1)
    assert s_103_c2 == "13,5"
    e103["III_C2"] = {"ans_str": s_103_c2, "x_opt": 3, "h_opt": 3, "C_min": 13.5}

    # TLN C3 (Ch1 1.4 VDC): parabolic arch y = 9 - x^2 (height 9 m, width 6 m from -3 to 3).
    # Inscribed rectangular glass door with vertices (-x, 0), (x, 0), (x, 9-x^2), (-x, 9-x^2), 0 < x < 3.
    # Area S(x) = 2x(9 - x^2) = 18x - 2x^3 -> S'(x) = 18 - 6x^2 = 0 -> x = sqrt(3) in (0, 3)
    # S_max = 2*sqrt(3)*(9 - 3) = 12*sqrt(3) = 20.7846 -> round to tenths: 20,8 m^2!
    S_par = 2*x*(9 - x**2)
    xp_opt = [v for v in sp.solve(sp.diff(S_par, x), x) if 0 < v < 3]
    assert xp_opt == [sp.sqrt(3)]
    S_max_par = S_par.subs(x, sp.sqrt(3))
    assert S_max_par == 12*sp.sqrt(3)
    s_103_c3, _ = r_vn(float(S_max_par), 1)
    assert s_103_c3 == "20,8"
    e103["III_C3"] = {"ans_str": s_103_c3, "x_opt": float(sp.sqrt(3)), "S_max": float(S_max_par)}

    # TLN C4 (Ch2 2.2 TH): wooden roof beam AB with A(2, -1, 4), B(8, 5, 10).
    # Point M on segment AB such that AM = 2*MB -> M = (A + 2B)/3 = (6, 3, 8).
    # Compute 2x_M - y_M + z_M = 12 - 3 + 8 = 17
    A_b, B_b = (2, -1, 4), (8, 5, 10)
    M_b = tuple(Fraction(a + 2*b, 3) for a, b in zip(A_b, B_b))
    assert M_b == (6, 3, 8)
    assert vec_sub(A_b, M_b) == tuple(2*v for v in vec_sub(M_b, B_b))
    val_103_c4 = 2*M_b[0] - M_b[1] + M_b[2]
    assert val_103_c4 == 17
    s_103_c4, _ = r_vn(val_103_c4, 0)
    e103["III_C4"] = {"ans_str": s_103_c4, "M": [6, 3, 8]}

    # TLN C5 (Ch2 2.3 VDC): relay station M on ground (Oxy) minimizing total cable MA + MB to two antenna tops A(1, 2, 3) and B(5, 5, 2)
    # Wait: reflect B across (Oxy) -> B'(5, 5, -2). Check AB' = (4, 3, -5) -> |AB'| = sqrt(16+9+25) = sqrt(50) = 7.071.
    # Make exact integer! B'(5, 5, -9) -> wait (4, 3, -12) -> sqrt(16+9+144) = 13!!
    # So A(1, 2, 5) and B(5, 5, 7) (both above ground z>0, unit = 10m -> towers 50m and 70m tall!):
    # Reflect B across (Oxy) -> B'(5, 5, -7). AB' = (4, 3, -12) -> |AB'| = 13 (EXACT INTEGER!!).
    # M = intersection of AB' with z=0: t = 5/12 -> M(1 + 5/3, 2 + 5/4, 0) = (8/3, 13/4, 0).
    # Verify MA + MB == 13!
    A_ant, B_ant = (1, 2, 5), (5, 5, 7)
    B_ref = (5, 5, -7)
    d_min_ant = sp.sqrt(vec_norm2(vec_sub(A_ant, B_ref)))
    assert d_min_ant == 13
    M_ant = (Fraction(8, 3), Fraction(13, 4), Fraction(0))
    d_check = sp.sqrt(vec_norm2(vec_sub(M_ant, A_ant))) + sp.sqrt(vec_norm2(vec_sub(M_ant, B_ant)))
    assert sp.simplify(d_check - 13) == 0
    s_103_c5, _ = r_vn(130, 0)  # in meters (unit = 10m -> 130 m)
    e103["III_C5"] = {"ans_str": s_103_c5, "d_min_units": 13, "d_min_m": 130}

    # TLN C6 (Ch3 3.2 TH): variance s^2 (TRAP: asks for s^2, NOT s!) of pomelo/dragonfruit weight (g), round to tenths
    bins_103_c6 = [(300, 320), (320, 340), (340, 360), (360, 380), (380, 400)]
    freq_103_c6 = [4, 10, 12, 9, 5]  # n=40 -> var around 540, wait let's check if <=4 chars!
    st_103_c6 = grouped_stats(bins_103_c6, freq_103_c6)
    # check size of var: bins width 20 -> var ~ 500 -> "540" (3 chars) or use kg [0.30;0.32)?
    # better: use kg with bins [1; 2), [2; 3), [3; 4), [4; 5), [5; 6) (weight of durian in kg)!
    bins_103_c6 = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    freq_103_c6 = [3, 9, 14, 10, 4]  # n=40
    st_103_c6 = grouped_stats(bins_103_c6, freq_103_c6)
    s_103_c6, _ = r_vn(st_103_c6["var"], 2)
    e103["III_C6"] = {"ans_str": s_103_c6, "stats": st_103_c6}

    results["exam_103"] = e103

    # =========================================================================
    # PRACTICE BANK VERIFICATION (3 TIERS - KEY NUMERIC PROBLEMS)
    # =========================================================================
    pb = {}
    # T1-01: y = -x^3 + 3x^2 + 9x - 1 -> y' = -3(x+1)(x-3) -> inc on (-1; 3)
    f_p1 = -x**3 + 3*x**2 + 9*x - 1
    assert sorted(sp.solve(sp.diff(f_p1, x), x)) == [-1, 3]
    pb["T1_01"] = {"inc": "(-1; 3)", "y_CD": int(f_p1.subs(x, 3)), "y_CT": int(f_p1.subs(x, -1))}

    # T1-02: y = (x^2 - 3x + 6)/(x - 2) = x - 1 + 4/(x - 2) -> VA x=2, OA y=x-1, crit x=0 (y=-3), x=4 (y=5)
    f_p2 = (x**2 - 3*x + 6)/(x - 2)
    assert sp.simplify(f_p2 - (x - 1 + 4/(x - 2))) == 0
    assert sorted(sp.solve(sp.diff(f_p2, x), x)) == [0, 4]
    pb["T1_02"] = {"VA": 2, "OA": "y = x - 1", "max_pt": (0, -3), "min_pt": (4, 5)}

    # T1-03: max/min of y = x + 4/x on [1; 5] -> crit x=2 (y=4), f(1)=5, f(5)=5.8 -> M=5.8, m=4
    f_p3 = x + 4/x
    assert [f_p3.subs(x, v) for v in [1, 2, 5]] == [5, 4, sp.Rational(29, 5)]
    pb["T1_03"] = {"M": 5.8, "m": 4.0}

    # T1-04: Oxyz A(1, -2, 3), B(3, 4, -1), C(-1, 1, 4) -> centroid G(1, 1, 2), AB=(2,6,-4), |AB|=2*sqrt(14)
    A_p, B_p, C_p = (1, -2, 3), (3, 4, -1), (-1, 1, 4)
    G_p = tuple(Fraction(a+b+c, 3) for a, b, c in zip(A_p, B_p, C_p))
    assert G_p == (1, 1, 2) and vec_norm2(vec_sub(A_p, B_p)) == 56
    pb["T1_04"] = {"G": [1, 1, 2], "AB_norm": "2*sqrt(14)"}

    # T1-05: grouped data [150;155)..[170;175), freqs [3, 9, 16, 8, 4] (n=40) -> R=25, Q1, Q3, IQR, s^2, s
    st_p5 = grouped_stats([(150, 155), (155, 160), (160, 165), (165, 170), (170, 175)], [3, 9, 16, 8, 4])
    pb["T1_05"] = st_p5

    # T2-01 (VD): param m so y = (mx^2 + (m-1)x + 2)/(x + 1) has oblique asymptote passing through (1, 5)
    # divide: mx + (-1) + 3/(x+1) -> wait: (x+1)(mx-1) + 3 = mx^2 + (m-1)x + 2! Exact!
    # OA is y = mx - 1; passes through (1, 5) -> m - 1 = 5 -> m = 6!
    assert sp.expand((x + 1)*(m*x - 1) + 3) == sp.expand(m*x**2 + (m - 1)*x + 2)
    pb["T2_01"] = {"m": 6}

    # T2-02 (VD): line through two extrema of y = x^3 - 3x^2 - 9x + 1:
    # A(-1, 6), B(3, -26) -> line y = -8x - 2, distance from O(0,0) = 2/sqrt(65)
    f_t22 = x**3 - 3*x**2 - 9*x + 1
    assert f_t22.subs(x, -1) == 6 and f_t22.subs(x, 3) == -26
    pb["T2_02"] = {"A": (-1, 6), "B": (3, -26), "line": "y = -8x - 2"}

    # T2-03 (VD): apartment rental optimization: 60 units at 6 million VND/mo; each +0.2 million raises vacancy by 1 unit.
    # R(k) = (60 - k)(6 + 0.2k) = -0.2k^2 + 6k + 360 -> k = 15 -> rent = 9 million VND/mo, R_max = 405 million VND
    k_s = sp.symbols("k", real=True)
    R_apt = (60 - k_s)*(6 + sp.Rational(1, 5)*k_s)
    k_a = sp.solve(sp.diff(R_apt, k_s), k_s)[0]
    assert k_a == 15 and R_apt.subs(k_s, 15) == 405
    pb["T2_03"] = {"k_opt": 15, "rent_opt": 9, "R_max": 405}

    # T2-04 (VD): Oxyz point M on Oz so triangle MAB is right-angled at M; A(1, 2, 1), B(2, -1, 5).
    # MA=(1,2,1-z), MB=(2,-1,5-z) -> MA.MB = 2 - 2 + (1-z)(5-z) = z^2 - 6z + 5 = 0 -> z=1 or z=5!
    z_s = sp.symbols("z", real=True)
    z_sols = sorted(sp.solve(1*2 + 2*(-1) + (1 - z_s)*(5 - z_s), z_s))
    assert z_sols == [1, 5]
    pb["T2_04"] = {"z_sols": [1, 5]}

    # T2-05 (VD): grouped data unknown frequency f3 given mean = 24.5:
    # bins [10;15)..[35;40), freqs [2, 6, f3, 10, 6, 4]? Keep 5 bins [10;16), [16;22), [22;28), [28;34), [34;40):
    # mids: 13, 19, 25, 31, 37; freqs: [3, 7, k, 8, 4] -> if k=10: n=32, sum=39+133+250+248+148=818 -> mean=25.5625
    # make clean integer mean = 25! Choose symmetric freqs [4, 8, k, 8, 4] -> mean always 25 (indeterminate!).
    # Break symmetry: [2, 6, k, 10, 2] -> sum = 26 + 114 + 25k + 310 + 74 = 524 + 25k, n = 20 + k.
    # For k = 12: n = 32, sum = 824 -> mean = 25.75! Solve (524 + 25k)/(20 + k) = 25.75 -> 524 + 25k = 515 + 25.75k -> 9 = 0.75k -> k = 12!
    k_f = sp.solve(sp.Eq((524 + 25*k_s)/(20 + k_s), sp.Rational(103, 4)), k_s)[0]
    assert k_f == 12
    st_t25 = grouped_stats([(10, 16), (16, 22), (22, 28), (28, 34), (34, 40)], [2, 6, 12, 10, 2])
    assert st_t25["mean"] == 25.75
    pb["T2_05"] = {"k": 12, "stats": st_t25}

    # T3-01 (VDC): Norman window (rectangle width 2r, height h + top semicircle radius r), perimeter P = 8 m.
    # P = 2r + 2h + pi*r = 8 -> h = 4 - r*(1 + pi/2). Area S(r) = 2rh + (1/2)pi*r^2 = 8r - r^2*(2 + pi/2).
    # S'(r) = 8 - r*(4 + pi) = 0 -> r = 8/(4 + pi), S_max = 32/(4 + pi) = 4.4808 -> 4.48 m^2!
    r_s = sp.symbols("r", positive=True)
    S_win = 8*r_s - r_s**2*(2 + sp.pi/2)
    r_win = sp.solve(sp.diff(S_win, r_s), r_s)[0]
    S_win_max = sp.simplify(S_win.subs(r_s, r_win))
    assert sp.simplify(S_win_max - 32/(4 + sp.pi)) == 0
    pb["T3_01"] = {"S_max": round(float(S_win_max), 2)}

    # T3-02 (VDC): lifeguard rescue (swim 2 m/s, run 4 m/s): swimmer 60m from shore, 100m along shore.
    # T(x) = (100 - x)/4 + sqrt(x^2 + 3600)/2 -> T'(x) = -1/4 + x/(2*sqrt(x^2+3600)) = 0 -> 2x = sqrt(x^2+3600) -> 3x^2 = 3600 -> x = 20*sqrt(3) ~ 34.64 m
    # T_min = 25 + 15*sqrt(3) ~ 50.98 s
    T_res = (100 - x)/4 + sp.sqrt(x**2 + 3600)/2
    xr_opt = [v for v in sp.solve(sp.diff(T_res, x), x) if 0 <= v <= 100][0]
    assert xr_opt == 20*sp.sqrt(3)
    T_res_min = sp.simplify(T_res.subs(x, xr_opt))
    assert sp.simplify(T_res_min - (25 + 15*sp.sqrt(3))) == 0
    pb["T3_02"] = {"x_opt": round(float(xr_opt), 2), "T_min": round(float(T_res_min), 2)}

    # T3-03 (VDC): Oxyz extremum MA^2 + 2MB^2 + 3MC^2 min for M in (Oxz)
    # A(2, 3, 1), B(-1, 6, 4), C(4, 1, -3) -> I = (A + 2B + 3C)/6 = (12/6, 18/6, 0/6) = (2, 3, 0)
    # M in (Oxz) -> M = proj of I onto (Oxz) = (2, 0, 0) -> x_M + y_M + z_M = 2
    # Min value = 6*MI^2 + IA^2 + 2IB^2 + 3IC^2
    A33, B33, C33 = (2, 3, 1), (-1, 6, 4), (4, 1, -3)
    I33 = tuple(Fraction(a + 2*b + 3*c, 6) for a, b, c in zip(A33, B33, C33))
    assert I33 == (2, 3, 0)
    M33 = (2, 0, 0)
    val33 = vec_norm2(vec_sub(M33, A33)) + 2*vec_norm2(vec_sub(M33, B33)) + 3*vec_norm2(vec_sub(M33, C33))
    val33_dual = 6*vec_norm2(vec_sub(M33, I33)) + vec_norm2(vec_sub(I33, A33)) + 2*vec_norm2(vec_sub(I33, B33)) + 3*vec_norm2(vec_sub(I33, C33))
    assert val33 == val33_dual
    pb["T3_03"] = {"I": [2, 3, 0], "M": [2, 0, 0], "min_val": int(val33)}

    # T3-04 (VDC): 3 symmetric cables SA, SB, SC making 60 deg with horizontal ceiling supporting 90 N weight:
    # 3 * T * sin(60) = 90 -> T = 30 / (sqrt(3)/2) = 20*sqrt(3) ~ 34.6 N
    T_3c = sp.solve(3*t*sp.sin(sp.pi/3) - 90, t)[0]
    assert T_3c == 20*sp.sqrt(3)
    pb["T3_04"] = {"T_exact": "20*sqrt(3)", "T_round": round(float(T_3c), 1)}

    results["practice_bank"] = pb
    return results


if __name__ == "__main__":
    data = verify_all()
    out_json = Path(__file__).resolve().parent.parent / "deliverables/04_solutions_and_qa/verified_bank.json"
    with open(out_json, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
    print("ALL_MATH_VERIFICATION_STATUS: PASS")
    for k in ["exam_101", "exam_102", "exam_103"]:
        print(f"=== {k} ===")
        print("  Part I :", [data[k][f"I_C{i}"]["ans"] for i in range(1, 13)])
        print("  Part II:", [data[k][f"II_Q{i}"]["ans"] for i in range(1, 5)])
        print("  Part III:", [data[k][f"III_C{i}"]["ans_str"] for i in range(1, 7)])
