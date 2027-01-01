# P00 — Chuẩn bị môi trường

**Thời lượng dự kiến:** 1 ngày. **Lead:** TV1 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Python 3.12; Git; venv; pip check; 50 test offline; mỗi người có nhánh.

**Gate:** Biên bản setup và log test; 3/3 xác nhận.

## Checklist từng thành viên
- [ ] git --version, Python 3.12; git remote -v đúng repo; main sạch.
- [ ] Tạo hoặc dùng .venv Python 3.12; pip install -r requirements-core.txt.
- [ ] python -m pip check và python -m pytest -q bằng interpreter venv.
- [ ] python run_lesson.py 1; xử lý lỗi thiếu pytest bằng đúng venv.
- [ ] Tạo branch riêng và nộp biên bản setup; không commit .venv hay .env.
- [ ] Reviewer độc lập xác nhận bằng chứng.

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
