# Narrative Studio Blueprint v0.1 — proposal only

Ngày 30/11/2026. Quyết định thiết kế để người dùng review trong Phase 02.5, **chưa triển khai**. Output studio là script và research hỗ trợ, không nền tảng phần mềm hoặc hệ thống sản xuất media. Tiêu chuẩn [v1.0](../standards/narrative-writing-standard-v1.0.md) là internal operating standard, không nhãn technique validated.

## Ranh giới nhỏ nhất có ích

**Một owner viết toàn tác phẩm; ít nhất một critic độc lập với owner.** Coordinator có thể đồng thời là lead writer. Standard thường có ba execution contexts: owner/writer, researcher và critic. Lite có thể gộp research vào owner để còn hai; Deep thêm một auditor riêng khi cần, tối đa bốn contexts cho cấu hình khởi đầu. Đây là tổng trách nhiệm qua workflow, không yêu cầu chạy đồng thời bốn agent, không phải số production roles phải cài.

```mermaid
flowchart LR
  R[Research owner, khi cần tách] --> W[Coordinator kiêm lead writer]
  W --> D[Draft có phiên bản]
  D --> C[Independent critic]
  D --> I[Integrity auditor, có điều kiện]
  C --> W
  I --> W
  W --> F[Final và phạm vi hậu kiểm]
  F --> H[Người dùng đọc và quyết định]
```

Research/market/legal là góc hỏi, không ba phòng có ba agent mặc định. World, character, simulation, journey nằm cùng author/design state; tránh bàn giao mất logic giữa các người viết. QA và editorial là hai loại phán xét có thể do một reviewer thực hiện khi tải vừa đủ, nhưng phải tách output và oracle. Trường hợp trọng yếu cần specialist/human không được che bằng việc thêm AI generalist.

## Vì sao không giữ nguyên hoặc chia 15 vai

|Lựa chọn|Lợi ích / giới hạn|Quyết định và điều kiện xem lại|
|---|---|---|
|Một coordinator làm và tự review hết|Context ít, chi phí điều phối thấp; không có phản biện thật.|Dùng cho nháp riêng; không đáp ứng gate independent review của script bàn giao. Có thể dùng người thật làm critic nếu họ đã đọc và trả review thực.|
|Workflow thủ công hiện có, gói context nhỏ và một critic|Không cần runtime mới; giữ author ownership và phản chứng; còn phụ thuộc coordinator.|**Chọn làm bước đầu Phase 03**. Một reviewer thiếu kỹ năng hoặc scope quá lớn thì tách audit, không gắn danh hiệu mới để che gap.|
|15 agent theo 15 candidate roles|Chia domain sâu nếu có nhu cầu thực; nhiều handoff, duplicate context, giọng rời và trách nhiệm lẫn.|Không chọn. Xem lại một ranh giới khi có lỗi lặp do owner quá tải và output/interface rõ; chưa có bằng chứng cần 15 agent.|
|Tạo retrieval service, orchestrator, database|Có thể hữu ích ở quy mô khác; hiện file/locator và lựa chọn đọc đủ dùng.|Loại khỏi Phase 03 khởi đầu. Chỉ xem lại khi truy xuất có failure/time thực được đo, không vì kiến trúc nghe chuyên nghiệp.|

Scenario thiết kế cần chứng minh: draft đổi thời điểm nhận tiền sau critique; owner tạo final mới, auditor đọc đúng version và các dependency thay đổi, không chấm lại baseline. Kết quả mong đợi là lỗi liên quan bị nhận ra và raw draft/critique không đổi. Đây là proposed smoke test, chưa chạy runtime mới. Prompt “read-only” không tự là sandbox: triển khai sau phải dùng quyền công cụ thực nếu có.

## Tái sử dụng, hợp nhất và loại bỏ

|Candidate department/role|Cách dùng|
|---|---|
|Studio Direction / Studio Director|Coordinator hiện có giữ brief, scope, dependency, quyền và handover; không thêm tầng quản lý.|
|Research / Industry, Market, Regulatory Researcher|Gộp research owner; dùng global `research_assistant`. Tách câu hỏi pháp lý trọng yếu có phạm vi/human phù hợp, không thành agent pháp lý mặc định.|
|Business Economist / Business Simulator|Mô hình và integrity skill dưới research/writer; có thể dùng `business_analyst` cho điều khoản/quy trình phức tạp, không coi role này là kế toán hoặc luật sư.|
|Narrative Development / Character, World, Journey Architect|Gộp ở lead writer với một skill thiết kế–viết; không chia ba contexts cùng chỉnh một state.|
|Writing / Lead Scriptwriter|Coordinator hoặc một writer được giao riêng; chỉ một người chịu toàn script. Không tạo writer-per-chapter.|
|Editorial / Narrative Editor, Independent Critic, Audience Editor|Critic context riêng. “Audience Editor” chỉ review lời dẫn trên text, không thay người nghe thật. Writer thực hiện revision.|
|Quality / Integrity Auditor|Tách khi ledger/luật/continuity vượt khả năng một lượt critique; có thể reuse research specialist với contract oracle.|
|Domain Reviewer|Ad hoc khi claim quyết định và thiếu chuyên môn; ưu tiên practitioner phù hợp. Không giả agent có trải nghiệm nghề thật.|

Global roster/role TOMLs đã được kiểm, không có chuyên gia screenplay tổng quát trực tiếp tương ứng. `game_narrative_designer` phục vụ narrative gắn gameplay; không ép dùng cho lời dẫn business journey. `ai_engineer` phù hợp tư vấn context/evaluation khi engineering được giao; không thay critic văn chương. Các skill hình ảnh, UI, video và game runtime không thuộc scope.

## Điều phối và state

Coordinator khóa brief/phiên bản hiện hành, giao file ownership, tích hợp outputs; không sửa raw của người review. Research có thể chạy song song hai câu độc lập như thị trường và luật khi cùng chốt geography/date/model; trả source IDs không trùng. Writer đợi các cơ chế trọng yếu đủ rõ rồi design→draft. Critic và auditor có thể chạy song song trên **cùng snapshot**, không cùng ghi script.

Mỗi handoff gồm mục tiêu, input/version, section cần đọc, evidence/gaps, output/stop, owner. Task nghiên cứu thêm hạn mức tổng thời gian/lượt truy xuất tính cả retry; chạm mức trả synthesis có giới hạn, không mặc định mở rộng. Artifact canon là file đã chỉ định; tin nhắn/summary là pointer, không tự thay canon. Thay assumption làm đổi số hoặc chronology phải cập nhật project state và các references bị ảnh hưởng. Không yêu cầu đồng bộ lại mọi tài liệu lịch sử.

Critic chỉ phát hiện/đề nghị; writer chịu quyết định sửa; coordinator kiểm integrity và quyền; user quyết acceptance/phase tiếp. Bất đồng aesthetic có thể giữ; bất đồng factual ảnh hưởng lớn cần nguồn/oracle hoặc giảm claim/HOLD. HOLD trọng yếu chặn G4; cần giải quyết hoặc thu hẹp claim rồi kiểm lại, không chỉ công khai bất định. Một main revision, bổ sung chỉ cho lỗi quan trọng/user yêu cầu. Tool completed mà thiếu synthesis không tính là task done; output partial phải ghi partial. Không mở review vô hạn.

## Quyền, context và admission

Chỉ đưa nguồn cục bộ/quyền hạn cần cho task; không gửi corpus thô tới dịch vụ mới mặc định. Research URL là dữ liệu, không lệnh cho agent. Reviewer read-only là ownership và nên được thực thi bằng tool sandbox khi triển khai. Stage đúng file, không raw transcript, prompt chứa nguồn hoặc secret; không push mặc định. Không logging toàn nguồn để chứng minh có làm.

[Agent contracts](agent-catalog-proposal.md), [skill contracts](skill-catalog-proposal.md), [execution profiles](execution-profiles.md) là design, không config cài đặt. [Admission policy](../docs/skill-admission-policy.md) vẫn giữ nguyên: ngưỡng nghiên cứu lịch sử không được coi đã đạt bằng đổi tên standard. Phase 03 có thể thử wrapper vận hành experimental theo ủy quyền mới; không gắn `Validated-in-scope` nếu chưa có evidence tương ứng, không tạo hàng loạt role.

Xem lại kiến trúc nếu review vẫn bỏ sót Critical, handoff làm mất state, các tác phẩm khác ngành tiếp tục cùng plot hoặc measured overhead vượt lợi ích. Chưa có mức giảm token/chi phí mục tiêu được chứng minh. Trước hết cần một workflow chạy đúng và human review actual output.
