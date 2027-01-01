# P07 — Security & Optimization

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV2 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Injection, permissions, SQL read-only, PR review, benchmark.

**Gate:** 7 bài/người; test negative, không chạy mã PR không tin cậy.

## Đọc: giao_trinh_ngay7.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B44 | Prompt Injection và Untrusted Evidence | `labs/ngay7.py` | `python run_lesson.py 44` | Đưa instruction độc hại vào tài liệu mẫu; tool policy không đổi. |
| B45 | Tool Permission, Validation và Data Leakage | `labs/ngay7.py; integrations/job_api.py` | `python run_lesson.py 45` | Thử args sai, tool ngoài allowlist và truy cập chéo owner. |
| B46 | Text-to-SQL, Read-only SQL và Chart Validation | `integrations/data_analyst.py` | `python run_lesson.py 46` | SQL SELECT fixture chạy được; UPDATE/DELETE bị từ chối; chart đúng. |
| B47 | Code Review Agent, GitHub và Sandbox | `integrations/web_adapters.py; labs/ngay7.py` | `python run_lesson.py 47` | Đọc diff mẫu bằng adapter mock; không thực thi mã PR lạ. |
| B48 | Debate Protocol và Evidence-based Fact-check | `labs/ngay7.py` | `python run_lesson.py 48` | Viết 3 claim fixture có chứng cứ trái chiều/thiếu, cho phép abstain. |
| B49 | Benchmark, Baseline và Error Analysis | `integrations/benchmarks.py` | `python run_lesson.py 49` | So sánh 2 baseline trên cùng tập cố định; ghi confusion/errors. |
| B50 | Cost Budget, Failure Recovery và Capstone | `labs/ngay7.py; labs/mini_jobhunt.py` | `python run_lesson.py 50` | Mô phỏng budget hết và lỗi worker; ghi recovery giới hạn. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
