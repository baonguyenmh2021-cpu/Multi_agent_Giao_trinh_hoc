# Quy trình học và review
- P00 chuẩn bị chung. Mỗi người tạo môi trường trên máy mình, chạy pip check + pytest, lưu kết quả đã ẩn key.
- P01–P07: toàn nhóm học cùng bài; từng người đọc, tự gõ lại, giải thích, bài nâng cấp, test happy/negative, tạo PR nhỏ.
- Lead phase luân phiên TV1 → TV2 → TV3, bắt đầu P00 ở TV1. Lead tổ chức thảo luận, không làm hộ. Reviewer của TV1 là TV2; TV2 là TV3; TV3 là TV1; đảo vòng ở phase lẻ. Không tự review.
- Với mỗi bài, tạo practice/TVx/Pnn/Bnn/report.md từ templates/LESSON_REPORT.md và đặt code/test cùng thư mục. Lệnh bài gốc là python run_lesson.py N. Test tự viết phải chạy độc lập, ghi rõ lệnh.
- Ghi commit/PR, kết quả thật vào sheet V4 150 bài. Khi PR được review, test PASS và đủ evidence mới đạt. Có lỗi? giữ FAIL và mở issue; không sửa log để giả PASS.
- Cuối phase, mỗi người nộp phase report từ template; nhóm demo, xét gate và ghi reviewer khác tác giả. Check tất cả bài và 3/3 review. Chỉ sang phase tiếp theo khi gate đạt.
- P08: một mini-project chung, 3 phần code độc lập, dùng jobhunt fixture sẵn; không nộp hồ sơ thật. Yêu cầu mỗi người giải thích luồng, chạy test, review PR người khác.
- Thư mục practice và repo public chỉ chứa dữ liệu tự tạo/được phép công khai. Log/model provider thật cần ẩn thông tin cá nhân. Workbook tiến độ lưu riêng.
