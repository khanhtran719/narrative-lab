# Handoff cho repository Evaluation độc lập — contract v1.0

[Payload hiện có](analysis/evaluation-handoff.json) là ba record thật về **artifact đã có**, không ví dụ participant hoặc kết quả giả. Không API/runtime/integration, không scoring framework. Bên nhận tự quyết định phương pháp; NarrativeLab chịu script, promise và evidence mình giao. Repository đích chưa hoàn thành không chặn 13 A.

Đường dẫn trong payload tính từ root Phase 13, không thư mục analysis; bên nhận giữ relative paths hoặc xuất bundle có manifest đổi gốc rõ ràng. Không gửi local absolute path. SHA-256 khớp [baseline](validation-baseline.json); artifact version khác contract version. Khi có outcomes, tạo export revision mới giữ payload v1, không ghi đè chứng cứ.

| Nhóm trường | Quy ước |
|---|---|
|Identity|artifact_id,artifact_version,content_type,channel_reference; không participant ID/account liên hệ|
|Script/promise|script_ref+sha256; promise_cards v1.0 và audience_hypothesis chưa verified|
|Packaging|title_reference/thumbnail_reference; null khi chưa có media, không tự điền ảnh;003 title proposal khác heading frozen|
|Condition|CONCEPT-001 hoặc EXP-HUMAN-001 + opaque condition; không giả causal cho C |
|Evidence|textual ref/status; human findings null+NOT_RUN; analytics null+NOT_SUPPLIED; không dùng null như 0|
|Limits|known_limitations và counterevidence bắt buộc; giữ negative cases và scope mỗi finding|

Khi có dữ liệu thật chỉ bàn giao tổng hợp khử nhận dạng: protocol/run version/hash, allocation/usable/missing denominators, category counts riêng target, collection window, limitations, disposition và artifact reference. Không participant IDs, raw quotes riêng tư, screening rows, consent record, account IDs hoặc mapping liên hệ. Raw data ở kho owner; quyền chia sẻ phải được xác nhận trước xuất. Không suy được quyền publish từ việc chuẩn bị contract.

Thứ cần bên Evaluation biết: title 003 T003-1 HOLD; không retention/CTR data; first-listen recall khác cued comprehension; text proxies khác AV; metadata 31 views là snapshot cũ, không demand. Phát hiện methodology/title/thumbnail/product future chuyển dưới dạng evidence và câu hỏi, không tự áp framework mới vào NarrativeLab.
