# Trạm Luyện Thi — Cuối học kì 1 (Năm học 2026–2027)

Ứng dụng Web Local mô phỏng phòng thi chuẩn Bộ GD&ĐT (năm học 2026–2027), liên kết trực tiếp với hai kho đề PDF chuẩn Sở GD&ĐT TP.HCM (`../2627-HCMC-T12` và `../2627-HCMC-VL12`), tích hợp Phiếu Trả Lời Trắc Nghiệm (OMR) tương tác 1:1, cơ chế vuốt chuột kéo đề, chấm điểm tuần tự theo Số báo danh (SBD), xuất báo cáo PDF tổng kết phòng thi và lưu snapshot tiến bộ cá nhân theo cấu trúc `yyyy/mm/dd/`.

## 1. Kiến trúc Thư mục (`TEST/`)

```text
TEST/
├── README.md
├── start.ps1                          # Khởi chạy 1 lệnh (build frontend nếu cần + chạy server)
├── config/exam_sources.json           # Cấu hình kỳ thi (Cuối học kì 1) & trỏ ../2627-HCMC-T12, ../2627-HCMC-VL12
├── backend/
│   ├── main.py                        # FastAPI API + static PDF/assets/frontend server
│   ├── db.py                          # SQLite schema (data/tram_luyen_thi.db)
│   ├── exam_loader.py                 # Quét & kiểm định 20 đề PDF nguồn, lời giải & hình 300 DPI
│   ├── exam_shuffler.py               # Sinh 4–8 Mã đề 3 chữ số (101–999) đảo câu/đáp án/ý a-d
│   ├── room_simulator.py              # Tạo 24–42 thí sinh giả lập theo SBD, phân tầng năng lực & nộp bài
│   ├── grader.py                      # Chấm tuần tự theo SBD chuẩn 2026–2027 + kiểm định OMR
│   └── pdf_exporter.py                # Xuất PDF Tổng kết Phòng thi & PDF Snapshot cá nhân + đồ thị
├── frontend/                          # React + TypeScript + Vite + Tailwind + KaTeX
├── tests/                             # Bộ kiểm định đơn vị & tích hợp (pytest)
├── data/tram_luyen_thi.db             # SQLite CSDL cục bộ
└── reports/
    ├── room_summaries/                # room_<YYYY-MM-DD>_<HHMMSS>_<subject>.pdf + .json
    └── user_snapshots/<yyyy>/<mm>/<dd>/
```

## 2. Khởi chạy 1 Lệnh

```powershell
cd C:\lab\prj\12a1\TEST
.\start.ps1
```
Mở trình duyệt tại `http://127.0.0.1:8000`.

## 3. Kiểm định Tự động

```powershell
cd C:\lab\prj\12a1\TEST
.\.venv\Scripts\python.exe -m pytest -v
```

## 4. Triển khai Online (Railway Free + Docker + Cloudflare Tunnel)

Xem hướng dẫn chi tiết tại [`DEPLOY.md`](./DEPLOY.md). Gốc dự án (`../`) đã cấu hình sẵn `Dockerfile`, `.dockerignore` và `railway.toml` tương thích `TRAM_LUYEN_THI_DATA_DIR=/data` và font Tiếng Việt Linux cho ReportLab.
