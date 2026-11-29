# Development — E3-R2-01

## World rules và initial state
SIMULATION: tiệm của bà Mai; con gái Vy thử tiếp quản để mẹ đi thăm chị ở xa, đồng thời tìm việc sau khi hợp đồng cũ kết thúc. Mai muốn rời tiệm vài ngày nhưng sợ mất chỗ đứng. Vy muốn được giao quyền thật, không làm người đứng quầy hộ mẹ. Quy trình nhận–xử lý–kiểm–trả và nhu cầu phân biệt đồ dựa L01–L02, L05–L08; giới hạn chuẩn lưu trú/hướng dẫn Mỹ giữ nguyên. Không khái quát thị trường.

## Resources, trigger, alternatives, trade-offs
Một người trực chính, mẹ phụ tự nguyện trước chuyến đi; một máy giặt và một máy sấy. Trigger: đề nghị nhận đồ gom từ một nhà trọ, giá thấp hơn đổi lấy việc lấy/giao tập trung. Vy có thể nhận nguyên điều kiện, bỏ đề nghị, hoặc thử một lượt nhỏ rồi thương lượng. Chọn thử. Lợi ích giảm giao dịch ngoài quầy đổi lấy yêu cầu nhận dạng nhiều chủ và thời gian kiểm/giao. Mai làm hộ phần này khiến phép thử lao động sai lệch; không có máy hỏng, mất đồ hay người xấu.

## State transitions, architecture, setup/payoff
Tự tin về số đơn → phát hiện “đã xong” khác “đã trả” → nhận ra công mẹ chưa tính → cùng kiểm lại → thử điều khoản mới nhưng chưa có khách chấp thuận. Setup: Mai nhớ người bằng đồ; Vy muốn ghi bằng tên. Payoff: nhãn nhận dạng được hai người cùng thống nhất, mẹ vẫn có chuyên môn nhưng không còn đứng ngoài bảng việc. Ending: chuyến đi diễn ra; hợp đồng chưa ký, quyền điều hành đã có một phép thử thật.

## Fiction ledger
F01: chuyến đi ba ngày; trial trước chuyến đi; không mô tả vận chuyển thực tế. F02: một máy mỗi loại, tối đa sáu kg/mẻ; giặt năm mươi phút, sấy bảy mươi phút theo thiết lập hư cấu; chỉ xử lý đồ phù hợp, từng đơn không quá năm kg. F03: đơn lẻ sáu mươi nghìn đồng; biến phí mười tám nghìn/đơn gộp điện, nước, vật tư, bao gói. F04: thử bốn đơn nhà trọ, bốn mươi lăm nghìn/đơn; thu một trăm tám mươi nghìn, biến phí bảy mươi hai nghìn, chênh một trăm lẻ tám nghìn trước thuê, công và chi phí khác; không gọi lợi nhuận. F05: trial có hai đơn lẻ, sáu mẻ riêng; buổi làm từ bảy giờ đến chiều, đủ cho sáu chu trình sấy và handling; mẹ làm thêm bốn mươi phút ghi nhận/gấp/đối chiếu, không coi miễn phí. F06: hẹn giao bốn giờ chiều; đổi quy trình tiếp nhận ở lần kế tiếp chưa xảy ra. Không dùng bảng lợi nhuận tháng hay số liệu đầu tư.

## Self-check / revision
Initial dưới length (1855); dùng một revision để làm rõ quyền thử việc, lao động người gom và phương án nếu thương lượng thất bại. Không đổi số tiền/lịch máy. Final là bản sao revision. Kiểm whitespace, phép tính, lịch sáu mẻ và chuỗi nhận dạng; chưa có review độc lập.
