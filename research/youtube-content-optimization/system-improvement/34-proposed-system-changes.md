# 34 — Danh mục thay đổi để owner duyệt

**Không file hệ thống nào được sửa trong study.** Đây là đề xuất nội dung và nơi đặt, không patch đã triển khai hoặc release approval. P01–P06 theo [32](32-agents-skills-gap-analysis.md).

|Ưu tiên|File đề xuất|Thay đổi nhỏ|Evidence / kỳ vọng|Validation / rollback|
|---|---|---|---|---|
|P0/P01|studio/intake-and-context.md; mẫu handoff hiện có|Mọi score card có artifact/version/hash, reviewer, rubric version, coverage và scope trước tổng|Nhầm v1/v2 và erratum26; tránh quyết định sai phiên bản|Một card sai phải bị phát hiện, một card đúng không bị chặn; giữ mẫu trước để rollback|
|P1/P02|skills/narrative-industry-research/SKILL.md|Promise/relevance hypothesis, evidence và counterevidence; không quota benchmark|Trends lẫn ý định, cặp thị trường còn nhiễu|Metadata nhiều nhưng cầu UNKNOWN vẫn giữ UNKNOWN; bỏ bổ sung nếu chỉ làm tăng nguồn vô ích|
|P1/P03|skills/narrative-journey-writing/SKILL.md hoặc chỉ liên kết N5|Check chủ thể/loại khoản/thời điểm/quyền chi tại đoạn cần|008/010integration;003transfer có trade-off|Thử đoạn khác và người nghe mới; không lấy số câu ngắn làm oracle; thu hẹp nếu gây giọng giảng|
|P1/P04|skills/narrative-editorial-review/SKILL.md; mẫu review|Tách text proxy và human NOT_RUN; ghi scope của điều chưa chấm được|Bất đồng C1Q/P/I/E và NE|Reviewer đọc toàn văn, giữ counterevidence và NE; không sửa raw points|
|P2/P05|Tài liệu case/validation S4 hiện có nếu cần|Thêm case tiền theo ngày002 và rổ chi003, dẫn N5; không đổi trách nhiệm S4|Oracle đã có, không thiếu một agent|Phát hiện contradiction thật, không tạo CF khi kỳ/phạm vi khác; fixture không là kết quả thị trường|
|P1/P06|workflows/standard-writing-workflow-v1.0.md; phụ lục templates|Owner chọn validation trước mở rộng series; dẫn36/37; tách G5 và outcome|Thiếu audience/Studio; ít views sớm không đủ kết luận|Một vòng người nghe được cho phép, freeze phiên bản và mẫu số; thiếu input giữ PENDING|

Các thay đổi bị loại hiện tại:

- Không thay trọng số Narrative/YouTube bằng C1 hoặc phân bổ lại NE để tăng điểm.29 chưa xác lập validity.
- Không quy lỗi cho Luna/Sol/Astra hoặc chọn model từ một cảm nhận hay một output; chưa có so sánh model có đối chứng.
- Không tạo TrendAgent, HookAgent, RetentionAgent hoặc orchestrator mới. Prompt không đo views/retention.
- Không bắt mọi truyện mở bằng tiền, khủng hoảng, twist định kỳ hoặc kết bằng tính sổ.004 ủng hộ agency vốn có;003transfer phản bác áp dụng lời giải thích cứng.
- Không sửa script gốc, review lịch sử hay pending G5. Caption chỉ giữ pointer/locator và phân tích được phép.

Không cần dependency, backend, database, vectorstore hoặc automation để thực hiện các đề xuất nhỏ này. Nếu owner duyệt pilot, writer/reviewer hiện có đủ thực thi; công cụ quản phiên bản và phạm vi đọc. Thay đổi runtime cần một phạm vi engineering riêng, chưa được commission ủy quyền.


**Cập nhật Phase10:** ba review toàn văn đã hoàn tất, đề xuấtB001/B002/C003. A/B002 hòa điểm nhưng khác preference; C003 được chọn dùQ thấp hơn. Điều này ủng hộ ghi lợi ích/trade-off bằng locator bên cạnh score, chưa chứng minh hiệu quả của thay đổi skill. Final red-team đã hoàn tất; [đối soát](../council/final-red-team-disposition.md) giữ các giới hạn. Mọi thay đổi vẫn là đề xuất, chưa triển khai.
