# Một vòng revision chính

Tác giả: author. Đầu vào draft-v1 khóa `8ccdd6e2c8069bb6680910344d5c3817623747746b97118630a5fa3b1912464e`, hai raw reviews thực tế. Output final-script.md là artifact mới. [Diff](review/revision.diff) cho toàn bộ thay đổi; không ghi đè draft/ledger/reviews.

1. **F006-IN-01 — sửa/thu hẹp claim, resolved trong final:** thay “gần hết phần dư” bằng khoản phải trả hãng Dũng và chi phí xe thay thế. Không còn tỷ lệ cước/biên tiền cần oracle chuyến riêng; không thêm số, đổi tháng thu hoặc vay cứu mô hình. Chương vẫn cho thấy xe bị khóa và chuyến sáng phải mua năng lực thay thế. Audit HOLD là bất định có thật ở draft, không bị gọi ngược thành PASS.
2. **F006-ED-01 — sửa, resolved trong final:** C9 gọi252triệu là tiền đã chuyển sang chi tiêu cá nhân, phần trả công/phần kết quả vốn chưa tách được. Không lấy việc đã tiêu làm lý do định nghĩa thu hồi vốn. Vốn góp480, rút252, quỹ sống giảm36, tiền công ty192,6, phải thu86, nợ60 giữ nguyên. Không suy lợi nhuận từ những stock này.
3. **F006-ED-02 — sửa, resolved trong final:** cắt lời chốt ở C3 về quyền tự quyết của Lan và ở C6 về tăng giấy tờ. Hành động đã đủ; không xóa thông tin pháp lý/tiền cần thiết hoặc câu kết tinh có chức năng.
4. **Author clarification:** nêu ngay đầu C3 loại xe thùng kín, tải hàng cho phép gần5tấn, đúng phạm vi brief/ledger đã có. Đây là lựa chọn hư cấu, không mức giá xe được khảo sát.
5. **Source-scope note:** thêm source-verification-addendum.md vì S08 dòng cũ chưa ghi phần Điều72–74 đã đọc trong continuation. Không đổi nguồn/read history cũ, không gọi audit truy cập bản gốc.

Giữ các strengths critic chỉ rõ: khảo sát người nhận; khách chọn riêng; thu tiền khác lãi; quyết định từ chối không làm khách sai; Dũng có quyền từ chối; đối xứng xe rỗng ở mở/kết; ambition mua xe thứ hai còn mở.

## Phạm vi hậu kiểm và giới hạn

Tác giả đọc diff, đọc liền final, đối chiếu các câu tiền/niên đại/luật với model và phạm vi nguồn; ledger bytes giữ nguyên. Không chạy thêm critic để tìm nhận xét thuận. Model công suất/chất lượng thực tế và đọc thành tiếng chưa được xác minh. Đoạn cuối vẫn có mật độ số tương đối cao; cần người dùng đọc/nghe để quyết định có nên rút thêm, không gọi việc này đã được kiểm chứng bằng văn bản.

Một nhập canonical audit bị utility từ chối vì `origins` chỉ nhận report G3; state không bị sửa ở action thất bại. Đã nhập lại HOLD với `audit_evidence` và locator raw audit, không đổi severity/materiality. Final file đã được chuẩn bị sau G3 PASS nhưng trước transition revision được ghi thành công; chỉ đăng ký final sau khi canonical HOLD đã có. Không tạo lịch sử giả cho action bị từ chối.
