# Foundation contracts v1 — experimental

## Representation và ownership

`project-state.json` schema version 1, UTF-8, một coordinator ghi. Project root là trust boundary cho **artifact paths**: relative path, không `..`, absolute, symlink escape hoặc `.git`. State gồm identity/mode/profile, brief, author/designated humans, stage, artifacts, tasks, evidence, findings, assumptions, budget và checkpoint. `synthetic` chỉ cho fixtures; record `fixture` không được áp live.

Artifact key và kind ổn định, record có path/kind/owner/version/sha256/status/dependencies/history. Kinds: brief, research, architecture, script, ledger, evidence, other. Status: PARTIAL, READY, FROZEN, STALE. Whole draft gửi review và final phải là `script` FROZEN. Thay version tạo **path mới**, giữ file/history cũ. Owner scalar là một execution identity; giao writer khác phải quyết định explicit, helper không tự chuyển. Artifact phụ thuộc lưu impact labels và version/hash đã dùng, không chỉ tên file. Task writers chỉ có quyền với outputs thuộc owner của họ, không cùng giữ một path. Đây là kiểm dispatch contract, không OS ACL.

Hash mới cần `impact` + `reason`: `brief`, `research`, `financial`, `narrative`, `editorial`, `all`. `all` lan mọi dependency; còn lại chỉ lan cạnh có impact hoặc `all`. Thay số tiền không được khai typo. Helper không thể phân loại semantic diff; owner chịu lý do và recheck. Review receipt luôn bind exact hashes: dù typo vẫn stale review, có thể **scoped recheck** mới thay full review khi phù hợp EDR4. Không tự làm stale unrelated source research. Brief đổi trọng yếu dùng impact `all`.

## Task và output

Task cần ID/project/purpose/role/actor, inputs `{artifact: {version, sha256}}`, required context với section/reason, permissions, writes, outputs, acceptance criteria, limit_seconds, stop_conditions, failure_behavior, escalation. Vai A2 không writes vào script; output review do coordinator lưu từ stdout có thể dùng owner khác được chỉ định qua task chỉ khi không trao quyền canon. Trong helper actor phải sở hữu mọi write/output; reviewer sở hữu review artifact riêng.

`start` reserve toàn bộ limit_seconds vào project budget **trước dispatch**; thất bại vẫn tiêu reservation. Retry tối đa một lần/task, không refund/reset. Thời gian reservation không là measured usage. Supervisor/coordinator đặt timeout bên ngoài utility; không claim utility enforcement process. Task active mới start lại bị từ chối; sau interruption ghi PARTIAL/BLOCKED/FAILED hoặc reconcile trước retry. Budget không còn thì chỉ tổng hợp phần có và gaps, không dispatch.

`finish` nhận status COMPLETE/PARTIAL/BLOCKED/FAILED, actual outputs + version/hash, scope, evidence, gaps, unresolved, next_action, acceptance record (`checked_by`, `method`, `evidence`). COMPLETE chỉ được giữ khi outputs tồn tại, fresh, READY/FROZEN, declared inputs còn đúng và acceptance evidence có nội dung, không còn gaps/unresolved. Exit 0/acknowledgement không đủ; thiếu synthesis hạ PARTIAL. Acceptance record là coordinator kiểm **nội dung**, không chỉ filesize; helper không biết một file Markdown có phải synthesis tốt hay không.

## Gates và stages

Evidence gate là record bound tới artifact version/hash cùng một output evidence artifact: actor_id, execution_id, kind (`assessment`, `independent_review`, `human_acceptance`, `fixture`), scope, limitations, result và details. Raw/normalized content có thật; target phải khớp file. Không dùng một boolean `independent: true` làm bằng chứng thực thi. Independent record cần execution receipt artifact và identity khác author lẫn owner thực tế của draft; coordinator chịu kiểm authenticity, utility chỉ kiểm liên kết. Verdict mới nhất supersede verdict trước: nếu receipt mới stale thì gate pending, không fallback sang PASS cũ.

|Gate|Điều kiện cơ học + nội dung cần người kiểm|
|---|---|
|G1|Brief+research fresh; receipt có source origins, coverage question/status/implication/gap/locator. Đủ minimum theo brief, central question COVERED, pháp lý scoped nếu applicable. Count/filled fields không chứng minh source value.|
|G2|G1 và architecture fresh; assessment trả narrative promise, ambition/vision/gap khi primary, scope/genre/causality/industry/world/ending. Nội dung là judgment, không string score.|
|G3|G2; actual FROZEN script; full-read scope; reviewer khác author/execution context; receipt; strengths/findings/disposition/limitations. Fictional fixture chỉ ở synthetic.|
|G4|G3; current final script và scoped integrity assessment đúng hash, rechecked dependencies. Không confirmed Critical hoặc material HOLD chưa được giải quyết bằng evidence hiện hành. Disclosure không là resolution.|
|G5|G4; designated human actual acceptance có external provenance, exact final hash/version. AI consensus/approval phase cũ không hợp lệ. Helper không authenticate con người; coordinator kiểm provenance.|

G4 kiểm freshness của toàn bộ dependency closure được khai cho final và assessment targets; một phương án cũ STALE không thuộc scope không tự chặn G4. Confirmed Critical/material HOLD vẫn chặn cho tới khi có resolution đúng scope. Manifest/file corruption ở bất kỳ artifact đã đăng ký vẫn chặn kiểm state: selective semantic invalidation không cho phép bỏ qua mất file hoặc bytes bị sửa ngoài versioning. Dependency graph do coordinator khai, máy không tự tìm dependency còn thiếu.

Stage tiến một bước: intake → research → architecture (G1) → drafting (G2) → review (draft frozen) → revision (G3) → final_integrity (final có) → human_acceptance (G4) → accepted (G5). Khi dependency stale, không xóa lịch sử stage; readiness báo HOLD/recheck. Cho phép rewind có reason về stage trước, nhưng không tự reset budget hoặc bằng chứng cũ. Readiness hiện tại luôn suy lại; state không giữ authoritative cached PASS.

Finding record: id/severity/confirmed/material_hold/disposition, affected artifact IDs; resolution cần changed_or_removed_claim, evidence và rechecked snapshot targets. `disclosed` vẫn open. Scope thu hẹp phải thật sự thay claim; máy không phán quyết nội dung. Không dùng handover partial để biến HOLD thành PASS. G5 pending là trạng thái bình thường sau internal handover.

## Persistence, resume và recovery

`apply` validate JSON và action, lock `.foundation.lock` bằng exclusive create, so revision, ghi temp+fsync+atomic replace. Chỉ state được transaction; không tự sửa artifact. Lock không tự xóa nếu process bị kill: xem PID/outcome, kiểm state và temp rồi mới operator recovery; không blind retry. Sau timeout có side effect chưa rõ phải reconcile identity/path/hash trước. Lỗi parse/unknown schema/path/hash/missing file trả BLOCKED, giữ bytes; không chữa state bằng guess.

`resume` kiểm state+actual files, checkpoint lịch sử, stale/incomplete tasks và remaining budget. Thứ tự: repair inconsistency → reconcile active task → recheck dependencies STALE → complete missing scope (giữ partial receipts) → bước hợp lệ theo gate hiện hành. `stale_tasks` liệt kê COMPLETE task có input/output snapshot đã superseded; outcome lịch sử không bị ghi lại và không tự dispatch lại. Coordinator dùng dependency/gate và impact để quyết định có cần task mới; danh sách này không là yêu cầu chạy lại mọi task. Không khởi chạy agent. Partial có năm nguồn hợp lệ được giữ; retry chỉ câu còn thiếu. Source inaccessible trả gap và claim limitation; reviewer unavailable giữ G3 pending, không tự đổi vai. Network/capacity timeout ghi outcome/partial artifact; max retry và budget vẫn giữ.

Checkpoint có thể ghi một stage cao hơn readiness hiện tại sau revision. Khi không còn task đang xử lý, resume tìm prerequisite đầu tiên không còn PASS trước khi đề nghị bước tiếp; ví dụ final đổi hash ở `human_acceptance` thì quay về recheck G4, không tiếp tục xin nghiệm thu trên receipt cũ. Checkpoint lịch sử vẫn giữ để reconcile.

## Portable review evidence

Lưu output được phép tại project: execution identity/role, actual inputs/version/hash/scope, findings có locators/strengths/limits/disposition. Normalized review được phép khi raw nhạy cảm; ghi normalized-by, raw provenance/hash nếu có, storage reference chỉ khi thật tồn tại. Hash không thay nội dung đã mất. Không commit credentials, full runtime logs, transcript hạn chế hoặc absolute user paths không cần thiết. Fixture rõ `synthetic`, không mang tên reviewer giả. Không di chuyển hồ sơ review lịch sử.

## CLI actions

`apply` đọc JSON action có `op`; dispatch hữu hạn: `register` (key/path/kind/owner/status/dependencies/impact/reason), `add_task` (task), `start` (task_id), `finish` (task_id/output), `evidence` (record), `finding` (record), `transition` (stage/reason). Template/state tạo bằng `init`; examples replay được trong walkthrough. Không cho raw arbitrary field mutation qua CLI. JSON schema thực thi là `validate` + action validation; contract này là human-readable specification, không thêm một schema framework song song.
