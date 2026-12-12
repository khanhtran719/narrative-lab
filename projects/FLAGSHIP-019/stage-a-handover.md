# FLAGSHIP-019 · Bàn giao Stage A ngày 12/12/2026

**READY_FOR_FIRST_DRAFT · Cho tôi gặp thợ Tín**

[Đọc thiết kế sáu nhịp](story-design.md) · [Xem mô hình](economic-model.md) · [Tra nguồn và giới hạn](research.md) · [Brief gốc đang áp dụng](brief-v2.json)

Duy muốn trở thành người những tiệm khác gọi khi bí. Anh tính mở thêm một tiệm cho Tín đứng, để mình rảnh tay theo các ca khó. Điều Tín muốn lại là một buổi mỗi tuần được tự theo chính những ca ấy, kể cả lúc xe quay lại. Hai người từng đổi buổi thành công. Khi Duy từ chối biến việc đó thành lịch cố định, Tín chọn sang làm cho Vinh. Đến lượt cần người hỏi nghề, Duy phải gọi sang tiệm Vinh xin gặp Tín.

**Khuyến nghị giữ đoạn mặc cả ở N4.** Một cơ sở mới có thể đông mà cả hai nơi cộng lại vẫn hụt. Mặt khác, phương án chia buổi trong cùng tiệm có thể giữ nguyên kết quả nếu khách chịu đổi người. Duy có một lối ra mà anh không muốn chọn. Đây là chỗ câu chuyện tách khỏi hành trình tập giao việc của Minh ở 018. Đừng giải cứu Duy bằng việc Tín trở về hay cho tiệm mới thất bại để chứng minh anh đúng.

Hà Nội, tháng Ba đến tháng Sáu 2026, hai khu dân cư giả định, tên nhân vật, giá, lịch và kết cục do tác giả chọn. Dự kiến khoảng 22 phút, 4.900 đơn vị cách trắng. Chưa có văn bản D1 hay thời lượng đo. Không có dữ liệu hiệu quả người nghe.

## Kiểm tra và giới hạn

- [G1](evidence/g1-stage-a.json) PASS cho Q1–Q5 ở cấp cơ chế. Q6 giới hạn vào các lựa chọn của khách và cung ứng. Q7 không có kết luận pháp lý hoặc chỉ dẫn sửa xe. Không có khảo sát tại tiệm hoặc đối chiếu trực tiếp với thợ. Nếu thêm claim trọng yếu hoặc cần 25–35 phút, mở lại G1.
- [G2](evidence/g2-stage-a.json) PASS cho thiết kế. Tác giả tự đối chiếu nhân quả, lịch biết việc và đoạn liên quan của D2 đã duyệt của 018. Tính lại tám dòng giờ, năm tình huống, kiểm hai phía của ngưỡng 24 lượt lấp lại ở tiệm cũ. Số đầu vào đều là mô phỏng. Mốc 24 lượt này độc lập với hạn mức tìm nguồn. Không kết luận lãi, thu nhập hay hoàn vốn.
- G3–G5 PENDING. Không review độc lập, không chấm điểm kịch bản. Hai đánh giá trên là tự kiểm của tác giả. Hạn chế đáng giữ khi viết là không biến việc khách hỏi tên thành doanh số, không cho cả hai thợ biết điều chưa được người dùng xe kể.

## Tiếp nối và nguồn lực

- Đối chiếu master task ở phiên 01a259d8-819e-7923-91c7-5d170ef3f36f và yêu cầu kiểm tra lại bị ngắt. Tiếp tục trực tiếp theo yêu cầu ở phiên hiện tại, không tạo cuộc trò chuyện khác hoặc chạy song song. Baseline NarrativeLab 8221a63, chỉ thư mục 019 chưa theo dõi, đã khởi tạo ở revision 4. Giữ ID và các bản brief. Không có task foundation đang chạy khi tiếp nhận. Commit 01c6eac giữ nguyên mốc này, 57638d3 ghi nghiên cứu và G1.
- [Nhật ký truy xuất](retrieval-log.json) giữ R01–R06, kể cả lượt không thực thi. Chủ dự án yêu cầu thử lại nhiều lần, không tăng trần. R07 web.run vẫn lỗi 404, R08 trình duyệt tích hợp đã trả kết quả, không biết nguyên nhân thay đổi quyền. Mốc 8 chưa có bài đọc, mốc 16 có 4 bài từ 3 nhóm. Dừng ở 23/24 với 8 bài từ 7 nhóm, 8 truy vấn tìm được kết quả, 7 lượt lỗi hoặc không thực thi. Hai bài Dân trí tính một nhóm. Tránh tìm thêm giá và mở lại các trang hãng đã được ghi rõ phạm vi trong hồ sơ cũ.
- Một Codex thực hiện nối tiếp S1 narrative-industry-research và S2 narrative-journey-writing trong hồ sơ Standard. Không giao task, dự toán dành cho task được giao vẫn còn 1.200 giây. Không có thống kê đầy đủ về thời gian thực thi, token hay chi phí. Không suy tiết kiệm so với 018. Giữ KEEP_CURRENT_SYSTEM.

## Điểm dừng giữa hai lab

**STOP_AFTER_D1_FREEZE_BEFORE_S3**

Giữ [trạng thái](project-state.json) ở architecture. Hành động WRITE_AND_FREEZE_DRAFT do resume đề xuất là bước kỹ thuật tiếp theo khi chủ dự án giao viết D1. Khi đó chỉ viết, tự kiểm và khóa bản thật, rồi dừng trước S3, YCIEL, D2 và G3–G5. Không có vướng mắc nào khác cần chủ dự án giải quyết trong Stage A.

YCIEL ở 10f800b, thư mục sạch khi kiểm tra, chỉ đọc trạng thái. R2 đợi D1 thật. Chưa làm gói bàn giao D1, chưa có mã băm kịch bản, chưa chạy prepare/collect/report. 018 vẫn là tác phẩm đã nghiệm thu không sử dụng YCIEL. Không thay hệ thống, không xuất bản, không push.
