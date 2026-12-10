# YTCO Phase 13 — Bounded Validation Readiness

**PHASE 13 — ACCEPTED_WITH_LIMITATIONS / KEEP_CURRENT_SYSTEM.** Owner đã [nghiệm thu phạm vi đã điều chỉnh](owner-acceptance.md), ghi tại `86efb2c` trên gói `05ea703`. Quyết định này giữ nguyên.

**G5 ACCEPTED — đúng ba script owner đã đọc tại YCIEL.** [Bản ghi G5 và provenance](g5-acceptance.md) tiếp nối lời duyệt thực cùng yêu cầu chuyển sang Narrative Lab. Tiếp nhận ngày 10/12, hoàn tất hồ sơ ngày 11/12/2026, Asia/Ho_Chi_Minh. Bản hiện hành của 001 là **B001-v2-YCIEL**, hash `8734db…`, khác B001-v2 nguồn `08c73f…`. Bản nguồn giữ lịch sử, không nhận G5 từ lời duyệt này.

**G4 PASS_IN_SCOPE / SELF_REVIEW.** [Đối soát hiện hành](g4-yciel-reconciliation.md) kiểm lại C5 và các phụ thuộc của 001; 002/003 khớp byte bản đã qua [G4 trước](g4-reconciliation.md). [Receipt tiếp nhận](evidence/yciel-g5-acceptance/verification.json) khóa phiên bản và phạm vi kiểm. G5 là human acceptance trong workflow nội dung; foundation state import NOT_PERFORMED, foundation validator NOT_RUN.

| Bản đã duyệt | Phạm vi biên tập / tiếp nhận | Hồ sơ |
|---|---|---|
|[B002-v2 — Hẹn trả vào thứ Sáu](editorial-revisions/B002-v2/script.md)|C2/C7; giữ nguyên bản tại `c498660`|[Revision](editorial-revisions/B002-v2/revision-note.md)|
|[C003-v2 — Tấm ảnh Vân gửi thay cho một lời nhờ](editorial-revisions/C003-v2/script.md)|Neo thời gian và rút hai đoạn nghề; giữ nguyên bản tại `4067e84`|[Revision](editorial-revisions/C003-v2/revision-note.md)|
|[B001-v2-YCIEL — Kiện hàng có hai địa chỉ](editorial-revisions/B001-v2-YCIEL/script.md)|Tiếp nhận nguyên byte; chia phép tính/chi phí và hạn giao lô trong C5|[Đối soát nguồn → bản đã duyệt](g4-yciel-reconciliation.md)|

Dùng ba bản trong bảng cho nội dung hiện hành. [Lựa chọn B001-v2 nguồn trước đây](owner-review.md), các receipt, [dự thảo nghiệm thu](acceptance-draft.md) và chín baseline giữ nguyên lịch sử. Không có kết quả khán giả hoặc production acceptance.

Owner đã bỏ bước nhờ người nghe audio và review ngoài, sau đó đọc và duyệt nội dung bộ ba tại YCIEL. G5 không bổ sung điểm hoặc nhận xét chi tiết thay owner. Thử nghiệm người nghe giữ NOT_RUN / SKIPPED_BY_OWNER; không mở lại vòng đó.


**Bổ sung theo yêu cầu mới: [một AI reviewer theo góc nhìn người nghe thị trường](market-listener-review/report.md) đã hoàn tất.** Reviewer ưu tiên B002 → C003 → B001 cho công biên tập, có điều kiện theo nhóm người nghe giả định. Đây là tư vấn AI từ văn bản và bối cảnh thị trường, không audience validation hoặc lựa chọn thay owner. Lượt review đó không sửa script; ba bản v2 ở trên là biên tập được owner giao sau đó, không có reviewer mới hoặc audio/participant.

[Acceptance](acceptance-report.md) · [Review độc lập đã có](independent-review.md) · [Manifest](phase-manifest.md). [START-HERE cũ](owner-handoff/START-HERE.md) là hướng dẫn Stage A đã khóa, được quyết định owner-only thay thế ở phần yêu cầu thu dữ liệu.

**READY_FOR_OWNER_VALIDATION — Stage A.** Giữ master đã chốt tại `bab083d`; intake `6322ea4`. Gói này chuẩn bị feedback cho những câu chuyện hiện có, không xây toolkit Evaluation. Chưa có participant/audio/Studio outcome; Stage B/C chưa mở, production giữ nguyên. Review độc lập phát hiện hai Major đã được coordinator xử lý trước freeze v1.1; raw verdict và giới hạn re-review giữ trong acceptance. Không dùng số file làm tỷ lệ nghiệm thu.

| Phần | Artifact |
|---|---|
|Baseline và quyết định|[Closure](research-closure.md), [index](current-decision-index.md), [hashes](validation-baseline.json)|
|Readiness chung|[Plan](validation-plan.md), [hypotheses](hypothesis-registry.csv), [screening/consent](protocols/screening-consent.md), [dictionary](templates/data-dictionary.md)|
|Concept|[Protocol](concept-validation-protocol.md), [sáu cards](stimuli/concept-cards/participant-pack.md), [analysis](concept-analysis-plan.md), [response CSV](templates/concept-response-template.csv)|
|Listening 002|[Protocol](protocols/EXP-HUMAN-001.md), [manifest](listening-stimulus-manifest.json), [allocation](allocation-plan.md), [coding](comprehension-coding-guide.md), [analysis](listening-analysis-plan.md), [response CSV](templates/listening-response-template.csv)|
|Product/Studio|[Evidence status](existing-product-evidence-report.md), [Studio guide](owner-handoff/studio-export-guide.md), [analytics CSV](templates/analytics-intake-template.csv), [media template](templates/media-observation-template.md)|
|Synthesis/handoff|[Synthesis](validation-evidence-synthesis.md), [disposition](hypothesis-disposition.csv), [P01–P06](narrativelab-change-decisions.md), [external contract](external-evaluation-handoff.md)|

Mapping, allocation, codebook và hồ sơ review dành coordinator/coder đúng vai trò; không gửi cả repository cho participant. Tất cả chín script frozen và dữ liệu lịch sử nguyên trạng. Header-only templates là biểu mẫu, không evidence collection. Không có push hoặc thay đổi agents/skills/workflow.

Bảng artifact trên giữ lịch sử chuẩn bị Stage A. Để làm việc tiếp theo quyết định mới, dùng [owner-review](owner-review.md), không cần mở collection lock hoặc điền dữ liệu người nghe.
