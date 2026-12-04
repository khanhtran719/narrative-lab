# Người nhận ca khó — bàn giao PILOT-PL-001

**[Đọc kịch bản cuối](final-script.md).** Một thợ ô tô có hai cuộc đời: nhận quản lý hoặc tiếp tục chuyên môn. Tiếng Việt, ngôi ba giới hạn; gara độc lập hư cấu tại TP.HCM, cuối2016–cuối2019. Đây là một pilot trong bước tiếp tục Phase02.2 đã được cho phép, không phải hoàn tất cả ba pilot đề xuất.

Bản cuối có **6.188 đơn vị cách trắng**, ước tính **31,73 phút** ở tốc độ giả định195đơn vị/phút; sensitivity **29,47–34,38phút** ở210–180. Chưa đọc/nghe đo thực. Mặc định khoảng30phút được dùng từ intake, không phải thời lượng chính xác người dùng đã chọn.

## Đã hoàn tất

|Hạng mục|Kết quả và evidence|
|---|---|
|S1 research|[Tám origin families](research.md); actual read scopes/locators, nguồn Việt Nam, phản chứng, date conflict và [failed retrievals](retrieval-log.json). Không phỏng vấn hoặc bảng lương thực.|
|S2 thiết kế/viết|[Architecture](story-design.md), một tác giả viết toàn [draft v1](draft-v1.md) và final; hai nhánh có lịch sử/tri thức tách riêng, nhiều lựa chọn tiếp theo.|
|S3 độc lập|Một fresh AI context đọc toàn C01–C11; [raw report](review/raw-review.md), [execution thực](review/execution-1.json), [acceptance phạm vi](review/task-acceptance.json). Hai Minor; không Critical/Major/material HOLD được xác lập trong phạm vi văn bản.|
|Revision|[Một lượt sửa có mục tiêu](revision-log.md); [diff/hash](revision-diff.json). C03 rõ thứ tự nhận chức; C06/C07 rõ quan sát làm đổi cách kiểm; C09 bớt một câu giải lại.|
|S4 current final|[Tác giả tự recheck](final-integrity.md), claim/chronology/dependencies/rights và arithmetic duration; không independent final rereview.|
|Mechanical verification|[Receipt](verification.json) kiểm state/gates, hashes, baseline, phạm vi, links, diff và duration; prose/nguồn không được “chứng minh đúng” chỉ bằng parser.|
|Human acceptance|**G5 PENDING** theo [state](project-state.json), gắn [final snapshot](final-freeze.json). Không đóng bất cứ acceptance lịch sử nào.|

G1/G2 là author assessments, G3 là actual independent whole-draft review, G4 là disclosed author integrity recheck. Gate nội bộ không là production admission, phát hành hoặc chứng cứ chất lượng phổ quát. Không sửa runtime/active skills/global, không push/media/publish, không tự mở pilot kế.

Budget delegated:450/1.800giây reservation, một lần review thực363,645giây; không retry/refund. Native collaboration tool không có trong inventory của lượt dispatch; dùng CLI ephemeral mới, không tạo sidebar chat. Model thực tế không được runtime báo; receipt chỉ ghi cấu hình đã quan sát, không nhận đó là actual model. Reviewer đọc packet chứa nguyên văn full draft, neutral brief và standards; không nhận architecture/author suspicions/old scores. Không gọi double-blind hoặc filesystem isolation đã kiểm.

## Điều kết quả này bổ sung

Reviewer chỉ ra cụ thể rằng hai nhánh có agency, phần giữa tích lũy và ý nghĩa đối chiếu; các đoạn tự ái, tiếc nghề và quyền lựa chọn của người khác cần giữ. Đây là một quan sát trên một draft dài của một tác giả, không comparison controlled giữa có/không method.

Cả hai nhánh được phép vẫn muốn nhiều hơn. Giá trị đối chiếu theo reviewer: A cho thấy ảnh hưởng đi qua lịch/quyền/người, B cho thấy ảnh hưởng đi qua chia sẻ cách nghĩ và quyền thực hành. Giọng nhìn có thay đổi, nhưng khẩu khí hai Hưng chưa khác mạnh. Đời riêng Linh có agency, chưa phải một arc đầy đủ. Nhịp nhiều cảnh cùng đi từ câu hỏi thực tế tới điều chỉnh; các giới hạn này không được che bằng điểm số.

PL-F35 lịch sử vẫn **OPEN**: pilot cung cấp một whole-script AI reading mới, chưa giải quyết khả năng nghe/nhịp dài thực tế. Không sửa kết quả02.1, không dùng một pilot để admission method/skill.

## Cần người dùng đánh giá bản cuối

Khi đọc bản cuối, ba câu hỏi hữu ích là: có chỗ nào lẫn hai đời; có kể lại được ít nhất hai lựa chọn sau điểm rẽ ở mỗi đời; nếu bỏ một đời thì điều gì mất? Nhận xét về đoạn muốn đọc tiếp hoặc thấy lặp là bằng chứng mới nếu gắn đúng phiên bản. Không có participant data hoặc câu trả lời giả trong hồ sơ.

Bản này chưa được người thợ Việt Nam thẩm định, chưa đo thời lượng/hiểu tuyến với người nghe, chưa kiểm retention. Nguồn nghề quốc tế/current chỉ hỗ trợ cơ chế có giới hạn; mọi ca, nhân vật, tiền công và kết quả hư cấu không là case study thị trường hoặc tư vấn nghề.

Dừng tại bàn giao một kịch bản này. Quyết định nhận bản cuối hoặc công việc tiếp theo thuộc người dùng.

## Tệp bắt đầu và bảo toàn

- [Brief/provenance](brief.md), [structured brief hiện hành](brief-v2.json). Intake cũ vẫn giữ trong brief.json.
- [Claim/chronology ledger gốc](claim-and-chronology.md) và [current-final integrity](final-integrity.md).
- [Hai cách neo chuyển nhánh](transition-options.md): self-probe, không A/B listener test; chỉ câu tham chiếu được sửa trong final.
- [Baseline manifest](baseline-manifest.json):1.223 tracked files tại e392f5bf72644c5610e1b8137855569cd3b87a6b và hai fingerprint global.
- Commit0a3526b khóa research/architecture/draft/dispatch inputs trước kết quả S3. Các commit sau giữ bản gốc và review, thêm revision/final/handover.

Lượt kiểm cơ học đầu có một link chưa tồn tại tới chính receipt sắp được ghi; [receipt FAIL gốc](verification-initial.json) được giữ. Sau khi receipt tồn tại, kiểm lại toàn bộ local links và các file JSON mới; [receipt hiện hành](verification.json) ghi kết quả. Không sửa script để xử lý lỗi thứ tự ghi receipt này.
