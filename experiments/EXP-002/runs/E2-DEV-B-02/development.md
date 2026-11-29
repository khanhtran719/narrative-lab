# Development — E2-DEV-B-02

## World rules và trạng thái đầu

SIMULATION: tiệm của Hạnh có một máy giặt, một máy sấy; tối đa 6 kg/mẻ, đơn thường tối đa 5 kg. Xử lý riêng từng chủ, không ghép chỉ để đủ tải. Hạnh muốn tự sống bằng tiệm và giữ con gái Thư ở gần; Thư muốn nhận việc riêng, không muốn công phụ giúp bị coi là nghĩa vụ vô hạn. Mẹ con thương nhau nhưng tránh nói về lao động.

Nền tham khảo: L02/L-S02 HKS1.5 E2–E3, P3–P13: kiểm/đếm/phân loại và kiểm kết quả; L05/L-S02 E3/E4: hồ sơ, thanh toán, giao trả; L07–L09 là INTERPRETATION, không khảo sát tiệm nhỏ. L10/L-S06 phần đầu/Lưu ý chỉ hỗ trợ bảo trì phù hợp model. Không dùng nguồn để khẳng định hiệu quả kinh doanh hoặc tâm lý.

## Trigger, lựa chọn và hệ quả

Thư báo nhận việc thứ hai; Hạnh tiếp tục hứa giờ theo lịch có hai người. Một áo đã ghi vết bẩn cần xử lý bổ sung, trong khi khách khác cần trả trước buổi trưa. Hạnh có thể bỏ kiểm để giao, kéo con ở lại, hoặc liên lạc sửa lời hẹn và nhận phần mất mát. Chọn cách cuối; khách có quyền từ chối phương án, không nhất thiết cảm thông. Không hỏng máy, thất lạc hoặc cứu viện bất ngờ.

State transitions: giúp không định giờ → ranh giới được nói ra → Hạnh thử giữ lịch cũ → thiếu thời gian hoàn thiện/giao nhận lộ rõ → lời hứa được thương lượng lại → thử lịch một người, chưa biết đủ sống. Trade-off: giữ tiền và hình ảnh tháo vát hay giữ lời đúng nghĩa bằng thông tin thật và hoàn tiền. Thư giúp hết phần đã nhận nhưng không bỏ việc mới.

## Architecture và setup/payoff

Phiếu nhận ban đầu chỉ ghi tên Hạnh → cuối truyện ghi rõ ai chịu phần nào. Vết bẩn được khách xác nhận trước → xử lý bổ sung không phải lỗi bất ngờ. Túi chưa niêm phong → đồ đã ra máy chưa phải đơn hoàn thành. Giờ ra bến của Thư có từ đầu → cuối truyện mẹ tiễn đúng giờ, tương lai tiệm còn mở.

## Fiction ledger

F01: một máy mỗi loại; tải tối đa 6 kg/mẻ; giặt 50 phút, sấy 70 phút là giả định cho máy và đồ phù hợp; có handling riêng. Không công bố năng suất ngày.

F02: đơn thường ≤5 kg, 60 nghìn đồng/đơn; biến phí 18 nghìn đồng/đơn, gồm vật tư/nước/điện/bao; 42 nghìn = 60−18 là chênh lệch trước chi phí cố định và công, không lợi nhuận. Đơn Minh trả trước 60 nghìn, hoàn 60 nghìn; vật tư đã dùng không thu hồi. Không lập báo cáo lợi nhuận/vốn.

F03: thứ bảy nhận ba đơn thường; Thư đi chuyến 12 giờ, cần ra bến 11 giờ 30; thứ hai bắt đầu việc mới. Một đơn có hẹn 11 giờ, sửa sang buổi chiều, rồi hủy. Các mốc và mọi đời sống, thoại, khách, quan hệ đều hư cấu. Không có thời gian máy từng đơn được đo.
