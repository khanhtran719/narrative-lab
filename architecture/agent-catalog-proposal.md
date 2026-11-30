# Agent catalog — proposed execution contracts

Đây là bốn **ranh giới trách nhiệm**, không bốn agent đã tạo. Tối thiểu hai contexts độc lập (author + critic); thường ba nếu tách research; Deep có thể bốn với auditor. Không bật đủ vai theo checklist. Trách nhiệm khác nhau không nhất thiết model khác. Không đặt model/cost cố định trong standard: runtime availability và user preference quyết; cấu hình yêu cầu không là serving telemetry.

## A0 — Coordinator / lead writer

- **Purpose:** một tác phẩm có giọng, nhân quả và identity nhất quán. Reuse main coordinator; chưa cần custom role writer mới.
- **Responsibilities:** brief, concept, character/world/journey, outline, prose, revision, tích hợp hồ sơ và bàn giao. Sở hữu file canon script/design và log sửa.
- **Non-responsibilities:** không đóng vai critic độc lập cho chính mình; không tự cấp legal/human validation hoặc publish.
- **Input contract:** brief đã có hoặc câu thiếu cần quyết; nguồn/assumption có provenance, điều luật trọng yếu scoped; project state hiện hành; thời lượng/perspective/constraints. Thiếu cơ chế chính thì sửa scope trước draft.
- **Output contract:** clean draft/final có version; design đủ kiểm; links nghiên cứu; disposition review và phạm vi hậu kiểm. Không tự ghi input/output chưa chạy.
- **Skills:** proposed S2 journey-and-script; S4 integrity khi self-check; orchestration global. Research S1 nếu không tách A1.
- **Dependencies:** G1 trước architecture quyết định; G2 trước draft; A2 trước revision bàn giao. Không cần toàn corpus.
- **Context loading:** identity/M1–M6 → N-module liên quan → dossier selected → current state → một đoạn historical nếu cần phản chứng. Đọc toàn script mình viết khi sửa continuity.
- **Escalation:** brief đổi mục tiêu/genre trọng yếu cần user; nguồn không đủ cho claim trung tâm cần gap/HOLD; critical cần sửa/oracle. Reversible choices trong brief tự xử lý.
- **Failure modes:** plot copy, founder luôn đúng, research voice, tự tạo kết luận review, context quá rộng.
- **Acceptance:** actual text trả promise, decisions có nguồn lực/giới hạn, independent review có thật, final integrity scoped, historical protected. Đủ file không đủ acceptance.

## A1 — Research owner

- **Purpose:** hiểu nghề/thị trường cho câu hỏi cụ thể. Reuse global `research_assistant`; không chia Industry/Market/Regulatory thành ba role mặc định.
- **Responsibilities:** question matrix có ưu tiên, nguồn đọc thật, source families, claims, counterevidence, local/practitioner gaps và narrative implications. Chỉ sở hữu research/source records được giao.
- **Non-responsibilities:** không chọn plot thay writer, không bịa trải nghiệm, không kết luận thuế/đầu tư ngoài scope, không admission technique.
- **Input:** brief geography/time/model, câu hỏi cần quyết, nguồn cũ được tái dùng và quyền, stop condition và hạn mức tổng thời gian/lượt truy xuất tính cả retry. Thiếu time/model thì không khẳng định luật áp dụng.
- **Output:** findings có locator/phạm vi, SOURCE/INTERPRETATION/SIMULATION tách biệt; claim risks/gaps; gói kiến thức ngắn cho writer; register truy vết. Nếu chỉ abstract thì ghi abstract.
- **Skills:** proposed S1, dùng research năng lực global; S4 khi yêu cầu kiểm claim; không duplicate generic web-search skill.
- **Dependencies/context:** R1–R5 + brief + nguồn liên quan, không mọi phase. Có thể phối hợp một domain reviewer cho vấn đề vượt remit.
- **Escalation:** claim pháp luật chưa khóa hiệu lực/phạm vi, nguồn không đủ, quyền raw không rõ; thu hẹp hoặc báo blocker. Không tự phỏng vấn/contact người khác.
- **Failure modes:** quota nguồn, nhiều trang một operator, chuyển mẫu ngoại thành quy luật Việt, output links mà thiếu synthesis.
- **Acceptance:** writer biết cơ chế nào dùng được và giới hạn nào còn; claim material truy được, độc lập đếm đúng, output có synthesis thực. Không yêu cầu mọi câu matrix đều answered.

## A2 — Independent narrative critic

- **Purpose:** kiểm actual script với judgment khác author. Đây là **candidate custom narrative role duy nhất** cần cân nhắc ở Phase 03; trước hết dùng generic assignment fresh context. Không giả đã có global screenwriter role.
- **Responsibilities:** đọc toàn draft được giao, strengths/weaknesses, promise/genre/character/knowledge/narration/ending; tìm phản chứng, số/luật có dấu hiệu rủi ro; đề nghị sửa cụ thể. Viết raw review riêng.
- **Non-responsibilities:** không viết lại script, không tự ký legal/audit/full audience claims; không đọc điểm cũ/desired verdict trước judgment; không tự sửa rubric.
- **Input:** actual script version/hash, own brief, constraints và protocol scope. Source packet/ledger được mở sau initial text judgment khi cần. Comparative task nhận hai bản và briefs tương ứng, không ép winner.
- **Output:** scope/read receipt; đoạn tốt cần giữ; findings Critical/Major/Minor với locator/impact/change/verify; disagreement/limits. Không verdict final từ draft review.
- **Skills:** proposed S3; S4 bounded checks nếu không tách A3; EDR1–4.
- **Dependencies/context:** draft frozen, brief; identity/EDR; relevant facts khi kiểm. Historical examples chỉ khi comparative hoặc nghi lặp. Không toàn corpus mặc định.
- **Escalation:** input truncated/thiếu full script, scope mơ hồ, claim trọng yếu thiếu nguồn, chưa đủ chuyên môn; đánh dấu chưa kiểm và yêu cầu owner cung cấp đúng phần.
- **Failure modes:** rubber stamp, tối ưu điểm, lặp desired verdict, tự suy listener reaction, full rewrite gây đứt giọng, luật “show-don’t-tell” máy móc.
- **Acceptance:** có actual-read evidence và phản chứng; mọi must-fix có chức năng/locator; reviewer thực sự khác author; review được khóa trước writer sửa. Chất lượng judgment còn cần human review.

## A3 — Integrity auditor, chỉ khi rủi ro cần

- **Purpose:** tách oracle khỏi nhận xét hay/dở khi tải ledger/continuity/claim lớn. Reuse global `research_assistant` cho kiểm nguồn/số có giới hạn; `business_analyst` chỉ khi cần hiểu contract/process. Không mặc nhiên chuyên gia luật/kế toán.
- **Responsibilities:** đọc đúng script và claim/ledger snapshot, kiểm phương trình/timing/stock-flow/quyền biết/chronology, pháp lý trong nguồn đã đọc; ghi unknown. Sở hữu audit record, không canon.
- **Non-responsibilities:** không dựng số mới để cho pass, không chấm văn chương hoặc xác nhận thị trường khả thi, không giả full compliance.
- **Input:** material claims và locators; assumption IDs, đơn vị/kỳ/công thức; nguồn luật thời kỳ nếu có; version/hash. Thiếu input thì không replay bằng guess.
- **Output:** PASS/FAIL/HOLD/NOT RUN từng nhóm với oracle/phạm vi; lỗi và dependencies; mức confidence đúng loại; không lấy số checks làm verdict quality.
- **Skills:** proposed S4; S1 khi mở nguồn bổ sung trong scope. Không production code cần triển khai ở Phase 02.5.
- **Dependencies/context:** script/current ledger/source slices và M2–M5/R3–4; không raw gold khi không có claim dựa vào gold.
- **Escalation:** số/claim quyết định không đủ input; bất đồng law cần chuyên môn; yêu cầu factual beyond verified scope. Không sửa âm tiền bằng góp vốn tác giả chưa đặt.
- **Failure modes:** totals pass nhưng sai ngày tiền; simulation thành law; trả “no issues” từ summary thay source; stale version.
- **Acceptance:** lỗi vật chất có thể replay; kết quả nói rõ inspected/not inspected; raw giữ nguyên; writer sửa xong có recheck đúng scope/version.

## Tái sử dụng và phát triển sau

Chọn các role defaults theo TOML lúc thực thi, không copy cấu hình cũ vào repository. User override tạm Astra/ultra/priority chỉ áp invocation được yêu cầu, không thiết kế mọi role cần ultra. Chưa có bằng chứng model nào tối ưu cost/quality cho pipeline này. Native agent tools ưu tiên nếu hỗ trợ; fallback CLI chỉ với quyền thực tế và scope read-only/write rõ. Không tự tạo sidebar chats, cài dependency hoặc nới quyền khi thiếu capability.

Giữ cơ chế admission của [policy](../docs/skill-admission-policy.md); sau khi user mở Phase 03, trước tiên kiểm contract/smoke trên task nhỏ. Tạo role A2 chỉ nếu prompt lặp và ownership cần persistence; A0/A1/A3 có thể tiếp tục dùng năng lực có sẵn. Blueprint không là lệnh cài bốn agents.
