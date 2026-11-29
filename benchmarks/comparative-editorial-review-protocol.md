# Comparative editorial review protocol — Phase 01.1 v0.1

Lưu trước draft FLAGSHIP002 và trước giao reviewer. Mục tiêu: so hai sản phẩm actual001/002 và brief fit, không kiểm causal efficacy của phương pháp. Hai concept/POV/time spans/development/revisions khác nhau; không gọi controlled experiment, holdout hoặc double-blind. Không sửa điểm/receipts/rubric lịch sử.

## Inputs và che identity

Coordinator tạo hai reviewcopies byte-identical finalscriptbody với IDs trung tính do OSentropy shuffle; không đưa tênproject, methods, developmentnotes, revisionhistory hoặc oldscores. Giữ disclaimer và title nếu là phần script; title giúp nhận tác phẩm nên masking chỉ là provenance concealment. Reviewer đọc được ngôi thứ hai/ngôi ba, không thể blind perspective; không hỏi đoán điều đã hiển nhiên.

Mỗi reviewer là context mới khác author, không đọc reviewer kia trước rawlock. Existing roles/config ghi actual invocation; human expertise/serving snapshot/seed/temp/tokens/latency/cost unknown nếu không có. Coordinator biết mapping. Chỉ sau khi cả hai khóa mới reveal ở comparative synthesis. Sharedfilesystem giới hạn bằng instructions, không OSisolation.

### Brief cards trung tính

Mỗi script nhận đúng actualbrief: occupationalfiction của001 (đời sống nghề, lựa chọn khách/cộng sự, một ca và hệ quả,15–20phút estimated); Economic&Occupational/ImmersiveLifeSimulation ngôi hai của002 (cơ chế kinh tế làm đổi events/choices, meaningful journey và discoveries,15–20phút). Reviewer tự xác định CNQ trên actual rồi so promise trên card. Không phạt001 theo genre nó không hứa ở ReviewAownbrief.

Common lab brief để đọc lượt thứ hai: “Economic & Occupational Storytelling cho người Việt trưởng thành không chuyên: hiểu một số cơ chế vận hành của tiệm sửa điện thoại qua nhân vật/hành trình/lựa chọn và hệ quả; không yêu cầu thành công hoặc tất cả chủ đề kinh tế. Knowledge phải làm thay đổi chuyện và ending trả câu hỏi mở đầu. Fiction công khai; không giả representative market data.” Đây là mục tiêuchung khác actual001brief, không đánh tráo hai câu hỏi.

## Review A — profile genre/knowledge

Đọc toàn hai actualscripts trước nhận notes/sources. Chấm GF G1–G5 và KV K1–K7 từ [supplement](genre-fidelity-and-knowledge-value.md) hai lần: ownbrief và commoneconomicbrief. 0/1/2/3/NE, rationale/locators, counterevidence hoặc vì sao chưa lên mức tiếp, không profiletotal. Nêu2–4knowledge takeaways và điều văn bản chưa cho suy ra. K2 chỉtexttraceability khi chưapacket, ghi chưasourceaudit, không tựPASSupstreamfacts.

Sau khóa textualprofile/ReviewB/C, cấp neutral source/assumption packets để kiểm K2/K7/factual flags trong fileintegrityaddendum riêng; không đổi raw preference vì biếtprovenance/score. Hai rubric cũ nếu chấm002 độc lập thì ởfinalevaluationriêng, không gửi old001scores để địnhhướngso sánh. Raw old scores không bị thay.

## Review B — pairwise preferences

Mỗi dimension có choiceID thứnhất/thứhai/TIE/INSUFFICIENT, locators hai phía và rationale. Áp commonEconomicbrief khi dimension cần genre; các chiều thẩm mỹ khác có tradeoffs, không ưu tiên ngôi hai tự động. Không ép mộtwinner hoặc tính tổng sốwins thành “chất lượng tuyệt đối”.

1. Opening hook.
2. Narrative immersion.
3. Character credibility.
4. Domain knowledge.
5. Economic knowledge.
6. Curiosity.
7. Story progression.
8. Causal coherence.
9. Genre fidelity (commonbrief; ownbriefreport riêng).
10. Narration naturalness.
11. Emotional value.
12. Ending impact.

Cần chấp nhận001tốt hơn ởemotion/naturalness dù002fitEconomic hơn, hoặc ngược lại nếu actualevidence cho thấy. Preference là judgment editorial, không listener measurement. Không dùng phrasecount hoặc termcount thay actualread.

## Review C — narration và perspective

Ghi locators khó nghe/mất mạch: số và mẫu số, reflection lặp, công thức phủ định/đối lập, quá dài giải thích, chaptertransition, thoại giảng, knowledgeboundary/mindreading, sensorydetail trangtrí. Giữ ít nhất một phản chứng cho kết luận “nặng giảng”: đoạn informationthroughaction nếu có. Report units toànfile/body và estimator200–240units/phút, không đo nếu chưađọcđo. Người dùng có thể đọc/nghe sau handover; chưa có data thì F08PARTIAL/humanvalidationpending.

## Raw schema và lock

Mỗi reviewer có Markdown cùng JSON:
`{reviewer,inputs:[{script_id,sha256}],own_brief_profiles:[{script_id,G:[5],K:[7],evidence:[]}],common_economic_profiles:[{script_id,G:[5],K:[7],evidence:[]}],pairwise:[{dimension,choice,locator_a,locator_b,reason}],narration_findings:[],limitations:[]}`.

NE dùngnull, không thành0. Choice dùngactualneutralID/TIE/INSUFFICIENT. Ít nhất một justification cólocator mỗi GF/KVdimension; có thể gộplocator khi hai scope dùngcùngtext nhưng phải ghi scopeargument. Không cần dài nếu đủevidence. Lưu rawfiles/hash trước addendum hoặc reveal; không ép điểm/cải thiệnđịnhtrước. Coordinator lập disagreementreport cho12choices và GF/KVdifferences, không xóa raw hoặc adjudicate sởthích thànhfact.

## Matched P2/P3 excerpt riêng

Tạo một tình huống hư cấu nhỏ với cùng character/events/knowledge/decisions/consequences, hai perspectives; lengthdifference≤5% trong300–360units mỗi bản. Difference chủ yếu perspective/informationdelivery. NeutralIDscopy/provenancemasked, đại từ vẫn lộ; reviewer khác author đọc immersion/clarity/naturalness/POVconstraints bằng lựa chọn cólocator hoặc tie/insufficient. Ghi mọi mismatch, không quy hiệu quả cho perspective nếu delivery/motivation/facts khác vật chất. Đây là exploratory editorial comparison, không audienceexperiment.

## Conclusions và stop

Rawjudgment/pairwiseagreement không là psychometric reliabilityvalidation. Tách các điều đã quan sát, hypothesizedmechanism và futurehuman/fieldneeds. Profilecao/scorecao không xóa CF/HOLD. Finalreport có limitations và không mặc định002win. Không sinh thêm bản để làm preferenceđẹp hoặc rerunEXP001002003. Dừng Phase01.1; optionaltransferNOTRUN nếu scope/resource cần tập trungflagship.
