# Failure modes — xác lập trong text khác với nguy cơ dự đoán

## Giới hạn findings sau review

[Disposition D01–D03](review-execution/disposition.md#đối-chiếu-với-kết-luận-tác-giả) thu hẹp PL-F20: antecedent đến sau là quan sát về order, chưa xác lập lỗi chronology hoặc người nghe nhầm. Reviewer đọc Q63 nhất quán. PL-F29 chỉ mô tả baseline trước genre fix `4d2c523`. F01 fairness ở Q14 được reviewer xác lập; F02 là ambiguity ở bốn G6 originals, đã polish trên derivatives. Không hồi tố thay candidate IDs hoặc xóa bất đồng.

## Nội dung trước cập nhật — bảo toàn để đối chiếu

[Results](experiment-results.md) giữ đầy đủ controls/counterexamples. “Confirmed” dưới đây nghĩa là feature/lỗi có locator trong artifact hoặc phép tính có oracle; không nghĩa prevalence hay audience harm đã đo.

## Candidate registry giữ nguyên nghĩa của master request

PL-F01–18 giữ đúng tên candidate; PL-F19–30 bên dưới là observations cụ thể của đợt này, không sửa historical F01–F103. Không phải tất cả observations là lỗi; một số là counterevidence chống rule quá rộng.

|ID|Candidate|Trạng thái/evidence trong phase này|
|---|---|---|
|PL-F01|Predetermined Winner|Confirmed trong negative control Q14 P01–04, xemPL-F23; không prevalence|
|PL-F02|Secondary Character as Foil|Candidate; Q14 làm Nhi thành bài học nhưng chưa isolated foil ablation; Q89 trả lại agency|
|PL-F03|False Starting Equality|Không xác lập lỗi: Q55 P01 công khai khác gia đình; confound vẫn giới hạn comparison|
|PL-F04|Arbitrary Divergence|Candidate;001 có intermediate choices là counterexample, chưa kiểm full-life plausibility|
|PL-F05|Mechanical Alternation|Chưa isolated test;009 PARTIAL, không báo confirmed|
|PL-F06|Duplicate Journey|Candidate;003 có macro parallels nhưng câu hỏi/hành động khác; cần long-form review|
|PL-F07|Financial Determinism|Seeded Q14 P04 dùng con số làm kết luận đời; Q06 lại tự giới hạn cash/debt|
|PL-F08|Moralized Outcome|Confirmed seeded Q14 P03–04, không lẫn với asymmetric results củaQ89|
|PL-F09|Convenient External Shock|Candidate;001/004 gieo exposure trước, không đối chứng shock thiên vị riêng|
|PL-F10|Timeline Confusion|Có referential strain Q63 P01/PL-F20; reader confusion chưa đo, năm rõ là counterevidence|
|PL-F11|Exposition Overload|Self-review nhận summary-heavy005/006; chưa có ngưỡng overload hay reader evidence; Q33 có clarity utility|
|PL-F12|Forced Symmetry|Không quan sát trong004: loss120/gain80 giữ nguyên;007 symmetry variant chưa chạy|
|PL-F13|Weak Comparative Meaning|Self-review006 còn dễ tách, xemPL-F26;001 có hợp tác như counterexample|
|PL-F14|Artificial Ending Convergence|Candidate; Q39 gặp để trả vật/kể decision, chưa chứng minh ép hội tụ; Q58 không cần gặp|
|PL-F15|Counterfactual Overclaim|Seeded Q14 P03 lời hứa ai đúng được trả công; Q08 disclosure độc lập giữ giới hạn|
|PL-F16|Character Identity Drift|Chưa xác lập;003 có hành động nối state, không full-length test|
|PL-F17|Context Explosion|Risk chưa đo; method đề xuất load theo task, không có runtime/token comparison|
|PL-F18|Branch Ownership Fragmentation|Không xảy ra trong execution: một author viết cả hai tuyến; chưa thử fragmented control|

## Observations có locator

|ID|Status và evidence locator|Finding/phạm vi|Counterevidence và cách xử lý|
|---|---|---|---|
|PL-F19|Observed self-review;001 Q42 P04→P05, P06|Block reset tăng khoảng cách tới shock đã kể; không đủ nói người đọc nhầm|Năm được ghi rõ, block giữ continuity một đời; giữ lựa chọn cấu trúc nhưng biên tập neo|
|PL-F20|VERIFIED-text;001 Q63 P01 đối chiếu Q17 P06|Reorder thuần để cụm “những vết khắc” trước phần giới thiệu bộ bàn|Không bác crisis-first; sau chọn order cần boundary edit ngoài control probe|
|PL-F21|Observed;002 Q08 P04–05/Q55 P02–05|Hai-person tạo nghĩa vụ/feedback thực, không còn isolated choice comparison|A có clarity về same self; không dùng B để kết luận choice tốt hơn|
|PL-F22|VERIFIED-text plus interpretation;003 Q70 P01/P04/P05|Động cơ hiện qua hỏi/che tên/xóa ngày/thử giao; richness đồng thời tăng|Q21 vẫn có agency; không coi chênh chất lượng là effect size của motive|
|PL-F23|VERIFIED-text seeded flaw;004 Q14 P01–04|Narrator biến tiền thành phán phẩm chất và hindsight certainty|Q89 giữ loss120/gain80; không cần equal results để sửa fairness|
|PL-F24|VERIFIED-arithmetic;005 Q33/Q61/Q94 P03–05|Cùng cash90 cuối không xóa thiếu10 ngày30|Quỹ10 là assumption biết trước; không bằng chứng vốn ứng ngoài đời sẵn có|
|PL-F25|Observed self-review;005 Q61 P02–04/Q94 P03–04|Decision/consequence mang được cash mechanism; exposition vẫn tồn tại|Q33 hữu ích cho clarity; không cấm giải thích hoặc gọi modes kia luôn tự nhiên hơn|
|PL-F26|VERIFIED-text/control;006 P01–04 common và P05–06 variants|Bốn ending giữ số/kết quả; change emphasis không cần cứu outcome|Setup shared đã nhiều diễn giải; chưa chứng minh ending độc lập gây engagement|
|PL-F27|Observed self-review cross-sample;001P06–07,002P05,003P05,006 endings|Lặp lịch/giới hạn/hỏi lại; risk series thành chung một moral arc|Đây cũng là mechanism hữu ích; pilot phải thử khác engine thay cấm motif hoàn toàn|
|PL-F28|HYPOTHESIS, chưa isolated test;007–009|Same loss, endpoint-only và turn-taking cứng có thể làm hai cột so sánh|Không có paired negative variants riêng; giữ PARTIAL, không tuyên đã bác|
|PL-F29|VERIFIED-implementation inspection; foundation.py155/557/767|Text override không đồng nghĩa native genre parallel-lives|Không cần runtime để R&D thủ công; không nhét sai profile để vượt validator|
|PL-F30|VERIFIED-metadata/access scope; R01–R12 register|Synopsis/abstract không đủ chứng minh pacing/ending/audience|Bảy analysis có U rõ; có thể tiếp tục full-work study sau, không bịa fills|

Hard concerns cho pilot: wrong timeline/memory, invented evidence, misleading money, arbitrary rescue, hero–foil hoặc artificial equality. Chưa thấy một hard concern trong toy text không chứng minh full script an toàn; negative control004 phải ở research context, không đưa ra như mẫu final.
