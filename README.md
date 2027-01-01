# Multi-Agent Engineering — Giáo trình 7 ngày v3 (50 bài)

Bản v3 thay thế code thực hành v2 bằng source có test chạy được, thêm SDK thực, và phân biệt rõ fixture với dịch vụ thật. Giữ nguyên 50 chủ đề, bài tập, lộ trình 6 project. Đây là giáo trình thực hành, không phải 6 ứng dụng production đã hoàn chỉnh.

## 1. Khởi động (Python 3.12, chạy ở thư mục giải nén)

Windows PowerShell:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-core.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe run_lesson.py 1
```

Linux/macOS:
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-core.txt
python -m pytest -q
python run_lesson.py 1
```

Trên Windows, sau khi activate môi trường ảo, dùng các lệnh Python giống Linux/macOS. Nếu PowerShell chặn script activate, dùng trực tiếp đường dẫn python.exe như phía trên. Không cần API key khi chạy pytest. Có thể chạy từng bài từ 1 đến 50; ví dụ `python run_lesson.py 29` sẽ chạy kết nối MCP thật qua stdio. Không cài Langfuse vào môi trường core.

## 2. Đọc và học

- Bài 1–22: source trong `examples/`; tích hợp CrewAI/AutoGen, tracing trong `integrations/`.
- Bài 23–50: mở `labs/ngay4.py` đến `labs/ngay7.py`; các adapter/SDK thật nằm trong `integrations/`.
- Các DOCX trỏ đến file source hoàn chỉnh, test chính xác cho từng bài. Chạy test trước, tự làm bài tập, thay fixture bằng dữ liệu của chính bạn rồi chạy lại.
- `qa/audit_50.csv`, `qa/AUDIT_REPORT.md`, `qa/results.xml` là bằng chứng test; không phải tiến độ học của người dùng.
- Chạy mini-project offline: `python labs/mini_jobhunt.py`. Không ghi accuracy, cost, latency trên CV từ dữ liệu fixture.

## 3. Tích hợp ngoài mạng (opt in)

Xem **Huong_dan_tich_hop_thuc_te.md** cho từng dịch vụ, chỉ dùng key của bạn và biến môi trường. Không gửi tài liệu bí mật, mã nguồn công ty hoặc dữ liệu cá nhân vào dịch vụ demo. `.env.example` liệt kê biến, không chứa key. Live scripts không tự đọc .env; đặt biến trong shell/secret manager. Không có API cloud nào được xác nhận end-to-end trong lần audit.

## 4. Tài liệu và tùy chọn

- LiteLLM: https://docs.litellm.ai/
- LangGraph: https://docs.langchain.com/oss/python/langgraph/overview
- CrewAI: https://docs.crewai.com/
- AutoGen: https://github.com/microsoft/autogen — phiên bản được ghim để học framework legacy; dự án đã được lưu trữ, cân nhắc Microsoft Agent Framework cho dự án mới.
- MCP: https://github.com/modelcontextprotocol/python-sdk — ví dụ ghim SDK v1; v2 cần migration.
- Qdrant: https://qdrant.tech/documentation/
- Redis: https://redis.io/docs/latest/develop/clients/redis-py/
- RAGAS: https://docs.ragas.io/ (học thêm, chưa kiểm thử SDK RAGAS; bài 36 dùng metric retrieval riêng)
- FastAPI: https://fastapi.tiangolo.com/
- GitHub Actions: https://docs.github.com/actions

## 5. Điều kiện trước khi xây project CV

1. Pass test của bài và tự giải thích luồng state, tool permission, output schema.
2. Lấy dữ liệu được phép sử dụng, xác định baseline và tập đánh giá cố định.
3. Chạy ít nhất một provider thật; đo usage, lỗi, latency và budget thực.
4. Hoàn thành các tích hợp riêng của project; kiểm thử auth, isolation, concurrency, recovery.
5. Chỉ khi có kết quả đo mới cập nhật CV. Docker, CI, external API, production security phải được kiểm tra trên môi trường triển khai thật.
