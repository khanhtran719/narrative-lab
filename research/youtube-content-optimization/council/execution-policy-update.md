# Điều chỉnh thực thi theo yêu cầu người dùng

Ngày 09/12/2026, người dùng yêu cầu chỉ chạy **một tiến trình Codex tại một thời điểm**, chờ tiến trình đó kết thúc và thu kết quả rồi mới bắt đầu lượt kế tiếp. Quy tắc này thay việc chạy song song trước đó cho phần còn lại của nghiên cứu. Lệnh đọc file, kiểm hash và phép tính của coordinator không khởi chạy thêm Codex.

Tại thời điểm yêu cầu, audit rubric và hai reviewer EXP-010 còn chạy. Coordinator gửi ngắt hai reviewer mới, giữ audit rubric. Các kết quả chưa hoàn tất không được dùng như review đã khóa. Lượt tiếp tục sẽ dùng context mới/ownership mới nếu cần, giữ lại mọi checkpoint cũ để truy nguyên.

Người dùng cho phép nâng model khi cần. Các lượt phán đoán tự sự hoặc audit tổng hợp tiếp theo ưu tiên yêu cầu gpt-6.2-astra/high nếu runtime hỗ trợ; không đổi model của lượt đang chạy. Model được yêu cầu khác với model thực phục vụ; chỉ xác nhận model thực khi có bằng chứng runtime. Không chỉnh global config.
