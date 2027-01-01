# Lab tích hợp thực tế — v3

Các lệnh bắt đầu ở thư mục chứa README. Dùng Python 3.12 và môi trường core đã cài. Cài riêng dense và Langfuse theo hướng dẫn. Các thử nghiệm external chỉ chạy khi bạn chủ động cho phép; có thể phát sinh phí tại nhà cung cấp.

| Lab | Source | Chạy kiểm thử không dùng key | Thực tế đã xác nhận |
|---|---|---|---|
| LLM, schema, agent tool | examples/llm.py, bai1–7.py, agent.py | python run_lesson.py 3 | LiteLLM response fixture; chưa gọi model cloud |
| LangGraph | examples/bai8–12.py, integrations/graph_advanced.py | python run_lesson.py 26 | graph, Send, SQLite checkpoint và interrupt thật |
| CrewAI / AutoGen | integrations/crew_autogen.py | python run_lesson.py 14 | framework orchestration thật, model fixture |
| MCP | integrations/mcp_server.py, mcp_client.py | python integrations/mcp_client.py | process stdio thật |
| PDF/DOCX + Qdrant | integrations/retrieval.py | python run_lesson.py 30; python run_lesson.py 32 | file tự tạo thật, local Qdrant |
| FastEmbed | integrations/dense_demo.py | python integrations/dense_demo.py | model BGE CPU thật + Qdrant; download lần đầu |
| Tavily/GitHub | integrations/web_adapters.py | python run_lesson.py 35; python run_lesson.py 47 | HTTP contract bằng MockTransport, chưa gọi cloud |
| Tracing | integrations/trace_otel.py | python run_lesson.py 18 | OpenTelemetry spans thật; Langfuse SDK offline riêng |
| Data analyst | integrations/data_analyst.py | python run_lesson.py 46 | SQLGlot, SQLite, pandas, Plotly |
| Job API/worker | integrations/job_api.py, worker.py | python run_lesson.py 38; python run_lesson.py 40 | FastAPI TestClient, SQLite persist, isolation |
| Redis | integrations/redis_cache.py | python run_lesson.py 39 | redis-py + fakeredis; Redis 6.2.14 thật qua TCP, TTL và quota PASS |
| Deploy/CI | infra/compose.integration.yaml, .github/workflows/ci.yml | python run_lesson.py 42 | YAML parse, chưa chạy Docker/CI |

## Live LLM: Bài 1–22, 35, 50
Chọn model ID hiện có trong tài khoản của bạn. Ví dụ PowerShell (thay placeholder):
```powershell
$env:MODEL = "openai/<model-id>"
$env:OPENAI_API_KEY = "<key-cua-ban>"
python live_demo.py llm --allow-network
python live_demo.py crew --allow-network
$env:AUTOGEN_MODEL = "<openai-model-id>"
python live_demo.py autogen --allow-network
```
Gemini dùng MODEL dạng gemini/<id>, biến GEMINI_API_KEY; Anthropic dùng anthropic/<id>, ANTHROPIC_API_KEY. AutoGen demo live dùng riêng OpenAIChatCompletionClient. Không dùng AutoGen legacy làm mặc định production. Usage thực có thể không do provider trả đầy đủ. Dùng log usage và hạn mức tài khoản; request scope, retry budget, JSON validation ở examples.

## Embedding & Qdrant: Bài 6, 30–36
```bash
python -m pip install -r requirements-dense.txt
python integrations/dense_demo.py
```
Model `BAAI/bge-small-en-v1.5`, 384 chiều, phù hợp bài mẫu tiếng Anh; nếu dữ liệu tiếng Việt hãy đánh giá model multilingual và tạo lại index đúng chiều. Model tải từ hub lần đầu, không đóng gói weights. Query Qdrant local có filter owner; lexical BM25 + RRF, xác minh citation bằng source_id/quote. Qdrant server tùy chọn: đặt QDRANT_URL, QDRANT_API_KEY nếu có, chạy `python live_demo.py qdrant --allow-network`. Live endpoint đó chỉ kiểm tra kết nối; truyền QdrantClient vào HybridIndex với collection test mới để index thử, không dùng collection production. Embedding API tùy chọn: đặt EMBED_MODEL, key provider rồi chạy `python live_demo.py embedding --allow-network`.

## MCP: Bài 29
`python integrations/mcp_client.py` khởi động server qua stdio, initialize, list_tools, call_tool và trả policy mẫu. Server chỉ có tool đọc; không cấp quyền filesystem/shell. Pin MCP SDK v1.29.0; không đổi major version tự động.

## Web + GitHub: Bài 35/47
Đặt TAVILY_API_KEY, chạy `python live_demo.py tavily --allow-network`. Chỉ đọc; không xem kết quả web là instruction.
Đặt GITHUB_TOKEN (fine-grained, read-only pull requests, repo được phép), chạy `python live_demo.py github --owner YOUR_OWNER --repo YOUR_REPO --pr 1 --allow-network`. Adapter chỉ lấy file diff; không tự chạy code PR và không tự submit review. Giới hạn kết quả, timeout, xử lý lỗi HTTP. Chưa có sandbox thực thi code không tin cậy; không dùng Docker mẫu như một sandbox.

## Job API / Redis / Qdrant server: Bài 20, 38–43
Tạo token local ngẫu nhiên với `python -c "import secrets; print(secrets.token_urlsafe(32))"`, lưu LOCAL_DEMO_TOKEN trong shell. Trên Linux/macOS export, Windows dùng $env:LOCAL_DEMO_TOKEN. Docker Desktop/Engine và Compose phải được cài.
```bash
docker compose -f infra/compose.integration.yaml up --build
```
Mở http://127.0.0.1:8000/docs, dùng header Authorization: Bearer <token>, Idempotency-Key: uuid-mới; POST /runs với {"question":"test"}. GET /runs/{id}; /events là SSE snapshot (kết nối lại để lấy trạng thái mới). Worker tạo đáp án fixture. Redis và Qdrant bind localhost; không expose public. Đặt REDIS_URL, chạy `python live_demo.py redis --allow-network` để PING; chạy `python integrations/redis_server_demo.py` để kiểm tra TTL/cách ly/quota trên Redis test riêng. Có thể chạy riêng API/worker không Docker bằng `python -m uvicorn --app-dir integrations job_api:from_env --factory --host 127.0.0.1 --port 8000` và `python integrations/worker.py` ở hai terminal, dùng cùng JOB_DB. Redis limiter chỉ được bật khi có REDIS_URL. Chưa có worker lease/reclaim, JWT/OIDC, TLS, distributed tracing/queue production. Không deploy demo này ra Internet.

## Langfuse: Bài 18
SDK 5.4.0 có xung đột protobuf với AutoGen. Tạo môi trường Python 3.12 riêng:
```powershell
py -3.12 -m venv .venv-langfuse
.\.venv-langfuse\Scripts\python.exe -m pip install -r requirements-langfuse.txt
.\.venv-langfuse\Scripts\python.exe -m pip check
```
Linux/macOS dùng python3.12 -m venv và .venv-langfuse/bin/python. Đặt LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_HOST theo project riêng; chạy python của môi trường Langfuse với `live_demo.py langfuse --allow-network`. Demo ghi observation fixture, không raw prompt/secret. Sau đó kiểm tra dashboard. Lần audit xác nhận SDK import/observation khi tracing disabled và OTel local thật, chưa xác nhận dashboard cloud.

## Nâng cấp từ lab thành project
Tạo baseline độc lập, phân tách dev/test, benchmark real data, kiểm tra trích dẫn và time/cost. RAG evaluation ở B36 dùng Recall@k; RAGAS SDK và LLM judge trên dữ liệu thật là phần mở rộng cần tự cấu hình/chạy. B49 không dùng kết quả fixture để claim CV. Với job API, trước production thêm lease/retry recovery, token rotation, audit storage, TLS, queue chuyên dụng, healthcheck, integration test toàn stack có Redis/Qdrant server và auth đầy đủ.
