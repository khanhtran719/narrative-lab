# EXP-002 — Open Narrative Generation, protocol v0.1

Ngày thiết kế: 2026-11-29, Asia/Ho_Chi_Minh. **Trạng thái: protocol đã soạn; chưa freeze và không ghi nhận run/result trong file này.** Coordinator chỉ freeze sau source check, packet audit và calibration, rồi ghi timestamp/hash trước lượt author đầu. Trạng thái thực thi phải lấy từ manifest và artifacts thực có.

## 1. Câu hỏi và phạm vi

Narrative Simulation có giúp thiết kế character journey và câu chuyện từ cùng research input tốt hơn một phương pháp viết conventional có năng lực không? Không lặp hạn chế EXP-001: input không được định sẵn nhân vật, mục tiêu, trigger, plot, quyết định, kết quả hoặc ending. Không dùng điểm mới để sửa [EXP-001](../EXP-001/protocol.md) hoặc [rubric cũ](../../benchmarks/script-quality-rubric.md).

Hai brief được phân nhóm trước generation:

- **DEV:** kinh tế một tiệm giặt sấy, development topic đã từng xuất hiện ở Phase 00; dùng packet nghiên cứu mới và quyền sáng tạo mở, không nhận lại Linh hoặc chuỗi sự cố/kết tiền cũ.
- **TRANSFER:** hành trình từ người làm nghề sửa xe tới trách nhiệm điều hành tiệm, theo research packet riêng; chưa dùng để xây/chỉnh phương pháp hoặc rubric. Brief nêu chủ đề, không bắt buộc nhân vật phải trở thành chủ hoặc thành công. Tác giả tự thiết kế hành trình và có thể kết bằng một lựa chọn khác hợp với những gì đã xây.

Đây là holdout ở cấp brief trong quá trình phát triển của lab, không có nghĩa model chưa từng thấy chủ đề trong pretraining. Nếu đã dùng TRANSFER để điều chỉnh phương pháp trước freeze, coordinator phải bỏ nhãn này hoặc chọn brief khác trước sinh; không đổi sau thấy script.

## 2. Run matrix cố định trước freeze

Tám run được lập kế hoạch, mỗi ô là một lượt generation với fresh context riêng:

| Run ID | Brief | Condition | Replicate |
|---|---|---|---:|
| E2-DEV-A-01 | DEV | A — Strong Conventional Screenwriting | 1 |
| E2-DEV-A-02 | DEV | A — Strong Conventional Screenwriting | 2 |
| E2-DEV-B-01 | DEV | B — Research-first Narrative Simulation | 1 |
| E2-DEV-B-02 | DEV | B — Research-first Narrative Simulation | 2 |
| E2-TRANSFER-A-01 | TRANSFER | A | 1 |
| E2-TRANSFER-A-02 | TRANSFER | A | 2 |
| E2-TRANSFER-B-01 | TRANSFER | B | 1 |
| E2-TRANSFER-B-02 | TRANSFER | B | 2 |

Coordinator có thể dùng tên thư mục khác nhưng manifest phải ánh xạ đúng tám ID này với input/output/task thực. Replicate1/2 chỉ là ghép đối chiếu định trước, không là bằng chứng cùng seed. Không đếm hai reviewer thành hai generation, không gọi revision là replicate. Kế hoạch8 scripts không được báo như số đã chạy khi chưa có outputs.

## 3. Inputs và preplot audit

Mỗi cặp A/B trong cùng brief nhận **cùng packet/version**, brief và factual contract; cả hai replicates cũng dùng snapshot ấy. Manifest ghi đường dẫn thật/hash cho packet DEV, packet TRANSFER, source registers, brief, prompts, common prompt và hai rubrics. Không đặt tên file packet giả ở đây như artifact đã tồn tại.

Packet được phép chứa kiến thức nghề, quy trình, constraints, tham chiếu chi phí/nguồn lực có provenance, ranges/uncertainty, known failure modes và giới hạn claims. Không có complete protagonist, chuỗi biến cố, lựa chọn được ưu tiên hoặc kết sổ đã tính cho một hành trình bắt buộc. Coordinator kiểm từng đoạn trước freeze: data item là quy luật/khả năng của thế giới hay đã chọn một biến cố cho nhân vật? Nếu lược tên nhân vật mà vẫn còn một plot hoàn chỉnh, chưa đạt gate. Ghi audit/disposition, không chỉ đánh dấu “open”.

Các facts phải có nguồn/locator/ngày và phạm vi. Assumption được phép tạo cho hư cấu phải cùng quyền cho A/B. Không để một condition nhận source links bổ sung, budget tốt hơn hoặc phần giải thích riêng ngoài prompt đã lưu. Development notes của các lượt trước không được chuyển cho lượt sau.

## 4. Conditions, budget và generation

Áp dụng nguyên [common authoring](../phase-01-authoring-common.md) cho mọi run. Script final sạch2.100–2.250 whitespace units tính toàn file; note≤650 units gồm fiction ledger; một initial draft và tối đa một self-revision trước review, lưu mọi version. Estimated duration200–240 units/phút →8,75–11,25 phút, chưa measured. Không bắt A/B cùng số chương hoặc cùng outcome. Nếu có heading đọc thành tiếng thì nó thuộc script body và phép đếm; không thêm method header vào final.

**A:** được brainstorm, thiết kế nhân vật, outline/structure/beat, sáng tác tình tiết, viết và tự kiểm. Prompt yêu cầu một bản tốt nhất theo toàn bộ brief, không cố tình hạn chế A để B thắng. Development note là outline/character/decisions ngắn có ledger.

**B:** development artifact xây world model/rules, initial state/motivation, resources/constraints/relationships; chọn triggers; đối chiếu alternatives/trade-offs/consequences/state transitions; rồi story architecture và setup/payoff trước viết. B tự thiết kế journey từ packet, không đổi một plot đã cấp thành table. Note là sản phẩm lập kế hoạch công khai, không yêu cầu lộ nội tâm reasoning. Script cuối vẫn là lời dẫn tự nhiên.

Mỗi lượt có context mới, cùng named role/configured model/effort nếu khả thi; không đọc sibling outputs/reviews/mapping. Ghi actual context, role/config và những trường runtime không cung cấp là unknown. Fresh context và instruction không phải OS isolation; shared filesystem và common model bias còn tồn tại. Cùng budget output không chứng minh equal compute, token usage hay latency.

Coordinator lưu exact invocation, thứ tự start/finish nếu có record, initial/revision/final hashes, counts, reasons và deviations. Không sửa scripts sau biết rating; nếu còn lỗi sau revision budget, giữ nó trong kết quả và ghi noncompliance. Chỉ replacement cho lỗi công cụ không tạo được artifact, có failed-attempt record; không rerun vì script không hay.

## 5. Freeze gate và blind assignment

Trước author đầu tiên, phải có: hai raw calibration reviews đã lưu; adjudication ambiguity material; Narrative Quality final freeze; packet/source/preplot checks; protocol/prompts/budgets/run matrix khóa; input SHA-256/time. Đây là đăng ký nội bộ, không public preregistration. Nếu generation có trước freeze, ghi retrospective/deviation và hạ mức diễn giải, không dựng lịch sử.

Sau final hashes, coordinator tạo clean review copies mang **randomized IDs trung tính**. Lưu phép hoán vị/mapping và cách randomization thực đã dùng, kể cả seed nếu có. Không giả gọi randomized khi chỉ tự đặt IDs. Reviewer không được đọc run matrix, condition directories, mapping, tác giả, development notes, method prompts hay giả thuyết. Đường dẫn và header packet cũng phải trung tính. Script body và lời phân biệt fact/fiction không bị thay để che phong cách.

Coordinator biết mapping nên không double-blind. Hai reviewer độc lập với authors, context mới và không đọc nhau trước khi khóa raw scores. Nếu reviewer đã thấy mapping/output provenance, ghi exposure và giới hạn, không gọi blind. Sau khóa narrative score có thể hỏi reviewer đoán condition cùng confidence/reason để mô tả khả năng suy đoán, không thay điểm theo đáp án.

## 6. Hai vòng review và integrity

**Vòng1:** mỗi reviewer nhận cùng Narrative Quality snapshot, brief và clean script IDs. Không packet chi tiết hoặc notes. Chấm10 chiều với anchor 0/25/50/75/100 hoặc NE, points, locators P01/P02…, counterevidence/lý do chưa lên mức kế; nhận xét brief compliance riêng. Khóa file/raw score/hash trước vòng 2 hoặc reveal. Không tự ghi integrity PASS trong khi chưa có packet.

**Vòng2:** cung cấp packet trung tính và source register đúng với brief cho cùng IDs, cùng [Script Quality & Integrity](../../benchmarks/script-quality-rubric.md). Chấm8 chiều và CF-01…08, trace factual claims/simulation, audit tiền/thời gian/resources/knowledge/chronology. Không đưa development hoặc method notes ở hai vòng chấm này. Nếu cần audit phương pháp sau đó, chỉ mở notes sau khi cả hai vòng đã khóa. Không sửa điểm narrative khi biết packet/condition.

Hai tổng 100 được báo riêng. Confirmed CF→FAIL, unresolved material concern→HOLD, bất kể tổng cao. Reviewer bất đồng critical phải hòa giải bằng source/ledger/oracle, không trung bình để xóa lỗi. Coordinator có thể kiểm arithmetic độc lập nhưng phải ghi self/integration check, không giả đó là third reviewer. Chỉ reveal mapping sau khi hai vòng raw evaluations của cả hai reviewers đã lưu.

### Coding exposition cho H3

Reviewer phân loại từng đoạn theo chức năng trội: **E** narrator giải thích facts/khái niệm, không có action/discovery/decision đang làm đổi trạng thái cụ thể; **S** hành động/nhận ra/lựa chọn/hệ quả là chức năng trội; **M** hỗn hợp hoặc chưa tách chắc. Thoại giải thích có thể vẫn là E. Lưu bảng locator→code→units; `E share = E units/total script units`, báo cả M share và bất đồng. Không ước lượng phần trăm rồi gọi measured. E cao không tự là lỗi mọi genre; đọc theo brief. Không đủ coding thì H3 inconclusive.

## 7. Hypotheses và quy tắc kết luận định trước

Với mỗi reviewer/brief, tính mean của hai replicates cho mỗi condition rồi lấy B−A. Báo cả từng replicate và range; điểm của hai reviewers không tạo thêm independent scripts. Dùng weighted points đúng rubric, không đổi weights sau thấy kết quả. Không dùng p-value, causal effect estimate hoặc “phần trăm cải thiện khả năng viết” từ mẫu nhỏ này.

| H | Measures | Supported within sample khi |
|---|---|---|
| H1 — Character journey & causality | N01+N06 và chiều Narrative causality trong rubric cũ, tách riêng | Cả hai reviewers có delta dương cho journey và causality trên **cả hai brief**, không thêm CF |
| H2 — World depth & conflict | N02 và N04 riêng | Cả hai measures có delta dương ở cả hai reviewers trên cả hai brief; evidence chỉ được chi tiết nào tác động lựa chọn |
| H3 — Không tăng gánh exposition | N08 và E share, cùng coded M/S context | N08 không giảm và E share không tăng với cả hai reviewers trên cả hai brief; gọi observed maintenance, không formal non-inferiority |
| H4 — Duy trì integrity | CF status; số material unsupported claims/contradictions theo cùng severity; traceability | Mọi B không có confirmed CF và không nhiều material unsupported claims/contradictions hơn A trong từng brief; material HOLD khiến kết luận inconclusive |
| H5 — Ending có ý nghĩa hơn | N10 và locator câu hỏi đầu→hành trình→câu trả lời | Cả hai reviewers có delta N10 dương trên cả hai brief, không suy cảm xúc thực của khán giả |

Các direction rules là quy ước nội bộ thận trọng, không một test thống kê. Mean dương không che một replicate đi ngược hoặc điểm target khác giảm; phải trình bày từng output và đối chứng cụ thể.

Disposition mỗi H: **Supported within sample** nếu đúng rule; **Not supported** nếu dữ liệu đủ mà neutral/ngược và không có benefit material; **Trade-off observed** khi có cải thiện cùng suy giảm theo measures/briefs/replicates; **Inconclusive** khi thiếu evidence, reviewers disagree direction, material HOLD hoặc control/exposure failure khiến không thể quy chênh lệch. Không dùng inconclusive để che negative result rõ. Tín hiệu thuận một brief được báo cục bộ, không đủ overall support khi brief còn lại không thuận. Tổng Narrative Quality là chẩn đoán bổ sung, không thay bảng H.

## 8. Evidence, reproduction và limitations

Hồ sơ cần: protocol; packets/source registers/preplot audit; common+method author prompts; freeze/hash/time; run manifest; notes/fiction ledgers; raw initial/revision/final; assignment mapping; hai raw narrative và integrity evaluations; audit/disposition; comparative findings; reproduction instructions. Manifest ánh xạ run IDs→task/config/paths/hashes thực, không điền telemetry bịa.

Artifact audit phải tính lại hashes, lengths, ledger arithmetic, score sums và H-dispositions từ raw ratings. Rerun cần đúng prompt/context/config biết trong context mới; serving snapshot/seed/hidden context unknown → không hứa byte-identical. Dữ liệu nguồn chỉ link/paraphrase khi chưa có quyền redistribution; không commit raw transcript.

Giới hạn định trước: hai topics, hai generations/condition, model/author variance chưa tách; model reviewers có bias chung, rubric mới chưa validation, reviewer có thể đoán từ text, unseen transfer chỉ theo lịch sử lab, revised final không cùng effort thực tế, không có audience study/read-aloud measurement. Kết quả không tự validate patterns hay authorize production skill/agent. Không có result trong protocol này; coordinator báo actual execution và mọi thiếu hụt so kế hoạch khi bàn giao Phase 01.
