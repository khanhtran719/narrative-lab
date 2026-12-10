# Acceptance — Phase 13 Stage A

## Trạng thái hiện hành sau owner nghiệm thu — 10/12/2026

**ACCEPTED_WITH_LIMITATIONS / KEEP_CURRENT_SYSTEM.** Owner đã [nghiệm thu Phase 13 trong phạm vi đã điều chỉnh](owner-acceptance.md) tại gói bàn giao `05ea703`, giữ các giới hạn của dự thảo v1. G5 được owner để riêng, **PENDING** chờ đọc ba bản v2.

**EDITORIAL_REVISIONS_COMPLETE / OWNER_SELECTED_V2.** Owner đã trả lời “Chọn cả ba bản v2”; [bản ghi quyết định](owner-review.md) khóa lựa chọn B002-v2 tại `c498660`, C003-v2 và B001-v2 tại `4067e84` bằng hash từng script. [Bộ ba bản đọc và hồ sơ trước/sau](README.md) là điểm vào hiện hành. Các bản v2 được viết tại đường dẫn mới; chín baseline, 38 artifact Stage A và kết quả review lịch sử giữ nguyên.

| Phần việc hiện hành | Trạng thái | Bằng chứng / bước còn lại |
|---|---|---|
|Biên tập B002-v2, C003-v2, B001-v2|COMPLETE trong phạm vi chỉnh văn bản đã giao|[B002-v2](editorial-revisions/B002-v2/revision-note.md), [C003-v2](editorial-revisions/C003-v2/revision-note.md), [B001-v2](editorial-revisions/B001-v2/revision-note.md); tự hậu kiểm, không reviewer mới|
|Final integrity của ba v2|G4 PASS_IN_SCOPE / SELF_REVIEW|[Đối soát mới đúng version/hash](g4-reconciliation.md), [receipt](evidence/g4-reconciliation-verification.json); review tiền nhiệm được tái sử dụng có giới hạn, không fresh final review|
|Owner chọn phiên bản kịch bản|OWNER_SELECTED_V2|[Phản hồi trực tiếp và version/hash](owner-review.md): chọn B002-v2, C003-v2, B001-v2 làm bản biên tập hiện hành|
|Nghiệm thu phạm vi Phase 13|ACCEPTED_WITH_LIMITATIONS|[Quyết định thực của owner](owner-acceptance.md) nhận Stage A/AI advisory/ba revision/G4 tại `05ea703`, giữ giới hạn của [dự thảo v1](acceptance-draft.md); tách khỏi G5 và audience execution|
|Concept/listening ngoài owner|SKIPPED_BY_OWNER / evidence NOT_RUN|Quyết định bỏ nhóm người nghe/audio/coder vẫn áp dụng; không có kết quả thực nghiệm để nâng trạng thái execution|
|Media trực tiếp / Studio|DIRECT_MEDIA_NOT_RUN / ANALYTICS_UNKNOWN|Chưa có dữ liệu bổ sung; không chặn owner chọn bản văn bản|
|Thay đổi hệ thống / G5|KEEP_CURRENT_SYSTEM / G5 PENDING|Owner xác nhận giữ hệ thống; G5 chờ owner đọc ba v2, chưa có nghiệm thu production hoặc bằng chứng hiệu quả khán giả|

Các receipt của revision chỉ xác nhận kiểm cơ học và phạm vi tự đối soát đã ghi; trạng thái chờ owner trong receipt là lịch sử trước lựa chọn hiện hành. G4 được lập trong báo cáo/receipt riêng tại gói `05ea703`, không sửa receipt cũ. Quyết định chọn bản và nghiệm thu được ghi riêng, không thay một lượt review độc lập hoặc human validation. Master research vẫn RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS tại `bab083d`. Stage A, AI advisory, ba revision và G4 đã được owner nghiệm thu có giới hạn; audience validation chưa thực hiện, Stage B/C không được ghi đã chạy. Chỉ G5 còn PENDING chờ owner đọc và quyết định chấp nhận ba bản v2.

## Snapshot sau AI advisory review, trước các bản v2

Các đoạn dưới giữ trạng thái tại các mốc bàn giao trước. Chỉ dẫn “chưa sửa script”, trạng thái chờ chọn phiên bản và các bước thu dữ liệu trong snapshot không phải trạng thái công việc hiện hành ở bảng trên.

**Bổ sung sau owner-only amendment:** theo yêu cầu mới, [một AI market-listener review](market-listener-review/report.md) đã COMPLETE, có raw output và exit 0. Đây là tư vấn biên tập, không khôi phục audience collection. Thứ tự B002 → C003 → B001 là ưu tiên có điều kiện của reviewer; owner selection còn PENDING, chưa sửa script hoặc xác minh lợi ích với khán giả. [Verification riêng](market-listener-review/verification.json) giữ kiểm tra lượt này tách khỏi các receipt cũ.

**Cập nhật phạm vi sau bàn giao `bfcfb07`: OWNER_ONLY_REVIEW.** Theo [quyết định mới của owner](owner-review.md), bỏ thử nghe theo nhóm và bước review ngoài. Audio, participant, consent collection và coder không còn là blocker của lộ trình owner trực tiếp review văn bản. EXP-HUMAN-001 có disposition SKIPPED_BY_OWNER, evidence execution vẫn NOT_RUN. Owner review các kịch bản PENDING_OWNER_REVIEW; chưa có kết quả khán giả hoặc nghiệm thu toàn Phase 13. Phần dưới giữ báo cáo readiness tại thời điểm bàn giao; các “Next action” yêu cầu tuyển người/audio đã được lộ trình mới thay thế.

**READY_FOR_OWNER_VALIDATION — hoàn tất Stage A trong phạm vi hồ sơ.** Independent review đã thực hiện, hai Major F01–F02 được coordinator xử lý và tự đối soát trước khóa thiết kế v1.1. Raw reviewer verdict PARTIAL_VALIDATION_READINESS giữ nguyên; chưa có independent re-review cho bản sửa. Master research đã chốt riêng tại bab083d. Stage B/C chưa chạy, production không thay đổi; owner acceptance Phase13 PENDING.

| Workstream | Status | Evidence | Blocker | Next action |
|---|---|---|---|---|
|13.0 Research closure|BASELINE_FROZEN|[closure](research-closure.md), [baseline hashes](validation-baseline.json), [decision index](current-decision-index.md)|Không có blocker cho hồ sơ|Giữ chín script và tài liệu lịch sử nguyên trạng|
|13.1 Readiness chung|PROTOCOL_READY / DATA_TEMPLATES_READY|[plan](validation-plan.md), [registry](hypothesis-registry.csv), [dictionary](templates/data-dictionary.md)|Participant/consent/run lock chưa có|Owner tổ chức input, không tự tuyển|
|13.2 Concept|STIMULI_READY_TEXT / EXECUTION_NOT_RUN|[sáu cards](stimuli/concept-cards/participant-pack.md), [protocol](concept-validation-protocol.md), [analysis](concept-analysis-plan.md)|Chưa cohort riêng; listening được ưu tiên|Chạy riêng nếu owner có nguồn lực|
|13.3 Listening|PROTOCOL_READY / AUDIO_STIMULI_BLOCKED / EXECUTION_NOT_RUN|[EXP-HUMAN-001](protocols/EXP-HUMAN-001.md), [manifest](listening-stimulus-manifest.json), [coding](comprehension-coding-guide.md), [analysis](listening-analysis-plan.md)|Audio, người tham gia, consent/coders/run lock chưa có|Owner cung cấp đúng specification; sau đó mới collection lock|
|13.4 Existing product|INTAKE_READY / DIRECT_MEDIA_NOT_RUN / ANALYTICS_UNKNOWN|[status](existing-product-evidence-report.md), [Studio guide](owner-handoff/studio-export-guide.md)|Chưa media trực tiếp/export|Giữ caption-only; không tạo finding|
|13.5 Synthesis/decisions|READINESS_SYNTHESIS_READY / EMPIRICAL_SYNTHESIS_NOT_RUN|[synthesis](validation-evidence-synthesis.md), [P01–P06](narrativelab-change-decisions.md), [handoff](external-evaluation-handoff.md)|Chưa human/platform outcomes|KEEP_CURRENT_SYSTEM; không production changes|
|13.6 Independent readiness review|INDEPENDENT_READINESS_REVIEW_COMPLETE / FINDINGS_RECONCILED|[review](independent-review.md), [F01–F02](reviews/disposition.md), [raw verdict](reviews/raw-final.json)|Không còn readiness finding mở theo self-verification; chưa re-review độc lập bản sửa|Owner đọc raw verdict cùng disposition, không coi là human outcome|
|Owner handoff|OWNER_HANDOFF_READY|[START-HERE](owner-handoff/START-HERE.md), [inputs](owner-handoff/required-inputs.md)|Owner acceptance Phase13 còn PENDING|Owner quyết định input/hành động ngoài repo|

Readiness cuối: **READY_FOR_OWNER_VALIDATION**. Evidence collection **NOT_RUN**, audio **BLOCKED_NOT_SUPPLIED**, direct media **NOT_RUN**, analytics **UNKNOWN**. READY chỉ nói bộ hồ sơ có thể đưa owner tổ chức validation; không có participant outcome để nghiệm thu execution. Các input thiếu là dependency của Stage B, đã nêu ở [required inputs](owner-handoff/required-inputs.md).

[Verification](evidence/verification.json) ghi kiểm hash/link/JSON/CSV/allocation/card inventory/oracle và raw review; [design freeze](evidence/readiness-freeze.json) khóa bản sau sửa, khác [review input freeze](reviews/input-freeze.json). Kiểm cơ học và replay tài liệu không đo chất lượng audio, validity của coding, hiệu quả người nghe hoặc nhu cầu thị trường. Không tỷ lệ phần trăm tổng hợp, không tự G5. Bước tiếp theo là owner cung cấp input/quyền phù hợp, sau đó mới collection lock trước phiên đầu.

[Receipt lần đầu](evidence/verification-attempt-01.json) được giữ nguyên: 12 PASS / 1 FAIL vì hai liên kết trỏ tới chính file verification trước khi file đó được ghi ở cuối lượt kiểm. Receipt hiện hành ghi kết quả chạy lại sau khi đích liên kết đã tồn tại; không xóa lịch sử FAIL. Khi hoàn thiện bàn giao, chỉ sửa khoảng trắng trong mã video `gIJc8EReOm0` ở decision index và cập nhật hash tương ứng trong design freeze; không thay protocol hoặc stimulus.
