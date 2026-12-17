import json
import math
from fractions import Fraction
from pathlib import Path
import sympy as sp


def grouped_stats(intervals, freqs):
    # compute exact kntt grouped mean, variance, std, q1, q2, q3, iqr, range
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

    q1 = quantile(1, 4)
    q2 = quantile(1, 2)
    q3 = quantile(3, 4)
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


def run_audit():
    x, t, r = sp.symbols("x t r", real=True)
    res = {}

    # ------------------------------------------------------------------
    # doc 1: 4 hcmc mock exams (101, 104, 103, 102)
    # ------------------------------------------------------------------
    d1 = {}
    # de 101
    # ds1: f(x)=(x^2-2x+2)/(x-1) = x - 1 + 1/(x-1)
    f101_ds1 = (x**2 - 2*x + 2) / (x - 1)
    # ds2: h(t)=-t^3+9t^2+21t+5 on [0,10]
    h101 = -t**3 + 9*t**2 + 21*t + 5
    v101 = sp.diff(h101, t)
    d1["101_DS1_d_max_2_4"] = str(max(f101_ds1.subs(x, 2), f101_ds1.subs(x, 4)))
    d1["101_DS2_v_max_at_3"] = int(v101.subs(t, 3))
    d1["101_DS2_h_max_at_7"] = int(h101.subs(t, 7))
    d1["101_DS3_mid_z"] = (10 + 20) / 2
    d1["101_DS3_elev_deg"] = round(math.degrees(math.atan2(10, math.hypot(6, 8))), 4)
    d1["101_DS4_stats"] = grouped_stats([(11, 12), (12, 13), (13, 14), (14, 15), (15, 16)], [5, 12, 11, 8, 4])
    # tln 101
    # c1: y=x+sqrt(8-x^2) -> max 4 at x=2
    # c2: price 80+5k, audience 200-10k -> R(k)=(80+5k)(200-10k)
    k = sp.Symbol("k", real=True)
    r101_c2 = (80 + 5*k) * (200 - 10*k)
    k_opt = sp.solve(sp.diff(r101_c2, k), k)[0]
    # c3: oil rig 5*sqrt(x^2+36)+3*(10-x)
    c101_c3 = 5 * sp.sqrt(x**2 + 36) + 3 * (10 - x)
    x_opt_c3 = [v for v in sp.solve(sp.diff(c101_c3, x), x) if v >= 0][0]
    # c4: A(1,2,-1), B(3,0,2), C(0,4,1) -> D = A+C-B = (-2,6,-2) -> T=a+2b-c
    D101 = (1 + 0 - 3, 2 + 4 - 0, -1 + 1 - 2)
    # c5: A(1,2,3), B(5,5,9) reflect B'(5,5,-9) -> dist AB'
    # c6: [20;24):4, [24;28):10, [28;32):12, [32;36):10, [36;40):4
    d1["101_TLN"] = {
        "C1_max": 4,
        "C2_best_price": float(80 + 5 * k_opt),
        "C3_min_cost": float(c101_c3.subs(x, x_opt_c3)),
        "C4_D": D101,
        "C4_T": D101[0] + 2 * D101[1] - D101[2],
        "C5_min_len": math.sqrt((5 - 1)**2 + (5 - 2)**2 + (-9 - 3)**2),
        "C6_IQR": grouped_stats([(20, 24), (24, 28), (28, 32), (32, 36), (36, 40)], [4, 10, 12, 10, 4])["IQR"],
    }

    # de 104
    # ds3: S(3,4,6), O'(0,0,3), B'(6,8,3)
    so_p = (-3, -4, -3)
    sb_p = (3, 4, -3)
    dot_104_3d = sum(a * b for a, b in zip(so_p, sb_p))
    d1["104_DS3_dot_SOp_SBp"] = dot_104_3d
    d1["104_DS4_stats"] = grouped_stats([(800, 900), (900, 1000), (1000, 1100), (1100, 1200), (1200, 1300)], [7, 13, 21, 13, 6])
    # tln 104
    # c1: sqrt(x^2+3)/(x^2-4) -> 2 va (x=+-2), 1 ha (y=0) => 3
    # c2: 3x+y=120 -> S=x(120-3x) max at x=20 -> S=1200
    # c3: V=32=x^2*h -> h=32/x^2; cost=0.5*x^2 + 0.25*(4*x*h) = 0.5x^2 + 32/x (trieu)
    c104_c3 = sp.Rational(1, 2) * x**2 + 32 / x
    x_opt_104_c3 = [v for v in sp.solve(sp.diff(c104_c3, x), x) if v.is_real and v > 0][0]
    # c4: MA + 2MB = 0 -> M = (A + 2B)/3; A(1,4,-2), B(7,-2,4)
    M104 = ((1 + 14) / 3, (4 - 4) / 3, (-2 + 8) / 3)
    # c5: S=MA^2+2MB^2, M(x,0,z), A(1,3,2), B(4,6,5) -> min at proj of I=(A+2B)/3=(3,5,4) onto Oxz => (3,0,4)
    d1["104_TLN"] = {
        "C1_total_asym": 3,
        "C2_max_area": 1200,
        "C3_min_cost_trieu": round(float(c104_c3.subs(x, x_opt_104_c3)), 4),
        "C4_M": M104,
        "C4_P": sum(M104),
        "C5_x_plus_z": 3 + 4,
        "C6_IQR": grouped_stats([(0, 4), (4, 8), (8, 12), (12, 16), (16, 20)], [5, 11, 12, 8, 4])["IQR"],
    }

    # de 103
    # ds3: O(0,0,0), A(1,0,2), B(-1,2,2), C(0,-2,2)
    ob = (-1, 2, 2)
    oc = (0, -2, 2)
    d1["103_DS3_angle_OB_OC_deg"] = round(
        math.degrees(math.acos(sum(a * b for a, b in zip(ob, oc)) / (math.sqrt(9) * math.sqrt(8)))), 4
    )
    d1["103_DS4_12A"] = grouped_stats([(30, 45), (45, 60), (60, 75), (75, 90), (90, 105)], [4, 10, 14, 8, 4])
    d1["103_DS4_12B"] = grouped_stats([(30, 45), (45, 60), (60, 75), (75, 90), (90, 105)], [8, 8, 8, 8, 8])
    # tln 103
    # c1: y=(1/3)x^3-2x^2+3x+1 -> y'=x^2-4x+3=0 -> x=1,3 -> P=1+9=10
    # c2: box 24x15 cut x -> V=x(24-2x)(15-2x)
    v103_c2 = x * (24 - 2*x) * (15 - 2*x)
    x_opt_103_c2 = [v for v in sp.solve(sp.diff(v103_c2, x), x) if 0 < v < 7.5][0]
    # c3: parabola width 8, height 6 -> y = 6*(1 - x^2/16), rect area S(x) = 2x*6*(1-x^2/16)
    s103_c3 = 12 * x * (1 - x**2 / 16)
    x_opt_103_c3 = [v for v in sp.solve(sp.diff(s103_c3, x), x) if v > 0][0]
    # c4: A(1,2,3), B(2,3,3), C(2,2,4) -> AB=(1,1,0), AC=(1,0,1) -> cos=1/2 -> 60 deg
    # c5: 3T*cos(30)=3000 -> T = 2000/sqrt(3)
    d1["103_TLN"] = {
        "C1_P": 10,
        "C2_max_vol": float(v103_c2.subs(x, x_opt_103_c2)),
        "C3_max_area": round(float(s103_c3.subs(x, x_opt_103_c3)), 4),
        "C4_angle_deg": 60,
        "C5_T_exact": round(3000 / (3 * math.cos(math.radians(30))), 4),
        "C6_var": grouped_stats([(100, 110), (110, 120), (120, 130), (130, 140), (140, 150)], [3, 8, 15, 10, 4])["var"],
    }

    # de 102
    # ds3: A(0,0,20), B(600,800,520) -> AB=(600,800,500)
    d1["102_DS3_M_z"] = 20 + 0.25 * 500
    d1["102_DS3_elev_deg"] = round(math.degrees(math.atan2(500, math.hypot(600, 800))), 4)
    d1["102_DS4_stats"] = grouped_stats([(80, 90), (90, 100), (100, 110), (110, 120), (120, 130)], [6, 11, 16, 12, 5])
    # tln 102
    # c1: y=(mx+2)/(x-2) -> x=2, y=m -> 2*m=12 -> m=6
    # c2: T(t)=20+60t/(t^2+9) -> max at t=3 -> 20+10=30
    # c3: Norman window P = 2r + 2h + pi*r = 10 -> h = (10 - (2+pi)r)/2; S = 2rh + 0.5*pi*r^2 = 10r - (2 + pi/2)r^2
    s102_c3 = 10 * r - (2 + sp.pi / 2) * r**2
    r_opt_102 = sp.solve(sp.diff(s102_c3, r), r)[0]
    # c4: A(1,2,3), B(5,0,1), M(x,0,0), MA=MB -> (x-1)^2+13 = (x-5)^2+1 -> 8x=12 -> x=1.5
    # c5: A(1,2,3), B(2,-1,4), C(3,0,5) -> I=(A+2B-C)/2 = (1,0,3) -> T = 2*MI_min = 2*3 = 6
    d1["102_TLN"] = {
        "C1_m": 6,
        "C2_Tmax": 30,
        "C3_Smax": round(float(s102_c3.subs(r, r_opt_102)), 4),
        "C4_x": 1.5,
        "C5_Tmin": 6,
        "C6_std": grouped_stats([(10, 20), (20, 30), (30, 40), (40, 50)], [5, 10, 10, 5])["std"],
    }
    res["Doc1_HCMC_4De"] = d1

    # ------------------------------------------------------------------
    # doc 4: oxyz 60 mcq (check q40 duplicate options!)
    # ------------------------------------------------------------------
    # A(1,3,-1), B(3,-1,5), vector MA = 3*MB -> A - M = 3(B - M) -> 2M = 3B - A -> M = (4, -3, 8) -> Option D!
    # scalar MA = 3MB has two points on line AB: (7/3, 1/3, 3) and (4, -3, 8) — options B & C are identical!
    res["Doc4_Q40_MA_vec_eq_3MB"] = {
        "vector_solution": ((3*3 - 1)/2, (3*(-1) - 3)/2, (3*5 - (-1))/2),
        "defect": "Options B and C are identical (7/3; 1/3; 3); vector equation MA=3MB uniquely yields D(4;-3;8)",
    }

    # ------------------------------------------------------------------
    # doc 6: thpt tran phu - hoan kiem (ha noi)
    # ------------------------------------------------------------------
    d6 = {}
    # Q8 table has typo [60;75) with midpoint 62.5 (true interval [60;65))
    d6["TN_Q8_var_using_mids"] = grouped_stats([(40, 45), (45, 50), (50, 55), (55, 60), (60, 65), (65, 70)], [4, 14, 8, 10, 6, 2])["var"]
    # DS Q2: gypsum bags
    d6["DS_Q2_stats"] = grouped_stats([(48.5, 49), (49, 49.5), (49.5, 50), (50, 50.5), (50.5, 51), (51, 51.5)], [6, 2, 4, 4, 6, 8])
    # DS Q4d: cube edge 1, A(0,0,0), C(1,1,0), B'(1,0,1), D'(0,1,1) -> G = (2/3, 2/3, 2/3)
    # area GAC = 0.5 * |AC x AG|; AC=(1,1,0), AG=(2/3,2/3,2/3) -> cross=(2/3, -2/3, 0) -> norm = 2*sqrt(2)/3 -> area = sqrt(2)/3 != sqrt(6)/3!
    ac = sp.Matrix([1, 1, 0])
    ag = sp.Matrix([sp.Rational(2, 3), sp.Rational(2, 3), sp.Rational(2, 3)])
    d6["DS_Q4d_area_GAC"] = str(sp.Rational(1, 2) * ac.cross(ag).norm())
    # TLN Q3: 30 kids height
    d6["TLN_Q3_IQR"] = grouped_stats([(85, 90), (90, 95), (95, 100), (100, 105), (105, 110), (110, 115)], [1, 4, 8, 12, 3, 2])["IQR"]
    # TLN Q4: shot put
    d6["TLN_Q4_std"] = grouped_stats([(19, 19.5), (19.5, 20), (20, 20.5), (20.5, 21), (21, 21.5)], [13, 45, 24, 12, 6])["std"]
    # TLN Q5: S.ABC: SA=SB=SC=AB=AC=2, BC=2sqrt(2) -> SC.AB = SC.(SB-SA) = SC.SB - SC.SA
    # triangle SBC has 2,2,2sqrt(2) -> angle BSC=90 -> SC.SB=0; triangle SAC equil -> SC.SA = 2*2*cos(60)=2 -> SC.AB = -2
    d6["TLN_Q5_SC_dot_AB"] = -2
    # TLN Q6: K0(45,60,25) -> K1(45,60,19) -> K0K1=(0,0,-6) -> P = a+b-c = 6
    d6["TLN_Q6_P"] = 0 + 0 - (-6)
    res["Doc6_TranPhu_HN"] = d6

    # ------------------------------------------------------------------
    # doc 7: thpt le hong phong (stamped scan)
    # ------------------------------------------------------------------
    d7 = {}
    # DS Q3: A(1,3,4), B(1,-5,-2), C(4,-7,-8) -> BA=(0,8,6) len 10, BC=(3,-2,-6) len 7 -> cos ABC = (-16-36)/70 = -52/70 = -26/35!
    ba7 = (0, 8, 6)
    bc7 = (3, -2, -6)
    d7["DS_Q3d_cos_ABC"] = str(Fraction(sum(a * b for a, b in zip(ba7, bc7)), 10 * 7))
    # DS Q4: [20;40):8, [40;60):14, [60;80):10, [80;100):6, [100;120):2
    d7["DS_Q4_stats"] = grouped_stats([(20, 40), (40, 60), (60, 80), (80, 100), (100, 120)], [8, 14, 10, 6, 2])
    # TLN Q1: f(x)=-x^3+900x^2+56700x+450000 on [0,900] -> f'(x)=-3x^2+1800x+56700 = -3(x^2-600x-18900)
    f7_1 = -x**3 + 900*x**2 + 56700*x + 450000
    d7["TLN_Q1_x_opt"] = [float(v) for v in sp.solve(sp.diff(f7_1, x), x) if 0 <= v <= 900]
    # TLN Q2: open box length=2*width (w, 2w, h), surface = 2w^2 + 6wh = 216 -> h = (108-w^2)/(3w), V = 2w^2*h = (2/3)(108w - w^3)
    v7_2 = sp.Rational(2, 3) * (108*x - x**3)
    w_opt = [v for v in sp.solve(sp.diff(v7_2, x), x) if v > 0][0]
    d7["TLN_Q2_Vmax"] = float(v7_2.subs(x, w_opt))
    # TLN Q3: A(850,770,15) -> B(950,790,17) in 10 min -> +15 min: C = B + 1.5*(100,20,2) = (1100,820,20) -> T=1940
    d7["TLN_Q3_T"] = 1100 + 820 + 20
    # TLN Q4: radar R=400, A(185,290,z) -> z_max = sqrt(400^2 - 185^2 - 290^2)
    d7["TLN_Q4_zmax"] = round(math.sqrt(400**2 - 185**2 - 290**2), 4)
    # TLN Q5: A(-3,4,2), B(-5,6,2), C(-4,7,-1), AD=2AB+3AC -> D = A + 2(-2,2,0) + 3(-1,3,-3) = (-10,17,-7) -> S = -10+17-28 = -21
    D7 = (-3 + 2*(-2) + 3*(-1), 4 + 2*2 + 3*3, 2 + 2*0 + 3*(-3))
    d7["TLN_Q5_D"] = D7
    d7["TLN_Q5_S"] = D7[0] + D7[1] + 4 * D7[2]
    # TLN Q6: tripod S(0,0,20), A(0,-6,0) -> SA=(0,-6,-20); F1 along SA, 3*F1_z = -2 => F1_z = -2/3 -> scale k = (-2/3)/(-20) = 1/30
    # F1 = (0, -6/30, -20/30) = (0, -0.2, -2/3) -> T = 3a+5b+6c = 0 - 1 - 4 = -5
    d7["TLN_Q6_F1"] = (0, -0.2, -2/3)
    d7["TLN_Q6_T"] = round(3*0 + 5*(-0.2) + 6*(-2/3), 6)
    res["Doc7_LeHongPhong"] = d7

    # ------------------------------------------------------------------
    # doc 8: thpt thu duc (hcmc) - 5 exams (1201..1205)
    # ------------------------------------------------------------------
    d8 = {}
    # 1201 DS Q2: P(x)=45-0.001x^2, C(x)=100+30x -> H(x)=xP(x)-C(x)=-0.001x^3+15x-100 -> max at x=sqrt(5000)=70.71
    d8["1201_DS2_x_opt"] = round(math.sqrt(5000), 4)
    # 1201 DS Q4: [0;1):3, [1;2):15, [2;3):12, [3;4):9, [4;5):5, [5;6):1 (n=45)
    d8["1201_DS4_stats"] = grouped_stats([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [3, 15, 12, 9, 5, 1])
    # 1201 TLN Q5: river 800m wide, downstream 4000m, cost ratio 1.5:1 -> C(x) = 1.5*sqrt(800^2+x^2) + (4000-x)
    # C'(x)=0 -> 1.5x/sqrt(800^2+x^2)=1 -> 1.25x^2=800^2 -> x = 800/sqrt(1.25) = 715.5418 -> PB = 4000 - x = 3284.458 -> rounds to 3284, NOT 3285!
    x_1201_5 = 800 / math.sqrt(1.5**2 - 1)
    d8["1201_TLN5_PB_exact"] = round(4000 - x_1201_5, 4)
    d8["1201_TLN5_leaked_in_pdf"] = 3285
    # 1201 TLN Q6: A(1,3,-2), B(-1,-1,0), C(3,1,-1), D(0,2,-2); f = |MA+MB+MC| + 3|MD| = 3*(MG + MD) with G=(1,1,-1)
    # G and D are on same side of Oxy (z_G=-1, z_D=-2 < 0)! Reflect D'(0,2,2), intersect GD' with z=0:
    # G + t(D'-G) = (1-t, 1+t, -1+3t), z=0 => t=1/3 => M=(2/3, 4/3, 0) => T = a+b-c = 2
    d8["1201_TLN6_M"] = [str(Fraction(2, 3)), str(Fraction(4, 3)), "0"]
    d8["1201_TLN6_T"] = 2

    # 1202 DS Q3: house F(7,6,4), N(7,3,5), E(7,0,4) -> FN=(0,-3,1) len sqrt(10), FE=(0,-6,0) -> FN.FE = +18 (NOT -18!), cos=18/(6*sqrt(10))=3/sqrt(10) -> angle=18.43 deg!
    d8["1202_DS3_FN_dot_FE"] = 0*0 + (-3)*(-6) + 1*0
    d8["1202_DS3_angle_NFE_deg"] = round(math.degrees(math.acos(18 / (6 * math.sqrt(10)))), 4)
    # 1202 DS Q4: C(x)=x^3-3x^2-20x+500, price 220, 15% tax on revenue -> B(x)=220x, after-tax rev = 0.85*220x = 187x
    # L(x) = 187x - (x^3-3x^2-20x+500) = -x^3 + 3x^2 + 207x - 500
    l1202_4 = -x**3 + 3*x**2 + 207*x - 500
    x_opt_1202_4 = [float(v) for v in sp.solve(sp.diff(l1202_4, x), x) if 1 <= v <= 18]
    d8["1202_DS4_L5"] = float(l1202_4.subs(x, 5))
    d8["1202_DS4_x_opt"] = [round(v, 4) for v in x_opt_1202_4]
    # 1202 TLN Q4: y=(x^2+ax+b)/(x-2) has extremum (1,1) -> y=x+k+m/(x-2); at x=1: y'=1-m/(1-2)^2=0 -> m=1; y(1)=1+k-1=1 -> k=1
    # so y = x + 1 + 1/(x-2) -> center I(2,3). Shortest dist between two branches = 2*min_IM = 2*min sqrt((x-2)^2 + (x-2 + 1/(x-2))^2)
    # let u=x-2>0: d^2 = u^2 + (u+1/u)^2 = 2u^2 + 1/u^2 + 2 >= 2*sqrt(2) + 2 -> AB_min = 2*sqrt(2+2*sqrt(2)) units * 10m
    d8["1202_TLN4_bridge_m"] = round(2 * math.sqrt(2 + 2 * math.sqrt(2)) * 10, 4)
    # 1202 TLN Q5: 30x80 box, 5<=x<=8 -> V=x(30-2x)(80-2x)
    v1202_5 = x * (30 - 2*x) * (80 - 2*x)
    d8["1202_TLN5_x_opt"] = [round(float(v), 4) for v in sp.solve(sp.diff(v1202_5, x), x) if 5 <= v <= 8]

    # 1203 DS Q4: [1;2):3, [2;3):7, [3;4):10, [4;5):15, [5;6):2 (n=37)
    d8["1203_DS4_stats"] = grouped_stats([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [3, 7, 10, 15, 2])
    # 1203 TLN Q5: avg cost C(x)=8.3x+250+400/x -> total cost = 8.3x^2+250x+400; rev R(x)=1000x-2x^2; 15% tax on rev -> 0.85R(x)
    # L(x) = 0.85*(1000x-2x^2) - (8.3x^2+250x+400) = -10x^2 + 600x - 400 -> x_opt = 30
    d8["1203_TLN5_x_opt"] = 30
    # 1203 TLN Q6: B(-1,-1,4), C(1,3,6), A(1,0,2) -> BC=(2,4,2), H=(-1+2t, -1+4t, 4+2t), AH=(2t-2, 4t-1, 2t+2)
    # AH.BC=0 -> 2(2t-2)+4(4t-1)+2(2t+2)=0 -> 24t-4=0 -> t=1/6 in [0,1] -> H=(-2/3, -1/3, 13/3) -> b-c = -14/3 = -4.67
    d8["1203_TLN6_b_minus_c"] = round(-14 / 3, 4)

    # 1204 TLN Q3: histogram 30 kids Q1
    d8["1204_TLN3_Q1"] = grouped_stats([(85, 90), (90, 95), (95, 100), (100, 105), (105, 110), (110, 115)], [1, 4, 8, 12, 3, 2])["Q1"]
    # 1204 TLN Q5: river 100m, straight dist AB=1000m -> horizontal L=sqrt(1000^2-100^2)=sqrt(990000); v_swim = v_run/3
    # T(x) = 3*sqrt(100^2+x^2) + (L-x) -> 3x/sqrt(10000+x^2)=1 -> 8x^2=10000 -> x=100/sqrt(8) -> swim_dist = sqrt(10000+10000/8) = 100*3/sqrt(8) = 106.066 -> 106m
    d8["1204_TLN5_swim_m"] = round(100 * 3 / math.sqrt(8), 4)
    # 1204 TLN Q6: room Oxyz: left tree A(3, 0.5, 2), right tree B(0.3, 1.5, 2.5) -> reflect B'(0.3, 1.5, -2.5)
    # wait: dist to Oxz is y, dist to Oyz is x! check: left tree dist Oxz=0.5 (y=0.5), dist Oyz=3 (x=3), z=2 -> A(3,0.5,2); right tree y=1.5, x=0.3, z=2.5 -> B(0.3,1.5,2.5)
    d8["1204_TLN6_LED_min_m"] = round(math.sqrt((3 - 0.3)**2 + (0.5 - 1.5)**2 + (2 + 2.5)**2), 4)

    # 1205 TLN Q2: C(x)=16000+500x-1.6x^2+0.004x^3, p(x)=1700-7x, 20% tax ON PROFIT (does not shift argmax!)
    l1205_2 = x * (1700 - 7*x) - (16000 + 500*x - sp.Rational(8, 5)*x**2 + sp.Rational(1, 250)*x**3)
    d8["1205_TLN2_x_opt"] = [round(float(v), 4) for v in sp.solve(sp.diff(l1205_2, x), x) if v > 0]
    # 1205 TLN Q4: A(2,3,4), B(1,1,2) -> reflect B'(1,1,-2), line AB': (2-t, 3-2t, 4-6t), z=0 -> t=2/3 -> M(4/3, 5/3, 0) -> T=2m-n=1
    d8["1205_TLN4_T"] = round(2 * (4/3) - (5/3), 6)
    # 1205 TLN Q6: [0;30):5, [30;60):10, [60;90):x, [90;120):5, mean=60 -> (5*15+10*45+75x+5*105)/(20+x)=60 -> 1050+75x=1200+60x -> 15x=150 -> x=10
    d8["1205_TLN6_x"] = 10
    res["Doc8_ThuDuc_HCMC"] = d8

    # ------------------------------------------------------------------
    # doc 9: so gddt ha tinh (cv 4630) - verify official key
    # ------------------------------------------------------------------
    d9 = {}
    d9["TLN3_IQR"] = grouped_stats([(5, 10), (10, 15), (15, 20), (20, 25)], [3, 7, 6, 4])["IQR"]
    d9["TLN4_F"] = round(6 * math.sqrt(5), 4)
    # TL C3: f(x)=-3/32 x^3 + 27/32 x^2 - 45/32 x + 181/32, line 7x+2y-77=0
    f9 = -sp.Rational(3, 32)*x**3 + sp.Rational(27, 32)*x**2 - sp.Rational(45, 32)*x + sp.Rational(181, 32)
    x0_9 = 3 + 2 * sp.sqrt(37) / 3
    dist9 = float(100 * (77 - 7*x0_9 - 2*f9.subs(x, x0_9)) / sp.sqrt(53))
    d9["TL3_xM"] = round(float(x0_9), 4)
    d9["TL3_dist_m"] = round(dist9, 3)
    res["Doc9_HaTinh_CV4630"] = d9

    # ------------------------------------------------------------------
    # doc 10: so gddt phu tho - verify official key
    # ------------------------------------------------------------------
    d10 = {}
    # TLN Q1: P=50-0.0002x^2, fixed 150, var 35x, 5% tax on rev -> 0.95*x*(50-0.0002x^2) - 35x - 150
    l10 = sp.Rational(95, 100) * x * (50 - sp.Rational(2, 10000) * x**2) - 35*x - 150
    x10 = [v for v in sp.solve(sp.diff(l10, x), x) if 0 < v <= 200][0]
    d10["TLN1_profit_ty_dong"] = round(float(l10.subs(x, x10)) / 1000, 4)
    # TLN Q2: SA=3,SB=6,SC=8, ASB=60, BSC=90, CSA=120; 2SN+3NA=0 -> SN=3/5 SA; MS+2MB+3MC=0 -> SM=(1/3)SB+(1/2)SC
    # MN = SN - SM = (3/5)SA - (1/3)SB - (1/2)SC
    # |MN|^2 = (9/25)*9 + (1/9)*36 + (1/4)*64 - 2*(3/5)*(1/3)*(3*6*0.5) - 2*(3/5)*(1/2)*(3*8*(-0.5)) + 2*(1/3)*(1/2)*0
    # Wait! check sign of MS+2MB+3MC=0: -SM + 2(SB-SM) + 3(SC-SM) = 0 -> 6SM = 2SB + 3SC -> SM = (1/3)SB + (1/2)SC!
    # Check 2SN + 3NA = 0 -> 2SN + 3(SA - SN) = 0 -> SN = 3*SA !! WHOA!! HOLD ON!
    # 2*SN + 3*(SA - SN) = 0 <=> 3*SA - SN = 0 <=> SN = 3*SA !!
    # Let's compute BOTH: 2SN + 3NA = 0 => SN = 3SA!
    sn_c = Fraction(3, 1)
    sb_c = Fraction(-1, 3)
    sc_c = Fraction(-1, 2)
    mn2 = (sn_c**2)*9 + (sb_c**2)*36 + (sc_c**2)*64 + 2*sn_c*sb_c*Fraction(9, 1) + 2*sn_c*sc_c*Fraction(-12, 1) + 2*sb_c*sc_c*0
    d10["TLN2_MN_squared"] = float(mn2)
    d10["TLN2_official_key"] = 119
    res["Doc10_PhuTho"] = d10

    # ------------------------------------------------------------------
    # doc 11: thpt pham phu thu (hcmc) - 3 exams
    # ------------------------------------------------------------------
    d11 = {}
    # De 1 TLN C3: n=25, freqs [1, m, 12, 3, n_last], Q2=1295/8 = 161.875 in [160;165)
    # Q2 = 160 + (12.5 - (1+m))/12 * 5 = 161.875 -> (11.5-m)*5/12 = 1.875 = 15/8 -> 11.5-m = 4.5 -> m=7 -> n_last = 25-1-7-12-3 = 2
    d11["De1_TLN3_m_n"] = (7, 2)
    d11["De1_TLN3_IQR"] = grouped_stats([(150, 155), (155, 160), (160, 165), (165, 170), (170, 175)], [1, 7, 12, 3, 2])["IQR"]
    # De 2 DS C2: dot 1 [2,5,6,3], dot 2 [2,6,6,2]
    d11["De2_DS2_dot1"] = grouped_stats([(10, 12), (12, 14), (14, 16), (16, 18)], [2, 5, 6, 3])
    d11["De2_DS2_dot2"] = grouped_stats([(10, 12), (12, 14), (14, 16), (16, 18)], [2, 6, 6, 2])
    # De 2 TLN C3: histogram [7.2;7.4):2, [7.4;7.6):4, [7.6;7.8):7, [7.8;8.0):5
    d11["De2_TLN3_IQR"] = grouped_stats([(7.2, 7.4), (7.4, 7.6), (7.6, 7.8), (7.8, 8.0)], [2, 4, 7, 5])["IQR"]
    # De 2 TLN C4: A(2,1,-6) -> B(8,4,0), M at z=-2 => t = 4/6 = 2/3, AB=sqrt(36+9+36)=9 => AM=6
    d11["De2_TLN4_AM"] = 6
    # De 2 TL C3: H(450,600,0) -> rectangle 900x1200 cm -> half-diag = sqrt(450^2+600^2) = 750 cm -> roof h = 750*(1/5) = 150 cm -> total = 450+150 = 600 cm = 6m
    d11["De2_TL3_height_m"] = (450 + 750 * 0.2) / 100
    # De 3 TLN C17: paper fold 9x6 cm -> min crease length = 3*sqrt(3)/4 * width? formula: L(x) = x*sqrt(2x/(2x-6)) with x in (3, 6] -> min at x=4.5 -> L=4.5*sqrt(3) = 7.7942 -> 7.8 cm
    # verify carefully: fold corner (0,0) to (a,0)? width w=6, length=9. Corner (0,w) folded to (u,0) on bottom edge, crease hits top/right edges.
    # standard min crease on strip of width w=6 (when L=9 >= w*sqrt(3)/2?): crease length y = w / (2*sin(th)*cos^2(th)) -> min at sin(th)=1/sqrt(3), cos^2(th)=2/3 -> y_min = 3*sqrt(3)*w/4 = 3*sqrt(3)*6/4 = 4.5*sqrt(3) = 7.794 -> 7.8 cm (check folded edge hits side at x = w/(2*cos^2(th)) = 4.5 <= 9, valid!)
    d11["De3_TLN17_min_crease_cm"] = round(3 * math.sqrt(3) * 6 / 4, 4)
    # De 3 TLN C18: 4 cables 4000N at 45 deg -> total lift = 4*4000*sin(45) = 8000*sqrt(2) = 11313.71 N -> minus frame 2800 N = 8514 N
    d11["De3_TLN18_car_weight_N"] = round(4 * 4000 * math.sin(math.radians(45)) - 2800, 4)
    # De 3 TL C21: Ox=Nam, Oy=Dong, Oz=Up. UAV1=(5,3,7), UAV2=(-8,4,4) -> dot = -40+12+28 = 0 -> 90 deg!
    d11["De3_TL21_dot"] = 5*(-8) + 3*4 + 7*4
    d11["De3_TL21_angle_deg"] = 90
    res["Doc11_PhamPhuThu_HCMC"] = d11

    out_path = Path(__file__).resolve().parent.parent / "research/20261215/04_verification_logs/uploaded_corpus_audit.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_audit()
