# FLAGSHIP-019 · Bàn giao D1 ngày 12/12/2026

**[Cho tôi gặp thợ Tín](draft-d1.md) · draft v1 · FROZEN**

SHA-256 `54dd7b02f993daf57180ac3a6ace356052e8cd36c9fc32df4409573ae63eddbc`

Sau [Stage A](stage-a-handover.md) ở `fd62bec`, chủ dự án giao viết và khóa D1. Một tác giả dùng S2 viết trọn sáu phần, ngôi hai theo Duy. Đầu vào giữ nguyên gồm [brief v2](brief-v2.json), [nghiên cứu F01–F07](research.md), [thiết kế N1–N6](story-design.md) và [mô hình M1–M5](economic-model.md). Phiên bản và mã băm đầu vào nằm trong [trạng thái dự án](project-state.json), mục `artifacts.draft.dependency_inputs`. Không thêm lượt nghiên cứu hoặc giao task.

**VERIFIED · Văn bản.** Tách từng phần ở đề mục cấp hai, đếm bằng `str.split()` riêng thân bài và thoại, bỏ tiêu đề, đề mục và lời ghi hư cấu. Sáu phần lần lượt có 628, 961, 966, 1.112, 801 và 623 đơn vị cách trắng. Tổng 5.091, hơn dự trù 191 đơn vị. Với giả định ban đầu 220–250 đơn vị/phút, ước tính 20,4–23,1 phút. Chưa đo bằng giọng đọc.

## Tự kiểm của tác giả

Các số dòng dưới đây trỏ vào D1 v1. Không có đánh giá độc lập. Bối cảnh, con người, lời thoại, hành vi khách và số tiền đều là **SIMULATION** như nhãn ở dòng 3.

- **Nghề và quyền biết, dòng 55–151.** Hai lần ra hàng đầu phố được tách theo tin nhắn. Tín hỏi về giờ đi lấy hoa. Chỉ sau khi chị Hạnh gọi lại và Tín kể, Duy mới biết hôm chở xô chị đã dùng xe mượn. Trước khi khóa đã sửa chi tiết tiết lộ sớm này. Khách đồng ý tiền công kiểm tra, chưa mua phụ tùng, cuộc gọi sau không được tính thêm lượt. Đối chiếu F01–F03.
- **VERIFIED · Số học, dòng 155–205, 259–269.** Tính lại bằng Python từ tám dòng giờ M2 và năm phương án M3. Mọi dòng đủ 160 giờ mỗi người trong bốn tuần. Kết quả sau lương và chi phí chung, trước công chủ và vốn của A, B1, B2, C, D lần lượt là 21,4 / 17,8 / 22,6 / 21,4 / 11,2 triệu đồng. Ở phương án mở, (112 − 40) × 0,15 − 12 − 4 × 0,60 = −3,60 triệu so với A trước khi lấp chỗ cũ. Thử bù 23, 24, 25 và 32 lượt được −0,15 / 0 / +0,15 / +1,20 triệu. Hai thợ đổi buổi giữ nguyên kết quả khi khách chấp nhận và cả hai bên đều kín. Chỉ kiểm quan hệ giữa các giả định. Không có cơ sở mới đã mở, chi phí cọc đã trả hay ước lượng lãi thực.
- **INTERPRETATION · Động cơ và hậu quả, dòng 211–383.** Tín biết mình có lựa chọn ngang lương. Khi chọn xe để giao, Duy giữ cả quyền gặp lại khách. Tín báo nghỉ đầu tháng Năm, khép việc và nhận đủ công trước khi sang tiệm Vinh. Thứ Sáu cuối tháng 5/2026 là 29/5, thứ Hai tiếp theo là 1/6, thứ Ba là 2/6. Duy phải từ chối một khách quen. Lựa chọn này khác việc Minh học giao quyền ở 018, theo đối chiếu trong thiết kế.
- **INTERPRETATION · Kết, dòng 7–37 và 385–441.** Duy từng muốn được người trong nghề gọi. Nay anh giới thiệu Tín với sự đồng ý của khách rồi để cô tự chọn chỗ bắt đầu câu chuyện. Đã bỏ chi tiết nhầm hai mẹ con đổi xe. Chưa có kết luận kỹ thuật, giao dịch tiếp, người thay hay lời hứa Tín trở về.

**STOP_AFTER_D1_FREEZE_BEFORE_S3**. Checkpoint `review` trong foundation đánh dấu D1 đã khóa, đang chờ chỉ đạo. Giữ nguyên tệp D1. G1/G2 PASS trong phạm vi Stage A, G3–G5 PENDING. Chưa chạy S3, S4, YCIEL, chưa lập gói chuyển liên lab hay viết D2. Không suy chất lượng tiếp nhận hoặc hiệu quả khán giả từ việc tự kiểm.
