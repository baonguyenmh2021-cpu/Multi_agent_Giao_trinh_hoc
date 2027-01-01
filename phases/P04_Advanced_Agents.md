# P04 — Advanced Multi-Agent

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV2 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Parallel, supervisor, checkpoint, HITL, MCP.

**Gate:** 7 bài/người; resume từ checkpoint; từ chối hành động khi reject.

## Đọc: giao_trinh_ngay4.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B23 | Parallel Agents và Fan-out / Fan-in | `labs/ngay4.py; integrations/graph_advanced.py` | `python run_lesson.py 23` | Cho một nhánh song song lỗi; kiểm tra vẫn thu kết quả còn lại. |
| B24 | Supervisor và Dynamic Routing | `integrations/graph_advanced.py` | `python run_lesson.py 24` | Thiết kế supervisor 2 worker, thử route lạ và stop. |
| B25 | Shared State, Reducer và Data Contract | `labs/ngay4.py; integrations/graph_advanced.py` | `python run_lesson.py 25` | Thử merge state xung đột; chỉ định reducer rõ ràng. |
| B26 | Checkpointing và Resume | `integrations/graph_advanced.py` | `python run_lesson.py 26` | Checkpoint SQLite local, ngắt/resume và so sánh state. |
| B27 | Human-in-the-loop và Approval Gate | `integrations/graph_advanced.py` | `python run_lesson.py 27` | Thử approve/reject bằng input giả; reject không chạy tool. |
| B28 | Agent Communication và Handoff | `labs/ngay4.py` | `python run_lesson.py 28` | Tạo message handoff sai schema và xác nhận bị từ chối. |
| B29 | MCP và Tool Registry | `integrations/mcp_server.py; integrations/mcp_client.py` | `python run_lesson.py 29` | Chạy MCP stdio local; list/call tool, từ chối tool lạ. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
