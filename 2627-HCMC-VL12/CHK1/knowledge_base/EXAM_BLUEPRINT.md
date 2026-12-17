# EXAM BLUEPRINT — QUY CÁCH HÀNH CHÍNH & TRÌNH BÀY ĐỀ CHUẨN SỞ GD&ĐT TP.HCM (2026–2027)

## 1. Phần Đầu đề (Header Hành chính Chuẩn)
```text
SỞ GIÁO DỤC VÀ ĐÀO TẠO TP. HỒ CHÍ MINH          ĐỀ KIỂM TRA CUỐI HỌC KỲ I
TRƯỜNG THPT .........................            NĂM HỌC 2026 – 2027
(Đề thi gồm ... trang)                           Môn: VẬT LÍ — Khối 12
                                                 Thời gian làm bài: 50 phút (không kể thời gian phát đề)
Họ và tên thí sinh: ...........................................   Số báo danh: ........................
                                                                  MÃ ĐỀ THI: 101
```
*(Ghi chú hằng số ngay dưới Header đề thi để không có bất kỳ dữ kiện ngầm hiểu nào: Cho tốc độ ánh sáng trong chân không $c = 3\cdot 10^8\text{ m/s}$; lấy $\pi \approx 3,14$ hoặc tính theo hằng số $\pi$ máy tính và chỉ làm tròn kết quả cuối; gia tốc trọng trường $g$ ghi rõ trong từng câu có liên quan.)*

## 2. Cấu trúc 3 Phần & Lệnh hướng dẫn Chuẩn Bộ GD&ĐT 2025+
- **PHẦN I. Câu trắc nghiệm nhiều phương án lựa chọn.** *Thí sinh trả lời từ câu 1 đến câu 18. Mỗi câu hỏi thí sinh chỉ chọn một phương án.* (`18 câu × 0,25 đ = 4,5 điểm`)
  - Thứ tự độ khó tăng dần hợp lý: Câu 1–12 (`NB`), Câu 13–18 (`TH`), xen kẽ 5 chuyên đề `C3.1–C3.5`.
  - Độ dài 4 phương án A, B, C, D cân xứng, phân bố đáp án đều (~4–5 câu mỗi chữ cái A/B/C/D).
- **PHẦN II. Câu trắc nghiệm đúng sai.** *Thí sinh trả lời từ câu 1 đến câu 4. Trong mỗi ý a), b), c), d) ở mỗi câu, thí sinh chọn đúng hoặc sai.* (`4 câu × 1,0 đ = 4,0 điểm`)
  - Mỗi câu mở đầu bằng **1 ngữ cảnh thực nghiệm / sơ đồ / đồ thị thực tế** (kèm hình vẽ 300 DPI rõ nét), triển khai 4 mệnh đề tăng dần từ `NB` (`a`) $\to$ `TH` (`b, c`) $\to$ `VD` (`c/d`).
  - Không để 4 ý đều Đúng hoặc đều Sai; phân bổ cân bằng (ví dụ: Đ–S–Đ–S, Đ–Đ–S–Đ, S–Đ–Đ–S...).
- **PHẦN III. Câu trắc nghiệm trả lời ngắn.** *Thí sinh trả lời từ câu 1 đến câu 6.* (`6 câu × 0,25 đ = 1,5 điểm`)
  - Ghi rõ đơn vị cần tính và **quy tắc làm tròn bắt buộc** trong ngoặc đơn cuối câu (VD: *"... bằng bao nhiêu mT? (Làm tròn kết quả đến chữ số hàng phần mười)"*).
  - Đáp án tuyệt đối **$\le 4$ ký tự** (tính cả dấu phẩy `,` và dấu âm `-`), không ghi đơn vị vào ô tô.

## 3. Quy chuẩn Hình vẽ, Ký hiệu & Kiểm soát Trùng lặp
- Mọi hình vẽ trong đề thi (đồ thị $F-I$, $B-t$, $u-t$, sơ đồ cân dòng điện, thanh dẫn `MN` trong từ trường $\otimes/\odot$, đường sức từ 3D, tam diện thuận $(\vec{E},\vec{B},\vec{v})$) được sinh hoàn toàn bằng Python (`scripts/render_physics_figures.py`) ở độ phân giải `300 DPI`, nhúng chính xác đúng số liệu của từng mã đề.
- **Chống trùng lặp tuyệt đối giữa 3 mã đề `101`, `102`, `103`:** Mỗi mã đề sở hữu bộ câu hỏi, bộ số liệu, hình vẽ và ngữ cảnh thí nghiệm hoàn toàn riêng biệt (0% trùng câu giữa 101–102–103).
- Kết thúc đề thi bằng dòng chuẩn: `-------------------- HẾT --------------------`, ghi chú `Thí sinh không được sử dụng tài liệu. Giám thị không giải thích gì thêm.` và mã định danh chuẩn quốc tế **1EdTech QTI 2.1 / 3.0 (`xsd:NCName`, `<= 32` ký tự, bắt đầu bằng chữ cái, tích hợp ngày ISO 8601 `YYYYMMDD`)** ở góc cuối bên phải: `<SUBJECT>-YYYYMMDD-<FORM>-<author>` (ví dụ: `VL12-20261215-101-thiquocthuan`, `VL12-20261215-CD01-thiquocthuan`).
