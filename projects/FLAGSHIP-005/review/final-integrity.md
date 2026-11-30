# Final integrity — kiểm có phạm vi, do tác giả thực hiện

Đầu vào hiện hành: `final-script.md`, `ledger-final.json`; hash và phép tính thực chạy trong [final-verification.json](final-verification.json). Đây là hậu kiểm của `author`, không gọi là một reviewer final độc lập. Hai lượt độc lập trước đó đọc draft và giữ nguyên trong [critic](critic-raw.md), [audit](audit-raw.md).

|Claim / locator|Oracle và quan sát|Kết quả|
|---|---|---|
|C3 vốn390/góp300/dự phòng90, quỹ vận hành160|Ledger initial:300−110−12−18=160. Không dùng vải khách làm tài sản công ty.|PASS trong mô phỏng|
|C4 chi25 thiết bị|Câu final ghi quỹ vận hành có vốn ban đầu; không còn gọi toàn25 là tiền tích lũy mới. Ledger không thêm vốn hoặc vay.|PASS; IN03 HOLD đã sửa claim|
|C5 1200 chiếc sang7/2023; phát sinh12; phải thu50|Recognition tháng6 loại phần chưa nghiệm thu; event bridge thu65/chi110,8, cash215,6→169,8. Tiền ứng20 nằm trong35 đã thu cho phí tháng, không cộng hai lần.|PASS nội bộ; năng suất/đơn giá1200 chiếc không được kiểm thực địa|
|C7 đáy dưới70 và chi sắp tới|3/2024 cash69,4; labor65 gồm envelope chi người sử dụng lao động, thuê6 nằm trong overhead14. Câu nói phải so ngày thu/chi; không nói69,4 đủ mọi nghĩa vụ.|PASS; không xác nhận liquidity mỗi ngày|
|C7/C8 tiền công chủ10 từ1/2024|2 tháng6,16 tháng8,12 tháng10 →260. Bỏ mốc tăng sau giữa năm. Lý do đời sống được thêm đúng lúc yếu tiền, không đổi số để cứu nhân vật.|PASS; IN01 đã sửa|
|C8 quỹ tăng hơn40 trong ba tháng cuối|175,2−133,4=41,8; là tiền thực còn sau chi, có ảnh hưởng phải thu, không lợi nhuận.|PASS|
|C10 tổng tiền công260 và tiền công ty khoảng175|Ledger total260; cash175,2; còn AR30, thiết bị nguyên giá135, cọc12. Quỹ sống90+260−300=50. Không cộng tiền công vào vốn hoàn trả; không định giá thanh lý.|PASS trong phạm vi; lợi nhuận kế toán/kinh tế không xác định|
|Ranh giới hàng/tiền ở kết|Ledger final không còn câu “unpaid shipment”; có thể hết việc chờ giao/duyệt nhưng còn phí chưa được trả. Không xóa30 AR.|PASS; IN02 đã sửa|
|C2/C3/C8 ranh giới dịch vụ|Khách giao bán thành phẩm cắt sẵn; xưởng làm công may–hoàn thiện, không tự mua vải bán áo. S03/S07 và A01 hỗ trợ cơ chế; điều khoản do tác giả đặt.|PASS về phạm vi/nhất quán, không xác minh thị trường|
|C5 nhăn đường may, thử trên vật liệu/cách chia việc thật|S05/S06 hỗ trợ sự khác nhau của nguyên nhân; truyện không nêu một chỉnh máy chữa mọi lỗi. Bên kỹ thuật cùng xem, không quy chắc lỗi cho vật liệu hoặc một công nhân.|PASS về giới hạn factual; chưa được thợ thực tế hậu kiểm|
|C4→C5→C6→C7→C8|Mất slot sau sửa hàng vẫn làm mất đơn sau khi tiền đã về; việc lấp lịch chiếm buổi thử; đổi động cơ thưởng có người phản đối và chi phí. Phục hồi qua khách thử/giao lại, có người không mua.|PASS textual causality; không phải hiệu quả khán giả|
|Luật/thuế và bối cảnh|Không nêu thuế suất, lương tối thiểu, mức phạt, quyền ngừng việc hay claim công ty tuân thủ toàn bộ. Dự toán thuế/phí90 không phải số luật, final không công bố lợi nhuận sau thuế.|Chi tiết pháp lý NOT RUN; phạm vi claim đã thu hẹp, không HOLD vật chất trong plot hiện tại|

## Giới hạn còn nguyên

IN04 giữ NOT RUN: không có lịch trong ngày cho29 tháng. Không nâng cân đối tháng thành bằng chứng trả đúng hạn toàn hành trình. Các số dư/bảng lương là giả định của một câu chuyện, không hóa đơn hoặc data người làm. Không xác minh giá thị trường, khả năng thanh lý, sức mua hay tính khả thi đầu tư. S09 không là chứng nhận compliance. Không có phỏng vấn do lab thực hiện, lượt đọc đo hoặc phản ứng người nghe.

Review biên tập đã đọc10 chương trong context khác. Revision chỉ một vòng chính; recheck final dựa actual draft đã viết, toàn diff và những đoạn/đầu vào bị ảnh hưởng. Không có confirmed Critical hoặc material HOLD còn mở trong phạm vi final đã kiểm. G4 nội bộ không thay G5 của người dùng, không chứng nhận đạt xuất bản.

Chuẩn hóa finding “Medium” của auditor được công khai trong [revision log](../revision-log.md), không thay raw review. Sai lệch packet JSON/prose và đính chính số retrieval cũng nằm ở đó; không giả task runtime hoàn chỉnh.
