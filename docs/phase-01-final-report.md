# Phase 01 — final report

Narrative Discovery & Writing Validation. Ngày bàn giao: 2026-11-29, Asia/Ho_Chi_Minh. Phạm vi: Phase 01 theo master task của người dùng; dừng trước Phase 02. Kết luận phân biệt thực thi, quan sát biên tập và hiệu quả chưa được chứng minh.

## 1. Executive summary

Đã mở rộng và phân tích corpus, thực hiện calibration cùng hai experiment có 10 script thật, hai vòng review được che mapping, soạn playbook thử nghiệm và phát triển flagship mới **“Máy chưa sửa”** qua critique/audit/targeted revision. Kết quả không xác nhận phương pháp B tốt hơn conventional writing trong mẫu; sâu research chưa nâng điểm narrative ở cặp thử. Những finding âm và bất đồng được giữ nguyên.

Tám câu trả lời bắt buộc:

1. **Narrative Simulation tốt hơn conventional writing trong mẫu không?** Chưa thấy overall benefit. H1/H2 không được hỗ trợ; H3/H5 inconclusive; chỉ integrity maintenance H4 được hỗ trợ trong mẫu. A có năng lực và có bản được chấm cao hơn B.
2. **Deep Research làm chuyện tốt hơn hay chỉ tăng thông tin?** Chưa có tăng điểm world/immersion/credibility/conflict/ending. Gánh exposition theo hai coding giảm trong một cặp; chưa có phép đo đủ để kết luận nó chỉ tăng lượng thông tin. Không tách được depth khỏi context size, plot khác và model variance.
3. **Kỹ thuật có giá trị rõ nhất?** Trong văn bản: chi tiết ảnh hưởng việc đang làm, người phụ/khách có quyền tự quyết, và hệ quả làm đổi lựa chọn tiếp. Trong quy trình: truy nguồn/nhãn fiction, kiểm cash/timeline và targeted revision có locator. Đây là bằng chứng văn bản/kiểm cụ thể; chưa isolate narrative efficacy từng kỹ thuật.
4. **Điều gì chưa có bằng chứng?** Ưu thế phổ quát của simulation planning, second-person POV, recurring metric, hidden-cost reveal hoặc một kiểu ending. Sáu patterns chưa Validated. Không có retention, audience emotion hoặc nghe đo thực tế.
5. **Cảm giác AI còn ở đâu?** Narrator đôi lúc giải nghĩa lại hành động, thoại thương lượng khá tròn ý, cảnh tiền cần giữ nhiều khoản trong trí nhớ; main stories còn hội tụ sổ/lời hẹn/ranh giới. Xem đoạn cụ thể ở mục14/17 và final evaluation, không suy nguồn gốc tác giả chỉ từ một cụm từ.
6. **Flagship giống câu chuyện đáng nghe hơn bài giảng không?** Theo đọc biên tập trên chữ, có: người có mục tiêu riêng, lựa chọn phát sinh hệ quả, quan hệ đổi và câu hỏi được trả bằng hành động. Đây chưa là phán quyết người nghe; độ khả tín nghề và listenability cần kiểm ngoài lab.
7. **Có cần nghiên cứu thêm trước production agents/skills không?** Có. Cần corpus sát thể loại hơn, field evidence/working-professional review, human listening và đo reliability cùng trials lặp. Không tạo production agents/skills trong Phase 01.
8. **Năng lực nào đáng cân nhắc thành skill sau này?** Source/claim traceability, audit tiền–giờ–trạng thái, review narration có evidence và targeted revision. Chưa admission; cần nhu cầu lặp, contract, failure cases và benefit được kiểm, không chọn chỉ vì tên hay.

Các deliverable và receipt dưới đây phục vụ người dùng review; không tự coi Phase 01 được người dùng chấp nhận hoặc script được phép xuất bản.

## 2. Phase 00 baseline

Baseline được người dùng chấp nhận: `a0edf29f1c92236b1328b8f0fb0377905d7a29bc`, remote `https://github.com/khanhtran719/narrative-lab.git`. [Baseline receipt](phase-01-baseline.json) khóa 17 file thuộc EXP-001 và rubric cũ; không chấm lại hoặc chỉnh bytes của chúng. Các absolute paths lịch sử được [ghi nhận](phase-01-portability.md), không rewrite history. Phase 01 được giao qua master task mới, không phải tự mở phase.

## 3. Completed deliverables

Bốn case mới/ba canonical và một provisional, supplements CASE-001, reverse engineering bốn cấp, cross-case synthesis/counterexamples; dual rubric/calibration; tám generation EXP-002 và hai EXP-003 với đủ raw/notes/prompts/locks/reviews; narration guide/metrics/examples; playbook thử nghiệm bảy phần. Kịch bản flagship và gate cuối được báo riêng bên dưới. Số file không được dùng làm bằng chứng chất lượng.

## 4. Repository changes

Giữ Markdown/YAML/JSON/Git; mở rộng `research/corpus/CASE-002…005/`, `research/packets/phase-01/`, `benchmarks/calibration/`, `experiments/EXP-002/`, `experiments/EXP-003/`, `knowledge/writing-techniques/`, `frameworks/` và `projects/FLAGSHIP-001/`. [ADR007–012](architecture-decisions.md) nêu lý do/trade-offs: hai tổng điểm riêng, hai vòng review, data input mở, conditional corpus admission và flagship có revision không là benchmark. Không có frontend/backend, production agent/skill hoặc nội dung sản xuất phim.

## 5. Findings F01–F10 disposition

[Tracker](phase-01-findings-tracker.md) ghi root cause, evidence, verification và giới hạn từng finding. “Mitigated” là cải thiện có phạm vi, không chứng nhận hiệu quả tổng quát. F02 sửa được preplotting ở input mới; F03 có thang narrative bổ sung đã dùng thật; F07 che mapping vận hành trước lock; F09 dùng relative paths mới. F04/F06/F08/F10 còn partial vì corpus Việt, dữ liệu thị trường/thực địa, đọc đo và reliability chưa đủ. F01/F05 không được đóng chỉ vì có flagship hoặc nhiều patterns.

## 6. New corpus cases

|Case|Vai trò bằng chứng|Provenance / limits|
|---|---|---|
|002 “Chủ nghĩa tư bản…” — Mèo Giải Thích|Contrasting explanatory theory adaptation|Canonical video match;950 cues; chuyển thể Predictive History không là nguồn độc lập thứ hai; factual theory/forecast chưa verified|
|003 “Vì sao lẩu băng chuyền…” — attribution Ếch Biết Tuốt|Primary-themed economic model, contrasting form|343 cues người dùng; narrator tự nêu kênh; exact video/date unknown; identity provisional|
|004 “129 Cars” — This American Life|Supporting reported occupational/economic narrative|Official episode/transcript; Bob final sale hợp lệ giúp đúng129; không nói lý do loại một giao dịch khỏi October tally|
|005 “Tôi làm gì đằng sau ống kính?” — Người Trong Muôn Nghề / Andrew|Supporting first-person career essay Việt Nam|Full article Spiderum; written essay, không giả làm video/transcript; self-report earnings/work chưa ngoại kiểm|

[Admission](phase-01-case-admission-records.md) không đồng nghĩa mọi case là primary immersive hoặc verified transcript. Corpus 5 case có nhãn trội40/40/20% primary-themed/supporting/contrasting, primary001 và 003 provisional; chỉ xét canonical, primary1/4. Không đạt diversity định hướng60/25/15. Không thêm nguồn yếu để đủ quota. Raw của ba CSV bị ignore, rights redistribution unknown, không commit.

## 7. Cross-case narrative findings

[Matrix](../research/synthesis/cross-case-analysis.md) cho thấy nhiều cách tổ chức kiến thức: CASE-001 mô phỏng nghề/ngôi hai, CASE-002 lập luận lý thuyết/analogy, CASE-003 mô hình sensitivity, CASE-004 nhiều nhân vật/quota/deadline, CASE-005 self-reflection qua nghề. Chương và paragraph CSV do researcher phân đoạn, không tự là segmentation tác giả. Lấy mẫu quan sát, phép tính mô hình và học qua practice là ba cơ chế khác nhau.

Các finding quan trọng có locator; coordinator audit45 ranges mới và sửa9 legacy bounds CASE-001 có log. [Independent spot-check](phase-01-corpus-independent-review.md) đọc7 claim CSV và ending004, replay arithmetic003: sửa suy diễn “outside-period” và hạ practice005 thành adjacent/counterexample PAT002. Không phải full-line audit, không xác minh toàn bộ lịch sử/lý thuyết/thị trường, audio alignment hoặc retention.

## 8. Candidate patterns and evidence

[Catalog](../patterns/phase-01-catalog.md) giữ PAT001 recurring metric, PAT002 hypothesis-driven discovery, PAT003 role transition through objects, PAT004 decision & consequence, PAT005 hidden cost revelation, PAT006 opportunity-cost ending. PAT004/005 Hypothesis, các pattern còn lại Candidate. Có overlap grouping và 7 counterexamples; không tạo thêm15 skills theo tên techniques. Main experiments không isolate mỗi pattern nên không nâng pattern nào thành Validated/production skill.

## 9. Narrative quality rubric

[Narrative rubric](../benchmarks/narrative-quality-rubric.md) 100 đ: character10, world10, immersion15, conflict10, curiosity15, progression10, emotional10, language10, setup5, ending5. Mỗi chiều có anchors0/25/50/75/100, evidence/limits/NE. [Integrity rubric cũ](../benchmarks/script-quality-rubric.md) 100 đ được giữ nguyên. Hai tổng không gộp; CF01–08 chặn acceptance dù điểm cao. Đây là thang biên tập mới, chưa psychometric validation hoặc đo phản ứng khán giả.

## 10. Reviewer calibration

Bốn sample gốc×hai reviewer×hai rounds; giữ raw trước/sau clarification. Exact agreement8/40 cells mỗi round, không ép đồng thuận. Clarifications về ending mở, character credible dù sai và N08 được ghi trước main. [Final freeze](../benchmarks/calibration/final-freeze.json) lúc16:15:38+07, rubric SHA-256 `d41560636dbd6554d8d08fb2fe187c7262934593646b61f768b29df03cc15d73`. Không đổi weights sau thấy main.

Main vẫn có exact agreement36/100 narrativecells, coding298/399 đoạn theo hai raters (thô, chưa chance-corrected). Reviewer 1 dùng75 cho toàn bộ 100 cells main; reviewer 2 phân biệt nhiều hơn. Calibration đã thực hiện **không** chứng minh reliability/độ nhạy; quyết định tiếp tục exploratory và báo giới hạn, không gọi đây là benchmark được validate.

## 11. EXP-002 results

Đủ 8 bản: hai brief DEV giặt sấy/TRANSFER sửa xe máy, hai methods×hai replicates. A có brainstorm/character/outline/check đầy đủ; B thêm state/alternative/consequence planning. Cùng packet trong brief, quyền sáng tạo, target2100–2250 units, một initial và tối đa một self-revision; mọi initial thiếu length và mọi final đạt. Tám contexts mới, configured ai_engineer/gpt-6.1-sol/high, serving snapshot/seed/temperature/tokens/cost/latency unknown. Không chứng minh equal compute.

[Full comparison](../experiments/EXP-002/comparative-findings.md), [scores](../experiments/EXP-002/score-summary.json), raw reviews và [audit](../experiments/EXP-002/integrity-audit.md) giữ từng bản/rater. N total B−A: reviewer 1 DEV0/TRANSFER0; reviewer 2 DEV−3,125/TRANSFER+2,5. H1/H2 **Not supported**; H3/H5 **Inconclusive**; H4 integrity maintenance **Supported within sample**. Không có kết luận B tốt hơn overall. Phản chứng quan trọng: A01 DEV được reviewer 2 N96,25 so B01 N90; TRANSFERB02 N90 so A02 N86,25. Không chọn một cặp thuận để chứng minh phương pháp.

## 12. EXP-003 results

Một cặp cùng method B, R1 basic740 units và R2 basic+supplement1456 units; context size1,97 × là phần treatment. [Comparison](../experiments/EXP-003/comparative-findings.md): cả hai reviewer delta total N=0 và I=0; D1/D2/D5 **Not supported**; D3/D4 **Supported within sample**. E share R2 thấp hơn R1:3,93 pp theo reviewer 1,8,85 pp theo reviewer 2. Đây là coding văn bản; không causal effect hoặc non-inferiority test.

Detail handoff/người gom/tên phòng của R2 ảnh hưởng thao tácP21–P22/P32–P37; basic R1 cũng có ràng buộc nhận/giặt/trả làm đổi lựa chọn. Không thể quy mọi chi tiết cho supplement vì core và model knowledge trùng. Chưa đo được gain story quality, chưa biết return trên research cost; tiền/giờ research/compute unknown, không bịa cost-benefit định lượng. Research sâu không mặc định tốt hơn, cũng chưa bị chứng minh vô ích.

## 13. Failed or inconclusive hypotheses

|Experiment|Không được hỗ trợ|Inconclusive|Chỉ maintenance trong mẫu|
|---|---|---|---|
|EXP-002|H1 journey/causality; H2 world/conflict|H3 exposition: raters trái direction; H5 ending: chỉ một rater/brief thấy gain|H4 không thêm confirmed CF/material unsupported/contradiction|
|EXP-003|D1 world/immersion; D2 credibility/conflict; D5 ending|Không dimension nào cần gán trạng thái này theo rules đã khóa|D3 naturalness/E burden; D4 integrity|

Giữ neutral ở trạng thái negative khi không thấy gain; không gọi mọi kết quả không thuận là “chưa đủ dữ liệu”. Đồng thời không hiểu zero-delta qua anchors thô thành chứng minh tương đương. Không isolate hiệu quả riêng15 techniques hoặc sáu patterns. Phase 01 chấp nhận negative/mixed evidence và không tạo production skill để “khóa” một phương pháp thắng chưa tồn tại.

## 14. Vietnamese narration findings

[Guide](../knowledge/writing-techniques/vietnamese-narration-review.md), [actual findings/examples](../knowledge/writing-techniques/phase-01-narration-findings.md), [metrics](../knowledge/writing-techniques/phase-01-narration-metrics.json) có checklist/annotation/recommendations. Main mean sentence heuristic11,84–14,69 units, max29–42; không ngưỡng tự động. Regexdigit0 vì số viết bằng chữ, không có nghĩa không có số. Mọi duration estimated200–240 units/phút; chưa đọc đo, không tạo audio.

S-9 F8 D P10/P14 và S-EE28 P41/P44 còn narrator giải nghĩa điều cảnh đã thể hiện; thay thoại bằng nhu cầu cụ thể là đề nghị chưa thực hiện trên frozen experiments. E share S-9 F8 D8,72% vs31,12% cho thấy coder uncertainty. Không cấm cụm từ theo nguồn gốcAI; sửa khi chứng minh nó thừa/đánh tráo nghĩa. Chi tiết số điện thoại dưới lời hẹnP20 có chức năng, không thêm triết lý chỉ để chốt. Đọc thêm flagship revision/final evaluation cho applied changes.

## 15. Narrative Writing Playbook

[Playbook v0.1](../frameworks/narrative-writing-playbook-v0.1.md) có bảy phần: topic, domain, character/world, development, architecture, scriptwriting, editorial;30 hướng dẫn đều có nhãn Evidence-supported/Case-derived candidate/Experimental finding/Editorial convention/Unvalidated hypothesis. Không đồng nhất ràng buộc truy vết đã kiểm với hiệu quả khán giả.

Khuyến nghị hiện tại là chọn research/ledger đủ cho uncertainty của chuyện, đọc actual scene và dùng independent critique, không bắt mọi author làm full simulation. Các negative results và limits nằm ngay cạnh hướng dẫn. Được áp dụng có chủ đích trong flagship, chưa phải production framework hoặc evidence từ controlled comparison của flagship.

## 16. Flagship script quality

[“Máy chưa sửa” — final script](../projects/FLAGSHIP-001/final-script.md) là occupational fiction mới về tiệm sửa điện thoại, ngôi ba giới hạn ở Hạnh. Toàn file 3.827 whitespace units, phần kể sau title/disclaimer 3.768; phần kể khoảng15,70–18,84 phút **estimated**, chưa đọc đo. Nhân vật, giá và sự kiện đều hư cấu công khai; dossier8 trang hãng hỗ trợ câu hỏi về tác vụ/ước tính/đồng ý trong scope riêng, không đại diện nghề Việt Nam.

Research → world/character → ledger → architecture/outline → draft v1 → independent critique và audit → targeted revision → final → independent evaluation/recheck có artifact thật tại [project](../projects/FLAGSHIP-001/README.md). Draft3649 units được giữ nguyên hash `bc8e938f3405f8526d4672fa085ac342ef14f3ab91f832a7dd0d9da51f34a13f`; final hash `2137f72ffaf7c471c1d64ec992de646eba66013f749c781f325832a262a6b018`.

Câu chuyện có lựa chọn và kết quả cụ thể: Hạnh muốn hoàn tất ca sửa và giữ cộng sự; phép thử không đạt, nguồn thay thế muộn, Thu chọn công việc khác, Lan rút máy/cọc. Hạnh trả công/cọc và vẫn chưa nhận hoàn tiền linh kiện. Kết không thưởng thành công kinh doanh; cô báo khách mới đúng hẹn dù chưa có lời giải. Đây là thay đổi hành vi từ sai lệch trước, không chỉ biết thêm công thức kinh tế.

[Critique](../projects/FLAGSHIP-001/editorial-review.md) chỉ ra ending v1 chưa thể hiện thay đổi ấy, lựa chọn hoãn gọi chưa rõ, reflection/tải số lặp và Thu thiếu một điểm nghề riêng. [Revision log](../projects/FLAGSHIP-001/revision-log.md) ghi5 nhóm sửa cùng2 HOLD cục bộ của audit: câu biết hẹn khách quá sớm và trạng thái hàng trả không rõ. Giữ v1/critique/audit, không thay lịch sử hoặc sửa frozen experiments. Chi tiết nghề mới của Thu vẫn SIMULATION, không tự thành dữ liệu thực địa.

Đánh giá final độc lập: **Narrative Quality 90.00/100**, **Script Quality & Integrity 87.50/100**, hai tổng riêng; CF status PASS trong scope. [Final evaluation](../projects/FLAGSHIP-001/final-evaluation.md) giữ hạn chế: nhiều câu xác nhận trạng thái, tiếng nghề riêng của Thu còn được tóm tắt và tải tiền còn đòi trí nhớ. [Final recheck](../projects/FLAGSHIP-001/final-integrity-recheck.md) đóng A01/A02/A03; không còn confirmed CF hoặc HOLD mở trong phạm vi kiểm, không xác nhận technical/market/audience accuracy. Không có score v1 khóa để tính mức tăng điểm.

## 17. Representative script excerpts

Locator `F1…F83` đếm mọi block tách dòng trống của final, gồm title/disclaimer; đây là chữ lab sáng tác, không trích transcript nguồn.

- **Agency/tri thức khách — F9:** “Lan sửa một chỗ: máy có lúc vẫn hiện ảnh bình thường, chỉ có tay chạm mà nó không theo.” Khách có thông tin mà thợ phải nghe, không chỉ làm người nhận bài học.
- **Lựa chọn có hệ quả — F40:** “Chị đặt điện thoại xuống, dặn Thu nghe giúp nếu có cuộc gọi.” Cảnh đã cho thấy Hạnh có thể báo Lan nhưng chọn chờ phương án đẹp và nói chuyện với Thu; phản ứng F56–F57 có nguyên nhân rõ hơn v1.
- **Payoff hành vi — F81–F82:** “Chị sẽ xem trước và báo lúc mười giờ rưỡi, kể cả khi chưa tìm ra.” Sau đó: “Chị gọi, báo việc đã kiểm và phần chưa có kết luận.” Hành vi trả câu hỏi đã mở; máy chưa được sửa và khách còn quyền chọn.
- **Điểm còn cần biên tập — F73:** “Hạnh nhận ra mình vừa nói điều chỉ giúp nhẹ lòng mình.” Reflection giữ một cú trượt thật của nhân vật, nhưng vẫn gọi nghĩa trực tiếp; không phải mọi người nghe cần được giải thích vậy. F34–F36 vẫn yêu cầu giữ nhiều khoản tiền trong trí nhớ. Đây là nhận xét trên chữ, chưa xác nhận bằng listening test.

Đọc toàn cảnh trước khi đánh giá excerpt. Một câu riêng có vẻ tinh tế không bảo đảm cả kịch bản có nhịp tốt; điểm mạnh này không isolate hiệu quả playbook hoặc chứng minh người nghe sẽ tò mò/cảm động.

## 18. Research integrity results

Hai rubric cùng giữ CF01 fabricated source, CF02 financial contradiction, CF03 chronology, CF04 unsupported fact, CF05 major plot hole, CF06 unmotivated decision, CF07 uncaused consequence, CF08 fact/fiction ambiguity. Main 20 integrityratings đều PASS trong scope packet; không critical finding được xác nhận, material unsupported/contradictions0. Coordinator giữ khoảng hở continuity nhỏ S-6622 P28→P41 và ambiguity “túi cuối” S-9 F8 D, không giấu bằng tổng cao. Không nâng gap thành confirmed CF khi chưa có bất khả vật chất; cũng không gọi lịch đã audit kín.

Dossier domain có nguồn vận hành scope rõ, phần economics vẫn là fiction. Flagship nguồn chính thức8 trang/3 nhóm nhà xuất bản, không8 xác nhận độc lập. Research Assistant gặp usage limit sau ghi ba file; coordinator mở lại5 nhómclaims chính trước author, giới hạn/fallback ghi trong dossier. Không fake interview, giá thị trường, source URL hoặc telemetry. Raw CSV không commit và không coi transcript công khai là license. Chưa ngoại kiểm toàn bộ claim kinh tế/lịch sử của corpus; CASE-003 canonicalvideo còn mở. Flagship final audit riêng đi cùng acceptance ở mục16/23.

## 19. Remaining weaknesses

Mẫu chuyện nghề còn hội tụ quanh lời hẹn, sổ và ranh giới thời gian; contexts mới không tự tạo đa dạng. A và B đều có research/causal check nên treatment không là nghiên cứu so không nghiên cứu. Rubric anchors thô, một reviewer cho cùng điểm mọi main cell, rater thứ hai có xu hướng trần; absolute disagreement lớn. Không có người nghe hoặc người làm nghề thực tế xác nhận nghề hoặc narration. Không thể gọi khả năng hiện tại “viết kịch bản tự động chất lượng cao đã chứng minh”.

Corpus thiếu primary Vietnamese immersive nhiều tác giả có provenance đầy đủ. Nguồn nhà sản xuất/chuẩn nghiệp vụ cho tác vụ nhưng chưa thay interviews, records và chi phí địa phương. Fiction có consistency vẫn có thể thiếu kinh nghiệm sống. Pattern evidence lẫn cơ chế khác nhau nếu không giữ scope; catalog đã hạ practice005 thành adjacent/counterexample. Flagship cần người dùng đọc và phán xét, không publication approval từ điểm.

## 20. Known limitations

- Internal preregistration, không public registry; cùng ngày thiết kế/chạy/review, có freeze gốc/manifest chứ không chứng minh priority bên ngoài.
- Cùng model được cấu hình không xác nhận cùng serving snapshot hoặc lượng tính toán. Seed/temperature/tokens/latency/cost unknown; không tái sinh cùng bytes guarantee.
- Filesystem chung và ranh giới bằng instruction, không cách ly ở mức hệ điều hành; coordinator biết mapping nên không double-blind. Reviewer có thể đoán style hoặc độ sâu packet. Không báo exposure ngoài scope, nhưng không chứng minh tuyệt đối không thể lộ.
- Hai reviewers là agent AI, không chuyên gia con người; reviewer khác authors không tạo độc lập mọi thiên lệch chung của model. Calibration 4 samples và main 10 scripts không đủ reliability/validity hay causal claims.
- Hai replicates/condition/brief và một cặp research depth; plots khác và chủ đề development đã được dùng trước; không infer khái quát thống kê. Flagship optimized qua critique/revision không là benchmark đối chứng.
- Thời lượng ước lượng từ whitespace units giả định 200–240/phút, chưa measured; câu/các phép đếm số mang tính heuristic, không sự tò mò, cảm xúc hoặc retention đã đo trên khán giả.
- Rights/đối chiếu canonical source/dữ liệu thực địa gaps như admission/dossiers; không rewrite lịch sử, không push/publish repository.

## 21. Git commit history

Các commit Phase 01 đã có trước commit chứa báo cáo này:

|Commit|Nội dung|
|---|---|
|`a4e8ffa`|docs: establish phase 01 research and validation plan|
|`208baa0`|research: refine corpus and synthesize narrative evidence across five cases|
|`6562660`|benchmark: freeze dual evaluation with calibration and researched open briefs|
|`791e23d`|research: audit corpus locators and resolve independent review findings|
|`5c7d28c`|docs: review Vietnamese narration with script evidence and text metrics|
|`86d2b25`|experiment: evaluate open narrative generation with locked blind reviews|
|`b0b0104`|experiment: assess research depth without narrative score gains in one pair|
|`32eb89f`|framework: introduce experimental playbook grounded in mixed findings|
|`7fcbc1a`|research: ground phone repair flagship and retain unvalidated pattern status|
|`1466202`|project: preserve phone repair flagship draft before independent critique|
|`f645eaf`|project: complete flagship with targeted revision and independent final evaluation|

Commit bàn giao chứa báo cáo/receipt được tạo sau danh sách này; lấy hash thật bằng `git log -1 -- docs/phase-01-final-report.md`. Không chèn hash tự tham chiếu giả. `git log --oneline a0edf29..HEAD` cho lịch sử đầy đủ sau bàn giao. Không push hoặc rewrite lịch sử.

## 22. Verification records

[Verification receipt](phase-01-verification-receipt.json) ghi từng phép kiểm, số lượng, phạm vi và Git parent trước commit bàn giao. [Hướng dẫn tái thực hiện](../experiments/phase-01-reproduction.md) phân biệt kiểm lại dữ liệu đã lưu với sinh kịch bản mới.

Đã kiểm SHA-256 của 17 file được bảo vệ; các phiên bản rubric, packet và assignment đã freeze; 16 file review gốc; 10 final trùng bytes với revision cuối và bản blind. Đã tính lại giới hạn độ dài/note, 40 lượt chấm hai trục, 200 mức neo narrative và 798 lượt mã hóa đoạn (hai reviewer × 399 đoạn), điểm tổng, kết luận theo direction rules, JSON/YAML và liên kết nội bộ. Final flagship được kiểm riêng về hash, độ dài, hồ sơ bắt buộc và hai tổng điểm.

Candidate rubric được so với snapshot của đúng giai đoạn, thay vì rubric final đã hiệu chỉnh. Bốn link trong hai rubric snapshots vẫn giữ đường dẫn tính từ `benchmarks/`; [README calibration](../benchmarks/calibration/README.md) ghi đích đúng. Một dòng trống cuối samples đã freeze được giữ nguyên. Đây là ngoại lệ có ghi nhận, không phải lý do bỏ qua link hoặc lỗi định dạng mới.

Corpus có spot-check độc lập; authors, editorial critic và consistency auditor là các lượt khác nhau. Phần tổng hợp, kiểm số và liên kết của coordinator được gọi đúng là kiểm của coordinator. Đã giữ raw transcripts ngoài Git, không có production agents/skills hoặc frontend/backend, không push remote. Những nguồn quan trọng được mở khi nghiên cứu và kiểm mẫu; không chạy crawler kiểm mọi URL ngoài ở cuối phase. Chưa có kiểm chứng thực địa, thử thiết bị, đọc đo hoặc audience study. Git sạch được kiểm sau commit; receipt trước commit không tự chứng nhận trạng thái đó.

## 23. Phase 01 acceptance checklist

| Yêu cầu | Disposition | Bằng chứng và giới hạn |
|---|---|---|
| Baseline, EXP-001 và rubric cũ nguyên bytes | PASS | 17 hashes khớp; không rewrite history |
| 3–4 case mới có provenance, rights và đối chiếu hình thức | PASS có điều kiện; độ đa dạng PARTIAL | Ba canonical và một provisional; thiếu primary Vietnamese immersive, CASE-003 chưa có exact video URL |
| Phân tích bốn cấp và cross-case có locator | PASS trong phạm vi phân tích văn bản | Kiểm mẫu độc lập 7 claim CSV và ending CASE-004; chưa full fact-check hoặc audio alignment |
| Patterns có counterexamples và trạng thái trung thực | PASS | Sáu pattern giữ Candidate/Hypothesis; không Validated |
| Rubric, calibration và freeze trước main | PASS thực thi; reliability UNVALIDATED | Hai reviewer, bốn sample, hai round; giữ raw và bất đồng |
| EXP-002/003 có outputs, reviews và kết quả âm thật | PASS cho thử nghiệm thăm dò | Tám cộng hai generations, 20 cặp rating N/I; telemetry và serving snapshot chưa biết |
| Narration guide, metrics, examples và đề nghị sửa | PASS cho review chữ; khả năng nghe PARTIAL | Thời lượng ước lượng, chưa đọc đo hoặc có người nghe |
| Playbook bảy phần có nhãn căn cứ | PASS cho tài liệu thử nghiệm | 30 hướng dẫn; chưa là production framework |
| Flagship có dossier, critique, audit, revision và final evaluation | PASS trong scope fiction | Đủ artifacts; final recheck không còn CF/HOLD mở; không dùng ngưỡng điểm làm chứng nhận xuất bản |
| Báo cáo 24 mục, tám câu trả lời, receipt và Git history | PASS cấu trúc và kiểm artifacts | Xem receipt và commit bàn giao; số tài liệu không là thước đo chất lượng |
| Dừng Phase 01 | PASS phạm vi | Phase 02 chỉ được đề xuất, chưa triển khai |

PASS nói rằng yêu cầu đã được thực hiện và kiểm trong phạm vi nêu rõ. Nó không đóng mọi research gap, không thay người dùng chấp nhận và không là phê duyệt xuất bản.

## 24. Proposed Phase 02 plan — chưa triển khai

Ưu tiên thêm primary Vietnamese immersive từ nhiều tác giả có nguồn chuẩn và toàn văn được phép xử lý. Nếu được giao, thực hiện phỏng vấn/đọc hồ sơ nghề có consent, review với người làm nghề, thử đọc với người nghe và calibration trên tập mới để xử lý độ phân giải của rubric cùng bất đồng mã hóa. Sau đó chọn một cơ chế hẹp để ablation trên các cảnh có dữ kiện tương đương, nhiều brief và replicates, đăng ký rules trước và giữ kết quả âm.

Các năng lực đáng khảo sát để đóng gói sau này: truy vết nguồn/claim, audit tiền–giờ–trạng thái, review narration có locator và targeted revision. Journey planner hoặc ending generator chưa có lợi ích lặp đủ rõ. Admission cần nhu cầu lặp, hợp đồng đầu vào/đầu ra, failure cases, kiểm độc lập và lợi ích so với baseline có năng lực. Tiếp tục thủ công là lựa chọn hợp lệ. Không triển khai Phase 02, production agents/skills hoặc runtime orchestration trong lượt này.
