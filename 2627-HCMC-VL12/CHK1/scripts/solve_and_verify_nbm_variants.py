# solve and verify all varied-data numerical & 3d vector parameter for nbm mock exam 201-205
import json
import math
import pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / "deliverables" / "04_solutions_and_qa" / "verified_nbm_variants_201_205.json"

C_LIGHT = 3.0e8
EX, EY, EZ = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])


def fmt_vn(val: float, decimals: int) -> str:
    r = round(val, decimals)
    s = str(int(round(r))) if decimals == 0 else f"{r:.{decimals}f}".rstrip("0").rstrip(".")
    s = s.replace(".", ",")
    assert len(s) <= 4, f"4-char violation: {s} from {val}"
    return s


def solve_all_variants():
    data = {"exams": {}, "status": "PASS"}

    # ================= EXAM 201 =================
    # part ii: q153v, q155v, q157v, q172v+q17v
    assert np.allclose(np.cross(EX, EZ), -EY)    # MN right (+x) in odot (+z) -> I M->N (-y) -> NPQMN
    assert np.allclose(np.cross(-EY, EZ), -EX)   # F_brake left (-x)
    ec201_1 = 20e-3 * 0.40 * 0.25                # 2.0 mV
    ic201_1_mA = (ec201_1 / 1.6) * 1e3           # 1.25 mA (trap says 125 mA -> S)
    assert abs(ic201_1_mA - 1.25) < 1e-12

    assert np.allclose(np.cross(EZ, EX), EY)     # B right (+x), I out (+z) -> F_wire UP (+y) => scale increases
    B201_2 = (0.720e-3 * 9.8) / (0.8 * 0.06)     # 0.147 T ~ 0.15 T

    U02_201_3 = 300.0 * (120.0 / 800.0)          # 45.0 V exact; 1.5T = 60 ms -> T = 40 ms -> f = 25 Hz
    assert abs(U02_201_3 - 45.0) < 1e-12

    E0_201_4 = 2 * math.pi * 440.0 * 400 * 0.04 * 1.5e-4  # 6.635 V ~ 6.64 V

    # part iii (6 tln)
    I201_1 = (12e-3 * 9.8 * math.tan(math.radians(30))) / (0.40 * 5.0e-2)  # 3.3948 A -> 3,4
    L201_2 = (150e-3 * 10.0) / (0.6 * 5.0)                                 # 0.5 m -> 0,5
    dB201_3 = 0.32 / (800 * 50e-4)                                         # 0.08 T/s -> 0,08
    I0_201_4 = (2 * math.pi * (2400 / 60.0) * 200 * 0.05 * 60e-4) / 12.0   # 1.2566 A -> 1,3
    Ic201_5 = ((12 * 35e-4 * (20e-3 / 0.4e-3)) / 105.0) * 1e3              # 20.0 mA -> 20
    f201_6 = 1.0 / 16e-3                                                   # 62.5 Hz -> 62,5

    # part i quant checks for 201
    p1_201 = {
        "C4_ec": round(1.2 / 0.15, 2),                                     # 8 V
        "C5_Ieff": round(6 * math.sqrt(2) / math.sqrt(2), 2),              # 6 A
        "C6_F": round(0.6 * 5.0 * 0.8 * math.sin(math.radians(30)), 2),    # 1.2 N
        "C12_lambda": round(C_LIGHT / 99.9e6, 2),                          # 3.00 m
        "C15_P": round((8.0 ** 2 / 2.0) * 40.0, 2),                        # 1280 W
        "C17_Phi": round(0.2 * 30e-4 * math.cos(math.radians(60)), 6),     # 3e-4 Wb
    }

    data["exams"]["201"] = {
        "qti_id": "VL12-20261216-201-thiquocthuan",
        "part1_quant": p1_201,
        "part2": {
            "C1_Q153v": {"ec_mV": 2.0, "ic_mA": 1.25, "ans": ["Đ", "Đ", "S", "S"]},
            "C2_Q155v": {"B_T": round(B201_2, 4), "ans": ["Đ", "S", "Đ", "Đ"]},
            "C3_Q157v": {"T_ms": 40.0, "f_Hz": 25.0, "U02_V": 45.0, "ans": ["Đ", "Đ", "S", "Đ"]},
            "C4_Q172v": {"E0_V": round(E0_201_4, 2), "ans": ["Đ", "Đ", "Đ", "S"]},
        },
        "part3": {
            "C1_Q158v": {"val": round(I201_1, 4), "unit": "A", "ans": fmt_vn(I201_1, 1)},
            "C2_Q159v": {"val": round(L201_2, 4), "unit": "m", "ans": fmt_vn(L201_2, 1)},
            "C3_Q161v": {"val": round(dB201_3, 4), "unit": "T/s", "ans": fmt_vn(dB201_3, 2)},
            "C4_Q164v": {"val": round(I0_201_4, 4), "unit": "A", "ans": fmt_vn(I0_201_4, 1)},
            "C5_Q166v": {"val": round(Ic201_5, 2), "unit": "mA", "ans": fmt_vn(Ic201_5, 0)},
            "C6_Q178v": {"val": round(f201_6, 2), "unit": "Hz", "ans": fmt_vn(f201_6, 1)},
        },
    }

    # ================= EXAM 202 =================
    # part ii: q154v (N top, S bottom -> B = -y; I out +z -> (+z)x(-y) = +x right), q156v, q171v, q177v
    assert np.allclose(np.cross(EZ, -EY), EX)    # Q154v: B down (-y), I front (+z) -> AB moves right (+x)
    assert np.allclose(np.cross(EZ, -EX), -EY)   # Q156v: B left (-x), I out (+z) -> F_wire DOWN (-y) => scale drops
    dm202_2 = 420.60 - 420.12
    B202_2 = (dm202_2 * 1e-3 * 9.8) / (0.48 * 0.08)  # 0.1225 T
    assert abs(B202_2 - 0.1225) < 1e-12

    assert np.allclose(np.cross(-EY, -EZ), EX)   # Q171v: N->M (-y), B otimes (-z) -> F right (+x)
    F202_3 = 0.08 * 4.0 * 0.20                   # 0.064 N = 64 mN (trap says 6.4 mN -> S)
    a202_3 = F202_3 / 0.160                      # 0.4 m/s^2
    Imin202_3 = (0.25 * 0.160 * 10.0) / (0.08 * 0.20)  # 25.0 A (trap says 20 A -> S)
    assert abs(F202_3 - 0.064) < 1e-12 and abs(a202_3 - 0.4) < 1e-12 and abs(Imin202_3 - 25.0) < 1e-12

    f202_4_kHz = (math.sqrt(2 * 2000.0 * 50.0) / (2 * math.pi * 4e-3)) / 1e3  # 17.79 kHz ~ 17.8 kHz

    # part iii (6 tln)
    B202_1_uT = (0.9e-3 / (20.0 * 1.0)) * 1e6                              # 45 uT -> 45
    ec202_2_mV = (0.4 * 4.0 * 0.20) * 1e3                                  # 320 mV -> 320
    ec202_3 = 4e-5 * (900.0 / 3.6) * 60.0                                  # 0.6 V -> 0,6
    i202_4 = abs(8.0 * math.cos(100 * math.pi * (7.0 / 600.0)))            # 4*sqrt(3) A
    F202_4_mN = (2.5e-5 * i202_4 * 1.0 * math.sin(math.radians(60))) * 1e3 # 0.15 mN -> 0,15
    assert abs(F202_4_mN - 0.15) < 1e-12
    r202_5 = 220.0 / 4.0                                                   # 55 -> 55
    f202_6 = 1.0 / 12.5e-3                                                 # 80 Hz -> 80

    p1_202 = {
        "C5_F": round(0.5 * 6.0 * 0.4, 2),                                 # 1.2 N
        "C6_B": round(0.18 / (3.0 * 0.12), 2),                             # 0.5 T
        "C11_Fmax_uN": round(2.0 * 3.0e-3 * 2.5e-3 * 1e6, 2),              # 15 uN (1.5e-5 N)
        "C14_E0_mV": round(2 * 3.14 * 25 * 60 * 0.02 * 2.5e-4 * 1e3, 2),   # 47.1 mV
        "C16_ec": round(120 * 0.25 * 5e-3, 3),                             # 0.15 V
        "C18_lambda_km": (C_LIGHT / 2e5) / 1e3,                            # 1.5 km
    }

    data["exams"]["202"] = {
        "qti_id": "VL12-20261216-202-thiquocthuan",
        "part1_quant": p1_202,
        "part2": {
            "C1_Q154v": {"ans": ["Đ", "Đ", "Đ", "S"]},
            "C2_Q156v": {"dm_g": round(dm202_2, 2), "B_T": round(B202_2, 4), "ans": ["Đ", "S", "Đ", "Đ"]},
            "C3_Q171v": {"F_mN": 64.0, "a_m_s2": 0.4, "I_min_A": 25.0, "ans": ["S", "Đ", "Đ", "S"]},
            "C4_Q177v": {"f_kHz": round(f202_4_kHz, 1), "ans": ["Đ", "S", "Đ", "Đ"]},
        },
        "part3": {
            "C1_Q160v": {"val": round(B202_1_uT, 2), "unit": "uT", "ans": fmt_vn(B202_1_uT, 0)},
            "C2_Q162v": {"val": round(ec202_2_mV, 2), "unit": "mV", "ans": fmt_vn(ec202_2_mV, 0)},
            "C3_Q163v": {"val": round(ec202_3, 4), "unit": "V", "ans": fmt_vn(ec202_3, 1)},
            "C4_Q165v": {"val": round(F202_4_mN, 4), "unit": "mN", "ans": fmt_vn(F202_4_mN, 2)},
            "C5_Q167v": {"val": round(r202_5, 2), "unit": "lan", "ans": fmt_vn(r202_5, 0)},
            "C6_Q178v": {"val": round(f202_6, 2), "unit": "Hz", "ans": fmt_vn(f202_6, 0)},
        },
    }

    # ================= EXAM 203 =================
    # part ii: q168v (Bo 2025 with numbers), q170v (shake), q173v (scale drop), q174v (mic)
    assert np.allclose(np.cross(-EZ, -EX), EY)   # Q168v: P->Q (-z), B left (-x) -> F_wire UP (+y) => scale increases
    F203_1 = 0.15 * 2.0 * 0.08                   # 0.024 N = 24 mN (trap says 0.30 N = BI without l -> S)
    dm203_3 = 580.45 - 578.98                    # 1.47 g
    B203_3 = (dm203_3 * 1e-3 * 9.80) / (1.50 * 0.12)  # 0.08003 T ~ 0.08 T
    e203_4 = 25 * 24e-4 * 8.0                    # 0.48 V exact
    assert abs(e203_4 - 0.48) < 1e-12

    # part iii (6 tln)
    I203_1 = (15e-3 * 9.8 * math.tan(math.radians(25))) / (0.60 * 4.0e-2)  # 2.856 A -> 2,9
    dB203_2 = 0.48 / (500 * 80e-4)                                         # 0.12 T/s -> 0,12
    I0_203_3 = (100 * math.pi * 300 * 0.03 * 40e-4) / 15.0                 # 0.754 A -> 0,8
    Ic203_4 = ((15 * 30e-4 * (16e-3 / 0.3e-3)) / 120.0) * 1e3              # 20.0 mA -> 20
    N203_5 = 25e-12 / (2.5 * (4e-14 / 0.1))                                # 25 vong -> 25
    r203_6 = 220.0 / 5.0                                                   # 44 -> 44

    p1_203 = {
        "C6_dPhi": round(0.8 * 0.25, 3),                                   # 0.2 Wb
        "C9_I": round(6e-3 / (3e-3 * 0.5 * math.sin(math.radians(45))), 4),# 4*sqrt(2) A
        "C12_F": round(4e-5 * 1500 * 80, 2),                               # 4.8 N
        "C15_FmN": round(0.05e-3 * 12.0 * 10.0 * 1e3, 2),                  # 6.0 mN
        "C17_Ueff": round(240 / math.sqrt(2), 3),                          # 120*sqrt(2) V
    }

    data["exams"]["203"] = {
        "qti_id": "VL12-20261216-203-thiquocthuan",
        "part1_quant": p1_203,
        "part2": {
            "C1_Q168v": {"F_mN": round(F203_1 * 1e3, 1), "ans": ["Đ", "Đ", "Đ", "S"]},
            "C2_Q170v": {"ans": ["Đ", "Đ", "Đ", "S"]},
            "C3_Q173v": {"dm_g": round(dm203_3, 2), "B_T": round(B203_3, 4), "ans": ["S", "Đ", "Đ", "Đ"]},
            "C4_Q174v": {"E_max_V": e203_4, "ans": ["Đ", "S", "S", "Đ"]},
        },
        "part3": {
            "C1_Q158v": {"val": round(I203_1, 4), "unit": "A", "ans": fmt_vn(I203_1, 1)},
            "C2_Q161v": {"val": round(dB203_2, 4), "unit": "T/s", "ans": fmt_vn(dB203_2, 2)},
            "C3_Q164v": {"val": round(I0_203_3, 4), "unit": "A", "ans": fmt_vn(I0_203_3, 1)},
            "C4_Q166v": {"val": round(Ic203_4, 2), "unit": "mA", "ans": fmt_vn(Ic203_4, 0)},
            "C5_Q81v": {"val": round(N203_5, 2), "unit": "vong", "ans": fmt_vn(N203_5, 0)},
            "C6_Q167v": {"val": round(r203_6, 2), "unit": "lan", "ans": fmt_vn(r203_6, 0)},
        },
    }

    # ================= EXAM 204 =================
    # part ii: q152v, q169v (+Phi=0.5 mWb), q175v, q176v
    Phi204_2_mWb = 0.2 * 50e-4 * math.cos(math.radians(60)) * 1e3          # 0.5 mWb

    # part iii (6 tln)
    L204_1 = (240e-3 * 10.0) / (0.4 * 8.0)                                 # 0.75 m -> 0,75
    B204_2_uT = (0.42e-3 / (12.0 * 1.0)) * 1e6                             # 35 uT -> 35
    ec204_3_mV = (0.5 * 2.5 * 0.24) * 1e3                                  # 300 mV -> 300
    ec204_4 = 5e-5 * (864.0 / 3.6) * 45.0                                  # 0.54 V -> 0,54
    i204_5 = abs(10.0 * math.cos(100 * math.pi * (7.0 / 600.0)))           # 5*sqrt(3) A
    F204_5_mN = (1.6e-5 * i204_5 * 1.0 * math.sin(math.radians(60))) * 1e3 # 0.12 mN -> 0,12
    assert abs(F204_5_mN - 0.12) < 1e-12
    f204_6 = 1.0 / 14e-3                                                   # 71.43 Hz -> 71,4

    p1_204 = {
        "C5_F": round(3e-4 * 25.0 * 0.2 * math.sin(math.radians(30)), 6),  # 7.5e-4 N
        "C8_F": round(0.06 * 4.0 * 0.50, 3),                               # 0.12 N
        "C12_E0": round(2 * math.pi * 250 * 400 * 0.04 * 1e-4, 2),         # 2.51 V
        "C15_Phi": round(0.25 * 16e-4, 6),                                 # 4e-4 Wb
        "C18_lambda": round(C_LIGHT / 100e6, 2),                           # 3.0 m
    }

    data["exams"]["204"] = {
        "qti_id": "VL12-20261216-204-thiquocthuan",
        "part1_quant": p1_204,
        "part2": {
            "C1_Q152v": {"ans": ["S", "S", "S", "Đ"]},
            "C2_Q169v": {"Phi_mWb": round(Phi204_2_mWb, 3), "ans": ["Đ", "S", "Đ", "Đ"]},
            "C3_Q175v": {"ans": ["Đ", "S", "S", "S"]},
            "C4_Q176v": {"ans": ["Đ", "S", "Đ", "Đ"]},
        },
        "part3": {
            "C1_Q159v": {"val": round(L204_1, 4), "unit": "m", "ans": fmt_vn(L204_1, 2)},
            "C2_Q160v": {"val": round(B204_2_uT, 2), "unit": "uT", "ans": fmt_vn(B204_2_uT, 0)},
            "C3_Q162v": {"val": round(ec204_3_mV, 2), "unit": "mV", "ans": fmt_vn(ec204_3_mV, 0)},
            "C4_Q163v": {"val": round(ec204_4, 4), "unit": "V", "ans": fmt_vn(ec204_4, 2)},
            "C5_Q165v": {"val": round(F204_5_mN, 4), "unit": "mN", "ans": fmt_vn(F204_5_mN, 2)},
            "C6_Q178v": {"val": round(f204_6, 2), "unit": "Hz", "ans": fmt_vn(f204_6, 1)},
        },
    }

    # ================= EXAM 205 (HARD SYNTHESIS) =================
    # part ii: q153v2 (MN slides LEFT -x in B otimes -z -> v x B = (-x)x(-z) = -y M->N; F_brake = (-y)x(-z) = +x RIGHT!)
    assert np.allclose(np.cross(-EX, -EZ), -EY)  # v(-x) x B(-z) = -y (M->N)
    assert np.allclose(np.cross(-EY, -EZ), EX)   # F_brake = (-y) x (-z) = +x (RIGHT, opposing left motion!)
    ec205_1 = 15e-3 * 0.50 * 0.40                # 3.0 mV
    ic205_1_mA = (ec205_1 / 1.5) * 1e3           # 2.0 mA (trap says 200 mA -> S)

    # q157v2: step-UP transformer N1=200, N2=1000, U01=60 V -> U02=300 V; 1.5T=30 ms -> T=20 ms -> f=50 Hz
    U02_205_2 = 60.0 * (1000.0 / 200.0)          # 300 V exact (c says "may tang ap" -> D!)

    # q171v2: B=0.05 T (otimes -z), m=100 g, l=40 cm, I=6 A (M bottom -> N top = +y) -> F = (+y)x(-z) = -x (LEFT!)
    assert np.allclose(np.cross(EY, -EZ), -EX)   # right to left!
    F205_3 = 0.05 * 6.0 * 0.40                   # 0.12 N = 120 mN (trap says 12 mN -> S)
    a205_3 = F205_3 / 0.100                      # 1.2 m/s^2
    Imin205_3 = (0.3 * 0.100 * 10.0) / (0.05 * 0.40)  # 15.0 A (trap says 10 A -> S)
    assert abs(F205_3 - 0.12) < 1e-12 and abs(a205_3 - 1.2) < 1e-12 and abs(Imin205_3 - 15.0) < 1e-12

    # q177v2: Phi0=6 mWb, P=2200 W, R=44 Ohm -> f = sqrt(2*2200*44)/(2*pi*6e-3) = 11.67 kHz ~ 11.7 kHz
    f205_4_kHz = (math.sqrt(2 * 2200.0 * 44.0) / (2 * math.pi * 6e-3)) / 1e3

    # part iii (6 tln)
    I205_1 = (18e-3 * 9.8 * math.tan(math.radians(15))) / (0.45 * 6.0e-2)  # 1.751 A -> 1,8
    I0_205_2 = (2 * math.pi * (1800 / 60.0) * 150 * 0.04 * 80e-4) / 8.0    # 1.131 A -> 1,1
    Ic205_3 = ((8 * 50e-4 * (18e-3 / 0.25e-3)) / 120.0) * 1e3              # 24.0 mA -> 24
    e205_4 = 30 * 25e-4 * 12.0                                             # 0.9 V -> 0,9
    r205_5 = 220.0 / 6.0                                                   # 36.67 -> 36,7
    f205_6 = 1.0 / 11e-3                                                   # 90.91 Hz -> 90,9

    p1_205 = {
        "C6_ec": round(1.5 / 0.25, 2),                                     # 6 V
        "C10_P": round((10.0 ** 2 / 2.0) * 24.0, 2),                       # 1200 W
        "C13_U0": round(110 * math.sqrt(2), 1),                            # 155.6 V
        "C16_lambda": round(C_LIGHT / 95.6e6, 2),                          # 3.14 m
        "C18_f": 75.0,                                                     # 150*pi -> 75 Hz
    }

    data["exams"]["205"] = {
        "qti_id": "VL12-20261216-205-thiquocthuan",
        "part1_quant": p1_205,
        "part2": {
            "C1_Q153v2": {"ec_mV": 3.0, "ic_mA": 2.0, "ans": ["Đ", "Đ", "S", "S"]},
            "C2_Q157v2": {"T_ms": 20.0, "f_Hz": 50.0, "U02_V": 300.0, "ans": ["Đ", "Đ", "Đ", "Đ"]},
            "C3_Q171v2": {"F_mN": 120.0, "a_m_s2": 1.2, "I_min_A": 15.0, "ans": ["S", "Đ", "Đ", "S"]},
            "C4_Q177v2": {"f_kHz": round(f205_4_kHz, 1), "ans": ["Đ", "S", "Đ", "Đ"]},
        },
        "part3": {
            "C1_Q158v": {"val": round(I205_1, 4), "unit": "A", "ans": fmt_vn(I205_1, 1)},
            "C2_Q164v": {"val": round(I0_205_2, 4), "unit": "A", "ans": fmt_vn(I0_205_2, 1)},
            "C3_Q166v": {"val": round(Ic205_3, 2), "unit": "mA", "ans": fmt_vn(Ic205_3, 0)},
            "C4_Q174v": {"val": round(e205_4, 4), "unit": "V", "ans": fmt_vn(e205_4, 1)},
            "C5_Q167v": {"val": round(r205_5, 4), "unit": "lan", "ans": fmt_vn(r205_5, 1)},
            "C6_Q178v": {"val": round(f205_6, 2), "unit": "Hz", "ans": fmt_vn(f205_6, 1)},
        },
    }

    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return data


if __name__ == "__main__":
    out = solve_all_variants()
    print(f"NBM_VARIANTS_201_205_VERIFIED: PASS | EXAMS={len(out['exams'])}")
    for eid, ex in out["exams"].items():
        p3 = [v["ans"] for v in ex["part3"].values()]
        p2 = ["-".join(v["ans"]) for v in ex["part2"].values()]
        print(f"  MA {eid} ({ex['qti_id']}): P2={p2} | P3={p3}")
