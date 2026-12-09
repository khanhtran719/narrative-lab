# 32 — Khoảng trống của agents, skills và trách nhiệm

**Đề xuất, chưa triển khai.** Chưa có bằng chứng quy nguyên nhân hiệu suất khán giả cho một agent hay model. Hệ thống có S1–S4 experimental trong repository và coordinator; chưa có production narrative team được admission. Mười phạm vi chuyên môn trong commission không đòi hỏi mười agent mới. Căn cứ: [discovery](../baseline/00-repository-discovery.md) và [root cause](../root-cause-analysis/21-root-cause-analysis.md).

|ID / owner|Trách nhiệm hiện tại|Vấn đề và evidence|Đề xuất / file liên quan|Validation và regression|
|---|---|---|---|---|
|P01 Coordinator|Intake, phiên bản, context, handoff|Điểm v1 dễ bị đọc như v2; audit26 cũng nhầm v2 UNKNOWN dù Phase04 đã chấm|Ghi artifact/hash/rubric/scope/coverage trước tổng; studio/intake-and-context.md và mẫu handoff hiện có|Replay card sai phiên bản phải được phát hiện; không sửa điểm lịch sử|
|P02 S1|Nguồn ngành phục vụ cơ chế truyện|209video không xác lập demand; matching còn nhiễu, JTBD chưa xác thực|Một mục promise + evidence/gap + counterexample trong skills/narrative-industry-research/SKILL.md|Case nhiều metadata vẫn phải giữ demand UNKNOWN; tránh quota nguồn và scraper mới|
|P03 S2|Một người viết toàn kiến trúc và giọng kể|4Minor/2probe; chỉ008/010 hỗ trợ tách loại tiền002|Một check tại cảnh cần tiền: ai, loại khoản, lúc nào, có dùng được không; skills/narrative-journey-writing/SKILL.md, tận dụng N5|Thử đoạn khác và người nghe;003transfer là phản chứng chống áp dụng cứng gây giọng giảng|
|P04 S3|Critic mới đọc toàn văn theo brief, findings có locator|C1-I/E/Q/P được hiểu khác nhau; agreement thô chưa chứng reliability|Ghi text listening proxy và câu hỏi recall chưa kiểm; rõ scope Q/P; skills/narrative-editorial-review/SKILL.md và mẫu review|Cho phép giữ A và NE; không gọi câu ngắn là retention hoặc ép nhịp nhanh|
|P05 S4|Claim, ledger, chronology theo oracle|002timing và003rổ chi cần phân biệt; chưa thấy thiếu trách nhiệm S4|Giữ contract; chỉ bổ sung case/recheck nếu owner duyệt|Tiền cuối kỳ dương không xóa thiếu tiền thứ Sáu; không dùng NE để ngầm PASS|
|P06 Coordinator + owner|Handover, G5 và quyết định|Studio/human feedback chưa có|Phiếu prepublication và mẫu postpublication tại workflow hiện có, tham chiếu36/37|Outcome gắn đúng bản/kỳ/mẫu số; không tự thu dữ liệu hoặc xuất bản|

Không có randomized comparison giữa agents/models, và forensic đọc v2 đã qua sửa. Thiếu evidence nhu cầu không chứng minh writer không hiểu khán giả. Các skill hiện tại đã bảo vệ agency, cảnh yên, dòng tiền/vốn/công chủ và review toàn văn. P03 chủ yếu làm kiểm tra N5 hiện hữu dễ dùng đúng chỗ; không biện minh một economic storytelling agent mới.

Promise có thể xét sớm mà không khóa title trước toàn truyện. EXP009 chỉ có một tác giả mỗi arm, lại thiếu ngày hẹn trong fact pack; chưa đủ để đổi pipeline sang packaging-first. [Synthesis25](../experiments/25-experiment-synthesis.md). Kết quả [full rewrite30](../rewrites/30-rewrite-comparison-report.md) là evidence văn bản riêng, không chứng nguyên nhân hệ thống hồi tố.

Mỗi đề xuất là phạm vi cho vòng sau. Không sửa skills, production hoặc global config trong study này. Writer và reviewer phải là hai lượt thật; đổi tên vai trong một context không tạo review độc lập.


**Cập nhật Phase10:** ba review toàn văn đã hoàn tất, đề xuấtB001/B002/C003. A/B002 hòa điểm nhưng khác preference; C003 được chọn dùQ thấp hơn. Điều này ủng hộ ghi lợi ích/trade-off bằng locator bên cạnh score, chưa chứng minh hiệu quả của thay đổi skill. Final red-team đã hoàn tất; [đối soát](../council/final-red-team-disposition.md) giữ các giới hạn. Mọi thay đổi vẫn là đề xuất, chưa triển khai.
