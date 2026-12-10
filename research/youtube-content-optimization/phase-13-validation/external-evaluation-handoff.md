# Handoff cho repository Evaluation độc lập — contract v1.0

[Payload hiện có](analysis/evaluation-handoff.json) là ba record thật về **artifact đã có**, không ví dụ participant hoặc kếtquả giả. Không API/runtime/integration, không scoring framework. Bên nhận tự quyết định phương pháp; NarrativeLab chịuscript, promise và evidence mình giao. Repository đích chưahoànthành không chặn13A.

Đường dẫntrongpayload tính từrootPhase13, không thưmụcanalysis; bênnhận giữrelativepaths hoặc xuấtbundle cómanifest đổi gốc rõ ràng. Không gửi localabsolute path. SHA-256 khớp [baseline](validation-baseline.json); artifactversion kháccontractversion. Khi có outcomes, tạo exportrevision mới giữpayloadv1, khôngghiđèchứngcứ.

| Nhóm trường | Quy ước |
|---|---|
|Identity|artifact_id,artifact_version,content_type,channel_reference; không participantID/account liênhệ|
|Script/promise|script_ref+sha256; promise_cards v1.0 vàaudience_hypothesis chưaverified|
|Packaging|title_reference/thumbnail_reference; null khi chưa cómedia, không tựđiềnảnh;003 titleproposal khácheadingfrozen|
|Condition|CONCEPT-001 hoặc EXP-HUMAN-001 + opaquecondition; không giảcausal choC |
|Evidence|textual ref/status; human findings null+NOT_RUN; analytics null+NOT_SUPPLIED; không dùngnull như0|
|Limits|known_limitations vàcounterevidence bắtbuộc; giữ negativecases và scope mỗifinding|

Khi có dữliệu thật chỉ bàn giao tổng hợp khửnhận dạng: protocol/runversion/hash, allocation/usable/missingdenominators, categorycounts riêngtarget, collectionwindow, limitations, disposition vàartifactreference. KhôngparticipantIDs, rawquotes riêngtư, screeningrows, consentrecord, accountIDs hoặc mappingliênhệ. Rawdata ởkhoowner; quyềnchia sẻ phảiđược xácnhận trước xuất. Không suy đượcquyềnpublish từviệc chuẩn bịcontract.

Thứ cần bênEvaluation biết: title003T003-1HOLD; khôngretention/CTRdata; first-listenrecall kháccuedcomprehension; textproxies khácAV; metadata31views làsnapshot cũ, khôngdemand. Phát hiệnmethodology/title/thumbnail/product future chuyển dưới dạngevidence vàcâu hỏi, không tựáp frameworkmới vàoNarrativeLab.
