# Owner tự review — lộ trình hiện hành của Phase 13

## Quyết định hiện hành — G5 đúng bộ YCIEL đã duyệt

Tiếp nhận ngày 10/12, hoàn tất hồ sơ ngày 11/12/2026, Asia/Ho_Chi_Minh. [G5 ACCEPTED](g5-acceptance.md) cho B001-v2-YCIEL (8734db…), B002-v2 và C003-v2, dựa trên lời duyệt thực của owner tại YCIEL và [G4 hiện hành](g4-yciel-reconciliation.md). B001-v2 nguồn (08c73f…) giữ nguyên lịch sử, không nhận G5 của bản khác hash.

Phase 13 giữ ACCEPTED_WITH_LIMITATIONS / KEEP_CURRENT_SYSTEM theo quyết định đã ghi tại 86efb2c. Foundation state import NOT_PERFORMED, validator NOT_RUN. Các mục dưới là snapshot trước khi tiếp nhận G5; trạng thái chờ đọc/duyệt đã được thay thế riêng cho đúng ba hash trong bản ghi G5.

## Mốc trước G5 — nghiệm thu Phase 13, G5 chờ đọc

Ngày 10/12/2026, owner [nghiệm thu Phase 13 với các giới hạn đã nêu](owner-acceptance.md) tại gói bàn giao `05ea703`: **ACCEPTED_WITH_LIMITATIONS / KEEP_CURRENT_SYSTEM**. Phản hồi thực và phạm vi được lưu trong bản ghi tiếp nối; **G5 vẫn PENDING**, chờ owner đọc ba bản v2. Lựa chọn OWNER_SELECTED_V2 giữ nguyên, chưa có chấp nhận nội dung G5 thay owner.

Các mục phía dưới lưu quyết định tại những mốc trước nghiệm thu này. Những câu chờ nghiệm thu Phase 13 mô tả trạng thái lịch sử; giới hạn bằng chứng và việc chờ owner đọc để quyết định G5 vẫn áp dụng. Dự thảo, script và các receipt cũ giữ nguyên.

## Mốc trước nghiệm thu — chọn cả ba bản v2

Ngày 10/12/2026, Asia/Ho_Chi_Minh. Khi được hỏi có chọn B002-v2, C003-v2 và B001-v2 làm ba bản biên tập hiện hành hay còn bản cần chỉnh, owner trả lời trực tiếp trong chat:

> Chọn cả ba bản v2

Trạng thái: **OWNER_SELECTED_V2**. Nhãn bằng chứng: **OWNER_EDITORIAL_JUDGMENT** về lựa chọn phiên bản. Phản hồi này chọn đúng ba văn bản dưới đây; chưa có nhận xét chất lượng chi tiết hoặc điểm từ owner.

| Truyện | Bản biên tập hiện hành | Commit bàn giao | SHA-256 của script được chọn |
|---|---|---|---|
|002|[B002-v2 — Hẹn trả vào thứ Sáu](editorial-revisions/B002-v2/script.md)|`c49866044f0478658b6d90f483cf1d29d444d8d6`|`a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71`|
|003|[C003-v2 — Tấm ảnh Vân gửi thay cho một lời nhờ](editorial-revisions/C003-v2/script.md)|`4067e84983d1351d09ddfe6f9b2fcb853fb1becf`|`58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742`|
|001|[B001-v2 — Kiện hàng có hai địa chỉ](editorial-revisions/B001-v2/script.md)|`4067e84983d1351d09ddfe6f9b2fcb853fb1becf`|`08c73f63428f46fef1bafcf178b4da8c7c1f3451146a7ffbf49ab94f8c303f53`|

Đã hoàn tất lựa chọn phiên bản cho cả ba truyện; chưa có đoạn sửa tiếp được yêu cầu. Chín baseline, mapping/export Stage A, các revision và receipt lịch sử giữ nguyên. Các trạng thái PENDING_OWNER_REVIEW trong receipt mô tả thời điểm bàn giao trước lựa chọn này; bản ghi hiện tại bổ sung quyết định sau đó, không sửa kết quả kiểm cũ.

Quyết định chỉ chọn bản kịch bản. Audience collection vẫn SKIPPED_BY_OWNER / evidence NOT_RUN, media trực tiếp NOT_RUN, Studio analytics UNKNOWN; chưa có kết quả khán giả mới. KEEP_CURRENT_SYSTEM, G5 PENDING và nghiệm thu toàn Phase 13 PENDING giữ nguyên. Master research vẫn RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS tại `bab083d`.

## Hồ sơ trước lựa chọn phiên bản

Phần dưới giữ nguyên các quyết định phạm vi và mốc biên tập trước phản hồi chọn bản. Các câu và bảng PENDING_OWNER_REVIEW ở đây đã được lựa chọn hiện hành phía trên thay thế riêng về phiên bản; những giới hạn bằng chứng khác vẫn áp dụng.

Ngày quyết định: 10/12/2026, Asia/Ho_Chi_Minh. Baseline bàn giao Stage A: `bfcfb076ce073be9caf43928bac7281bc3511e3b`. Bản ghi này bổ sung quyết định mới sau [owner decision tại Stage A](owner-decision.md); không sửa bản đã khóa.

**Cập nhật tiếp nối:** owner đã giao riêng một AI reviewer theo góc nhìn người nghe thị trường, rồi cho biên tập lần lượt B002-v2, C003-v2 và B001-v2. [Báo cáo AI](market-listener-review/report.md) · [Bộ ba bản sửa và hồ sơ trước/sau](README.md); xem chỉ dẫn bổ sung ở cuối trang. Quyết định bỏ nhóm người nghe/audio và quyền lựa chọn cuối của owner giữ nguyên.

## Quyết định của owner

> Skip qua bước nhờ người nghe audio và review đi. Ở đây có mình tôi làm việc review đó thôi.

Áp dụng ngay: **OWNER_ONLY_REVIEW**. Bỏ bước nhờ nhóm người nghe và chấm độc lập khỏi lộ trình hiện tại. Không yêu cầu hai audio, 12 người nghe, cohort concept riêng, allocation hoặc hai coder để owner bắt đầu review. Không mở thêm vòng reviewer. Owner trực tiếp đọc và nhận xét các kịch bản đã có; không có yêu cầu tạo media.

Đây là quyết định đổi cách làm, chưa phải kết quả review kịch bản, nghiệm thu toàn Phase 13 hoặc phê duyệt thay đổi production. Những nhận xét và lựa chọn do owner cung cấp sau này được ghi là **OWNER_EDITORIAL_JUDGMENT**. Owner đã biết các phiên bản và mục tiêu sửa; đây không phải phép đo first-listen hay thử nghiệm A/B với khán giả.

## Trạng thái thay thế kế hoạch thu dữ liệu

| Hạng mục | Quyết định công việc hiện tại | Bằng chứng hiện có |
|---|---|---|
|EXP-HUMAN-001, H03/H04/H06|SKIPPED_BY_OWNER; không cần audio, tuyển người hoặc coder|Audience execution NOT_RUN; chưa chứng minh B002 giúp người nghe hơn A002|
|Concept cohort, H01/H02/H07|Không tổ chức nhóm ngoài trong lộ trình owner-only; owner có thể nhận xét promise trực tiếp|Audience execution NOT_RUN; sở thích owner không là nhu cầu thị trường hoặc CTR|
|Listening 003, H05|Giữ DEFERRED; đọc C003 để quyết định biên tập|Chưa có phép đo chronology/comprehension từ người nghe|
|Owner review 001–003|PENDING_OWNER_REVIEW; có thể bắt đầu ngay từ văn bản|Chưa ghi lựa chọn hoặc phản hồi thay owner|
|Media/Studio|Tùy chọn khi có dữ liệu phù hợp; không chặn owner review|Direct media NOT_RUN; analytics UNKNOWN|
|Independent readiness review trước đây|Giữ raw verdict và disposition; không yêu cầu review mới|Hai Major đã sửa bằng self-verification; chưa independent re-review|

SKIPPED_BY_OWNER là quyết định không thực hiện công việc, không phải kết quả PASS, FAIL hoặc bằng chứng can thiệp không hiệu quả. Các [hypothesis disposition](hypothesis-disposition.csv), [START-HERE cũ](owner-handoff/START-HERE.md), [required inputs cũ](owner-handoff/required-inputs.md), [protocol](protocols/EXP-HUMAN-001.md) và [payload v1](analysis/evaluation-handoff.json) vẫn là snapshot Stage A. Bản ghi này thay thế yêu cầu tuyển người/audio của những tài liệu đó cho lộ trình hiện hành. Nếu chuyển payload v1 cho repository Evaluation, gửi kèm bản ghi này để bên nhận biết các experiment được lên kế hoạch nhưng đã bỏ khỏi đợt làm hiện tại; chưa có export kết quả mới.

## Ba quyết định owner có thể làm trực tiếp

Ưu tiên 002 trước vì khác biệt A/B tập trung ở một đoạn. Đọc bản đầy đủ để xét nhịp câu chuyện, rồi đối chiếu vị trí nêu dưới đây. Có thể lần lượt xử lý từng truyện; không cần đọc đủ chín bản trước khi gửi nhận xét đầu tiên.

| Truyện và bản đề xuất cũ | Vị trí cần cân nhắc | Quyết định cần từ owner |
|---|---|---|
|002 — “Hẹn trả vào thứ Sáu”: [B002](../rewrites/script-02/B-targeted.md), đối chiếu [A002](../rewrites/script-02/A-original.md)|C7, A L103–105 và B L103–107: B tách 112 triệu chênh dự án trước thuế/công quản lý, 120 triệu vốn cũ và 2 triệu số dư chiều thứ Sáu. A/B hòa mọi điểm toàn văn trong review cũ.|B rõ hơn với bạn mà vẫn tự nhiên, hay A gọn và đủ rõ? Giữ A, giữ B, yêu cầu sửa đoạn cụ thể hoặc để sau.|
|001 — “Kiện hàng có hai địa chỉ”: [B001](../rewrites/script-01/B-targeted.md); [A001](../rewrites/script-01/A-original.md), [C001](../rewrites/script-01/C-structural.md) là phương án đối chiếu|B L71–75: đoạn môi trường chen giữa các phép so, câu điều kiện bán lẻ/chốt lô dài. B làm rõ điều kiện; C có điểm narrative cao hơn nhưng làm rõ hai luồng tiền muộn hơn.|Giữ B hay chọn phương án khác? Chỉ rõ đoạn cần rút/gỡ để câu chuyện dễ theo và vẫn đúng điều kiện giao dịch.|
|003 — “Tấm ảnh Vân gửi thay cho một lời nhờ”: [C003](../rewrites/script-03/C-structural.md); [A003](../rewrites/script-03/A-original.md), [B003](../rewrites/script-03/B-targeted.md) là phương án đối chiếu|C đi theo Vân lâu trước tuyến Mai, đổi mốc thời gian và có đoạn thoại dày ở L77. Review cũ: C có Q3, A/B có Q4. Tên đề xuất cho packaging là “Chừa chỗ cho một cái tên”, khác heading đã khóa.|Bạn theo được hai tuyến và chấp nhận nhịp C, hay muốn A/B hoặc sửa một đoạn? Quyết định tên công khai riêng với quyết định bản kịch bản.|

Căn cứ là [selection và dispositions](../rewrites/selection-and-dispositions.md), bảng ba bộ và sáu Minor đã giữ lại, cùng [review toàn văn](../rewrites/31-independent-blind-review.md). Đây là tóm tắt finding cũ, không phải lượt chấm mới hay kết luận thay owner. B001/B002/C003 vẫn là đề xuất có điều kiện cho đến khi owner lựa chọn.

## Ghi nhận phản hồi

Owner chỉ cần gửi mã truyện, bản muốn giữ hoặc đoạn muốn sửa, vị trí và lý do. Phản hồi có thể gửi trực tiếp trong chat. Nếu muốn đánh giá promise, thêm điều bạn mong câu chuyện đem lại và đoạn đã/ chưa đáp ứng; không cần dùng bảng điểm khán giả.

| Truyện | Quyết định owner | Vị trí / lý do do owner cung cấp |
|---|---|---|
|001|PENDING_OWNER_REVIEW|Chưa có|
|002|PENDING_OWNER_REVIEW|Chưa có|
|003|PENDING_OWNER_REVIEW|Chưa có|

Coordinator sẽ append phản hồi thực cùng phiên bản được xem, tách nguyên ý owner khỏi diễn giải/đề xuất xử lý. Không điền phản hồi owner vào participant CSV, không tính tỷ lệ hiểu/nhớ hoặc uplift từ một owner. Nếu owner giao sửa, tạo revision mới có phạm vi theo feedback; giữ nguyên chín baseline, raw review và receipts. Lệnh đổi cách review này chưa chỉ định sửa nội dung kịch bản nào.

Master research vẫn **RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS** tại `bab083d`. Readiness Stage A vẫn đã bàn giao; audience validation không được nâng thành COMPLETED. Hệ thống hiện hành giữ nguyên trong khi chờ quyết định biên tập cụ thể.

## Chỉ dẫn tiếp nối — một AI reviewer tư vấn

Ngày 10/12/2026, sau commit `f76233c`, owner yêu cầu:

> Giao cho 1 reviewer đóng vai trò người nghe thị hiếu trên trị trường đánh giá đi.

Yêu cầu này thay phần “Không mở thêm vòng reviewer” ở trên bằng quyền thực hiện đúng một lượt AI review B001/B002/C003 dưới góc nhìn người nghe giả định, có tham chiếu thị trường. Không khôi phục tuyển người, audio, hai coder hoặc thử nghiệm A/B. Lượt review đã hoàn tất, exit 0; [kết quả và đối soát](market-listener-review/report.md), [raw](market-listener-review/raw-final.json), [receipt](market-listener-review/execution-receipt.json).

Reviewer đề xuất thứ tự B002 → C003 → B001 cho công biên tập. Nhãn bằng chứng **AI_MARKET_LISTENER_REVIEW**, tách khỏi OWNER_EDITORIAL_JUDGMENT và audience evidence. Tại thời điểm kết thúc lượt review chưa có phản hồi lựa chọn phiên bản từ owner hoặc lệnh sửa script cụ thể; ba hàng PENDING_OWNER_REVIEW vẫn giữ nguyên. Đây không phải human validation, market winner hoặc production acceptance.

## Chỉ dẫn tiếp nối — biên tập B002-v2

Ngày 10/12/2026, owner nói “Oke, triển khai đi” trong ngữ cảnh đề nghị tạo B002-v2, chỉnh tập trung C2/C7 theo nhận xét reviewer, giữ bản cũ và kèm bảng trước/sau. Ủy quyền này thay trạng thái chưa giao sửa của các mục lịch sử phía trên; không phải owner đã chọn v2 hoặc nghiệm thu G5.

[B002-v2](editorial-revisions/B002-v2/script.md) đã được viết tại đường dẫn mới; [so sánh và hậu kiểm](editorial-revisions/B002-v2/revision-note.md) ghi cụ thể phần rút, chức năng giữ lại, số học mô phỏng và giới hạn. Coordinator viết/tự kiểm, không có lượt review độc lập mới. Owner review 002 nay có thêm v2 để lựa chọn và vẫn PENDING_OWNER_REVIEW; chưa ghi nhận phản hồi nội dung thay owner.

Chín script baseline, 38 artifact Stage A, raw review và kết quả cũ giữ nguyên. Không thay mapping hoặc payload lịch sử bằng v2. C003 rồi B001 là công việc biên tập được đề xuất sau B002; chưa sửa trong lượt này. Audio, nhóm người nghe và coder vẫn SKIPPED_BY_OWNER / NOT_RUN; không phát sinh yêu cầu mở lại chúng.

## Chỉ dẫn tiếp nối — C003-v2 và B001-v2

Ngày 10/12/2026, sau bàn giao B002-v2 ở `c498660`, owner nói “Oke, triển khai tiếp di” khi được đề xuất làm C003-v2 rồi B001-v2 và bàn giao cả ba bản. Đây là lệnh tiếp tục biên tập, chưa phải phản hồi về chất lượng hoặc lựa chọn bản cuối.

Đã tạo [C003-v2](editorial-revisions/C003-v2/script.md) và [B001-v2](editorial-revisions/B001-v2/script.md) ở đường dẫn mới, theo thứ tự trên. [Hồ sơ C003-v2](editorial-revisions/C003-v2/revision-note.md) và [hồ sơ B001-v2](editorial-revisions/B001-v2/revision-note.md) ghi phạm vi sửa, trước/sau, đánh đổi, đối soát và giới hạn. Coordinator viết/tự kiểm, không mở thêm lượt reviewer. B002-v2 ở `c498660` giữ nguyên.

Ba truyện đều có bản mới để owner chọn; ba hàng PENDING_OWNER_REVIEW phía trên vẫn đúng. Không tự điền lựa chọn, điểm hoặc G5; không diễn giải số chữ giảm thành hiệu quả thị trường. Master research giữ trạng thái đã chốt tại `bab083d`. Thử nghiệm người nghe vẫn SKIPPED_BY_OWNER / NOT_RUN; không có audio, publish, push hoặc thay đổi production.
