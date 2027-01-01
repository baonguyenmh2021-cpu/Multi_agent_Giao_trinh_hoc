# P06 — Production Engineering

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV1 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Async, SSE, Redis/cache, queue, CI, API guardrails.

**Gate:** 7 bài/người; timeout, lỗi từng nhánh, owner/idempotency test.

## Đọc: giao_trinh_ngay6.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B37 | Async Python, Concurrency và Timeout | `labs/ngay6.py` | `python run_lesson.py 37` | Mô phỏng 3 task async, một task timeout và giới hạn đồng thời. |
| B38 | Streaming và FastAPI nâng cao | `integrations/job_api.py` | `python run_lesson.py 38` | Dùng TestClient đọc SSE snapshot; mô tả cách reconnect. |
| B39 | Redis, Cache và Session | `integrations/redis_cache.py; integrations/redis_server_demo.py` | `python run_lesson.py 39` | Kiểm tra TTL, quota, tách owner bằng fakeredis/local Redis riêng. |
| B40 | Background Jobs, Queue và Status API | `integrations/job_api.py; integrations/worker.py` | `python run_lesson.py 40` | Kiểm tra create/claim/status job, truy cập chéo owner bị chặn. |
| B41 | Unit Test, Integration Test và Mock LLM | `labs/ngay6.py` | `python run_lesson.py 41` | Viết 1 test happy path và 2 test lỗi cho mock LLM. |
| B42 | Docker Compose, CI/CD và Idempotency | `integrations/job_api.py; infra/compose.integration.yaml` | `python run_lesson.py 42` | Gửi cùng Idempotency-Key hai lần, xác nhận không nhân đôi job. |
| B43 | API Guardrails, Rate Limit và Observability | `integrations/job_api.py; integrations/redis_cache.py` | `python run_lesson.py 43` | Thử thiếu Bearer, sai owner, vượt quota; kiểm tra denied. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
