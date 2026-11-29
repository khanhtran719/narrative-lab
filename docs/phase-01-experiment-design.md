# Phase 01 — thiết kế thực nghiệm và kiểm soát đánh giá

Ngày thiết kế: 2026-11-29, Asia/Ho_Chi_Minh. Tài liệu này là **thiết kế trước thực nghiệm**, không xác nhận đã có run hoặc kết quả. Protocol/run manifest từng experiment là nguồn trạng thái thực thi. Phạm vi chỉ kịch bản, nghiên cứu và biên tập; không runtime orchestration framework, production agent/skill, frontend/backend hoặc sản xuất âm thanh/hình ảnh.

## 1. Vì sao đổi thiết kế

EXP-001 nhận sẵn Linh, mục tiêu, nhu cầu, giá, sự cố, quyết định và kết quả; hai bản chủ yếu diễn đạt cùng một hành trình có sẵn. Cả hai đạt70/100 trong [evaluation cũ](../experiments/EXP-001/evaluation.md), không ủng hộ giả thuyết B cải thiện nhân quả/nhất quán trên cặp đó. Source packet nhỏ và review không mù hạn chế suy luận. Không sửa các input/output, rubric hoặc điểm EXP-001.

Phase 01 thay đổi đúng câu hỏi: liệu phương pháp có giúp **thiết kế hành trình** từ kiến thức chung không, và research sâu có cải thiện **câu chuyện** hay chỉ thêm thông tin? [Narrative Quality](../benchmarks/narrative-quality-rubric.md) bổ sung, không thay [Script Quality & Integrity](../benchmarks/script-quality-rubric.md). Hai điểm luôn báo riêng; critical gate của rubric cũ quyết định trước diễn giải tổng điểm.

## 2. Quyết định mẫu và ngân sách đã chọn trước generation

| Thành phần | EXP-002 — open narrative generation | EXP-003 — research-depth ablation |
|---|---|---|
| Brief | 2: một development, một chưa dùng phát triển phương pháp | 1 chủ đề; ghi liên hệ nếu tái dùng development brief |
| Conditions | A strong conventional; B research-first narrative simulation | R1 basic packet; R2 deep packet |
| Replicates | 2 lượt độc lập/condition/brief = **8 scripts** | 1 lượt độc lập/condition = **2 scripts**, exploratory |
| Phương pháp | A và B khác chỉ dẫn phát triển, quyền sáng tạo bằng nhau | Cùng một phương pháp đã khóa; chỉ packet khác |
| Ngôn ngữ | Tiếng Việt, cùng đối tượng và POV contract trong từng brief | Như nhau ở hai condition |
| Script budget | **2.100–2.250 đơn vị whitespace** toàn file script sạch, gồm tiêu đề nếu được đọc; notes tách riêng | Y hệt |
| Development artifact | Tối đa **650 đơn vị whitespace**, cùng budget A/B | Cùng cấu trúc và650units cho R1/R2 |
| Revision | Initial draft1; tối đa1self-revision sau mechanical/content self-check, trước reviewer | Y hệt |
| Best-of | Không sinh nhiều rồi chọn; giữ mọi draft, cả lỗi | Y hệt |
| Review | Ít nhất2reviewer độc lập với tác giả, che mapping | Y hệt |

Quyết định8scripts EXP-002 và một cặp EXP-003 cân bằng nhu cầu replicate với phạm vi Phase01; EXP-003 không đo biến thiên generation. Các nhãn replicate1/2 là kế hoạch ghép cặp trước khi chạy, không có nghĩa hai lượt dùng cùng seed hoặc tạo dữ liệu độc lập ở cấp model family.

### Thời lượng: estimated, không measured

Dùng số đơn vị `len(script_body.split())`, tách tại whitespace, không gọi đó là số từ ngôn ngữ học của tiếng Việt. Tốc độ **200–240 đơn vị/phút** là giả định biên tập để lập kế hoạch, không là số đo người đọc hay chuẩn đã nghiên cứu. Công thức: khoảng phút = `[N/240, N/200]`.

- 2.100–2.250 units → toàn dải khoảng **8,75–11,25 phút**, nằm trong mục tiêu8–12phút theo giả định trên.
- Flagship3.600–4.000 units → **15–20 phút**, cùng giả định; flagship không thuộc benchmark đối chứng.
- Nghỉ, phát âm số/viết tắt và đối thoại có thể làm thời gian khác. Chưa đọc đo thì không ghi measured; không tạo audio để giả đáp ứng kiểm tra.

Độ dài A/B có thể khác trong cùng dải; phải báo chênh tuyệt đối/tương đối theo từng cặp, không gọi bằng nhau tuyệt đối. Không ép cùng số chương, biến cố hoặc ending chỉ để khớp length.

## 3. Shared input không được viết hộ cốt truyện

Packet chung theo từng brief gồm chủ đề, khán giả, scope, thời lượng/POV contract, quy trình nghề nghiệp, kiến thức đã nghiên cứu, nguồn/locator, ranges hoặc dữ liệu chi phí/nguồn lực có context, ràng buộc và factual limits. Các con số phải có đơn vị, thời kỳ, geography, basis và uncertainty. Tách factual data, source statement và simulation permission. Cho phép tác giả tạo số liệu hư cấu cần thiết chỉ theo quy tắc chung đã khóa và công khai trong ledger; không biến chúng thành giá/cầu thực tế.

**Không đặt trước:** tên/tiểu sử nhân vật đầy đủ, mục tiêu cá nhân, trigger, chuỗi biến cố, phương án được chọn, kết quả tài chính, twist, thông điệp hoặc ending. Không lén đưa một cốt truyện thành “ví dụ minh họa” trong R2. Có thể cho facts như thời gian chờ phụ tùng, rủi ro sai nhãn, trách nhiệm bảo quản; tác giả tự quyết sự kiện nào xảy ra và hệ quả nào hợp với nhân vật của mình.

Trước freeze, coordinator làm preplot audit từng đoạn packet: đây là world constraint hay một sự kiện đã chọn cho nhân vật? Nếu xóa tên nhân vật mà chuỗi quyết định/ending vẫn bị định sẵn, packet chưa đạt. Ghi lý do giữ một data item có thể gợi cảnh; gợi khả năng không đồng nghĩa bắt buộc dùng.

Brief development có thể dùng chủ đề đã làm ở EXP-001 nhưng packet mới không được sao chuỗi máy hỏng/giữ giá/kết tiền cũ. Brief chưa dùng phát triển phải được chỉ định trước generation; không đọc script của brief này để điều chỉnh phương pháp rồi vẫn gọi holdout. “Chưa dùng phát triển trong lab” không có nghĩa chưa từng nằm trong pretraining của model.

## 4. Conditions và quyền sáng tạo

### A — Strong Conventional Screenwriting

Được brainstorm, tạo nhân vật, outline, cấu trúc, scene/beat, lựa chọn tình tiết, viết và tự kiểm logic/số học/tiếng Việt. Chỉ dẫn phải yêu cầu bản tốt nhất, không yêu cầu chung chung, bỏ research hoặc hạn chế tạo conflict. Development note là sản phẩm công khai có outline/nhân vật/lựa chọn chính, không là yêu cầu lộ suy nghĩ nội bộ.

### B — Research-first Narrative Simulation

Development artifact xây world rules, initial character state/motivation, resources/constraints/relationships; đề xuất trigger; theo dõi alternatives/trade-offs/consequences/state transitions; sau đó kiến trúc story, setup/payoff và viết lời dẫn. Chỉ chọn sự kiện đáp ứng thế giới và mục tiêu do tác giả thiết kế. Không nhận outline có sẵn để đổi thành table. B có thể bỏ bảng trong script cuối; output phải là một câu chuyện đọc được, không là báo cáo simulation.

### R1/R2 — cùng phương pháp, khác packet

Chọn một method trước khi chạy EXP-003, giữ cùng prompt ngoài packet pointer. R1 có kiến thức cơ bản, quy trình tổng quan, dữ liệu tham chiếu và ràng buộc chính đủ để không buộc tác giả bịa facts. R2 bổ sung công việc theo thời điểm/ngữ cảnh, vấn đề thường gặp, quan hệ khách/nhà cung cấp, trải nghiệm có nguồn, chi phí dễ bỏ sót, lựa chọn khó, failure/counterexample, chi tiết đời thường và uncertainty. R2 không chứa sẵn journey. Nếu facts ở R1 cần sửa vì research mới, sửa cả hai trước freeze và ghi version; không để R1 sai có chủ ý.

Context size, số claims và research effort lớn hơn là **một phần treatment**, không kiểm soát bằng cách xóa bằng chứng có ích của R2. Vì vậy kết quả không tách được hoàn toàn “chiều sâu” khỏi lượng context/khả năng truy cập chi tiết. Đếm body/claims/sources và báo, không suy compute/cost từ đó.

## 5. Freeze, execution và revisions

1. Hoàn tất hai raw calibration reviews, xử lý ambiguity material và khóa rubric theo [CAL-001](../benchmarks/calibration/protocol.md). Không tự gọi validated.
2. Chốt experiment protocol gồm giả thuyết, budget, replicate count, analysis rules và stopping conditions. Lưu brief/packet/source register/prompts/rubrics SHA-256 cùng timestamp trước author invocation đầu. Đây là đăng ký nội bộ, không public preregistration.
3. Mỗi script dùng context mới, cùng named role/configured model/effort nếu runtime hỗ trợ; không kế thừa toàn bộ cuộc trao đổi hay kết quả sibling. Ghi exact invocation và context thực đọc. Vai trò/system instructions chung cũng có thể bias; full system prompt không kiểm soát được thì ghi rõ.
4. Author chỉ được xem input được giao, không output/notes/review của condition khác hoặc comparative findings. Hai definitions A/B trong một prompt chung có thể làm nhiễm chỉ dẫn; ưu tiên common prompt và method-specific file riêng có nội dung được lưu. Không browse hoặc mở rộng data ngoài packet trong lúc viết nếu quyền đó không được cấp bằng nhau.
5. Lưu initial nguyên bản và hash. Author tự kiểm brief/length/claims/logic/narration; tối đa một revision có reason log, lưu full version, không ghi đè initial. Nếu initial đã đạt và author không thấy lỗi cần sửa, final byte-identical là hợp lệ; không buộc sửa để dùng hết budget. Không cho thêm lượt riêng B hoặc loại initial vì điểm thấp.
6. Nếu sau1revision còn vi phạm budget/critical concern, giữ output và ghi protocol deviation/noncompliance; không chạy lại vô hạn để đạt. Nếu sự cố công cụ làm output không tồn tại/truncated, ghi failed attempt và thay lượt theo cùng rule, không gọi replacement là replicate chất lượng.
7. Coordinator lưu manifest: role/configured model/effort; exact serving snapshot nếu thật sự lộ; seed/temperature/token usage/latency/cost nếu công cụ trả. Thiếu thì unknown; wall-clock task time không tự là generation latency. Không cài API/instrumentation để điền thiếu số.
8. Khóa final hashes trước review. Sau có điểm, không sửa scripts đối chứng. Finding material được lưu với severity và hướng sửa; bản chỉnh minh họa phải có revision label riêng và không thay raw comparison.

Thứ tự start/finish và mọi bổ sung context có thể khác nhau; ghi invocation order, đừng suy parallel start là equal compute. Fresh context giảm output leakage nhưng shared filesystem không phải OS isolation. Đọc cùng packet và cùng budget không chứng minh cùng effort thực dùng.

## 6. Che điều kiện và hai vòng đánh giá

Coordinator biết mapping. Không gọi double-blind. Reviewer là agent khác authors, context mới và chưa thấy mapping; hai reviewer không đọc nhau trước khóa raw scores. Tên role/model không thay evidence independence.

### Vòng1 — narrative thuần túy

Tạo review copies từ final body bằng ID trung tính được hoán vị trước gửi; bỏ method-specific headers/footers và tên đường dẫn tiết lộ A/B/R1/R2. Lưu phép hoán vị, seed nếu có và mapping ở artifact không giao reviewer. Nếu ID tự đặt không random thật thì ghi neutral assignment, không gọi randomized. Body không được sửa để che phong cách; public fact/fiction notice giữ nguyên.

Mỗi reviewer chỉ nhận cùng narrative rubric snapshot, brief, body và nhiệm vụ chấm. Không đưa development notes, protocol hypotheses, writer task IDs, mapping, chất lượng kỳ vọng hay packet có header lộ basic/deep. Ghi exposure thực nếu reviewer đã biết tên files/conditions. Nguồn text có thể khiến reviewer đoán phương pháp; sau khóa điểm mới hỏi đoán condition + confidence/reason. Không thể biết condition mapping là mức che danh tính vận hành, không bảo đảm che treatment hoàn toàn.

Khóa raw scores/nhận xét/hashes cho từng ID trước vòng2 hoặc reveal. Kèm locators và bằng chứng chưa lên mức kế; narrative total chỉ khi đủ10chiều. Ghi strengths/weaknesses có thật; không manufacture lỗi để trông độc lập.

### Vòng2 — integrity với cùng packet

Sau khi raw narrative scores đã lưu, reviewer nhận packet và source/claim register đúng cho script. Dùng rubric cũ, CF-01…08, claim-to-source/simulation mapping, money/time/resource ledger và chronology. Reviewer có thể suy condition từ độ sâu packet; ghi exposure và không sửa vòng1. Development note chỉ đưa nếu thực sự cần audit phương pháp, sau khi cả hai vòng đã khóa; không dùng plan đẹp để tăng điểm script.

R2 packet dài hơn là treatment; trong EXP-003, “cùng packet cho vòng integrity” nghĩa là mỗi script được audit đúng packet nó được cấp, không cấp R2 cho R1 rồi phạt vì không dùng facts chưa được biết. Bằng chứng ngoài packet cần kiểm độc lập cho mọi script tương đương. Narrative reviewers không tự xác minh thị trường từ tính cụ thể của chi tiết.

Nếu một reviewer thấy CF và người kia không, không lấy trung bình để xóa lỗi. Coordinator truy source/ledger, ghi confirmed/HOLD/not confirmed với oracle và disposition. Có thể giữ điểm quality để chẩn đoán nhưng hiển thị FAIL/HOLD cạnh kết quả.

## 7. Measures và analysis rules EXP-002 — đăng ký trước

Primary unit là script; mỗi script có hai ratings, không phải hai lần generation. Báo theo brief và replicate, giữ raw anchor/weighted points từng reviewer, condition mean mô tả và range. Chỉ reveal mapping sau khi raw ratings được khóa. Không tính p-value hay “% khả năng viết tốt hơn” từ mẫu này.

| H | Mệnh đề | Measures định trước | Dấu hiệu hỗ trợ trong mẫu |
|---|---|---|---|
| H1 | B cải thiện character journey và narrative causality | Journey = N01+N06; causality = chiều Narrative causality của rubric cũ; locator chuỗi motivation/choice/consequence | Cả2reviewer có chênh B−A dương ở journey và causality khi lấy trung bình2replicates, trên **cả2briefs**, không thêm CF |
| H2 | B cải thiện world depth và conflict quality | N02 và N04 riêng, chi tiết nào ràng buộc hành động và alternative có giá | Cùng quy tắc direction: từng measure dương cho cả2reviewer trên cả2briefs; không gọi nhiều details là depth |
| H3 | B không làm lời dẫn nặng thuyết minh hơn | N08 và burden coding E/M/S bên dưới; số liệu/cụm khó đọc có locator | N08 không giảm, tỷ trọng E không tăng cho cả2reviewer trên cả2briefs; gọi observed maintenance, không formal non-inferiority |
| H4 | B duy trì factual integrity | CF status, unsupported material claim count, contradictions, source/simulation traceability; old rubric integrity narrative tách rõ | B không confirmed CF; không nhiều material unsupported claims/contradictions hơn A trong từng brief; unresolved material HOLD → inconclusive, không tự pass |
| H5 | B tạo ending có ý nghĩa hơn | N10 riêng; câu hỏi đầu được nhìn lại thế nào, evidence từ hành trình | N10 dương cho cả2reviewer khi lấy trung bình2replicates trên cả2briefs; không suy emotional effect ở người nghe |

Ngưỡng direction này là quy tắc diễn giải nội bộ có chủ đích thận trọng, không một test thống kê. Chênh một mức neo lớn hoặc nhỏ đều phải báo raw; mean có thể che replicate đi ngược, nên phải nêu từng lần. Khi một target subdimension giảm còn dimension khác tăng, ghi trade-off, không giấu trong tổng. Không cần mọi H cùng được hỗ trợ để có bài học.

### Coding exposition burden

Reviewer đánh function trội của từng đoạn trong script body:

- **E — explanation-dominant:** narrator trình bày facts/khái niệm/lập luận; đoạn không có hành động, phát hiện hoặc quyết định đang diễn ra làm đổi state/knowledge/relationship cụ thể trong cảnh.
- **S — story-dominant:** việc nhân vật làm/nhận/nhận ra/chọn chịu hệ quả là chức năng trội; kiến thức được đưa vào để theo việc đó.
- **M — mixed/ambiguous:** hai chức năng không tách sạch; giữ M thay vì ép nhằm tạo kết quả.

Tính `E whitespace units / total script body units`, báo cả M share và bảng đoạn/nhãn. Tỷ trọng E cao không tự là lỗi trong mọi genre; phải đọc sự cần thiết theo brief. Tác giả dùng nhiều dialogue giải thích vẫn có thể là E; đổi câu thành thoại không tự tạo action. Hai reviewer code độc lập; disagreement là dữ liệu về measurement uncertainty. Chỉ dùng H3 khi đủ coding hợp lệ, không ước chừng phần trăm rồi gọi measured.

### Bốn disposition

- **Supported within sample:** đúng rule hàng tương ứng, evidence hợp lệ, không material protocol failure; giới hạn ở mẫu cụ thể.
- **Not supported:** dữ liệu đầy đủ nhưng neutral hoặc ngược hướng, không có cải thiện cần nêu; không suy pattern luôn thất bại.
- **Trade-off observed:** có cải thiện và suy giảm vật chất theo brief/measure/replicate, phải chỉ locator và mặt đánh đổi.
- **Inconclusive:** reviewer disagree direction, thiếu evidence/coding, material HOLD, exposure/control failure hoặc các mẫu quá khác khiến không thể quy khác biệt. Ghi nguyên nhân, không dùng nó để né kết quả âm rõ ràng.

Nếu chỉ một brief có tín hiệu thuận, overall không đạt rule hỗ trợ; trình bày tín hiệu cục bộ và remaining result như trade-off hoặc inconclusive theo dữ liệu. Không thay rule sau thấy scores.

## 8. EXP-003 — hypotheses và cost/benefit

Khóa trước generation: R2 có tăng N02/concrete detail phục vụ hành động và N03/immersion không; tăng N01/credibility và N04/conflict realism không; N08/tiếng Việt và exposition burden có trade-off không; giữ CF/integrity không; N10/ending thay đổi ra sao. Với chỉ một cặp và hai reviewer, dùng cùng bốn disposition nhưng chỉ **trong cặp**, không yêu cầu replication giả. Người điều phối báo từng measure và từng reviewer thay vì một winner duy nhất.

Basic không được cố tình viết sai/thiếu dữ kiện thiết yếu. Nếu R1 không đủ để viết an toàn, phải bổ sung core facts cho cả hai trước freeze; sau đó ghi research-depth gap còn lại. H4 không thể được hỗ trợ bằng disclaimer rộng khi một factual claim riêng vẫn gây hiểu nhầm.

Cost/benefit assessment báo số sources/claims/packet units, số thao tác research thực ghi, details được script dùng làm thay đổi decision, errors/unsupported claims, exposition share và ratings. Research time, token usage, latency/cost chỉ có số nếu đo/được runtime trả; có thể ghi qualitative effort với basis, không quy đổi tiền giả. R2 dài hơn mà chủ yếu thêm E hoặc chi tiết trang trí là trade-off/no demonstrated benefit, không gọi tốt chỉ vì hồ sơ dày.

## 9. Evidence package tối thiểu và dừng

Mỗi experiment có protocol; packet/version/source register; frozen prompts/rubric hashes/time; manifest; development notes; raw initial và revision nếu có; final scripts; assignment mapping; hai raw narrative ratings; hai integrity records hoặc scoped audit kèm independence; comparative findings gồm failed/inconclusive hypotheses; reproduction instructions và limitations. Một file có thể hợp nhất nhiều mục nếu giữ audit trail, không tạo placeholder.

Reproduction gồm hai mục riêng: **artifact audit** từ file/hash/ledger/score đã lưu và **rerun generation** từ prompt/context/config biết. Unknown serving snapshot, seed hoặc hidden system context → không hứa bit-for-bit. Hash chỉ xác định version, không xác nhận source/factual truth hoặc quality.

Nếu nguồn transcript/research bị chặn, hoàn thành phần độc lập và ghi blocker; không bịa dữ liệu để đủcase hoặc đủscripts. Nếu budget/quyền/runtime khiến không đủ planned replicates, lưu actual count, failed attempts và deviation trước diễn giải; không báo8scripts từ4lượt. Dừng ở Phase01 sau flagship/review/bàn giao. Flagship dùng kết quả để tối ưu qua revisions nên không được đưa vào holdout benchmark như một đối chứng độc lập.
