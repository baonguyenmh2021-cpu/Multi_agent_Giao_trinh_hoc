# Multi-Agent Engineering v4 — Team Edition

Bản bổ sung cho v3. Không thay thế README.md, 7 giáo trình Word, 50 bài, dependency, test hoặc QA v3.
V3: đọc [README.md](README.md), [hướng dẫn tích hợp](Huong_dan_tich_hop_thuc_te.md) và [QA](qa/AUDIT_REPORT.md).
V4: 3 thành viên học đủ 50 bài (150 lượt), 9 phase/17 ngày dự kiến; chưa có bài cá nhân nào được xác nhận.

**Bắt đầu:** [P00](phases/P00_Environment.md) → [P01](phases/P01_Fundamentals.md).
Xem [roadmap](docs/TEAM_ROADMAP.md), [workflow](docs/TEAM_WORKFLOW.md), [Git](docs/GIT_WORKFLOW.md), [rubric](docs/EVALUATION_RUBRIC.md).

PowerShell tại root: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/setup.ps1`.
Linux/macOS: `bash scripts/setup.sh`. Script không xóa venv và chỉ cài requirements-core; có thể mất thời gian tải gói.
Dùng Python 3.12; không lưu key hoặc dữ liệu nhạy cảm. Test offline là baseline, không phải kết quả người học.

Mỗi bài: tạo nhánh, đọc Word v3, chạy `python run_lesson.py N`, tự viết/đổi code, chạy test và ghi báo cáo riêng. Không cần API key.
Tiến độ cập nhật trong workbook v4 riêng; không đẩy file có thông tin cá nhân lên repo public.
P08 xong mới xét 6 [project CV](projects/README.md). Không dùng kết quả fixture để claim số liệu CV.
