# Roadmap 17 ngày dự kiến

Ngày 1 là ngày nhóm chọn bắt đầu P00; không khóa lịch ngày cụ thể. Nếu gate chưa đạt thì dời phase sau.

| Phase | Nội dung | Bài | Ngày | Deliverable | Gate |
|---|---|---|---|---|---|
| P00 | Chuẩn bị môi trường | — | 1 | Python 3.12; Git; venv; pip check; 50 test offline; mỗi người có nhánh | Biên bản setup và log test; 3/3 xác nhận |
| P01 | LLM & Agent Fundamentals | 1–7 | 2 | Schema, tool, ReAct, memory, RAG; mỗi người làm mini-agent | 7 bài/người; demo agent giới hạn vòng lặp, không bịa nguồn |
| P02 | Multi-Agent & LangGraph | 8–15 | 2 | Graph/router/planner/critic; so sánh baseline | 8 bài/người; giải thích state/edge; graph chạy và chặn loop |
| P03 | Evaluation & Deployment | 16–22 | 1 | Metric, judge, tracing, retry, FastAPI | 7 bài/người; báo cáo baseline và lỗi, API TestClient |
| P04 | Advanced Multi-Agent | 23–29 | 2 | Parallel, supervisor, checkpoint, HITL, MCP | 7 bài/người; resume từ checkpoint; từ chối hành động khi reject |
| P05 | Advanced RAG | 30–36 | 2 | Ingest, chunk, vector, hybrid, rerank, citations, eval | 7 bài/người; retrieval test, quote/source đúng, abstain nếu thiếu nguồn |
| P06 | Production Engineering | 37–43 | 2 | Async, SSE, Redis/cache, queue, CI, API guardrails | 7 bài/người; timeout, lỗi từng nhánh, owner/idempotency test |
| P07 | Security & Optimization | 44–50 | 2 | Injection, permissions, SQL read-only, PR review, benchmark | 7 bài/người; test negative, không chạy mã PR không tin cậy |
| P08 | Mini-project tích hợp | — | 3 | Một mini-project Job-hunt offline; tách vai trò; có benchmark fixture | 3/3 demo; 3 PR review; tài liệu, test, privacy, giới hạn; chưa claim CV |

Tổng: 17 ngày; 50 bài/người; 150 lượt. P00 và P08 ngoài số 50 bài. TV1/TV2/TV3 luân phiên lead, demo, reviewer ở mọi phase.
