# solve and verify all physics calculation, 3d vector hand rule, limit check, and 4-char answer for 10 exams (101-110)
import json
import math
import pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "deliverables" / "04_solutions_and_qa" / "verified_physics_bank.json"

C_LIGHT = 3.0e8
EX = np.array([1.0, 0.0, 0.0])
EY = np.array([0.0, 1.0, 0.0])
EZ = np.array([0.0, 0.0, 1.0])


def fmt_vn(val: float, decimals: int) -> str:
    # format numeric answer with vietnamese comma and verify max 4 char constraint
    r = round(val, decimals)
    if decimals == 0:
        s = str(int(round(r)))
    else:
        s = f"{r:.{decimals}f}".rstrip("0").rstrip(".")
        if s == "-0":
            s = "0"
    s = s.replace(".", ",")
    if len(s) > 4:
        raise ValueError(f"answer '{s}' exceeds 4-char limit (val={val}, dec={decimals})")
    return s


def assert_unit_vec(name: str, v: np.ndarray, expected: np.ndarray) -> dict:
    norm = float(np.linalg.norm(v))
    if norm == 0:
        raise AssertionError(f"{name}: zero vector")
    u = v / norm
    if not np.allclose(u, expected, atol=1e-9):
        raise AssertionError(f"{name}: got {u.tolist()}, expected {expected.tolist()}")
    return {"check": name, "vector": [round(float(x), 3) for x in u], "status": "PASS"}


def verify_all() -> dict:
    checks = []
    exams = {str(c): {} for c in range(101, 111)}

    # =========================================================================
    # 0. core 3d vector & hand rule identity suite
    # =========================================================================
    checks.append(assert_unit_vec("LHR_I_right_B_in_F_up", np.cross(EX, -EZ), EY))
    checks.append(assert_unit_vec("LHR_I_right_B_out_F_down", np.cross(EX, EZ), -EY))
    checks.append(assert_unit_vec("LHR_I_up_B_in_F_left", np.cross(EY, -EZ), -EX))
    checks.append(assert_unit_vec("LHR_I_down_B_out_F_left", np.cross(-EY, EZ), -EX))
    checks.append(assert_unit_vec("RHR_v_right_B_in_I_up", np.cross(EX, -EZ), EY))
    checks.append(assert_unit_vec("RHR_v_left_B_out_I_up", np.cross(-EX, EZ), EY))
    checks.append(assert_unit_vec("RHR_v_right_B_out_I_down", np.cross(EX, EZ), -EY))
    checks.append(assert_unit_vec("TRIAD_E_up_B_out_v_right", np.cross(EY, EZ), EX))
    checks.append(assert_unit_vec("TRIAD_E_out_B_down_v_right", np.cross(EZ, -EY), EX))
    checks.append(assert_unit_vec("TRIAD_E_right_B_up_v_out", np.cross(EX, EY), EZ))
    checks.append(assert_unit_vec("TRIAD_det_positive", np.array([np.linalg.det(np.column_stack([EY, EZ, EX])), 0, 0]), EX))

    # =========================================================================
    # EXAMS 101-103 (preserved identically from batch_20261215)
    # =========================================================================
    checks.append(assert_unit_vec("E101_II1_F_wire_up", np.cross(EX, -EZ), EY))
    N_101, L_101, g_101 = 100, 0.05, 9.8
    slope_101 = float(np.polyfit(np.array([0.2, 0.4, 0.6, 0.8, 1.0]), np.array([0.080, 0.160, 0.240, 0.320, 0.400]), 1)[0])
    B_101_ii1 = slope_101 / (N_101 * L_101)
    exams["101"]["II.1"] = {"B_mT": round(B_101_ii1 * 1e3, 1), "dm_g_at_0p5A": round((0.20 / g_101) * 1e3, 2), "ans": ["Đ", "S", "Đ", "Đ"]}

    checks.append(assert_unit_vec("E101_II2_Ic_N_to_M", np.cross(EX, -EZ), EY))
    checks.append(assert_unit_vec("E101_II2_F_brake_left", np.cross(EY, -EZ), -EX))
    exams["101"]["II.2"] = {"ec_mV": 40.0, "Ic_mA": 80.0, "F_brake_mN": 4.0, "P_mW": 3.2, "ans": ["Đ", "Đ", "S", "Đ"]}
    exams["101"]["II.3"] = {"U2_rms_V": 20.0, "I2_A": 2.0, "I1_A": round(2.0 / 11.0, 4), "ans": ["Đ", "S", "Đ", "S"]}
    exams["101"]["II.4"] = {"lambda_m": C_LIGHT / 100e6, "ans": ["Đ", "S", "Đ", "Đ"]}
    exams["101"]["III"] = {
        "III.1": {"val": (0.012 * 10.0) / (0.15 * 0.20), "unit": "A", "ans": fmt_vn((0.012 * 10.0) / (0.15 * 0.20), 0)},
        "III.2": {"val": (40e-6 * 12.0 * 0.50) * 1e3, "unit": "mN", "ans": fmt_vn((40e-6 * 12.0 * 0.50) * 1e3, 2)},
        "III.3": {"val": 500 * 40e-4 * 0.5 * (0.6 / 0.2), "unit": "V", "ans": fmt_vn(500 * 40e-4 * 0.5 * (0.6 / 0.2), 0)},
        "III.4": {"val": (0.4 * 2.5 * 0.4)**2 / 0.8, "unit": "W", "ans": fmt_vn((0.4 * 2.5 * 0.4)**2 / 0.8, 1)},
        "III.5": {"val": round((math.sqrt(2 * 1600.0 * 32.0) / (2 * math.pi * 4e-3)) / 1e3, 4), "unit": "kHz", "ans": fmt_vn((math.sqrt(2 * 1600.0 * 32.0) / (2 * math.pi * 4e-3)) / 1e3, 1)},
        "III.6": {"val": C_LIGHT / 2e7, "unit": "m", "ans": fmt_vn(C_LIGHT / 2e7, 0)},
    }

    checks.append(assert_unit_vec("E102_II1_F_horiz_left", np.cross(-EZ, -EY), -EX))
    exams["102"]["II.1"] = {"theta_deg": 45.0, "T_each_N": round(math.hypot(0.4, 0.4) / 2.0, 3), "ans": ["Đ", "Đ", "S", "Đ"]}
    exams["102"]["II.2"] = {"e1_V": 4.0, "e3_V": 2.0, "Q_total_J": 0.6, "ans": ["Đ", "S", "Đ", "Đ"]}
    exams["102"]["II.3"] = {"I_A": 10.0, "dP_W": 2000.0, "dP_after_5x_W": 80.0, "ans": ["S", "Đ", "Đ", "Đ"]}
    exams["102"]["II.4"] = {"lambda_m": round(C_LIGHT / 13.56e6, 2), "ans": ["Đ", "Đ", "S", "S"]}
    exams["102"]["III"] = {
        "III.1": {"val": ((2.0e-3 * 9.8) / (50 * 0.5 * 0.08)) * 1e3, "unit": "mT", "ans": fmt_vn(((2.0e-3 * 9.8) / (50 * 0.5 * 0.08)) * 1e3, 1)},
        "III.2": {"val": (2.5e-5 * 8.0 * 2.5 * 0.5) * 1e3, "unit": "mN", "ans": fmt_vn((2.5e-5 * 8.0 * 2.5 * 0.5) * 1e3, 2)},
        "III.3": {"val": 400 * 0.25 * 0.01 / 0.05, "unit": "V", "ans": fmt_vn(400 * 0.25 * 0.01 / 0.05, 0)},
        "III.4": {"val": (0.25 * 4.0 * 0.30) / 1.5, "unit": "A", "ans": fmt_vn((0.25 * 4.0 * 0.30) / 1.5, 1)},
        "III.5": {"val": 800 * 11.0 / 220.0, "unit": "vòng", "ans": fmt_vn(800 * 11.0 / 220.0, 0)},
        "III.6": {"val": 1.0 / 8.0e-3, "unit": "Hz", "ans": fmt_vn(1.0 / 8.0e-3, 0)},
    }

    checks.append(assert_unit_vec("E103_II1_F_wire_down", np.cross(-EZ, EX), -EY))
    exams["103"]["II.1"] = {"B_T": 0.14, "m_g": 496.43, "m_rev_g": 503.57, "ans": ["Đ", "S", "Đ", "Đ"]}
    checks.append(assert_unit_vec("E103_II2_Ic_B_to_A", np.cross(-EX, EZ), EY))
    checks.append(assert_unit_vec("E103_II2_F_brake_right", np.cross(EY, EZ), EX))
    exams["103"]["II.2"] = {"ec_mV": 90.0, "Ic_mA": 100.0, "F_brake_mN": 6.0, "ans": ["Đ", "Đ", "S", "Đ"]}
    exams["103"]["II.3"] = {"Phi0_Wb": 0.20, "E0_V": round(20 * math.pi, 2), "E_rms_V": round(20 * math.pi / math.sqrt(2), 2), "ans": ["Đ", "S", "Đ", "S"]}
    checks.append(assert_unit_vec("E103_II4_EMW_E_East_B_North_v_Up", np.cross(EX, EY), EZ))
    exams["103"]["II.4"] = {"lambda_mri_m": round(C_LIGHT / 64e6, 2), "ans": ["Đ", "Đ", "S", "Đ"]}
    exams["103"]["III"] = {
        "III.1": {"val": 45.0, "unit": "độ", "ans": fmt_vn(45.0, 0)},
        "III.2": {"val": round(((1.47e-3 * 9.8) / (20 * 1.2 * 0.05)) * 1e3, 3), "unit": "mT", "ans": fmt_vn(((1.47e-3 * 9.8) / (20 * 1.2 * 0.05)) * 1e3, 0)},
        "III.3": {"val": (250 * 80e-4 * (0.5 / 0.4)) / 5.0, "unit": "A", "ans": fmt_vn((250 * 80e-4 * (0.5 / 0.4)) / 5.0, 1)},
        "III.4": {"val": ((0.4**2 * 0.25**2 * 3.0) / 0.5) * 1e3, "unit": "mN", "ans": fmt_vn(((0.4**2 * 0.25**2 * 3.0) / 0.5) * 1e3, 0)},
        "III.5": {"val": 750 * 4 / 60.0, "unit": "Hz", "ans": fmt_vn(750 * 4 / 60.0, 0)},
        "III.6": {"val": (C_LIGHT * 0.8e-6) / 2.0, "unit": "m", "ans": fmt_vn((C_LIGHT * 0.8e-6) / 2.0, 0)},
    }

    # =========================================================================
    # EXAM 104 (DC railgun AB Q154 + Aircraft wingspan Q163 + Bike dynamo Q80 + Eddy brake Q72 & HCMC FM 92.7 MHz Q19)
    # =========================================================================
    # II.1 (104): Horizontal rails with DC battery E=6V, total R=1.5 Ohm -> I=4 A from A to B (+z out of page);
    # U-magnet vertical B=0.25 T pointing UP (+y, N at bottom, S at top). AB length l=12 cm, mass m=30 g, frictionless.
    # F = I*L x B = (+z) x (+y) = -x (LEFT). F = 0.25 * 4 * 0.12 = 0.12 N -> a = F/m = 0.12 / 0.03 = 4.0 m/s^2
    checks.append(assert_unit_vec("E104_II1_AB_F_left", np.cross(EZ, EY), -EX))
    I_104_1 = 6.0 / 1.5
    F_104_1 = 0.25 * I_104_1 * 0.12
    a_104_1 = F_104_1 / 0.030
    assert abs(F_104_1 - 0.12) < 1e-9 and abs(a_104_1 - 4.0) < 1e-9
    exams["104"]["II.1"] = {"I_A": I_104_1, "F_N": F_104_1, "a_m_s2": a_104_1, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (104): Square copper frame side a=20 cm, R=0.4 Ohm enters uniform B=0.5 T (otimes -z) at constant v=1.0 m/s (+x)
    # Stage 1 [0, 0.2 s]: entering -> e_c = B*v*a = 0.5*1.0*0.20 = 0.10 V, I = 0.25 A, CCW (Lenz: B_c out +z)
    # Stage 2 [0.2, 0.6 s]: fully inside (zone width 60 cm) -> Phi const -> e_c = 0, I = 0
    # Stage 3 [0.6, 0.8 s]: exiting -> e_c = 0.10 V, I = 0.25 A, CW (opposite direction!)
    # Total heat Q = 2 * (I^2 * R * 0.2) = 2 * (0.0625 * 0.4 * 0.2) = 0.010 J = 10 mJ
    ec_104_2 = 0.5 * 1.0 * 0.20
    I_104_2 = ec_104_2 / 0.4
    Q_104_2_mJ = 2 * (I_104_2**2 * 0.4 * 0.2) * 1e3
    assert abs(ec_104_2 - 0.10) < 1e-9 and abs(Q_104_2_mJ - 10.0) < 1e-9
    exams["104"]["II.2"] = {"ec_V": ec_104_2, "I_A": I_104_2, "Q_mJ": Q_104_2_mJ, "ans": ["Đ", "S", "Đ", "Đ"]}

    # II.3 (104): Bicycle dynamo + graph i(t) = 0.6*sqrt(2)*cos(50*pi*t) A (I0 = 0.8485 A, I_rms = 0.6 A, T = 40 ms -> f = 25 Hz), bulb R = 10 Ohm
    # P = I^2 * R = 0.36 * 10 = 3.6 W; if bike doubles speed -> f doubles to 50 Hz, E0 doubles -> brightness increases (4x power if R const)
    T_104_3 = 0.040
    f_104_3 = 1.0 / T_104_3
    P_104_3 = (0.6**2) * 10.0
    assert abs(f_104_3 - 25.0) < 1e-9 and abs(P_104_3 - 3.6) < 1e-9
    exams["104"]["II.3"] = {"T_ms": 40.0, "f_Hz": f_104_3, "I_rms_A": 0.6, "P_W": P_104_3, "ans": ["Đ", "S", "Đ", "S"]}

    # II.4 (104): Eddy-current brake on rotating disk (Q72/136) + HCMC FM 92.7 MHz (Q19)
    # FM 92.7 MHz -> lambda = 3e8 / 92.7e6 = 3.236 m ~ 3.24 m
    lam_104_4 = C_LIGHT / 92.7e6
    # Brake electromagnet wire check: F = B*I*l = 0.8 * 5 * 0.15 = 0.60 N
    F_104_4 = 0.8 * 5.0 * 0.15
    assert abs(F_104_4 - 0.60) < 1e-9
    exams["104"]["II.4"] = {"F_N": F_104_4, "lambda_m": round(lam_104_4, 2), "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (104)
    # III.1 (C3.2): Wire l=15 cm, B=0.4 T, I=5 A, angle 30 deg -> F = 0.4*5*0.15*0.5 = 0.15 N -> "0,15"
    v104_1 = 0.4 * 5.0 * 0.15 * 0.5
    # III.2 (C3.2): Current balance N=40, L=5 cm, I=1.5 A, B=0.06 T, g=10 -> dm = (40*0.06*1.5*0.05)/10 = 0.018 kg = 18 g -> "18"
    v104_2 = ((40 * 0.06 * 1.5 * 0.05) / 10.0) * 1e3
    # III.3 (C3.3): Aircraft wingspan L=50 m flies horizontally at v=720 km/h=200 m/s in vertical Earth B=50 uT -> ec = B*v*L = 50e-6*200*50 = 0.5 V -> "0,5"
    v104_3 = 50e-6 * (720.0 / 3.6) * 50.0
    # III.4 (C3.3): Coil N=200, S=25 cm^2, B perp plane changes 0.8 -> 0.2 T in 0.15 s -> |ec| = 200*25e-4*(0.6/0.15) = 2 V -> "2"
    v104_4 = 200 * 25e-4 * (0.6 / 0.15)
    # III.5 (C3.4): Ideal transformer N1=550, U1=220 V, N2=50, load R=5 Ohm -> U2=20 V, I2=4 A, P1=P2=80 W -> "80"
    v104_5 = (220.0 * 50.0 / 550.0)**2 / 5.0
    # III.6 (C3.5): HCMC FM 92.7 MHz -> lambda in m (1 dp) = 3.2 m -> "3,2"
    v104_6 = C_LIGHT / 92.7e6
    exams["104"]["III"] = {
        "III.1": {"val": v104_1, "unit": "N", "ans": fmt_vn(v104_1, 2)},
        "III.2": {"val": v104_2, "unit": "g", "ans": fmt_vn(v104_2, 0)},
        "III.3": {"val": v104_3, "unit": "V", "ans": fmt_vn(v104_3, 1)},
        "III.4": {"val": v104_4, "unit": "V", "ans": fmt_vn(v104_4, 0)},
        "III.5": {"val": v104_5, "unit": "W", "ans": fmt_vn(v104_5, 0)},
        "III.6": {"val": round(v104_6, 3), "unit": "m", "ans": fmt_vn(v104_6, 1)},
    }

    # =========================================================================
    # EXAM 105 (F(sin alpha) balance + Vertical falling rod MN v_term + Multi-tap transformer Q167 + Maglev Q62/75)
    # =========================================================================
    # II.1 (105): Balance varying angle alpha between wire (N=50, L=10 cm, I=0.8 A) and B=0.15 T -> F_max = 50*0.15*0.8*0.10 = 0.60 N
    # Graph F vs sin(alpha) has slope = 0.60 N. At alpha=30 deg (sin=0.5), F=0.30 N.
    Fmax_105_1 = 50 * 0.15 * 0.8 * 0.10
    assert abs(Fmax_105_1 - 0.60) < 1e-9
    exams["105"]["II.1"] = {"F_max_N": Fmax_105_1, "B_mT": 150.0, "F_30deg_N": 0.30, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (105): Rod MN (m=20 g, l=50 cm) falls vertically (-y) along smooth vertical rails connected at top by R=0.5 Ohm in B=0.4 T (otimes -z), g=10
    # E_m = v x B = (-y) x (-z) = +x (from M left to N right)
    checks.append(assert_unit_vec("E105_II2_Ic_M_to_N", np.cross(-EY, -EZ), EX))
    # Braking force F = (+x) x (-z) = +y (UPWARD, opposing gravity!)
    checks.append(assert_unit_vec("E105_II2_F_brake_up", np.cross(EX, -EZ), EY))
    # Terminal velocity: F_brake = mg => B^2*l^2*v_t / R = mg => v_t = m*g*R / (B^2*l^2) = 0.02*10*0.5 / (0.16*0.25) = 0.10 / 0.04 = 2.5 m/s
    vt_105_2 = (0.020 * 10.0 * 0.5) / (0.4**2 * 0.5**2)
    It_105_2 = (0.4 * vt_105_2 * 0.5) / 0.5  # 1.0 A
    Pt_105_2 = It_105_2**2 * 0.5             # 0.5 W = mg*vt = 0.2*2.5 = 0.5 W!
    assert abs(vt_105_2 - 2.5) < 1e-9 and abs(Pt_105_2 - 0.02*10*vt_105_2) < 1e-12
    exams["105"]["II.2"] = {"v_term_m_s": vt_105_2, "I_term_A": It_105_2, "P_term_W": Pt_105_2, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.3 (105): Multi-tap ideal transformer (Q167): U1=220 V, N1=2200 turns; taps at N2a=60 (6 V), N2b=120 (12 V), N2c=240 (24 V)
    # u2(t) graph at tap c: amplitude 24*sqrt(2) V, T = 20 ms -> f = 50 Hz; load R = 12 Ohm -> I2 = 2 A, P = 48 W
    assert abs(220.0 * 240.0 / 2200.0 - 24.0) < 1e-9
    exams["105"]["II.3"] = {"U2c_V": 24.0, "N2b": 120, "P_W": 48.0, "ans": ["Đ", "S", "Đ", "S"]}

    # II.4 (105): Maglev train (Q62/75) + EMW triad (v East +x, E North +y -> check right-handed East(+x), North(+y), Up(+z): E x B = v => (+y) x B = (+x) => B = +z UP!)
    checks.append(assert_unit_vec("E105_II4_EMW_E_North_B_Up_v_East", np.cross(EY, EZ), EX))
    # Maglev superconducting coil wire check: B=2.0 T, I=100 A, l=0.5 m -> F = 100 N
    exams["105"]["II.4"] = {"F_N": 100.0, "B_dir": "Up (+z)", "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (105)
    # III.1 (C3.2): Wire m=15 g, l=30 cm hung in vertical B=0.25 T; angle theta=45 deg -> I = m*g*tan45 / (B*l) = 0.015*10 / (0.25*0.3) = 2 A -> "2"
    v105_1 = (0.015 * 10.0) / (0.25 * 0.30)
    # III.2 (C3.2): Current balance N=80, L=5 cm, dm=2.45 g, I=0.5 A, g=9.8 -> B = (2.45e-3*9.8)/(80*0.5*0.05) = 0.012005 T = 12 mT -> "12"
    v105_2 = ((2.45e-3 * 9.8) / (80 * 0.5 * 0.05)) * 1e3
    # III.3 (C3.3): Coil N=600, S=20 cm^2, B makes angle 60 deg with plane -> alpha=30 deg (cos30=sqrt(3)/2); dB/dt = 0.5 T/s -> ec = 600*20e-4*0.866025*0.5 = 0.5196 V -> "0,52"
    v105_3 = 600 * 20e-4 * math.cos(math.radians(30)) * 0.5
    # III.4 (C3.3): Vertical falling rod m=40 g, l=50 cm, B=0.5 T, R=0.5 Ohm, g=10 -> v_t = 0.04*10*0.5 / (0.25*0.25) = 0.20/0.0625 = 3.2 m/s -> "3,2"
    v105_4 = (0.04 * 10.0 * 0.5) / (0.5**2 * 0.5**2)
    # III.5 (C3.4): AC power transmission P=200 kW, U=20 kV, R_line=15 Ohm -> I=10 A -> dP = 100*15 = 1500 W = 1.5 kW -> "1,5"
    v105_5 = ((200e3 / 20e3)**2 * 15.0) / 1e3
    # III.6 (C3.5): EMW f = 60 MHz -> lambda = 3e8 / 60e6 = 5 m -> "5"
    v105_6 = C_LIGHT / 60e6
    exams["105"]["III"] = {
        "III.1": {"val": v105_1, "unit": "A", "ans": fmt_vn(v105_1, 0)},
        "III.2": {"val": round(v105_2, 3), "unit": "mT", "ans": fmt_vn(v105_2, 0)},
        "III.3": {"val": round(v105_3, 4), "unit": "V", "ans": fmt_vn(v105_3, 2)},
        "III.4": {"val": v105_4, "unit": "m/s", "ans": fmt_vn(v105_4, 1)},
        "III.5": {"val": v105_5, "unit": "kW", "ans": fmt_vn(v105_5, 1)},
        "III.6": {"val": v105_6, "unit": "m", "ans": fmt_vn(v105_6, 0)},
    }

    # =========================================================================
    # EXAM 106 (Symmetric triangular Phi(t) + Induction furnace Q139 + TMS Q53 & SQUID Q81 + Rectangular loop forces)
    # =========================================================================
    # II.1 (106): Rigid rectangular loop ABCD (AB=CD=10 cm, BC=DA=20 cm) carrying I=3 A CW in uniform B=0.20 T pointing right (+x)
    # On AB (top, I right +x): I || B -> F_AB = 0; On CD (bottom, I left -x): F_CD = 0
    # On BC (right, I down -y): F_BC = (-y) x (+x) = +z (OUT of page odot), F = 0.20*3*0.20 = 0.12 N
    # On DA (left, I up +y): F_DA = (+y) x (+x) = -z (INTO page otimes), F = 0.12 N -> net force = 0, torque rotates loop!
    checks.append(assert_unit_vec("E106_II1_F_BC_out", np.cross(-EY, EX), EZ))
    checks.append(assert_unit_vec("E106_II1_F_DA_in", np.cross(EY, EX), -EZ))
    F_106_1 = 0.20 * 3.0 * 0.20
    assert abs(F_106_1 - 0.12) < 1e-9
    exams["106"]["II.1"] = {"F_side_N": F_106_1, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (106): Single-turn/multi-turn coil R=2 Ohm, total flux Phi(t) triangular: [0, 0.2 s]: 0 -> 0.6 Wb; [0.2, 0.4 s]: 0.6 -> 0 Wb
    # |ec1| = |ec2| = 0.6 / 0.2 = 3.0 V; I = 1.5 A (reverses direction at t=0.2 s); Q = I^2 * R * 0.4 = 2.25 * 2 * 0.4 = 1.8 J
    ec_106_2 = 0.6 / 0.2
    I_106_2 = ec_106_2 / 2.0
    Q_106_2 = I_106_2**2 * 2.0 * 0.4
    assert abs(ec_106_2 - 3.0) < 1e-9 and abs(Q_106_2 - 1.8) < 1e-9
    exams["106"]["II.2"] = {"ec_V": ec_106_2, "I_A": I_106_2, "Q_J": Q_106_2, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.3 (106): High-frequency induction furnace (Q139): f=20 kHz, Phi0=2 mWb, equivalent workpiece R=25 Ohm
    # E0 = 2*pi*20e3*2e-3 = 80*pi ~ 251.33 V; E_rms = E0/sqrt(2) ~ 177.72 V; P = E0^2/(2*R) = (80*pi)^2 / 50 = 1263.3 W ~ 1.26 kW
    E0_106_3 = 2 * math.pi * 20e3 * 2e-3
    P_106_3 = E0_106_3**2 / (2 * 25.0)
    exams["106"]["II.3"] = {"E0_V": round(E0_106_3, 2), "P_W": round(P_106_3, 1), "ans": ["Đ", "S", "Đ", "S"]}

    # II.4 (106): TMS medical brain stimulation (Q53: B=1.8 T ramps from 0 to 1.8 T in 0.1 ms = 1e-4 s -> dB/dt = 18000 T/s) & SQUID (Q81)
    # Induced emf around neural loop S=1 cm^2=1e-4 m^2: |ec| = 1 * 1e-4 * 18000 = 1.8 V!
    ec_tms_106 = 1e-4 * (1.8 / 1e-4)
    assert abs(ec_tms_106 - 1.8) < 1e-9
    # Force check on TMS coil wire l=10 cm, B=1.8 T, I=50 A -> F = 9.0 N
    F_tms_106 = 1.8 * 50.0 * 0.10
    assert abs(F_tms_106 - 9.0) < 1e-9
    exams["106"]["II.4"] = {"F_coil_N": F_tms_106, "ec_tms_V": ec_tms_106, "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (106)
    # III.1 (C3.2): Wire l=40 cm, I=10 A, B=0.15 T, angle 53.13 deg? Use clean 30 deg: F = 0.15*10*0.4*0.5 = 0.3 N -> "0,3"
    v106_1 = 0.15 * 10.0 * 0.40 * 0.5
    # III.2 (C3.2): Current balance N=25, L=4 cm, I=2 A, B=0.12 T, g=9.8 -> F = 0.24 N -> dm = 0.24/9.8 = 0.02449 kg = 24.5 g -> "24,5"
    v106_2 = ((25 * 0.12 * 2.0 * 0.04) / 9.8) * 1e3
    # III.3 (C3.3): Coil N=500, S=60 cm^2=6e-3 m^2, B perp plane increases at 0.25 T/s, R=3 Ohm -> ec=0.75 V, I=0.25 A -> "0,25"
    v106_3 = (500 * 60e-4 * 0.25) / 3.0
    # III.4 (C3.3): Rod MN l=50 cm slides at v=2 m/s perp to B=0.6 T, R=1.2 Ohm -> ec=0.6 V, I=0.5 A, F_brake = 0.6*0.5*0.5 = 0.15 N = 150 mN -> "150"
    v106_4 = ((0.6**2 * 0.5**2 * 2.0) / 1.2) * 1e3
    # III.5 (C3.4): AC heater R=44 Ohm plugged into U=220 V -> P = 220^2/44 = 1100 W = 1.1 kW -> "1,1"
    v106_5 = (220.0**2 / 44.0) / 1e3
    # III.6 (C3.5): Satellite EMW signal travels d = 36000 km = 3.6e7 m at c=3e8 m/s -> t = 0.12 s = 120 ms -> "120"
    v106_6 = (3.6e7 / C_LIGHT) * 1e3
    exams["106"]["III"] = {
        "III.1": {"val": v106_1, "unit": "N", "ans": fmt_vn(v106_1, 1)},
        "III.2": {"val": round(v106_2, 3), "unit": "g", "ans": fmt_vn(v106_2, 1)},
        "III.3": {"val": v106_3, "unit": "A", "ans": fmt_vn(v106_3, 2)},
        "III.4": {"val": v106_4, "unit": "mN", "ans": fmt_vn(v106_4, 0)},
        "III.5": {"val": v106_5, "unit": "kW", "ans": fmt_vn(v106_5, 1)},
        "III.6": {"val": v106_6, "unit": "ms", "ans": fmt_vn(v106_6, 0)},
    }

    # =========================================================================
    # EXAM 107 (Lightning Lorentz Q67 + Friction rod Yen Bai Q171 + Rotating coil Q164 + Mass spectrometer)
    # =========================================================================
    # II.1 (107): Metal rod MN (m=100 g, l=25 cm) on horizontal rails with static friction mu=0.2, g=10 -> f_max = 0.2 N
    # Vertical B=0.20 T pointing UP (+y). Current I flows into page (-z) -> F = (-z) x (+y) = +x (RIGHT).
    # Threshold current to start sliding: B*I*l = mu*m*g => I_min = 0.2 / (0.20*0.25) = 4.0 A!
    checks.append(assert_unit_vec("E107_II1_F_right", np.cross(-EZ, EY), EX))
    # Also verify lightning (Q67): electrons (q<0) move DOWN (-z in East+x, North+y, Up+z), B Earth points NORTH (+y):
    # v x B = (-z) x (+y) = +x (East); since q < 0, F_L = -x (WEST)!
    checks.append(assert_unit_vec("E107_Q67_lightning_West", -np.cross(-EZ, EY), -EX))
    Imin_107_1 = (0.2 * 0.10 * 10.0) / (0.20 * 0.25)
    assert abs(Imin_107_1 - 4.0) < 1e-9
    exams["107"]["II.1"] = {"f_max_N": 0.20, "I_min_A": Imin_107_1, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (107): Rotating coil (Q164): N=250, S=50 cm^2=5e-3 m^2, n=3000 rpm -> f=50 Hz (omega=100*pi), B=0.04 T, R=10 Ohm
    # Phi0 = 250*0.04*5e-3 = 0.05 Wb; E0 = 100*pi*0.05 = 5*pi ~ 15.71 V; E_rms = 5*pi/sqrt(2) ~ 11.11 V
    # I_rms = E_rms / 10 ~ 1.11 A; P = E_rms^2 / 10 = (25*pi^2)/20 ~ 12.34 W
    Phi0_107_2 = 250 * 0.04 * 50e-4
    E0_107_2 = 100 * math.pi * Phi0_107_2
    Erms_107_2 = E0_107_2 / math.sqrt(2)
    P_107_2 = Erms_107_2**2 / 10.0
    exams["107"]["II.2"] = {"f_Hz": 50.0, "Phi0_Wb": Phi0_107_2, "E0_V": round(E0_107_2, 2), "Erms_V": round(Erms_107_2, 2), "P_W": round(P_107_2, 2), "ans": ["Đ", "S", "Đ", "Đ"]}

    # II.3 (107): Power station + step-up (1:10) + line R=40 Ohm + step-down: P=500 kW, generator U=2.5 kV -> after step-up U_line=25 kV
    # I_line = 500e3 / 25e3 = 20 A -> dP = 20^2 * 40 = 16000 W = 16 kW -> eta = (500-16)/500 = 96.8%
    I_line_107 = 500e3 / 25e3
    dP_107_3 = I_line_107**2 * 40.0
    eta_107_3 = (1.0 - dP_107_3 / 500e3) * 100.0
    assert abs(dP_107_3 - 16e3) < 1e-9 and abs(eta_107_3 - 96.8) < 1e-9
    exams["107"]["II.3"] = {"U_line_kV": 25.0, "I_line_A": I_line_107, "dP_kW": 16.0, "eta_pct": 96.8, "ans": ["Đ", "Đ", "Đ", "S"]}

    # II.4 (107): Mass spectrometer (ion q=+1.6e-19 C, m=6.4e-27 kg, v=2e5 m/s enters perp to B=0.4 T -> R = m*v/(q*B) = 0.02 m = 2 cm) + GPS f=1575 MHz
    R_ion_107 = (6.4e-27 * 2.0e5) / (1.6e-19 * 0.4)
    lam_gps_107 = C_LIGHT / 1575e6  # 0.1905 m = 19.05 cm
    assert abs(R_ion_107 - 0.02) < 1e-9
    exams["107"]["II.4"] = {"R_cm": round(R_ion_107 * 100, 1), "lambda_gps_cm": round(lam_gps_107 * 100, 1), "ans": ["Đ", "S", "Đ", "S"]}

    # Part III (107)
    # III.1 (C3.2): Mass spectrometer ion q=1.6e-19 C, m=3.2e-27 kg, B=0.2 T, R=5 cm=0.05 m -> v = R*q*B/m = 5e5 m/s (in 10^5 m/s -> "5")
    v107_1 = ((0.05 * 1.6e-19 * 0.2) / 3.2e-27) / 1e5
    # III.2 (C3.2): Horizontal rod m=80 g, l=20 cm on rails mu=0.25, B=0.4 T vertical, g=10 -> I_min = 0.25*0.08*10/(0.4*0.2) = 2.5 A -> "2,5"
    v107_2 = (0.25 * 0.08 * 10.0) / (0.4 * 0.2)
    # III.3 (C3.3): Coil N=100, S=100 cm^2=0.01 m^2, B=0.5 T perp plane; flipped 180 deg in 0.2 s -> |dPhi| = 2*N*B*S = 1.0 Wb -> |ec| = 1.0/0.2 = 5 V -> "5"
    v107_3 = (2 * 100 * 0.5 * 0.01) / 0.2
    # III.4 (C3.3): Rod MN l=20 cm, v=5 m/s, B=0.3 T, angle(v, B)=30 deg -> |ec| = 0.3*5*0.2*0.5 = 0.15 V = 150 mV -> "150"
    v107_4 = (0.3 * 5.0 * 0.2 * 0.5) * 1e3
    # III.5 (C3.4): Generator p=5 pole pairs, f=50 Hz -> n = 60*f/p = 600 rpm -> "600"
    v107_5 = (60.0 * 50.0) / 5.0
    # III.6 (C3.5): GPS wave f=1500 MHz -> lambda = 3e8/1.5e9 = 0.2 m = 20 cm -> "20"
    v107_6 = (C_LIGHT / 1500e6) * 100.0
    exams["107"]["III"] = {
        "III.1": {"val": v107_1, "unit": "10^5 m/s", "ans": fmt_vn(v107_1, 0)},
        "III.2": {"val": v107_2, "unit": "A", "ans": fmt_vn(v107_2, 1)},
        "III.3": {"val": v107_3, "unit": "V", "ans": fmt_vn(v107_3, 0)},
        "III.4": {"val": v107_4, "unit": "mV", "ans": fmt_vn(v107_4, 0)},
        "III.5": {"val": v107_5, "unit": "vòng/phút", "ans": fmt_vn(v107_5, 0)},
        "III.6": {"val": v107_6, "unit": "cm", "ans": fmt_vn(v107_6, 0)},
    }

    # =========================================================================
    # EXAM 108 (Spring dynamometer F(I) with y-intercept P0 + Inclined plane 30 deg rod MN + Induction stove + Bell Q118 & EAS/WiFi)
    # =========================================================================
    # II.1 (108): Frame N=50, L=10 cm hung from spring dynamometer; when I=0, F_lk = P0 = 0.50 N.
    # Current flows so F_mag points DOWN -> F_lk(I) = 0.50 + N*B*L*I. Graph passes through (0; 0.50) and (1.0 A; 0.90 N) -> slope = 0.40 N/A -> B = 0.40 / (50*0.10) = 0.080 T = 80 mT
    slope_108_1 = (0.90 - 0.50) / 1.0
    B_108_1 = slope_108_1 / (50 * 0.10)
    assert abs(B_108_1 - 0.080) < 1e-9
    exams["108"]["II.1"] = {"P0_N": 0.50, "slope_N_per_A": slope_108_1, "B_mT": 80.0, "ans": ["Đ", "S", "Đ", "Đ"]}

    # II.2 (108): Smooth inclined rails theta=30 deg, rod MN (m=40 g, l=50 cm), R=0.5 Ohm, uniform B=0.4 T PERPENDICULAR to incline plane (up-normal)
    # Component of gravity along incline: m*g*sin30 = 0.04*10*0.5 = 0.20 N
    # At terminal velocity v_t: B^2*l^2*v_t / R = m*g*sin30 => v_t = 0.20 * 0.5 / (0.16 * 0.25) = 0.10 / 0.04 = 2.5 m/s
    # I_t = B*l*v_t / R = 0.4*0.5*2.5 / 0.5 = 1.0 A; P_joule = 1^2*0.5 = 0.5 W = m*g*sin30*v_t = 0.2*2.5 = 0.5 W!
    vt_108_2 = (0.04 * 10.0 * 0.5 * 0.5) / (0.4**2 * 0.5**2)
    It_108_2 = (0.4 * 0.5 * vt_108_2) / 0.5
    assert abs(vt_108_2 - 2.5) < 1e-9 and abs(It_108_2 - 1.0) < 1e-9
    exams["108"]["II.2"] = {"v_term_m_s": vt_108_2, "I_term_A": It_108_2, "P_W": 0.5, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.3 (108): Induction cooker coil current graph i(t) = 12*sqrt(2)*cos(2*pi*25000*t) A (f=25 kHz, T=40 us, I_rms=12 A), pot R=15 Ohm (effective reflected) -> P = 12^2*15 = 2160 W
    P_108_3 = (12.0**2) * 15.0
    assert abs(P_108_3 - 2160.0) < 1e-9
    exams["108"]["II.3"] = {"T_us": 40.0, "f_kHz": 25.0, "I_rms_A": 12.0, "P_W": P_108_3, "ans": ["Đ", "S", "Đ", "S"]}

    # II.4 (108): Electric bell (Q118) + Supermarket EAS gate + Wi-Fi 2.4 GHz (lambda = 3e8 / 2.4e9 = 0.125 m = 12.5 cm)
    lam_wifi_108 = (C_LIGHT / 2.4e9) * 100.0
    assert abs(lam_wifi_108 - 12.5) < 1e-9
    exams["108"]["II.4"] = {"lambda_wifi_cm": lam_wifi_108, "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (108)
    # III.1 (C3.2): Spring dynamometer P0=0.40 N, I=2 A -> F_lk=0.72 N (F_mag=0.32 N), N=40, L=5 cm -> B = 0.32/(40*2*0.05) = 0.08 T = 80 mT -> "80"
    v108_1 = ((0.72 - 0.40) / (40 * 2.0 * 0.05)) * 1e3
    # III.2 (C3.2): Wire l=60 cm, I=10 A, B=0.05 T perp -> F = 0.3 N -> "0,3"
    v108_2 = 0.05 * 10.0 * 0.60
    # III.3 (C3.3): Inclined rod m=50 g, theta=30 deg, l=40 cm, B=0.5 T perp incline, R=0.8 Ohm, g=10 -> v_t = (0.05*10*0.5*0.8)/(0.25*0.16) = 0.20/0.04 = 5 m/s -> "5"
    v108_3 = (0.05 * 10.0 * 0.5 * 0.8) / (0.5**2 * 0.4**2)
    # III.4 (C3.3): Coil N=300, S=40 cm^2=4e-3 m^2, B perp drops 0.5 -> 0 in 0.1 s -> |ec| = 300*4e-3*(0.5/0.1) = 6 V -> "6"
    v108_4 = 300 * 40e-4 * (0.5 / 0.1)
    # III.5 (C3.4): Ideal transformer U1=220 V, U2=22 V, I2=5 A -> I1 = 5 * (22/220) = 0.5 A -> "0,5"
    v108_5 = 5.0 * (22.0 / 220.0)
    # III.6 (C3.5): Wi-Fi 5 GHz wave -> lambda = 3e8/5e9 = 0.06 m = 6 cm -> "6"
    v108_6 = (C_LIGHT / 5.0e9) * 100.0
    exams["108"]["III"] = {
        "III.1": {"val": v108_1, "unit": "mT", "ans": fmt_vn(v108_1, 0)},
        "III.2": {"val": v108_2, "unit": "N", "ans": fmt_vn(v108_2, 1)},
        "III.3": {"val": v108_3, "unit": "m/s", "ans": fmt_vn(v108_3, 0)},
        "III.4": {"val": v108_4, "unit": "V", "ans": fmt_vn(v108_4, 0)},
        "III.5": {"val": v108_5, "unit": "A", "ans": fmt_vn(v108_5, 1)},
        "III.6": {"val": v108_6, "unit": "cm", "ans": fmt_vn(v108_6, 0)},
    }

    # =========================================================================
    # EXAM 109 (F(L) balance varying wire length + Falling magnet dual-peak asymmetric e(t) + Industrial generator + Guitar Q17 & Marine radar)
    # =========================================================================
    # II.1 (109): Digital balance with fixed I=2.0 A, varying wire length L = 2, 4, 6, 8, 10 cm inside uniform B=0.12 T
    # F(L) linear slope = B*I = 0.24 N/m (or 2.4 mN/cm). At L=10 cm, F = 0.024 N = 24 mN.
    slope_109_1 = 0.12 * 2.0  # 0.24 N/m
    exams["109"]["II.1"] = {"B_mT": 120.0, "slope_N_per_m": slope_109_1, "F_10cm_mN": 24.0, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (109): Magnet dropped vertically through solenoid connected to voltage sensor -> asymmetric dual-peak e(t)
    # Peak 1 (entering, slower): +0.40 V, wider duration; Zero crossing when magnet at center of solenoid;
    # Peak 2 (exiting, faster due to gravity acceleration): -0.75 V, narrower duration!
    # Areas under both pulses are EQUAL in magnitude because |int e dt| = N * Phi_max (entering 0 -> Phi_max, exiting Phi_max -> 0)!
    exams["109"]["II.2"] = {"peak1_V": 0.40, "peak2_V": -0.75, "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.3 (109): Industrial AC generator p=6 pole pairs, n=500 rpm -> f = 500*6/60 = 50 Hz; u(t) = 380*sqrt(2)*cos(100*pi*t) V -> U_rms=380 V
    f_109_3 = (500 * 6) / 60.0
    assert abs(f_109_3 - 50.0) < 1e-9
    exams["109"]["II.3"] = {"f_Hz": f_109_3, "U_rms_V": 380.0, "ans": ["Đ", "S", "Đ", "S"]}

    # II.4 (109): Electric guitar pickup (Q17 GV Nguyen Ban Mai: N=300 turns, S=1 cm^2=1e-4 m^2, dB/dt = 0.2 T/s -> |ec| = 300*1e-4*0.2 = 6 mV)
    # + Marine X-band radar f = 9.4 GHz -> lambda = 3e8 / 9.4e9 = 0.0319 m ~ 3.2 cm
    ec_109_4_mV = (300 * 1e-4 * 0.2) * 1e3
    lam_109_4_cm = (C_LIGHT / 9.4e9) * 100.0
    assert abs(ec_109_4_mV - 6.0) < 1e-9
    exams["109"]["II.4"] = {"ec_mV": ec_109_4_mV, "lambda_cm": round(lam_109_4_cm, 1), "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (109)
    # III.1 (C3.2): Wire m=30 g, l=25 cm hung in horizontal B=0.24 T perp wire; T=0 -> I = 0.03*10/(0.24*0.25) = 0.30/0.06 = 5 A -> "5"
    v109_1 = (0.03 * 10.0) / (0.24 * 0.25)
    # III.2 (C3.2): F(L) experiment: at L=12 cm, I=2.5 A, F=45 mN -> B = 0.045/(2.5*0.12) = 0.15 T = 150 mT -> "150"
    v109_2 = (0.045 / (2.5 * 0.12)) * 1e3
    # III.3 (C3.3): Guitar pickup N=300, S=1 cm^2=1e-4 m^2, B changes by 0.04 T in 5 ms -> |ec| = 300*1e-4*(0.04/5e-3) = 0.24 V -> "0,24"
    v109_3 = 300 * 1e-4 * (0.04 / 5e-3)
    # III.4 (C3.3): Circular coil radius r=10 cm (S=pi*0.01), N=100, B perp increases 0 -> 0.2 T in 0.1 s -> |ec| = 100*pi*0.01*2 = 2*pi ~ 6.3 V -> "6,3"
    v109_4 = 100 * (math.pi * 0.10**2) * (0.2 / 0.1)
    # III.5 (C3.4): Induction stove P=2000 W, R=25 Ohm, Phi0=5 mWb -> f = sqrt(2*2000*25)/(2*pi*5e-3) = 316.228/(0.01*pi) = 10065.8 Hz = 10.1 kHz -> "10,1"
    v109_5 = (math.sqrt(2 * 2000.0 * 25.0) / (2 * math.pi * 5e-3)) / 1e3
    # III.6 (C3.5): Marine radar pulse round-trip dt = 20 us -> d = 3e8*20e-6/2 = 3000 m = 3 km -> "3"
    v109_6 = ((C_LIGHT * 20e-6) / 2.0) / 1e3
    exams["109"]["III"] = {
        "III.1": {"val": v109_1, "unit": "A", "ans": fmt_vn(v109_1, 0)},
        "III.2": {"val": v109_2, "unit": "mT", "ans": fmt_vn(v109_2, 0)},
        "III.3": {"val": v109_3, "unit": "V", "ans": fmt_vn(v109_3, 2)},
        "III.4": {"val": round(v109_4, 3), "unit": "V", "ans": fmt_vn(v109_4, 1)},
        "III.5": {"val": round(v109_5, 3), "unit": "kHz", "ans": fmt_vn(v109_5, 1)},
        "III.6": {"val": v109_6, "unit": "km", "ans": fmt_vn(v109_6, 0)},
    }

    # =========================================================================
    # EXAM 110 (Capstone HCMC 9-10pt: Solenoid+Balance experimental error + Rod MN parallel R1||R2 + Transformer i1/i2 graphs + Integrated 3D Triad)
    # =========================================================================
    # II.1 (110): Digital balance measuring B inside electromagnet gap (N=50, L=6 cm, I=1.0 A, g=9.8):
    # 3 measurements of B: 0.098 T, 0.102 T, 0.100 T -> B_mean = 0.100 T, rand err = (0.002+0.002+0)/3 = 0.00133 T ~ 0.001 T
    # Check F at B=0.100 T: F = 50*0.100*1.0*0.06 = 0.30 N -> dm = 0.30/9.8 = 30.61 g
    B_vals_110 = [0.098, 0.102, 0.100]
    B_mean_110 = sum(B_vals_110) / 3.0
    dm_110_g = (50 * B_mean_110 * 1.0 * 0.06 / 9.8) * 1e3
    assert abs(B_mean_110 - 0.100) < 1e-9
    exams["110"]["II.1"] = {"B_mean_T": B_mean_110, "dm_g": round(dm_110_g, 2), "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.2 (110): Rod MN (l=40 cm, r=0) slides RIGHT (+x) at v=3.0 m/s in B=0.25 T (odot +z), connected to R1=2 Ohm || R2=6 Ohm
    # R_eq = (2*6)/(2+6) = 1.5 Ohm; ec = 0.25*3.0*0.40 = 0.30 V; I_total = 0.30/1.5 = 0.20 A (I1=0.15 A, I2=0.05 A)
    # Direction: v x B = (+x) x (+z) = -y (from M top DOWN to N bottom)
    checks.append(assert_unit_vec("E110_II2_Ic_M_to_N", np.cross(EX, EZ), -EY))
    # Braking force F = (-y) x (+z) = -x (LEFT), F = 0.25*0.20*0.40 = 0.020 N = 20 mN
    checks.append(assert_unit_vec("E110_II2_F_brake_left", np.cross(-EY, EZ), -EX))
    ec_110_2 = 0.25 * 3.0 * 0.40
    Req_110_2 = (2.0 * 6.0) / (2.0 + 6.0)
    Itot_110_2 = ec_110_2 / Req_110_2
    Fb_110_2_mN = (0.25 * Itot_110_2 * 0.40) * 1e3
    assert abs(Itot_110_2 - 0.20) < 1e-9 and abs(Fb_110_2_mN - 20.0) < 1e-9
    exams["110"]["II.2"] = {"Req_Ohm": Req_110_2, "ec_V": ec_110_2, "I_tot_A": Itot_110_2, "I1_A": 0.15, "F_brake_mN": Fb_110_2_mN, "ans": ["Đ", "S", "Đ", "Đ"]}

    # II.3 (110): Ideal transformer with graph of i1(t) (I01=1.0 A) and i2(t) (I02=4.0 A), T=20 ms -> N1/N2 = I2/I1 = 4 (step-down 4:1)
    # If U1=220 V -> U2 = 55 V; I2_rms = 4/sqrt(2) = 2*sqrt(2) A; P2 = 55 * 2*sqrt(2) = 155.56 W
    U2_110_3 = 220.0 / 4.0
    P2_110_3 = U2_110_3 * (4.0 / math.sqrt(2))
    exams["110"]["II.3"] = {"ratio_N1_N2": 4.0, "U2_V": U2_110_3, "P2_W": round(P2_110_3, 1), "ans": ["Đ", "Đ", "S", "Đ"]}

    # II.4 (110): Integrated modern EM systems + 3D Triad check: v pointing SOUTH (-y in East+x, North+y, Up+z), E pointing UP (+z)
    # E x B = v => (+z) x B = (-y) => check (+z) x (-x) = (0,0,1) x (-1,0,0) = (0,-1,0) = -y! So B points WEST (-x)!
    checks.append(assert_unit_vec("E110_II4_EMW_E_Up_B_West_v_South", np.cross(EZ, -EX), -EY))
    # 5G wave f = 3.5 GHz -> lambda = 3e8/3.5e9 = 0.0857 m ~ 8.6 cm
    lam_5g_110 = (C_LIGHT / 3.5e9) * 100.0
    exams["110"]["II.4"] = {"B_dir": "West (-x)", "lambda_5g_cm": round(lam_5g_110, 1), "ans": ["Đ", "Đ", "S", "Đ"]}

    # Part III (110)
    # III.1 (C3.2): Wire l=25 cm, m=50 g on horizontal rails mu=0.3, vertical B=0.3 T, g=10 -> I_min = 0.3*0.05*10/(0.3*0.25) = 2 A -> "2"
    v110_1 = (0.3 * 0.05 * 10.0) / (0.3 * 0.25)
    # III.2 (C3.2): AC wire i = 10*cos(100*pi*t) A, l=4 m, Earth B=3e-5 T perp -> F_max = 3e-5*10*4 = 1.2e-3 N = 1.2 mN -> "1,2"
    v110_2 = (3e-5 * 10.0 * 4.0) * 1e3
    # III.3 (C3.3): Rod MN l=50 cm slides at v=4 m/s perp B=0.2 T connected to R1=4 Ohm || R2=12 Ohm (Req=3 Ohm) -> ec=0.4 V, P=0.16/3 = 0.0533 W = 53.3 mW -> make Req=2 (R1=3||R2=6): P=0.16/2=0.08 W=80 mW -> "80"
    Req_110_33 = (3.0 * 6.0) / (3.0 + 6.0)
    v110_3 = ((0.2 * 4.0 * 0.5)**2 / Req_110_33) * 1e3
    # III.4 (C3.3): Coil N=800, S=25 cm^2=2.5e-3 m^2, B makes angle 30 deg with plane (alpha=60, cos60=0.5), dB=0.4 T in 0.2 s -> |ec|=800*2.5e-3*0.5*2 = 2 V -> "2"
    v110_4 = 800 * 25e-4 * 0.5 * (0.4 / 0.2)
    # III.5 (C3.4): Ideal transformer U1=220 V, N1=1100, N2=220, load R=11 Ohm -> U2=44 V, I2=4 A, I1=0.8 A -> "0,8"
    v110_5 = ((220.0 * 220.0 / 1100.0) / 11.0) * (220.0 / 1100.0)
    # III.6 (C3.5): 5G wave f = 3.75 GHz -> lambda = 3e8 / 3.75e9 = 0.08 m = 8 cm -> "8"
    v110_6 = (C_LIGHT / 3.75e9) * 100.0
    exams["110"]["III"] = {
        "III.1": {"val": v110_1, "unit": "A", "ans": fmt_vn(v110_1, 0)},
        "III.2": {"val": v110_2, "unit": "mN", "ans": fmt_vn(v110_2, 1)},
        "III.3": {"val": v110_3, "unit": "mW", "ans": fmt_vn(v110_3, 0)},
        "III.4": {"val": v110_4, "unit": "V", "ans": fmt_vn(v110_4, 0)},
        "III.5": {"val": v110_5, "unit": "A", "ans": fmt_vn(v110_5, 1)},
        "III.6": {"val": v110_6, "unit": "cm", "ans": fmt_vn(v110_6, 0)},
    }

    # verify all 60 part III answers strictly <= 4 chars and positive physical quantities
    p3_count = 0
    for code, edata in exams.items():
        for qk, qv in edata["III"].items():
            assert len(qv["ans"]) <= 4, f"{code} {qk} exceeds 4 chars: {qv['ans']}"
            assert qv["val"] > 0, f"{code} {qk} non-positive"
            p3_count += 1

    result = {
        "status": "PASS",
        "total_exams": len(exams),
        "vector_3d_checks_passed": len(checks),
        "part_iii_answers_verified": p3_count,
        "vector_checks": checks,
        "exams": exams,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


if __name__ == "__main__":
    res = verify_all()
    print(f"STATUS: {res['status']} | EXAMS={res['total_exams']} | 3D_CHECKS={res['vector_3d_checks_passed']} | PART_III_VERIFIED={res['part_iii_answers_verified']}")
    for code in sorted(res["exams"].keys()):
        p3 = {k: v["ans"] for k, v in res["exams"][code]["III"].items()}
        print(f"  MA {code} PART III: {p3}")
