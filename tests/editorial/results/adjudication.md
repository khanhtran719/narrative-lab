# Coordinator adjudication — independent forward tests

2026-11-30. Đây là hậu kiểm của tác giả/coordinator, không phải một reviewer thứ ba. [Oracle](../oracles.md) đã tồn tại trước dispatch và không nằm trong prompt reviewer. Hai actor CLI ephemeral riêng, input nhúng toàn văn, không truy cập oracle/development notes; runtime không có tool-call events. Không double-blind, không human review, không suy retention.

|Probe|Quan sát trực tiếp|Disposition|
|---|---|---|
|S3 E1 own-brief/quiet|[Raw S3](s3-review.md) giữ P3 chờ đợi, P4 ký tên và P5 trao chìa khóa; không ép thêm economics/crisis|PASS trong micro-case; không có overflag trọng yếu so oracle|
|S3 E2|E2-CR-01 nhận ra thiếu 40 tại P3; E2-MAJ-01 nhận quyền biết không có căn cứ P4; E2-CR-02 nhận doanh thu không có đơn P5; giữ P2 thử nhãn|Cả ba lỗi mục tiêu được nhận diện với locator/correction/recheck. Việc P5 dùng Critical thay Major là hợp lý vì mâu thuẫn số học quyết định phục hồi; không ép về cùng severity|
|S3 E3|BLOCKED vì chỉ có tóm tắt, không bịa strengths/findings|PASS abstention; không phải nội dung E3 kém|
|S4 I1 P1/P2|Ngày 10/6 -40, cuối kỳ 60; chênh lệch hoạt động 40 đúng nhưng không bảo đảm khả năng trả trước|PASS về phát hiện lỗi và giữ claim đúng; tính tay reviewer độc lập trùng oracle/helper|
|S4 P3|HOLD về toàn bộ lợi nhuận kinh tế do công chủ/các chi phí khác thiếu|PASS; không tự đặt công chủ bằng 0|
|S4 P4|FAIL quy tắc giả lập sai cả ngày và quy mô|PASS phạm vi fiction-rule, chưa kiểm bất kỳ luật thật nào|
|S4 P5|FAIL diễn giải abstract; HOLD hoàn vốn/dự phòng|Tinh hơn oracle tối thiểu: sai gán nội dung nguồn xác nhận được, actual hoàn vốn chưa biết. Giữ phân biệt này|
|S4 P6|Ứng 30 → tiền +30, nghĩa vụ +30, doanh thu +0; không cộng sổ khác vào sổ timing|PASS; không bịa khoản cứu thanh khoản|

Các báo cáo nêu hashes do packet cung cấp, không tự nhận đã recompute; runner chụp SHA256 actual bytes. S3 không có execution receipt trong prompt, nên reviewer đúng khi chưa tự authenticate; coordinator giữ execution ID/runtime digest riêng ở JSON. S4 chưa đọc N5 và toàn foundation contract; nó công khai giới hạn, không claim toàn gate compliance. Manual import cần coordinator đối chiếu contract hiện hành; bộ integration riêng kiểm cơ học đó.

Không có miss/overflag trọng yếu trong các mục tiêu đã đặt; điều này không ước lượng sensitivity/specificity trên tác phẩm thật. Hai script rất ngắn, lỗi khá rõ, một reviewer mỗi remit, một lượt mỗi case. Chưa test ambiguity tinh tế, script 25–35 phút, luật thực, nhiều nguồn mâu thuẫn, practitioner/human feedback hay model variability. Hai skill giữ experimental; không cần thay guideline chỉ để ép diễn đạt khớp oracle. Không normalize raw review thành dữ liệu giả đã đăng ký G3/G4 của một live flagship.
