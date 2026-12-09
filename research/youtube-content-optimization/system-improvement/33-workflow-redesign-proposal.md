# 33 — Quy trình đề xuất: evidence đúng loại, ít bước chuyển giao

**CONDITIONAL GO cho một pilot sau owner review; chưa áp dụng.** Giữ S1–S4 và coordinator. Mười bảy mục trong commission là các câu hỏi cần được trả lời, không phải mười bảy agent calls.

|Khối|Bao phủ các mục|Artifact / owner|Điều kiện chuyển tiếp|
|---|---|---|---|
|Research và concept|1market,2audience,3topic,4angle,5promise,6premise,7economic problem|Brief và evidence card ngắn; S1/coordinator, writer chọn engine|Claim trung tâm có nguồn hoặc SIMULATION; promise trung thực; demand UNKNOWN được nhận diện|
|Architecture và viết|8architecture,9opening,10development|Một writer S2; toàn script|Chỉ thử nhiều opening khi có ambiguity; giữ causal chain, chronology và tiền|
|Review kết hợp|11editorial,12listening,13attention,14alignment,15independent review|Một fresh S3 đọc toàn văn và brief; S4 theo claim|Tách text judgment khỏi human outcome; material CF/HOLD không được bù điểm|
|Owner và học thực tế|16handoff,17feedback|Phiên bản hiện tại, giới hạn, kế hoạch người nghe, export nếu được phép|G5 thật; quyền xuất bản và hành động vòng sau thuộc owner|

Research vẫn phải có trước kiến trúc khi cơ chế chưa rõ. Promise được xét ở concept rồi đối chiếu khi kết hoàn tất; không bắt title khóa trước mọi câu. S3 cần toàn văn, không tiết kiệm bằng synopsis. S4 chỉ mở nguồn/ledger liên quan claim. Coordinator tích hợp, không thêm tầng quản lý.

|Phương án|Giá trị / chi phí|Quyết định đề xuất|
|---|---|---|
|Giữ nguyên hoàn toàn|Rẻ nhất; nhiều bảo vệ tốt đã có|Chưa xử lý tốt nhầm phiên bản/coverage và thiếu evidence thị trường trong handoff|
|Bổ sung ba check vào bước hiện có|Phiên bản/coverage; promise/evidence; tiền/listening question. Ít file, không thêm actor bắt buộc|Ưu tiên vì evidence mạnh nhất là lỗi diễn giải và tín hiệu hẹp008/010|
|17gate và agents chuyên biệt|Chi tiết hơn nhưng tăng context, handoff và retry|NO-GO hiện tại: chưa có outcome biện minh chi phí;009 không chứng packaging-first tốt hơn|

Một gate là quyết định dựa trên evidence, không nhất thiết một invocation. S1 chỉ mở lại khi gap làm đổi cơ chế; S2 có một revision chính; S3 dùng actor mới; S4 riêng khi rủi ro hoặc nguồn cần. Không sửa state/runtime để phục vụ nghiên cứu này. Mọi Codex tiếp theo vẫn chạy **tuần tự** theo yêu cầu người dùng.

## Chi phí và context

[Observed CLI usage](observed-cli-usage.csv) ghi các invocation có log, kể cả retry/interrupted thiếu usage. Input/output là số runtime báo, không phải token duy nhất; không giả tất cả input cùng giá. Main coordinator, web/browser, context ẩn và lượt thiếu terminal usage không đủ dữ liệu. **Chi phí tiền UNKNOWN** vì chưa có billing/rate thực phục vụ được xác nhận. Requested model khác actual serving UNKNOWN.

Input cộng dồn có thể chứa context được nạp nhiều lần. Chưa có controlled test chi phí/chất lượng giữa models; model đắt không bảo đảm chất lượng. Pilot sau cần giữ corpus/rubric/critical checks, ghi từng call/retry, elapsed, input/cache/output, scope đã đọc, finding hữu ích và quyết định thay đổi. Context tối đa của model thực UNKNOWN; packet ngắn không đồng nghĩa toàn context runtime ngắn. Có thể giảm tài liệu lặp, nhưng không cắt review toàn văn hoặc oracle cần thiết.

Bỏ check mới nếu nó không tạo quyết định hữu ích ngoài kiểm tra hiện có, gây giảng lặp hoặc cắt cảnh yên. Nếu material failure vẫn lọt, sửa oracle/ownership trước khi tăng số agent. Uplift chưa định lượng; đánh giá bằng thông tin học được, regression và chi phí quan sát.


## Snapshot usage khi bàn giao phần khả thi

31 event logs được tìm thấy;23 có terminal usage. Tổng các trường được runtime báo là34.843.766 input tokens và792.404 output tokens. Đây là tổng qua nhiều request, có thể gồm context được gửi lặp; không phải token duy nhất hoặc hóa đơn. Các lượt lỗi/ngắt thiếu usage và coordinator không được ước lượng bù. [Summary có mẫu số từng trường](usage-summary.json) giữ UNKNOWN khi runtime không báo; zero chỉ hợp lệ khi chính runtime báo0. Không so hiệu quả giữa Astra và Sol từ các lượt gateway lỗi.

Ba full-script reviews đã hoàn tất. B002 được ưu tiên dù hòa điểm A, còn C003 cóQ thấp hơn vẫn được chọn vì góc nhìn/payoff. Các check cần tạo được lý do quyết định, không chỉ một điểm cao hơn. P02–P04 vẫn là đề xuất chưa thử như thay đổi hệ thống; final red-team đã hoàn tất, xem [đối soát](../council/final-red-team-disposition.md). Không lấy ba review để chứng minh pipeline mới hiệu quả.

Snapshot này bao gồm lượt audit đầu có turn.completed nhưng xuất artifact lỗi và lượt completion riêng. Trạng thái runtime hoàn tất không đồng nghĩa artifact nghiên cứu hoàn tất; xem [execution audit](../council/final-red-team-execution.json). Hai invocation cùng hoàn tất một audit, không hai lần review toàn bộ.
