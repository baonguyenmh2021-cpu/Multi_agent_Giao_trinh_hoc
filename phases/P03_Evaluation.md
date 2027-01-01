# P03 — Evaluation & Deployment

**Thời lượng dự kiến:** 1 ngày. **Lead:** TV1 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Metric, judge, tracing, retry, FastAPI.

**Gate:** 7 bài/người; báo cáo baseline và lỗi, API TestClient.

## Đọc: giao_trinh_ngay3.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B16 | Evaluation: bộ test và metric | `examples/eval.py` | `python run_lesson.py 16` | Tạo 5 case gán nhãn và tính accuracy/p95 đúng đơn vị. |
| B17 | LLM-as-judge | `examples/judge.py` | `python run_lesson.py 17` | Thử judge output sai range; so sánh 3 nhãn với reviewer. |
| B18 | Observability: tracing | `examples/tracer.py; integrations/trace_otel.py` | `python run_lesson.py 18` | Gắn trace ID và đo thời gian; không log prompt/key thật. |
| B19 | Retry, timeout, chặn vòng lặp vô hạn | `examples/reliable.py` | `python run_lesson.py 19` | Mô phỏng timeout/429; kiểm tra retry hữu hạn và budget. |
| B20 | Deploy: FastAPI và Docker | `examples/main.py; integrations/job_api.py` | `python run_lesson.py 20` | Dùng TestClient gọi endpoint đúng/sai input; giải thích Docker chỉ là mẫu. |
| B21 | Chọn project và phác kiến trúc | `examples/diagram.mmd; examples/bai8.py` | `python run_lesson.py 21` | Vẽ sơ đồ một project CV với ranh giới trust và dữ liệu. |
| B22 | Ôn tổng kết | `labs/mini_jobhunt.py` | `python run_lesson.py 22` | Chạy mini-jobhunt fixture, ghi 3 failure cases và cách sửa. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
