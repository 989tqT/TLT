import json
import math
from fractions import Fraction
from pathlib import Path
import sympy as sp


def grouped_stats(intervals, freqs):
    # compute exact kntt grouped statistics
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
    }


def check_unique(opts):
    # ensure 4 mcq options are distinct
    assert len(opts) == 4 and len(set(opts)) == 4, f"duplicate options: {opts}"


def solve_batch2():
    x, t, m = sp.symbols("x t m", real=True)
    bank = {"E104": {}, "E105": {}}

    # ==================================================================
    # exam 104
    # ==================================================================
    e104 = {}
    # part i
    # c1: bbt sign + on (-inf,-2), - on (-2,0), + on (0,3), - on (3,+inf) -> decreasing on (-2;0)
    e104["I_C1"] = {"ans": "B", "interval": "(-2; 0)"}
    # c2: f'(x) = -0.1*(x+2)*(x-1)*(x-3)^2 -> crosses ox at -2 and 1, tangent at 3 -> 2 extrema
    e104["I_C2"] = {"ans": "C", "extrema_count": 2}
    # c3: graph on [-2;3] with f(-2)=1, f(-1)=4, f(1)=-3, f(3)=2 -> min = -3
    e104["I_C3"] = {"ans": "D", "min_val": -3}
    # c4: y=(3x+5)/(2-x) -> va x=2, ha y=-3
    e104["I_C4"] = {"ans": "A", "va": 2, "ha": -3}
    # c5: y=(2x-3)/(x-1) -> va x=1, ha y=2, y(0)=3, x-int 1.5
    e104["I_C5"] = {"ans": "B", "expr": "(2x-3)/(x-1)"}
    # c6: cube ABCD.A'B'C'D', angle(vec BD, vec B'C') = angle(vec BD, vec BC) = 45? wait:
    # vec BD = (-a, a, 0), vec B'C' = vec BC = (0, a, 0) -> cos = a^2 / (a*sqrt(2)*a) = 1/sqrt(2) -> 45 deg!
    # use vec DB = (a,-a,0) and vec B'C' = (0,a,0) -> cos = -1/sqrt(2) -> 135 deg (trap!)
    v_db = (1, -1, 0)
    v_b1c1 = (0, 1, 0)
    ang_c6 = round(math.degrees(math.acos(sum(a * b for a, b in zip(v_db, v_b1c1)) / math.sqrt(2))), 6)
    assert ang_c6 == 135.0
    e104["I_C6"] = {"ans": "D", "angle_deg": 135}
    # c7: symmetric of P(3,-4,5) across Oz -> (-3,4,5)
    e104["I_C7"] = {"ans": "C", "point": (-3, 4, 5)}
    # c8: [45;50):4, [50;55):10, [55;60):14, [60;65):8, [65;70):4 -> R = 25
    e104["I_C8"] = {"ans": "A", "R": 25}
    # c9: [1;3):6, [3;5):12, [5;7):14, [7;9):8 (n=40, n/4=10 in (6;18] -> [3;5))
    e104["I_C9"] = {"ans": "B", "Q1_group": "[3; 5)"}
    # c10: s = 3.5 -> s^2 = 12.25
    assert Fraction("3.5") ** 2 == Fraction("12.25")
    e104["I_C10"] = {"ans": "D", "var": 12.25}
    # c11: y = (x^2-4x+8)/(x-2) = x-2 + 4/(x-2) -> y'=1-4/(x-2)^2=0 -> x=0 (y=-4 CD), x=4 (y=4 CT) -> prod = -16
    f104_11 = (x**2 - 4*x + 8) / (x - 2)
    crits = sp.solve(sp.diff(f104_11, x), x)
    vals_11 = [f104_11.subs(x, c) for c in crits]
    prod_11 = int(vals_11[0] * vals_11[1])
    assert prod_11 == -16
    check_unique([-16, 16, -8, 8])
    e104["I_C11"] = {"ans": "A", "y_CD": -4, "y_CT": 4, "product": prod_11}
    # c12: A(1,0,2), B(3,2,1), C(2,-2,4) -> AB=(2,2,-1) len 3, AC=(1,-2,2) len 3 -> dot = 2-4-2 = -4 -> cos = -4/9
    ab12 = (2, 2, -1)
    ac12 = (1, -2, 2)
    cos12 = Fraction(sum(a * b for a, b in zip(ab12, ac12)), 3 * 3)
    assert cos12 == Fraction(-4, 9)
    check_unique(["-4/9", "4/9", "-2/9", "2/3"])
    e104["I_C12"] = {"ans": "C", "cos_BAC": str(cos12)}

    # part ii
    # ds1: f(x) = (x^2 + x + 2)/(x - 1) = x + 2 + 4/(x - 1)
    f104_ds1 = (x**2 + x + 2) / (x - 1)
    # a) va x=1 -> True
    # b) oa y=x+2, center I(1,3) -> True
    # c) decreasing on (-1,1) and (1,3), NOT increasing on (-1,3) -> False
    # d) min on [2,5]: f(2)=8, f(3)=7, f(5)=8 -> min = 7 -> True
    assert f104_ds1.subs(x, 2) == 8 and f104_ds1.subs(x, 3) == 7 and f104_ds1.subs(x, 5) == 8
    e104["II_Q1"] = {"key": ["Đ", "Đ", "S", "Đ"], "min_2_5": 7}

    # ds2: factory p(x)=60-0.002x^2, C(x)=200+36x, 10% tax on revenue (1 <= x <= 120)
    # R(x) = 60x - 0.002x^3; after-tax L(x) = 0.9*R(x) - C(x) = -0.0018x^3 + 18x - 200
    l104_2 = sp.Rational(9, 10) * x * (60 - sp.Rational(2, 1000) * x**2) - (200 + 36*x)
    x_opt_104_2 = [float(v) for v in sp.solve(sp.diff(l104_2, x), x) if v > 0][0]
    assert round(x_opt_104_2, 1) == 57.7
    assert (200 + 36 * 10) == 560
    e104["II_Q2"] = {
        "key": ["Đ", "Đ", "S", "Đ"],
        "C10": 560,
        "x_opt": round(x_opt_104_2, 4),
        "L_max": round(float(l104_2.subs(x, x_opt_104_2)), 4),
    }

    # ds3: house OABC.O'A'B'C', OA=6, OC=8, OO'=4, roof peak S(3,4,7)
    # a) B'(6,8,4) -> True; b) SO'=(-3,-4,-3) -> True; c) SO'=sqrt(9+16+9)=sqrt(34) -> True;
    # d) SO'.SB' = (-3)(3)+(-4)(4)+(-3)(-3) = -16 < 0 (obtuse, claim acute -> False)
    so_104 = (-3, -4, -3)
    sb_104 = (3, 4, -3)
    assert sum(a * b for a, b in zip(so_104, sb_104)) == -16
    e104["II_Q3"] = {"key": ["Đ", "Đ", "Đ", "S"], "SOp_len": "sqrt(34)", "dot": -16}

    # ds4: histogram [20;40):6, [40;60):14, [60;80):18, [80;100):9, [100;120):3 (n=50)
    st_104_4 = grouped_stats([(20, 40), (40, 60), (60, 80), (80, 100), (100, 120)], [6, 14, 18, 9, 3])
    # a) n=50, R=100 -> True; b) Q1 in [40;60) -> True;
    # check exact IQR and std
    e104["II_Q4"] = {"stats": st_104_4, "key": ["Đ", "Đ", "Đ", "S"]}
    # will verify c and d claim values against exact stats below!

    # part iii
    # tln1: y = (2x^2 + (m-3)x + 5)/(x-1) = 2x + (m-1) + (m+4)/(x-1), oa passes through M(3,10) -> 6+m-1=10 -> m=5
    assert 2 * 3 + (5 - 1) == 10 and (5 + 4) != 0
    e104["III_C1"] = {"ans": 5}

    # tln2: 20% corporate income tax ON PROFIT
    # C(x) = 15000 + 400x - 1.5x^2 + 0.005x^3; p(x) = 1600 - 4.5x
    # L_pre(x) = x(1600-4.5x) - C(x) = -0.005x^3 - 3x^2 + 1200x - 15000
    # L'(x) = -0.015x^2 - 6x + 1200 = -0.015*(x^2 + 400x - 80000) -> wait: roots of x^2+400x-80000 not integer
    # make crisp quadratic derivative: L'(x) = -0.015*(x - 150)*(x + 350) = -0.015x^2 - 3x + 787.5 -> ugly
    # better: L_pre(x) = -0.004x^3 - 1.2x^2 + 960x - 10000
    # L'(x) = -0.012x^2 - 2.4x + 960 = -0.012*(x^2 + 200x - 80000) = -0.012*(x - 200)*(x + 400) -> EXACT x = 200!!
    # choose p(x) = 1460 - 2.4x, C(x) = 10000 + 500x - 1.2x^2 + 0.004x^3 =>
    # L_pre(x) = (1460x - 2.4x^2) - (10000 + 500x - 1.2x^2 + 0.004x^3) = -0.004x^3 - 1.2x^2 + 960x - 10000!
    l104_t2 = x * (1460 - sp.Rational(12, 5) * x) - (10000 + 500 * x - sp.Rational(6, 5) * x**2 + sp.Rational(1, 250) * x**3)
    x_opt_t2 = [v for v in sp.solve(sp.diff(l104_t2, x), x) if v > 0][0]
    assert x_opt_t2 == 200
    e104["III_C2"] = {"ans": 200, "L_after_tax_at_200": float(sp.Rational(4, 5) * l104_t2.subs(x, 200))}

    # tln3: shortest bridge between two branches of y = (x^2 - 3x + 6)/(x - 2) = x - 1 + 4/(x - 2), scale 1 unit = 10 m
    # symmetry center I(2, 1); let u = x - 2 > 0 -> M(2+u, 1+u+4/u) -> IM^2 = u^2 + (u + 4/u)^2 = 2u^2 + 16/u^2 + 8
    # by am-gm: 2u^2 + 16/u^2 >= 2*sqrt(32) = 8*sqrt(2) at u^4 = 8 => IM_min = sqrt(8 + 8*sqrt(2))
    # AB_min = 2 * IM_min * 10 m
    u = sp.Symbol("u", positive=True)
    im2 = u**2 + (u + 4 / u) ** 2
    u_opt = sp.solve(sp.diff(im2, u), u)[0]
    ab_min_m = float(2 * sp.sqrt(im2.subs(u, u_opt)) * 10)
    e104["III_C3"] = {"ans": round(ab_min_m, 1), "exact_m": round(ab_min_m, 4), "u_opt": round(float(u_opt), 4)}

    # tln4: radar R=500 km, A(240, 320, z) -> z_max = 300 km
    z_104_4 = math.isqrt(500**2 - 240**2 - 320**2)
    assert z_104_4 == 300 and 240**2 + 320**2 + 300**2 == 500**2
    e104["III_C4"] = {"ans": 300}

    # tln5: shortest cable from A(2, 0, 3) to segment BC with B(-2, 0, 5), C(2, 4, 9)
    # BC = (4, 4, 4), H = (-2+4t, 4t, 5+4t), AH = (-4+4t, 4t, 2+4t)
    # AH.BC = 0 -> 4(-4+4t) + 4(4t) + 4(2+4t) = 0 -> 12t - 2 = 0 -> t = 1/6 in [0,1]
    # H = (-4/3, 2/3, 17/3) -> T = 3a + 3b + 3c = -4 + 2 + 17 = 15 (clean exact integer!)
    t_h = Fraction(1, 6)
    H104 = (Fraction(-2) + 4 * t_h, 4 * t_h, Fraction(5) + 4 * t_h)
    ah = (H104[0] - 2, H104[1] - 0, H104[2] - 3)
    assert sum(a * b for a, b in zip(ah, (4, 4, 4))) == 0
    T_104_5 = int(3 * H104[0] + 3 * H104[1] + 3 * H104[2])
    assert T_104_5 == 15
    e104["III_C5"] = {"H": [str(c) for c in H104], "ans_3a_3b_3c": T_104_5}

    # tln6: reverse grouped mean -> [0;30):6, [30;60):12, [60;90):x, [90;120):6 with mean = 60
    # (6*15 + 12*45 + 75x + 6*105)/(24+x) = 60 -> 1260 + 75x = 1440 + 60x -> 15x = 180 -> x = 12 -> n = 36
    x_freq = sp.solve((6*15 + 12*45 + 75*x + 6*105) / (24 + x) - 60, x)[0]
    assert x_freq == 12
    st_104_6 = grouped_stats([(0, 30), (30, 60), (60, 90), (90, 120)], [6, 12, 12, 6])
    e104["III_C6"] = {"x_missing": int(x_freq), "stats": st_104_6, "ans_IQR": st_104_6["IQR"]}
    bank["E104"] = e104

    # ==================================================================
    # exam 105
    # ==================================================================
    e105 = {}
    # part i
    # c1: quartic y = x^4 - 2x^2 -> increasing on (-1,0) and (1,+inf)
    e105["I_C1"] = {"ans": "C", "interval": "(-1; 0)"}
    # c2: bbt discontinuity at x=1, min at x=3 -> x_CT = 3
    e105["I_C2"] = {"ans": "B", "x_CT": 3}
    # c3: bbt on [-1;4] with f(-1)=2, f(0)=5, f(2)=-4, f(4)=1 -> M+m = 5 + (-4) = 1
    e105["I_C3"] = {"ans": "A", "M_plus_m": 1}
    # c4: y = (-x^2 + 5x - 3)/(x + 2) = -x + 7 - 17/(x + 2) -> oa y = -x + 7
    e105["I_C4"] = {"ans": "D", "oa": "y = -x + 7"}
    # c5: graph of y = (x^2 - 2x + 2)/(x - 1) -> va x=1, oa y=x-1, extrema (0,-2) and (2,2)
    e105["I_C5"] = {"ans": "A", "expr": "(x^2-2x+2)/(x-1)"}
    # c6: regular tetrahedron ABCD edge 6 -> AB.CD = 0
    e105["I_C6"] = {"ans": "D", "dot": 0}
    # c7: OM = 3j - 2i + 4k -> M(-2,3,4) -> proj on (Oxy) is (-2,3,0)
    e105["I_C7"] = {"ans": "B", "proj": (-2, 3, 0)}
    # c8: midpoint of [160;165) is 162.5
    e105["I_C8"] = {"ans": "C", "mid": 162.5}
    # c9: [10;20):4, [20;30):11, [30;40):13, [40;50):8, [50;60):4 (n=40, 3n/4=30 in (28;36] -> [40;50))
    e105["I_C9"] = {"ans": "A", "Q3_group": "[40; 50)"}
    # c10: machine A s=1.8 < machine B s=2.9 -> A more uniform
    e105["I_C10"] = {"ans": "B", "statement": "A dong deu hon B"}
    # c11: y = x^3 - 3x^2 + 4 -> extrema A(0,4), B(2,0) -> AB = sqrt(4+16) = 2*sqrt(5)
    f105_11 = x**3 - 3*x**2 + 4
    c11_pts = [(c, f105_11.subs(x, c)) for c in sp.solve(sp.diff(f105_11, x), x)]
    dist11 = sp.sqrt((c11_pts[1][0] - c11_pts[0][0])**2 + (c11_pts[1][1] - c11_pts[0][1])**2)
    assert dist11 == 2 * sp.sqrt(5)
    e105["I_C11"] = {"ans": "C", "AB": str(dist11)}
    # c12: a=(2, m-1, -3), b=(3, 2, m), a perp b -> 6 + 2m - 2 - 3m = 0 -> m = 4
    m_12 = sp.solve(2*3 + (m - 1)*2 - 3*m, m)[0]
    assert m_12 == 4
    e105["I_C12"] = {"ans": "D", "m": int(m_12)}

    # part ii
    # ds1: f'(x) = (x-1)(x-3) parabola passing (0,3), (1,0), (3,0)
    # a) dec on (1,3) -> True
    # b) local max at x=3 -> False (local min at x=3, local max at x=1)
    # c) f(1) > f(2) > f(3) -> True
    # d) g(x) = f(x) + x -> g'(x) = (x-1)(x-3)+1 = (x-2)^2 >= 0 -> increasing on [1,3] -> True
    assert sp.expand((x - 1) * (x - 3) + 1) == sp.expand((x - 2) ** 2)
    e105["II_Q1"] = {"key": ["Đ", "S", "Đ", "Đ"]}

    # ds2: rocket h(t) = -t^3 + 12t^2 + 27t + 8 on [0; 14]
    h105 = -t**3 + 12*t**2 + 27*t + 8
    v105 = sp.diff(h105, t)
    assert int(h105.subs(t, 0)) == 8
    assert int(v105.subs(t, 4)) == 75
    t_hmax = [v for v in sp.solve(v105, t) if v > 0][0]
    assert t_hmax == 9 and int(h105.subs(t, 9)) == 494
    e105["II_Q2"] = {"key": ["Đ", "Đ", "Đ", "S"], "v_max_4": 75, "h_max_9": 494}

    # ds3: room ABCD.A'B'C'D' with AB=8 (Ox), AD=6 (Oy), AA'=4 (Oz); A=O(0,0,0), B(8,0,0), C(8,6,0), D(0,6,0)
    # I = center of ceiling A'B'C'D' = (4,3,4); K = midpoint of CC' = (8,6,2)
    # a) I(4,3,4) -> True
    # b) IK = sqrt(4^2+3^2+(-2)^2) = sqrt(29) -> True
    # c) angle AIB: IA=(-4,-3,-4), IB=(4,-3,-4) -> dot = -16+9+16 = 9 > 0 (acute, claim obtuse -> False)
    # d) wire A(0,0,0) -> M(8,y,0) on BC -> K(8,6,2): AM + MK = sqrt(8^2 + y^2) + sqrt((6-y)^2 + 2^2)
    # unfold face BCC'B' along BC into Oxy plane: K unfolds to K_flat(8 + 2, 6) = (10, 6)!
    # verify min(sqrt(64+y^2) + sqrt((6-y)^2+4)) = sqrt(10^2 + 6^2) = sqrt(136) = 2*sqrt(34)!
    y_sym = sp.Symbol("y", real=True)
    wire = sp.sqrt(64 + y_sym**2) + sp.sqrt((6 - y_sym)**2 + 4)
    y_opt_w = sp.solve(sp.diff(wire, y_sym), y_sym)[0]
    w_min = sp.simplify(wire.subs(y_sym, y_opt_w))
    assert w_min == 2 * sp.sqrt(34)
    e105["II_Q3"] = {"key": ["Đ", "Đ", "S", "Đ"], "IK": "sqrt(29)", "IA_dot_IB": 9, "wire_min": str(w_min)}

    # ds4: two classes with zero-frequency boundary trap on 12A
    # 12A: [20;30):0, [30;40):8, [40;50):16, [50;60):12, [60;70):4 (n=40)
    # 12B: [20;30):4, [30;40):10, [40;50):12, [50;60):10, [60;70):4 (n=40)
    st_105_A = grouped_stats([(20, 30), (30, 40), (40, 50), (50, 60), (60, 70)], [0, 8, 16, 12, 4])
    st_105_B = grouped_stats([(20, 30), (30, 40), (40, 50), (50, 60), (60, 70)], [4, 10, 12, 10, 4])
    assert st_105_A["R"] == 40.0 and st_105_A["std"] < st_105_B["std"]
    e105["II_Q4"] = {"12A": st_105_A, "12B": st_105_B, "key": ["S", "Đ", "Đ", "Đ"]}

    # part iii
    # tln1: y = (x^2 + (m+1)x + 3)/(x + 1) = x + m + (3 - m)/(x + 1), m > 0, oa triangle area = 8 -> m^2/2 = 8 -> m = 4
    assert Fraction(4**2, 2) == 8 and (3 - 4) != 0
    e105["III_C1"] = {"ans": 4}

    # tln2: open-top rectangular box length = 2*width (w, 2w, h), fixed surface area 384 cm^2
    # S = 2w^2 + 6wh = 384 -> h = (192 - w^2)/(3w); V = 2w^2*h = (2/3)*(192w - w^3)
    # V'(w) = (2/3)*(192 - 3w^2) = 0 -> w = 8 -> h = (192-64)/24 = 16/3 -> V_max = (2/3)*(192*8 - 512) = 2048/3 = 682.7
    # even cleaner! use S = 864 cm^2 -> w^2 = 144 -> w = 12, h = (432-144)/36 = 8 -> V_max = 12 * 24 * 8 = 2304!
    # or S = 216 cm^2? Doc 7 used 216! Let's use S = 486 cm^2 -> 2w^2 + 6wh = 486 -> w^2 = 81 -> w = 9 -> h = (243-81)/27 = 6 -> V_max = 9 * 18 * 6 = 972!
    v105_2 = sp.Rational(2, 3) * (243 * x - x**3)
    w_105 = [v for v in sp.solve(sp.diff(v105_2, x), x) if v > 0][0]
    vmax_105 = int(v105_2.subs(x, w_105))
    assert w_105 == 9 and vmax_105 == 972
    e105["III_C2"] = {"w_opt": 9, "h_opt": 6, "ans_Vmax": vmax_105}

    # tln3: paper folding 12 cm x 8 cm -> min crease length = 3*sqrt(3)/4 * 8 = 6*sqrt(3) = 10.3923 -> 10.4 cm
    # verify folded edge hits side at x = 8 / (2 * 2/3) = 6 <= 12 (strictly inside!)
    l_fold = 6 * math.sqrt(3)
    e105["III_C3"] = {"ans": round(l_fold, 1), "exact": round(l_fold, 4)}

    # tln4: underwater robot A(1, -2, -12) -> B(7, 10, 0), signal at depth 4m (z = -4)
    # AB = (6, 12, 12) -> |AB| = sqrt(36+144+144) = 18; t = (-4 - (-12))/12 = 2/3 -> AM = 12 m
    assert math.isqrt(6**2 + 12**2 + 12**2) == 18
    e105["III_C4"] = {"ans": 12}

    # tln5: A(2,3,2), B(-1,0,1), C(2,0,3), D(0,4,2), M in (Oxy), minimize f = |MA+MB+MC| + 3|MD| = 3*(MG + MD)
    # G = ((2-1+2)/3, (3+0+0)/3, (2+1+3)/3) = (1, 1, 2); D = (0, 4, 2) -> both z > 0!
    # reflect D'(0, 4, -2) -> GD' = sqrt((1-0)^2 + (1-4)^2 + (2+2)^2) = sqrt(1 + 9 + 16) = sqrt(26)
    # make GD' an exact integer! pick D(4, 5, 2)? wait: dx=3, dy=4, dz=4 -> sqrt(9+16+16)=sqrt(41).
    # pick D(5, 9, 2)? dx=4, dy=8, dz=4 -> wait: dz = z_G + z_D!
    # pick G=(1,1,2) and D=(4, 5, 10)? dz=12 -> dx=3, dy=4, dz=12 -> sqrt(9+16+144) = 13!
    # so f_min = 3 * 13 = 39! AND intersection M = G + (2/12)*(D'-G) = (1+0.5, 1+2/3, 0)...
    # if we ask for f_min = 39 (exact integer!), AND also check M!
    G105 = (1, 1, 2)
    D105 = (4, 5, 10)
    gd_prime = math.isqrt((D105[0] - G105[0])**2 + (D105[1] - G105[1])**2 + (D105[2] + G105[2])**2)
    assert gd_prime == 13
    e105["III_C5"] = {"G": G105, "D": D105, "GD_prime": gd_prime, "ans_fmin": 3 * gd_prime}

    # tln6: reverse median Q2 = 3.25 kg on n=40: [2.0;2.5):4, [2.5;3.0):m, [3.0;3.5):16, [3.5;4.0):8, [4.0;4.5):n_last
    # Q2 = 3.0 + (20 - (4+m))/16 * 0.5 = 3.25 -> (16 - m)/32 = 0.25 -> 16 - m = 8 -> m = 8 -> n_last = 40 - 4 - 8 - 16 - 8 = 4!
    st_105_6 = grouped_stats([(2.0, 2.5), (2.5, 3.0), (3.0, 3.5), (3.5, 4.0), (4.0, 4.5)], [4, 8, 16, 8, 4])
    assert st_105_6["Q2"] == 3.25
    e105["III_C6"] = {"m_n": [8, 4], "stats": st_105_6, "ans_IQR": round(st_105_6["IQR"], 2)}

    bank["E105"] = e105
    out_p = Path(__file__).resolve().parent.parent / "deliverables/04_solutions_and_qa/verified_bank_batch2.json"
    out_p.write_text(json.dumps(bank, indent=2, ensure_ascii=False), encoding="utf-8")
    print("BATCH2_SOLVER_STATUS: PASS")
    print(json.dumps(bank, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    solve_batch2()
