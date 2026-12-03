# Một vòng sửa chính — FLAGSHIP-016

Tác giả `author` giữ toàn bộ ownership của draft và final. Draft v1 và raw hai reviewer bất biến. Final sửa C5/C8; các chương 1–4,6–7 giữ nguyên. Số tổng của ledger gốc không đổi; chi tiết lô mới nằm ở ledger-supplement.json, ghi rõ SIMULATION.

|Finding|Disposition và thay đổi|Hậu kiểm|
|---|---|---|
|A2-MIN-01 — cơ chế tồn kho chưa rõ|ACCEPTED. C5: trong lô40kg có10kg dành cho cà phê lọc, dự tính6tuần; cuối6 còn6kg; cuối7 loại4kg giá mua1,52triệu theo tiêu chuẩn cảm quan riêng của quán. Phân biệt mua dư theo cơ cấu với tổng quán vẫn bán được.|Subledger: dùng4 rồi2, loại4; toàn lô có30kgblend dùng18 rồi12. Kho/hao hụt là subset của ledger cũ, không cộng chi phí lần hai. Không biến6tuần thành hạn dùng phổ quát.|
|A2-MIN-02 — thiếu cầu nối thu–chi năm|ACCEPTED. C8 thêm74,65triệu dòng tiền hoạt động sau tiền hàng, vận hành và dự trữ, trước draw/capex; giữ lời kể làm tròn gần75triệu.|95+74,65−72−12=85,65triệu. Dùng purchases329,5, không consumed328,5. Kho tăng1triệu đã đi qua dòng mua; không cộng lại vào tiền.|
|A3-HOLD-01 — tiền khả dụng/khả năng chi trả vô điều kiện|ACCEPTED; thu hẹp claim thực. Bỏ “tiền có thể dùng…85triệu” và “không thiếu tiền ngay ngày mai”. C8 dùng số dư vận hành, nói phần thuế vượt dự trữ còn làm giảm số dư; chưa chốt phần có thể dùng.|Không thêm thuế suất, khoản vay hoặc receipt nộp thuế giả. 24triệu chỉ là reserve. Đọc lại C8 và câu phụ thuộc C5; C5 chỉ nói tiền hàng/thuê/công trong mô hình, không mọi nghĩa vụ. Hậu kiểm final bởi tác giả, không giả reviewer đã đọc final.|

Các điểm giữ: mở bằng ly bỏ lại; thử mẫu bị lệch; Vy muốn học và có quyền làm món; Hòa đổi lịch không tự quay lại; Thành từ chối nhận hàng; buổi uống nhỏ không cứu cả năm; kết nghe người mua nói hết. Không đổi số tiền cũ để đạt kết quả thuận lợi.

## Giới hạn và mức sửa

Chỉ một vòng targeted revision; phần polish chronology C5 nằm cùng vòng. Không thêm plot/subplot, không chạy lại reviewer để xin verdict đẹp. Final có thêm mốc hạt và cầu nối tiền nên cần kiểm số/chronology mới. Tác giả đọc toàn final sau sửa; critic/A3 chỉ đọc draft. Thời lượng vẫn ước tính, chưa có người đọc/nghe.

Hai lỗi thao tác hồ sơ được utility chặn trước khi cấp verdict: G1 lần nhập đầu thiếu trường `domain` (lưu assessment-v2 để bổ sung); canonical HOLD lần nhập đầu chưa có origin liên kết G3 của A3 (đã thêm chính report full-read độc lập rồi import, giữ cả hai review). Không sửa foundation để bỏ kiểm và không coi các thao tác bị từ chối là đã đạt gate.
