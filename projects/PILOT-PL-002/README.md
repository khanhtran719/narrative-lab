# PILOT-PL-002 — Ngày em đổi ca

**Bàn giao bản cuối ngày 04/12/2026: đã hoàn tất phần việc nội bộ của pilot.** Lượt review bổ sung được người dùng cho phép đã thành công; tác giả sửa một Minor ở C02 và tự kiểm bản cuối theo S4. **G1–G4 PASS trong phạm vi hồ sơ; G5 PENDING** chờ người dùng đọc và quyết định trên đúng phiên bản. [Bàn giao tạm trước đó](draft-handover.md) được giữ nguyên để truy vết hai lần thất bại.

## Đọc tác phẩm

[Bản cuối — Ngày em đổi ca](final-script.md) có 11 phần, **5.729 đơn vị phân cách bằng khoảng trắng** trong lời kể. Thời lượng ước tính **29,38 phút** ở tốc độ đã khóa trước khi viết là 195 đơn vị/phút; khoảng nhạy cảm **27,28–31,83 phút** ở 210–180 đơn vị/phút. Chưa có lượt đọc/nghe đo thời gian. SHA256: `292293b87c0ca7b82f3ead507f1c5277a80b441f77fe7ca4130cbf00b699f0c1`.

Lan làm lễ tân ở Hạ Long, Hạnh làm tại nhà máy gần cha ở Bắc Ninh. Hai chị em có tham vọng nghề riêng; người cha tự quyết việc điều trị cùng bác sĩ và có những quan hệ, công việc ông muốn tiếp tục. Địa điểm cụ thể, cơ sở, nhân vật, thời kỳ, lịch và tiền là lựa chọn hư cấu của tác giả.

Hồ sơ hỗ trợ:

- [Brief đã chọn](brief-v2.json), [intake và ủy quyền](intake.md), [thiết kế câu chuyện](story-design.md).
- [Nghiên cứu dùng để viết](research/research-packet.md), [tám xuất xứ và phạm vi thực đọc](research/sources.json), [lịch sử tìm nguồn và lỗi truy cập](research/retrieval-ledger.md).
- [Review độc lập toàn draft](review/raw-review-supplement.md), [quyết định sửa](revision-log.md), [diff](revision.diff).
- [S4 bản cuối](final-integrity.md), [ledger mô phỏng](simulation-ledger.json), [thời lượng và hash cuối](final-metrics.json).
- Lịch sử: [draft đóng băng](draft-v1.md), [tự kiểm draft](claim-and-chronology.md), [metrics draft](draft-metrics.json).

## Review và ngoại lệ đã thực hiện

[Brief review](review/review-brief.md) và [packet toàn bản](review/packet.txt) đã được gửi vào hai phiên CLI mới, không kèm thiết kế, tổng hợp nguồn, kết luận của tác giả hay review cũ. Không gọi đây là double-blind hoặc review của người thật. Đây là nhiệm vụ S3 thông thường, không tạo custom role mới. CLI giữ cấu hình hiện có `gpt-6-astra` / `ultra`; danh tính model thực thi không có bằng chứng xác nhận.

| Lượt | Kết quả | Thời gian process |
|---|---|---|
| 1 | Exit 1, HTTP 429, không có báo cáo | 51,522 giây |
| 2 | Exit 1, HTTP 429, không có báo cáo | 11,264 giây |
| Bổ sung được cho phép | Exit 0, đọc toàn C01–C11; 1 Minor, không xác lập Critical/Major/material HOLD từ packet | 239,991 giây |

Xem receipt [lượt 1](review/execution-1.json), [lượt 2](review/execution-2.json), [lượt bổ sung](review/execution-supplement.json), cùng lỗi [lượt 1](review/failure-1.json), [lượt 2](review/failure-2.json). Người dùng trả lời “Cho thêm 1 lượt, tối đa 450 giây” cho [ngoại lệ cụ thể](review/retry-exception-authorization.json). Đây là cùng công việc sau lineage đã hết hai lượt, không phải đổi tên để tự đặt lại giới hạn. Task cũ vẫn CANCELLED với hai FAILED attempts; supplemental task COMPLETE với đúng một attempt. Không còn task RUNNING và không được retry supplemental task.

Mỗi lượt dành trước 450 giây; tổng reservation **1.350/1.800 giây**, gồm nguyên 900 giây cũ. Tổng process thực đo 302,777 giây không được dùng để hoàn reservation. [Acceptance](review/task-acceptance-supplement.json) bind đúng input/output/attempt sau kiểm nội dung; [G3](review/g3-assessment.json) giữ findings và provenance. Cấu hình yêu cầu không thay đổi; serving model vẫn UNAVAILABLE.

[Operations log cũ](review/operations-log.md), [đối soát bổ sung](review/operations-supplement.md) và [checkpoint cũ](review/checkpoint.json) được giữ. [Checkpoint hiện hành](review/checkpoint-final.json) dừng tại human acceptance. Tác giả sửa nguồn biết của một chi tiết ở C02; [G4](g4-assessment.json) là self-recheck hiện hành, không independent final re-review.

## Kiểm tra và quyết định còn lại

[Verification bản cuối](verification-final.json) ghi kết quả kiểm file, hash, schema, liên kết, lịch và số học mô phỏng; [verification cũ](verification.json) giữ nguyên trạng thái lúc bàn giao draft. Toàn bộ 1.255 file baseline, các artifact pilot đã đóng băng và hai fingerprint global được đối soát. Không sửa runtime hoặc skill. Hồ sơ nguồn chỉ lưu pointer và diễn giải. S4 mở lại hai nguồn đọc được và một URL Marriott lỗi; không đếm lần lỗi là xác minh mới.

Phần còn lại là **người dùng đọc đúng bản cuối và chấp nhận hoặc yêu cầu sửa**. Các phép kiểm trên không chứng minh hiệu quả thẩm mỹ, khả năng nghe, retention hay kết quả lâm sàng; chưa có review người làm nghề/bác sĩ. Quyền tiếp tục và ngoại lệ retry không là G5. Phương pháp Parallel Lives vẫn experimental, PL-F35 chưa được khép bằng pilot này. Dừng tại đây; không mở pilot 003, push, xuất bản hoặc production admission.
