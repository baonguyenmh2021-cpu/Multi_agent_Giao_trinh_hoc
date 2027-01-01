# P01 — LLM & Agent Fundamentals

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV2 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Schema, tool, ReAct, memory, RAG; mỗi người làm mini-agent.

**Gate:** 7 bài/người; demo agent giới hạn vòng lặp, không bịa nguồn.

## Đọc: giao_trinh_ngay1.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B01 | LLM API cơ bản | `examples/llm.py; examples/bai1.py` | `python run_lesson.py 1` | Thử prompt fixture hợp lệ và lỗi provider; ghi usage theo request. |
| B02 | Structured output (JSON) | `examples/bai2.py` | `python run_lesson.py 2` | Thử JSON sai kiểu và thiếu field, xác nhận schema từ chối. |
| B03 | Tool calling | `examples/bai3.py; examples/agent.py` | `python run_lesson.py 3` | Tạo tool registry cho phép 1 tool; thử tên lạ và sai args. |
| B04 | Vòng lặp agent (ReAct) | `examples/agent.py` | `python run_lesson.py 4` | Đặt max_steps nhỏ, thử tool lặp và chứng minh dừng. |
| B05 | Memory | `examples/bai5.py` | `python run_lesson.py 5` | Thử hai session dữ liệu giả; kiểm tra trim và save/load. |
| B06 | RAG (khái niệm) | `examples/rag.py; integrations/dense_demo.py` | `python run_lesson.py 6` | Index 3 đoạn tự viết; thử truy vấn rỗng/không liên quan. |
| B07 | Ôn cuối ngày 1 | `examples/bai7.py` | `python run_lesson.py 7` | Tích hợp tool + memory + retrieval; thử thiếu evidence. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
