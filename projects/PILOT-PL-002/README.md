# PILOT-PL-002 — Ngày em đổi ca

**Bàn giao tạm ngày 04/12/2026: đã có toàn bản thảo, chưa hoàn tất pilot.** Hai lượt review độc lập đều gặp lỗi HTTP 429 và không trả báo cáo. Vì vậy, chưa có lượt sửa theo review hay bản cuối đạt G4. G1–G2 PASS theo đánh giá của tác giả; G3–G5 PENDING.

## Đọc tác phẩm

[Toàn bản thảo v1 — Ngày em đổi ca](draft-v1.md) có 11 phần, 5.727 đơn vị phân cách bằng khoảng trắng trong lời kể. Thời lượng ước tính **29,37 phút** ở tốc độ đã khóa trước khi viết là 195 đơn vị/phút; khoảng nhạy cảm 27,27–31,82 phút ở 210–180 đơn vị/phút. Chưa có lượt đọc/nghe đo thời gian.

Lan làm lễ tân ở Hạ Long, Hạnh làm tại nhà máy gần cha ở Bắc Ninh. Hai chị em có tham vọng nghề riêng; người cha tự quyết việc điều trị cùng bác sĩ và có những quan hệ, công việc ông muốn tiếp tục. Địa điểm cụ thể, cơ sở, nhân vật, thời kỳ, lịch và tiền là lựa chọn hư cấu của tác giả.

Hồ sơ hỗ trợ:

- [Brief đã chọn](brief-v2.json), [intake và ủy quyền](intake.md), [thiết kế câu chuyện](story-design.md).
- [Nghiên cứu dùng để viết](research/research-packet.md), [tám xuất xứ và phạm vi thực đọc](research/sources.json), [lịch sử tìm nguồn và lỗi truy cập](research/retrieval-ledger.md).
- [Tác giả tự kiểm claim và lịch](claim-and-chronology.md), [ledger mô phỏng](simulation-ledger.json), [số lượng và hash bản thảo](draft-metrics.json).

## Review bị chặn ở đâu

[Brief review](review/review-brief.md) và [packet toàn bản](review/packet.txt) đã được gửi vào hai phiên CLI mới, không kèm thiết kế, tổng hợp nguồn, kết luận của tác giả hay review cũ. Không gọi đây là double-blind hoặc review của người thật. Đây là nhiệm vụ S3 thông thường, không tạo custom role mới. CLI giữ cấu hình hiện có `gpt-6-astra` / `ultra`; danh tính model thực thi không có bằng chứng xác nhận.

| Lượt | Kết quả | Thời gian process |
|---|---|---|
| 1 | Exit 1, HTTP 429, không có báo cáo | 51,522 giây |
| 2 | Exit 1, HTTP 429, không có báo cáo | 11,264 giây |

Xem receipt [lượt 1](review/execution-1.json), [lượt 2](review/execution-2.json) và lỗi [lượt 1](review/failure-1.json), [lượt 2](review/failure-2.json). Mỗi lượt được đăng ký và dành trước 450 giây; tổng reservation là 900/1.800 giây, không hoàn lại hay đặt lại. Task `PL23-S3-01` đã được kết thúc điều phối sau hai thất bại; không còn process đang chạy.

[Operations log](review/operations-log.md) giữ cả lỗi kiểm đường dẫn ban đầu và ngoại lệ dòng trắng cuối packet đóng băng. [Checkpoint](review/checkpoint.json) ghi phần còn thiếu và giới hạn retry. Tự kiểm của tác giả không thay thế review độc lập.

## Kiểm tra và phần còn lại

[Verification](verification.json) ghi kết quả kiểm file, hash, schema, liên kết, lịch và số học mô phỏng. Phạm vi này không chứng minh chất lượng thẩm mỹ, khả năng nghe hoặc kết quả lâm sàng. Toàn bộ 1.255 file baseline và hai fingerprint cấu hình global được đối soát; không sửa runtime, skill hay artifact cũ. Hồ sơ nguồn chỉ lưu pointer và diễn giải, không tái phân phối toàn văn.

Phần còn lại là review toàn bản bằng một đường thực thi khả dụng và kế hoạch hợp lệ sau khi đã dùng hết hai lượt của nhiệm vụ này; sau đó tác giả sửa theo findings thật, S4 kiểm bản cuối hiện hành rồi bàn giao cho người thật. Không tạo task hoặc đổi tên output để đặt lại giới hạn retry. Chưa mở pilot 003, chưa push, xuất bản hoặc nhận G5 thay người dùng.
