# Handoff cho repository Evaluation độc lập — contract v1.0

[Payload hiện có](analysis/evaluation-handoff.json) là ba record thật về **artifact đã có**, không ví dụ participant hoặc kết quả giả. Không API/runtime/integration, không scoring framework. Bên nhận tự quyết định phương pháp; NarrativeLab chịu script, promise và evidence mình giao. Repository đích chưa hoàn thành không chặn 13 A.

Đường dẫntrongpayload tính từ root Phase 13, không thư mục analysis; bên nhận giữrelativepaths hoặc xuấtbundle có manifest đổi gốc rõ ràng. Không gửi localabsolute path. SHA-256 khớp [baseline](validation-baseline.json); artifact version kháccontract version. Khi có outcomes, tạo exportrevision mới giữpayloadv 1, không ghi đè chứng cứ.

| Nhóm trường | Quy ước |
|---|---|
|Identity|artifact_id,artifact_version,content_type,channel_reference; không participant ID/account liên hệ|
|Script/promise|script_ref+sha 256; promise_cards v1.0 và audience_hypothesis chưaverified|
|Packaging|title_reference/thumbnail_reference; null khi chưa có media, không tự điền ảnh;003 title proposal khácheadingfrozen|
|Condition|CONCEPT-001 hoặc EXP-HUMAN-001 + opaquecondition; không giả causal choC |
|Evidence|textual ref/status; human findings null+NOT_RUN; analytics null+NOT_SUPPLIED; không dùngnull như 0|
|Limits|known_limitations và counterevidence bắt buộc; giữ negative cases và scope mỗifinding|

Khi có dữ liệu thật chỉ bàn giao tổng hợp khửnhận dạng: protocol/runversion/hash, allocation/usable/missingdenominators, categorycounts riêng target, collection window, limitations, disposition vàartifactreference. Không participant IDs, raw quotes riêng tư, screeningrows, consentrecord, account IDs hoặc mapping liên hệ. Rawdata ở kho owner; quyền chia sẻ phải được xác nhận trước xuất. Không suy đượcquyềnpublish từ việc chuẩn bịcontract.

Thứ cần bên Evaluation biết: title 003 T003-1 HOLD; không retention/CTRdata; first-listen recall khác cued comprehension; text proxies khácAV; metadata 31 views là snapshot cũ, không demand. Phát hiện methodology/title/thumbnail/product future chuyển dưới dạng evidence và câu hỏi, không tự áp framework mới vào NarrativeLab.
