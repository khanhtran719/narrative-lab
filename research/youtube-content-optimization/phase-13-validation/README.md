# YTCO Phase 13 — Bounded Validation Readiness

**PHASE 13 — ACCEPTED_WITH_LIMITATIONS / KEEP_CURRENT_SYSTEM.** Ngày 10/12/2026, owner [nghiệm thu phạm vi đã điều chỉnh](owner-acceptance.md) tại gói bàn giao `05ea703`, với các giới hạn đã nêu. **G5 vẫn PENDING**, chờ owner đọc ba bản v2; quyết định nghiệm thu hồ sơ không chốt G5.

**EDITORIAL_REVISIONS_COMPLETE / OWNER_SELECTED_V2.** Ngày 10/12/2026, owner chọn cả ba bản B002-v2, C003-v2 và B001-v2 làm bản biên tập hiện hành. [Quyết định và hash từng phiên bản](owner-review.md) xác định đúng văn bản được chọn; chín baseline, Stage A và raw review giữ nguyên.

**G4 PASS_IN_SCOPE cho cả ba — SELF_REVIEW.** [Đối soát G4](g4-reconciliation.md) nối review tiền nhiệm với đúng v2, giữ disposition Minor và giới hạn; [receipt](evidence/g4-reconciliation-verification.json) khóa evidence của lượt kiểm tại `05ea703`. [Bản nghiệm thu Phase 13 dự thảo v1](acceptance-draft.md) giữ nguyên để truy vết; [quyết định nghiệm thu thực](owner-acceptance.md) đã tiếp nối dự thảo, tách biệt với G5 còn PENDING.

| Bản đọc mới | Phần sửa | Trước/sau và tự đối soát |
|---|---|---|
|[B002-v2 — Hẹn trả vào thứ Sáu](editorial-revisions/B002-v2/script.md)|C2/C7; đã bàn giao ở `c498660`, giữ nguyên trong lượt này|[Hồ sơ B002-v2](editorial-revisions/B002-v2/revision-note.md)|
|[C003-v2 — Tấm ảnh Vân gửi thay cho một lời nhờ](editorial-revisions/C003-v2/script.md)|Neo hai tối năm 2023 và chuyển về đời Mai; rút hai đoạn thao tác nghề|[Hồ sơ C003-v2](editorial-revisions/C003-v2/revision-note.md)|
|[B001-v2 — Kiện hàng có hai địa chỉ](editorial-revisions/B001-v2/script.md)|Thu gọn nhánh máy xay và giới hạn môi trường tại C5|[Hồ sơ B001-v2](editorial-revisions/B001-v2/revision-note.md)|

Lựa chọn phiên bản đã hoàn tất; dùng ba bản trên khi tham chiếu kịch bản biên tập hiện hành. Hồ sơ trước/sau và receipt giữ nguyên trạng thái tại lúc bàn giao, trước khi owner chọn bản. Chưa có kết quả khán giả hoặc production acceptance; G5 vẫn PENDING.

Ngày 10/12/2026. **Lộ trình hiện hành: [owner trực tiếp quyết định phiên bản](owner-review.md).** Owner đã bỏ bước nhờ người nghe audio và review ngoài, sau đó chọn cả ba v2. Quyết định này là OWNER_EDITORIAL_JUDGMENT về phiên bản; chưa có nhận xét chi tiết hoặc điểm từ owner. Thử nghiệm người nghe giữ NOT_RUN, disposition SKIPPED_BY_OWNER.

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
