"""structure-preserving parametric number mutator for T12_114 (Quang Ninh CHK1) and VL12_NBM178 (178Q)."""

from __future__ import annotations

import copy
import math
import random
from typing import Any


def _fmt_vn(val: float, decimals: int = 2) -> str:
    rounded = round(val, decimals)
    if abs(rounded - round(rounded)) < 1e-9:
        return str(int(round(rounded)))
    txt = f"{rounded:.{decimals}f}".rstrip("0").rstrip(".")
    return txt.replace(".", "{,}")


def _fmt_ans(val: float, decimals: int = 2) -> str:
    rounded = round(val, decimals)
    if decimals == 0 or abs(rounded - round(rounded)) < 1e-9:
        return str(int(round(rounded)))
    txt = f"{rounded:.{decimals}f}".rstrip("0").rstrip(".")
    return txt.replace(".", ",")


def _set_p1_options(q: dict[str, Any], texts: list[str], correct_idx: int, expl: str) -> None:
    letters = ["A", "B", "C", "D"]
    q["options"] = [{"label": letters[i], "text": texts[i]} for i in range(4)]
    q["answer"] = letters[correct_idx]
    q["accepted_answers"] = [letters[correct_idx]]
    q["explanation"] = expl


def _mutate_t12_114(exam: dict[str, Any], rng: random.Random) -> int:
    mutated = 0

    for q in exam.get("part1", []):
        num = int(q["number"])
        if num == 2:
            c = rng.choice([2, 4, 5, 6, 7])
            q["stem"] = f"Giá trị nhỏ nhất của hàm số $y = x^4 - 2x^2 + {c}$ trên đoạn $[0; 2]$ bằng"
            _set_p1_options(
                q,
                [f"${c}$.", f"${8 + c}$.", f"${c - 1}$.", f"${c - 3}$."],
                2,
                f"$y' = 4x^3 - 4x = 0 \\Rightarrow x = 1 \\in [0;2]$, $\\min = y(1) = {c - 1}$.",
            )
            mutated += 1
        elif num == 3:
            a = rng.choice([2, 3, 5, 6])
            b = rng.choice([1, 2])
            h = round(a / b, 2)
            h_txt = _fmt_vn(h, 2)
            q["stem"] = f"Tiệm cận ngang của đồ thị hàm số $y = \\dfrac{{{a}x - 1}}{{{b}x + {3 * b}}}$ là đường thẳng có phương trình"
            _set_p1_options(
                q,
                [f"$y = {h_txt}$.", f"$y = {a}$.", "$x = -3$.", f"$x = \\dfrac{{1}}{{{a}}}$."],
                0,
                f"$\\lim_{{x\\to\\pm\\infty}} y = \\dfrac{{{a}}}{{{b}}} = {h_txt}$.",
            )
            mutated += 1
        elif num == 7:
            edge = rng.choice([3, 4, 5, 6])
            e2 = edge * edge
            q["stem"] = f"Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng ${edge}$. Tích vô hướng $\\overrightarrow{{AB'}} \\cdot \\overrightarrow{{AD'}}$ bằng"
            _set_p1_options(
                q,
                [f"${2 * e2}$.", f"${e2}\\sqrt{{2}}$.", f"${e2}$.", "$0$."],
                2,
                f"$\\triangle AB'D'$ đều cạnh ${edge}\\sqrt{{2}}$ nên $\\overrightarrow{{AB'}}\\cdot\\overrightarrow{{AD'}} = ({edge}\\sqrt{{2}})^2\\cos 60^\\circ = {e2}$.",
            )
            mutated += 1
        elif num == 8:
            x0 = rng.choice([-4, -2, 2, 4, 5])
            y0 = rng.choice([-3, -2, 1, 3])
            z0 = rng.choice([-3, 1, 2, 4])
            q["stem"] = f"Trong không gian $Oxyz$, hình chiếu vuông góc của điểm $M({x0}; {y0}; {z0})$ trên mặt phẳng $(Oxz)$ là điểm có tọa độ"
            _set_p1_options(
                q,
                [f"$(0; {y0}; {z0})$.", f"$({x0}; {y0}; 0)$.", f"$(0; {y0}; 0)$.", f"$({x0}; 0; {z0})$."],
                3,
                f"Chiếu lên $(Oxz)$ giữ nguyên $x, z$ và cho $y = 0$: $({x0}; 0; {z0})$.",
            )
            mutated += 1
        elif num == 9:
            mx, my, mz = rng.randint(-3, 4), rng.randint(-3, 4), rng.randint(-3, 4)
            dx, dy, dz = rng.choice([-2, -1, 1, 2]), rng.choice([-3, -1, 2, 3]), rng.choice([-2, 1, 2])
            ax, ay, az = mx - dx, my - dy, mz - dz
            bx, by, bz = mx + dx, my + dy, mz + dz
            q["stem"] = f"Trong không gian $Oxyz$, cho hai điểm $A({ax}; {ay}; {az})$ và $B({bx}; {by}; {bz})$. Trung điểm của đoạn thẳng $AB$ có tọa độ là"
            _set_p1_options(
                q,
                [f"$({mx}; {my}; {mz})$.", f"$({2 * mx}; {2 * my}; {2 * mz})$.", f"$({dx}; {dy}; {dz})$.", f"$({-dx}; {-dy}; {-dz})$."],
                0,
                f"Trung điểm $I = \\frac{{A+B}}{{2}} = ({mx}; {my}; {mz})$.",
            )
            mutated += 1
        elif num == 10:
            a1, a2, a3 = rng.choice([2, 3, 4]), rng.choice([-2, -1, 1]), rng.choice([1, 2, 3])
            b1, b2, b3 = rng.choice([1, 2]), rng.choice([2, 3]), rng.choice([-4, -3, -2])
            dot = a1 * b1 + a2 * b2 + a3 * b3
            q["stem"] = f"Trong không gian $Oxyz$, cho hai vectơ $\\vec{{a}} = ({a1}; {a2}; {a3})$ và $\\vec{{b}} = ({b1}; {b2}; {b3})$. Tích vô hướng $\\vec{{a}} \\cdot \\vec{{b}}$ bằng"
            _set_p1_options(
                q,
                [f"${abs(dot) + 4}$.", f"$({a1 * b1}; {a2 * b2}; {a3 * b3})$.", f"${dot + 2}$.", f"${dot}$."],
                3,
                f"$\\vec{{a}}\\cdot\\vec{{b}} = {a1}\\cdot({b1}) + ({a2})\\cdot({b2}) + ({a3})\\cdot({b3}) = {dot}$.",
            )
            mutated += 1
        elif num == 11:
            l0 = rng.choice([3, 4, 5])
            step = rng.choice([1, 2])
            rng_val = 5 * step
            q["stem"] = (
                f"Thời gian ngủ mỗi đêm của $40$ học sinh lớp 12 được thống kê trong bảng sau:\n\n"
                f"| Thời gian (giờ) | $[{l0}; {l0 + step})$ | $[{l0 + step}; {l0 + 2 * step})$ | $[{l0 + 2 * step}; {l0 + 3 * step})$ | $[{l0 + 3 * step}; {l0 + 4 * step})$ | $[{l0 + 4 * step}; {l0 + 5 * step})$ |\n"
                f"| :--- | :---: | :---: | :---: | :---: | :---: |\n"
                f"| **Số học sinh** | $3$ | $8$ | $15$ | $10$ | $4$ |\n\n"
                f"Khoảng biến thiên của mẫu số liệu ghép nhóm trên bằng"
            )
            _set_p1_options(
                q,
                [f"${l0 + 5 * step}$.", f"${rng_val}$.", "$15$.", f"${l0}$."],
                1,
                f"$R = {l0 + 5 * step} - {l0} = {rng_val}$.",
            )
            mutated += 1

    for q in exam.get("part2", []):
        num = int(q["number"])
        if num == 1:
            s = rng.choice([-1, 1, 2])
            # f(x) = ((x-s)^2 - (x-s) - 1)/(x - s - 2), exact vertical & invariance shift
            a_coef = 1 + 2 * s
            c_coef = s * s + s - 1
            d_const = s + 2
            sign_a = f"- {a_coef}" if a_coef > 0 else f"+ {-a_coef}"
            sign_c = f"+ {c_coef}" if c_coef >= 0 else f"- {-c_coef}"
            sign_d = f"- {d_const}" if d_const >= 0 else f"+ {-d_const}"
            q["stem"] = f"Cho hàm số $y = f(x) = \\dfrac{{x^2 {sign_a}x {sign_c}}}{{x {sign_d}}}$."
            lo_num = 5 + 2 * s
            q["subitems"] = [
                {"label": "a", "text": f"Hàm số đã cho nghịch biến trên khoảng $({3 + s}; +\\infty)$.", "answer": "S", "topic": q["topic"], "level": "NB"},
                {"label": "b", "text": f"Hàm số đã cho đạt cực đại tại $x = {3 + s}$.", "answer": "S", "topic": q["topic"], "level": "TH"},
                {"label": "c", "text": f"Giá trị nhỏ nhất của hàm số đã cho trên đoạn $\\left[\\dfrac{{{lo_num}}}{{2}}; {4 + s}\\right]$ bằng $5$.", "answer": "Đ", "topic": q["topic"], "level": "TH"},
                {"label": "d", "text": "Hai đường tiệm cận của đồ thị hàm số đã cho cùng với trục hoành tạo thành một tam giác có diện tích bằng $\\dfrac{9}{2}$.", "answer": "Đ", "topic": q["topic"], "level": "VD"},
            ]
            q["explanation"] = f"Tịnh tiến $u = x - ({s})$ về dạng gốc $\\frac{{u^2-u-1}}{{u-2}}$; đáp án đúng theo thứ tự là S – S – Đ – Đ."
            mutated += 1
        elif num == 2:
            L = rng.choice([8, 10, 12])
            W = rng.choice([6, 8])
            H = rng.choice([3.6, 4.0, 4.2])
            wire = rng.choice([0.6, 0.8])
            ix, iy, iz = L / 2, W / 2, round(H - wire, 2)
            ib = math.sqrt((ix - L) ** 2 + iy ** 2 + iz ** 2)
            thresh = 6 if L == 8 else 7
            q["stem"] = (
                f"Một phòng học có dạng hình hộp chữ nhật $ABCD.A'B'C'D'$ với chiều dài $AB = {L}\\text{{ m}}$, "
                f"chiều rộng $AD = {W}\\text{{ m}}$ và chiều cao $AA' = {_fmt_vn(H, 1)}\\text{{ m}}$. "
                f"Chọn hệ trục tọa độ $Oxyz$ như hình bên: gốc $O$ trùng với $A$, các điểm $B, D, A'$ lần lượt thuộc các tia $Ox, Oy, Oz$ "
                f"(đơn vị trên mỗi trục là mét). Một bóng đèn được treo bằng một sợi dây thẳng đứng dài ${_fmt_vn(wire, 1)}\\text{{ m}}$, "
                f"đầu trên của dây gắn tại tâm $H$ của hình chữ nhật $A'B'C'D'$ (trần nhà). Coi bóng đèn là điểm $I$ ở đầu dưới của sợi dây."
            )
            q["subitems"] = [
                {"label": "a", "text": f"Điểm $C'$ có tọa độ là $({L}; {W}; {_fmt_vn(H, 1)})$.", "answer": "Đ", "topic": q["topic"], "level": "NB"},
                {"label": "b", "text": f"Điểm $C$ có tọa độ là $({W}; {L}; 0)$.", "answer": "S", "topic": q["topic"], "level": "NB"},
                {"label": "c", "text": f"Bóng đèn ở vị trí điểm có tọa độ $({_fmt_vn(ix, 1)}; {_fmt_vn(iy, 1)}; {_fmt_vn(iz, 1)})$.", "answer": "Đ", "topic": q["topic"], "level": "TH"},
                {"label": "d", "text": f"Khoảng cách từ bóng đèn đến điểm $B$ lớn hơn ${thresh}\\text{{ m}}$.", "answer": "Đ" if ib > thresh else "S", "topic": q["topic"], "level": "VD"},
            ]
            q["explanation"] = f"$C({L};{W};0)$, $I({_fmt_vn(ix, 1)};{_fmt_vn(iy, 1)};{_fmt_vn(iz, 1)})$, $IB = {ib:.2f}\\text{{ m}}$."
            mutated += 1
        elif num == 3:
            dx, dy, dz = rng.choice([-1, 1, 2]), rng.choice([-1, 1, 2]), rng.choice([0, 1, 2])
            ax, ay, az = 2 + dx, 1 + dy, -1 + dz
            bx, by, bz = 0 + dx, 3 + dy, 2 + dz
            cx, cy, cz = 4 + dx, -1 + dy, 5 + dz
            mid_z_wrong = round((bz + cz) / 2 - 0.5, 1)
            dx_d, dy_d, dz_d = ax + cx - bx, ay + cy - by, az + cz - bz
            # min(MA^2+MB^2+MC^2) for M in (Oxy): GA^2+GB^2+GC^2 + 3*z_G^2
            gx, gy, gz = (ax + bx + cx) / 3, (ay + by + cy) / 3, (az + bz + cz) / 3
            s_min = round(
                (ax - gx) ** 2 + (ay - gy) ** 2 + (az - gz) ** 2
                + (bx - gx) ** 2 + (by - gy) ** 2 + (bz - gz) ** 2
                + (cx - gx) ** 2 + (cy - gy) ** 2 + (cz - gz) ** 2
                + 3 * (gz ** 2)
            )
            q["stem"] = f"Trong không gian $Oxyz$, cho ba điểm $A({ax}; {ay}; {az})$, $B({bx}; {by}; {bz})$ và $C({cx}; {cy}; {cz})$."
            q["subitems"] = [
                {"label": "a", "text": "$\\overrightarrow{AB} = (-2; 2; 3)$.", "answer": "Đ", "topic": q["topic"], "level": "NB"},
                {"label": "b", "text": f"Trung điểm của đoạn thẳng $BC$ có tọa độ là $({(bx + cx) // 2}; {(by + cy) // 2}; {_fmt_vn(mid_z_wrong, 1)})$.", "answer": "S", "topic": q["topic"], "level": "NB"},
                {"label": "c", "text": f"Nếu $ABCD$ là hình bình hành thì điểm $D$ có tọa độ là $({dx_d}; {dy_d}; {dz_d})$.", "answer": "Đ", "topic": q["topic"], "level": "TH"},
                {"label": "d", "text": f"Khi điểm $M$ thay đổi trên mặt phẳng $(Oxy)$, giá trị nhỏ nhất của $MA^2 + MB^2 + MC^2$ bằng ${s_min + 4}$.", "answer": "S", "topic": q["topic"], "level": "VD"},
            ]
            q["explanation"] = f"Tịnh tiến bộ điểm theo $({dx};{dy};{dz})$: $\\min(MA^2+MB^2+MC^2) = {s_min} \\ne {s_min + 4}$."
            mutated += 1
        elif num == 4:
            k = rng.choice([1, 2])
            pct = rng.choice([20, 30])
            r_val = 250 * k
            iqr = 82.5 * k
            var_val = 3118.75 * k * k
            q["stem"] = (
                f"Lượng điện tiêu thụ trong một tháng của $40$ hộ gia đình tại một khu dân cư được thống kê trong bảng sau:\n\n"
                f"| Lượng điện (kWh) | $[{100 * k}; {150 * k})$ | $[{150 * k}; {200 * k})$ | $[{200 * k}; {250 * k})$ | $[{250 * k}; {300 * k})$ | $[{300 * k}; {350 * k})$ |\n"
                f"| :--- | :---: | :---: | :---: | :---: | :---: |\n"
                f"| **Số hộ** | $4$ | $10$ | $14$ | $8$ | $4$ |"
            )
            q["subitems"] = [
                {"label": "a", "text": f"Khoảng biến thiên của mẫu số liệu ghép nhóm trên bằng ${r_val}\\text{{ kWh}}$.", "answer": "Đ", "topic": q["topic"], "level": "NB"},
                {"label": "b", "text": f"Khoảng tứ phân vị của mẫu số liệu ghép nhóm trên bằng ${_fmt_vn(iqr, 1)}\\text{{ kWh}}$.", "answer": "Đ", "topic": q["topic"], "level": "TH"},
                {"label": "c", "text": f"Phương sai của mẫu số liệu ghép nhóm trên bằng ${_fmt_vn(var_val, 2)}$.", "answer": "Đ", "topic": q["topic"], "level": "TH"},
                {"label": "d", "text": f"Sau khi lắp hệ thống điện mặt trời áp mái, lượng điện lấy từ lưới điện của mỗi hộ đều giảm ${pct}\\%$ so với trước (đầu mút các nhóm cũng giảm ${pct}\\%$ tương ứng, tần số giữ nguyên). Khi đó phương sai của mẫu số liệu ghép nhóm mới giảm ${pct}\\%$ so với phương sai của mẫu số liệu ban đầu.", "answer": "S", "topic": q["topic"], "level": "VD"},
            ]
            q["explanation"] = f"Nhân đầu mút với ${k}$, $R={r_val}$, $\\Delta_Q={_fmt_vn(iqr, 1)}$, $s^2={_fmt_vn(var_val, 2)}$; giảm ${pct}\\%$ làm phương sai nhân $(1-0,{pct // 10})^2$."
            mutated += 1

    for q in exam.get("part3", []):
        num = int(q["number"])
        if num == 1:
            k = rng.choice([1, 2])
            dx, dy, dz = rng.randint(-2, 2), rng.randint(-2, 2), rng.randint(-2, 2)
            ax, ay, az = 1 * k + dx, -2 * k + dy, 3 * k + dz
            bx, by, bz = 4 * k + dx, 2 * k + dy, 3 * k + dz
            cx, cy, cz = 1 * k + dx, 2 * k + dy, 6 * k + dz
            perim = 5 * k + 5 * k + math.hypot(4 * k, 3 * k)
            ans_str = _fmt_ans(perim, 1)
            q["stem"] = f"Trong không gian $Oxyz$, cho ba điểm $A({ax}; {ay}; {az})$, $B({bx}; {by}; {bz})$ và $C({cx}; {cy}; {cz})$. Tính chu vi của tam giác $ABC$ *(kết quả làm tròn đến hàng phần mười)*."
            q["answer"] = ans_str
            q["explanation"] = f"Chu vi $AB + BC + CA = {ans_str}$."
            mutated += 1
        elif num == 2:
            freqs = rng.choice([[5, 9, 14, 8, 4], [4, 10, 14, 8, 4], [6, 8, 12, 10, 4], [4, 8, 16, 8, 4]])
            mids = [1.25, 1.75, 2.25, 2.75, 3.25]
            n_tot = sum(freqs)
            mean = sum(f * x for f, x in zip(freqs, mids)) / n_tot
            var = sum(f * (x - mean) ** 2 for f, x in zip(freqs, mids)) / n_tot
            sd = math.sqrt(var)
            ans_str = _fmt_ans(sd, 2)
            q["stem"] = (
                f"Khối lượng của ${n_tot}$ con cá song (cá mú) nuôi lồng bè trên vịnh Bái Tử Long khi thu hoạch được thống kê trong bảng sau:\n\n"
                f"| Khối lượng (kg) | $[1{{,}}0; 1{{,}}5)$ | $[1{{,}}5; 2{{,}}0)$ | $[2{{,}}0; 2{{,}}5)$ | $[2{{,}}5; 3{{,}}0)$ | $[3{{,}}0; 3{{,}}5)$ |\n"
                f"| :--- | :---: | :---: | :---: | :---: | :---: |\n"
                f"| **Số con** | ${freqs[0]}$ | ${freqs[1]}$ | ${freqs[2]}$ | ${freqs[3]}$ | ${freqs[4]}$ |\n\n"
                f"Tính độ lệch chuẩn của mẫu số liệu ghép nhóm trên *(kết quả làm tròn đến hàng phần trăm)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$\\bar{{x}} = {mean:.3f}$, $s = \\sqrt{{{var:.5f}}} \\approx {ans_str}$."
            mutated += 1
        elif num == 3:
            k = rng.choice([1, 2])
            c = rng.choice([2, 3, 4, 5, 6, 7])
            ab = math.hypot(2, 4 * k)
            ans_str = _fmt_ans(ab, 2)
            k_prefix = "" if k == 1 else str(k)
            q["stem"] = f"Cho hàm số $y = {k_prefix}x^3 - {3 * k}x^2 + {c}$ có đồ thị $(C)$. Gọi $A, B$ là hai điểm cực trị của $(C)$. Tính độ dài đoạn thẳng $AB$ *(kết quả làm tròn đến hàng phần trăm)*."
            q["answer"] = ans_str
            q["explanation"] = f"Hai cực trị $(0; {c})$ và $(2; {c - 4 * k})$, nên $AB = \\sqrt{{4 + {(4 * k) ** 2}}} \\approx {ans_str}$."
            mutated += 1
        elif num == 5:
            a, b, c = rng.choice([(30, 40, 50), (35, 45, 55), (40, 50, 60), (45, 55, 65), (50, 60, 70)])
            ans_val = round(math.sqrt(2 * (a * a + b * b + c * c)))
            ans_str = str(ans_val)
            q["stem"] = (
                f"Một khung kim loại có dạng tứ diện $ABCD$ với $AB = CD = {a}\\text{{ cm}}$, $AC = BD = {b}\\text{{ cm}}$ và $AD = BC = {c}\\text{{ cm}}$. "
                f"Người ta chọn một điểm $M$ nằm bên trong khối tứ diện rồi hàn bốn thanh kim loại thẳng $MA, MB, MC, MD$ để gia cố khung (hình bên). "
                f"Tổng độ dài nhỏ nhất của bốn thanh kim loại đó là bao nhiêu xentimét *(kết quả làm tròn đến hàng đơn vị)*?"
            )
            q["answer"] = ans_str
            q["explanation"] = f"Tứ diện gần đều: $\\sum MA_{{\\min}} = \\sqrt{{2({a}^2+{b}^2+{c}^2)}} \\approx {ans_str}\\text{{ cm}}$."
            mutated += 1
        elif num == 6:
            k = rng.choice([1, 2])
            ans_str = str(146 * k)
            q["stem"] = (
                f"Trong không gian với hệ trục tọa độ $Oxyz$ (đơn vị trên mỗi trục là mét), mặt phẳng $(Oxy)$ là mặt nước biển, trục $Oz$ hướng thẳng đứng lên trên. "
                f"Một tuyến phao quan trắc môi trường là đường thẳng $\\Delta$ nằm trên mặt nước, đi qua gốc tọa độ $O$ và điểm $Q({60 * k}; {80 * k}; 0)$. "
                f"Một thiết bị bay không người lái (drone) xuất phát từ trạm $A({78 * k}; {4 * k}; {25 * k})$ trên một hòn đảo, bay thẳng xuống lấy mẫu nước biển tại một điểm $M$ trên tuyến phao $\\Delta$, "
                f"rồi bay thẳng đến điểm $B({58 * k}; {144 * k}; {9 * k})$ trên boong một tàu nghiên cứu đang neo đậu để giao mẫu (hình dưới). "
                f"Coi drone và các vị trí trên như các điểm. Quãng đường bay $AM + MB$ ngắn nhất của drone là bao nhiêu mét *(kết quả làm tròn đến hàng đơn vị)*?"
            )
            q["answer"] = ans_str
            q["explanation"] = f"Nhân đồng dạng tỉ lệ ${k}$: quãng đường ngắn nhất $AM+MB = {ans_str}\\text{{ m}}$."
            mutated += 1

    return mutated


def _mutate_vl12_nbm178(exam: dict[str, Any], rng: random.Random) -> int:
    mutated = 0

    for q in exam.get("part1", []):
        lbl = q.get("orig_label", "")
        if q.get("images"):
            continue
        if lbl == "Q4":
            dt = rng.choice([0.1, 0.2, 0.5])
            dphi = rng.choice([0.8, 1.2, 1.6])
            e = dphi / dt
            q["stem"] = f"Từ thông qua một mạch điện kín biến thiên đều theo thời gian. Trong khoảng thời gian ${_fmt_vn(dt, 1)}\\text{{ s}}$, từ thông qua mạch biến thiên một lượng là ${_fmt_vn(dphi, 1)}\\text{{ Wb}}$. Độ lớn suất điện động cảm ứng xuất hiện trong mạch bằng"
            _set_p1_options(q, [f"${_fmt_vn(e * 10, 2)}\\text{{ V}}$.", f"${_fmt_vn(e / 100, 3)}\\text{{ V}}$.", f"${_fmt_vn(e, 2)}\\text{{ V}}$.", f"${_fmt_vn(e / 10, 2)}\\text{{ V}}$."], 2, f"$e = \\frac{{\\Delta\\Phi}}{{\\Delta t}} = {_fmt_vn(e, 2)}\\text{{ V}}$.")
            mutated += 1
        elif lbl in ("Q5", "Q15", "Q92"):
            irms = rng.choice([2, 4, 6, 8, 10])
            q["stem"] = f"Dòng điện xoay chiều chạy qua một đoạn mạch có biểu thức $i = {irms}\\sqrt{{2}}\\cos(100\\pi t)\\text{{ (A)}}$. Giá trị hiệu dụng của cường độ dòng điện là"
            _set_p1_options(q, [f"${irms}\\text{{ A}}$.", f"${irms}\\sqrt{{2}}\\text{{ A}}$.", f"${irms / 2:g}\\text{{ A}}$.", f"${2 * irms}\\text{{ A}}$."], 0, f"$I = \\frac{{I_0}}{{\\sqrt{{2}}}} = {irms}\\text{{ A}}$.")
            mutated += 1
        elif lbl == "Q19":
            freq = rng.choice([88.5, 92.7, 99.9, 102.5])
            lam = 300.0 / freq
            q["stem"] = f"Một kênh phát thanh FM phát sóng điện từ có tần số ${_fmt_vn(freq, 1)}\\text{{ MHz}}$ (vận tốc truyền sóng $c = 3\\cdot 10^8\\text{{ m/s}}$). Bước sóng của sóng vô tuyến này xấp xỉ"
            _set_p1_options(q, [f"${_fmt_vn(lam, 2)}\\text{{ m}}$.", f"${_fmt_vn(lam / 10, 2)}\\text{{ m}}$.", f"${_fmt_vn(lam * 2, 2)}\\text{{ m}}$.", f"${_fmt_vn(lam * 0.75, 2)}\\text{{ m}}$."], 0, f"$\\lambda = \\frac{{c}}{{f}} \\approx {_fmt_vn(lam, 2)}\\text{{ m}}$.")
            mutated += 1
        elif lbl == "Q35":
            l_m = rng.choice([0.2, 0.25, 0.4, 0.5])
            i_a = rng.choice([4, 6, 8, 10])
            b_t = rng.choice([0.2, 0.4, 0.5])
            f_n = b_t * i_a * l_m
            q["stem"] = f"Một dây dẫn dài ${_fmt_vn(l_m, 2)}\\text{{ m}}$ mang dòng điện ${i_a}\\text{{ A}}$ đặt vuông góc với từ trường đều có cảm ứng từ ${_fmt_vn(b_t, 2)}\\text{{ T}}$. Lực từ tác dụng lên đoạn dây có độ lớn bằng"
            _set_p1_options(q, [f"${_fmt_vn(f_n, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_n * 0.5, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_n * 1.5, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_n * 2, 2)}\\text{{ N}}$."], 0, f"$F = BIl\\sin 90^\\circ = {_fmt_vn(f_n, 2)}\\text{{ N}}$.")
            mutated += 1
        elif lbl == "Q37":
            l_m = rng.choice([0.1, 0.2, 0.5])
            i_a = rng.choice([2, 4, 5])
            b_t = rng.choice([0.3, 0.5, 0.8])
            f_n = b_t * i_a * l_m
            q["stem"] = f"Một dây dẫn dài ${_fmt_vn(l_m, 1)}\\text{{ m}}$ mang dòng điện ${i_a}\\text{{ A}}$ chịu lực từ ${_fmt_vn(f_n, 2)}\\text{{ N}}$ khi đặt vuông góc với các đường sức từ. Độ lớn cảm ứng từ bằng"
            _set_p1_options(q, [f"${_fmt_vn(b_t * 0.4, 2)}\\text{{ T}}$.", f"${_fmt_vn(b_t, 2)}\\text{{ T}}$.", f"${_fmt_vn(b_t * 2, 2)}\\text{{ T}}$.", f"${_fmt_vn(b_t * 4, 2)}\\text{{ T}}$."], 1, f"$B = \\frac{{F}}{{Il}} = {_fmt_vn(b_t, 2)}\\text{{ T}}$.")
            mutated += 1
        elif lbl == "Q58":
            u0 = rng.choice([110, 220, 310])
            urms = u0 / 2
            q["stem"] = f"Hiệu điện thế xoay chiều qua một mạch có biểu thức $u = {u0}\\cos(100\\pi t)\\text{{ (V)}}$. Hiệu điện thế hiệu dụng bằng"
            _set_p1_options(q, [f"${urms:g}\\sqrt{{2}}\\text{{ V}}$.", f"${urms / 10:g}\\sqrt{{2}}\\text{{ V}}$.", f"${urms:g}\\text{{ V}}$.", f"${u0}\\sqrt{{2}}\\text{{ V}}$."], 0, f"$U = \\frac{{{u0}}}{{\\sqrt{{2}}}} = {urms:g}\\sqrt{{2}}\\text{{ V}}$.")
            mutated += 1
        elif lbl == "Q65":
            f_hz = rng.choice([50, 60, 100])
            omega_pi = 2 * f_hz
            q["stem"] = f"Một dòng điện xoay chiều có cường độ $i = 2\\sqrt{{2}}\\cos\\left({omega_pi}\\pi t + \\frac{{\\pi}}{{3}}\\right)\\text{{ (A)}}$. Tần số của dòng điện là"
            _set_p1_options(q, ["$2\\text{ Hz}$.", "$40\\text{ Hz}$.", f"${f_hz}\\text{{ Hz}}$.", "$2\\sqrt{2}\\text{ Hz}$."], 2, f"$f = \\frac{{\\omega}}{{2\\pi}} = \\frac{{{omega_pi}\\pi}}{{2\\pi}} = {f_hz}\\text{{ Hz}}$.")
            mutated += 1

    for q in exam.get("part3", []):
        lbl = q.get("orig_label", "")
        if lbl == "Q158":
            l_cm = rng.choice([3.8, 4.0, 5.0])
            m_g = rng.choice([10, 15, 20])
            b_t = rng.choice([0.4, 0.5, 0.6])
            alpha = rng.choice([15, 20, 25, 30])
            i_val = (m_g * 1e-3 * 9.8 * math.tan(math.radians(alpha))) / (b_t * l_cm * 1e-2)
            ans_str = _fmt_ans(i_val, 1)
            q["stem"] = (
                f"Treo một đoạn dây dẫn thẳng có chiều dài $L = {_fmt_vn(l_cm, 1)}\\text{{ cm}}$, khối lượng $m = {m_g}\\text{{ g}}$ bằng hai dây mảnh, nhẹ sao cho dây dẫn nằm ngang. "
                f"Biết cảm ứng từ của từ trường có phương thẳng đứng, có độ lớn $B = {_fmt_vn(b_t, 2)}\\text{{ T}}$ và dòng điện không đổi chạy qua dây dẫn có cường độ $I$. "
                f"Lấy $g = 9{{,}}8\\text{{ m/s}}^2$. Khi cân bằng, góc lệch của dây treo so với phương thẳng đứng bằng ${alpha}^\\circ$. "
                f"Cường độ dòng điện chạy qua dây dẫn bằng bao nhiêu ampe? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$I = \\frac{{mg\\tan {alpha}^\\circ}}{{BL}} \\approx {ans_str}\\text{{ A}}$."
            mutated += 1
        elif lbl == "Q159":
            m_g = rng.choice([150, 200, 250, 300])
            b_t = rng.choice([0.4, 0.5, 0.8])
            i_a = rng.choice([8, 10, 12])
            l_m = (m_g * 1e-3 * 10.0) / (b_t * i_a)
            ans_str = _fmt_ans(l_m, 1)
            q["stem"] = (
                f"Treo đoạn dây dẫn $AB$ có chiều dài $L$, khối lượng của dây là $m = {m_g}\\text{{ g}}$ bằng hai dây mảnh, nhẹ sao cho dây nằm ngang, "
                f"biết các đường sức từ vuông góc với mặt phẳng chứa hai dây và có độ lớn ${_fmt_vn(b_t, 1)}\\text{{ T}}$ như hình bên. "
                f"Lấy $g = 10\\text{{ m/s}}^2$. Biết cường độ dòng điện qua dây có độ lớn là ${i_a}\\text{{ A}}$. "
                f"Để lực căng dây bằng $0$ thì chiều dài dây bao nhiêu mét? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$BIl = mg \\Rightarrow L = \\frac{{mg}}{{BI}} \\approx {ans_str}\\text{{ m}}$."
            mutated += 1
        elif lbl == "Q160":
            i_a = rng.choice([12, 16, 20, 25])
            f_mn = rng.choice([0.48, 0.6, 0.8, 0.9])
            b_ut = (f_mn * 1e-3 / i_a) * 1e6
            ans_str = _fmt_ans(b_ut, 1)
            q["stem"] = (
                f"Một dây dẫn thẳng nằm ngang có dòng điện ${i_a}\\text{{ A}}$ chạy qua theo hướng từ Tây sang Đông. "
                f"Tại vị trí này, cảm ứng từ $\\vec{{B}}$ của từ trường Trái Đất có phương nằm ngang và hướng về phía Bắc. "
                f"Lực từ tác dụng lên $1\\text{{ m}}$ chiều dài của đoạn dây $F = {_fmt_vn(f_mn, 2)}\\text{{ mN}}$. "
                f"Độ lớn của $\\vec{{B}}$ bằng bao nhiêu $\\mu\\text{{T}}$? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$B = \\frac{{F}}{{I\\cdot 1}} \\approx {ans_str}\\,\\mu\\text{{T}}$."
            mutated += 1
        elif lbl == "Q161":
            n_turns = rng.choice([500, 800, 1000, 1200])
            s_cm2 = rng.choice([25, 40, 50])
            e_v = rng.choice([0.15, 0.2, 0.3, 0.4])
            db_dt = e_v / (n_turns * s_cm2 * 1e-4)
            ans_str = _fmt_ans(db_dt, 2)
            q["stem"] = (
                f"Một khung dây gồm ${n_turns}$ vòng, diện tích ${s_cm2}\\text{{ cm}}^2$ được đặt trong một từ trường đều có vector cảm ứng từ vuông góc với mặt phẳng khung dây. "
                f"Cho cảm ứng từ tăng đều theo thời gian thì suất điện động cảm ứng xuất hiện trong khung dây có độ lớn là ${_fmt_vn(e_v, 2)}\\text{{ V}}$. "
                f"Tốc độ biến thiên cảm ứng từ theo thời gian bằng bao nhiêu $\\text{{T/s}}$? *(Làm tròn kết quả đến chữ số hàng phần trăm)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$\\frac{{\\Delta B}}{{\\Delta t}} = \\frac{{e}}{{NS}} \\approx {ans_str}\\text{{ T/s}}$."
            mutated += 1
        elif lbl == "Q162":
            l_cm = rng.choice([12, 15, 20, 25])
            b_t = rng.choice([0.4, 0.5, 0.6, 0.8])
            v_ms = rng.choice([2, 3, 4, 5])
            e_mv = b_t * (l_cm * 1e-2) * v_ms * 1000.0
            ans_str = _fmt_ans(e_mv, 0)
            q["stem"] = (
                f"Cho thanh dẫn điện $\\text{{MN}} = {l_cm}\\text{{ cm}}$ đặt nằm ngang trên hai thanh ray dẫn điện như hình. "
                f"Hai thanh ray đủ dài được đặt trong từ trường đều đủ rộng có độ lớn $B = {_fmt_vn(b_t, 1)}\\text{{ T}}$ hướng vuông góc với mặt phẳng chứa hai thanh ray. "
                f"Thanh MN chuyển động thẳng đều về phía trái với vận tốc không đổi ${v_ms}\\text{{ m/s}}$. "
                f"Độ lớn suất điện động cảm ứng hai đầu thanh MN bằng bao nhiêu $\\text{{mV}}$? *(Làm tròn kết quả đến chữ số hàng đơn vị)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$e = BLv = {ans_str}\\text{{ mV}}$."
            mutated += 1
        elif lbl == "Q163":
            l_m = rng.choice([40, 50, 60])
            v_kmh = rng.choice([540, 720, 900])
            b_coeff = rng.choice([4, 5, 6])
            u_v = (b_coeff * 1e-5) * l_m * (v_kmh / 3.6)
            ans_str = _fmt_ans(u_v, 1)
            q["stem"] = (
                f"Máy bay có sải cánh dài $L = {l_m}\\text{{ m}}$ bay theo phương ngang với vận tốc $v = {v_kmh}\\text{{ km/h}}$. "
                f"Biết thành phần thẳng đứng của cảm ứng từ Trái Đất có độ lớn $B = {b_coeff} \\cdot 10^{{-5}}\\text{{ T}}$. "
                f"Hiệu điện thế xuất hiện ở hai đầu cánh bằng bao nhiêu Volt? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$U = BLv \\approx {ans_str}\\text{{ V}}$."
            mutated += 1
        elif lbl == "Q164":
            s_cm2 = rng.choice([40, 50, 60])
            n_turns = rng.choice([200, 250, 300])
            rpm = rng.choice([2400, 3000, 3600])
            b_t = rng.choice([0.02, 0.03, 0.04])
            r_ohm = rng.choice([8, 10, 12])
            omega = 2.0 * math.pi * (rpm / 60.0)
            i0 = (n_turns * b_t * (s_cm2 * 1e-4) * omega) / r_ohm
            ans_str = _fmt_ans(i0, 1)
            q["stem"] = (
                f"Một khung dây dẫn có diện tích ${s_cm2}\\text{{ cm}}^2$ gồm ${n_turns}$ vòng dây quay đều với tốc độ ${rpm}$ vòng/phút trong một từ trường đều có vector cảm ứng từ vuông góc với trục quay và có độ lớn $B = {_fmt_vn(b_t, 2)}\\text{{ T}}$. "
                f"Biết khung dây có điện trở là ${r_ohm}\\,\\Omega$. Dòng điện cực đại trong khung dây bằng bao nhiêu ampe? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$I_0 = \\frac{{NBS\\omega}}{{R}} \\approx {ans_str}\\text{{ A}}$."
            mutated += 1
        elif lbl == "Q165":
            i0 = rng.choice([4, 6, 8, 10])
            b_coeff = rng.choice([2, 3, 4])
            alpha = rng.choice([30, 45, 60])
            # at t = 7/600 s, cos(100*pi*t) = cos(7*pi/6) = -sqrt(3)/2
            i_inst = abs(i0 * math.cos(7 * math.pi / 6))
            f_mn = i_inst * (b_coeff * 1e-5) * 1.0 * math.sin(math.radians(alpha)) * 1000.0
            ans_str = _fmt_ans(f_mn, 2)
            q["stem"] = (
                f"Một dây dẫn thẳng nằm ngang mang dòng điện xoay chiều có cường độ $i = {i0}\\cos(100\\pi t)\\text{{ (A)}}$. "
                f"Tại khu vực dây dẫn đi qua, thành phần nằm ngang của cảm ứng từ Trái Đất có độ lớn ${b_coeff} \\cdot 10^{{-5}}\\text{{ T}}$ tạo với dây một góc ${alpha}^\\circ$. "
                f"Tại thời điểm $t = \\frac{{7}}{{600}}\\text{{ (s)}}$, lực từ do thành phần nằm ngang này tác dụng lên mỗi mét dây dẫn có độ lớn là bao nhiêu $\\text{{mN}}$? *(Làm tròn kết quả đến chữ số hàng phần trăm)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$F = |i(t)|B\\sin {alpha}^\\circ \\approx {ans_str}\\text{{ mN}}$."
            mutated += 1
        elif lbl == "Q166":
            n_turns = rng.choice([8, 10, 12])
            s_cm2 = rng.choice([30, 40, 50])
            dt_ms = rng.choice([0.2, 0.25, 0.4])
            b_mt = rng.choice([12, 15, 20])
            r_ohm = rng.choice([100, 120, 150])
            i_ma = ((n_turns * (s_cm2 * 1e-4) * (b_mt * 1e-3)) / (dt_ms * 1e-3) / r_ohm) * 1000.0
            ans_str = _fmt_ans(i_ma, 0)
            q["stem"] = (
                f"Cuộn dây anten phẳng trong thẻ thanh toán NFC có ${n_turns}$ vòng dây với diện tích mỗi vòng $S = {s_cm2}\\text{{ cm}}^2$. "
                f"Từ trường vuông góc mặt thẻ tăng đều từ $0$ đến ${b_mt}\\text{{ mT}}$ trong khoảng thời gian $\\Delta t = {_fmt_vn(dt_ms, 2)}\\text{{ ms}}$. "
                f"Tổng điện trở mạch là $R = {r_ohm}\\,\\Omega$. Cường độ dòng điện cảm ứng xuất hiện trong mạch bằng bao nhiêu $\\text{{mA}}$? *(Làm tròn kết quả đến chữ số hàng đơn vị)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$I = \\frac{{NS\\Delta B}}{{R\\Delta t}} \\approx {ans_str}\\text{{ mA}}$."
            mutated += 1
        elif lbl == "Q167":
            u1 = rng.choice([110, 220, 240])
            u2_min = rng.choice([3, 4, 5, 6])
            ratio = u1 / u2_min
            ans_str = _fmt_ans(ratio, 1)
            q["stem"] = (
                f"Máy biến áp lí tưởng có cuộn sơ cấp gồm $N_1$ vòng đặt vào điện áp xoay chiều hiệu dụng $U_1 = {u1}\\text{{ V}}$ không đổi, "
                f"cuộn thứ cấp có $N_2$ vòng thay đổi được nhờ núm vặn để lấy ra các điện áp hiệu dụng ${u2_min}\\text{{ V}}$, ${2 * u2_min}\\text{{ V}}$, ${3 * u2_min}\\text{{ V}}$ và ${4 * u2_min}\\text{{ V}}$. "
                f"Tỉ số $\\frac{{N_1}}{{N_2}}$ lớn nhất bằng bao nhiêu? *(Làm tròn kết quả đến chữ số hàng phần mười)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$\\left(\\frac{{N_1}}{{N_2}}\\right)_{{\\max}} = \\frac{{{u1}}}{{{u2_min}}} \\approx {ans_str}$."
            mutated += 1

    return mutated


def _has_digit(text: str) -> bool:
    return any(ch.isdigit() for ch in text)


def _mutate_t12_general(exam: dict[str, Any], rng: random.Random) -> int:
    mutated = 0
    used: set[str] = set()

    for q in exam.get("part1", []):
        if q.get("images") or not _has_digit(q.get("stem", "")):
            continue
        topic = str(q.get("topic", "C1.1"))
        if topic == "C1.1":
            if "p1_c11_cubic" not in used:
                used.add("p1_c11_cubic")
                a = rng.choice([-2, -1, 0, 1])
                b = a + rng.choice([2, 4])
                c = rng.choice([1, 2, 3, 5])
                s_sum = a + b
                prod = a * b
                b_term = "" if s_sum == 0 else (f"- {s_sum // 2 * 3}x^2 " if s_sum > 0 else f"+ {abs(s_sum) // 2 * 3}x^2 ")
                c_term = "" if prod == 0 else (f"+ {3 * prod}x " if prod > 0 else f"- {3 * abs(prod)}x ")
                q["stem"] = f"Cho hàm số $y = x^3 {b_term}{c_term}+ {c}$. Điểm cực tiểu của hàm số đã cho là"
                _set_p1_options(
                    q,
                    [f"$x = {a}$.", f"$x = {b}$.", f"$x = {a - 1}$.", f"$x = {b + 1}$."],
                    1,
                    f"$y' = 3(x - {a})(x - {b}) = 0$, đổi dấu từ âm sang dương qua $x = {b}$.",
                )
                mutated += 1
            elif "p1_c11_quartic" not in used:
                used.add("p1_c11_quartic")
                k = rng.choice([2, 3, 4, 5])
                c = rng.choice([1, 2, 4, 6])
                q["stem"] = f"Giá trị cực tiểu của hàm số $y = x^4 - {2 * k}x^2 + {c}$ bằng"
                val = c - k * k
                _set_p1_options(
                    q,
                    [f"${val}$.", f"${c}$.", f"${c + k}$.", f"${val - 2}$."],
                    0,
                    f"$y' = 4x(x^2 - {k}) = 0 \\Rightarrow y_{{\\text{{CT}}}} = y(\\sqrt{{{k}}}) = {val}$.",
                )
                mutated += 1
        elif topic == "C1.2" and "p1_c12_min" not in used:
            used.add("p1_c12_min")
            c = rng.choice([2, 3, 5, 7, 8])
            q["stem"] = f"Giá trị nhỏ nhất của hàm số $y = x^4 - 2x^2 + {c}$ trên đoạn $[0; 2]$ bằng"
            _set_p1_options(
                q,
                [f"${c}$.", f"${c - 1}$.", f"${8 + c}$.", f"${c - 3}$."],
                1,
                f"$y' = 4x^3 - 4x = 0 \\Rightarrow x = 1 \\in [0;2]$, $\\min = y(1) = {c - 1}$.",
            )
            mutated += 1
        elif topic == "C1.3" and "p1_c13_asym" not in used:
            used.add("p1_c13_asym")
            a = rng.choice([2, 3, 4, 5])
            b = rng.choice([1, 2])
            d = rng.choice([1, 2, 3])
            h = _fmt_vn(a / b, 2)
            v = _fmt_vn(-d / b, 2)
            q["stem"] = f"Tiệm cận ngang của đồ thị hàm số $y = \\dfrac{{{a}x - 1}}{{{b}x + {d}}}$ là đường thẳng"
            _set_p1_options(
                q,
                [f"$y = {h}$.", f"$x = {v}$.", f"$y = {a}$.", f"$x = {h}$."],
                0,
                f"$\\lim_{{x\\to\\pm\\infty}} y = \\dfrac{{{a}}}{{{b}}} = {h}$.",
            )
            mutated += 1
        elif topic == "C1.4" and "p1_c14_sym" not in used:
            used.add("p1_c14_sym")
            a = rng.choice([2, 3, 4])
            d = rng.choice([1, 2, 3, 5])
            q["stem"] = f"Tâm đối xứng của đồ thị hàm số $y = \\dfrac{{{a}x + 1}}{{x - {d}}}$ có tọa độ là"
            _set_p1_options(
                q,
                [f"$({d}; {a})$.", f"$({a}; {d})$.", f"$(-{d}; {a})$.", f"$({d}; -{a})$."],
                0,
                f"Giao điểm hai tiệm cận $x = {d}$ và $y = {a}$ là $I({d}; {a})$.",
            )
            mutated += 1
        elif topic == "C2.1" and "p1_c21_cube" not in used:
            used.add("p1_c21_cube")
            edge = rng.choice([2, 3, 4, 5, 6])
            e2 = edge * edge
            q["stem"] = f"Cho hình lập phương $ABCD.A'B'C'D'$ có cạnh bằng ${edge}$. Tích vô hướng $\\overrightarrow{{AB'}} \\cdot \\overrightarrow{{AD'}}$ bằng"
            _set_p1_options(
                q,
                [f"${e2}$.", f"${2 * e2}$.", f"${e2}\\sqrt{{2}}$.", "$0$."],
                0,
                f"$\\triangle AB'D'$ đều cạnh ${edge}\\sqrt{{2}}$ nên tích vô hướng bằng $({edge}\\sqrt{{2}})^2\\cos 60^\\circ = {e2}$.",
            )
            mutated += 1
        elif topic == "C2.2" and "p1_c22_proj" not in used:
            used.add("p1_c22_proj")
            x0, y0, z0 = rng.choice([-3, -2, 2, 4]), rng.choice([-4, -1, 3, 5]), rng.choice([-2, 1, 3, 4])
            q["stem"] = f"Trong không gian $Oxyz$, hình chiếu vuông góc của điểm $M({x0}; {y0}; {z0})$ lên mặt phẳng $(Oxy)$ là điểm"
            _set_p1_options(
                q,
                [f"$({x0}; {y0}; 0)$.", f"$(0; 0; {z0})$.", f"$({x0}; 0; {z0})$.", f"$(0; {y0}; {z0})$."],
                0,
                f"Chiếu lên $(Oxy)$ giữ nguyên $x, y$ và cho $z = 0$: $({x0}; {y0}; 0)$.",
            )
            mutated += 1
        elif topic == "C2.3" and "p1_c23_dot" not in used:
            used.add("p1_c23_dot")
            u = [rng.choice([-2, 1, 2, 3]), rng.choice([-3, -1, 2, 4]), rng.choice([-1, 2, 3])]
            v = [rng.choice([1, 2, -3]), rng.choice([-2, 1, 3]), rng.choice([2, -1, 4])]
            dot = u[0] * v[0] + u[1] * v[1] + u[2] * v[2]
            q["stem"] = f"Trong không gian $Oxyz$, cho $\\vec{{u}} = ({u[0]}; {u[1]}; {u[2]})$ và $\\vec{{v}} = ({v[0]}; {v[1]}; {v[2]})$. Tích vô hướng $\\vec{{u}} \\cdot \\vec{{v}}$ bằng"
            _set_p1_options(
                q,
                [f"${dot}$.", f"${dot + 2}$.", f"${dot - 2}$.", f"${-dot if dot != 0 else 4}$."],
                0,
                f"$\\vec{{u}} \\cdot \\vec{{v}} = {u[0]}\\cdot({v[0]}) + {u[1]}\\cdot({v[1]}) + {u[2]}\\cdot({v[2]}) = {dot}$.",
            )
            mutated += 1
        elif topic in {"C3.1", "C3.2"} and "p1_c3_stat" not in used:
            used.add("p1_c3_stat")
            sd = rng.choice([1.5, 2.5, 3.5])
            var = sd * sd
            q["stem"] = f"Một mẫu số liệu ghép nhóm có độ lệch chuẩn bằng ${ _fmt_vn(sd, 1) }$. Phương sai của mẫu số liệu đó bằng"
            _set_p1_options(
                q,
                [f"${_fmt_vn(var, 2)}$.", f"${_fmt_vn(sd * 2, 2)}$.", f"${_fmt_vn(math.sqrt(sd), 2)}$.", f"${_fmt_vn(var + 1, 2)}$."],
                0,
                f"$s^2 = ({_fmt_vn(sd, 1)})^2 = {_fmt_vn(var, 2)}$.",
            )
            mutated += 1

    for q in exam.get("part2", []):
        if q.get("images"):
            continue
        topic = str(q.get("topic", "C1.4"))
        if topic.startswith("C1") and "p2_c1" not in used:
            used.add("p2_c1")
            a = rng.choice([1, 2])
            c = rng.choice([1, 2, 3, 4])
            # y = x^3 - 3ax^2 + c
            k_txt = "" if a == 1 else str(a)
            y_ext = c - 4 * (a ** 3)
            q["stem"] = f"Cho hàm số $y = x^3 - {3 * a}x^2 + {c}$ có đồ thị $(C)$."
            q["subitems"] = [
                {"label": "a", "text": f"Đạo hàm của hàm số là $y' = 3x^2 - {6 * a}x$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "b", "text": f"Hàm số nghịch biến trên khoảng $(0; {2 * a})$.", "answer": "Đ", "topic": topic, "level": "TH"},
                {"label": "c", "text": f"Giá trị cực tiểu của hàm số bằng ${y_ext + 2}$.", "answer": "S", "topic": topic, "level": "TH"},
                {"label": "d", "text": f"Giá trị lớn nhất của hàm số trên đoạn $[0; {2 * a + 1}]$ bằng ${c + (2 * a + 1)**3 - 3 * a * (2 * a + 1)**2}$.", "answer": "Đ", "topic": topic, "level": "VD"},
            ]
            q["explanation"] = f"Cực đại $(0; {c})$, cực tiểu $({2 * a}; {y_ext})$."
            mutated += 1
        elif topic.startswith("C2") and "p2_c2" not in used:
            used.add("p2_c2")
            x1, y1, z1 = rng.choice([1, 2]), rng.choice([-1, 1, 2]), rng.choice([0, 1, 2])
            x2, y2, z2 = x1 + rng.choice([2, 3]), y1 + rng.choice([1, 2]), z1 + rng.choice([1, 2])
            x3, y3, z3 = x1 + 1, y1 - 2, z1 + 3
            vx, vy, vz = x2 - x1, y2 - y1, z2 - z1
            ab2 = vx * vx + vy * vy + vz * vz
            gx, gy, gz = x1 + x2 + x3, y1 + y2 + y3, z1 + z2 + z3
            q["stem"] = f"Trong không gian $Oxyz$, cho ba điểm $A({x1}; {y1}; {z1})$, $B({x2}; {y2}; {z2})$ và $C({x3}; {y3}; {z3})$."
            q["subitems"] = [
                {"label": "a", "text": f"Tọa độ vectơ $\\overrightarrow{{AB}} = ({vx}; {vy}; {vz})$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "b", "text": f"Độ dài đoạn thẳng $AB = \\sqrt{{{ab2}}}$.", "answer": "Đ", "topic": topic, "level": "TH"},
                {"label": "c", "text": f"Trung điểm $M$ của $AB$ có tọa độ $({(x1+x2)/2:g}; {(y1+y2)/2:g}; {(z1+z2)/2 + 1:g})$.", "answer": "S", "topic": topic, "level": "TH"},
                {"label": "d", "text": f"Trọng tâm $G$ của $\\triangle ABC$ thỏa mãn $3\\overrightarrow{{OG}} = ({gx}; {gy}; {gz})$.", "answer": "Đ", "topic": topic, "level": "VD"},
            ]
            q["explanation"] = f"$\\overrightarrow{{AB}} = ({vx}; {vy}; {vz})$, $AB^2 = {ab2}$."
            mutated += 1
        elif topic.startswith("C3") and "p2_c3" not in used:
            used.add("p2_c3")
            freqs = rng.choice([[4, 8, 12, 10, 6], [5, 7, 14, 8, 6], [6, 8, 10, 10, 6]])
            n_tot = sum(freqs)
            mids = [15, 25, 35, 45, 55]
            mean = sum(f * m for f, m in zip(freqs, mids)) / n_tot
            q["stem"] = (
                f"Thống kê điểm kiểm tra của ${n_tot}$ học sinh:\n\n"
                f"| Khoảng | $[10; 20)$ | $[20; 30)$ | $[30; 40)$ | $[40; 50)$ | $[50; 60)$ |\n"
                f"| :--- | :---: | :---: | :---: | :---: | :---: |\n"
                f"| **Số HS** | ${freqs[0]}$ | ${freqs[1]}$ | ${freqs[2]}$ | ${freqs[3]}$ | ${freqs[4]}$ |"
            )
            q["subitems"] = [
                {"label": "a", "text": f"Cỡ mẫu của bảng số liệu là $n = {n_tot}$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "b", "text": "Khoảng biến thiên của mẫu số liệu ghép nhóm là $R = 50$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "c", "text": f"Nhóm chứa mốt là $[10; 20)$.", "answer": "S", "topic": topic, "level": "TH"},
                {"label": "d", "text": f"Số trung bình của mẫu số liệu bằng ${_fmt_vn(mean, 2)}$.", "answer": "Đ", "topic": topic, "level": "VD"},
            ]
            q["explanation"] = f"$n = {n_tot}$, $R = 60 - 10 = 50$, $\\bar{{x}} = {_fmt_vn(mean, 2)}$."
            mutated += 1

    for q in exam.get("part3", []):
        if q.get("images"):
            continue
        topic = str(q.get("topic", "C1.3"))
        if topic == "C1.3" and "p3_c13" not in used:
            used.add("p3_c13")
            c = rng.choice([2, 3, 4, 5])
            a = rng.choice([1, 2, 3])
            ans_str = _fmt_ans(a + c, 1)
            q["stem"] = f"Đường tiệm cận xiên của đồ thị hàm số $y = \\dfrac{{x^2 + {a}x + 5}}{{x - {c}}}$ có dạng $y = x + b$. Giá trị của $b$ bằng bao nhiêu?"
            q["answer"] = ans_str
            q["explanation"] = f"Chia đa thức: $y = x + {a + c} + \\frac{{R}}{{x - {c}}}$ nên $b = {ans_str}$."
            mutated += 1
        elif topic == "C1.4" and "p3_c14" not in used:
            used.add("p3_c14")
            a = rng.choice([1, 2])
            x_opt = rng.choice([120, 150, 180, 220, 250])
            b = 2 * a * x_opt
            c = rng.choice([400, 500, 800])
            ans_str = str(x_opt)
            q["stem"] = f"Một xưởng sản xuất nhận thấy lợi nhuận khi sản xuất $x$ sản phẩm là $L(x) = -{a}x^2 + {b}x - {c}$ (nghìn đồng). Cần sản xuất bao nhiêu sản phẩm để lợi nhuận đạt tối đa?"
            q["answer"] = ans_str
            q["explanation"] = f"$L'(x) = -{2 * a}x + {b} = 0 \\Rightarrow x = {ans_str}$."
            mutated += 1
        elif topic == "C2.2" and "p3_c22" not in used:
            used.add("p3_c22")
            x, y, z = rng.choice([(3, 4, 12), (2, 3, 6), (1, 4, 8), (4, 4, 7)])
            dist = int(round(math.sqrt(x * x + y * y + z * z)))
            ans_str = str(dist)
            q["stem"] = f"Trong không gian $Oxyz$ (đơn vị mét), một thiết bị bay đang ở vị trí $M({x}; {y}; {z})$. Khoảng cách từ thiết bị đến gốc tọa độ $O$ bằng bao nhiêu mét?"
            q["answer"] = ans_str
            q["explanation"] = f"$OM = \\sqrt{{{x}^2 + {y}^2 + {z}^2}} = {ans_str}\\text{{ m}}$."
            mutated += 1
        elif topic == "C2.3" and "p3_c23" not in used:
            used.add("p3_c23")
            ax, ay, az = rng.randint(-2, 3), rng.randint(-2, 3), rng.randint(1, 4)
            bx, by, bz = ax + rng.choice([2, 4]), ay + rng.choice([2, 4]), az + rng.choice([-2, 2])
            mx, my, mz = (ax + bx) // 2, (ay + by) // 2, (az + bz) // 2
            val = mx + my + mz
            ans_str = str(val)
            q["stem"] = f"Trong không gian $Oxyz$, cho hai điểm $A({ax}; {ay}; {az})$ và $B({bx}; {by}; {bz})$. Gọi $I(a; b; c)$ là trung điểm của đoạn thẳng $AB$. Tính giá trị biểu thức $T = a + b + c$."
            q["answer"] = ans_str
            q["explanation"] = f"$I({mx}; {my}; {mz}) \\Rightarrow T = {ans_str}$."
            mutated += 1
        elif topic in {"C3.1", "C3.2"} and "p3_c3" not in used:
            used.add("p3_c3")
            freqs = rng.choice([[5, 9, 14, 8, 4], [4, 10, 14, 8, 4], [6, 8, 12, 10, 4]])
            mids = [1.25, 1.75, 2.25, 2.75, 3.25]
            n_tot = sum(freqs)
            mean = sum(f * x for f, x in zip(freqs, mids)) / n_tot
            var = sum(f * (x - mean) ** 2 for f, x in zip(freqs, mids)) / n_tot
            sd = math.sqrt(var)
            ans_str = _fmt_ans(sd, 2)
            q["stem"] = (
                f"Bảng sau thống kê chiều cao (đơn vị: mét) của ${n_tot}$ cây xanh trong một khu vực:\n\n"
                f"| Chiều cao (m) | $[1{{,}}0; 1{{,}}5)$ | $[1{{,}}5; 2{{,}}0)$ | $[2{{,}}0; 2{{,}}5)$ | $[2{{,}}5; 3{{,}}0)$ | $[3{{,}}0; 3{{,}}5)$ |\n"
                f"| :--- | :---: | :---: | :---: | :---: | :---: |\n"
                f"| **Số cây** | ${freqs[0]}$ | ${freqs[1]}$ | ${freqs[2]}$ | ${freqs[3]}$ | ${freqs[4]}$ |\n\n"
                f"Tính độ lệch chuẩn của mẫu số liệu ghép nhóm trên *(kết quả làm tròn đến hàng phần trăm)*."
            )
            q["answer"] = ans_str
            q["explanation"] = f"$\\bar{{x}} = {mean:.3f}$, $s = \\sqrt{{{var:.5f}}} \\approx {ans_str}$."
            mutated += 1

    return mutated


def _mutate_vl12_general(exam: dict[str, Any], rng: random.Random) -> int:
    mutated = 0
    used: set[str] = set()

    for q in exam.get("part1", []):
        if q.get("images") or not _has_digit(q.get("stem", "")):
            continue
        topic = str(q.get("topic", "C3.2"))
        if topic == "C3.2" and "p1_c32_force" not in used:
            used.add("p1_c32_force")
            b_val = rng.choice([0.2, 0.4, 0.5, 0.8])
            i_val = rng.choice([4, 5, 6, 10])
            l_cm = rng.choice([20, 25, 50])
            f_val = b_val * i_val * (l_cm / 100.0)
            q["stem"] = f"Một đoạn dây dẫn thẳng dài ${l_cm}\\text{{ cm}}$ mang dòng điện $I = {i_val}\\text{{ A}}$ đặt vuông góc với đường sức từ của một từ trường đều có cảm ứng từ $B = {_fmt_vn(b_val, 1)}\\text{{ T}}$. Lực từ tác dụng lên đoạn dây có độ lớn bằng"
            _set_p1_options(
                q,
                [f"${_fmt_vn(f_val, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_val * 2, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_val / 2, 2)}\\text{{ N}}$.", f"${_fmt_vn(f_val * 10, 2)}\\text{{ N}}$."],
                0,
                f"$F = BIl\\sin 90^\\circ = {_fmt_vn(b_val, 1)} \\cdot {i_val} \\cdot {l_cm / 100:g} = {_fmt_vn(f_val, 2)}\\text{{ N}}$.",
            )
            mutated += 1
        elif topic == "C3.3" and "p1_c33_flux" not in used:
            used.add("p1_c33_flux")
            n_turns = rng.choice([100, 200, 400, 500])
            s_cm2 = rng.choice([20, 25, 40, 50])
            b_val = rng.choice([0.1, 0.2, 0.4])
            phi_mwb = n_turns * b_val * (s_cm2 * 1e-4) * 1000.0
            q["stem"] = f"Một khung dây phẳng gồm ${n_turns}$ vòng, diện tích mỗi vòng $S = {s_cm2}\\text{{ cm}}^2$ đặt vuông góc với vectơ cảm ứng từ của từ trường đều có $B = {_fmt_vn(b_val, 1)}\\text{{ T}}$. Từ thông qua khung dây là"
            _set_p1_options(
                q,
                [f"${_fmt_vn(phi_mwb, 0)}\\text{{ mWb}}$.", f"${_fmt_vn(phi_mwb / 2, 1)}\\text{{ mWb}}$.", f"${_fmt_vn(phi_mwb * 2, 0)}\\text{{ mWb}}$.", f"${_fmt_vn(phi_mwb * 10, 0)}\\text{{ mWb}}$."],
                0,
                f"$\\Phi = NBS = {n_turns} \\cdot {_fmt_vn(b_val, 1)} \\cdot {s_cm2}\\cdot 10^{{-4}} = {_fmt_vn(phi_mwb, 0)}\\text{{ mWb}}$.",
            )
            mutated += 1
        elif topic == "C3.4" and "p1_c34_ac" not in used:
            used.add("p1_c34_ac")
            i0 = rng.choice([2, 4, 6, 8])
            freq = rng.choice([50, 60, 100])
            q["stem"] = f"Dòng điện xoay chiều có biểu thức $i = {i0}\\sqrt{{2}}\\cos({2 * freq}\\pi t)\\text{{ (A)}}$. Giá trị hiệu dụng của cường độ dòng điện này là"
            _set_p1_options(
                q,
                [f"${i0}\\text{{ A}}$.", f"${i0}\\sqrt{{2}}\\text{{ A}}$.", f"${2 * i0}\\text{{ A}}$.", f"${i0 / 2:g}\\text{{ A}}$."],
                0,
                f"$I = \\frac{{I_0}}{{\\sqrt{{2}}}} = {i0}\\text{{ A}}$.",
            )
            mutated += 1
        elif topic == "C3.5" and "p1_c35_em" not in used:
            used.add("p1_c35_em")
            f_mhz = rng.choice([10, 15, 20, 25, 30])
            lam = 300.0 / f_mhz
            q["stem"] = f"Một sóng điện từ có tần số $f = {f_mhz}\\text{{ MHz}}$ truyền trong chân không với tốc độ $c = 3\\cdot 10^8\\text{{ m/s}}$. Bước sóng của sóng điện từ này bằng"
            _set_p1_options(
                q,
                [f"${_fmt_vn(lam, 1)}\\text{{ m}}$.", f"${_fmt_vn(lam * 2, 1)}\\text{{ m}}$.", f"${_fmt_vn(lam / 2, 1)}\\text{{ m}}$.", f"${_fmt_vn(lam * 10, 1)}\\text{{ m}}$."],
                0,
                f"$\\lambda = \\frac{{c}}{{f}} = \\frac{{3\\cdot 10^8}}{{{f_mhz}\\cdot 10^6}} = {_fmt_vn(lam, 1)}\\text{{ m}}$.",
            )
            mutated += 1

    for q in exam.get("part2", []):
        if q.get("images"):
            continue
        topic = str(q.get("topic", "C3.3"))
        if topic == "C3.3" and "p2_c33" not in used:
            used.add("p2_c33")
            n_turns = rng.choice([200, 400, 500])
            s_cm2 = rng.choice([20, 40, 50])
            b2 = rng.choice([0.3, 0.4, 0.6])
            dt = rng.choice([0.1, 0.2])
            r_ohm = rng.choice([2, 4, 5])
            dphi = n_turns * (s_cm2 * 1e-4) * b2
            emf = dphi / dt
            i_cur = emf / r_ohm
            q["stem"] = f"Một khung dây kín gồm $N = {n_turns}$ vòng, diện tích mỗi vòng $S = {s_cm2}\\text{{ cm}}^2$, tổng điện trở $R = {r_ohm}\\,\\Omega$ đặt vuông góc trong từ trường đều. Trong thời gian $\\Delta t = {_fmt_vn(dt, 1)}\\text{{ s}}$, cảm ứng từ tăng đều từ $0$ đến ${_fmt_vn(b2, 1)}\\text{{ T}}$."
            q["subitems"] = [
                {"label": "a", "text": "Từ thông qua khung dây tại thời điểm ban đầu bằng $0$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "b", "text": f"Độ biến thiên từ thông qua khung dây là ${_fmt_vn(dphi, 2)}\\text{{ Wb}}$.", "answer": "Đ", "topic": topic, "level": "TH"},
                {"label": "c", "text": f"Suất điện động cảm ứng xuất hiện trong khung có độ lớn ${_fmt_vn(emf + 1, 2)}\\text{{ V}}$.", "answer": "S", "topic": topic, "level": "TH"},
                {"label": "d", "text": f"Cường độ dòng điện cảm ứng chạy trong khung bằng ${_fmt_vn(i_cur, 2)}\\text{{ A}}$.", "answer": "Đ", "topic": topic, "level": "VD"},
            ]
            q["explanation"] = f"$|\\Delta\\Phi| = {_fmt_vn(dphi, 2)}\\text{{ Wb}}$, $|e_c| = {_fmt_vn(emf, 2)}\\text{{ V}}$, $I = {_fmt_vn(i_cur, 2)}\\text{{ A}}$."
            mutated += 1
        elif topic == "C3.4" and "p2_c34" not in used:
            used.add("p2_c34")
            u1 = rng.choice([220, 240])
            n1 = rng.choice([1000, 1200])
            n2 = rng.choice([200, 250, 300])
            u2 = u1 * n2 / n1
            q["stem"] = f"Một máy biến áp lí tưởng có số vòng cuộn sơ cấp $N_1 = {n1}$ vòng, cuộn thứ cấp $N_2 = {n2}$ vòng. Đặt vào hai đầu cuộn sơ cấp điện áp xoay chiều $U_1 = {u1}\\text{{ V}}$ (tần số $50\\text{{ Hz}}$)."
            q["subitems"] = [
                {"label": "a", "text": "Máy biến áp này là máy hạ áp.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "b", "text": "Tần số dòng điện ở cuộn thứ cấp bằng $50\\text{{ Hz}}$.", "answer": "Đ", "topic": topic, "level": "NB"},
                {"label": "c", "text": f"Điện áp hiệu dụng ở cuộn thứ cấp bằng ${_fmt_vn(u2 * 2, 1)}\\text{{ V}}$.", "answer": "S", "topic": topic, "level": "TH"},
                {"label": "d", "text": f"Tỉ số $\\dfrac{{U_1}}{{U_2}} = {_fmt_vn(n1 / n2, 2)}$.", "answer": "Đ", "topic": topic, "level": "TH"},
            ]
            q["explanation"] = f"$U_2 = U_1 \\frac{{N_2}}{{N_1}} = {_fmt_vn(u2, 1)}\\text{{ V}}$."
            mutated += 1

    for q in exam.get("part3", []):
        if q.get("images"):
            continue
        topic = str(q.get("topic", "C3.2"))
        if topic == "C3.2" and "p3_c32" not in used:
            used.add("p3_c32")
            l_cm = rng.choice([20, 40, 50])
            i_val = rng.choice([4, 6, 8, 10])
            b_val = rng.choice([0.1, 0.15, 0.2, 0.25])
            f_val = b_val * i_val * (l_cm / 100.0)
            ans_str = _fmt_ans(f_val, 2)
            q["stem"] = f"Một đoạn dây dẫn thẳng nằm ngang dài $l = {l_cm}\\text{{ cm}}$ có dòng điện cường độ $I = {i_val}\\text{{ A}}$ đặt vuông góc với từ trường đều $B = {_fmt_vn(b_val, 2)}\\text{{ T}}$. Độ lớn lực từ tác dụng lên dây bằng bao nhiêu niutơn?"
            q["answer"] = ans_str
            q["explanation"] = f"$F = BIl = {_fmt_vn(b_val, 2)} \\cdot {i_val} \\cdot {l_cm / 100:g} = {ans_str}\\text{{ N}}$."
            mutated += 1
        elif topic == "C3.3" and "p3_c33" not in used:
            used.add("p3_c33")
            n_turns = rng.choice([200, 400, 500])
            s_cm2 = rng.choice([20, 40, 50])
            db = rng.choice([0.1, 0.2, 0.3])
            dt = rng.choice([0.1, 0.2])
            emf = n_turns * (s_cm2 * 1e-4) * db / dt
            ans_str = _fmt_ans(emf, 2)
            q["stem"] = f"Một khung dây phẳng gồm $N = {n_turns}$ vòng, diện tích mỗi vòng $S = {s_cm2}\\text{{ cm}}^2$ đặt vuông góc với từ trường đều. Cảm ứng từ biến thiên một lượng $\\Delta B = {_fmt_vn(db, 1)}\\text{{ T}}$ trong thời gian $\\Delta t = {_fmt_vn(dt, 1)}\\text{{ s}}$. Độ lớn suất điện động cảm ứng trong khung bằng bao nhiêu vôn?"
            q["answer"] = ans_str
            q["explanation"] = f"$|e_c| = N S \\frac{{\\Delta B}}{{\\Delta t}} = {ans_str}\\text{{ V}}$."
            mutated += 1
        elif topic == "C3.4" and "p3_c34" not in used:
            used.add("p3_c34")
            p_w = rng.choice([1200, 1600, 2000])
            r_ohm = rng.choice([10, 12, 16])
            i_eff = math.sqrt(p_w / r_ohm)
            ans_str = _fmt_ans(i_eff, 1)
            q["stem"] = f"Một bếp từ hoạt động ổn định với công suất tỏa nhiệt ở đáy nồi là $P = {p_w}\\text{{ W}}$, điện trở hiệu dụng tương đương $R = {r_ohm}\\,\\Omega$. Cường độ dòng điện hiệu dụng chạy qua mạch bằng bao nhiêu ampe *(làm tròn đến hàng phần mười)*?"
            q["answer"] = ans_str
            q["explanation"] = f"$I = \\sqrt{{P/R}} = \\sqrt{{{p_w}/{r_ohm}}} \\approx {ans_str}\\text{{ A}}$."
            mutated += 1
        elif topic == "C3.5" and "p3_c35" not in used:
            used.add("p3_c35")
            f_mhz = rng.choice([10, 12, 15, 20, 25, 30])
            lam = 300.0 / f_mhz
            ans_str = _fmt_ans(lam, 1)
            q["stem"] = f"Một sóng điện từ truyền trong chân không với tốc độ $c = 3\\cdot 10^8\\text{{ m/s}}$ và tần số $f = {f_mhz}\\text{{ MHz}}$. Bước sóng của sóng điện từ đó bằng bao nhiêu mét?"
            q["answer"] = ans_str
            q["explanation"] = f"$\\lambda = \\frac{{c}}{{f}} = {ans_str}\\text{{ m}}$."
            mutated += 1

    return mutated


def mutate_exam_numbers(
    base_exam: dict[str, Any],
    seed: int | None = None,
) -> dict[str, Any]:
    """return a deep copy with structure-preserving randomized data values and exact recomputed answers."""
    rng = random.Random(seed)
    mutated_exam = copy.deepcopy(base_exam)
    exam_id = str(mutated_exam.get("exam_id", ""))
    subject = str(mutated_exam.get("subject", ""))

    if exam_id == "T12_114":
        count = _mutate_t12_114(mutated_exam, rng)
    elif exam_id == "VL12_NBM178":
        count = _mutate_vl12_nbm178(mutated_exam, rng)
    elif subject == "T12":
        count = _mutate_t12_general(mutated_exam, rng)
    elif subject == "VL12":
        count = _mutate_vl12_general(mutated_exam, rng)
    else:
        count = 0

    mutated_exam["is_mutated"] = count > 0
    mutated_exam["mutated_question_count"] = count
    return mutated_exam
