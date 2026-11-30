# Một vòng revision chính

Tác giả `author`. Draft và ledger gốc giữ nguyên. Final ở [final-script.md](final-script.md), mô hình hiện hành ở [ledger-final.json](ledger-final.json). Review là hai lượt AI độc lập thực sự, không người thật: [critic raw](review/critic-raw.md), [audit raw](review/audit-raw.md); receipts tương ứng trong `review/`.

|Finding|Quyết định và bằng chứng sửa|Hậu kiểm|
|---|---|---|
|F005-ED-01 Major — thiếu mẫu số của sức ép tiền|Nhận. C7 đặt quỹ cuối3/2024 dưới70 cạnh chi lao động65 và thuê6; không khẳng định biết mọi ngày thu. C8 nêu tăng quỹ hơn40 trong quý cuối, sau các khoản đã chi.|69,4 tại3/2024; breakdown thuê6 trong overhead14; 175,2−133,4=41,8 cho Q4. Không gọi đây là lợi nhuận.|
|F005-ED-02 Minor — lời bình như giải trình|Nhận. Cắt câu phòng vệ ở C4, giới hạn vĩ mô dư ở C6, câu suy rộng chuyến đi ở C9. Giữ các phân biệt tiền thiết yếu.|Quyết định sai vẫn có nguyên nhân; phát biểu thị trường chỉ về đơn Liên đang hỏi; Hòa còn việc phải chờ.|
|F005-IN-01 Major — mốc tăng tiền công chủ|Nhận. C7 ghi rõ từ1/2024, trước đáy3/2024; lý do là ngừng lấy quỹ sống bù liên tục, không giả là phần thưởng khi đã hồi phục. C8 không còn tăng muộn.|2×6 +16×8 +12×10=260; tổng tiền chủ và quỹ sống không đổi.|
|F005-IN-02 — unpaid/unaccepted|Nhận. `ledger-final.json` nói không còn việc chờ giao/nghiệm thu ở snapshot cuối; vẫn30 phí đã nghiệm thu chưa thanh toán.|Không xóa phải thu. Raw auditor dùng severity “Medium” ngoài schema; chuẩn hóa **Minor**, vì lỗi diễn đạt được đối chiếu rõ, không thay giá trị. Giữ raw.|
|F005-IN-03 material HOLD — nguồn mua thiết bị|Nhận và sửa. C4 dùng “quỹ vận hành vẫn còn cả vốn… ban đầu”, bỏ ý25 được tạo hoàn toàn từ dòng tiền tích lũy.|Vốn đủ, không góp mới; cuối9/2022 cash154,8; trước capex tháng10 trên cầu nối cấp tháng168, nên không gọi25 toàn là vốn mới kiếm. Raw “Medium” chuẩn hóa **Major** để giữ mức material HOLD; chỉ giải phóng sau kiểm câu final.|
|F005-IN-04 — thanh khoản từng ngày khác tháng6|Giữ **NOT RUN/acknowledged**, không hạ thành PASS. Không có khẳng định toàn30 tháng đã kiểm đúng hạn hằng ngày. C7 nói rõ cần so ngày thu và ngày chi.|Không thêm vay hoặc dời tiền để cứu số. Kiểm tháng không chứng minh ngày; đây là giới hạn bàn giao. Chuẩn hóa “Medium” thành Minor về phạm vi kiểm, không biến thành finding lỗi đã xác nhận.|

Các điểm bảo vệ: thử có trả phí; Liên quyết định chạy tiếp dù có tín hiệu lỗi; Thu thương lượng lợi ích của mình; Hòa có quyền giữ hàng; Nhi có đời sống riêng; đề nghị giữ công suất cuối truyện chưa ngã ngũ. Không thay engine, không thêm một khách cứu xưởng, không tối ưu tổng điểm.

Bổ sung nhỏ trong cùng vòng: C3 gọi6 triệu là mức tác giả đặt cho tiền công chủ, không khoản tiền mặt duy nhất còn lại; C6 sửa nhịp gửi mẫu để không vừa nói đã gửi vừa nói chưa gửi. Ledger bổ sung phân rã overhead cho con số thuê6, không thay bất kỳ số tổng hoặc ngày nào. Thời lượng tính lại sau sửa bằng estimator cố định, không có đọc đo.

## Sai lệch điều phối được giữ công khai

Hai task đã `add_task` và `start` thành công trước dispatch,450 giây/lượt,900/1800 reservation. Cả hai process hoàn thành. Packet có toàn draft và toàn brief văn bản, nhưng thiếu bản JSON brief được task khai FULL. Vì vậy task được kết thúc **PARTIAL rồi CANCELLED**, không tạo acceptance receipt giả cho contract hoàn chỉnh. Tác giả đã đối chiếu nội dung JSON với brief văn bản: không thiếu ràng buộc nội dung ảnh hưởng verdict. G3 chỉ nhận bằng chứng đã đọc actual script + own prose brief; không gọi đây là end-to-end runtime không sai lệch. Không lặp full review chỉ để đổi nhãn task.

## Đính chính metadata truy xuất

`source-register.md` đã khóa có đếm dư một call trong lượt tiếp tục. Thực tế nhìn thấy4 calls web gồm1 lỗi route; tính giữ trần thận trọng20 lượt kế thừa +4=24/36, không phải telemetry chính xác cho toàn lịch sử. Con số25 trong bản gốc là khoản tính dư, không nguồn mới. Không có nguồn giả được thêm để đạt ngưỡng. Giữ bản gốc và đính chính ở đây để không sửa hash hồi tố.
