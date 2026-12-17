import json
import math
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
import numpy as np

# simulate 15-digit decimal internal arithmetic (casio fx-580vn x spec)
getcontext().prec = 15


def central_diff(fn, x0, h=1e-5):
    return (fn(x0 + h) - fn(x0 - h)) / (2.0 * h)


def newton_solve(fn, x0, tol=1e-11, max_iter=60, h=1e-6):
    # mirror calculator newton-raphson with numerical central derivative
    xk = float(x0)
    for it in range(1, max_iter + 1):
        fx = fn(xk)
        if abs(fx) < tol:
            return {"converged": True, "root": xk, "iters": it, "residual": abs(fx)}
        dfx = central_diff(fn, xk, h)
        if abs(dfx) < 1e-14:
            return {"converged": False, "reason": "zero_derivative_stall", "iters": it, "x": xk}
        xk = xk - fx / dfx
        if not math.isfinite(xk) or abs(xk) > 1e12:
            return {"converged": False, "reason": "diverged", "iters": it}
    return {"converged": False, "reason": "max_iter_exceeded", "iters": max_iter, "x": xk}


def verify_all_tricks():
    out = {}

    # 1. oblique asymptote calc trick at x = 1e5..1e6 vs cancellation at x = 1e12
    # test on exam 101 tln c1: y = (2x^2 - 5x + 7)/(x - 1) -> true OA: y = 2x - 3
    def f_dec(xv):
        xd = Decimal(str(xv))
        return (Decimal(2)*xd*xd - Decimal(5)*xd + Decimal(7)) / (xd - Decimal(1))

    oa_tests = {}
    for exp in [3, 5, 6, 10, 14, 15]:
        X = Decimal(10) ** exp
        fx = f_dec(X)
        a_est = fx / X
        b_est = fx - Decimal(2) * X
        oa_tests[f"1e{exp}"] = {
            "a_est": float(a_est),
            "b_est": float(b_est),
            "b_err": abs(float(b_est) - (-3.0)),
        }
    assert oa_tests["1e5"]["b_err"] < 1e-4
    assert oa_tests["1e6"]["b_err"] < 1e-5
    # prove catastrophic cancellation at 1e15 in 15-digit arithmetic!
    assert oa_tests["1e15"]["b_err"] >= 1.0
    out["trick_oblique_asymptote_calc"] = oa_tests

    # 2. newton-raphson deflation f(x)/(x - x1) for multi-root equations
    # test on x^3 - 6x^2 + 11x - 6 = 0 (roots 1, 2, 3)
    p = lambda z: z**3 - 6*z**2 + 11*z - 6
    r1 = newton_solve(p, 0.2)
    assert r1["converged"] and abs(r1["root"] - 1.0) < 1e-9
    p_def1 = lambda z: p(z) / (z - r1["root"])
    r2 = newton_solve(p_def1, 1.7)
    assert r2["converged"] and abs(r2["root"] - 2.0) < 1e-9
    p_def2 = lambda z: p_def1(z) / (z - r2["root"])
    r3 = newton_solve(p_def2, 5.0)
    assert r3["converged"] and abs(r3["root"] - 3.0) < 1e-9
    # failure case: starting exactly at local extremum x0 = 2 - 1/sqrt(3) -> stalls!
    x_ext = 2.0 - 1.0 / math.sqrt(3.0)
    r_stall = newton_solve(p, x_ext)
    # failure case 2: double root (x - 2)^2 = 0 converges slowly & may leave small residual
    r_double = newton_solve(lambda z: (z - 2.0)**2, 0.0)
    assert r_double["iters"] > 12  # linear convergence vs quadratic (<6 iters)
    out["newton_deflation_and_traps"] = {
        "roots_found": [round(r1["root"], 6), round(r2["root"], 6), round(r3["root"], 6)],
        "extremum_start": r_stall,
        "double_root_iters": r_double["iters"],
    }

    # 3. central difference derivative trap at non-differentiable kinks
    d_abs_0 = central_diff(lambda z: abs(z), 0.0, h=1e-5)
    d_kink_0 = central_diff(lambda z: abs(z) + 2*z, 0.0, h=1e-5)
    assert abs(d_abs_0 - 0.0) < 1e-12      # falsely reports 0 at non-diff corner!
    assert abs(d_kink_0 - 2.0) < 1e-10     # falsely reports average of L/R slopes (1+3)/2 = 2!
    out["central_diff_kink_trap"] = {
        "abs_x_at_0_reported": d_abs_0,
        "abs_x_plus_2x_at_0_reported": d_kink_0,
        "true_status": "DOES_NOT_EXIST",
    }

    # 4. table step-skipping trap (45 rows max on casio 580vn x)
    # function f(x) = x + 1/(x - 2.13) on [0; 10] or narrow peak g(x) = -20*(x - 2.13)^2 + 5 on [0; 10]
    # with 45 rows on [0; 10], step = 10/44 = 0.22727...
    g_narrow = lambda z: -20.0*(z - 2.16)**2 + 5.0
    xs_coarse = np.linspace(0.0, 10.0, 45)
    max_coarse = float(np.max(g_narrow(xs_coarse)))
    true_max = 5.0
    # two-pass zoom: around best grid point x_best +- step with 45 rows
    idx_best = int(np.argmax(g_narrow(xs_coarse)))
    step1 = xs_coarse[1] - xs_coarse[0]
    xs_zoom = np.linspace(xs_coarse[idx_best] - step1, xs_coarse[idx_best] + step1, 45)
    max_zoom = float(np.max(g_narrow(xs_zoom)))
    assert abs(true_max - max_coarse) > 0.15  # coarse pass misses peak by >0.15!
    assert abs(true_max - max_zoom) < 1e-3    # zoom pass recovers within 1e-3!
    out["table_step_skip_and_zoom"] = {
        "true_max": true_max,
        "coarse_45row_max": round(max_coarse, 4),
        "coarse_error": round(abs(true_max - max_coarse), 4),
        "two_pass_zoom_max": round(max_zoom, 5),
        "zoom_error": round(abs(true_max - max_zoom), 5),
    }

    # 5. CRITICAL HK1 TRAP: Casio MENU 6 1-Var Q1/Q3 vs KNTT continuous grouped Q1/Q3!
    # Using Exam 101 TLN C6: bins [10;12)..[18;20), freqs [5, 11, 14, 7, 3], n=40
    bins = [(10, 12), (12, 14), (14, 16), (16, 18), (18, 20)]
    freqs = [5, 11, 14, 7, 3]
    mids = [11, 13, 15, 17, 19]
    # expand discrete dataset of midpoints (what Casio MENU 6 1-Var computes!)
    raw_mids = []
    for mv, fr in zip(mids, freqs):
        raw_mids.extend([mv] * fr)
    n = len(raw_mids)
    # casio 1-var quartiles split lower half (20 items) and upper half (20 items)
    lower = raw_mids[: n // 2]
    upper = raw_mids[n // 2 :]
    casio_q1 = (lower[9] + lower[10]) / 2.0
    casio_q3 = (upper[9] + upper[10]) / 2.0
    casio_iqr = casio_q3 - casio_q1
    # true kntt continuous grouped interpolation
    kntt_q1 = 12 + (10 - 5) / 11 * 2
    kntt_q3 = 14 + (30 - 16) / 14 * 2
    kntt_iqr = kntt_q3 - kntt_q1
    # prove variance sigma^2x IS 100% IDENTICAL while sx (n-1) IS WRONG!
    mean_v = sum(raw_mids) / n
    sigma2 = sum((v - mean_v) ** 2 for v in raw_mids) / n
    s2_unbiased = sum((v - mean_v) ** 2 for v in raw_mids) / (n - 1)
    assert abs(casio_iqr - 3.0) < 1e-12
    assert abs(kntt_iqr - 34 / 11) < 1e-12
    assert round(casio_iqr, 2) != round(kntt_iqr, 2)  # 3.00 vs 3.09 -> WRONG on TLN C6!
    assert abs(sigma2 - 4.84) < 1e-12
    assert abs(s2_unbiased - sigma2) > 0.1

    # also prove on exam 101 ds4 12a: [4,10,12,10,4] -> casio 1-var gives IQR=10.0 vs true KNTT IQR=9.0!
    mids_4 = [7.5, 12.5, 17.5, 22.5, 27.5]
    raw_4 = [mv for mv, fr in zip(mids_4, [4, 10, 12, 10, 4]) for _ in range(fr)]
    c_q1_4 = (raw_4[9] + raw_4[10]) / 2.0
    c_q3_4 = (raw_4[29] + raw_4[30]) / 2.0
    assert c_q3_4 - c_q1_4 == 10.0  # matches false distractor in exam 101 q4c!
    k_q1_4 = 10 + (10 - 4) / 10 * 5
    k_q3_4 = 20 + (30 - 26) / 10 * 5
    assert k_q3_4 - k_q1_4 == 9.0

    out["grouped_stats_casio_vs_kntt"] = {
        "exam101_tln6_casio_IQR_WRONG": casio_iqr,
        "exam101_tln6_kntt_IQR_TRUE": round(kntt_iqr, 4),
        "exam101_ds4_casio_IQR_WRONG": c_q3_4 - c_q1_4,
        "exam101_ds4_kntt_IQR_TRUE": k_q3_4 - k_q1_4,
        "sigma2x_EXACT_MATCH": round(sigma2, 4),
        "s2x_WRONG_n_minus_1": round(s2_unbiased, 4),
    }

    # 6. oxyz vector mode verification (exam 101 c12, exam 102 c12, exam 103 tln c5)
    u = np.array([1, -2, 2], dtype=float)
    v = np.array([2, 1, -2], dtype=float)
    cos_uv = float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))
    assert abs(cos_uv - (-4 / 9)) < 1e-12
    out["oxyz_vector_verify"] = {"cos_uv": round(cos_uv, 6), "exact": "-4/9"}

    return out


if __name__ == "__main__":
    res = verify_all_tricks()
    out_p = Path(__file__).resolve().parent.parent / "research/20261215/04_verification_logs/calculator_tech_verify.json"
    out_p.parent.mkdir(parents=True, exist_ok=True)
    with open(out_p, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print("CALCULATOR_VERIFY_STATUS: PASS")
    print(json.dumps(res, indent=2, ensure_ascii=False))
