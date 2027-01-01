# Báo cáo audit 50 bài — Multi-Agent v3

Ngày kiểm thử: 01/01/2027. Python 3.12, CPU. Phạm vi: toàn bộ 50 bài (50 test cases đại diện, không phải 100% code coverage hoặc toàn bộ bài tập mở). Mỗi bài có source chính thức và lệnh `python run_lesson.py N`.

## Kết quả
- Lần chạy đầu: 48 PASS, 2 FAIL (OTel sampling theo môi trường và Redis server không mở được Unix socket).
- Lần 2: 49 PASS, 1 FAIL (OTel sampler ngẫu nhiên theo cấu hình host).
- Sửa OTel demo dùng ALWAYS_ON sampler cục bộ; test Redis giữ fakeredis để suite độc lập. Sau đó khởi động thành công Redis TCP thật 6.2.14 và kiểm thử bổ sung.
- Lần cuối: **50 PASS, 0 FAIL, 0 SKIP**; 38 warning dependency (TypedDict/Pydantic và các cảnh báo deprecation, không chặn test). Xem `pytest_output.txt` và `results.xml` để biết log/kết quả chính xác của lần chạy cuối.
- 4 lab smoke + mini-project offline cũng chạy đạt. `pip check` core và Langfuse đều không báo dependency lỗi; Python compileall chạy thành công. Mẫu YAML parse thành công.
- Source v2 Day 1–3: tách 28 block (Python/shell/Dockerfile/diagram), Python parse không lỗi. Rà soát runtime mới phát hiện các vấn đề logic. Ngày 4–7: rà soát source lab và các trích đoạn trong Word; thay phần sửa bằng source mới. 7 Word chứa liên kết source/test đủ 50 bài.

## Đã thay code và kiểm thử
| Hạng mục | Thực thi |
|---|---|
| LiteLLM | SDK response thực, provider fixture (không gọi cloud); validate output, account usage per-request, bounded tool loop |
| LangGraph | StateGraph, router, planner, critic, reducer, Send, Command, checkpoint SQLite, interrupt/resume |
| CrewAI / AutoGen | framework runtime thật, kickoff / RoundRobin; model fixture |
| MCP | process server/client stdio thật, handshake, list, call |
| Ingestion / Qdrant | PDF text/DOCX/TXT thật, Qdrant :memory:, BM25 + RRF, filter owner |
| FastEmbed | tải model BGE small, inference CPU 384 chiều, query Qdrant local và tenant filter; xem dense_model_evidence.txt |
| Web/GitHub | adapter HTTP contract với MockTransport |
| OTel / Langfuse | OTel local thật; Langfuse SDK 5.4.0 chạy observation khi tracing disabled trong env riêng; chưa xác minh cloud |
| FastAPI / SQLite | real TestClient, SSE snapshot, durable queue, idempotency, auth và cross-owner checks |
| Redis | redis-py API với fakeredis; Redis 6.2.14 thật qua TCP localhost, PING, TTL, tenant isolation và quota PASS; xem redis_server_evidence.txt |
| SQL/Analytics | SQLGlot parse, SQLite read-only, pandas, Plotly, sklearn |
| Deployment | Dockerfile/Compose/CI mẫu, parse YAML; chưa chạy Docker/CI |

## Lỗi chính đã sửa
- Usage toàn cục gây lẫn request; thay request scope với ContextVar và đánh dấu provider thiếu usage.
- JSON output không nghiêm ngặt, giá trị sai kiểu; dùng Pydantic strict và bounded retry.
- Tool gọi tên/args không hợp lệ, vòng lặp không dừng; allowlist + validation + giới hạn.
- Memory chưa atomic; save thay thế file, trim, cập nhật phiên.
- RAG rỗng/zero norm, citation không chính xác; không bịa nguồn.
- LangGraph loop/route/planner/critic; xác minh output, guard, trạng thái reject.
- Retry tạm thời, budget/usage theo request; không hứa hard cost nếu provider không trả token.
- Langfuse 5 vs AutoGen protobuf conflict: tách requirements.
- Async lỗi một task làm mất phần còn lại; sửa partial error + timeout. Cache quota/idempotency/owner và Bearer prefix.
- Source code từ PR không tin cậy không thực thi tự động. Demo sandbox config không phải sandbox thật.

## Còn cần thực thi trên máy/tài khoản của người học
LLM cloud, embedding API cloud, Tavily, GitHub, Langfuse cloud, Qdrant server, Redis production/Compose và Docker/CI thực; bài RAGAS/cross-encoder là phần mở rộng chưa xác nhận SDK/model. Chưa load test, long-running SSE, distributed job recovery, production auth, sandbox thực thi mã. 50 PASS chỉ chứng minh các case trong suite; không dùng làm kết quả CV hoặc bảo đảm security/production.

`audit_50.csv` có 50 dòng: tên bài, test, source, phạm vi và phần còn thiếu; đối chiếu workbook sheet “Kiểm thử 50 bài”.
