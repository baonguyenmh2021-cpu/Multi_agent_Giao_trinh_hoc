# P05 — Advanced RAG

**Thời lượng dự kiến:** 2 ngày. **Lead:** TV3 (luân phiên); cả 3 thành viên thực hiện.

**Deliverable:** Ingest, chunk, vector, hybrid, rerank, citations, eval.

**Gate:** 7 bài/người; retrieval test, quote/source đúng, abstain nếu thiếu nguồn.

## Đọc: giao_trinh_ngay5.docx

| Bài | Chủ đề | Source v3 | Lệnh | Bài nâng cấp (mỗi người tự làm) |
|---|---|---|---|---|
| B30 | Document Ingestion và Data Provenance | `integrations/retrieval.py` | `python run_lesson.py 30` | Ingest TXT/DOCX/PDF text tự tạo; kiểm tra metadata nguồn. |
| B31 | Chunking, Metadata và Index Version | `labs/ngay5.py; integrations/retrieval.py` | `python run_lesson.py 31` | So sánh 2 chunk size; kiểm tra overlap và invalid size. |
| B32 | Embedding, Vector DB và Semantic Search | `integrations/retrieval.py; integrations/dense_demo.py` | `python run_lesson.py 32` | Query Qdrant local; thử filter owner; dense download tùy chọn. |
| B33 | Hybrid Search và Fusion | `integrations/retrieval.py; labs/ngay5.py` | `python run_lesson.py 33` | So sánh lexical và vector trên 5 truy vấn mẫu bằng Recall@k. |
| B34 | Query Rewrite và Reranking | `labs/ngay5.py` | `python run_lesson.py 34` | Rerank 5 ứng viên; ghi thứ hạng trước/sau và lỗi. |
| B35 | Citation Grounding và Web Search | `integrations/retrieval.py; integrations/web_adapters.py` | `python run_lesson.py 35` | Xác minh từng quote/source ID; thử trích dẫn giả và từ chối. |
| B36 | RAG Evaluation và Mini-project | `labs/ngay5.py` | `python run_lesson.py 36` | Tạo bộ 5 query có gold passage, báo Recall@k và lỗi. |

## Nghiệm thu
- [ ] Bằng chứng cá nhân cho tất cả bài (hoặc checklist P00/P08).
- [ ] Reviewer khác tác giả; ghi PR/commit, command, kết quả, điểm còn thiếu.
- [ ] Cả 3 demo; cập nhật sheet V4 Review phase; chỉ qua phase khi đủ điều kiện.
