# IMPLEMENTATION TASK
# YTCO PHASE 13 — BOUNDED AUDIENCE & PRODUCT VALIDATION

## 1. Project Context

Repository: `narrative-lab`

Channel: Đời Thừa

Research baseline:

`bab083d09aef0764c7ce52268569fcd18086cdd6`

Research directory:

`research/youtube-content-optimization/`

Master Research Phase 00–12, Supplement 01 và Supplement 02 đã được review độc lập.

Trạng thái bàn giao được đề xuất:

`RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS`

Các kết luận hiện hành:

- B001/B002/C003: CONDITIONAL GO cho validation.
- EXP-008: Có tín hiệu cải thiện cục bộ trên văn bản.
- SUP-EXP-01: NO_COMBINED_SIGNAL.
- Candidate rubric C1: EXPERIMENTAL.
- Audience fit: UNVERIFIED.
- Market demand: PARTIALLY_SUPPORTED.
- YouTube performance improvement: NOT_ESTABLISHED.
- Production admission: PENDING_OWNER.

## 2. Architectural Boundary — Quan trọng

Project Owner đã quyết định phát triển một repository độc lập chuyên về YouTube Content Evaluation.

Repository đó sẽ chịu trách nhiệm nghiên cứu và phát triển các năng lực đánh giá:

- Market & Trend.
- Audience Fit.
- Content Concept.
- Script Quality.
- Listening Experience.
- Retention Risk.
- Title.
- Thumbnail.
- Packaging.
- Video Product Quality.

Vì vậy, NarrativeLab không được tự mở rộng Phase 13 thành một chương trình xây dựng YouTube Evaluation Toolkit.

Không xây dựng lại các rubric hoặc evaluation skills diện rộng.

Không tạo dependency bắt buộc vào repository đánh giá YouTube chưa hoàn thành.

NarrativeLab vẫn chịu trách nhiệm kiểm chứng những giả thuyết cụ thể liên quan đến storytelling, content promise và các kịch bản hiện có.

Kết quả Phase 13 phải có khả năng bàn giao cho repository đánh giá độc lập trong tương lai thông qua artifact và evidence có version rõ ràng.

---

# 3. Mission

Phase 13 tập trung trả lời bốn câu hỏi:

1. Người xem mục tiêu có muốn lựa chọn các câu chuyện hiện tại của Đời Thừa không?
2. Người nghe có hiểu và nhận được giá trị kinh tế, cảm xúc mà câu chuyện hứa hẹn không?
3. Những thay đổi từ Master Research có thực sự cải thiện trải nghiệm người nghe không?
4. Kết quả nào đủ mạnh để đề xuất thay đổi phương pháp phát triển kịch bản của NarrativeLab?

Không mặc định phiên bản mới tốt hơn phiên bản gốc.

Không mặc định cần thay đổi hệ thống sau khi hoàn thành validation.

---

# 4. Non-negotiable Constraints

- Không viết thêm kịch bản mới.
- Không sửa các kịch bản baseline.
- Không xây dựng YouTube Evaluation Skills mới.
- Không thay thế rubric hiện hành bằng C1.
- Không tạo thêm Agents nếu không cần thiết.
- Không thay đổi production workflow.
- Không nghiên cứu thị trường diện rộng lần nữa.
- Không dùng AI giả lập người xem rồi gọi đó là human validation.
- Không tạo CTR, retention, impressions hoặc audience feedback giả.
- Không tự tuyển người tham gia.
- Không tự xuất bản video.
- Không sử dụng dịch vụ trả phí khi chưa được duyệt.
- Không push repository.
- Không tự động phê duyệt G5.

Mọi hoạt động cần người tham gia, tài khoản, media hoặc quyền bên ngoài phải được Project Owner cung cấp hoặc phê duyệt riêng.

---

# PHASE 13.0 — Research Closure & Decision Freeze

## Objective

Chốt kết luận hiện hành của Master Research và hai supplement.

Không chạy lại toàn bộ research.

## Tasks

Đọc các tài liệu:

- `sources/user-commission.md`
- `README.md`
- `research-manifest.md`
- `acceptance-report.md`
- `final-research-report.md`
- `final-recommendation.md`
- `supplement-01/completion-report.md`
- `supplement-02/completion-report.md`
- `supplement-02/clause-reconciliation.md`
- `rewrites/selection-and-dispositions.md`
- `rewrites/31-independent-blind-review.md`
- `system-improvement/34-proposed-system-changes.md`
- `real-world-validation/36-real-world-validation-plan.md`
- `real-world-validation/37-youtube-analytics-feedback-loop.md`

Xác nhận:

- HEAD hiện tại.
- Research baseline.
- Working tree.
- Version và hash của chín kịch bản A/B/C.
- Các protocol và rubric có liên quan.

Nếu HEAD khác bab083d, ghi rõ sự khác biệt và không thực hiện destructive checkout hoặc reset.

Tạo Current Decision Index phân biệt:

- Kết luận hiện hành.
- Kết luận lịch sử.
- Evidence.
- Confidence.
- Limitations.
- Điều kiện thay đổi quyết định.
- Quyền quyết định của Project Owner.

Không sử dụng 91,3% làm tỷ lệ nghiệm thu chính thức.

## Deliverables

- `research-closure.md`
- `current-decision-index.md`
- `validation-baseline.json`

## Acceptance

Baseline và kết luận được xác định rõ, có locator, không thay đổi artifact lịch sử.

---

# PHASE 13.1 — Validation Readiness

## Objective

Chuẩn bị một bộ validation thực dụng, tối giản và có thể thực hiện với người thật.

Tái sử dụng tối đa kế hoạch và template đã có từ báo cáo 36–37.

Không tạo thêm infrastructure phức tạp.

## Hypotheses

Xây dựng registry tối thiểu cho:

- H01 — Content Relevance.
- H02 — Content Selection.
- H03 — Economic Comprehension.
- H04 — Listening-first Intervention.
- H05 — Narrative Trade-off.
- H06 — Story Value.
- H07 — Storytelling Format Fit.

Mỗi hypothesis gồm:

- Evidence hiện tại.
- Counterevidence.
- Primary outcome.
- Required input.
- Validation method.
- Decision affected.
- Falsification condition.
- Stop rule.

Không yêu cầu kiểm toàn bộ hypothesis trong một vòng.

## Participant preparation

Sử dụng audience segmentation đã có.

Đề xuất một vòng formative khoảng 12–18 người, nếu owner có đủ nguồn lực.

Đây không phải cỡ mẫu có statistical power xác lập.

Nếu nguồn lực hạn chế, ưu tiên một experiment chính thay vì chia quá nhỏ cho cả ba kịch bản.

Chuẩn bị:

- Participant screening.
- Consent.
- Allocation plan.
- Response forms.
- Data dictionary.
- Recall questionnaire.
- Coding guide.
- Missing-data rules.

Không thu thông tin nhận dạng hoặc dữ liệu cá nhân không cần thiết.

## Deliverables

- `validation-plan.md`
- `hypothesis-registry.csv`
- `protocols/`
- `templates/`

---

# PHASE 13.2 — Content Promise Validation

## Objective

Xác định liệu người xem có muốn lựa chọn câu chuyện trước khi tiếp xúc toàn bộ kịch bản.

Không nghiên cứu thêm hàng loạt chủ đề mới.

## Scope

Sử dụng ba câu chuyện hiện có:

- YT-EXP-001 — Kiện hàng có hai địa chỉ.
- YT-EXP-002 — Hẹn trả vào thứ Sáu.
- YT-EXP-003 — Chừa chỗ cho một cái tên.

Tái sử dụng 15 content angles đã nghiên cứu.

Chọn tối đa ba promise cho mỗi câu chuyện dựa trên:

- Tính trung thực với nội dung.
- Sự khác biệt có ý nghĩa.
- Giả thuyết audience relevance.
- Khả năng kiểm chứng.

## Concept cards

Mỗi card gồm:

- Anonymous ID.
- Content promise.
- Short premise.
- Format.
- Estimated duration.
- Expected value.
- Version reference.

Giữ độ dài và mức chi tiết tương đương.

Không tiết lộ:

- Điểm AI review.
- Phiên bản được khuyến nghị.
- Original hay optimized.
- Giả thuyết mà researcher muốn chứng minh.

Luôn cho phép người tham gia không chọn nội dung nào.

## Evaluation questions

Tập trung vào:

- Người xem kỳ vọng câu chuyện sẽ nói về điều gì?
- Vì sao họ muốn hoặc không muốn xem?
- Họ có nhận thấy sự liên quan với bản thân không?
- Họ mong nhận được kiến thức, trải nghiệm hay cảm xúc gì?
- Họ có sẵn sàng dành thời gian cho định dạng này không?
- Họ thích storytelling hay nội dung giải thích trực tiếp hơn?
- Content promise có tạo kỳ vọng sai không?

Không sử dụng kết quả lựa chọn concept như CTR hoặc bằng chứng quy mô thị trường.

Không xây dựng thêm scoring framework.

## Deliverables

- `concept-validation-protocol.md`
- `stimuli/concept-cards/`
- `concept-response-template.csv`
- `concept-analysis-plan.md`

Nếu chưa có participant thực tế, giữ execution là NOT_RUN.

---

# PHASE 13.3 — Listening A/B Validation

## Primary experiment

`EXP-HUMAN-001`

So sánh:

- A002 — Original.
- B002 — Targeted Improvement.

Đây là experiment ưu tiên cao nhất vì có intervention tương đối dễ cô lập và evidence textual từ EXP-008.

## Research question

B002 có giúp người nghe phân biệt tốt hơn:

- 112 triệu đồng chênh lệch dự án trước thuế và công quản lý.
- 120 triệu đồng vốn ban đầu.
- 2 triệu đồng khả dụng vào chiều thứ Sáu.

Đồng thời kiểm xem sự thay đổi có làm giảm tính tự nhiên, cảm xúc hoặc nhịp kể không.

## Stimulus preparation

Sử dụng đúng script đã đóng băng.

Nếu có audio:

- Cùng voice.
- Cùng cấu hình đọc.
- Cùng tốc độ mục tiêu.
- Cùng mức âm lượng.
- Cùng cách xử lý nhạc nền.
- Cùng disclosure.
- Cùng packaging trung tính.

Không cắt hoặc thêm lời giải thích vào một phiên bản.

Ghi version, hash, thời lượng và các khác biệt thực tế.

Nếu không có công cụ hoặc quyền tạo audio, chuẩn bị specification và hướng dẫn owner cung cấp.

## Experimental design

Sử dụng between-subject design.

Mỗi người chỉ nghe một phiên bản trước khi đo primary recall.

Không cho người nghe đọc script, xem đáp án hoặc tham gia concept test của cùng truyện trước phép đo chính.

Không dùng cùng một người nghe cả hai bản rồi coi đó là hai quan sát first-listen độc lập.

## Primary outcome

Khả năng hiểu đúng bản chất và thời điểm của ba khoản tiền.

Coding categories:

- CORRECT.
- PARTIALLY_CORRECT.
- MATERIAL_MISUNDERSTANDING.
- NOT_RECALLED.

Khóa coding guide và oracle trước khi thu dữ liệu.

## Secondary outcomes

- Narrative comprehension.
- Character decisions.
- Understanding of consequences.
- Emotional engagement.
- Perceived naturalness.
- Listening difficulty.
- Voluntary completion.
- Recall of central dilemma.
- Perceived value.

Không cộng tất cả outcome thành một điểm số tổng.

## Decision rules

- SUPPORTS_LOCAL_INTERVENTION.
- KEEP_ORIGINAL.
- TARGETED_REVISION_REQUIRED.
- INCONCLUSIVE.

Đối với formative sample, tiêu chí là tìm bằng chứng có ích cho quyết định biên tập, không tuyên bố statistical superiority.

Không tăng sample hoặc thay đổi protocol để tìm kết quả mong muốn.

## Deliverables

- `protocols/EXP-HUMAN-001.md`
- `listening-stimulus-manifest.json`
- `listening-response-template.csv`
- `comprehension-coding-guide.md`
- `allocation-plan.md`
- `listening-analysis-plan.md`

---

# PHASE 13.4 — Existing Product & Analytics Evidence

## Objective

Kiểm tra bằng chứng từ video đã xuất bản nhằm phân biệt vấn đề kịch bản với vấn đề sản xuất hoặc phân phối.

Video tham chiếu:

https://youtu.be/gIJc8EReOm0

Không yêu cầu xuất bản video mới.

## Media evidence

Nếu có quyền truy cập media, ghi nhận những vấn đề cụ thể liên quan tới:

- Opening.
- Voice-over.
- Narrative continuity.
- Economic explanation.
- Visual–narration alignment.
- Listening difficulty.
- Ending.

Mọi nhận định về âm thanh và hình ảnh phải dựa trên quan sát trực tiếp và có timestamp.

Nếu chỉ có caption, giữ phạm vi caption-only.

Không biến phần này thành một Video Evaluation Framework mới.

## YouTube Studio intake

Chuẩn bị hướng dẫn owner cung cấp:

- Impressions.
- Impression CTR.
- Views.
- Watch time.
- AVD/APV.
- Audience retention.
- First 30-second retention.
- Traffic sources.
- Search terms nếu có.
- Relevant comments.
- Packaging version.
- Observation window.

Phân tích theo scope dữ liệu thực tế.

Không áp dụng một CTR hoặc retention threshold chung cho mọi video.

Không kết luận script yếu chỉ vì video mới có ít views.

Nếu dữ liệu chưa đủ, giữ UNKNOWN hoặc INCONCLUSIVE.

## Deliverables

- `studio-export-guide.md`
- `media-observation-template.md`
- `analytics-intake-template.csv`
- `existing-product-evidence-report.md`

Nếu không có media hoặc analytics, báo blocker và không tạo finding giả.

---

# PHASE 13.5 — Evidence Synthesis & NarrativeLab Decision

Chỉ thực hiện kết luận thực chứng khi có dữ liệu phù hợp.

Phân biệt:

- Textual evidence.
- AI reviewer judgment.
- Human preference.
- Human comprehension.
- Human recall.
- Observed listening behavior.
- YouTube platform analytics.

Đánh giá vấn đề theo các tầng:

1. Topic.
2. Content promise.
3. Narrative structure.
4. Economic storytelling.
5. Listening experience.
6. Emotional value.
7. Production.
8. Distribution.

Không mặc định mỗi vấn đề phải dẫn đến thay đổi Agent hoặc Skill.

Đối chiếu P01–P06 từ Master Research và đưa ra quyết định:

- KEEP_CURRENT.
- ADOPT_SMALL_CHANGE.
- LIMITED_PILOT.
- NEED_MORE_EVIDENCE.
- REJECT.

Các thay đổi được đề xuất chỉ thuộc trách nhiệm của NarrativeLab.

Những phát hiện liên quan đến evaluation methodology, title, thumbnail và product evaluation cần được ghi thành handoff evidence cho YouTube Evaluation Toolkit độc lập.

Không tự triển khai thay đổi production.

## Deliverables

- `validation-evidence-synthesis.md`
- `hypothesis-disposition.csv`
- `narrativelab-change-decisions.md`
- `external-evaluation-handoff.md`

---

# PHASE 13.6 — Independent Review & Decision Gate

Sử dụng một fresh reviewer độc lập với việc chuẩn bị stimuli và phân tích chính.

Kiểm:

- Baseline integrity.
- Protocol lock.
- Participant eligibility.
- Allocation.
- Exposure contamination.
- Missing data.
- Raw/derived consistency.
- Coding limitations.
- Negative results.
- Counterevidence.
- Unsupported conclusions.
- Generalization limits.

Nếu chưa có human outcome, chỉ review validation readiness.

Không nghiệm thu audience validation từ một bộ protocol và biểu mẫu.

Final decisions:

- GO_BOUNDED_NARRATIVELAB_PILOT.
- CONDITIONAL_GO.
- KEEP_CURRENT_SYSTEM.
- REPOSITION_CONTENT.
- INCONCLUSIVE.
- BLOCKED_EXTERNAL_INPUT.

## Deliverables

- `independent-review.md`
- `acceptance-report.md`
- `final-recommendation.md`
- `owner-decision.md`

---

# 5. External Evaluation Handoff

Chuẩn bị một data contract nhẹ để repository YouTube Evaluation Toolkit có thể sử dụng kết quả NarrativeLab trong tương lai.

Không xây dựng API hoặc integration runtime.

Handoff có thể chứa:

- Artifact ID và version.
- Content type.
- Channel identity reference.
- Target audience hypothesis.
- Script reference/hash.
- Content promise.
- Title/thumbnail references nếu có.
- Experimental condition.
- Textual findings.
- Human validation findings nếu có.
- Analytics reference nếu có.
- Known limitations.
- Counterevidence.

Phân biệt dữ liệu hiện có và dữ liệu chưa thu thập.

Không thiết kế scoring framework thay cho repository độc lập.

Không chuyển thông tin nhận dạng người tham gia sang repository khác.

---

# 6. Repository Structure

Ưu tiên convention hiện có.

Thư mục đề xuất:

```text
research/youtube-content-optimization/
└── phase-13-validation/
    ├── README.md
    ├── phase-manifest.md
    ├── research-closure.md
    ├── current-decision-index.md
    ├── validation-baseline.json
    ├── validation-plan.md
    ├── hypothesis-registry.csv
    ├── protocols/
    ├── stimuli/
    ├── templates/
    ├── evidence/
    ├── analysis/
    ├── reviews/
    ├── owner-handoff/
    │   ├── START-HERE.md
    │   ├── required-inputs.md
    │   ├── participant-guide.md
    │   └── studio-export-guide.md
    ├── external-evaluation-handoff.md
    ├── acceptance-report.md
    └── owner-decision.md
```

Không tạo file rỗng hoặc hàng chục báo cáo chỉ để đạt số lượng deliverable.

---

# 7. Execution Stages

## Stage A — Validation Readiness

Được phép triển khai ngay:

- Research closure.
- Baseline freeze.
- Hypothesis registry.
- Concept test preparation.
- Listening A/B preparation.
- Media/Studio intake preparation.
- External evaluation handoff specification.
- Owner handoff.
- Independent readiness review.

## Stage B — Evidence Collection

Chỉ thực hiện khi Project Owner cung cấp dữ liệu hoặc phê duyệt hành động tương ứng.

Không tự suy ra quyền tuyển người, tạo media hoặc xuất bản từ việc phê duyệt Stage A.

## Stage C — Evidence Analysis

Chỉ bắt đầu cho từng experiment khi có dữ liệu phù hợp.

Phân tích dữ liệu theo protocol đã khóa và đưa ra quyết định.

Không tự chuyển sang nâng cấp production system.

---

# 8. Context & Cost Management

Ưu tiên tối giản.

- Tái sử dụng artifact hiện có.
- Đọc tài liệu theo dependency.
- Không nạp toàn bộ research vào mọi context.
- Không tạo thêm council lớn.
- Không lặp lại AI review khi không có câu hỏi mới.
- Không chạy nhiều model để tìm đồng thuận.
- Mỗi experiment có context packet nhỏ.
- Ghi nhận token usage khi có.
- Không ước lượng billing nếu thiếu dữ liệu.
- Bảo toàn lịch sử và raw evidence.
- Commit riêng từng workstream hoàn chỉnh.
- Không push.

---

# 9. Acceptance

Phân biệt hai loại nghiệm thu.

## Readiness Acceptance

- BASELINE_FROZEN.
- PROTOCOL_READY.
- STIMULI_READY hoặc BLOCKED có lý do.
- DATA_TEMPLATES_READY.
- OWNER_HANDOFF_READY.
- INDEPENDENT_READINESS_REVIEW_COMPLETE.

## Execution Acceptance

Chỉ nghiệm thu khi có outcome thực tế.

Không sử dụng trạng thái READY để thay thế COMPLETED.

Báo cáo cuối phải có:

| Workstream | Status | Evidence | Blocker | Next action |
|---|---|---|---|---|

Không sử dụng tỷ lệ phần trăm tổng hợp để che khuất dependency.

---

# 10. Immediate Execution Instruction

Bắt đầu Stage A — Validation Readiness.

Hoàn thành phần khả thi trong repository hiện tại.

Không xây dựng YouTube Evaluation Toolkit trong NarrativeLab.

Không tạo thêm kịch bản.

Không thay đổi Agents, Skills hoặc workflow production.

Không giả lập audience.

Không tự mở Stage B khi thiếu authorization hoặc dữ liệu.

Kết thúc tại một trong các trạng thái:

- READY_FOR_OWNER_VALIDATION.
- PARTIAL_VALIDATION_READINESS.
- BLOCKED_EXTERNAL_INPUT.

Bàn giao commit, acceptance report, independent readiness review và owner handoff.

Báo cáo bằng tiếng Việt.

Mục tiêu là xây dựng vòng phản hồi thực tế cho NarrativeLab, đồng thời chuẩn bị bằng chứng có thể tái sử dụng bởi một hệ thống đánh giá YouTube độc lập trong tương lai.