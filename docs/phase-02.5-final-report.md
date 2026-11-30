# Phase 02.5 — Final Writing Standard & Studio Blueprint

Ngày 30/11/2026. Baseline bảo vệ: `004def026347faa40bd6c838a8fbc125b9605c5d`. Trạng thái: **hoàn tất tài liệu và kiểm tra trong phạm vi Phase 02.5; chờ người dùng review**. Không thực hiện Phase 03.

## Kết quả và quyết định chính

Lab đã có một tiêu chuẩn vận hành nội bộ ban đầu cho **Immersive Business, Career & Life Journey Storytelling**, workflow từ đề tài đến bàn giao và blueprint đủ nhỏ để thử triển khai sau khi được giao. Đây là chuẩn làm việc dựa trên các passage, revision và giới hạn đã quan sát; không phải phương pháp khoa học đã validated, chứng nhận xuất bản hoặc production readiness.

Bản sắc nằm ở người có năng lực và tham vọng đi qua những vị thế mới, chịu hệ quả từ quyết định và thế giới, học cách nghề/doanh nghiệp vận hành trong khi đời sống cũng thay đổi. Kết để người nghe tự cân nhắc được/mất. Ngôi hai là ưu tiên, không bằng chứng tự tạo immersion. Không bắt nhân vật mở công ty, tăng quy mô, thành công hoặc rút ra cùng một bài học.

Thiết kế chọn **một owner viết toàn tác phẩm và một critic độc lập**. Research có thể gộp vào owner; auditor chỉ tách khi rủi ro cần. Không tạo 15 roles, production agent/skill, retrieval service hoặc orchestrator. Quyền chuẩn hóa của người dùng được áp dụng cho phase hiện tại; các câu dừng Phase 01 trong AGENTS lịch sử được giữ nguyên, không dùng để phủ định yêu cầu mới.

## Gói bàn giao

Điểm vào: [standards/README](../standards/README.md). Chọn tài liệu theo công việc, không nạp toàn bộ gói vào mọi lượt agent.

| Tài liệu | Mục đích và giới hạn |
|---|---|
| [Writing Standard v1.0](../standards/narrative-writing-standard-v1.0.md) | MUST về integrity/brief/continuity/originality, SHOULD về craft theo bối cảnh, MAY về công cụ. Nhân vật, bảy chiều journey, nghề, tiền và kết được gộp vào một tài liệu theo module. |
| [Evidence map](../standards/evidence-to-standard-map.md) | Gold có timestamp/CSV Index; E01–E18 có passage, lý do, phạm vi, failure mode, phản chứng và evidence status. |
| [Research Standard v1.0](../standards/research-standard-v1.0.md) | Câu hỏi nghề đa chiều, nguồn độc lập/địa phương/người làm nghề, phạm vi luật, claim–simulation và tác động lên quyết định. |
| [Editorial Standard v1.0](../standards/editorial-standard-v1.0.md) | Đọc actual text, chỉ passage tốt/yếu, severity và cách xác minh; bảo toàn disagreement và phạm vi draft/final. Không đổi rubric. |
| [Known failure modes](../standards/known-failure-modes.md) | Bao phủ F01–F68 với provenance/gaps; nhóm rủi ro để chọn cách xử lý, không tạo 68 luật. |
| [Writing workflow](../workflows/standard-writing-workflow-v1.0.md) | Mười bước, năm gate, một lead writer và một revision chính. Có thể gộp hồ sơ, không bắt 12 file cho mọi script. |
| [Studio blueprint](../architecture/studio-blueprint-v0.1.md) | Trách nhiệm, dependency, ownership, context, failure/stop và quyền; so phương án giữ thủ công với chia nhiều vai. |
| [Agent proposal](../architecture/agent-catalog-proposal.md), [skill proposal](../architecture/skill-catalog-proposal.md) | A0–A3 là ranh giới trách nhiệm; S1–S4 là gói quy trình ứng viên. Chưa có executable hoặc admission production. |
| [Execution profiles](../architecture/execution-profiles.md) | Lite/Standard/Deep, progressive loading, hạn mức nghiên cứu và giới hạn telemetry. |
| [Phase 03 plan](phase-03-implementation-plan.md) | Tám bước từ foundation đến end-to-end, dependency, output, smoke test đề xuất và human gate. Toàn bộ smoke tests chưa chạy. |

## Nền bằng chứng và những gì không được suy ra

Coordinator đã đọc trực tiếp toàn bộ năm final scripts: 001, 002, 003 V1, 003 V2, 004; toàn bộ 769 dòng gold; Playbook v0.2, Guide v0.1/v0.2 và các báo cáo/tracker liên quan. Specialist riêng đọc đầy đủ 18 hồ sơ lịch sử gồm reports, hai trackers và editorial-review/revision-log pairs của năm flagship. Không nhận rằng coordinator đã tự đọc mọi raw review lịch sử. Các passage dùng cho quyết định chuẩn hóa được đối chiếu lại với actual text.

Gold được dùng để quan sát cách kinh nghiệm tạo quyền biết và điểm mù, cơ hội có phản chứng, đổi vị thế làm đổi ý nghĩa niềm tin, nghĩa vụ kéo dài và kết nhìn lại công/vốn. Ví dụ: Index 65–100, 00:02:22.292–00:03:40.612 cho việc xét lại cơ hội; 410–428, 00:14:45.541–00:15:31.021 cho đổi vai trong công nợ; 729–769, 00:26:37.389–00:28:11.709 cho lựa chọn cuối hành trình. Đây là quan sát cấu trúc, không xác minh thị trường, luật hoặc phép tính trong reference. Không sao chép lời dẫn hoặc lộ trình chương để làm standard.

Các kết quả âm và phản chứng vẫn giữ: EXP-001 hòa không chứng minh tương đương phương pháp; EXP-002/003 chưa xác lập ưu thế tổng thể hoặc narrative gain nhờ nhiều research hơn. Comparative 001/002 ưu tiên khác nhau tùy tiêu chí và có bất đồng. Xem [Phase 00](phase-00-final-report.md), [Phase 01](phase-01-final-report.md), [Phase 01.1](phase-01.1-final-report.md) và [comparative 002](../projects/FLAGSHIP-002/comparative-evaluation.md). Không chấm lại hoặc sửa kết quả để ủng hộ standard mới.

Phân biệt Observed in successful passages, Editorial convention, Reusable candidate, Experimental observation và Unvalidated hypothesis. Nhãn claim SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED/SIMULATION là lớp khác; VERIFIED luôn cần oracle và phạm vi. Sự nhất quán của ledger không chứng minh kinh doanh khả thi, còn người dùng chấp nhận hướng đi không thay dữ liệu người nghe.

## Retrospective sanity check trên actual scripts

**Coordinator self-review**, không benchmark độc lập, không held-out test, không chấm lại lịch sử. Locator là dòng của final tại baseline. Mục tiêu là tìm xem standard có nhận ra vấn đề mà vẫn giữ passage tốt, kể cả phản chứng với hướng dẫn.

| Tác phẩm và passage | Hướng dẫn nhận ra điều gì | Phản chứng, phần cần giữ và giới hạn |
|---|---|---|
| [001](../projects/FLAGSHIP-001/final-script.md), L89–109 và L155–165 | N1/EDR2 nhận ra phạm vi một ca và cách báo khách đáp ứng own occupational-drama brief, nhưng chưa là hành trình gây dựng kinh tế của mục tiêu chung. Không đổi nhãn để gọi economic fit. | N2 giữ Thu muốn học ở nơi khác và không muốn làm chủ; Hạnh phải nghe thay vì mua sự ở lại. Kết gọi đúng giờ có ý nghĩa đối với lời hứa của tác phẩm. Ép thêm thị trường/vốn dài hạn sẽ phá brief cũ. |
| [002](../projects/FLAGSHIP-002/final-script.md), L69–95 và L135–147 | N3 nhận ra đối thủ gộp kiểm/đổi vào chào hàng; N5 nhận ra tiền đã chi khác vật tư đã dùng. N2/N4/EDR2 vẫn bắt được nhân vật trừu tượng, P2 cơ học và kết dồn nhiều con số. | Cắt mọi số sẽ mất cơ chế tồn kho và công trực tiếp. Đối thủ Bình có lựa chọn kinh doanh hợp lý, không chỉ làm chướng ngại. Own economic brief đạt hơn về cơ chế không đồng nghĩa nhập vai tốt hơn 001. |
| [003 V2](../projects/FLAGSHIP-003-V2/final-script.md), L91–141, L145–151 và L157–175 | N3 nối tiền phòng góp thêm, điều khoản xưởng, công suất tủ dư, mất lối đi và hồi phục không lấy lại hết khách. N6 nhìn cả sống/làm/vốn khi điều kiện thuê đổi. | C7 dồn nhiều yếu tố khiến tải nghe tăng; N4 không thưởng độ dày. Cảnh mẹ hỏi có ngủ được không và Mai được quyền xử lý phải giữ vì nó làm cụ thể cái giá/tự chủ, dù không thêm doanh thu. V1 có những đoạn nghề và nhịp kể gọn đáng giữ; V2 sâu hơn không tự là narration tốt hơn. |
| [004](../projects/FLAGSHIP-004/final-script.md), L95–119, L193–213, L225–235, L245–277 và L283–305 | N2 nhận ra sai lầm từ áp kinh nghiệm cũ vào nghiệp vụ mới; N4 giữ ca hàng trả đổi chức năng khi thử tiếp quản; N5 hỏi ai mua/giao/thu để kiểm recovery compression và công chủ chưa vào giá. | Lựa chọn của Duy vẫn thường hợp lý ngay sau lời nhắc; Lan có nguy cơ làm người đặt câu hỏi đúng lúc. C8 nén nhiều đợt việc; dữ liệu trong ledger không tự làm chúng sống trong lời kể. C9 thành công chuyển giao làm mất phí hỗ trợ là xung đột riêng ngành, cần bảo vệ; không ép founder phải làm sai thêm cho đủ finding. |

Những giới hạn phiên bản ảnh hưởng diễn giải: review so V1/V2 từng đọc snapshot trung gian của 003 V2; hậu kiểm bản chốt tập trung bảy thay đổi, không phải fresh full comparative verdict. Critic và auditor của 004 đọc draft; kiểm final được ghi là coordinator self-review. Retrospective này không đổi phạm vi của họ. Xem [003 V2 review](../projects/FLAGSHIP-003-V2/editorial-review.md), [revision](../projects/FLAGSHIP-003-V2/revision-log.md), [004 review](../projects/FLAGSHIP-004/editorial-review.md) và [revision](../projects/FLAGSHIP-004/revision-log.md).

### Kiểm khả năng standard gây hại

- **Cảnh tốt bị cắt:** deletion test hiện xét nhân quả, con người, cảm giác thời gian và lời hứa. Thu ở 001, bữa ăn với mẹ ở 003 V2 và Duy chờ Huy tự làm ở 004 đều có chức năng; không cần thêm giao dịch hoặc bài học mới để được giữ.
- **Một plot cho mọi ngành:** bảy journeys là chiều thiết kế; concept count, trình tự mười giai đoạn, belief reversal và kết so lương đều không bắt buộc. Khách lớn/công nợ/ủy quyền vẫn có nguy cơ thành quán tính; cần xem actual concept mới, không thể loại nguy cơ bằng lời cấm.
- **Quá nhiều hồ sơ:** workflow cho phép gộp brief/design, research, review và revision note; chỉ tách bản nháp, raw review và bản cuối khi khác quyền/phiên bản. Các catalog chỉ để triển khai sau, không đưa toàn bộ vào mọi task.
- **Quy tắc xung đột:** kinh tế sâu không đồng nghĩa dày số; nguồn đủ số không đồng nghĩa đủ nghề; review độc lập không đồng nghĩa model khác; human acceptance không giải phóng HOLD trọng yếu. Liên kết phục hồi là điều kiện nhân quả, không năm cảnh bắt buộc.

Đối chiếu trên cho thấy standard dùng được để chỉ đúng vấn đề và bảo vệ phản chứng trong tập đã biết. Chưa chứng minh người viết mới áp dụng được, reviewer đáng tin hơn hoặc các tác phẩm tương lai đa dạng hơn.

## Findings và khoảng trống còn mở

[Consolidation](../standards/known-failure-modes.md) giữ disposition theo phạm vi thay vì tuyên bố mọi finding RESOLVED. Các lỗi về thiếu hành trình, thế giới, nghề tiếp tục phát triển và tầm nhìn đã có thay đổi quan sát được ở từng output; các vấn đề nguồn thực tế/địa phương, narration, reviewer reliability, founder idealization, recovery và supporting-character agency còn PARTIAL/OPEN.

**F21–F28 chưa có định nghĩa global truy được** trong vùng tracker/report/nội dung đã tìm. Chúng giữ UNMAPPED từng mã, không được thay bằng đoạn mang cùng locator trong script. **F62–F68 là mapping đề xuất mới theo thứ tự bảy chủ đề của prompt**: tham vọng cụ thể; founder có khuyết điểm; phục hồi có căn cứ; research địa phương; mục tiêu nhân vật phụ; kiến thức không rời module; nuôi sống doanh nghiệp và founder. Chưa giả rằng đây là các tên lịch sử đã được xác nhận. Khoảng trống này giới hạn consolidation, không ngăn bàn giao phần có evidence.

F08 vẫn chưa có lượt đọc/nghe đo thực. Lời người dùng đồng ý sẽ nghe bản cuối là ý định, không là dữ liệu. Không thêm practitioner interview, fieldwork, source revalidation pháp lý toàn bộ hoặc audience experiment trong phase này.

## Review độc lập và các sửa đổi sau review

Dùng skill global **expert-orchestration** để chọn hai nhiệm vụ cần judgment độc lập, không tạo role mới. Native collaboration interface không khả dụng ở lúc dispatch nên dùng Codex CLI specialist tạm thời, scope read-only. Cấu hình invocation yêu cầu `gpt-6-astra / ultra / priority` theo chỉ đạo tạm của người dùng; đây không là serving telemetry được xác nhận. Không có sidebar chat mới.

| Nhiệm vụ | Phạm vi, kết quả và giới hạn |
|---|---|
| `narrative025_history_audit` — instructions của research_assistant | Đọc đủ 18 hồ sơ, kiểm 18/18 byte nguyên so baseline; giữ kết quả âm, disagreement và phạm vi review lịch sử. Không đánh giá lại actual scripts, không đọc gold, không tái kiểm nguồn ngoài hay ledger. |
| `narrative025_blueprint_review` — instructions của ai_engineer | Đọc AGENTS và đủ bảy tài liệu trước sửa: writing standard, workflow, bốn file architecture, Phase 03 plan; 374 dòng theo receipt. Nêu hai Major, không thấy Critical trong phạm vi đọc. Không mở toàn policy/roster/reports được liên kết, không kiểm runtime implementation. |

Hai findings blueprint được nhận và sửa:

1. **G4/HOLD:** lời cũ chỉ yêu cầu không giấu unknown trọng yếu, có thể bị hiểu là công khai rồi cho qua. Nay G4 bị chặn tới khi có bằng chứng hoặc claim/phạm vi thực sự thu hẹp và kiểm lại. Sửa workflow, editorial standard, blueprint và Phase 03 plan; vẫn cho giao bản partial với G4 HOLD.
2. **Hạn mức research:** retry một lần không giới hạn số lần tìm hợp lệ. Nay task chọn hạn mức tổng quan sát được theo thời gian/lượt truy xuất, tính cả retry; chạm mức trả synthesis có nguồn/gaps và trạng thái phù hợp. Sửa execution profiles, S1, A1, workflow, blueprint và smoke proposal 03.1. Không khẳng định đây là nguyên nhân đã chứng minh của overhead Phase 02.4.

Coordinator tự hậu kiểm các thay đổi, làm rõ tác giả tự đổi vai vẫn là self-review, ngưỡng tám nguồn không được lách bằng nhãn Lite, và câu hỏi kiểm phục hồi không là thứ tự kể bắt buộc. Sửa bảng Markdown thiếu delimiter và khoảng trắng để tài liệu đọc được. **Reviewer blueprint chưa đọc bản sau sửa; không cấp verdict độc lập cho revision này.** Không cần thêm vòng review chỉ để đạt nhãn thuận lợi.

Raw hai review giữ cục bộ ngoài Git; report này lưu scope/findings/disposition, không tái phân phối runtime logs có nội dung nguồn. SHA-256 để đối chiếu bản raw tại thời điểm bàn giao:

- History: `4891e42fa916955884ca7ad8ae9137c128a0823beb2da1b57275593149f1a1a0`.
- Blueprint: `f80a4ec14f57d6cd287e50ac8d8481e3c4b896566d86f77f521e29fd8d9a8ae4`.

Raw nằm tại `/private/tmp/narrative025-history-raw.md` và `/private/tmp/narrative025-blueprint-raw.md`; không phải hồ sơ portable trong repository. Runtime tương ứng dùng cùng stem với hậu tố `-runtime.jsonl`. Bản tổng hợp và giới hạn review trong report vẫn dùng được khi các file tạm không còn.

## Kiến trúc, reuse và chi phí điều phối

A0 gộp direction, character/world/journey và writing để giữ state/giọng. A1 gộp industry/market/regulatory research theo câu hỏi; A2 thực sự độc lập với tác giả; A3 chỉ tách integrity khi oracle/phạm vi lớn. Có thể một critic làm bounded integrity nhưng phải phân biệt loại output. Domain practitioner tham gia khi cần judgment vượt nguồn, không biến AI generalist thành người đã làm nghề.

Reuse `research_assistant`, `business_analyst` cho câu hợp đồng/quy trình phù hợp, main coordinator và skill `expert-orchestration`. `ai_engineer` tư vấn context khi cần, không thay critic văn chương. Không dùng game narrative chỉ vì có chữ narrative; skill media/UI ngoài scope. S1–S4 lần lượt gói industry evidence, journey-design/script ownership, independent critique và integrity/financial trace. Một candidate custom role critic là khả năng tương lai nếu assignment lặp cần persistence, không yêu cầu cài ngay. `skill-creator` chỉ dùng khi việc viết skill được mở.

[Execution profiles](../architecture/execution-profiles.md) ghi quan sát Phase 02.4: intake/context chung có đọc chồng giữa specialist; legal có nhiều calls nhưng thiếu synthesis cuối, founder có output một phần rồi lỗi capacity. Việc critic đọc actual script độc lập là cần thiết. Không thấy command string lặp y hệt trong từng invocation ở phép đếm hẹp không chứng minh không chồng nội dung. Nguyên nhân overhead chưa được isolate.

Phase 02.5 có terminal counters `turn.completed.usage`: history **2.017.265 input / 28.464 output**, blueprint **177.123 / 13.835**. Đây là raw counters, chưa rõ semantics kế toán/billing; không cộng thành tổng toàn phase hoặc quy USD. Không có telemetry đáng tin cho total main-session, chi phí và thời gian toàn phase. Không khẳng định đã giảm tokens.

Progressive loading đi từ core identity → standard cho task → nguồn liên quan → state/version hiện hành → historical example khi cần. Handoff ngắn không thay whole-script input cho full critique. Lite không hạ integrity; Standard tách research khi có ích; Deep thêm audit theo risk. Hạn mức và kiểm deliverable được chọn trước khi thêm hạ tầng mới.

## Trả lời trực tiếp 11 câu hỏi bàn giao

1. **Phương pháp nào đáng giữ?** Tham vọng có nền năng lực; sai từ experience gap có giới hạn; nghiên cứu đổi lựa chọn; state/hệ quả đi qua nhiều giai đoạn; thế giới có lịch riêng; tri thức nghề quay lại với chức năng mới; kết đối chiếu công/vốn/đời sống; critique và revision theo đúng phiên bản. E02–E09, E12, E16–E18 có ví dụ và phản chứng, chưa là bảo đảm phổ quát.
2. **Phương pháp nào chưa đủ bằng chứng?** Ưu thế ngôi hai, bảy journeys, ba concepts, một số lượng nguồn hoặc một cấu hình nhiều agent trong việc tăng immersion/quality/cost-efficiency. Chưa có dữ liệu audience hoặc prospective use của standard. Những kỹ thuật này giữ đúng nhãn candidate/convention/hypothesis.
3. **Quy tắc nào dễ tạo công thức?** Mười giai đoạn cố định; khách lớn rồi mất khách; founder luôn sửa đúng; mỗi chương một kiến thức; luôn đảo niềm tin; luôn so lương cũ và kết bằng tin nhắn. Không chuẩn hóa chúng thành MUST; kiểm sâu engine và nghề trên actual concept.
4. **Lab khác AI viết truyện thông thường ở đâu?** Ở cam kết vận hành: hiểu cơ chế nghề, nối claim với nguồn/assumption, giữ trạng thái có thể kiểm, để tham vọng và đời sống tác động quyết định, có critic riêng và bảo toàn revision. Đây là định vị/contract, không claim đã đo vượt mọi hệ viết truyện khác.
5. **Workflow tối thiểu?** Brief → research đủ cơ chế → concept/journey/outline gọn → một writer viết draft → critic độc lập và integrity theo risk → một revision chính/recheck → final sạch, nguồn và giới hạn → người dùng đọc. Mười bước có thể gộp việc/hồ sơ; năm gate giữ trách nhiệm chứ không tạo năm lần xin phép.
6. **Cần bao nhiêu agent độc lập?** Tối thiểu hai execution contexts tổng cộng: writer/coordinator và critic, hoặc một writer cùng người thật đã review. Thường thêm researcher thành ba; auditor là context thứ tư khi cần, không bốn vai đồng thời hoặc bốn agent phải cài. Độc lập quan trọng nhất ở judgment của critic với tác giả.
7. **Skills nào thực sự cần xây?** Nếu Phase 03 được mở, ưu tiên thử contract S3/S4 vì lỗi scope/version/integrity cần tái kiểm; sau đó S1/S2 nếu đóng gói giúp task lặp. Bốn bundle là đề xuất có thể hợp nhất; không skill riêng cho mỗi hook, finding hoặc hành trình. Chưa đủ bằng chứng bắt buộc cài cả bốn.
8. **Skills nào tái sử dụng?** Expert-orchestration cho routing/handoff; skill-creator khi thực sự triển khai. Năng lực research_assistant là agent remit, không gọi nhầm là skill. Documents/PDF/spreadsheets chỉ dùng theo artifact thật, không phụ thuộc mặc định của Markdown script.
9. **Tránh context bloat thế nào?** Tải từng module/câu hỏi, đưa locator và current state; không dán mọi report/corpus. Giữ whole actual script cho nhiệm vụ đọc toàn bản; hạn mức research gồm retry và bắt buộc synthesis khi dừng; kiểm output thực thay vì chỉ terminal success.
10. **Phần nào cần human review?** Bản sắc và mức cứng của standard; mapping F62–F68; đọc/nghe lời dẫn và hiểu đúng số; practitioner realism/local/legal claim vượt phạm vi; actual output và quyết định admission/publish. Không biến ý định sẽ đọc thành human validation đã có.
11. **Đã đủ chuyển Phase 03 chưa?** **Đủ cơ sở đề xuất một Phase 03 có giới hạn sau khi người dùng review standard/blueprint.** Chưa đủ để tự triển khai hoặc gọi production-ready. Bắt đầu từ contract/smoke nhỏ và một nhiệm vụ được giao, có counterexamples; không cần giả đã đóng mọi finding, cũng không cần dựng studio lớn trước khi viết.

## Kiểm tra bàn giao và baseline

Phép kiểm tĩnh/byte không thay đánh giá hay/dở. Không chạy lại experiment, benchmark, ledger historical hoặc luật của các truyện cũ. Verification được giới hạn vào artifact Phase 02.5 và tính bảo toàn baseline.

| Kiểm tra | Kết quả và oracle | Giới hạn |
|---|---|---|
| Baseline | **PASS: 417/417 tracked paths** có byte trùng blob tại `004def026347faa40bd6c838a8fbc125b9605c5d`; dùng `git ls-tree`, `git cat-file` và đọc file hiện tại. | Chứng minh bảo toàn tệp, không tái xác minh nội dung lịch sử. |
| Gold | **PASS:** SHA-256 `d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af`, 769 Index liên tiếp, không nằm trong Git index. | Chưa đối chiếu audio hoặc quyền tái phân phối; raw vẫn chỉ dùng cục bộ. |
| Evidence locators | **PASS:** 13 khoảng timestamp/Index trong bảng gold khớp Start/End ở CSV; các passage của retrospective được đối chiếu với actual final tại baseline. | Timestamp đúng không chứng minh diễn giải hoặc factual claim đúng ngoài đời. |
| Tài liệu mới | **PASS:** 13 Markdown files, 87 local link references tới tệp tồn tại; bảng có delimiter và số cột nhất quán; không trailing whitespace hoặc ký tự thay thế. | Link-check chỉ kiểm đích cục bộ; không crawl lại web hoặc xác nhận bằng chứng thị trường/pháp luật. |
| Phạm vi Git | Chỉ thêm đường dẫn Phase 02.5 so baseline; giữ `main`. Không raw transcript, runtime log, executable agent/skill hoặc historical mutation trong delta. | Không push/publish; không có Phase 03 implementation. |
| Contracts | Coordinator tự đối chiếu hai context tối thiểu, A0–A3, S1–S4, năm gates, G4/HOLD và hạn mức research giữa standard/workflow/catalog/plan. | Đây là kiểm nhất quán thiết kế; smoke tests và quyền runtime tương lai **NOT RUN**. |
| Chất lượng và acceptance | Retrospective self-review có ưu điểm/phản chứng; hai independent tasks có scope và disposition. | Reviewer blueprint chưa đọc revision; human/practitioner/listening validation **NOT RUN**, human acceptance **PENDING**. |

Receipt chi tiết cục bộ: `/private/tmp/narrative025-final-verification.json`; script kiểm tĩnh: `/private/tmp/narrative025-verify.py`. Chúng không đi vào Git. Sau commit có thể kiểm lại bảo toàn lịch sử bằng `git diff --name-status 004def0..HEAD` (chỉ các path mới nêu trên), `git status --short` và đối chiếu từng blob baseline nếu cần. Phép kiểm được chạy lại sau khi đóng report; số link trên tính reference xuất hiện, không số đích duy nhất.

Acceptance của phase được phân biệt như sau: deliverables, consolidation có ghi gap, retrospective và kiểm bảo toàn **đã hoàn thành**; evidence F21–F28 **thiếu provenance**; nhãn validated/production readiness **không được cấp**; quyết định dùng standard và mở Phase 03 **chờ người dùng**.

## Git và điểm dừng

Làm tiếp trên `main`; không tạo branch mới, không push hoặc rewrite history. Các commit Phase 02.5:

- `4b4995f` — `standards: ground internal writing and review standards in script evidence`.
- `6cc9525` — `workflow: consolidate findings and define minimal writing gates`.
- `1d1f1f8` — `architecture: define lean studio and resolve review contract gaps`.
- Commit đóng báo cáo: `docs: complete phase 02.5 retrospective and handover`; hash được xác định sau commit bằng `git log --oneline 004def0..HEAD`, không tự ghi một hash tương lai vào chính nó.

Đề nghị người dùng review [Writing Standard](../standards/narrative-writing-standard-v1.0.md) trước, rồi [Blueprint](../architecture/studio-blueprint-v0.1.md). Quyết định tiếp theo thuộc người dùng: chấp nhận/sửa chuẩn và có mở phạm vi Phase 03 hay không. Phase 02.5 dừng ở đây; không tạo kịch bản mới hoặc executable để kéo dài công việc.
