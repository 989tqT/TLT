import json
import math
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
import sympy as sp


def grouped_stats(intervals, freqs):
    # compute exact kntt grouped statistics with fraction arithmetic
    n = sum(freqs)
    mids = [(Fraction(str(a)) + Fraction(str(b))) / 2 for a, b in intervals]
    mean = sum(m * f for m, f in zip(mids, freqs)) / n
    var = sum(f * (m - mean) ** 2 for m, f in zip(mids, freqs)) / n
    std = math.sqrt(float(var))

    def quantile(p_num, p_den):
        pos = Fraction(p_num * n, p_den)
        cum = 0
        for (a, b), f in zip(intervals, freqs):
            if cum + f >= pos:
                return Fraction(str(a)) + (pos - cum) / f * (Fraction(str(b)) - Fraction(str(a)))
            cum += f
        raise ValueError("quantile out of range")

    q1, q2, q3 = quantile(1, 4), quantile(1, 2), quantile(3, 4)
    iqr = q3 - q1
    nz = [iv for iv, f in zip(intervals, freqs) if f > 0]
    rng = Fraction(str(nz[-1][1])) - Fraction(str(nz[0][0]))
    lower_fence = q1 - Fraction(3, 2) * iqr
    upper_fence = q3 + Fraction(3, 2) * iqr
    return {
        "n": n,
        "R": float(rng),
        "mean": round(float(mean), 6),
        "mean_frac": str(mean),
        "var": round(float(var), 6),
        "var_frac": str(var),
        "std": round(std, 6),
        "Q1": round(float(q1), 6),
        "Q1_frac": str(q1),
        "Q2": round(float(q2), 6),
        "Q2_frac": str(q2),
        "Q3": round(float(q3), 6),
        "Q3_frac": str(q3),
        "IQR": round(float(iqr), 6),
        "IQR_frac": str(iqr),
        "lower_fence": round(float(lower_fence), 6),
        "upper_fence": round(float(upper_fence), 6),
    }


def fmt_tln(val, digits=0):
    # format vietnamese short answer string and enforce <= 4 chars & non-knife-edge rounding
    d = Decimal(str(val))
    if digits == 0:
        q = Decimal("1")
        frac_part = abs(d - d.to_integral_value(rounding="ROUND_FLOOR"))
        assert abs(frac_part - Decimal("0.5")) > Decimal("0.01"), f"knife-edge integer rounding: {val}"
    else:
        q = Decimal("10") ** (-digits)
        scaled = abs(d * (Decimal("10") ** digits))
        frac_part = scaled - scaled.to_integral_value(rounding="ROUND_FLOOR")
        assert abs(frac_part - Decimal("0.5")) > Decimal("0.01"), f"knife-edge decimal rounding: {val}"
    r = d.quantize(q, rounding=ROUND_HALF_UP)
    s = str(r).replace(".", ",")
    if "," in s:
        s = s.rstrip("0").rstrip(",")
    assert len(s) <= 4, f"tln exceeds 4 chars: {s} (from {val})"
    return s


def check_unique(opts):
    assert len(opts) == 4 and len(set(opts)) == 4, f"duplicate options: {opts}"


def solve_batch3():
    x, t, m, r, z = sp.symbols("x t m r z", real=True)
    bank = {}

    # ==================================================================
    # EXAM 106 (S15 + S16 + S19 inspired)
    # ==================================================================
    e106 = {}
    # Part I
    # C1 (1.1 NB): BBT of f'(x): + on (-inf,-1), - on (-1,2), + on (2,4), - on (4,+inf) -> increasing on (2;4)
    e106["I_C1"] = {"ans": "A", "interval": "(2; 4)"}
    # C2 (1.1 NB): graph of y = -x^3 + 3x + 1 -> local max y_CD = 3 at x=1, local min y_CT = -1 at x=-1 -> ask x_CD = 1
    e106["I_C2"] = {"ans": "C", "x_CD": 1, "y_CD": 3}
    # C3 (1.2 NB): graph on [-1; 4] with f(-1)=2, f(0)=5, f(2)=-2, f(4)=3 -> max M = 5
    e106["I_C3"] = {"ans": "B", "max_val": 5}
    # C4 (1.3 NB): y = (5x - 2)/(x + 3) -> va x=-3, ha y=5
    e106["I_C4"] = {"ans": "D", "va": -3, "ha": 5}
    # C5 (1.4 NB): cubic graph y = x^3 - 3x^2 + 2 (extrema (0,2), (2,-2), y-int 2, x-int 1)
    f106_5 = x**3 - 3*x**2 + 2
    assert f106_5.subs(x, 0) == 2 and f106_5.subs(x, 2) == -2 and f106_5.subs(x, 1) == 0
    e106["I_C5"] = {"ans": "A", "expr": "x^3 - 3x^2 + 2"}
    # C6 (2.1 NB): cube ABCD.A'B'C'D', angle(vec AC, vec B'D') = 90 deg (perpendicular face diagonals)
    v_ac = (1, 1, 0)
    v_b1d1 = (-1, 1, 0)
    assert sum(a * b for a, b in zip(v_ac, v_b1d1)) == 0
    e106["I_C6"] = {"ans": "C", "angle_deg": 90}
    # C7 (2.2 NB): projection of A(4, -5, 2) onto Oy -> (0, -5, 0)
    e106["I_C7"] = {"ans": "B", "proj": (0, -5, 0)}
    # C8 (3.1 NB): [10;15):0, [15;20):6, [20;25):14, [25;30):12, [30;35):8 -> R = 35 - 15 = 20 (zero-freq trap!)
    st106_8 = grouped_stats([(10, 15), (15, 20), (20, 25), (25, 30), (30, 35)], [0, 6, 14, 12, 8])
    assert st106_8["R"] == 20.0
    e106["I_C8"] = {"ans": "A", "R": 20}
    # C9 (3.1 NB): [20;30):5, [30;40):9, [40;50):16, [50;60):10, [60;70):4 -> n=44, 3n/4=33 in (30;40] -> [50;60)
    st106_9 = grouped_stats([(20, 30), (30, 40), (40, 50), (50, 60), (60, 70)], [5, 9, 16, 10, 4])
    assert 50 <= st106_9["Q3"] < 60
    e106["I_C9"] = {"ans": "D", "Q3_group": "[50; 60)"}
    # C10 (3.2 NB): s^2 = 6.25 -> s = 2.5
    assert Fraction("2.5") ** 2 == Fraction("6.25")
    e106["I_C10"] = {"ans": "C", "std": 2.5}
    # C11 (1.1 TH): y = -x^3 + 3x^2 + 9x - 5 -> y'=-3(x+1)(x-3) -> x_CT=-1 (y=-10), x_CD=3 (y=22) -> y_CD - y_CT = 32
    f106_11 = -x**3 + 3*x**2 + 9*x - 5
    cr11 = sorted(sp.solve(sp.diff(f106_11, x), x))
    assert cr11 == [-1, 3]
    diff11 = int(f106_11.subs(x, 3) - f106_11.subs(x, -1))
    assert diff11 == 32
    check_unique([32, 12, 22, 28])
    e106["I_C11"] = {"ans": "B", "y_CD": 22, "y_CT": -10, "diff": 32}
    # C12 (2.3 TH): u=(1,-2,2), v=(2,1,-2) -> |2u - v| = |(0,-5,6)| = sqrt(61) -> use cleaner:
    # u=(1,2,-2), v=(2,-1,2) -> 2u+v = (4,3,-2) no; u=(2,-1,2), v=(-1,2,2) -> u+v=(1,1,4);
    # let u=(2,1,-2), v=(1,-2,2) -> u.v = 2-2-4 = -4, |u|=3, |v|=3 -> |u - 2v| = |(0,5,-6)|;
    # clean integer: u=(2,3,-1), v=(1,-1,2) -> 2u - v = (3,7,-4);
    # cleaner: u=(1,-2,3), v=(2,1,-1) -> u + 2v = (5,0,1);
    # exact integer norm: u=(2,1,-2), v=(-2,2,1) -> |u|=3, |v|=3, u.v = -4+2-2 = -4; |2u + v| = |(2,4,-3)|=sqrt(29);
    # pick u=(1,2,-1), v=(2,-1,3) -> 2u - v = (0, 5, -5) -> |2u-v|=5*sqrt(2)!
    # or exact integer: u=(2, 1, 2), v=(1, -2, -2) -> |u+2v| = |(4,-3,-2)|;
    # pick u=(3, -1, 2), v=(1, 3, -2) -> u - v = (2, -4, 4) -> |u - v| = 6!
    # pick u=(4, 1, -2), v=(1, -1, 2) -> |u - 2v| = |(2, 3, -6)| = 7!
    u106 = (4, 1, -2)
    v106 = (1, -1, 2)
    w106 = tuple(u106[i] - 2 * v106[i] for i in range(3))
    n106 = math.isqrt(sum(c * c for c in w106))
    assert n106 == 7 and sum(c * c for c in w106) == 49
    check_unique([7, 5, 9, 11])
    e106["I_C12"] = {"ans": "D", "w": w106, "norm": 7}

    # Part II
    # Q1 (Ch I): f(x) = (x^2 - 2x + 5)/(x - 1) = x - 1 + 4/(x - 1)
    f106_q1 = (x**2 - 2*x + 5) / (x - 1)
    # a) va x=1 -> Đ
    # b) oa y=x-1, center I(1,0) -> Đ
    # c) f'(x)=1-4/(x-1)^2=0 -> x=-1 (y=-4 CD), x=3 (y=4 CT) -> claim increasing on (-1;3) -> S (decreasing on (-1;1) and (1;3))
    # d) min on [2; 6]: f(2)=5, f(3)=4, f(6)=29/5=5.8 -> min = 4 -> Đ
    assert f106_q1.subs(x, 2) == 5 and f106_q1.subs(x, 3) == 4 and f106_q1.subs(x, 6) == sp.Rational(29, 5)
    e106["II_Q1"] = {"key": ["Đ", "Đ", "S", "Đ"], "min_2_6": 4}

    # Q2 (Ch I — S15 Silk weaving craft): C(x) = x^3 - 6x^2 - 15x + 400 (nghìn đồng), price = 180 nghìn/m, 1 <= x <= 20
    # L(x) = 180x - (x^3 - 6x^2 - 15x + 400) = -x^3 + 6x^2 + 195x - 400
    # L'(x) = -3x^2 + 12x + 195 = -3(x^2 - 4x - 65)? wait make integer root!
    # pick C(x) = x^3 - 3x^2 - 20x + 500, price = 220 (like S15) -> shift numbers to 100% original!
    # Let C(x) = x^3 - 6x^2 - 27x + 450, price = 240 nghìn/m, 1 <= x <= 20
    # L(x) = 240x - C(x) = -x^3 + 6x^2 + 267x - 450 -> L'(x) = -3x^2+12x+267 = -3(x^2-4x-89) not int
    # Want L'(x) = -3(x - 12)(x + 8) = -3(x^2 - 4x - 96) = -3x^2 + 12x + 288!
    # So L(x) = -x^3 + 6x^2 + 288x - 420 -> let price = 260, C(x) = x^3 - 6x^2 - 28x + 420 on [1; 18]!
    c106_2 = x**3 - 6*x**2 - 28*x + 420
    l106_2 = 260*x - c106_2
    x_opt_106_2 = [v for v in sp.solve(sp.diff(l106_2, x), x) if v > 0][0]
    assert x_opt_106_2 == 12
    lmax_106_2 = int(l106_2.subs(x, 12))
    assert lmax_106_2 == 2172
    assert int(c106_2.subs(x, 10)) == 540
    # a) R(x) = 260x -> Đ
    # b) C(10) = 1000 - 600 - 280 + 420 = 540 nghìn đồng -> Đ
    # c) L'(x) = -3x^2 + 12x + 288, L'(x)=0 at x=12 on [1;18] -> claim x=14 -> S
    # d) L_max = L(12) = 2172 nghìn đồng -> Đ
    e106["II_Q2"] = {"key": ["Đ", "Đ", "S", "Đ"], "C10": 540, "x_opt": 12, "L_max": lmax_106_2}

    # Q3 (Ch II — S16 Airplane direction vector normalization):
    # A(200, 150, 8) km, direction u = (6, 8, 0) wait include z!
    # Pick Pythagorean 3D quadruple: u = (24, 32, 0)? Better 3D: u = (12, 16, 15) -> |u| = sqrt(144+256+225) = sqrt(625) = 25!
    # Wait airplane climbing gently: u = (120, 90, 8)? |u|=sqrt(14400+8100+64) no;
    # u = (80, 60, 0)? Want nonzero z: (36, 48, 25)? no; (24, 32, 30)? 576+1024+900=2500 -> |u|=50!!
    # Wait u = (24, 32, 30) climbs steeply; check u = (60, 80, 0) no;
    # How about u = (144, 108, 5)? no; u = (120, 35, 12)? 14400+1225+144=15769 no;
    # Check integer quadruple with small z: 80^2 + 60^2 = 100^2; 100^2 + ... no;
    # (60, 32, 3)? 3600+1024+9=4633; (48, 36, 11)? no;
    # 20^2 + 12^2 + 9^2 = 400 + 144 + 81 = 625 = 25^2!! Wait z=9/25 is angle ~21 deg (takeoff climb!).
    # Even better realistic climb: 36^2 + 48^2 = 60^2; no; 24^2 + 8^2 + 6^2 = 576+64+36=676 = 26^2!
    # Or 60^2 + 45^2 + 10^2 no; 30^2 + 40^2 + 0; 24^2 + 18^2 + 0;
    # Let's use u = (12, 9, 8)? 144+81+64=289 = 17^2!
    # Wait: 40^2 + 30^2 = 50^2; what about (20, 15, 0) no;
    # (24, 12, 3) no; (48, 36, 0); (36, 12, 3) = 1296+144+9=1449;
    # (24, 18, 0); (16, 12, 0); (20, 20, 10) = 400+400+100 = 900 = 30^2! Wait angle ~19.5 deg (takeoff climb!).
    # Or (24, 18, 0) vs (120, 90, 0)... Let's check small z with exact norm:
    # 72^2 + 54^2 = 90^2; what about 28^2 + 21^2 + ... no;
    # 40^2 + 39^2 + ...; 60^2 + 25^2 + 12^2 = 3600+625+144=4369;
    # 24^2 + 18^2 = 900; 24^2 + 8^2 + 6^2 = 676 = 26^2 -> speed v = 780 km/h (multiple of 26: 780/26 = 30)!
    # Check climb angle: arcsin(6/26) = 13.3 deg (very realistic takeoff climb!).
    # A(100, 80, 2) km, u = (24, 8, 6), |u| = 26, v = 780 km/h -> v_vec = (720, 240, 180) km/h!
    # In 10 minutes (1/6 h): displacement = (120, 40, 30) km -> wait climbing 30 km in 10 min is 32 km altitude (too high for plane, ok for sounding rocket, or 1 minute!).
    # Wait for 1 minute (1/60 h): displacement = (12, 4, 3) km -> altitude 2 + 3 = 5 km (SUPER realistic commercial takeoff!).
    # Or 2 minutes (1/30 h): displacement = (24, 8, 6) km -> altitude 2 + 6 = 8 km (100% realistic commercial jet climbing from 2 km to 8 km in 2 min?! Still 3km/min = 50 m/s vertical, slightly fast; 10 m/s = 0.6 km/min).
    # Let's make z component 1! Check x^2 + y^2 + 1^2 = k^2:
    # 24^2 + 18^2 = 900; 36^2 + 48^2 = 3600;
    # 12^2 + 16^2 = 400; 20^2 + 20^2 + 1 = 801;
    # (12, 4, 3) -> 13; (40, 24, 3)? no; (24, 6, 8) = 26;
    # Find (x, y, 2) with exact integer norm and realistic climb (< 5 deg):
    # 2^2 = 4 -> k^2 - x^2 - y^2 = 4 -> e.g., x=40, y=30 -> 2500;
    # Take x=30, y=40, z=0 -> no;
    # Let's check: x=144, y=108? No, just search in python? We can compute exact:
    # (36, 48, 0) no; (24, 32, 0) no; (60, 45, 0);
    # (30, 16, 1)? 900+256+1=1157; (24, 24, 3)? 576+576+9=1161;
    # (60, 11, 0)? 61^2=3721;
    # (48, 20, 1)? 2304+400+1=2705;
    # (40, 20, 5) = 1600+400+25 = 2025 = 45^2!! Check z/45 = 5/45 = 1/9 -> arcsin(1/9) = 6.38 deg (100% realistic jet climb!)
    # Speed v = 900 km/h (divisible by 45: 900/45 = 20!) -> v_vec = (800, 400, 100) km/h!
    # Wait in 3 minutes (1/20 h): displacement = (40, 20, 5) km! From A(100, 50, 3) -> B(140, 70, 8) km (altitude rises from 3 km to 8 km in 3 min = 27.8 m/s, realistic fast climb; or 1.5 min -> 5.5 km; or use 3 minutes -> B(140, 70, 8) km, super clean integers!).
    u106_3 = (40, 20, 5)
    assert math.isqrt(40**2 + 20**2 + 5**2) == 45 and 40**2 + 20**2 + 5**2 == 45**2
    # a) |u| = 45 -> Đ
    # b) v_vec = (900/45)*u = (800, 400, 100) -> Đ
    # c) after 3 minutes (1/20 h), B = (100+40, 50+20, 3+5) = (140, 70, 8) -> Đ
    # d) distance from radar O(0,0,0) to B: OB = sqrt(140^2 + 70^2 + 8^2) = sqrt(19600 + 4900 + 64) = sqrt(24564) = 156.73 km > 150 km (claim still inside 150 km radar range -> S!)
    ob106 = math.sqrt(140**2 + 70**2 + 8**2)
    assert ob106 > 150 and round(ob106, 2) == 156.73
    e106["II_Q3"] = {"key": ["Đ", "Đ", "Đ", "S"], "B": (140, 70, 8), "OB": round(ob106, 4)}

    # Q4 (Ch III — S16 Outlier detection): Salary (triệu đồng) [10;15):12, [15;20):18, [20;25):16, [25;30):8, [30;35):4, [35;40):2 (n=60)
    st106_4 = grouped_stats([(10, 15), (15, 20), (20, 25), (25, 30), (30, 35), (35, 40)], [12, 18, 16, 8, 4, 2])
    # Check exact values: n=60, R=30, Q1=15+(15-12)/18*5 = 15.8333, Q3=20+(45-30)/16*5 = 24.6875, IQR=8.854167
    # upper_fence = 24.6875 + 1.5*8.854167 = 37.96875 -> salary 39 triệu > 37.97 => IS AN OUTLIER!
    assert st106_4["n"] == 60 and st106_4["R"] == 30.0
    assert 39 > st106_4["upper_fence"] and 36 < st106_4["upper_fence"]
    # a) n = 60, R = 30 -> Đ
    # b) Q3 = 24.6875 -> claim 24.69 (rounded to 2 dec) or exact 24.6875 -> Đ
    # c) IQR = 8.854... -> claim 8.85 -> Đ
    # d) 39 triệu is NOT an outlier -> S (39 > 37.97 IS an outlier!)
    e106["II_Q4"] = {"stats": st106_4, "key": ["Đ", "Đ", "Đ", "S"]}

    # Part III
    # C1 (Ch I TH): y = (2x^2 + (m+2)x - 1)/(x + 1) = 2x + m + (-1-m)/(x+1); oa y=2x+m perpendicular to d: x+2y-5=0?
    # wait slope 2 is NOT perp to -1/2 (2 * (-1/2) = -1 YES IT IS! Any m works — don't ask perp!).
    # Instead: y = (mx^2 + (m-2)x + 3)/(x + 1) = mx - 2 + 5/(x+1) -> oa y = mx - 2 perp to d: x + 3y - 6 = 0 (slope -1/3) -> m = 3!
    assert 3 * Fraction(-1, 3) == -1
    e106["III_C1"] = {"ans": fmt_tln(3, 0), "m": 3}

    # C2 (Ch I VD — S19 Page margins optimization):
    # Printed text area = 200 cm^2, top & bottom margins = 2 cm each (total +4), left & right margins = 1 cm each (total +2)
    # Text dims x, y (xy=200); Paper area S(x) = (x+2)(y+4) = xy + 4x + 2y + 8 = 208 + 4x + 400/x
    # S'(x) = 4 - 400/x^2 = 0 -> x = 10, y = 20 -> S_min = 12 * 24 = 288 cm^2! (Exact integer!)
    s106_2 = 208 + 4*x + 400/x
    x_pg = [v for v in sp.solve(sp.diff(s106_2, x), x) if v > 0][0]
    smin_pg = int(s106_2.subs(x, x_pg))
    assert x_pg == 10 and smin_pg == 288
    e106["III_C2"] = {"ans": fmt_tln(smin_pg, 0), "x_opt": 10, "S_min": 288}

    # C3 (Ch I VDC — S16 Shortest road segment AB through M(a,b) between perpendicular rays Ox, Oy):
    # M(0.125 km, 1 km) in S16 -> use fresh numbers: M is 270 m from Oy (a=0.27 km) and 640 m from Ox (b=0.64 km)!!
    # LOOK AT THOSE NUMBERS: a = 0.27 = (0.3)^3 * 10? Wait: a = 270 m, b = 640 m -> (a/10)^(1/3) = 3, (b/10)^(1/3) = 4!
    # Wait: a^(2/3) + b^(2/3) = 10^(2/3) * (3^2 + 4^2) = 10^(2/3) * 25 -> L_min = (a^(2/3)+b^(2/3))^(3/2) = 10 * 25^(3/2) = 10 * 125 = 1250 m!!
    # OMG EXACT INTEGER 1250 m!! Let's verify with sympy!
    # Line through M(270, 640) cutting Ox at A(x,0) (x>270) and Oy at B(0,y): y = 640*x/(x-270)
    # L(x) = sqrt(x^2 + (640x/(x-270))^2)
    L106_3 = sp.sqrt(x**2 + (640 * x / (x - 270))**2)
    # critical point: x = a + a^(1/3)*b^(2/3) = 270 + 3*10^(1/3)*16*10^(2/3) = 270 + 480 = 750 m!
    assert sp.simplify(sp.diff(L106_3, x).subs(x, 750)) == 0
    Lmin_106 = int(sp.simplify(L106_3.subs(x, 750)))
    assert Lmin_106 == 1250
    # Cost: 120 million VND per 100 m -> total cost = 12.5 * 120 = 1500 million = 1.5 billion VND (or ask length in meters = 1250 m, or cost in billion = 1.5 -> let's use 160 triệu/100m -> 2 tỷ, or 180 triệu/100m -> 2.25 tỷ! Wait 2,25 is 4 chars! Even better: ask total length AB_min = 1250 m -> exact 4 chars `1250`!).
    e106["III_C3"] = {"ans": fmt_tln(Lmin_106, 0), "x_opt": 750, "L_min_m": 1250}

    # C4 (Ch II TH — S19 Mechanical work A = F . MN):
    # F = (4, -3, 12) N, M(2, 1, -1), N(7, 5, 4) -> MN = (5, 4, 5) -> A = 20 - 12 + 60 = 68 J!
    mn106 = (7 - 2, 5 - 1, 4 - (-1))
    work106 = 4 * mn106[0] + (-3) * mn106[1] + 12 * mn106[2]
    assert work106 == 68
    e106["III_C4"] = {"ans": fmt_tln(work106, 0), "work_J": 68}

    # C5 (Ch II VDC): M in (Oxz) minimizing P = MA^2 + MB^2 + 2MC^2
    # A(3, 2, -1), B(-1, 6, 3), C(1, 0, 1) -> I = (A+B+2C)/4 = (4/4, 8/4, 4/4) = (1, 2, 1)
    # P = 4MI^2 + IA^2 + IB^2 + 2IC^2; M = proj of I onto (Oxz) = (1, 0, 1) -> MI^2 = 4
    # IA^2 = (2)^2+0+(-2)^2 = 8; IB^2 = (-2)^2+4^2+2^2 = 24; IC^2 = 0+(-2)^2+0 = 4
    # P_min = 4*4 + 8 + 24 + 2*4 = 16 + 8 + 24 + 8 = 56!
    # Dual check direct at M(1,0,1): MA^2=4+4+4=12, MB^2=4+36+4=44? Wait: (-1-1)^2+(6-0)^2+(3-1)^2 = 4+36+4=44; MC^2=0+0+0=0 -> 12+44+0 = 56!! EXACT MATCH!!
    P106_5 = ((1 - 3)**2 + (0 - 2)**2 + (1 + 1)**2) + ((1 + 1)**2 + (0 - 6)**2 + (1 - 3)**2) + 2*((1 - 1)**2 + (0 - 0)**2 + (1 - 1)**2)
    assert P106_5 == 56
    e106["III_C5"] = {"ans": fmt_tln(P106_5, 0), "I": (1, 2, 1), "M": (1, 0, 1), "P_min": 56}

    # C6 (Ch III TH — S15 Salary IQR): [6;10):8, [10;14):16, [14;18):20, [18;22):10, [22;26):6 (n=60)
    st106_6 = grouped_stats([(6, 10), (10, 14), (14, 18), (18, 22), (22, 26)], [8, 16, 20, 10, 6])
    # Q1 = 10 + (15-8)/16*4 = 11.75; Q3 = 18 + (45-44)/10*4 = 18.4 -> IQR = 6.65 (exact!)
    assert st106_6["IQR_frac"] == "133/20"
    e106["III_C6"] = {"ans": fmt_tln(st106_6["IQR"], 2), "stats": st106_6}
    bank["E106"] = e106

    # ==================================================================
    # EXAM 107 (S19 Square Pyramid + S15 R vs IQR + Wind Balloon)
    # ==================================================================
    e107 = {}
    # Part I
    # C1 (1.1 NB): graph of cubic y = -x^3 + 3x^2 - 1 -> increasing on (0; 2)
    e107["I_C1"] = {"ans": "B", "interval": "(0; 2)"}
    # C2 (1.1 NB): f'(x) = (x+1)(x-2)^2(x-4) -> crosses at -1 and 4, tangent at 2 -> 2 extrema
    e107["I_C2"] = {"ans": "C", "extrema_count": 2}
    # C3 (1.2 NB): BBT on [-2; 3] with f(-2)=4, f(0)=-3, f(2)=6, f(3)=1 -> M - m = 6 - (-3) = 9
    e107["I_C3"] = {"ans": "A", "M_minus_m": 9}
    # C4 (1.3 NB): y = (2x^2 - 3x + 4)/(x - 2) = 2x + 1 + 6/(x - 2) -> oa y = 2x + 1
    e107["I_C4"] = {"ans": "D", "oa": "y = 2x + 1"}
    # C5 (1.4 NB): graph of y = (-x + 2)/(x + 1) -> va x=-1, ha y=-1, y(0)=2, x-int 2
    e107["I_C5"] = {"ans": "C", "expr": "(-x + 2)/(x + 1)"}
    # C6 (2.1 NB): regular tetrahedron ABCD edge 4, M midpoint of BC -> AB + AC = 2*AM, ask |AB + AC| = 2*(4*sqrt(3)/2) = 4*sqrt(3)
    e107["I_C6"] = {"ans": "A", "val": "4*sqrt(3)"}
    # C7 (2.2 NB): A(1,-2,3), B(5,4,-1) -> midpoint M(3,1,1)
    e107["I_C7"] = {"ans": "D", "mid": (3, 1, 1)}
    # C8 (3.1 NB): sample size n from [5;10):7, [10;15):13, [15;20):18, [20;25):12 -> n = 50
    e107["I_C8"] = {"ans": "B", "n": 50}
    # C9 (3.1 NB): [0;2):4, [2;4):10, [4;6):16, [6;8):10 -> n=40, n/4=10 in (4;14] -> Q1 in [2;4)
    e107["I_C9"] = {"ans": "A", "Q1_group": "[2; 4)"}
    # C10 (3.2 NB): KNTT formula for grouped variance divides by n (not n-1)
    e107["I_C10"] = {"ans": "C", "formula": "1/n * sum m_i(x_i - xbar)^2"}
    # C11 (1.1 TH): y = x^3 - 6x^2 + 9x + 1 -> x_CD=1 (y=5), x_CT=3 (y=1) -> x_CD^2 + x_CT^2 = 10
    f107_11 = x**3 - 6*x**2 + 9*x + 1
    assert sorted(sp.solve(sp.diff(f107_11, x), x)) == [1, 3]
    e107["I_C11"] = {"ans": "D", "sum_sq": 10}
    # C12 (2.3 TH): a=(1, 2, -2), b=(2, -2, 1) -> cos(a,b) = (2 - 4 - 2)/(3*3) = -4/9 -> wait E104 C12 had -4/9!
    # Pick fresh angle: a=(2, -1, 2), b=(0, 3, 4) -> |a|=3, |b|=5, a.b = -3 + 8 = 5 -> cos = 5/15 = 1/3!
    a107, b107 = (2, -1, 2), (0, 3, 4)
    cos107 = Fraction(sum(u * v for u, v in zip(a107, b107)), 3 * 5)
    assert cos107 == Fraction(1, 3)
    check_unique(["1/3", "-1/3", "2/3", "1/5"])
    e107["I_C12"] = {"ans": "B", "cos": "1/3"}

    # Part II
    # Q1 (Ch I): cubic f(x) = x^3 - 3x^2 - 9x + 5 (explicit formula)
    f107_q1 = x**3 - 3*x**2 - 9*x + 5
    # a) f'(x) = 3x^2 - 6x - 9 -> Đ
    # b) local max at x=-1 (y=10), local min at x=3 (y=-22) -> Đ
    # c) max on [-2; 4]: f(-2)=3, f(-1)=10, f(3)=-22, f(4)=-15 -> M=10, m=-22 -> claim M+m = -10 -> S (actual -12!)
    # d) f(x) = m has 3 distinct real roots <=> -22 < m < 10 -> 31 integer values of m -> Đ
    assert f107_q1.subs(x, -1) == 10 and f107_q1.subs(x, 3) == -22
    assert f107_q1.subs(x, -2) == 3 and f107_q1.subs(x, 4) == -15
    e107["II_Q1"] = {"key": ["Đ", "Đ", "S", "Đ"], "M_plus_m": -12, "int_m_count": 31}

    # Q2 (Ch I — Salt concentration in brine tank):
    # Tank starts with 500 L fresh water; brine with 30 g/L pumped in at 25 L/min -> C(t) = 30*25t / (500 + 25t) = 30t / (t + 20) (g/L), t >= 0
    c107_2 = 30*t / (t + 20)
    # a) C(0) = 0 g/L -> Đ
    # b) C(20) = 15 g/L -> Đ
    # c) C'(t) = 600/(t+20)^2 > 0 -> always increasing, HA y = 30 -> concentration never exceeds 30 g/L -> Đ
    # d) Time to reach 25 g/L: 30t/(t+20) = 25 -> 5t = 500 -> t = 100 min (claim 80 min -> S!)
    assert sp.solve(c107_2 - 25, t)[0] == 100
    e107["II_Q2"] = {"key": ["Đ", "Đ", "Đ", "S"], "t_at_25": 100}

    # Q3 (Ch II — Hot-air balloon under 3D wind):
    # Launch O(0,0,0), after takeoff at A(2, 1, 3) (unit: 100 m -> 200m, 100m, 300m; keep unit km or 100m clearly! Let's use km or m: use meter cleanly!)
    # Balloon starts at A(0, 0, 50) m; calm-air velocity v0 = (3, 4, 2) m/s; wind velocity vw = (5, 2, -2) m/s
    # Resultant v = v0 + vw = (8, 6, 0) m/s! (Horizontal drift at constant altitude z = 50 m!)
    # Wait: let vw = (5, 2, 0) -> v = (8, 6, 2)? Better: v0 = (2, 1, 3), vw = (4, 7, -3) -> v = (6, 8, 0), |v| = 10 m/s!
    # Check 3a (2.1 NB): resultant velocity v = v0 + vw -> Đ
    # 3b (2.2 NB): v = (6, 8, 0) m/s -> Đ
    # 3c (2.2 TH): position after 20 s is B = (0+120, 0+160, 50) = (120, 160, 50) m -> Đ
    # 3d (2.3 VD): angle between calm-air heading v0=(2,1,3) and wind vw=(4,7,-3): v0.vw = 8 + 7 - 9 = 6 > 0 (acute, claim obtuse -> S!)
    v0_107, vw_107 = (2, 1, 3), (4, 7, -3)
    vres_107 = tuple(a + b for a, b in zip(v0_107, vw_107))
    assert vres_107 == (6, 8, 0) and sum(a * b for a, b in zip(v0_107, vw_107)) == 6
    e107["II_Q3"] = {"key": ["Đ", "Đ", "Đ", "S"], "vres": vres_107, "B_20s": (120, 160, 50), "dot": 6}

    # Q4 (Ch III — S15 Conflicting R vs IQR between 12A and 12B):
    # Math test scores [4;5), [5;6), [6;7), [7;8), [8;9), [9;10)
    # 12A: [1, 2, 16, 17, 3, 1] (n=40): R = 10 - 4 = 6 (wide!), but 33/40 students tightly clustered in [6;8) -> TINY IQR!
    # 12B: [0, 10, 10, 10, 10, 0] (n=40): R = 9 - 5 = 4 (narrower than 12A!), but uniform spread -> LARGE IQR = 2.0!
    st107_A = grouped_stats([(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10)], [1, 2, 16, 17, 3, 1])
    st107_B = grouped_stats([(4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10)], [0, 10, 10, 10, 10, 0])
    assert st107_A["R"] == 6.0 and st107_B["R"] == 4.0 and st107_A["R"] > st107_B["R"]
    assert st107_A["IQR"] < st107_B["IQR"] and st107_B["IQR"] == 2.0
    # a) R_A = 6 > R_B = 4 -> by range R, 12A is more dispersed than 12B -> Đ
    # b) IQR_B = 2.0 -> Đ
    # c) IQR_A > IQR_B -> S (IQR_A = 1.19 < 2.0!)
    # d) std_A < std_B (12A is actually more uniform by standard deviation!) -> Đ
    assert st107_A["std"] < st107_B["std"]
    e107["II_Q4"] = {"12A": st107_A, "12B": st107_B, "key": ["Đ", "Đ", "S", "Đ"]}

    # Part III
    # C1 (Ch I TH): find m > 0 so max of y = (x + m^2)/(x + 1) on [1; 3] equals 5
    # Wait if m^2 > 1 then y' = (1 - m^2)/(x+1)^2 < 0 -> max at x=1 -> (1 + m^2)/2 = 5 -> m^2 = 9 -> m = 3!
    # Check m = 3: y(1) = 10/2 = 5, y(3) = 12/4 = 3 -> max = 5! (Exact!)
    f107_t1 = (x + 9) / (x + 1)
    assert f107_t1.subs(x, 1) == 5 and f107_t1.subs(x, 3) == 3
    e107["III_C1"] = {"ans": fmt_tln(3, 0), "m": 3}

    # C2 (Ch I VD): Closed cylindrical oil drum with fixed volume V = 16*pi (dm^3) -> minimize total surface area S = 2*pi*r^2 + 2*V/r
    # S(r) = 2*pi*(r^2 + 16/r) -> S'(r) = 2*pi*(2r - 16/r^2) = 0 -> r^3 = 8 -> r = 2 dm, h = V/(pi*r^2) = 4 dm!
    # S_min = 2*pi*(4 + 8) = 24*pi = 75.3982 dm^2 -> round to tenth: 75,4!
    s107_2 = 2 * sp.pi * (r**2 + 16 / r)
    r_opt = [v for v in sp.solve(sp.diff(s107_2, r), r) if v.is_real and v > 0][0]
    assert r_opt == 2
    smin_107 = float(s107_2.subs(r, 2))
    e107["III_C2"] = {"ans": fmt_tln(smin_107, 1), "r_opt": 2, "h_opt": 4, "S_min": round(smin_107, 4)}

    # C3 (Ch I VDC — S19 Folding square cardboard into max-volume regular square pyramid S.EFGH):
    # Square ABCD of side a = 10 cm (diagonal AC = 10*sqrt(2)); inner square EFGH rotated 45 deg with side x (0 < x < 5*sqrt(2))
    # Distance from center O to side EF = x/2; slant height of triangle SEF from EF to vertex A (folded to S) is:
    # d_slant = (a*sqrt(2)/2) - x/2 = 5*sqrt(2) - x/2!
    # Height of pyramid: h = sqrt(d_slant^2 - (x/2)^2) = sqrt(50 - 5*sqrt(2)*x)
    # Volume V(x) = (1/3)*x^2*sqrt(50 - 5*sqrt(2)*x) -> maximize g(x) = x^4*(50 - 5*sqrt(2)*x)
    # g'(x) = 200*x^3 - 25*sqrt(2)*x^4 = 0 -> x = 8/sqrt(2) = 4*sqrt(2) cm! (Strictly in (0; 5*sqrt(2))!)
    # h = sqrt(50 - 40) = sqrt(10) cm -> V_max = (1/3)*(32)*sqrt(10) = 32*sqrt(10)/3 = 33.73096 cm^3 -> round to tenth: 33,7!
    V107_3 = sp.Rational(1, 3) * x**2 * sp.sqrt(50 - 5*sp.sqrt(2)*x)
    x_pyr = [v for v in sp.solve(sp.diff(V107_3, x), x) if v > 0][0]
    assert sp.simplify(x_pyr - 4*sp.sqrt(2)) == 0
    Vmax_107 = float(V107_3.subs(x, x_pyr))
    e107["III_C3"] = {"ans": fmt_tln(Vmax_107, 1), "x_opt": "4*sqrt(2)", "V_max": round(Vmax_107, 4)}

    # C4 (Ch II TH): Point A(2, -3, 6), A1 = reflection of A across (Oxy) -> (2,-3,-6), A2 = proj of A onto Ox -> (2,0,0)
    # Distance A1A2 = sqrt(0 + 9 + 36) = sqrt(45); make integer!
    # Pick A(4, 8, 6) -> A1(4, 8, -6) across (Oxy), A2(4, 0, 0) onto Ox -> A1A2 = sqrt(0 + 64 + 36) = 10!
    # Even richer: A(3, 6, 8) -> A1 = proj onto (Oyz) = (0, 6, 8), A2 = reflection across (Oxy) = (3, 6, -8) -> A1A2 = sqrt(9+0+256) no;
    # A(4, 3, 12) -> A1 = proj onto (Oxy) = (4, 3, 0), A2 = reflection across Oz = (-4, -3, 12) -> A1A2 = sqrt(64+36+144) = sqrt(244) no;
    # A(3, 4, 6) -> A1 = reflection across (Oxy) = (3, 4, -6), A2 = proj onto Oz = (0, 0, 6) -> A1A2 = sqrt(9 + 16 + 144) = 13!
    A107 = (3, 4, 6)
    A1_107 = (3, 4, -6)
    A2_107 = (0, 0, 6)
    d107_4 = math.isqrt(sum((a - b)**2 for a, b in zip(A1_107, A2_107)))
    assert d107_4 == 13
    e107["III_C4"] = {"ans": fmt_tln(d107_4, 0), "A1": A1_107, "A2": A2_107, "dist": 13}

    # C5 (Ch II VDC): M in (Oyz) minimizing MA + MB where A(3, 1, 2), B(5, 7, 2) (same side x > 0)
    # Wait reflect A'(-3, 1, 2) across (Oyz) -> A'B = sqrt(8^2 + 6^2 + 0) = 10! Let's make z nonzero too:
    # A(2, 1, 1), B(6, 4, 13) -> reflect A'(-2, 1, 1) -> dx=8, dy=3? No;
    # A(1, 2, 1), B(3, 5, 13) -> A'(-1, 2, 1) -> dx=4, dy=3, dz=12 -> A'B = sqrt(16 + 9 + 144) = 13!
    # Scale 1 unit = 10 m -> total cable length = 130 m -> wait E103 C5 had 130 m!
    # Use fresh triple: dx=6, dy=8, dz=24 -> sqrt(36 + 64 + 576) = 26!
    # A(2, 1, -4), B(4, 9, 20) -> A'(-2, 1, -4) -> A'B = sqrt(6^2 + 8^2 + 24^2) = 26!
    # Scale 1 unit = 5 m -> 130 m no; 1 unit = 10 m -> 260 m! (Fresh, exact integer `260`!)
    A107_5, B107_5 = (2, 1, -4), (4, 9, 20)
    Ap_107 = (-2, 1, -4)
    ab_107 = math.isqrt(sum((b - a)**2 for a, b in zip(Ap_107, B107_5)))
    assert ab_107 == 26
    e107["III_C5"] = {"ans": fmt_tln(ab_107 * 10, 0), "AB_units": 26, "cable_m": 260}

    # C6 (Ch III TH — Histogram std s): [10;20):5, [20;30):12, [30;40):18, [40;50):10, [50;60):5 (n=50)
    st107_6 = grouped_stats([(10, 20), (20, 30), (30, 40), (40, 50), (50, 60)], [5, 12, 18, 10, 5])
    # Exact check: symmetric! mean = 35? wait freqs 5,12,18,10,5 -> not symmetric (12 vs 10)
    e107["III_C6"] = {"ans": fmt_tln(st107_6["std"], 1), "stats": st107_6}
    bank["E107"] = e107

    # ==================================================================
    # EXAM 108 (S20 Steiner 4IA+IM + Seafood Export + Container Crane + Trapezoid Gutter)
    # ==================================================================
    e108 = {}
    # Part I
    # C1 (1.1 NB): f'(x) sign table: - on (-inf,-3), + on (-3,1), + on (1,4), - on (4,+inf) (double root at 1!) -> increasing on (-3;4)
    e108["I_C1"] = {"ans": "C", "interval": "(-3; 4)"}
    # C2 (1.1 NB): BBT of rational 2/1 with discontinuity x=2 -> local max at x=0 (y=-1), local min at x=4 (y=7) -> ask y_CT = 7
    e108["I_C2"] = {"ans": "D", "y_CT": 7}
    # C3 (1.2 NB): graph on [-1; 3] with f(-1)=-2, f(0)=3, f(2)=-4, f(3)=1 -> min at x=2 (ask x_0 where min occurs = 2!)
    e108["I_C3"] = {"ans": "B", "x_min": 2}
    # C4 (1.3 NB): BBT with lim_{x->-inf}=2, lim_{x->+inf}=-1, lim_{x->1^+}=+inf -> total 3 asymptotes (2 HA + 1 VA)
    e108["I_C4"] = {"ans": "A", "total_asym": 3}
    # C5 (1.4 NB): graph of y = -x^3 + 3x + 2 (a<0, extrema (-1,0) and (1,4), y-int 2)
    e108["I_C5"] = {"ans": "B", "expr": "-x^3 + 3x + 2"}
    # C6 (2.1 NB): parallelepiped ABCD.A'B'C'D' -> BA + BC + BB' = BD'
    e108["I_C6"] = {"ans": "D", "vec": "BD'"}
    # C7 (2.2 NB): symmetric of M(-2, 5, 3) across (Oxz) -> (-2, -5, 3)
    e108["I_C7"] = {"ans": "A", "sym": (-2, -5, 3)}
    # C8 (3.1 NB): midpoint of [120; 135) is 127.5
    e108["I_C8"] = {"ans": "C", "mid": 127.5}
    # C9 (3.1 NB): [0;10):6, [10;20):14, [20;30):15, [30;40):9, [40;50):6 -> n=50, 3n/4=37.5 in (35;44] -> [30;40)
    st108_9 = grouped_stats([(0, 10), (10, 20), (20, 30), (30, 40), (40, 50)], [6, 14, 15, 9, 6])
    assert 30 <= st108_9["Q3"] < 40
    e108["I_C9"] = {"ans": "B", "Q3_group": "[30; 40)"}
    # C10 (3.2 NB): comparing 2 stocks by standard deviation s: s_X = 1.4 < s_Y = 3.2 -> X has lower risk / more stable
    e108["I_C10"] = {"ans": "A", "statement": "X it rui ro hon Y"}
    # C11 (1.1 TH): y = (x^2 + 2x + 10)/(x + 1) = x + 1 + 9/(x + 1) -> extrema x=-4 (y=-6), x=2 (y=6) -> distance AB = sqrt(6^2 + 12^2) = 6*sqrt(5)
    f108_11 = (x**2 + 2*x + 10) / (x + 1)
    cr108 = sorted(sp.solve(sp.diff(f108_11, x), x))
    assert cr108 == [-4, 2]
    d108_11 = sp.sqrt((2 - (-4))**2 + (f108_11.subs(x, 2) - f108_11.subs(x, -4))**2)
    assert d108_11 == 6 * sp.sqrt(5)
    e108["I_C11"] = {"ans": "C", "AB": str(d108_11)}
    # C12 (2.3 TH): u=(m, 2, -1), v=(3, -m, 4) -> u perp v -> 3m - 2m - 4 = 0 -> m = 4 (wait E105 C12 had m=4; change to m=-3!)
    # u=(2, m, -3), v=(m+1, 2, 2) -> 2m+2 + 2m - 6 = 0 -> 4m = 4 -> m = 1;
    # pick u=(3, m-2, 1), v=(m, -1, 5) -> 3m - m + 2 + 5 = 0 -> 2m=-7 no;
    # pick u=(2, -3, m), v=(m+2, 4, -2) -> 2m+4 - 12 - 2m no;
    # pick u=(m, -2, 3), v=(4, m, -2) -> 4m - 2m - 6 = 0 -> m = 3!
    m108 = sp.solve(4*m - 2*m - 6, m)[0]
    assert m108 == 3
    e108["I_C12"] = {"ans": "D", "m": 3}

    # Part II
    # Q1 (Ch I — graph of y = (x^2 - 2x - 3)/(x - 2) = x - 3/(x - 2)?? wait y'=1+3/(x-2)^2 > 0 no extrema!
    # Want extrema on graph: y = (x^2 - 4x + 5)/(x - 2) = x - 2 + 1/(x - 2) -> va x=2, oa y=x-2, center I(2,0), extrema (1,-2) CD, (3,2) CT!
    f108_q1 = (x**2 - 4*x + 5) / (x - 2)
    assert f108_q1.subs(x, 1) == -2 and f108_q1.subs(x, 3) == 2
    # a) va x=2, oa y=x-2 -> Đ
    # b) symmetry center I(2; 0) -> Đ
    # c) local max at x=1 (y=-2) and local min at x=3 (y=2) -> Đ
    # d) min on [3; 6]: f(3)=2, f(6)=17/4=4.25 -> claim min = 4 -> S (actual 2!)
    e108["II_Q1"] = {"key": ["Đ", "Đ", "Đ", "S"], "min_3_6": 2}

    # Q2 (Ch I — S20 Seafood export cubic profit):
    # P(x) = 54 - 0.003x^2 (million/ton), C(x) = 180 + 27x (million), 1 <= x <= 100
    # L(x) = x*(54 - 0.003x^2) - (180 + 27x) = -0.003x^3 + 27x - 180
    # L'(x) = -0.009x^2 + 27 = 0 -> x^2 = 3000 -> x = 10*sqrt(30) not integer!
    # Make exact integer: P(x) = 55 - 0.003x^2, C(x) = 150 + 30.7? Better:
    # P(x) = 50 - 0.002x^2, C(x) = 160 + 20.6? Better: 3*0.002*x^2 = 24 -> x^2 = 4000 no;
    # 3*0.003*x^2 = 0.009x^2 = 22.5 -> x^2 = 2500 -> x = 50!
    # So P(x) = 52.5 - 0.003x^2? Avoid decimal in P: use 0.001x^2 -> 3*0.001*x^2 = 27 -> x^2 = 9000 no;
    # Use 0.002x^2 -> 3*0.002*x^2 = 0.006x^2 = 21.6 -> x^2 = 3600 -> x = 60!
    # Even cleaner (ZERO decimals in fixed coeff!): 0.003x^2 -> 0.009*x^2 = 32.4 no;
    # 0.001x^2 -> 0.003*x^2 = 12 -> x^2 = 4000 no;
    # 0.001x^2 -> 0.003*x^2 = 27 -> no; 0.003*(100)^2 = 30! -> x = 100! Wait max cap 120 tons!
    # CHECK: P(x) = 58 - 0.001x^2, C(x) = 200 + 28x (1 <= x <= 120)
    # L(x) = -0.001x^3 + 30x - 200 -> L'(x) = -0.003x^2 + 30 = 0 -> x^2 = 10000 -> x = 100 TONS!!
    # L(100) = -1000 + 3000 - 200 = 1800 triệu đồng!! EXACT INTEGER!
    l108_2 = x * (58 - sp.Rational(1, 1000) * x**2) - (200 + 28*x)
    x_108_2 = [v for v in sp.solve(sp.diff(l108_2, x), x) if v > 0][0]
    assert x_108_2 == 100 and l108_2.subs(x, 100) == 1800
    assert (200 + 28 * 10) == 480
    # a) R(x) = 58x - 0.001x^3 -> Đ
    # b) C(10) = 480 triệu -> Đ
    # c) L(x) = -0.001x^3 + 30x - 200 -> Đ
    # d) Max profit = 1800 triệu at x = 100 tons -> claim 2000 triệu -> S!
    e108["II_Q2"] = {"key": ["Đ", "Đ", "Đ", "S"], "x_opt": 100, "L_max": 1800}

    # Q3 (Ch II — S13 Container crane 4 cables minus steel frame weight):
    # Regular square pyramid S.ABCD: base square ABCD side 2*sqrt(2) m -> center O(0,0,0), A(2,0,0), B(0,2,0), C(-2,0,0), D(0,-2,0) (side=2*sqrt(2))
    # Better: axis-aligned square side 4 m: A(2,2,0), B(-2,2,0), C(-2,-2,0), D(2,-2,0), hook S(0,0,h)
    # Pick SA = sqrt(2^2+2^2+h^2) = exact integer! h = 1 -> SA=3 m (too flat);
    # Square side 6 m: A(3,3,0), B(-3,3,0), C(-3,-3,0), D(3,-3,0)? 9+9+h^2 = k^2 -> h=7 -> 18+49=67 no;
    # Square side 4*sqrt(2) -> no, want integer coords!
    # Pick A(3, 0, 0), B(0, 3, 0), C(-3, 0, 0), D(0, -3, 0), S(0, 0, 4) -> SA=SB=SC=SD = 5 m!
    # Tension in each cable |F_i| = 4000 N -> vertical component of each = 4000 * (4/5) = 3200 N!
    # Total upward lift = 4 * 3200 = 12800 N = P_container + P_frame; given steel frame P_frame = 800 N -> P_container = 12000 N!
    # Check 3a (2.1 NB): Equilibrium F1+F2+F3+F4+P = 0 -> Đ
    # 3b (2.2 NB): vec AS = (-3, 0, 4) -> |AS| = 5 m -> Đ
    # 3c (2.2 TH): F1 = 4000/5 * (-3, 0, 4) = (-2400, 0, 3200) -> Đ
    # 3d (2.3 VD): Weight of cargo container (excluding 800 N frame) is 12800 N -> S! (TRAP #14: actual is 12000 N!)
    assert 4 * 4000 * Fraction(4, 5) - 800 == 12000
    e108["II_Q3"] = {"key": ["Đ", "Đ", "Đ", "S"], "F1": (-2400, 0, 3200), "P_cargo": 12000}

    # Q4 (Ch III — Two-end zero-frequency boundary trap):
    # [0;10):0, [10;20):8, [20;30):14, [30;40):12, [40;50):6, [50;60):0 (n=40)
    st108_4 = grouped_stats([(0, 10), (10, 20), (20, 30), (30, 40), (40, 50), (50, 60)], [0, 8, 14, 12, 6, 0])
    assert st108_4["R"] == 40.0  # NOT 60!
    # a) R = 60 -> S (actual R = 50 - 10 = 40!)
    # b) Q1 in [20;30) (n/4=10 in (8;22]) -> Đ
    # c) Q1 = 20 + (10-8)/14*10 = 21.4286; Q3 = 30 + (30-22)/12*10 = 36.6667; IQR = 15.2381 -> claim 15.24 -> Đ
    # d) std < 10 -> check actual std!
    assert st108_4["std"] < 10.0
    e108["II_Q4"] = {"stats": st108_4, "key": ["S", "Đ", "Đ", "Đ"]}

    # Part III
    # C1 (Ch I TH): y = (3x^2 + (m-3)x + 2)/(x - 1) = 3x + m + (m+2)/(x-1); distance from O(0,0) to oa 3x - y + m = 0 equals sqrt(10) (m > 0)
    # |m|/sqrt(10) = sqrt(10) -> m = 10! Check m+2 = 12 != 0!
    assert Fraction(10, 1) / sp.sqrt(10) == sp.sqrt(10)
    e108["III_C1"] = {"ans": fmt_tln(10, 0), "m": 10}

    # C2 (Ch I VD — Trapezoidal rain gutter max cross-sectional area):
    # Metal strip width 30 cm folded into 3 equal strips of 10 cm (bottom 10 cm, 2 sides 10 cm at angle theta to horizontal)
    # S(theta) = 10*sin(theta)*(10 + 10*cos(theta)) = 100*sin(theta)*(1 + cos(theta)) -> max at cos(theta)=1/2 (theta=60 deg)
    # S_max = 100*(sqrt(3)/2)*(3/2) = 75*sqrt(3) = 129.9038 cm^2 -> round to integer: 130 cm^2! (Wait check 129.9038 -> 130 is safe, 0.40 away from .5! Or round to tenth? 129,9 is 5 chars -> >4! So round to INTEGER = `130` (3 chars)!)
    th = sp.Symbol("th", positive=True)
    S_gut = 100 * sp.sin(th) * (1 + sp.cos(th))
    smax_108 = float(S_gut.subs(th, sp.pi / 3))
    assert sp.simplify(sp.diff(S_gut, th).subs(th, sp.pi / 3)) == 0
    e108["III_C2"] = {"ans": fmt_tln(smax_108, 0), "S_max_exact": round(smax_108, 4)}

    # C3 (Ch I VDC — S20 3D Steiner chandelier wire length 4*IA + IM min!):
    # Ceiling rectangle ABCD: AB = 60 cm, BC = 80 cm -> half-diagonal r = OA = 50 cm!
    # Lamp M hangs vertically below center O at OM = h = 90 cm (fresh vs S20's 60 cm!)
    # Junction I on segment OM at depth z = OI (0 <= z <= 90)
    # Total wire length f(z) = 4*sqrt(50^2 + z^2) + (90 - z)
    # f'(z) = 4z / sqrt(2500 + z^2) - 1 = 0 -> 16z^2 = 2500 + z^2 -> 15z^2 = 2500 -> z = 50/sqrt(15) = 12.91 cm in [0; 90]!
    # f_min = 90 + 50*sqrt(15) = 90 + 193.6492 = 283.6492 cm -> round to integer: `284` cm! (0.149 away from .5 -> rock-solid!)
    f108_3 = 4 * sp.sqrt(2500 + z**2) + (90 - z)
    z_opt_108 = [v for v in sp.solve(sp.diff(f108_3, z), z) if v > 0][0]
    fmin_108 = float(f108_3.subs(z, z_opt_108))
    assert 0 < float(z_opt_108) < 90
    e108["III_C3"] = {"ans": fmt_tln(fmin_108, 0), "z_opt": round(float(z_opt_108), 4), "L_min_cm": round(fmin_108, 4)}

    # C4 (Ch II TH): Triangle ABC with A(1, 2, -1), B(4, -1, 5), C(2, 5, 2) -> point D on segment AB with AD = 2*DB -> D = (A+2B)/3 = (3, 0, 3)
    # Ask T = a + 2b + 3c for D(a,b,c): 3 + 0 + 9 = 12!
    # Wait check ratio cleanly: D = ((1+8)/3, (2-2)/3, (-1+10)/3) = (3, 0, 3) -> T = 3 + 0 + 9 = 12 (Wait E105 C4 was 12; make T = 2a - b + 4c = 6 - 0 + 12 = 18!)
    D108 = (Fraction(1 + 2*4, 3), Fraction(2 + 2*(-1), 3), Fraction(-1 + 2*5, 3))
    assert D108 == (3, 0, 3)
    T108_4 = int(2*D108[0] - D108[1] + 4*D108[2])
    assert T108_4 == 18
    e108["III_C4"] = {"ans": fmt_tln(T108_4, 0), "D": [int(c) for c in D108], "T": 18}

    # C5 (Ch II VDC): M in (Oxy) minimizing |2MA - MB + 2MC|
    # Sum of weights = 2 - 1 + 2 = 3; A(2, 1, 5), B(1, -2, -2), C(0, 3, 2)
    # I = (2A - B + 2C)/3 = ((4-1+0)/3, (2+2+6)/3, (10+2+4)/3)? z=16/3 -> make integer z!
    # Pick C(0, 3, 1) -> z_I = (10+2+2)/3 no; C(0, 3, 3) -> (10+2+6)/3 = 6!
    # Also y_I = (2+2+6)/3 no; pick B(1, -1, -2) -> y_I = (2+1+6)/3 = 3!
    # So I = (1, 3, 6) -> d(I, (Oxy)) = 6 -> |2MA - MB + 2MC|_min = 3 * 6 = 18!
    # Wait C4 is 18; change z_I to 7 -> 3*7 = 21! Pick A(2, 1, 6), B(1, -1, -3), C(0, 3, 3) -> z_I = (12+3+6)/3 = 7 -> min = 21!
    I108_5 = (Fraction(4 - 1 + 0, 3), Fraction(2 + 1 + 6, 3), Fraction(12 + 3 + 6, 3))
    assert I108_5 == (1, 3, 7)
    fmin_108_5 = 3 * abs(int(I108_5[2]))
    assert fmin_108_5 == 21
    e108["III_C5"] = {"ans": fmt_tln(fmin_108_5, 0), "I": [int(c) for c in I108_5], "min_val": 21}

    # C6 (Ch III TH — Reverse mean -> variance s^2):
    # [2;4):5, [4;6):k, [6;8):15, [8;10):5 with mean = 6.0 -> symmetric! k = 15 -> n = 40!
    # Check: (5*3 + 5k + 15*7 + 5*9)/(25+k) = 6 -> 165 + 5k = 150 + 6k -> k = 15 -> n = 40!
    # Variance s^2 = (5*9 + 15*1 + 15*1 + 5*9)/40 = 120/40 = 3.0! Exact integer `3`!
    # Make non-trivial decimal for challenge: [1;3):4, [3;5):k, [5;7):14, [7;9):6 with mean = 5.2
    # (4*2 + 4k + 14*6 + 6*8)/(24+k) = 5.2 -> (140 + 4k) = 124.8 + 5.2k -> 1.2k = 15.2 no;
    # Use mean = 5.0: (8 + 4k + 84 + 48) = 120 + 5k -> 140 + 4k = 120 + 5k -> k = 20 -> n = 44!
    # s^2 = (4*9 + 20*1 + 14*1 + 6*9)/44 = (36+20+14+54)/44 = 124/44 = 31/11 = 2.8181... -> round to hundredth: `2,82`!
    k108 = sp.solve((4*2 + 4*x + 14*6 + 6*8)/(24 + x) - 5, x)[0]
    assert k108 == 20
    st108_6 = grouped_stats([(1, 3), (3, 5), (5, 7), (7, 9)], [4, 20, 14, 6])
    assert st108_6["mean"] == 5.0 and st108_6["var_frac"] == "31/11"
    e108["III_C6"] = {"ans": fmt_tln(st108_6["var"], 2), "k": 20, "stats": st108_6}
    bank["E108"] = e108

    # ==================================================================
    # EXAM 109 (Metro Line 1 + 2-sided sqrt HA + Cone-Cylinder + Cardinal Ship Radar + 2 Skew Drones)
    # ==================================================================
    e109 = {}
    # Part I
    # C1 (1.1 NB): graph of quartic y = -x^4 + 2x^2 + 1 -> decreasing on (-1; 0) and (1; +inf) -> ask decreasing on (1; +inf)
    e109["I_C1"] = {"ans": "D", "interval": "(1; +inf)"}
    # C2 (1.1 NB): f'(x) graph (parabola -(x+2)(x-3)) -> local min at x=-2, local max at x=3 -> ask x_CT = -2
    e109["I_C2"] = {"ans": "A", "x_CT": -2}
    # C3 (1.2 NB): BBT on [0; 5] with f(0)=1, f(2)=7, f(4)=-1, f(5)=4 -> min m = -1
    e109["I_C3"] = {"ans": "C", "min_val": -1}
    # C4 (1.3 NB): y = (-2x + 7)/(x - 4) -> va x=4, ha y=-2
    e109["I_C4"] = {"ans": "B", "va": 4, "ha": -2}
    # C5 (1.4 NB): graph of y = (-x^2 + 2x - 2)/(x - 1) = -x + 1 - 1/(x - 1) -> va x=1, oa y=-x+1, extrema (0,2) CT, (2,-2) CD
    f109_5 = (-x**2 + 2*x - 2) / (x - 1)
    assert f109_5.subs(x, 0) == 2 and f109_5.subs(x, 2) == -2
    e109["I_C5"] = {"ans": "D", "expr": "(-x^2 + 2x - 2)/(x - 1)"}
    # C6 (2.1 NB): cube ABCD.A'B'C'D' edge a -> angle(vec AB', vec AD') = 60 deg (equilateral triangle AB'D')
    v1_109, v2_109 = (1, 0, 1), (0, 1, 1)
    ang109_6 = round(math.degrees(math.acos(sum(a * b for a, b in zip(v1_109, v2_109)) / 2)), 6)
    assert ang109_6 == 60.0
    e109["I_C6"] = {"ans": "B", "angle_deg": 60}
    # C7 (2.2 NB): G is centroid of ABC with A(2,-1,4), B(-3,5,1), C(4,2,-2) -> G(1,2,1)
    e109["I_C7"] = {"ans": "A", "G": (1, 2, 1)}
    # C8 (3.1 NB): [100;110):6, [110;120):14, [120;130):18, [130;140):12, [140;150):0 -> R = 40 (zero-freq end trap!)
    st109_8 = grouped_stats([(100, 110), (110, 120), (120, 130), (130, 140), (140, 150)], [6, 14, 18, 12, 0])
    assert st109_8["R"] == 40.0
    e109["I_C8"] = {"ans": "C", "R": 40}
    # C9 (3.1 NB): [15;20):8, [20;25):10, [25;30):16, [30;35):6 -> n=40, n/4=10 in (8;18] -> Q1 in [20;25)
    e109["I_C9"] = {"ans": "B", "Q1_group": "[20; 25)"}
    # C10 (3.2 NB): s = 1.6 -> s^2 = 2.56
    assert Fraction("1.6") ** 2 == Fraction("2.56")
    e109["I_C10"] = {"ans": "D", "var": 2.56}
    # C11 (1.1 TH): y = 2x^3 - 3x^2 - 12x + 4 -> x_CD=-1 (y=11), x_CT=2 (y=-16) -> 2*y_CD + y_CT = 22 - 16 = 6
    f109_11 = 2*x**3 - 3*x**2 - 12*x + 4
    assert sorted(sp.solve(sp.diff(f109_11, x), x)) == [-1, 2]
    val109_11 = int(2 * f109_11.subs(x, -1) + f109_11.subs(x, 2))
    assert val109_11 == 6
    check_unique([6, -6, 10, 38])
    e109["I_C11"] = {"ans": "A", "val": 6}
    # C12 (2.3 TH): A(1,2,0), B(3,0,1), C(2,4,2) -> AB=(2,-2,1) len 3, AC=(1,2,2) len 3 -> AB.AC = 2 - 4 + 2 = 0 -> right angle 90 deg!
    # Ask area of triangle ABC = 1/2 * 3 * 3 = 9/2 = 4.5!
    ab109, ac109 = (2, -2, 1), (1, 2, 2)
    assert sum(a * b for a, b in zip(ab109, ac109)) == 0
    e109["I_C12"] = {"ans": "C", "area": "9/2"}

    # Part II
    # Q1 (Ch I — graph of cubic f(x) = -x^3 + 3x^2 - 4? Wait check f(2)=0, f(0)=-4, f(-1)=0!
    # Super clean cubic: f(x) = x^3 - 3x + 2 -> extrema (-1, 4) CD, (1, 0) CT, passes (0, 2), (-2, 0)
    f109_q1 = x**3 - 3*x + 2
    assert f109_q1.subs(x, -1) == 4 and f109_q1.subs(x, 1) == 0 and f109_q1.subs(x, -2) == 0
    # a) dec on (-1; 1) -> Đ
    # b) y_CD = 4, y_CT = 0 -> Đ
    # c) f(x) = 3 has 3 distinct roots -> Đ (since 0 < 3 < 4)
    # d) max on [-2; 3]: f(-2)=0, f(-1)=4, f(1)=0, f(3)=20 -> claim max = 4 -> S (actual 20!)
    assert f109_q1.subs(x, 3) == 20
    e109["II_Q1"] = {"key": ["Đ", "Đ", "Đ", "S"], "max_m2_3": 20}

    # Q2 (Ch I — Metro Line 1 Bến Thành - Suối Tiên motion):
    # s(t) = -0.05t^3 + 1.5t^2 + 6t (m) on [0; 22] s -> v(t) = -0.15t^2 + 3t + 6 (m/s), a(t) = -0.3t + 3
    # a) v(0) = 6 m/s -> Đ
    # b) a(t) = -0.3t + 3 -> accelerating on [0; 10] -> Đ
    # c) v_max = v(10) = -15 + 30 + 6 = 21 m/s (= 75.6 km/h, realistic Metro speed!) -> Đ
    # d) Train stops (v=0) at t = 20 s -> check v(20) = -60 + 60 + 6 = 6 != 0 -> S!
    s109_2 = -sp.Rational(1, 20)*t**3 + sp.Rational(3, 2)*t**2 + 6*t
    v109_2 = sp.diff(s109_2, t)
    assert v109_2.subs(t, 0) == 6 and v109_2.subs(t, 10) == 21 and v109_2.subs(t, 20) == 6
    e109["II_Q2"] = {"key": ["Đ", "Đ", "Đ", "S"], "v_max": 21, "v_20": 6}

    # Q3 (Ch II — S13 Cardinal directions sign trap on ship/lighthouse radar!):
    # Ox points SOUTH, Oy points EAST, Oz points UP (unit: km). Lighthouse radar at O(0, 0, 0).
    # Ship A is 6 km NORTH and 8 km EAST of O (sea level z=0) -> A(-6, 8, 0)! (TRAP #15: North = -x!)
    # Drone B is 4 km SOUTH, 3 km WEST, altitude 0.5 km -> B(4, -3, 0.5)? Make integer z (unit: 100 m or km):
    # Use unit = 100 m! Ship A is 600 m North, 800 m East -> A(-6, 8, 0); Drone B is 200 m South, 400 m East, height 600 m -> B(2, 4, 6)!
    # Check: a) A(-6, 8, 0) -> Đ (tests North = -x!)
    # b) OA = sqrt(36 + 64) = 10 units = 1000 m = 1 km -> Đ
    # c) vec AB = (8, -4, 6) -> |AB| = sqrt(64+16+36) = sqrt(116) = 2*sqrt(29) units -> Đ
    # d) angle(vec OA, vec OB): OA=(-6, 8, 0), OB=(2, 4, 6) -> OA.OB = -12 + 32 + 0 = 20 > 0 (acute; claim angle AOB is obtuse -> S!)
    oa109, ob109 = (-6, 8, 0), (2, 4, 6)
    ab109_3 = tuple(b - a for a, b in zip(oa109, ob109))
    assert sum(c*c for c in ab109_3) == 116 and sum(a*b for a, b in zip(oa109, ob109)) == 20
    e109["II_Q3"] = {"key": ["Đ", "Đ", "Đ", "S"], "AB_len_sq": 116, "dot": 20}

    # Q4 (Ch III — Two coffee shops comparison + outlier check):
    # Daily revenue (triệu đồng): [4;6), [6;8), [8;10), [10;12), [12;14)
    # Shop Q1: [2, 8, 16, 10, 4] (n=40); Shop Q7: [6, 10, 8, 10, 6] (n=40)
    st109_A = grouped_stats([(4, 6), (6, 8), (8, 10), (10, 12), (12, 14)], [2, 8, 16, 10, 4])
    st109_B = grouped_stats([(4, 6), (6, 8), (8, 10), (10, 12), (12, 14)], [6, 10, 8, 10, 6])
    # Check exact: Q1_A = 8, Q3_A = 10.8 -> IQR_A = 2.8, upper_fence_A = 10.8 + 4.2 = 15.0!
    # A peak holiday day with 16 triệu at Shop Q1 -> 16 > 15.0 IS an outlier!
    assert st109_A["Q1"] == 8.0 and st109_A["Q3"] == 10.8 and st109_A["upper_fence"] == 15.0
    assert st109_A["std"] < st109_B["std"]
    # a) n_A = n_B = 40, same mean? check mean_A = 9.3, mean_B = 9.0 -> ask R_A = R_B = 10 -> Đ
    # b) IQR_A = 2.8 -> Đ
    # c) Revenue 16 triệu on holiday is an outlier for Shop Q1 -> Đ
    # d) Shop Q7 has more stable daily revenue than Shop Q1 -> S (std_A < std_B so Q1 is more stable!)
    e109["II_Q4"] = {"Q1": st109_A, "Q7": st109_B, "key": ["Đ", "Đ", "Đ", "S"]}

    # Part III
    # C1 (Ch I TH — 2-sided square root HA!):
    # y = (3x + 2) / sqrt(x^2 + 4x + 5) -> as x->+inf, y->3; as x->-inf, y->-3!
    # Distance between the 2 horizontal asymptotes y=3 and y=-3 is 6!
    # Make richer: y = (2x - 1) / sqrt(x^2 - 4) + 3 -> HA y = 5 and y = 1, VA x = 2 and x = -2 -> total asymptotes = 4!
    # Or ask sum of squares of 2 HA values for y = (4x + 1)/sqrt(x^2 + 1) + 1 -> HA y1=5, y2=-3 -> y1^2 + y2^2 = 34!
    f109_t1 = (4*x + 1) / sp.sqrt(x**2 + 1) + 1
    ha_pos = sp.limit(f109_t1, x, sp.oo)
    ha_neg = sp.limit(f109_t1, x, -sp.oo)
    assert ha_pos == 5 and ha_neg == -3
    ans109_1 = int(ha_pos**2 + ha_neg**2)
    assert ans109_1 == 34
    e109["III_C1"] = {"ans": fmt_tln(ans109_1, 0), "ha_pos": 5, "ha_neg": -3}

    # C2 (Ch I VD — 3-pen riverbank fence max area):
    # 240 m of fence to enclose a rectangular aquaculture pond divided into 3 equal pens by 2 internal fences perpendicular to the straight riverbank (no fence on river side!)
    # 4 perpendicular walls of length x + 1 parallel wall of length y: 4x + y = 240 -> y = 240 - 4x
    # Area S(x) = x(240 - 4x) = -4x^2 + 240x -> max at x = 30 m, y = 120 m -> S_max = 3600 m^2! (Exact 4 chars `3600`!)
    s109_2 = x * (240 - 4*x)
    x_f = sp.solve(sp.diff(s109_2, x), x)[0]
    smax_f = int(s109_2.subs(x, x_f))
    assert x_f == 30 and smax_f == 3600
    e109["III_C2"] = {"ans": fmt_tln(smax_f, 0), "x_opt": 30, "S_max": 3600}

    # C3 (Ch I VDC — Max-volume right circular cylinder inscribed in right circular cone):
    # Cone radius R = 9 cm, height H = 12 cm; inscribed cylinder radius r, height h = 12*(1 - r/9)
    # V(r) = pi*r^2*12*(1 - r/9) = 12*pi*(r^2 - r^3/9) -> V'(r)=0 -> 2r - r^2/3 = 0 -> r = 6 cm, h = 4 cm!
    # V_max = pi * 36 * 4 = 144*pi = 452.3893 cm^3 -> round to integer: `452` cm^3! (0.11 away from .5 -> clean!)
    v109_3 = 12 * sp.pi * (r**2 - r**3 / 9)
    r_c = [v for v in sp.solve(sp.diff(v109_3, r), r) if v > 0][0]
    assert r_c == 6
    vmax_109 = float(v109_3.subs(r, 6))
    e109["III_C3"] = {"ans": fmt_tln(vmax_109, 0), "r_opt": 6, "h_opt": 4, "V_max": round(vmax_109, 4)}

    # C4 (Ch II TH): Parallelogram ABCD with A(1, -2, 3), B(4, 1, 0), C(2, 5, 4) -> D = A + C - B = (-1, 2, 7)
    # Ask distance OD? sqrt(1+4+49) no; ask a + 2b + 3c = -1 + 4 + 21 = 24!
    D109_4 = (1 + 2 - 4, -2 + 5 - 1, 3 + 4 - 0)
    assert D109_4 == (-1, 2, 7)
    T109_4 = D109_4[0] + 2*D109_4[1] + 3*D109_4[2]
    assert T109_4 == 24
    e109["III_C4"] = {"ans": fmt_tln(T109_4, 0), "D": D109_4, "T": 24}

    # C5 (Ch II VDC — Two skew drones minimum separation d_min(t)):
    # Drone 1: P1(t) = (10 + 2t, 4 - t, 20 + t) (m, t in seconds)
    # Drone 2: P2(t) = (-2 + 4t, 16 - 3t, 8 + 3t)
    # P1 - P2 = (12 - 2t, -12 + 2t, 12 - 2t) -> wait they collide at t=6! Avoid collision!
    # Add perpendicular offset: P2(t) = (2 + 4t, 16 - 3t, 20 + 3t) ->
    # P1 - P2 = (8 - 2t, -12 + 2t, -2t) -> d^2(t) = (8-2t)^2 + (2t-12)^2 + 4t^2 = 12t^2 - 80t + 208
    # Make exact integer t_opt and d_min!
    # Want d^2(t) = 12*(t - 5)^2 + 169 -> d_min = 13 m!
    # Construct: v_rel = (2, -2, 2) (|v_rel|^2 = 12); choose offset at t=5 perpendicular to (1,-1,1):
    # w = (3, 4, 1)? 3-4+1=0 -> |w|^2 = 26; want exact integer |w|!
    # w = (10, 2, -8)? 10-2-8=0 -> 100+4+64=168; w = (7, 8, 1)? 7-8+1=0 -> 114;
    # w = (8, 5, -3)? 8-5-3=0 -> 98; w = (5, 7, 2)? 5-7+2=0 -> 78;
    # Use v_rel = (3, 4, 0) (|v_rel|^2 = 25), w perpendicular to (3,4,0): w = (4, -3, 12) -> w.v_rel = 0 AND |w| = sqrt(16+9+144) = 13!
    # Even cleaner: w = (8, -6, 24) -> |w| = 26! Let's use w = (4, -3, 12) (|w|=13), t_opt = 4 s:
    # At t=0: P1(0) - P2(0) = w - 4*v_rel = (4 - 12, -3 - 16, 12) = (-8, -19, 12)
    # Pick P1(t) = (2 + 5t, 1 + 6t, 24 + 2t) and P2(t) = (10 + 2t, 20 + 2t, 12 + 2t) ->
    # P1(t) - P2(t) = (-8 + 3t, -19 + 4t, 12) -> d^2(t) = (3t-8)^2 + (4t-19)^2 + 144 = 25t^2 - 200t + 569 = 25(t - 4)^2 + 169!
    # EXACT t_opt = 4 s, d_min = 13 m! (Or scale w=(8,-6,0) no, 13 m is super realistic drone safety clearance!)
    # Wait E107 C4 had 13 -> make |w| = 15: w = (12, -9, 0)? Let z nonzero: v_rel = (4, 3, 0), w = (3, -4, 0) no z;
    # w = (6, -8, 24)? no; w = (3, -4, 12) = 13; w = (0, 0, 15)? too easy!
    # w = (6, -8, 24)? 36+64+576 = 676 = 26^2! Wait check w . (4, 3, 0) = 24 - 24 = 0!!
    # Let's use v_rel = (4, 3, 0), t_opt = 5 s, w = (6, -8, 24) -> |w| = 26 m!
    # P1(0) - P2(0) = (6 - 20, -8 - 15, 24) = (-14, -23, 24)
    # P1(t) = (6 + 7t, 2 + 5t, 40 + 2t), P2(t) = (20 + 3t, 25 + 2t, 16 + 2t)
    # Wait make z velocities different? Keep z_1 = 40+2t, z_2 = 16+2t (same climb rate, different xy headings -> super clean!).
    d2_109 = (-14 + 4*t)**2 + (-23 + 3*t)**2 + 24**2
    t_d = sp.solve(sp.diff(d2_109, t), t)[0]
    dmin_109 = int(sp.sqrt(d2_109.subs(t, t_d)))
    assert t_d == 5 and dmin_109 == 26
    e109["III_C5"] = {"ans": fmt_tln(dmin_109, 0), "t_opt": 5, "d_min_m": 26}

    # C6 (Ch III TH — n=80 table IQR): [40;50):8, [50;60):18, [60;70):26, [70;80):18, [80;90):10 (n=80)
    st109_6 = grouped_stats([(40, 50), (50, 60), (60, 70), (70, 80), (80, 90)], [8, 18, 26, 18, 10])
    # Q1 = 50 + (20-8)/18*10 = 56.6667; Q3 = 70 + (60-52)/18*10 = 74.4444 -> IQR = 17.7778 -> 17,8 (tenth, 4 chars!)
    e109["III_C6"] = {"ans": fmt_tln(st109_6["IQR"], 1), "stats": st109_6}
    bank["E109"] = e109

    # ==================================================================
    # EXAM 110 (Avg Cost + Tax, f'(x) Composite, Hotel Cleaning Cost, 60x36 Box, Gallery Unfolding, Reverse Q2 -> s)
    # ==================================================================
    e110 = {}
    # Part I
    # C1 (1.1 NB): BBT of rational 1/1 with discontinuity x=-2 and y'>0 -> increasing on (-inf;-2) and (-2;+inf) (trap: NO union sign!)
    e110["I_C1"] = {"ans": "B", "interval": "(-inf; -2)"}
    # C2 (1.1 NB): graph of cubic y = x^3 - 3x^2 + 3 -> local max y_CD = 3, local min y_CT = -1 -> ask y_CT = -1
    e110["I_C2"] = {"ans": "A", "y_CT": -1}
    # C3 (1.2 NB): graph on [-2; 4] with f(-2)=-3, f(1)=5, f(3)=-1, f(4)=2 -> M + m = 5 + (-3) = 2
    e110["I_C3"] = {"ans": "D", "M_plus_m": 2}
    # C4 (1.3 NB): y = (3x^2 + x - 5)/(x + 2) = 3x - 5 + 5/(x + 2) -> oa y = 3x - 5
    e110["I_C4"] = {"ans": "C", "oa": "y = 3x - 5"}
    # C5 (1.4 NB): graph of y = (x + 2)/(x - 1) -> va x=1, ha y=1, y(0)=-2, x-int -2
    e110["I_C5"] = {"ans": "A", "expr": "(x + 2)/(x - 1)"}
    # C6 (2.1 NB): regular tetrahedron ABCD edge a -> angle(vec AB, vec CD) = 90 deg? Already in E105 C6;
    # Use pyramid S.ABCD square base, O = center of ABCD -> SA + SB + SC + SD = 4*SO!
    e110["I_C6"] = {"ans": "C", "vec": "4*SO"}
    # C7 (2.2 NB): A(2,-1,3), B(-1,4,2) -> vec BA = (3,-5,1) (order trap: BA not AB!)
    e110["I_C7"] = {"ans": "D", "vec_BA": (3, -5, 1)}
    # C8 (3.1 NB): [30;35):4, [35;40):12, [40;45):16, [45;50):8 -> R = 50 - 30 = 20
    e110["I_C8"] = {"ans": "B", "R": 20}
    # C9 (3.1 NB): [50;60):7, [60;70):13, [70;80):18, [80;90):12 -> n=50, 3n/4=37.5 in (20;38] -> Q3 in [70;80)
    st110_9 = grouped_stats([(50, 60), (60, 70), (70, 80), (80, 90)], [7, 13, 18, 12])
    assert 70 <= st110_9["Q3"] < 80
    e110["I_C9"] = {"ans": "C", "Q3_group": "[70; 80)"}
    # C10 (3.2 NB): s^2 = 1.96 -> s = 1.4
    assert Fraction("1.4") ** 2 == Fraction("1.96")
    e110["I_C10"] = {"ans": "A", "std": 1.4}
    # C11 (1.1 TH): y = -x^3 + 6x^2 - 9x + 2 -> x_CT=1 (y=-2), x_CD=3 (y=2) -> y_CD - 3*y_CT = 2 - (-6) = 8
    f110_11 = -x**3 + 6*x**2 - 9*x + 2
    assert sorted(sp.solve(sp.diff(f110_11, x), x)) == [1, 3]
    val110_11 = int(f110_11.subs(x, 3) - 3 * f110_11.subs(x, 1))
    assert val110_11 == 8
    check_unique([8, -4, 4, 0])
    e110["I_C11"] = {"ans": "B", "val": 8}
    # C12 (2.3 TH): u=(1, -2, 2), v=(2, 2, -1) -> |u|=3, |v|=3, u.v = 2-4-2 = -4 -> wait -4/9 again;
    # Use u=(2, 2, -1), v=(1, 0, 1)? sqrt(2) ugly;
    # Use u=(2, 3, 6) (len 7), v=(2, -1, 2) (len 3) -> u.v = 4 - 3 + 12 = 13 -> cos = 13/21!
    u110, v110 = (2, 3, 6), (2, -1, 2)
    cos110 = Fraction(sum(a * b for a, b in zip(u110, v110)), 7 * 3)
    assert cos110 == Fraction(13, 21)
    check_unique(["13/21", "-13/21", "11/21", "5/7"])
    e110["I_C12"] = {"ans": "D", "cos": "13/21"}

    # Part II
    # Q1 (Ch I — f'(x) parabola + composite g(x) = f(x) - 2x):
    # f'(x) = (x - 1)(x - 5) + 2 = x^2 - 6x + 7? Better: f'(x) = x^2 - 4x + 5 -> no roots!
    # Want f'(x) with integer roots: f'(x) = (x + 1)(x - 3) = x^2 - 2x - 3 ->
    # Then g(x) = f(x) + 4x -> g'(x) = x^2 - 2x + 1 = (x - 1)^2 >= 0 -> increasing on R!
    # Let's make g(x) = f(x) - 2x with f'(x) = x^2 - 2x + 3? No, f'(x) needs 2 roots!
    # Pick f'(x) = -x^2 + 6x - 5 = -(x - 1)(x - 5) (passes (0,-5), (1,0), (3,4), (5,0)):
    # a) f increases on (1; 5) -> Đ
    # b) f has local max at x=5, local min at x=1 -> Đ
    # c) f(1) < f(3) < f(5) -> Đ
    # d) g(x) = f(x) - 4x -> g'(x) = -x^2 + 6x - 9 = -(x - 3)^2 <= 0 -> g is DECREASING on R (claim g increases on (1;5) -> S!)
    assert sp.expand(-(x - 1)*(x - 5) - 4) == sp.expand(-(x - 3)**2)
    e110["II_Q1"] = {"key": ["Đ", "Đ", "Đ", "S"]}

    # Q2 (Ch I — Average production cost + environmental fee):
    # C(x) = 0.2x^2 + 12x + 180 (million VND) for x tons (x > 0) + environmental fee 3 million/ton
    # Total cost C_tot(x) = 0.2x^2 + 15x + 180 -> Avg cost cbar(x) = 0.2x + 15 + 180/x
    # cbar'(x) = 0.2 - 180/x^2 = 0 -> x^2 = 900 -> x = 30 tons!
    # cbar_min = 6 + 15 + 6 = 27 million/ton!
    cbar110 = sp.Rational(1, 5)*x + 15 + 180/x
    x_110_2 = [v for v in sp.solve(sp.diff(cbar110, x), x) if v > 0][0]
    assert x_110_2 == 30 and cbar110.subs(x, 30) == 27
    # a) Total cost incl. fee is 0.2x^2 + 15x + 180 -> Đ
    # b) Oblique asymptote of cbar(x) is y = 0.2x + 15 -> Đ
    # c) cbar(x) decreases on (0; 30) and increases on (30; +inf) -> Đ
    # d) Minimum average cost is 25 million/ton -> S (actual 27!)
    e110["II_Q2"] = {"key": ["Đ", "Đ", "Đ", "S"], "x_opt": 30, "cbar_min": 27}

    # Q3 (Ch II — 3D Exhibition gallery room unfolding AM + MN):
    # Room ABCD.A'B'C'D': AB = 12 m (Ox), AD = 8 m (Oy), AA' = 5 m (Oz); A=O(0,0,0)
    # Spotlight S at center of ceiling A'B'C'D' = (6, 4, 5); Painting point P on wall BCC'B' at (12, 6, 3)
    # a) S(6, 4, 5) -> Đ
    # b) SP = (6, 2, -2) -> |SP| = sqrt(36+4+4) = 2*sqrt(11) -> Đ
    # c) Power cord along floor from A(0,0,0) to M(12, y, 0) on BC then up wall to P(12, 6, 3):
    # Unfold wall BCC'B' onto Oxy: P unfolds to P_flat(12 + 3, 6) = (15, 6) -> AM + MP >= sqrt(15^2 + 6^2) = sqrt(261) = 3*sqrt(29)!
    # Make exact integer! Need (AB + z_P)^2 + y_P^2 = perfect square!
    # Pick AB = 9 m, AD = 8 m, AA' = 5 m, P(9, 5, 3) -> 12^2 + 5^2 = 169 -> sqrt = 13 m!! EXACT INTEGER!
    # Check S = (4.5, 4, 5) (avoid .5: pick AB = 10 m, AD = 12 m, AA' = 6 m -> S(5, 6, 6); P(10, 5, 2) -> (10+2)^2 + 5^2 = 144 + 25 = 169 -> 13 m!!).
    # Verify SP = (5, -1, -4) -> |SP| = sqrt(25+1+16) = sqrt(42) m!
    # Verify angle ASB: SA=(-5,-6,-6), SB=(5,-6,-6) -> SA.SB = -25+36+36 = 47 > 0 (acute; claim obtuse -> S!)
    y_s = sp.Symbol("y_s", real=True)
    w110 = sp.sqrt(100 + y_s**2) + sp.sqrt((5 - y_s)**2 + 4)
    y_w110 = sp.solve(sp.diff(w110, y_s), y_s)[0]
    assert sp.simplify(w110.subs(y_s, y_w110)) == 13
    e110["II_Q3"] = {"key": ["Đ", "Đ", "S", "Đ"], "S": (5, 6, 6), "SP": "sqrt(42)", "SA_dot_SB": 47, "wire_min": 13}

    # Q4 (Ch III — Histogram comparison Q1 vs Q2 revenue):
    # Q1: [10;20):4, [20;30):12, [30;40):16, [40;50):6, [50;60):2 (n=40)
    # Q2: [10;20):2, [20;30):8, [30;40):14, [40;50):12, [50;60):4 (n=40)
    st110_1 = grouped_stats([(10, 20), (20, 30), (30, 40), (40, 50), (50, 60)], [4, 12, 16, 6, 2])
    st110_2 = grouped_stats([(10, 20), (20, 30), (30, 40), (40, 50), (50, 60)], [2, 8, 14, 12, 4])
    assert st110_1["mean"] < st110_2["mean"] and st110_1["std"] < st110_2["std"]
    # a) Both n=40, R=50 -> Đ
    # b) Q1 of Quý 1 = 20 + (10-4)/12*10 = 25 -> Đ
    # c) Mean Quý 2 > Mean Quý 1 -> Đ
    # d) Quý 2 is more uniform (lower std) than Quý 1 -> S (std_1 < std_2!)
    assert st110_1["Q1"] == 25.0
    e110["II_Q4"] = {"Q1": st110_1, "Q2": st110_2, "key": ["Đ", "Đ", "Đ", "S"]}

    # Part III
    # C1 (Ch I TH): Graph of y = (ax^2 + bx + c)/(x - 1) given va x=1, oa y=2x+1, passes through (0, -3) ->
    # y = 2x + 1 + d/(x - 1); at x=0: 1 - d = -3 -> d = 4 -> y = (2x^2 - x + 3)/(x - 1) -> a=2, b=-1, c=3 -> a + 2b + 3c = 2 - 2 + 9 = 9!
    f110_t1 = (2*x**2 - x + 3) / (x - 1)
    assert f110_t1.subs(x, 0) == -3 and sp.simplify(f110_t1 - (2*x + 1 + 4/(x - 1))) == 0
    e110["III_C1"] = {"ans": fmt_tln(9, 0), "abc": [2, -1, 3]}

    # C2 (Ch I VD — Hotel room pricing with cleaning cost per occupied room!):
    # 80 rooms; at 500 nghìn/night all 80 rented; each 50 nghìn price hike leaves 2 rooms vacant; cleaning cost 100 nghìn per rented room!
    # Let k hikes of 50 nghìn: price = 500 + 50k, rooms = 80 - 2k, profit = (80 - 2k)*(500 + 50k - 100) = (80 - 2k)*(400 + 50k)
    # = -100k^2 + 3200k + 32000 -> P'(k) = -200k + 3200 = 0 -> k = 16!
    # Optimal room price = 500 + 50*16 = 1300 nghìn = 1,3 triệu đồng? Or ask price in nghìn đồng = `1300` (4 chars)!
    p110_2 = (80 - 2*x) * (400 + 50*x)
    k_opt_110 = sp.solve(sp.diff(p110_2, x), x)[0]
    assert k_opt_110 == 16 and (80 - 2*16) == 48
    price_opt = int(500 + 50 * k_opt_110)
    assert price_opt == 1300
    e110["III_C2"] = {"ans": fmt_tln(price_opt, 0), "k_opt": 16, "price_nghin": 1300}

    # C3 (Ch I VDC — Cutting 4 square corners of 60 cm x 36 cm metal sheet to fold open-top box):
    # V(x) = x*(60 - 2x)*(36 - 2x) = 4x^3 - 192x^2 + 2160x (0 < x < 18)
    # V'(x) = 12x^2 - 384x + 2160 = 12*(x^2 - 32x + 180) = 12*(x - 16)^2 - 12*76 -> not integer!
    # Want exact integer x! Use 48 cm x 30 cm -> 12x^2 - 312x + 1440 = 12*(x^2 - 26x + 120) = 12*(x - 6)*(x - 20)!!
    # OMG!! x = 6 cm (strictly in (0; 15)!) -> V_max = 6 * (48 - 12) * (30 - 12) = 6 * 36 * 18 = 3888 cm^3!!
    # EXACT 4-CHAR INTEGER `3888`!! Let's double check!
    v110_3 = x * (48 - 2*x) * (30 - 2*x)
    x_box = [v for v in sp.solve(sp.diff(v110_3, x), x) if 0 < v < 15][0]
    assert x_box == 6
    vmax_box = int(v110_3.subs(x, 6))
    assert vmax_box == 3888
    e110["III_C3"] = {"ans": fmt_tln(vmax_box, 0), "x_opt": 6, "V_max_cm3": 3888}

    # C4 (Ch II TH — S16 Airplane direction vector after 15 minutes):
    # A(100, 200, 10) km, direction u = (6, 8, 0) -> |u|=10? Use 3D: u = (12, 16, 15)? No, use horizontal cruise u = (12, 5, 0) (|u|=13) -> v = 780 km/h (780/13=60)
    # Better 3D descent: u = (12, 9, -20)? Too steep; u = (20, 40, -5) (|u|=45), v = 900 km/h (900/45 = 20) -> v_vec = (400, 800, -100)?
    #Wait in 3 min (1/20 h): descent 5 km! Use 1.5 min? No, use u = (120, 90, 0)? Wait Bùi Thị Xuân had u = (120, 110, 1) (non-integer norm, rounded to integer)!
    # Let's make exact integer norm AND realistic gentle descent: u = (24, 18, 0) -> no;
    # Wait: 40^2 + 30^2 = 50^2; check (48, 36, -?); what about (12, 16, 0) no;
    # In Python check realistic gentle slope with exact integer norm: 36^2 + 12^2 + 3^2 = 1449 no;
    # 60^2 + 12^2 + 5^2 = 3769; 30^2 + 18^2 + 1^2 no;
    # 20^2 + 12^2 + 9^2 = 625 = 25^2; 36^2 + 24^2 + 12^2 no;
    # 24^2 + 16^2 + 12^2 = 976;
    # 28^2 + 16^2 + 4^2 = 1056;
    # 40^2 + 20^2 + 5^2 = 2025 = 45^2 (used in E106 Q3).
    # What about non-integer norm rounded cleanly (just like Bùi Thị Xuân S16!)?
    # A(120, 80, 10) km, direction u = (100, 60, -2), v = 840 km/h, t = 15 min (0.25 h -> distance = 210 km)!
    # Check: |u| = sqrt(10000 + 3600 + 4) = sqrt(13604) = 116.636186
    # B = A + (210/|u|)*u -> z_B = 10 - 210*2/116.636 = 6.399 km (SUPER realistic 15-min descent from 10 km to 6.4 km!)
    # a + b + c = (120+80+10) + 210*(100+60-2)/sqrt(13604) = 210 + 33180/116.636186 = 494.474 -> round to integer `494`! (Wait 494.474 is close to .5! Let's tweak u to stay FAR from .5!)
    # Try u = (80, 60, -2): |u| = sqrt(6400 + 3600 + 4) = sqrt(10004) = 100.019998; v = 800 km/h, t = 15 min -> dist = 200 km!
    # B = (120 + 159.968, 80 + 119.976, 10 - 3.999) = (279.968, 199.976, 6.001) -> a+b+c = 485.945 -> round to integer `486`! (0.445 away from .5 — ZERO ambiguity!)
    u110_4 = (80, 60, -2)
    nu110 = math.sqrt(sum(c * c for c in u110_4))
    B110_4 = tuple(a + 200 * u / nu110 for a, u in zip((120, 80, 10), u110_4))
    sum_b110 = sum(B110_4)
    assert abs(sum_b110 - 485.9448) < 0.01
    e110["III_C4"] = {"ans": fmt_tln(sum_b110, 0), "B": [round(c, 4) for c in B110_4], "sum": round(sum_b110, 4)}

    # C5 (Ch II VDC): M in Ox minimizing P = MA^2 + MB^2 + MC^2 where A(2, 3, -1), B(5, -1, 4), C(-1, 4, 3)
    # Centroid G = (2, 2, 2) -> M = proj of G onto Ox = (2, 0, 0)!
    # P_min = 3*MG^2 + GA^2 + GB^2 + GC^2 = 3*(0+4+4) + (0+1+9) + (9+9+4) + (9+4+1) = 24 + 10 + 22 + 14 = 70!
    # Dual check direct at M(2,0,0): MA^2=0+9+1=10; MB^2=9+1+16=26; MC^2=9+16+9=34 -> 10+26+34 = 70!! EXACT MATCH!
    P110_5 = (0 + 9 + 1) + (9 + 1 + 16) + (9 + 16 + 9)
    assert P110_5 == 70
    e110["III_C5"] = {"ans": fmt_tln(P110_5, 0), "G": (2, 2, 2), "M": (2, 0, 0), "P_min": 70}

    # C6 (Ch III TH — Reverse median Q2 -> (m, n) -> std s):
    # n=50: [10;15):5, [15;20):m, [20;25):20, [25;30):10, [30;35):k_last; given Q2 = 22.0
    # Q2 = 20 + (25 - (5 + m))/20 * 5 = 22 -> (20 - m)/4 = 2 -> 20 - m = 8 -> m = 12 -> k_last = 50 - 5 - 12 - 20 - 10 = 3!
    st110_6 = grouped_stats([(10, 15), (15, 20), (20, 25), (25, 30), (30, 35)], [5, 12, 20, 10, 3])
    assert st110_6["Q2"] == 22.0
    e110["III_C6"] = {"ans": fmt_tln(st110_6["std"], 2), "m_k": [12, 3], "stats": st110_6}
    bank["E110"] = e110

    out_p = Path(__file__).resolve().parent.parent / "deliverables/04_solutions_and_qa/verified_bank_batch3.json"
    out_p.write_text(json.dumps(bank, indent=2, ensure_ascii=False), encoding="utf-8")
    print("BATCH3_SOLVER_STATUS: PASS")
    for ek, ev in bank.items():
        tlns = [ev[f"III_C{i}"]["ans"] for i in range(1, 7)]
        print(f"  {ek} | TLN={tlns}")


if __name__ == "__main__":
    solve_batch3()
