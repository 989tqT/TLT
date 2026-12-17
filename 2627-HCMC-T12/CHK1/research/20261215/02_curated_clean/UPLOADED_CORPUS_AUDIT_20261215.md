# UPLOADED_CORPUS_AUDIT_20261215 — BÁO CÁO RÀ SOÁT, KIỂM ĐỊNH & LỌC 11 TÀI LIỆU NGUỒN MỚI NHẬP

> **Phạm vi kiểm định:** 11 tệp nguồn (`1 DOCX + 10 PDF = 115 trang`) được người dùng nhập ngày `2026-12-15`, lưu trữ nguyên bản tại [`01_raw_cache/official_pdfs/`](../01_raw_cache/official_pdfs/) (cùng file Ma trận gốc TP.HCM tại [`00_ground_truth/source_pdfs/`](../../../00_ground_truth/source_pdfs/)).
> **Bằng chứng kiểm chứng Python:** Toàn bộ bài toán trọng tâm, đáp số công bố và lỗi nghi vấn đã được kiểm chứng độc lập bằng [`scripts/audit_uploaded_corpus.py`](../../../scripts/audit_uploaded_corpus.py) — log JSON tại [`uploaded_corpus_audit.json`](../04_verification_logs/uploaded_corpus_audit.json) (`exit 0`).

---

## 1. Bảng Kiểm kê & Phân loại Khớp Ma trận Sở TP.HCM (`00_MATRIX_SPEC.md`)

| # | Tệp lưu trữ (`01_raw_cache/official_pdfs/`) | Nguồn / Đơn vị | Trang | Cấu trúc đề | Khớp Ma trận TP.HCM | Kết luận Rà soát (`VERDICT`) |
| :-: | :--- | :--- | :-: | :--- | :-: | :--- |
| **1** | `01_HCMC_4De_Mau_101_104_103_102_2627.docx` | Bộ 4 Đề mẫu chuẩn Sở TP.HCM (`Mã 101, 104, 103, 102`) | 18 | `12 TN + 4 Đ/S + 6 TLN` (90') | **100%** | `VERIFIED_MATH_PASS` / **`FIX_LAYOUT_8_DEFECTS`** |
| **2** | `02_NganHang_108_TN_3Chuong_GK1_HK1.pdf` | Ngân hàng 108 câu TN 3 chương (tiêu đề ghi nhầm GK1) | 15 | 108 TN (36×3 chương) | **Một phần** | **`PURGE_8_OUT_OF_SCOPE` + `DEDUP_7_PAIRS`** |
| **3** | `03_DeCuong_KhungTrongTam_HK1_SoGD.pdf` | Đề cương khung trọng tâm HK1 theo hướng dẫn Sở GD&ĐT | 8 | Khung ghi chép (NB 8 / TH 5 / VD 8) | **100%** | `VERIFIED_PDF` (1 lỗi đánh máy tiêu đề cột tr.6) |
| **4** | `04_ChuyenDe_60_Cau_Oxyz_TichVoHuong.pdf` | Chuyên đề 60 câu TN $Oxyz$ & Tích vô hướng (2017–2019) | 6 | 60 TN | **~90%** | **`FIX_Q40_DUP_OPTIONS` + `PURGE_2_OXY_2D`** |
| **5** | `05_ChuyenDe_31_Cau_TiemCan_ThamSo_m.pdf` | Chuyên đề Định $m$ Tiệm cận (21 TN + 10 TL) | 3 | 21 TN + 10 Tự luận | **Phần II cao** | **`SPLIT_SCOPE`** (Phần I quá tải căn thức cũ; Phần II TCX tham số $m$ rất chuẩn GDPT 2018) |
| **6** | `06_THPT_TranPhu_HoanKiem_HN_OnTap_HK1_2627.pdf` | THPT Trần Phú – Hoàn Kiếm, Hà Nội (2026–2027) | 7 | `12 TN + 4 Đ/S + 6 TLN` (90') | **95%** | `VERIFIED_PDF` (2 lỗi đánh máy: tr.1 & bảng Câu 8 `[60;75)`) |
| **7** | `07_THPT_LeHongPhong_MaTran_DeMinhHoa_HK1_2627.pdf` | THPT Lê Hồng Phong *(con dấu đỏ tr.4: **Tỉnh Lâm Đồng**, KHÔNG phải Chuyên LHP TP.HCM!)* | 9 | `12 TN + 4 Đ/S + 6 TLN` (Ma trận 3–6–1đ) | **Khác tỉ trọng** | `VERIFIED_PDF` (Toán học `PASS 100%`; lưu ý khác ma trận TP.HCM `5–2,75–2,25đ`) |
| **8** | `08_THPT_ThuDuc_HCMC_5De_1201_1205_HK1_2627.pdf` | **THPT Thủ Đức, TP.HCM** — 5 Đề (`1201–1205`) | 20 | `12 TN + 4 Đ/S + 6 TLN` (90') | **100%** | **`GOLD_HCMC_BENCHMARK` + `3_CRITICAL_DEFECTS_FOUND`** |
| **9** | `09_SoGDDT_HaTinh_CV4630_DeThamKhao_1221_2627.pdf` | Sở GD&ĐT Hà Tĩnh — CV `4630/SGDĐT-GDPT` (`27/11/2026`) | 10 | `12 TN + 2 Đ/S + 4 TLN + 3 TL` (90') | Đối chứng nội dung | `VERIFIED_PDF` (**Đáp án chính thức `PASS 100%` qua Python**) |
| **10** | `10_SoGDDT_PhuTho_MaTran_DeThamKhao_HK1_2627.pdf` | Sở GD&ĐT Phú Thọ (2026–2027) | 9 | `20 TN + 2 Đ/S + 2 TLN` (60') | Đối chứng nội dung | `VERIFIED_PDF` (**Đáp án chính thức `PASS 100%` qua Python**; đính chính S11 từ 28 TN → 20 TN) |
| **11** | `11_THPT_PhamPhuThu_DaNang_3De_ThamKhao_HK1_2627.pdf` | THPT Phạm Phú Thứ *(Đà Nẵng — xác thực chéo S13)* — 3 Đề | 8 | `12 TN + 2 Đ/S + 4 TLN + 3 TL` | Đối chứng nội dung | `VERIFIED_PDF` (Nhiều câu phân loại rất hay; 2 lỗi đánh máy nhỏ) |

---

## 2. Danh sách Chi tiết các Lỗi Toán học, Lỗi Đề & Lỗi Trình bày Đã Phát hiện (Kèm Bằng chứng Python)

### A. Lỗi Nghiêm trọng về Toán học / Đáp án / Đề bài (PHẢI SỬA HOẶC LOẠI TRƯỚC KHI DÙNG)
1. **Doc 8 — THPT Thủ Đức (`Mã đề 1201`, Phần III Câu 5, tr.4):**
   - **Lộ đáp số trong đề + Đáp số bị lệch `1` đơn vị!** Cuối đề in lộ dòng `Đáp số: 3285.`.
   - **Kiểm chứng Python:** $C(x)=1{,}5\sqrt{800^2+x^2}+(4000-x) \Rightarrow x_{\text{opt}}=\frac{800}{\sqrt{1{,}25}}\approx 715{,}5418 \Rightarrow PB = 4000 - x_{\text{opt}} = \mathbf{3284{,}4582} \approx \mathbf{3284}$ (KHÔNG phải `3285`!).
2. **Doc 8 — THPT Thủ Đức (`Mã đề 1203`, Phần II Câu 3, tr.10):**
   - **Thiếu giả thiết ở thân bài:** Đề viết *"bán được 1000 ti vi mỗi tuần với giá 14500 nghìn đồng/chiếc thì số lượng ti vi bán ra tăng thêm khoảng 100 chiếc mỗi tuần"* — bị cắt mất mệnh đề *"nếu giảm giá bán 500 nghìn đồng/chiếc"* (thiếu dữ kiện để lập hàm cầu $p(x)=19-0{,}005x$).
3. **Doc 8 — THPT Thủ Đức (`Mã đề 1202`, Phần II Câu 3d, tr.7):**
   - **Mâu thuẫn quy tắc làm tròn:** Ghi *"xấp xỉ bằng `20,4°` (Kết quả làm tròn đến hàng đơn vị)"* (`20,4` là hàng phần mười, không phải hàng đơn vị; thực tế góc $\widehat{NFE} = \arccos\frac{18}{6\sqrt{10}} \approx 18{,}43^\circ$ nên ý d Sai).
4. **Doc 8 — THPT Thủ Đức (`Mã đề 1201`, Phần II Câu 4b & 4d, tr.3):**
   - Python: $\bar{x} = \mathbf{\frac{227}{90}} \approx 2{,}522$ (đề ghi $\frac{226}{45}$ → Sai); $s = \mathbf{\frac{2\sqrt{731}}{45}}$ (đề ghi $\frac{2\sqrt{730}}{45}$ → Sai hoặc tác giả tính nhầm căn `731` thành `730`).
5. **Doc 4 — Chuyên đề 60 câu $Oxyz$ (`Câu 40`, tr.4–5):**
   - **Trùng 2 phương án nhiễu:** Phương án `B` và `C` giống hệt nhau: $M\left(\frac{7}{3};\frac{1}{3};3\right)$. Với đẳng thức vectơ $\overrightarrow{MA}=3\overrightarrow{MB}$, đáp án duy nhất là `D. M(4; -3; 8)`.
6. **Doc 2 — Ngân hàng 108 câu TN (`PHẢI LỌC BỎ`):**
   - **8 câu ngoài chương trình GDPT 2018 / HK1:** Chương II `Câu 1, 10, 11, 22, 32, 34` (3/4 vectơ đồng phẳng — đã bỏ ở GDPT 2018), `Câu 17` (thể tích tứ diện bằng tích hỗn tạp), `Câu 31` (phương trình mặt cầu — **thuộc HK2!**).
   - **7 cặp câu trùng lặp nguyên văn:** Ch I (`C1 = C33`); Ch II (`C3 = C16`); Ch III (`C2 = C14`, `C8 = C19`, `C20 = C22`, `C27 = C31`, `C28 = C36`).
   - **Lỗi đánh số & ký hiệu:** Ch II lặp hai lần `Câu 18` (nhảy cóc `Câu 19`); Ch III `C15` dùng ngoặc đóng rời rạc `[6;10]`, `C33` thiếu dấu ngoặc khoảng.
7. **Doc 4 — Chuyên đề 60 câu $Oxyz$ (`PHẢI LỌC`):**
   - **2 câu lớp 10 (`Oxy` 2D):** `Câu 45`, `Câu 51`. **2 cặp trùng lặp:** `C47 = C57`, `C49 = C56`.
8. **Doc 5 — Chuyên đề Tiệm cận Tham số $m$ (`PHẢI PHÂN TẦNG`):**
   - **Phần I (`C1–C21`):** Đa phần thuộc ngân hàng 2019–2020 chứa căn thức/mẫu bậc 3 (`C2, C3, C5, C8, C12, C14, C16, C20, C21`) — **VƯỢT QUÁ** giới hạn khảo sát 3 họ hàm của `00_MATRIX_SPEC.md`. Chỉ lấy **Phần II (`C22–C31`: Tiệm cận xiên có tham số $m$)** đưa vào kho luyện thi HK1!

### B. Lỗi Trình bày / Đánh máy / Xuất PDF (Không ảnh hưởng bản chất toán, cần sửa trước khi in)
- **Doc 1 (`4 Đề mẫu TP.HCM` — 8 lỗi trình bày từ DOCX):**
  1. Tr.2 (`Đề 101`, Đ/S C1a): vỡ ký tự `D = ℝ ¿ 1 ¿` (đúng là $D = \mathbb{R}\setminus\{1\}$).
  2. Tr.6 (`Đề 104`, Đ/S C1): nhãn đồ thị bị cắt cụt `y = f` (đúng là $y = f'(x)$).
  3. Tr.9 (đầu trang): sót 1 hàng bảng trống từ cuối Đề 104.
  4. Tr.11 (`Đề 103`, TN C10 & Đ/S C2): ký hiệu sai `x́` (đúng $\bar{x}$) và `Ć(x)` (đúng $\overline{C}(x)$).
  5. Tr.13 (`Đề 103`, TLN C3 & C5): từ mồ côi `là` và `ba` bị đẩy lệch sang lề phải hình vẽ.
  6. Tr.17 (`Đề 102`, TLN C2): vỡ ký tự ô vuông `□°C` trước độ C.
  7. Tr.18: trang trắng chỉ có mỗi dòng `——— HẾT ———`.
  8. Thứ tự đóng mã đề đảo lộn `101 → 104 → 103 → 102`.
- **Doc 3 (tr.6):** Bảng mục II.4 ghi trùng tiêu đề cả 2 cột là `Xét trên đoạn` (cột 2 phải là `Xét trên khoảng`).
- **Doc 6 (`THPT Trần Phú HN`):** Tr.1 mục 1 ghi nhầm `mẫu số liệu không ghép nhóm`; Tr.3 Câu 8 bảng in nhầm `[60; 75)` thay vì `[60; 65)` (giá trị đại diện vẫn đúng là `62,5`).
- **Doc 11 (`THPT Phạm Phú Thứ`):** Đề 1 TL C3 ghi `chứa các điểm f(x)` (đúng: `các điểm K`); Đề 2 TL C3 ghi `Mặt phẳng (Oxyz)` (đúng: `(Oxy)`).

---

## 3. Tín hiệu Xu hướng Mới & Dạng bài Đột phá Trích rút từ 11 Nguồn Vừa Nhập (`VERIFIED_PDF`)

1. **Khớp 100% khung 8 dạng Vận dụng của Sở GD&ĐT (`Doc 3`, tr.6–7):**
   - (1) Chi phí – lợi nhuận *(phân biệt rõ **Thuế trên Doanh thu** $0{,}85R(x)$ làm dịch chuyển $x_{\text{opt}}$ trong `Thủ Đức 1202/1203, Phú Thọ` vs **Thuế trên Lợi nhuận** $0{,}8L(x)$ KHÔNG đổi $x_{\text{opt}}$ trong `Thủ Đức 1205`!)*
   - (2) Tốc độ thay đổi (tên lửa `Doc 1`, nồng độ thuốc `Doc 1/Thủ Đức 1204`, chuyển động thẳng `Thủ Đức 1205`)
   - (3) Khối hộp đứng / lăng trụ không nắp & tiết kiệm vật liệu (`Doc 1, Lê Hồng Phong, Thủ Đức 1202/1205, Phạm Phú Thứ`)
   - (4) Hình học phẳng tối ưu (cổng parabol, cửa vòm Norman, gấp góc giấy tìm nếp gấp min `Phạm Phú Thứ Đề 3 C17`, đường ống chữ Y `Hà Tĩnh`, cầu ngắn nhất nối 2 nhánh đồ thị `Thủ Đức 1202 TLN C4`)
   - (5) Bài toán thực tế về lực 3D (đèn 3–4 dây cáp, giá đỡ 3 chân `Lê Hồng Phong`, **cẩu ô tô phải trừ trọng lượng khung sắt `Phạm Phú Thứ Đề 3 C18`**)
   - (6) Chuyển động thẳng đều 3D (drone, máy bay + radar bán kính 400 km `Lê Hồng Phong`, robot dưới nước `Phạm Phú Thứ Đề 2`)
   - (7) Tọa độ hóa hình học không gian (ngôi nhà mái chóp `Doc 1/Thủ Đức 1202/Phạm Phú Thứ`, phòng gắn đèn & camera kéo dây qua cạnh `Phú Thọ Đ/S C2`, camera sân bóng `Trần Phú`)
   - (8) Min-max $Oxyz$ (đối xứng 2 cây thông Noel / trạm phát sóng qua $(Oxy)$, cực trị $|\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}|+3|\overrightarrow{MD}|$ `Thủ Đức 1201`, chân đường vuông góc dây cáp đến đoạn $BC$ `Thủ Đức 1203`).
2. **Hai biến thể mới nổi cực đắt giá ở Chương III (`VERIFIED_PDF`):**
   - **Cho dữ liệu bằng Biểu đồ cột tần số (Histogram)** thay vì bảng số (`Thủ Đức 1204 TLN C3`, `Thủ Đức 1205 Đ/S C4`, `Phạm Phú Thứ Đề 2 TLN C3`).
   - **Bài toán ngược tìm tần số ẩn $x$ hoặc $(m, n)$** khi biết trung bình $\bar{x}$ (`Thủ Đức 1205 TLN C6`) hoặc trung vị $Q_2$ (`Phạm Phú Thứ Đề 1 TLN C3`) rồi mới tính $\Delta_Q$!
