# CURATED CALCULATOR SPEC LEDGER — CASIO FX-580VN X vs FLEXIO FX-799VN (2026-12-15)

| Spec / Claim | Casio fx-580VN X | Thiên Long Flexio Fx-799VN | Verification Label | Source Basis |
| :--- | :--- | :--- | :---: | :--- |
| Exam-room approval (Bộ GD&ĐT) | Approved | Approved (Quatest 3) | `VERIFIED_MANUAL` | Casio/Bitex & `thienlong.vn` |
| Total built-in functions | 521 | 529 | `CORROBORATED` | Bitex & Thiên Long product sheets |
| Internal / display mantissa digits | 15 internal / 10+2 display | `UNVERIFIED_SKIPPED` (closed firmware, unpublished) | `VERIFIED_MANUAL` (580) / `UNVERIFIED_SKIPPED` (799) | `support.casio.com` |
| Main navigation & shortcut keys | `MENU` (12 icons `1..9, A..C`), `SHIFT`, `ALPHA`, `OPTN`, `CALC`, `STO`, `S⇔D` | `HOME`/`MODE`, `OPTN`, `SHIFT`, `ALPHA`, dedicated side **Gán – Gọi nhanh** shortcut keys; `dAns`/`PAns` (Ver 2026) | `VERIFIED_MANUAL` | Official manuals (`casio.com`, `thienlong.vn`) |
| `CATALOG` / `FORMAT` keys | Absent (those belong to Casio fx-880BTG) | Cited in some retail guides; verify physical faceplate on user unit | `CORROBORATED` (verify unit revision) | `thienlong.vn` / retail guides |
| Matrix max dimension & vars | `4×4`, 4 vars (`MatA..MatD`) | Matrix supported (`OPTN` operations); max dim unpublished in scraped primary text | `VERIFIED_MANUAL` (580) / `CORROBORATED` (799) | `support.casio.com`, `thienlong.vn` |
| Vector max dimension & vars | **2D or 3D** (NOT 4D!), 4 vars (`VctA..VctD`) | 2D/3D vector + upgraded **Chế độ Hình học không gian (~30 tính năng, Ver 2026)** | `VERIFIED_MANUAL` | `support.casio.com`, `thienlong.vn` |
| `TABLE` row limit | **45 rows** (1 func $f(x)$) / **30 rows** (2 funcs $f, g$) | `TABLE` supported; hard ceiling unpublished in open text | `VERIFIED_MANUAL` (580) / `UNVERIFIED_SKIPPED` (799) | `support.casio.com` |
| `SOLVE` root-finding algorithm | Newton-Raphson with numerical derivative (`SHIFT`+`CALC`) | Enhanced `SHIFT SOLVE` (Ver 2026 speed upgrade; closed source) | `VERIFIED_MANUAL` | `support.casio.com`, `thienlong.vn` |
| Numerical derivative algorithm | Central difference $\frac{f(x+h)-f(x-h)}{2h}$ | Numerical derivative supported (internal $h$ unpublished) | `VERIFIED_MANUAL` (580) / `UNVERIFIED_SKIPPED` (799) | `support.casio.com` |
| Grouped Statistics (GDPT 2018) | `MENU 6 -> 1-Var` (`Freq On`): `σ²x, σx` **EXACT**, `Q1, Q3` **DISCRETE MIDPOINT ONLY (WRONG FOR KNTT!)** | Dedicated grouped-data stats workflow (tứ phân vị, phương sai, độ lệch chuẩn — always cross-check `Q1/Q3` formula vs KNTT interpolation!) | `VERIFIED_MANUAL` + Python `PASS` | `verify_calculator_techniques.py` |
| Spreadsheet mode | **Absent** on fx-580VN X (exists on fx-991EX/880BTG) | Not primary feature in HK1 workflow | `VERIFIED_MANUAL` | `support.casio.com` |
