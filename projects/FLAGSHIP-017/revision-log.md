# Vòng chỉnh sửa chính — FLAGSHIP-017

Ngày 04/12/2026. Một tác giả `author` sửa toàn bản; giữ nguyên [draft](draft-v1.md), ledger gốc và hai raw reviews. Bản cuối: [Một chiếc bánh cho đúng ngày](final-script.md). Đây là **targeted revision và author self-review trên final**, không phải lượt phản biện độc lập thứ hai. Hai reviewer độc lập chỉ đọc draft; không có human/practitioner validation.

## Disposition

|ID / mức gốc|Quyết định và thay đổi thực hiện|Kiểm sau sửa|
|---|---|---|
|A2-01 / Minor|ACCEPTED, addressed in final §6. Đơn xe buýt tháng chín có hai phương án cùng cỡ/cốt/nhân: dựng nổi 780 nghìn, vẽ 620 nghìn. Khách chọn phần có ý nghĩa với mình. Phân bổ thời gian hoàn thiện gần hai giờ so với ba phần tư giờ cho thấy công thay đổi cùng giá.|Đọc trọn cảnh: khác biệt là phạm vi trang trí, không hạ chất lượng cốt/nhân hoặc gọi chênh giá là lãi. Đơn bán 620 nghìn là tập con của doanh thu tháng chín đã có; [supplement](ledger-supplement.json) không cộng doanh thu lần hai. Các mức giá/giờ đều SIMULATION, không định mức thị trường.|
|A2-02 / Minor|ACCEPTED, addressed in final §5 và §7. Gọi tên brownie sô-cô-la, mặt có lớp vỏ mỏng, ruột mềm; cạnh khay còn khô ở lần thử. §7 trở lại đúng món khi Hân sửa cách chia phần.|Đọc hai cảnh: Hân có sản phẩm và vấn đề chất lượng riêng; giữ quyền tự thử và chịu trách nhiệm. Không bổ sung công thức, hạn dùng hoặc tuyên bố đã kiểm nghiệm.|
|A2-03 / Minor|ACCEPTED, addressed in final §4 và §8. Bỏ câu meta “Không có cảnh…” và lời chốt “Thứ bảy không dài thêm…”. Thay lời tổng kết về ngày hữu hạn ở §8 bằng mẫu mới lưu cạnh những mẫu chưa kịp thử từ hè; bỏ một câu bình về xấu hổ khi hỏi giá.|Đọc trọn final: vẫn rõ ai được giao đúng hẹn, ai phải đổi lịch; không cắt nghĩa vụ tiền ứng, vốn, thu nhập chủ. Giữ ảnh chiếc bánh đã cắt ở kết. Đây là nhận định văn bản, chưa có dữ liệu nghe.|
|A3-01 / Minor|ACCEPTED, clarified additively. [Ledger gốc](ledger.json) giữ nguyên để bảo toàn review. `ledger-supplement.json` định nghĩa rõ trường mang giá trị 77: dòng tiền sau chuyển dự trữ thuế **và sau loại tăng tiền ứng**, trước rút chủ. Dòng tiền thực cùng phạm vi trước điều chỉnh là 85.|Đối chiếu 85−72=13=97−84 và 77−72=5=89−84; không sửa giao dịch tháng hoặc kết của truyện. Receipt mới kiểm các cầu nối. Đây là sửa nhãn/phạm vi diễn giải, không sửa số liệu cũ để làm kết quả đẹp hơn.|

Không có confirmed Critical, Major hoặc material HOLD trong hai review draft. Bốn disposition trên là kết luận hậu kiểm của author; không gán thành sự đồng ý mới của reviewer.

## Hai điểm làm rõ cùng vòng sửa

- §5 dùng “Cuối tháng tám… mọi lần chốt tháng trước đó” thay cho khẳng định số dư thấp nhất không ghi độ phân giải. Ledger chỉ có mốc cuối tháng; không chứng minh thanh khoản từng ngày.
- Supplement ghi rõ nhóm đơn chưa giao cuối năm có giá trị 16 triệu, ứng 8 triệu theo **giả định tổng hợp 50% của chính nhóm đó**. Chính sách “typical 50%” trong ledger gốc không tự chứng minh tỷ lệ từng đơn. Không gọi 8 triệu còn lại của đơn chưa giao là doanh thu 2024.
- Sau khi thêm mốc đầu tháng chín cho đơn xe buýt, đổi “Tới tháng chín” ở đoạn Hân sang “Trong tháng ấy” để không kể như đã bước tới tháng chín lần thứ hai.

## Điều giữ lại và giới hạn

Giữ mở đầu ba khách cùng giờ nhận; năng lực bảy năm và điểm mù về công của Duyên; lựa chọn của Ngà; Hân không bị đào tạo thành bản sao chủ; lớp học bỏ lỡ; quyền từ chối bánh ngoài trời; vốn còn bị giữ, thu nhập thấp và kế hoạch nơi ở chưa thành. Không thêm khách cứu tiệm hoặc sửa lợi nhuận để có kết thuận lợi.

Nguyên nhân phục hồi vẫn là một chuỗi mô phỏng: thu hẹp tồn trưng bày, làm rõ phạm vi, đào tạo có chi phí, khách chấp nhận sản phẩm và phân lịch lạnh/giao. Không suy từ phép tính rằng mô hình tiệm thật sẽ thành công. Khảo sát giá/nhu cầu Tân Bình, fieldwork, kiểm pháp lý toàn diện, chứng nhận an toàn và đo đọc thực tế đều chưa làm.

Raw A3 dùng affected ID literal `[ledger]`; lúc nhập foundation coordinator chuẩn hóa thành `ledger` để trỏ artifact có thật. Raw JSON không bị sửa; chỉ mapping định danh, không thay finding/severity/verdict.

Hash và độ dài của bản final, lượng thay đổi so với draft và kiểm bảo toàn được lưu trong [verification](final-verification.json). Phạm vi kiểm nội dung từng nhóm nằm ở [final integrity](final-integrity.md).
