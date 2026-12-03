# Thiết kế — tiệm bánh và những giờ giao

Tựa làm việc: **Một chiếc bánh cho đúng ngày**. Một author giữ toàn bản. G1 đã ghi trước file này. Trọng tâm không là mất khách lớn/công nợ rồi được cứu: bếp nhận tiền trước vẫn có thể bán thời gian quá rẻ, tủ đầy bánh không đồng nghĩa đã có người mua.

Duyên đã làm bánh bảy năm, nghỉ việc sau bàn giao cuối 2023; vốn tích lũy và phạm vi trong ledger. Muốn tự chọn sản phẩm thay vì chỉ làm mẫu của cửa hàng khác, nhưng chưa biết rằng quyền cho khách chọn vô hạn có thể lấy mất quyền chọn giờ làm của mình. Hân là thợ phụ có nền tảng, muốn làm nhân/cốt tốt và có ngày nghỉ đã chốt, không mặc định muốn làm bản sao Duyên. Chị Ngà đặt cho sinh nhật mẹ, ưu tiên cắt ăn chung và giờ nhà có mặt; chú Lâm muốn mua ngay một bánh nhỏ, không có nghĩa thích nghe thiết kế. Người vận chuyển có tuyến và điều kiện riêng. Không ai có nhiệm vụ đến dạy đạo lý.

## Architecture và causal dependencies

|Chương / thời gian / khoảng units|Chức năng và quyết định|Hệ quả giữ lại / kiến thức|
|---|---|---|
|1 Ba giờ nhận bánh / tháng4 mở rồi lùi cuối2023 /700|Đơn nhận trước cùng một thứ bảy; thiết lập nghề và lý do muốn một tiệm mang dấu tay mình.|Calendar là tài sản hữu hạn; công nghệ nướng không giải quyết tay hoàn thiện. Hook hứa sẽ hiểu giá của một lời “được”.|
|2 Một ô kính phải trả tiền / chuẩn bị2023–tháng1 /750|Thử sản phẩm có trả tiền; lựa chọn mặt bằng khu dân cư và bán sẵn cạnh đặt trước.|Mẫu quen không đại diện mọi khách; đầu tư lạnh/vệ sinh, vốn tiền mặt còn84. Không cần đọc đủ ledger.|
|3 Những cái bánh chưa có tên / tháng1–3 /700|Bánh trưng bày có ngày hết thời gian bán; nhận ra dịp của người mua quan trọng hơn ảnh đông khách.|Giảm lượng làm, giữ chất lượng; tiền ứng khác doanh thu; khách mua một lần/năm khiến cần tìm khách liên tục.|
|4 Tám chiếc trước năm giờ / tháng4–5 /850|Ba thiết kế riêng, năm mẫu quen cùng hạn; công nhắn sửa mẫu chưa vào giá. Khách cho đổi khung giao, có người chọn tiệm khác từ trước khi chốt.|Tính cả công tùy biến; Hân học phần nghề cụ thể, không phép màu phân quyền. Giá điều chỉnh làm mất một số khách, không vừa đẹp vừa rẻ mãi.|
|5 Khoảng trống giữa hai cuối tuần / tháng6–8 /750|Nắng/mưa và sinh hoạt người mua; thử bán lát ngày thường, phát hiện cạnh tranh cả bữa xế thay thế. Hân đề nghị nhận mẻ nhân/cốt theo tiêu chuẩn.|Tiệm không đủ cầu để nuôi mọi ý tưởng; giới hạn nhận/giữ lạnh và giờ làm tiếp tục. Cảnh thuận/công thành có chỗ, không disaster cascade.|
|6 Một mẫu, nhiều dịp / tháng9–10 /750|Cho tùy biến trong nền bánh đã thử; khách kiểm điều kiện giao/giữ; chuẩn bị lễ với đơn đặt thật, không sản xuất theo likes.|Bớt nhắn qua lại nhưng vẫn giữ chữ/tên và chi tiết cá nhân; tăng ca hỗ trợ có chi phí, không nhân đôi năng suất miễn phí.|
|7 Chiếc bánh tiệm không nhận / tháng11 /650|Một đơn đẹp nhưng giới hạn hành trình/bảo quản hoặc yêu cầu cấu trúc không hợp bếp. Duyên có đủ tay nghề để hiểu lý do cần từ chối.|Quyền chọn sản phẩm có giá; giữ nguyên tắc nhưng không giả mọi khách quay lại. Hân có thành quả riêng.|
|8 Đúng ngày / tháng12 /700|Đối chiếu thu nhập/công/vốn và hoàn thành một lựa chọn nhỏ có nội dung; bánh cho gia đình được cắt, không chỉ đứng trong ảnh.|Kết có tương lai chưa bảo đảm; không hứa sinh lời/hoàn vốn. Tổng kết tiền ở trước cảnh kết, không đọc toàn bảng.|

Dự kiến 5.850 units, 23,4–26,6 phút ở 220–250 units/phút. Các chương không là tám bài giảng: tủ lạnh/cấu phần từ C2 tạo giới hạn C4/C6; đơn làm mẫu ở C3 kéo nhận riêng C4; C4 mất slack khiến C5 giảm ca bán; thử nghiệm C5 tạo lựa chọn C6; từ chối C7 bảo vệ năng lực thật trong C8. Bỏ cảnh người mua không chọn sẽ làm kết phục hồi thiếu căn cứ; bỏ một câu giải thích sau cảnh đủ rõ thì nên cắt.

## Financial and operating assumptions

Ledger native JSON, đơn vị triệu VND. 12 mốc tháng đủ phạm vi vì truyện không khẳng định hụt tiền đúng một ngày. Không tạo cơn thiếu thanh khoản rồi dùng tổng tháng chứng minh cứu được. Capital300 + personal80 = savings380. Setup210 + inventory6 + cash84 =300. Có khoản cọc28, không coi đã mất hoặc chắc chắn thu lại. Bánh đặt được trả đủ khi nhận; ứng cuối kỳ theo dõi như nghĩa vụ. Dự trữ thuế48 cả năm chưa xác lập nghĩa vụ; không gọi là thuế đã nộp. Lợi nhuận kinh tế/hoàn vốn/giá thanh lý không được kết luận.

Chi phí vật liệu đã bao gồm thử và bỏ; không trừ waste hai lần. Thợ phụ và bán hàng hỗ trợ theo ca, chủ chịu phần công chưa định giá. Cuối năm giữ8 tiền ứng cho16 giá trị đơn chưa giao, bên cạnh dự trữ thuế. Không dùng lượng ứng như “tiền lãi”. Hồi phục bằng đơn đã nhận/giao và mẫu có quy trình, không đơn hàng doanh nghiệp cứu cả năm. Bánh nguyên tháng cao nhất148, bình quân dưới6/ngày nếu26 ngày; phân bố cao cuối tuần có phụ trợ đã tính, không nói150 bánh/ngày.

## Bounded similarity check

Đã đọc actual FLAGSHIP-016 C1–C3 và phần C4 tới trước mua lô hạt (final-script.md dòng1–155). Có motif chung người giỏi nghề mở tiệm và trả giá cho công chủ; không coi tên ngành khác là đủ khác. Khác biệt được chọn: mở ngay từ lời hứa cho dịp có hạn giao; tiền ứng/khách không mua hàng ngày; tùy biến tạo công sửa theo đơn; xung đột hai dòng bánh tranh không gian lạnh. Không dùng lại ly khách bỏ, đi đếm đường sáng, máy thứ hai, mua lô rẻ, khách đổi ca hoặc barista học máy. Không tuyên bố đã audit toàn portfolio hay đo originality. Các đoạn quiet được giữ khi làm rõ ngày người khác sống, không kết bằng sổ/chỗ ngồi trống.
