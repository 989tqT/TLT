# Hướng dẫn Triển khai Online — Trạm Luyện Thi (Python FastAPI + SQLite + ReportLab)

Ứng dụng giữ nguyên 100% kiến trúc **Python FastAPI + SQLite + ReportLab PDF** (không cần viết lại sang JS/Serverless), có sẵn cấu hình đa nền tảng (`Dockerfile`, `.dockerignore`, `railway.toml`) và hỗ trợ font Tiếng Việt cho Linux container (`DejaVu` / `Liberation`).

---

## Cách 1: Triển khai lên **Railway Free Plan** ($0/tháng, không cần thẻ Visa)

Railway miễn phí $5 credit mỗi tháng, tự ngủ sau 5–10 phút rảnh và hỗ trợ **1 Persistent Volume (0.5 GB)** để giữ nguyên CSDL SQLite + file PDF báo cáo sau khi restart.

### Bước 1: Đưa thư mục gốc `12a1/` lên GitHub (Private Repo)
*(Chạy thủ công — cần đăng nhập GitHub của bạn; tệp `.gitignore` nên loại bỏ `.venv/`, `node_modules/`, `ON-TAP-C3/` nếu repo cần gọn.)*

Hoặc deploy trực tiếp không cần GitHub bằng Railway CLI:
```powershell
npm install -g @railway/cli
railway login
cd C:\lab\prj\12a1
railway init
railway up
```

### Bước 2: Gắn Persistent Volume để bảo toàn SQLite & PDF
1. Trong **Railway Dashboard** → chọn Service vừa tạo → tab **Volumes** → **Add Volume**.
2. Đặt **Mount Path** = `/data`.
3. Vào tab **Variables** kiểm tra biến môi trường:
   - `TRAM_LUYEN_THI_DATA_DIR=/data` *(đã cấu hình sẵn trong `Dockerfile`)*
   - Railway tự cấp `PORT` và tự chạy healthcheck tại `/api/health`.
4. Vào **Settings → Networking → Generate Domain** để nhận link HTTPS `*.up.railway.app`.

### Lưu ý vận hành gói Free
- **Ngủ khi rảnh (`5–10 phút`):** Lần đầu mở sau khi ngủ mất vài giây khởi động lại; SQLite và PDF trong `/data` vẫn còn nguyên.
- **Giới hạn `0.5 GB` Volume:** Đề thi và hình ảnh nguồn (~`205 MB` sau khi loại 166 MB ảnh gốc chưa cắt `ON-TAP-C3/`) nằm sẵn trong Docker image, **không chiếm dung lượng Volume**. Toàn bộ `0.5 GB` Volume chỉ dành riêng cho `tram_luyen_thi.db` và các báo cáo PDF xuất ra.

---

## Cách 2: Chia sẻ ngay từ máy cá nhân qua **Cloudflare Tunnel** ($0 trọn đời, 0 ngủ)

Nếu chỉ cần mở link cho bạn bè/học sinh thi trực tiếp trong lúc máy đang bật:

```powershell
# Cửa sổ 1: Chạy Trạm Luyện Thi tại cổng 8000
cd C:\lab\prj\12a1\TEST
.\start.ps1 -Port 8000

# Cửa sổ 2: Mở tunnel HTTPS miễn phí qua Cloudflare Edge
winget install Cloudflare.cloudflared
cloudflared tunnel --url http://127.0.0.1:8000
```

## Biến môi trường cấu hình Runtime
| Biến | Mặc định | Tác dụng |
| :--- | :--- | :--- |
| `TRAM_LUYEN_THI_DATA_DIR` | *(trống)* | Đặt `/data` để gom cả `tram_luyen_thi.db` và `reports/` vào cùng 1 volume |
| `TRAM_LUYEN_THI_DB_PATH` | `TEST/data/tram_luyen_thi.db` | Ghi đè riêng đường dẫn SQLite |
| `TRAM_LUYEN_THI_REPORTS_DIR` | `TEST/reports` | Ghi đè riêng thư mục xuất PDF/JSON |
| `TRAM_LUYEN_THI_TUTOR_HUB_DIR` | `../TUTOR_HUB` | Ghi đè đường dẫn kho bài tập mã hóa |
