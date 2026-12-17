# TUTOR_HUB — Hệ Thống Gia Sư Thông Minh 12A1 (Toán 12 & Vật lý 12)

Phân hệ gia sư sư phạm First-Principles (`Feynman / Einstein / Harvard Rigor`) tích hợp đồng bộ với toàn bộ hệ sinh thái `C:\lab\prj\12a1\`:

```text
C:\lab\prj\12a1\
├── 2627-HCMC-T12\          # Kho đề, chuyên đề, đáp án Toán 12 (READ-ONLY 00_ground_truth)
├── 2627-HCMC-VL12\         # Kho đề, chuyên đề, đáp án Vật lý 12 (READ-ONLY 00_ground_truth)
├── shared_render\          # Typst 0.15.1 vector canvas, Scene3D HLR, tkz-tab BBT, PDF compiler
├── TEST\                   # Trạm Luyện Thi (FastAPI + React + OMR + Solo Homework Vault)
└── TUTOR_HUB\
    ├── 00_student_profile\ # MASTERY_MATRIX.json, ERROR_PATTERNS_LOG.md, CURRICULUM_RADAR.md
    ├── 01_knowledge_sync\  # T12_INDEX.json, VL12_INDEX.json, SYNC_STATE.json
    ├── 02_homework_batches\<YYYYMMDD>\<HW_ID>\
    ├── 03_tutor_reviews\<YYYYMMDD>\review_<HW_ID>.md
    └── scripts\            # crypto_vault.py, sync_12a1_catalog.py, mint_homework_package.py, analyze_test_reports.py
```

## Quy Ước Vận Hành & Bảo Mật

1. **Bất biến chỉ đọc (Read-Only Ground Truth):** `sync_12a1_catalog.py` chỉ đọc `00_ground_truth/` trong `2627-HCMC-T12/` và `2627-HCMC-VL12/`, tuyệt đối không sửa/ghi đè dữ liệu nguồn.
2. **Mật mã hóa chuẩn công nghiệp (Không nhầm Hash vs Encryption):**
   - Sinh Mã Truy Cập bằng **CSPRNG 256-bit** (`secrets.token_urlsafe(32)`).
   - `access_manifest.json` chỉ lưu `SHA-256(access_code)` (kiểm tra bằng `hmac.compare_digest`), muối HKDF (`kdf_salt_b64`), nonce 96-bit, chữ ký **HMAC-SHA256** (ràng buộc `hw_id|subject|expires_at|time_limit_minutes` + ciphertext), và metadata thời hạn — **tuyệt đối không lưu plaintext code hoặc key**.
   - `answer_key_sealed.enc` được mã hóa xác thực bằng **AES-256-GCM** với khóa dẫn xuất qua **HKDF-SHA256** và AAD ràng buộc metadata; chỉ giải mã sau khi học sinh nhập đúng mã và nộp bài trên `TEST/`.
3. **Kiểm chứng toán–lý song song 2 nguồn:** Mọi câu hỏi, biểu thức, đáp án trước khi xuất PDF hoặc niêm phong lên `TEST/` phải vượt qua kiểm chứng chéo **Wolfram Cloud MCP** và **Python (`numpy`/`scipy`/`sympy`)**.
4. **Vòng đời khép kín:**
   - `python scripts/sync_12a1_catalog.py` → đồng bộ chỉ mục `12a1/`.
   - `python scripts/analyze_test_reports.py` → đọc `TEST/reports/` cập nhật `MASTERY_MATRIX.json` & `ERROR_PATTERNS_LOG.md`.
   - `python scripts/mint_homework_package.py` → dựng hình `shared_render/`, biên dịch `exam_printable.pdf` chuẩn Typst, niêm phong `answer_key_sealed.enc`, cấp mã truy cập cho học sinh dán vào thanh **Mở Khóa Bài Tập Thầy Giao** ở cuối trang `TEST/`.
   - Sau khi học sinh nộp bài trên `TEST/`, báo cáo tự động xuất vào `TEST/reports/user_snapshots/yyyy/mm/dd/` và `TEST/reports/solo_homework/` kèm `homework_id` để chạy `analyze_test_reports.py` sinh `review_<HW_ID>.md`.
