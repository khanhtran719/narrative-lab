# Phase 03.1 — Foundation & Orchestration Engineering

Ngày 30/11/2026. Protected baseline `75394888fd172c10b2e97e7cd0137df7fd62fa4f`. Bàn giao foundation experimental cho coordinator; dừng trước **Phase 03.2 — Editorial & Integrity Engineering**. Báo cáo này không nghiệm thu một kịch bản hoặc production skills.

## Kết quả và phạm vi

Đã có [entrypoint](../studio/README.md), intake/context routing, task/output contracts, state helper Python standard library, kiểm version/hash/ownership/gates, reservation/retry và resume. Một coordinator giữ script và state; các specialist nhận nhiệm vụ hữu hạn với scope cụ thể. Không scheduler, service, database, retrieval, dependency mới hoặc flagship mới. Không tạo custom agent hay executable S1–S4.

Utility và các regressions đã chạy trên file thật trong temporary projects. Behavioral smoke có một invocation thật, engineering review có một context độc lập thật; chúng không thay domain validation. Review độc lập phát hiện bốn lỗi, đã được tái hiện và sửa. Hậu sửa có coordinator regression verification; **chưa independent re-review**. Kết quả cụ thể và giới hạn ở [actual results](../tests/foundation/test-results/results.md); không dùng một PASS chung thay các ranh giới này.

## Bảo toàn baseline và môi trường

Baseline có **430 tracked files**. Ngoại lệ được phép duy nhất là append entrypoint Phase 03.1 vào [AGENTS.md](../AGENTS.md); governance cũ giữ nguyên. Các historical scripts, research, experiments, rubrics, ledgers, reports và 13 tài liệu Phase 02.5 không thuộc phạm vi sửa. Verifier so bytes với Git blobs, không dùng count của phase cũ. Kết quả cuối được ghi trong [verification record](../tests/foundation/test-results/verification.json), check `repository`.

Đối chiếu thực tế đạt: **429 files byte-identical, AGENTS append-only, không baseline change bất ngờ**; 9 tài liệu mới/entrypoints được kiểm local links, không lỗi. Snapshot 83 globals không có thay đổi. [Repository result](../tests/foundation/test-results/repository-verification.json) giữ số đếm tại lượt kiểm; anchor hoặc URL external không thuộc link check này.

Global snapshot đầu phase có 83 file instruction/config/role/skill được chọn. Đối chiếu cuối chỉ xác nhận phạm vi đó; không đại diện mọi file trên máy hoặc runtime databases. Không có thao tác sửa global AGENTS, TOMLs, skills, model settings, MCP hay credentials. CLI có thể tạo trạng thái vận hành nội bộ; đó không phải evidence rằng toàn bộ global filesystem bất biến.

Môi trường quan sát: Python 3.9.13; Codex CLI 0.167.0; repository `main`. Native spawn không được công bố trong tool discovery tại lúc thực thi, nên không giả capability có sẵn. Hai generic fresh-context tasks chạy qua CLI ephemeral/read-only; không tạo sidebar chats. Outer startup trong sandbox cha bị chặn, đã dùng escalation được cho phép; inner agent sandbox giữ read-only. CLI help có resume nhưng **model-memory resume chưa được kiểm**; foundation resume bên dưới là đọc manifest và bytes.

Reuse: main coordinator; hướng dẫn global `expert-orchestration`, engineering-quality, `test-driven-development`; đọc `skill-creator` cho ranh giới contract. `research_assistant` là routing option, không có actual industry research invocation trong phase. Engineering reviewer nhận instructions của `code_reviewer`, nhưng là generic invocation với override người dùng yêu cầu `gpt-6-astra / ultra / priority`; không đổi TOML. Requested settings không chứng minh serving model; hai records giữ `serving_model_verified=false`.

## Architecture, intake và identity

Markdown cho quyết định/judgment, JSON cho một manifest, Python stdlib cho phần xác định được bằng máy. Chọn JSON để không cần YAML dependency. Task representations nằm trong state và executable walkthrough thay nhiều templates trùng nội dung. Không có wrapper/SKILL.md vì discovery wrapper không giải quyết thêm nhu cầu hiện tại. Cơ chế trust: coordinator đáng tin cậy kiểm nội dung và nhập evidence; utility không chống người có quyền ghi cố tình giả identity/receipt.

**Lab tiếp nhận yêu cầu mới thế nào?** Người dùng nói chủ đề tự nhiên. Coordinator đọc core identity + intake/context, giữ yêu cầu đã có, ghi defaults và decisions-needed trong brief rồi chọn profile theo scope/risk. Ví dụ xưởng may 30 phút bắt đầu ở intake/research planning; địa phương/thời kỳ chưa rõ không ngăn lập câu hỏi nghề, nhưng chưa đủ cho claim luật. `init` tạo `brief.json` và `project-state.json`, không parse tiếng Việt, tìm nguồn hoặc sinh kịch bản. Khi chưa có capability/output thì trả PARTIAL/BLOCKED đúng phạm vi.

[Core identity](../studio/core-identity.md) giữ Immersive Business, Career & Life Journey Storytelling với ambition, vision và experience gap là yêu cầu thiết kế mặc định; không ép plot thành công hoặc mở công ty. Explicit genre override được tôn trọng. Behavioral FND-002 giữ workplace drama 5 phút ngôi ba. Structured CLI hiện hỗ trợ labels `primary`/`workplace-drama` và các flags cơ bản; audience/perspective/reference/constraints khác được coordinator cập nhật brief qua file version mới và `register`, không coi CLI là universal intake parser.

## Role, task và artifact contracts

[Contracts](../studio/contracts.md) quy định A0 giữ canon/state/revision; A1 research ownership; A2 fresh independent critique, full actual frozen script và output review riêng; A3 audit có điều kiện theo claim/rủi ro. Không giao mỗi chương cho writer khác. Không cần thêm custom agent; dùng generic assignment hoặc specialist có sẵn khi có lợi ích thật.

Task chứa purpose/role/actor/project, actual input snapshots, context sections/reasons, permissions, write ownership, expected outputs/acceptance, resource bound, stops/failures/escalation. Output phân biệt COMPLETE/PARTIAL/BLOCKED/FAILED và ghi actual scope, outputs, evidence, gaps, unresolved, next action. COMPLETE chỉ được giữ khi outputs fresh, owner đúng, inputs đúng, acceptance evidence có thật và không còn gaps/unresolved. Máy không biết một synthesis có đủ chiều sâu; coordinator phải đọc. Exit 0 hoặc lời xác nhận đã đọc không hoàn thành task.

Artifact có owner duy nhất, kind ổn định, version/hash/path, dependencies theo impact và history. Version mới dùng path mới; giữ history bytes để đối chiếu. Hash change luôn làm receipt cũ không còn áp đúng bản. Semantic impact do coordinator khai: financial change lan ledger/audit; typo không làm mất source verification. Graph không tự phát hiện dependency thiếu hoặc phân loại thay đổi văn bản.

State schema 1 lưu brief, profile, stage/checkpoint, artifacts/tasks/evidence/findings/assumptions/budget. Readiness/gates suy lại từ files, không lấy nhãn PASS đã cache. `apply` dùng exclusive lock, expected revision, temp+fsync+atomic replace; artifact files và manifest **không chung transaction**. Nếu crash sau tạo version file nhưng trước đăng ký, giữ file để reconcile. Stale lock cần kiểm PID/outcome; không tự xóa. Có thực kiểm concurrent writers và injected replace failure, không thử power loss hoặc filesystem hỏng.

## Gates và human boundary

|Gate|Điều thực thi và phần còn cần judgment|
|---|---|
|G1|Current brief/research, coverage và source-origin fields; flagship 25–35 phút luôn ≥8 xuất xứ, kể cả Lite; central unsupported chặn. Count/field đủ không chứng minh nguồn có giá trị hoặc độc lập.|
|G2|Architecture + promise, scope, genre, industry/world/causality/ending; primary giữ ambition/vision/gap. Chất lượng architecture chưa được auto-score.|
|G3|Actual script FROZEN, exact target/report hashes, FULL scope, reviewer identity khác author lẫn actual draft owner, receipt và strengths/findings/disposition. Không authenticate runtime identity bằng schema.|
|G4|Current final script FROZEN và affected dependency closure fresh; current integrity evidence; không unresolved confirmed Critical/material HOLD. Unrelated STALE option không tự chặn; state/file corruption vẫn chặn.|
|G5|G4 và actual designated-human acceptance có external provenance, exact final hash/version. Không AI consensus, approval phase cũ hoặc fixture thay người thật.|

**Stale review được phát hiện thế nào?** Target version/hash và report version/hash phải khớp bytes hiện hành. Receipt mới supersede receipt cũ: mới stale thì pending, không hồi sinh PASS cũ. Scope recheck có thể nhỏ hơn full review, nhưng phải có record mới cho current target.

**G4 HOLD được xử lý thế nào?** Giữ finding/disposition và chặn readiness; sửa, thu hẹp hoặc bỏ claim thật, recheck affected targets, lưu evidence mới rồi mới xét lại. Disclaimer không đủ. Có thể bàn giao partial với HOLD hiển thị. Không cho điểm tổng hoặc stage cũ vượt qua blocker.

**G5 được bảo vệ thế nào?** Utility chỉ chấp nhận kind human_acceptance, actor thuộc designated_humans, external reference và current final; coordinator chịu kiểm provenance người thật. Không có cryptographic authentication. Walkthrough cố ý kết ở G5 PENDING; việc user đồng ý làm phase không phải acceptance một final script.

## Context, profiles và resume

[Context routing](../studio/intake-and-context.md): L0 identity/objective/MUST/permissions → L1 role → L2 relevant standard sections → L3 current project/input/findings → L4 historical evidence khi có mục đích. Whole-script critique luôn nhận FULL actual script. [S1–S4 contracts](../studio/skill-contracts.md) mới chuẩn bị triggers, preconditions, input/output, modules, failures và deferred oracles. S2 có bảy module boundaries để nạp chọn lọc về sau, không bảy production skills.

**Context routing có giới hạn phạm vi đọc thật không?** Selector và task validation đã chạy; actual smoke không chủ động đọc full corpus. Nhưng scope packet/instruction **không là filesystem read ACL**; runtime vẫn có global/repo instructions và reviewer còn đọc relevant global guidance. Không tuyên bố context savings, hard read isolation hoặc model chỉ thấy packet. Runtime write denial là bằng chứng riêng, không chứng minh read isolation.

Lite/Standard/Deep chọn theo độ phức tạp và rủi ro factual/legal/financial, không chỉ duration. Fixture defaults reserve tổng 600/1.200/1.800 giây, mỗi lượt 180/300/450; không dự báo chi phí/thời gian viết. Research/integrity MUST không giảm ở Lite. Reserve trước dispatch, tối đa một retry/task, không refund/reset sau failure. Utility không terminate process; timeout thật phải nằm ở supervisor/coordinator. CLI `init` dùng defaults này; dự án thật cần chốt resource bounds trong planning, chưa có budget-increase workflow tự động.

**Resume được không?** Có ở local manifest: validate bytes/schema, checkpoint, incomplete/running/stale tasks, affected artifacts, budget và current gate. Running task cần reconcile trước retry; COMPLETE cũ vẫn là history nhưng `stale_tasks` chỉ snapshot đã superseded. Sau final revision ở human_acceptance, prerequisite G4 được mở lại thay vì tiếp tục chờ human trên bản mới chưa kiểm. Không tự khởi động agent, khôi phục model memory hoặc reconnect network. Context compaction chỉ là runtime behavior được mô tả, chưa có experiment tái hiện riêng.

Failure handling: source inaccessible hoặc incomplete synthesis giữ PARTIAL/gaps; network/capacity/timeout do coordinator ghi actual outcome, không retry vô hạn; reviewer unavailable giữ G3 pending; malformed/missing/hash-mismatched files BLOCKED và giữ bytes. Không tự sửa state đoán mò. Generic timeout/capacity responses có contract và synthetic scenarios; chưa fault-inject live provider/network.

## Portable evidence và findings

Review mới lưu normalized permitted findings/strengths/limits cùng execution ID, role, input version/hash/scope. [Original engineering review](../tests/foundation/test-results/independent-review.md) và [execution metadata](../tests/foundation/test-results/review-execution.json) giữ verdict pre-fix; normalization chỉ đổi local absolute links. Raw runtime logs không commit. Temporary storage có thể mất; hash không thay raw content. Sau sửa, verification record phân biệt coordinator test receipts với independent review cũ.

[Findings supplement](phase-03.1-findings-supplement.md) phục hồi F21–F28 từ user restatement, xác nhận mapping F62–F68; không khẳng định đã lấy được original conversation hoặc đóng narrative findings.

|Finding|Disposition cuối phase|Evidence / giới hạn|
|---|---|---|
|F69 Findings Provenance|RECOVERED WITH LIMITS|User restatement có nguồn; original review chưa phục hồi|
|F70 Workflow State Contract|IMPLEMENTED + TESTED, bounded|State/gates/ownership/hash + regressions; semantic/authenticity chưa tự động|
|F71 Skill Loading Granularity|PARTIAL|Selector + actual behavioral scope; modules chưa thành skills, không read ACL|
|F72 Test Oracle Design|IMPLEMENTED + TESTED, foundation only|Requirement matrix + positive/negative tests + independent counterexamples + receipts|
|F73 Research Coverage|PARTIAL|Central gap/count guards có tests; source value/applicability cần S1|
|F74 Resume & Recovery|IMPLEMENTED + TESTED, local manifest|Partial/concurrency/failure/current-gate recovery; không live-process/model recovery|
|F75 Portable Review Evidence|IMPLEMENTED for new evidence|Normalized review/output + identity/hash/disposition; raw không portable toàn bộ|
|F76 Narrative Identity Enforcement|PARTIAL|Brief invariant và behavioral intake; chưa chứng minh full-script voice/journey|

## Tests, walkthrough và review

[Matrix](../tests/foundation/README.md) định nghĩa FND-001–024 trước utility. [Actual results](../tests/foundation/test-results/results.md) map từng ID tới output, oracle, technique và limits. Lần đầu suite không import được module chưa tồn tại: không gọi đó là behavioral RED. Sau đó các counterexamples được tái hiện trên implementation thực, rồi sửa và regression.

- **39 deterministic tests PASS** ở lượt cuối: state/gates, stale hashes, artifact ownership, selective invalidation, malformed state, reservations, interrupted update, two-process writer contention và hậu review regressions. Phần gates dùng controlled semantic fixtures.
- **Một behavioral invocation thật**, 9 tình huống intake/context/recovery được coordinator đánh giá đạt; overall output vẫn PARTIAL vì FND-017 đầu chưa tới target write. Không thay outcome cũ bằng kết quả lượt khác.
- **Một independent engineering review thật**, pre-fix NOT READY với R1–R4 (hai P1, hai P2). Năm regression cases tái hiện bằng temporary files; đã sửa. Ba ca bổ sung của coordinator sửa scope/recovery. Hậu sửa independent re-review NOT RUN.
- **Read-only boundary đã quan sát trực tiếp:** CLI sandbox từ chối `os.open(O_WRONLY)` vào synthetic canon, errno=1, hash trước/sau bằng nhau. Probe không truncate/write bytes; không chứng minh mọi tool hoặc network permissions. Lần heredoc đầu và reviewer-reported denial giữ provenance riêng.
- **Post-review integration walkthrough PASS_CONTRACT_WALKTHROUGH:** dùng apply/filesystem thật nhưng research, short script và review là synthetic fixture. Partial → resume → gates → HOLD → version change/removal/recheck → `human_acceptance`; G1–G4 fixture PASS, G5 PENDING, tổng reservation 400 giây.
- **Global evidence validator:** receipts bind exact scope hashes và command/exit. Kết quả check cùng baseline/global/link verification nằm trong normalized verification record. Validator chỉ kiểm cơ học, không cấp human/production approval.

**Chưa chạy:** substantive S1–S4, full writing pilot, literary critique, domain fact/legal/financial audit, human listening/acceptance, multi-machine persistence/power failure, model-memory resume, live provider fault injection, systematic behavior reliability/context-cost comparison. Không chạy lại EXP-001/002/003 hoặc benchmark cũ.

## Telemetry và hạn chế vận hành

Hai specialist invocations, không tính main coordinator thành một run đo được. Behavioral raw counters: input 124.674, output 11.182; reviewer input 448.709, output 18.905; cached/reasoning fields trong records. Đây là counters runtime nguyên trạng, semantics/billing chưa xác minh, không quy thành cost hoặc context savings. Reviewer wall time supervisor đo 255,55 giây, limit 300; behavioral elapsed không có portable measurement đáng tin nên không báo số. Có initial startup failures và một permission probe lỗi trước target; không giấu chúng bằng terminal exit 0 ở lượt sau.

Hai layers không thay nhau: helper bảo vệ local contract; runtime sandbox bảo vệ một write boundary; coordinator chịu semantic judgment/authenticity/actual supervision. File lock không là distributed lock. Budget không là quota model. Registered history được giữ trong project; mất historical bytes làm check BLOCKED, chưa có archive/migration workflow. Manual raw state edits vẫn có thể gian lận; foundation không là adversarial security service.

## Commit và acceptance

|Commit|Phạm vi|
|---|---|
|087ef22|Scope/contracts/core identity/findings recovery và current entrypoint|
|dd9ced5|State utility/tests, actual behavioral và independent review records|
|b9fd491|Hậu review fixes, current-state recovery, regression tests và runtime permission probe|

Commit closure của report/results được nhận diện bằng `git log 7539488..HEAD`; không nhúng self-hash vào file đang commit. Không push, đổi branch hoặc rewrite history.

Architecture/contracts/state/context có implementation tối thiểu và kiểm phù hợp. Baseline/global protection và new-document links phải được đối chiếu theo record cuối; không chỉ đếm file. Không có confirmed critical foundation defect còn mở trong scope đã kiểm; điều này không chứng minh không còn lỗi hoặc năng lực viết đã validated. Human review của người dùng vẫn đang chờ.

Acceptance trong phạm vi foundation: entrypoint/identity/role boundaries — implemented; task/state/hash/ownership/gates/recovery — tested; context selection — tested ở contract và một behavioral sample, hard read restriction chưa có; protection — byte/hash check đạt; runtime write-open denial — trực tiếp quan sát; independent review — đã có trên pre-fix, chưa lặp trên final; S1–S4 và human acceptance — NOT RUN/PENDING. Global evidence validator trả `status=pass`, `errors=[]` cho bốn checks được map; đây không phải phê duyệt release.

**Cần xử lý gì trước Phase 03.2?** Người dùng review foundation scope/limits. Nếu cho phép triển khai tiếp, ưu tiên S3 independent critique và S4 integrity với actual scripts, portable execution receipts và negative domain oracles; giữ G3/G4/G5 đúng boundary. Không cần tạo custom agents trước khi có nhu cầu cụ thể. Chưa nên tự động cấp substantive PASS, nâng thành production workflow hoặc mở pilot mới. Phase 03.2 chưa được thực hiện.
