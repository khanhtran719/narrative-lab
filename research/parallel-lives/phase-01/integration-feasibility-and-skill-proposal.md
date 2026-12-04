# Integration feasibility — ưu tiên extension bằng references, chưa tạo skill

## Trạng thái tích hợp sau gỡ chặn

Commit `4d2c523` đã bổ sung genre `parallel-lives` tường minh để đăng ký/start/reserve review trung thực; xem [scope và tests](review-execution/plan.md). Defaults cũ, schema/gate/lifecycle không đổi. Do đó câu “native genre unsupported” dưới đây chỉ đúng tại baseline `d913019`. Option C rộng hơn vẫn là proposal; chưa active skill, global config hoặc production admission. [Handover](review-execution/handover.md).

## Nội dung trước cập nhật — bảo toàn để đối chiếu

**Recommendation: Option C ở bước thử tiếp theo nếu người dùng cho phép; hiện giữ method trong R&D và dùng brief thủ công.** S2 hiện có những năng lực nền phù hợp nhưng chưa được chứng minh đủ cho một tác phẩm Parallel Lives dài. Chưa cần specialized active skill, chưa cần thay foundation để hoàn thành research này. Native routing cho genre mới là một quyết định engineering riêng nếu tương lai thực sự cần.

## Evidence kiến trúc đã đọc

Baseline thực `d913019202fe7ad9ac887febc03453e55d531f2d`; inspection read-only, không runtime invocation hoặc full-system test.

- [Core Identity](../../../studio/core-identity.md), đoạn mở đầu: user được override genre/perspective/scope; primary vẫn yêu cầu ambition/vision/experience gap. [Intake](../../../studio/intake-and-context.md), đoạn mở đầu: user/default/assumption/decision-needed tách rõ. Text linh hoạt không có nghĩa runtime đã nhận mọi label.
- [S2](../../../skills/narrative-journey-writing/SKILL.md), các đoạn “Respect the actual brief”, “Before architecture”, “Choose what the ending resolves”, “Freeze actual draft”: một owner, genre-aware scope, causal progress, kiến thức trong hành động, ending function và independent review. Không cần viết lại các nguyên tắc này.
- [Skill contracts](../../../studio/skill-contracts.md), bảng S1–S4 và S2 load boundaries: research, author, critic và integrity đã tách trách nhiệm; dùng canonical references theo nhu cầu.
- [Foundation contracts](../../../studio/contracts.md), Representation/ownership và Gates: kinds có brief/research/architecture/script/ledger/evidence/other, snapshot/version/dependencies đủ chứa hai tuyến trong cùng script. Không có nhu cầu đã chứng minh cho artifact kind “branch”.
- [foundation.py](../../../studio/foundation.py), L155/L557/L767: initialization, validation và CLI chỉ nhận `primary` hoặc `workplace-drama`. L171/L524/L559: primary requirements vẫn có nghĩa. L510–520: G1 cho duration25–35 đòi ít nhất8 source origins, cùng central coverage và legal scope khi applicable. Đây là implementation evidence, không suy từ prose.
- [Admission policy](../../../docs/skill-admission-policy.md), Pattern→skill: nhiều case/tác giả, briefs khác, counterexample và reviewer ngoài tác giả là điều kiện đề xuất để xem xét; micro experiments này chưa đáp ứng independent replication. Không quy 16 variants thành16 authors/cases độc lập.

## So sánh A/B/C

|Tiêu chí|A Series Profile|B Specialized Experimental Skill|C Modular Extension của S2|
|---|---|---|---|
|Responsibility clarity|Profile chọn family/brief, S2 vẫn viết|Trigger riêng rõ nhưng dễ trùng S2|S2 giữ owner; references chỉ hỗ trợ quyết định|
|Creative differentiation|Có thể quá mỏng nếu chỉ đổi default|Giữ phương pháp riêng rõ hơn, nhưng chưa biết phần riêng bền|Đưa causal/dual-arc/ending vào note chọn lọc, không ép core|
|Context cost|Thấp nếu profile ngắn; chưa đo|Có nguy cơ nạp lại chuẩn chung|Chỉ load family/world/economics cần; chưa có token benchmark|
|Reuse|Cao với S1–S4|Vẫn cần S1/S3/S4, có duplication S2|Cao nhất về ownership và generic craft|
|Maintainability|Ít file, nhưng rules có thể rải vào profile|Hai writing skills phải đồng bộ|Reference tách khỏi shared rules, cần version/links rõ|
|Regression risk|Sai default có thể lan mọi brief|Có thể cô lập trigger, nhưng routing nhầm hai skills|Ít thay core hơn nếu explicit opt-in; vẫn phải regression-test khi sửa instruction|
|Workflow compatibility|Native series field/genre chưa có|Không tự giải quyết foundation enum|Manual brief dùng được cho R&D; native workflow vẫn cần quyết định routing|
|Admission policy|Profile không được lách claim validated|Chưa đủ evidence để admit|Giữ hypothesis/experimental, dễ retire từng proposal|
|Editorial routing|Series-specific brief tới S3|Cần brief riêng nhưng không reviewer riêng cố định|Dùng S3 whole text +12 dimensions/added value|
|Integrity|S4 có ledger/timeline, cần ontology rõ|Skill mới không thay oracle|S4 kiểm claims/world/branches từ existing artifacts|
|Runtime efficiency|Chưa benchmark|Chưa benchmark; thêm trigger không bảo đảm tiết kiệm|Ít duplication theo thiết kế, chưa chứng minh hiệu suất thực|

A có thể là entry form gọn cho C trong tương lai; chúng không nhất thiết loại trừ. Chưa cần B vì pain point được xác lập là cách thiết kế/review hai tuyến, chưa phải thiếu owner/tool/quyền riêng. No change vẫn là phương án đủ để giữ R&D đọc được và human-review hiện tại.

## Compatibility G1–G5 và minimal future changes

|Điểm|Có thể tái dùng|Giới hạn và đề xuất sau khi được phép|
|---|---|---|
|Core Identity|Năng lực, agency, causality, source discipline|Không áp founder/primary requirements máy móc; series có brief thật riêng|
|Intake|Topic/audience/period/geography/perspective và provenance của lựa chọn|Chưa có native `parallel-lives` genre; series brief thủ công phải được nhận là R&D, không giả đã init thành công|
|G1|Sources/coverage/central questions/legal scope|Hai góc nhìn nghề trong pilot brief không thay minimum8 origins cho25–35 phút qua foundation. Không mark central gap COVERED chỉ vì có nguồn liên quan|
|G2|Promise/scope/genre/causality/world/ending|Dual design có thể nằm trong architecture content. Primary-only identity fields gây mismatch nếu ép genre sai|
|G3|Frozen whole script, actual independent actor/execution, findings có locator|Brief được giới hạn đúng series; không buộc full founder rubric. Tool hiện tại thiếu reviewer, giữ pending/blocker|
|G4|Scoped claims, ledger, timeline, rechecks, dependency freshness|Hai timeline/so sánh kinh tế cần audit substantive; helper không tự hiểu memory leak hoặc bias|
|G5|Actual designated human acceptance đúng version/hash|Giữ nguyên. Phase authorization và handover không là acceptance script|
|Artifacts|Một script, world note/research, architecture, ledger nếu cần, evidence|Không cần branch artifact kind; multiple files nếu hữu ích vẫn cùng owner/whole-review target|

Không sửa enum rồi cho rằng đã tích hợp. Nếu cần native projects cho các pilot không hợp primary/workplace-drama, một đề xuất engineering được duyệt riêng phải xử lý init/CLI/validate/identity requirements và regression đối với genre cũ, giữ lịch sử schema/receipts. Phạm vi tối thiểu chưa thể chốt trước quyết định native routing. Không gắn nhãn workplace-drama sai chỉ để validator nhận. Nếu chưa cần native state, giữ manual research packet và không cấp gates giả.

## Nếu bằng chứng sau này thực sự đòi Option B

Chỉ xem xét khi nhiều briefs/authors cho thấy reference-only thường xuyên gây sai ontology/ownership hoặc context quá lớn và có reviewer ngoài tác giả xác nhận. Trigger ứng viên: user yêu cầu parallel lives với dual independent arcs/added value; không trigger bởi mọi chữ “so sánh”. Inputs: approved brief, source packet, family/world constraints; outputs: whole script và evidence/revision pointers. Preconditions: G1/G2 theo workflow được duyệt; failure: thiếu nguồn material quay research, ontology chưa rõ giữ scope, reviewer unavailable giữ blocker. Không tự tạo agent hay quyền mới. Scope/resource/revalidation và counterexamples phải qua admission; chưa có proposed SKILL.md active trong phase này.

Tổng kết quyết định: **research method sẵn để người dùng review; lựa chọn C là recommendation, chưa implementation hoặc production admission.** Không thay global config, S1–S4, canonical standards, foundation, profile defaults hay historical states.
