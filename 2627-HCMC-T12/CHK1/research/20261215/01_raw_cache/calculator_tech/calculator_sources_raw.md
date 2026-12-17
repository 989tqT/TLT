# RAW RESEARCH CACHE — CASIO FX-580VN X & FLEXIO FX-799VN (2026-12-15)

> Untrusted external search cache saved prior to Python verification & curation. Every claim is classified in `knowledge_base/CALCULATOR_MASTERY_580_799.md` strictly as `VERIFIED_MANUAL`, `CORROBORATED`, or `UNVERIFIED_SKIPPED`.

## Sources Captured
1. **Casio Official Support (`support.casio.com` — fx-580VN X User's Guide):**
   - Internal calculation: 15-digit mantissa; Display: 10-digit mantissa + 2-digit exponent (`VERIFIED_MANUAL`).
   - `TABLE` (`MENU 8`): Max **45 rows** for single function $f(x)$; max **30 rows** for dual functions $f(x), g(x)$ (`VERIFIED_MANUAL`).
   - `SOLVE` (`SHIFT` + `CALC`): Newton's method (Newton-Raphson) using numerical derivative approximation and initial guess $X_0$ (`VERIFIED_MANUAL`).
   - Numerical derivative `d/dx`: Central difference approximation $\frac{f(x+h)-f(x-h)}{2h}$ (`VERIFIED_MANUAL`).
   - `Matrix` (`MENU 4`): Up to `4×4`, 4 variables `MatA..MatD` (`VERIFIED_MANUAL`).
   - `Vector` (`MENU 5`): 2D or 3D vectors, 4 variables `VctA..VctD` (`VERIFIED_MANUAL` — note: third-party snippets occasionally conflate 4 variables with 4 dimensions; corrected).
   - `MENU` 12 modes: `1: Calculate`, `2: Complex`, `3: Base-N`, `4: Matrix`, `5: Vector`, `6: Statistics`, `7: Distribution`, `8: Table`, `9: Equation/Func` (simul 2–4, poly deg 2–4), `A: Inequality` (deg 2–4), `B: Verify`, `C: Ratio`. (Note: Spreadsheet exists on fx-991EX/880BTG, NOT fx-580VN X).
2. **Thiên Long Official (`thienlong.vn` — Flexio Fx-799VN / Ver 2026 & Emulator User's Guide):**
   - **529 features**, Quatest 3 standard, MoET exam-room approved, 7-year warranty (`CORROBORATED` / `VERIFIED_MANUAL`).
   - Dedicated **Gán – Gọi nhanh tính năng** (quick-assign side/shortcut keys) (`VERIFIED_MANUAL`).
   - Dedicated **Chế độ Hình học / Hình học không gian (Oxyz)** (~30 functions; Ver 2026 adds triangle solving, 3D angle, line/plane equations, distances, relative positions) (`VERIFIED_MANUAL`).
   - **Thống kê dữ liệu ghép nhóm** (grouped stats, quartiles/median/mode/variance/sd support) (`CORROBORATED`).
   - **Ver 2026 calculation upgrades:** complex equation solver (incl. conjugate $\bar{z}$), `dAns` and `PAns` answer memory, faster `SHIFT SOLVE` (`VERIFIED_MANUAL`).
   - **Unverified specs explicitly NOT fabricated (`UNVERIFIED_SKIPPED`):** Internal firmware source/BCD bit width of Fx-799VN, hard TABLE row ceiling of Fx-799VN, and physical key-label overlap with Casio 880BTG (`CATALOG`/`FORMAT` cited in retailer pages without primary schematic confirmation).
