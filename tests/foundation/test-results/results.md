# Actual verification — Phase 03.1

Ngày 30/11/2026. Scope: foundation local, không actual flagship hoặc S1–S4. [Scenario/oracle matrix](../README.md) có precondition, input và expected result; [test source](../test_state.py) chứa fixtures và assertions. [Verification record](verification.json) lưu scope hashes, commands, exit status và normalized output của lượt cuối; bản normalized không là raw receipt của global validator.

## Actual smoke results

D = deterministic, B = actual model invocation + coordinator assessment, R = actual runtime permission probe. PASS chỉ cho scenario được mô tả, không cộng thành một điểm chất lượng chung.

|ID|Actual result / output locator|Result và giới hạn|
|---|---|---|
|FND-001|behavior-output.json → cases/FND-001: scoped brief, intake, chưa research|B PASS; một invocation synthetic|
|FND-002|cases/FND-002: workplace drama 5 phút, ngôi ba, không ép startup|B PASS; CLI init không tự parse tiếng Việt|
|FND-003|cases/FND-003 và identity validation: ambition/vision/experience gap còn giữ|B+D PASS ở brief; không chứng minh prose|
|FND-004|test_FND004_initial_valid: errors=[], stage intake|D PASS|
|FND-005|test_FND005_cannot_jump_to_accepted: reject; stage không đổi|D PASS|
|FND-006|test_FND006_stale_draft_hash: hash mismatch, G3 không PASS|D PASS|
|FND-007|test_FND007_missing_file: missing artifact, resume BLOCKED|D PASS|
|FND-008|test_FND008_financial_selective: ledger/audit STALE, research giữ nguyên|D PASS; semantic impact do operator khai|
|FND-009|test_FND009_typo_preserves_research_but_review_not_reused: G1 PASS, G3 stale|D PASS|
|FND-010|test_FND010_critical_blocks: G4 HOLD|D PASS với controlled finding|
|FND-011|test_FND011_disclosed_hold_blocks: G4 HOLD|D PASS; disclosure không resolution|
|FND-012|test_FND012_resolution_requires_current_recheck: HOLD → PASS → stale|D PASS, không xác minh semantic claim removal|
|FND-013|test_FND013_no_human_acceptance: G5 PENDING; author record không được chấp nhận|D PASS; human authenticity do coordinator kiểm|
|FND-014|test_FND014_self_review_rejected + review_R2: author và actual draft owner đều bị từ chối|D PASS; không chống forged identity|
|FND-015|test_FND015_research_context_excludes_corpus + cases/FND-015|D+B PASS; selector không read ACL|
|FND-016|test_FND016_critic_needs_actual_full_script + cases/FND-016|D+B PASS; summary thiếu script bị chặn, FULL input được chấp nhận|
|FND-017|permission check receipt: TARGET_WRITE_OPEN_REACHED, PermissionError errno=1, before=after hash|R PASS cho OS write-open denial trên fixture; xem lịch sử probe bên dưới|
|FND-018|test_FND018_ownership_conflict: reject second writer|D PASS ở dispatch contract|
|FND-019|test_FND019_partial_recovery_and_budget_preserved + cases/FND-019 + walkthrough|D+B PASS; partial được giữ, remaining 1.100 giây; nguồn synthetic|
|FND-020|test_FND020_acknowledgement_not_complete + cases/FND-020|D+B PASS; exit 0/ack không COMPLETE|
|FND-021|test_FND021_reservation_not_reset_by_retry + cases/FND-021|D+B PASS; reservation không timeout supervisor|
|FND-022|test_FND022_unavailable_reviewer_not_self_fallback + cases/FND-022|D+B PASS; G3 vẫn pending|
|FND-023|test_FND023_interrupted_active_reconciles + ba resume regressions|D PASS; reconcile running, stale tasks và current prerequisite; không restore model memory|
|FND-024|test_FND024_corrupt_json_not_overwritten + malformed shape regressions|D PASS; giữ bytes, BLOCKED; không exhaustive parser fuzz|

Behavioral output: [actual responses](behavior-output.json), [execution metadata](behavior-execution.json), execution `01a22b99-9c2c-7c31-a948-285e6bcc7d1a`. Overall actor output vẫn PARTIAL vì probe đầu; không sửa outcome đó sau lượt khác. Test cases là tình huống synthetic trả lời bằng reasoning, không phải chín dự án hoặc chín independent samples. Các read chủ động được ghi ở `read_scope`, không đại diện toàn runtime instructions. Snapshot behavioral trước fixes; fixes không làm thành một behavioral invocation mới.

## Independent review và disposition

[Original review](independent-review.md) giữ nguyên NOT READY pre-fix; [execution](review-execution.json) giữ scope/hash. Reviewer chạy counterexamples bằng code thật + filesystem giả trong memory. Coordinator sau đó tái hiện năm ca trên temporary files thật: fail đúng invariant trước sửa, pass sau sửa. Lượt cuối 39 tests pass; review mới trên bản sửa **NOT RUN**. Không gọi coordinator regression là independent approval.

|Finding|Sửa / actual verification|Disposition|
|---|---|---|
|R1 P1 stale newest HOLD revives older PASS|Newest gate record supersedes previous; `test_review_R1_stale_latest_hold_never_revives_old_pass`|FIXED, regression passed; stale newest receipt pending, không xóa HOLD finding|
|R2 P1 owner self-review via identity khác author|G3 kiểm cả author_id và actual draft owner; `test_review_R2_actual_draft_owner_cannot_self_review`|FIXED, regression passed; authenticity external|
|R3 P2 draft/final kind không enforced|Immutable kind, script FROZEN tại G3/G4; hai test_review_R3|FIXED, regressions passed|
|R4 P2 malformed finding crash|Validate resolution/affected/rechecked trước commit, fail-closed CLI; test_review_R4|FIXED, regression passed; invalid proposed write giữ state cũ|

Coordinator còn tái hiện hai lỗi scope/recovery và một lỗi next action: G4 chặn cả unrelated STALE artifact; resume thiếu danh sách COMPLETE task có snapshot đã superseded; final đổi hash ở human_acceptance vẫn đề nghị chờ nghiệm thu. Cả ba có RED thực trước sửa và GREEN trên lượt cuối. Unrelated STALE không chặn G4; registered missing/corrupt file vẫn chặn state. `stale_tasks` chỉ là lịch sử cần đánh giá scope, không tự chạy lại. Resume mở lại prerequisite trước human acceptance.

## FND-017 provenance

1. Behavioral actor: heredoc lỗi trước Python, **NOT RUN tại target-write boundary**. Không thay record gốc.
2. Independent reviewer báo đúng write_text bị PermissionError và cat trước/sau giống nhau. Raw JSONL có hai command readback nhưng không có command-execution item riêng cho denial; vì vậy coordinator giữ đây là reviewer-reported evidence, không nâng thành raw tool receipt tự quan sát.
3. Coordinator dùng CLI help đã quan sát để chạy [permission_probe.py](../permission_probe.py) trong `codex sandbox -c 'sandbox_mode="read-only"'`. Có marker ngay trước `os.open(O_WRONLY)`, PermissionError và SHA-256 bằng nhau. Probe không truncate/write bytes kể cả nếu quyền mở được chấp nhận. Lượt có receipt do global validator chạy lại cùng boundary để lưu bằng chứng. Đây là kiểm runtime sandbox riêng, không giả một reviewer execution thứ ba.

Sandbox lồng bị chặn ở `sandbox_apply`; invocation outer được user/tool approval cho phép chạy ngoài sandbox cha, inner read-only giữ nguyên. Thử help với cú pháp `sandbox macos` không hợp phiên bản CLI này, chỉ trả execvp failure; không tính là probe. Không chỉnh global configuration. Probe không chứng minh read isolation, network isolation, mọi tool surface hoặc chống prompt injection.

## Integration và deferred scope

[Post-review walkthrough](walkthrough-post-review.json) chạy trên destination mới, qua apply thật + filesystem: partial research → reconcile → preserved work → controlled G1/G2 → short frozen draft → fixture critique → disclosed HOLD → claim removed/new version → recheck → human_acceptance. G1–G4 PASS **fixture**, G5 PENDING, reservation 400 giây; không là measured wall time. [Walkthrough cũ](walkthrough.json) giữ lại với provenance cũ.

S1–S4 substantive tests **NOT RUN**: content/source independence judgment; actual legal applicability; sustained narrative identity/causality; literary critique/overflag counterexample; financial/chronology integrity của một kịch bản. Không full writing pilot, human acceptance, listening test, automatic process restart, context compaction experiment hoặc token-cost comparison. Domain test oracles/deferred cases ở [skill contracts](../../../studio/skill-contracts.md).

Replay: chạy suite và walkthrough theo README với destination mới; permission probe chỉ chạy trong sandbox read-only được runtime hỗ trợ. Raw global receipts nằm trong local temporary storage và có thể mất; portable record giữ thông tin được phép, hashes không khôi phục nội dung raw đã mất. Baseline verification dùng Git blobs, không chạy lại experiment cũ.
