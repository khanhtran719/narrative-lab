# Phase 03.1 — Foundation hardening patch

Ngày 2026-11-30. Phạm vi: F77–F82 trên baseline `2cf366afa5410bf6af10fb8198e5dbdd203ed89b` (455 tracked files). Đây là local contract hardening; không triển khai S3/S4, Phase 03.2, production orchestration hay kịch bản mới. Human acceptance chưa được cấp.

## Reproduction và disposition

Trước sửa: 39 tests cũ PASS. Tám counterexamples cho cả sáu findings thất bại trên code baseline; không phải lỗi import/hạ tầng. Lần collection đầu vô tình kéo theo baseline tests đã được sửa; [RED record](../tests/foundation/test-results/hardening/reproduction.json) ghi lần riêng tám ca. Commit `d0677ea` giữ nguyên reproduction đầu tiên.

|Finding|Defect đã tái hiện|Thay đổi và oracle kiểm lại|Disposition|
|---|---|---|---|
|F77|Research + receipt cũ làm task mới COMPLETE|Receipt JSON mới bind task/attempt/input/output; produced/updated khác snapshot start; reused/revalidated có current acceptance. Sai task/attempt, input/output/receipt superseded không COMPLETE.|FIXED AND VERIFIED (local regressions)|
|F78|Resume đề nghị start dù stale, hết retry hoặc thiếu reservation|Resume dùng cùng startability checks. CANCELLED có reason, release write lock, giữ attempts/output/budget; replacement cùng lineage và tổng hai attempts. RUNNING bắt reconcile.|FIXED AND VERIFIED (local regressions)|
|F79|Execution receipt ID cập nhật nhưng G3 PASS cũ còn hiệu lực|Snapshot mappings cho execution, resolution và acceptance. Evidence lịch sử còn đọc được; supersede buộc recheck đúng scope, unrelated evidence không global invalidate.|FIXED AND VERIFIED (local regressions)|
|F80|Malformed receipt được ghi manifest|Validation consumed fields G1–G5, acceptance, structured review findings, origins và resolution trước atomic replace; rejected action giữ byte-identical manifest. check/resume fail closed.|FIXED AND VERIFIED (local regressions)|
|F81|Tất cả central=false vẫn G1 PASS|Cần ít nhất một central COVERED; central PARTIAL/UNSUPPORTED/NOT_APPLICABLE chặn. Peripheral gap có locator/implication, source quota và Lite invariant giữ nguyên.|FIXED AND VERIFIED (local regressions)|
|F82|Critical trong G3 biến mất ở canonical handoff|Stable IDs + review origin snapshots + canonical disposition. Review lịch sử vẫn phải reconcile; G3 cho acknowledged vào revision, G4 chặn unresolved Critical/material HOLD. Minor không global blocker; duplicate/conflicting metadata bị từ chối.|FIXED AND VERIFIED (local regressions)|

Không finding nào bị bác bỏ vì không tái hiện được. Các tests dùng file thật trong temp project; source content, semantic assessment và human decision fixtures là synthetic, không phải researcher/reviewer/người dùng đã xác nhận nội dung.

## Contract và compatibility

[Contracts v2](../studio/contracts.md) giữ representation snapshot cũ `{id: {version, sha256}}`. Không dependency/framework mới. Schema 1 thiếu binding cần thiết nên fail closed: không rewrite state/receipts lịch sử hay tự tạo receipt. Revalidation phải explicit ở project v2 mới; coordinator không reset ngân sách để lách cùng công việc. Current walkthrough dùng schema 2; kết quả walkthrough cũ giữ nguyên.

Hai attempts được tính xuyên replacement lineage, không theo ID mới. Task đã hết attempts có thể retire để giải phóng ownership nhưng không tiếp tục cùng work dưới task ID mới. Scope/identity đổi tên cố tình để lách semantic lineage nằm ngoài threat model coordinator đáng tin cậy. Không scheduler hoặc process supervisor.

G3 findings chuyển thành records thay strings. Canonical origin là report snapshot; history append-only qua action. Disposition resolved vẫn cần evidence + recheck hiện hành, disclosure/rejected/deferred không tự giải phóng blocker. Canonical metadata không được âm thầm hạ severity/materiality; đánh giá lại classification ngoài scope patch.

## Verification và integration

Risk HIGH: false completion/gate PASS có thể làm coordinator dùng công việc chưa hoàn thành. Test Scenario Matrix dùng chính requirements F77–F82 làm oracle; mapping chi tiết tại [test_hardening.py](../tests/foundation/test_hardening.py), regression nền tại [test_state.py](../tests/foundation/test_state.py). Các nhóm: valid/invalid evidence, retry boundary, stale snapshot, concurrency/atomic failure, recovery và schema compatibility. Không copy logic implementation vào expected outcome.

Walkthrough kiểm partial → brief stale → retire → replacement → current acceptance. Reservation research 100 → 200, không refund; cộng architecture và critique thành 400. Receipt execution superseded làm G3 mất PASS, assessment mới khôi phục. Material HOLD disclosure chặn G4; scoped correction/recheck mới giải phóng. Kết thúc G1–G4 PASS, G5 PENDING ở human_acceptance. Không chạy specialist sáng tác hoặc giả human acceptance.

Full suite hiện tại: **62 test methods PASS**, bao gồm 39 regression gốc (đổi fixture transport, giữ assertions), 21 hardening methods và hai methods từ independent review; subtests không tính thêm thành test methods. `test_two_concurrent_writers_cannot_both_commit` chạy hai process thật. Malformed cases đi qua apply/atomic boundary và so byte trước/sau; không giả persistence bằng mock. Fault injection trước os.replace chỉ kiểm failure đã mô hình hóa, không mô phỏng mất điện. Executable evidence validator chạy trên scope hashes mới; kết quả cuối ở [verification summary](../tests/foundation/test-results/hardening/verification.json).

[Walkthrough mới](../tests/foundation/test-results/hardening/walkthrough.json) ghi trace/revision/resume/gate và artifact hashes. [Protection](../tests/foundation/test-results/hardening/protection.json) ghi 455 files, 449 nguyên byte, sáu exceptions và 83 globals không đổi.

## Independent post-fix review

Dùng generic specialist với hướng dẫn `code_reviewer`; user override yêu cầu gpt-6-astra/ultra/priority khác TOML default gpt-6.1-sol/high. Không có native spawn tool nên dùng ephemeral Codex CLI, inner sandbox read-only và outer permission đã được runtime cấp. Không tạo sidebar chat, agent/skill/config mới. Model yêu cầu không chứng minh serving model.

[Lượt đầu](../tests/foundation/test-results/hardening/initial-review.md) đọc đủ bảy implementation/contracts/test files, ghi hashes trước/sau và trả PARTIAL với hai P2; không tái dùng verdict cũ:

- HR1: structural validation G2 lịch sử phụ thuộc genre brief hiện tại, gây từ chối cập nhật brief hợp lệ. Fix: historical shape chỉ kiểm fields hiện diện và các trường chung; readiness kiểm primary requirements với target hiện hành. Regression update brief drama → primary qua apply giữ nguyên evidence cũ và yêu cầu recheck.
- HR2: acceptance malformed có thể qua PARTIAL hoặc COMPLETE có gap do short-circuit. Fix: luôn parse/validate acceptance được cung cấp trước eligibility; kiểm cả acceptance trong attempt history. Regression PARTIAL/BLOCKED/FAILED/COMPLETE-with-gap đều từ chối malformed và giữ manifest byte-identical.

[RED bổ sung](../tests/foundation/test-results/hardening/review-regression-red.json) ghi FAILED thật trước sửa; shell in log trả 0 nên không gán exit code của child khi chưa capture riêng. Full GREEN sau sửa có receipt exit 0. Đây là sửa lỗi trực tiếp trong invariants F80/history, không mở scope ngoài patch.

Sandbox reviewer chặn temp-file suite tại setup (60 errors, chưa assertion), vì vậy không gọi đó là độc lập chạy regression PASS. Reviewer có source/memory probes; coordinator có file/process regressions thật. Lượt recheck snapshot cuối đọc code và probes nhưng TIMEOUT trước final verdict; [record timeout](../tests/foundation/test-results/hardening/recheck-timeout.json) giữ kết quả PARTIAL, không tính PASS. [Lượt kết luận giới hạn](../tests/foundation/test-results/hardening/final-recheck.md) hoàn thành nhưng trả **PARTIAL**: output đọc source bị cắt, không xác nhận đủ full read/manifest match; HR2 được reviewer xác nhận xử lý đúng qua source/probes đã quan sát, HR1 còn giới hạn đọc trong lượt này. Không phát hiện thêm confirmed material defect, nhưng đó không phải full independent acceptance. [Execution record](../tests/foundation/test-results/hardening/final-recheck-execution.json) giữ hashes, identity, requested config và giới hạn. Không chạy thêm reviewer để tìm verdict thuận lợi.

**Gate independent closure: BLOCKED/PARTIAL.** Coordinator đã kiểm 62 regressions và snapshot cuối, nhưng không dùng self-review thay phần independent full-scope sign-off chưa đủ bằng chứng. Người tiếp nhận cần một lượt đọc độc lập không bị truncate trên commit `4ddf092`; không cần đổi implementation hoặc chạy lại các phase cũ nếu chưa có finding mới.

## Baseline protection và giới hạn

Verifier patch so từng byte của 455 baseline files; không dùng verifier cũ 430-file baseline để claim hardening protection. Sáu exceptions có mục đích: `studio/foundation.py`, `studio/contracts.md`, `studio/README.md`, `studio/skill-contracts.md`, `tests/foundation/test_state.py`, `tests/foundation/walkthrough.py`. File mới chỉ tests, patch evidence và báo cáo này. Original final report/review/receipts/walkthrough, standards, scripts, experiments và AGENTS giữ nguyên.

Snapshot global chỉ gồm 83 files đã enumerate trước patch; không bao phủ mọi database/runtime state. Không sửa global config. Không push, publish hoặc rewrite Git history.

Máy kiểm shape/binding/hash/ownership/reservation, không xác minh semantic completion, nguồn độc lập, luật đúng hay reviewer là con người. G1 chưa có canonical research question plan IDs nên chỉ enforce central declarations; S1 tương lai phải kiểm central scope thực chất. Finding origin/affected do coordinator/reviewer khai; máy không tìm claim bị bỏ sót. Read-only CLI review là engineering review riêng, không human acceptance hay production readiness.

## Git và bước tiếp theo

- `d0677ea` — `test: reproduce foundation lifecycle and evidence edge cases`.
- `4ddf092` — `fix: harden task recovery evidence binding and gate validation`.
- Closure commit: `docs: verify foundation hardening and record independent review` (chứa báo cáo này; tra `git log` sau commit để lấy full hash, tránh self-reference hash).

**Chưa đề xuất chuyển Phase 03.2** khi independent full-scope closure còn PARTIAL. Implementation và local verification đã hoàn thành, bàn giao cùng blocker review được khai rõ; không tuyên bố production readiness. Người dùng quyết định nghiệm thu và hướng xử lý gate còn lại. Không triển khai phase tiếp theo.


## Acceptance checklist

- [x] Cả F77–F82 tái hiện bằng actual baseline counterexamples; có RED trước sửa.
- [x] Existing regressions và new hardening/HR1–HR2 regressions PASS; R1–R4 giữ nguyên.
- [x] Recovery không reset attempts/budget; RUNNING cần reconcile.
- [x] Auxiliary evidence bound version/hash; malformed records không commit trong tested paths.
- [x] Historical Critical/material findings không mất khi handoff; G3 review không đồng nghĩa G4 resolution.
- [x] Synthetic integration dừng G1–G4 PASS, G5 PENDING.
- [x] Bảo toàn historical artifacts và 83 scoped globals; sáu exceptions được liệt kê.
- [ ] Independent full-scope closure: PARTIAL/BLOCKED vì timeout rồi truncated read; đã lưu cả hai kết quả, chưa claim acceptance.
- [ ] Human acceptance / quyết định Phase 03.2 (chưa được cấp).
