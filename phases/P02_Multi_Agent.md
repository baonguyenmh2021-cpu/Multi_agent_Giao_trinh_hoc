# P02 — Multi-Agent & LangGraph

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV3 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Graph/router/planner/critic; so sánh baseline.

**Gate:** 8 bài/người; giải thích state/edge; graph chạy và chặn loop.

## Đọc: giao_trinh_ngay2.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B08 | LangGraph: state, node, edge | `examples/bai8.py` | `python run_lesson.py 8` | Vẽ graph 2 node, giải thích state mỗi node và chạy invoke. |
| B09 | Conditional edge và vòng lặp có giới hạn | `examples/bai9.py` | `python run_lesson.py 9` | Thử conditional edge kết thúc bình thường và loop limit. |
| B10 | Pattern: Router | `examples/bai10.py` | `python run_lesson.py 10` | Viết 3 input fixture cho các nhánh; kiểm tra route không hợp lệ. |
| B11 | Pattern: Planner-Worker | `examples/bai11.py` | `python run_lesson.py 11` | Tách một yêu cầu thành plan 2 bước; kiểm tra plan sai schema. |
| B12 | Pattern: Critic / Reflection | `examples/bai12.py` | `python run_lesson.py 12` | Cho critic reject, revise tối đa 2 lần; không accept giả. |
| B13 | 1 agent hay nhiều agent? | `integrations/benchmarks.py` | `python run_lesson.py 13` | So sánh 1-agent và multi-agent trên cùng 5 case fixture. |
| B14 | So sánh LangGraph, CrewAI, AutoGen | `integrations/crew_autogen.py` | `python run_lesson.py 14` | Chạy CrewAI/AutoGen fixture, ghi khác biệt orchestration và giới hạn. |
| B15 | Ôn cuối ngày 2 | `examples/state15.py; labs/mini_jobhunt.py` | `python run_lesson.py 15` | Vẽ state cho jobhunt mini pipeline; test đầu vào trống. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
