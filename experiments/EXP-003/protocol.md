# EXP-003 — Research Depth Ablation, protocol v0.1

Ngày thiết kế: 2026-11-29, Asia/Ho_Chi_Minh. **Trạng thái: protocol đã soạn; chưa freeze, chưa ghi nhận run/result.** Coordinator freeze sau calibration, source checks và packet audit trước author đầu tiên; manifest ghi trạng thái thực tế. Đây là một cặp thăm dò, không đủ để ước lượng biến thiên generation hoặc hiệu quả phổ quát của research depth.

## 1. Câu hỏi và design

Research sâu có giúp câu chuyện cụ thể, đáng tin và có xung đột khả tín hơn, hay chủ yếu tăng lượng thông tin/gánh exposition? Chủ đề chung: **kinh tế của một tiệm giặt sấy**. Dùng lại development domain được công khai, không coi đây là holdout của EXP-002. Không cho tác giả đọc scripts hoặc findings EXP-002; không đưa plot cũ của EXP-001 vào packet.

| Run ID | Condition | Method | Lượt |
|---|---|---|---:|
| E3-R1-01 | R1 — Basic Research | B — Research-first Narrative Simulation | 1 |
| E3-R2-01 | R2 — Deep Research | B — Research-first Narrative Simulation | 1 |

Hai lượt có context mới riêng, cùng named role/configured model/effort nếu khả thi; cùng brief/khán giả/POV, common prompt, phương pháp B, script budget và revision budget. Chỉ thay packet pointer/content được thiết kế cho treatment. ID hoặc tên thư mục thực có thể khác nếu manifest ánh xạ rõ hai run này; không đếm revision hoặc hai ratings như replicate. Có đúng kế hoạch2 scripts, không tự nhận đã thực hiện từ protocol.

## 2. Manipulation — khác ở research packet

**R1 core:** kiến thức cơ bản đủ viết có trách nhiệm, quy trình tổng quan, dữ liệu/chi phí tham chiếu có context và ràng buộc quan trọng. Không tạo một packet cố tình sai, cắt mất fact an toàn thiết yếu hoặc buộc bịa số để làm baseline yếu. Nếu phát hiện core fact cần sửa/bổ sung, sửa cả hai trước freeze, giữ version record.

**R2 = cùng core + chiều sâu:** công việc theo thời điểm/ngữ cảnh, lỗi và ràng buộc vận hành, quan hệ khách/nhà cung cấp, kinh nghiệm nghề có provenance, chi phí dễ bỏ sót, lựa chọn khó, failure/counterexamples, chi tiết đời thường có giá trị, uncertainty/limitations. Nguồn nghề nghiệp không tự là hướng dẫn pháp lý/kỹ thuật phổ quát; giữ geography/date/type of equipment. Không dùng testimony như bảo đảm điều đó thường xảy ra với mọi tiệm.

Cả hai packet chỉ thiết lập thế giới và quyền fiction. Không đặt protagonist, mục tiêu cá nhân, sự cố sẽ xảy ra, chuỗi quyết định, financial outcome hoặc ending. Dùng dữ kiện có thể gợi cảnh nhưng tác giả chọn gì xảy ra. Trước freeze coordinator làm preplot audit và completeness audit, ghi core shared facts, R2 additions, source IDs/locators, packet whitespace size, claim/source counts và limitations. Manifest lưu paths/hashes thật; protocol không bịa packet đã tồn tại.

R2 context dài và research effort lớn hơn là một phần treatment. Không gọi đó là depth thuần túy tách khỏi context size, cơ hội dùng chi tiết hoặc mức chú ý của model. Không tính nhiều trang lặp một nguồn là nhiều bằng chứng độc lập. Nếu R2 bổ sung cả số liệu mới thay đổi cơ chế kinh tế, ghi rõ delta, không mô tả chỉ tăng “chi tiết” chung chung.

## 3. Authoring contract và budgets

Mọi lượt nhận nguyên [common authoring](../phase-01-authoring-common.md). Script sạch **2.100–2.250 whitespace units**, đếm toàn file final; development note **≤650 units** gồm planning product và fiction ledger; initial draft 1 và tối đa1 self-revision trước review. Lưu raw initial trước sửa, revision nếu có, final/hashes/counts/reasons. Final có thể byte-identical nếu không cần sửa; không best-of, không xem sibling, không thêm lượt do không thích kết quả. Sau budget vẫn lỗi thì giữ và báo noncompliance.

Phương pháp B giữ nguyên cho R1/R2: từ world rules và constraints trong packet, tác giả tự thiết kế character initial state/motivation/resources/relationships; trigger possibilities; decision alternatives/trade-offs/consequences/state transitions; story architecture/setup-payoff rồi lời dẫn. Không cấp outline/cốt truyện cho R2 dưới tên “case ví dụ”. Không bắt hai script cùng nhân vật/chương/biến cố/ending.

Nhân vật, đối thoại, đời sống và số liệu mô phỏng được tự tạo trong cùng factual contract; ghi fiction ledger và public simulation label rõ, không thêm factual claims/citation ngoài packet. Tiền, thời gian, resources và thứ tự thông tin được self-check bằng cùng checklist. Notes là artifact công khai, không yêu cầu lộ suy nghĩ nội bộ.

Độ dài này nhắm8–12 phút bằng giả định200–240 units/phút, khoảng8,75–11,25 phút; không đo actual narration. Không tạo audio hoặc production pipeline. Tiếng Việt có khoảng trắng chuẩn, không ghép từ để lách count. Không buộc nhiều số hơn để chứng tỏ đã dùng deep research.

## 4. Freeze và run provenance

Trước author đầu: hai calibration reviews/raw scores đã có; ambiguity được disposition; rubric narrative final freeze; R1/R2 facts/provenance/rights/preplot audited; brief/common+method prompts/protocol/budgets/sample matrix khóa. Ghi SHA-256/time và exact invocation. Không public preregistration nếu chỉ lưu repo. Nếu có generation trước freeze, công khai deviation/hồi cứu.

Ghi task/role/model configured/effort thực từ runtime evidence; serving snapshot nếu lộ; seed/temperature/token usage/latency/cost unknown nếu không được cung cấp. Không coi context length hoặc wall-clock task time là compute/cost/generation latency. Fresh context không bảo đảm isolation nếu chung filesystem, phải ghi actual input đọc và deviations. Không chia sẻ kết quả giữa authors hoặc chuyển findings của EXP-002 để tối ưu riêng một condition.

## 5. Blind review hai vòng

Coordinator khóa final hashes rồi hoán vị sang **randomized IDs trung tính**, lưu mapping/cách randomization/seed nếu có ngoài bộ tài liệu giao reviewer. Nếu chỉ tự chọn IDs, ghi neutral assignment thay vì giả randomization. Remove method/condition headers và filenames tiết lộ R1/R2, giữ nguyên script body/public fact-fiction notice. Coordinator biết mapping nên không double-blind. Hai reviewer khác authors và context mới; không đọc nhau trước khóa raw scores.

**Vòng1 narrative:** chỉ clean scripts + brief + [Narrative Quality](../../benchmarks/narrative-quality-rubric.md) cùng snapshot. Không packet, method/development notes, condition directory, mapping hoặc hypotheses. Chấm10 dimensions/anchors/points/NE với locators và counterevidence. Khóa raw points/nhận xét/hash; sau đó mới ghi reviewer guess về condition nếu muốn mô tả khả năng suy đoán. Không chỉnh text để che phong cách hoặc điều chỉnh điểm theo guess.

**Vòng2 integrity:** sau khóa vòng 1, giao packet/source register **trung tính đúng script được cấp**, cùng [rubric cũ](../../benchmarks/script-quality-rubric.md). R1 được audit với R1, R2 với R2; không đưa R2 cho R1 rồi phạt thiếu thông tin chưa được cấp. Không development/method notes trong hai vòng. Chấm8 dimensions và CF-01…08; audit material claims, ledger, chronology/capacity và fact-fiction. Packet length có thể tiết lộ treatment; ghi exposure và không sửa narrative scores. Reveal mapping chỉ sau hai vòng raw ratings của cả hai reviewer đã lưu.

Tách hai tổng 100; không gộp. Confirmed CF chặn chấp nhận dù tổng cao; material uncertainty→HOLD. Disagreement phải có source/ledger/oracle disposition, không lấy mean để xóa lỗi. Coordinator arithmetic check được ghi riêng khỏi reviewer independence. Notes chỉ mở sau khóa hai vòng nếu cần audit phương pháp.

## 6. Measures và hypotheses trước freeze

Mỗi script có hai ratings, vẫn chỉ một generation mỗi condition. Báo điểm từng reviewer, delta R2−R1 và locators; không p-value, effect-size causal estimate hay percentage improvement. Dùng cùng anchors/weights ở hai conditions, không sửa rubric theo outputs.

| H | Giả thuyết | Measures định trước | Hỗ trợ trong cặp khi |
|---|---|---|---|
| D1 | Deep packet tăng chất lượng chi tiết và immersion | N02, N03; detail→action/decision evidence | Cả hai reviewer có delta dương ở cả hai chiều; chỉ nhiều đồ vật/thuật ngữ không đủ |
| D2 | Deep packet tăng credibility và conflict realism | N01, N04 và alternatives/trade-off locators | Cả hai reviewer có delta dương ở cả hai chiều, không thêm causal gap material |
| D3 | Deep packet không làm lời dẫn nặng exposition/kém tự nhiên | N08 và E share theo coding dưới | Cả hai reviewer N08 không giảm, E share không tăng; đây là observed maintenance, không formal non-inferiority |
| D4 | Deep packet duy trì factual integrity | CF status, material unsupported/contradictory claims, traceability | R2 không confirmed CF và không nhiều material unsupported claims/contradictions hơn R1; material HOLD→inconclusive |
| D5 | Deep packet giúp ending có ý nghĩa hơn | N10 và câu hỏi đầu→hệ quả→ending locators | Cả hai reviewer delta N10 dương và chỉ rõ cơ chế từ hành trình, không suy audience effect |

Coding exposition độc lập theo từng đoạn: E giải thích facts/khái niệm không có action/discovery/decision đang đổi trạng thái cụ thể; S chức năng trội là trải nghiệm/hành động/nhận ra/lựa chọn/hệ quả; M hỗn hợp hoặc chưa chắc. Tính `E units/total script units`, báo M share, bảng đoạn/units và disagreements. Thoại có thể vẫn là exposition. Không coding đầy đủ thì D3 inconclusive; E cao không tự là lỗi mọi brief.

Mỗi H có một disposition: **Supported within sample** đúng rule trên trong cặp; **Not supported** khi evidence đủ mà neutral/ngược và không có benefit cần nêu; **Trade-off observed** khi một mặt cải thiện và một mặt giảm; **Inconclusive** khi reviewer disagree direction, thiếu evidence/coding, material HOLD hoặc controls thất bại. Không gọi neutral result là thua toàn bộ phương pháp, không dùng uncertainty để che lỗi rõ. Khi chỉ một reviewer thấy benefit, báo disagreement, không lấy average dương thành kết luận support.

## 7. Research cost/benefit assessment

Sau reveal, lập bảng R1/R2: packet units; core/additional claims; source count có phân biệt độc lập; nguồn/locator thật đã đọc; chi tiết nào được dùng để làm thay đổi hành động và chi tiết nào chỉ thêm exposition; errors/HOLD; ratings và E/M/S share. Ghi thao tác/time/chi phí research chỉ khi có record thật; nếu không có telemetry thì unknown hoặc qualitative effort có basis, không tạo mức tiền giả.

R2 cải thiện một chiều nhưng tăng exposition hoặc lỗi là trade-off. Nếu chỉ làm script dài/đầy jargon hơn mà không tăng các measures, ghi chưa chứng minh lợi ích. Nếu R1 đã dùng knowledge từ pretraining vượt packet, ghi contamination risk và audit claims, không tự quy mọi detail mới cho treatment. Không nhân bản kết quả một cặp thành kết luận “research sâu luôn tốt”.

## 8. Evidence và reproduction

Lưu protocol, basic/deep packet/source register và delta/preplot audit, common+method prompts, freeze/hash/time, manifest, notes/fiction ledgers, raw/revision/final scripts, assignment mapping, hai vòng raw evaluations, integrity audit/disposition, comparative analysis, cost/benefit assessment và limitations. Một file có thể chứa nhiều mục nếu traceable, không tạo placeholder.

Artifact audit cần tính lại packet/output hashes, units, money/time ledger, score sums, exposition coding và D1–D5 dispositions. Rerun generation chỉ có thể tái thực hiện quy trình/config biết trong context mới; serving snapshot/seed/hidden prompt unknown thì không hứa byte-identical. Không copy raw nguồn chưa rõ redistribution rights.

Giới hạn: một cặp; reuse development topic; R2 dài hơn/context size là treatment; stories tự thiết kế nên khác plot có thể ảnh hưởng điểm; model và rater variance chưa tách; reviewer có thể suy treatment từ text; không human audience, measured duration hoặc calibrated reliability. Protocol không chứa kết quả. Coordinator báo actual count/deviations nếu không đủ kế hoạch và dừng tại Phase 01; không tự tạo production skill/agent từ experiment này.
