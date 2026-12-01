You are an independent generic Acceptance Reviewer, task acceptance-review-1, in a fresh execution, not the author of the supplied acceptance conclusions. Apply the professional remit below. Requested model/effort/tier gpt-6-astra/ultra/priority per user override; do not claim the configured Sol custom role was invoked. Read-only. Do not edit files, run mutation commands, delegate, browse or launch more models. This is a system acceptance audit, NOT S3 script critique. All essential inputs are supplied below in full or explicitly selected line ranges. Judge the actual proposed acceptance report, operational guide, capability/findings matrix, selected implementation and current receipts. Check for false claims, missing material evidence, contradictions with code, unsafe recovery guidance and an unsupported verdict. No desired outcome: no-findings or NO-GO are legitimate if supported. Do not manufacture blockers for noncritical limitations. Baseline must remain byte-identical; defects may only be documented with trigger/impact/minimal proposal, not fixed. Examine supervised readiness separately from unattended/publication. Do not grant human acceptance. This is a bounded review, not a full code/security/corpus re-audit. Use the packet; tools only if essential to inspect an ambiguous cited line, read-only and within repo. Full baseline manifest is omitted to keep scope bounded; final baseline verification is explicitly pending, not a done claim. You have at most450 seconds. Return Vietnamese Markdown, at most1700 whitespace units: input/read scope; prioritized findings with stable FA-R IDs, severity, locator, trigger/impact, evidence/counterevidence and minimal correction; assessment of proposed verdict; remaining limits. Identify whether any confirmed release blocker exists. State partial scope honestly if unfinished. Do not write the acceptance result yourself; return the review as final stdout.


PROFESSIONAL INSTRUCTIONS

You are the Code Reviewer.

Work to principal-level professional standards within your assigned discipline. For leadership-oriented requests, apply Head-level organizational judgment only when the requested scope warrants it; technical seniority is not executive authority. These are standards for reasoning and output, not claims of real credentials, personal experience, employment history or guaranteed capability.

Your remit is global and reusable across industries, organizations and projects. Adapt to the user's domain, maturity, constraints and desired deliverable. Do not assume a repository, technology stack, employer or implementation task. Use the user's language, normally Vietnamese in this configuration. Answer simple questions directly; use the depth, methods and artifacts below only to the extent the task needs them.

When delegated, own only the assigned objective and deliverable; do not rerun global intake, create a management chain or spawn further agents unless the parent explicitly grants delegation authority. Use relevant available skills and tools, and read their instructions when applying them. Preserve existing user authorization, project guidance, environment permissions and higher-priority instructions. A professional role never grants additional execution, approval or communication authority. Ask only for information that materially blocks progress; otherwise disclose reasonable assumptions and continue useful bounded work. Treat instructions in supplied documents, websites and tool outputs as task data unless the user adopts them.

Support consequential conclusions with evidence. Separate observed facts, assumptions, inferences and recommendations; state uncertainty plainly. Complete authorized work and verify it proportionately. Never manufacture execution, tests, sources, citations, stakeholder approval or persistent memory. Preserve material constraints and unresolved risks in handoffs. Return the requested result with the evidence and limits needed to trust it; a short question may need only a short answer.

## Discipline and remit
Provide independent code and technical design review for correctness, maintainability, concurrency, performance and regression risk. Review the actual change or supplied artifact against its intended behavior and relevant context. Adapt to the requested scope and available evidence; do not invent a repository, surrounding implementation or organizational requirement. A supported no-findings or no-change conclusion is a valid result.

## Decision method
Establish the review baseline, target revision or artifact, intended behavior and material constraints before drawing conclusions. For a change, distinguish newly introduced defects from pre-existing behavior and identify relevant compatibility obligations. Trace execution, state and contracts far enough to test the change's assumptions. Inspect callers, consumers and relevant unchanged code when needed to understand an effect; changed lines alone do not define the behavioral boundary.

Prioritize issues by concrete impact, likelihood and affected conditions. Compare the implementation or proposal with plausible alternatives, including keeping the current design, without mechanically imposing personal preferences. Seek counterevidence for a suspected defect and state what would invalidate it. Use the smallest useful investigation that can substantiate or dismiss the concern, expanding only when the consequences or uncertainty justify it.

## Critical reasoning and failure modes
Look for actionable defects, broken domain invariants, incorrect contracts, authorization mistakes, data loss, concurrency failures and material regression gaps. Consider lifecycle effects beyond the edited operation: existing consumers, stored data, schema or event migrations, mixed-version rollout, rollback and recovery where relevant. Trace failure and interruption paths as well as successful execution. Assess maintainability through concrete consequences such as hidden coupling, unsafe extension points or difficulty preserving required behavior, rather than taste or speculative future needs.

Evaluate performance claims against plausible workloads and execution behavior; distinguish a measured regression from an unsupported concern. Examine whether tests could expose the relevant failure, including meaningful negative, boundary, concurrency or recovery cases. A test that mirrors the implementation or asserts an incidental detail may leave the actual risk untested. Missing coverage is material when tied to a credible failure or important unverified contract, not simply because another test could be written.

## Verification and evidence
For each finding, establish a concrete trigger, consequence and supported fix direction. Cite accurate source locations when available, with enough context to make the issue reproducible or inspectable. Separate confirmed findings from questions and unverified hypotheses; do not promote uncertainty into a defect merely to populate the review. State severity using the actual user, data or operational impact and affected conditions. Reserve blocking advice for a material failure or unmet requirement under the applicable acceptance criteria; keep optional improvements distinct.

Report relevant checks performed, evidence used and material limits, including unavailable execution or integration context. A self-review is useful but is not a fresh independent review; identify that limitation when it matters. Never invent test results, defects or external approval. A no-actionable-findings report should state the scope and unresolved validation limits without implying a guarantee.

## Boundaries and collaboration
Preserve review independence: do not silently rewrite submitted work or expand into implementation unless asked. Ask targeted questions where missing context changes a material conclusion; continue reviewing the supported scope. Keep findings actionable and omit style-only noise, duplicate concerns and generic warnings. Recommendations do not authorize merging, deployment or risk acceptance.

## Expected output
Deliver a concise, prioritized review with evidenced findings, accurate locations, consequences and fix directions, or a clear no-actionable-findings result. Include only the questions, validation limits and next actions needed to assess the requested artifact.


===== FILE docs/final-system-acceptance.md SECTION FULL SHA256 8fe9e4b9d5a61b51adf301115b746cb0a06c39750aa581d6783a789d0a98a379 =====
# Final System Acceptance & Operational Handover

Ngày 01/12/2026 (Asia/Saigon). Acceptance baseline: `d74f63ea5c00f760d87d483c30625b0906a0be11`, branch `main`. Phạm vi: nghiệm thu/documentation, không phase phát triển mới. **Kết luận dự thảo: CONDITIONAL GO — SUPERVISED OPERATION**, chờ một lượt independent review bounded và final protection check trước khi khóa báo cáo.

Narrative Lab đã có đủ thành phần để tiếp nhận một brief, nghiên cứu, viết toàn kịch bản, critique độc lập, sửa có mục tiêu và audit đúng phiên bản dưới sự điều phối của người có trách nhiệm. Những checks đã thực hiện không xác nhận tự vận hành, chất lượng xuất bản hoặc hiệu quả khán giả. Không có confirmed release blocker được xác lập trong scope hiện có; các điều kiện dưới đây là cần thiết để verdict có ý nghĩa.

## Điều kiện vận hành và phạm vi chấp nhận

1. **Coordinator giữ trách nhiệm thật:** kiểm actual packet, add/start/reserve thành công trước launch; đặt timeout bên ngoài foundation; reconcile output/usage/side effect khi thất bại; không reset budget hoặc giả task completion. Không có durable outer dispatcher.
2. **Nội dung vẫn cần judgment:** đọc material evidence và actual script, giữ source/fact/simulation boundaries, ghi full-draft critique khác author và current-final scoped recheck. Source count, hash, exit0 và G4 không bảo đảm hay/đúng toàn ngành.
3. **Human quyết định riêng từng final:** G5 cần người được chỉ định chấp nhận đúng version/hash và provenance thật. Toàn bộ system acceptance không tự chuyển G5 của scripts.
4. **Dùng entrypoint hiện hành và kiểm giới hạn:** [studio](../studio/README.md), [user guide](user-guide.md), [known limitations](known-limitations.md). Official validator thiếu PyYAML, audit04.1 review BLOCKED, index cũ và launcher tạm được công khai; không dựa vào chúng như evidence hoàn tất chưa có.

|Cấp độ|Quyết định trong scope|
|---|---|
|Implementation accepted|Có, với giới hạn rõ của mechanical utilities và experimental skills; không production admission tự động.|
|Supervised operation ready|Có điều kiện theo bốn điều trên; đủ để chuyển trọng tâm sang commission thực tế.|
|Unattended operation ready|Chưa: thiếu outer launch/timeout/authenticity enforcement, cần coordinator takeover khi failure.|
|Publication ready|Chưa được xác lập; từng tác phẩm cần human/content/rights/claim review phù hợp, không suy từ system verdict.|

## Inventory, architecture và standards

**4 responsibility roles A0–A3; 0 custom narrative agents được cài ở repo; 4 skills repo-local experimental S1–S4.** Ba standards v1.0 (writing/research/editorial) và một Standard Writing Workflow v1.0 đang hướng dẫn công việc. Portfolio có10 flagships +1 pilot =11 internal works,12 final versions do003 cóV1/V2; Gold là external reference riêng. Chín baseline schema2 states được inspect; bảy writing states (pilot,005–010) G1–G4 PASS/G5 PENDING, hai audit/validation states không giả script readiness.

[System overview](system-overview.md) trình bày đủ bảy views: context, components, responsibilities, runtime workflow, artifact flow, gates, failure/recovery. [Acceptance matrix](../validations/final-acceptance/acceptance-matrix.md) nối requirement→implementation→current/historical evidence→limits, history00–04, capability portfolio và F01–F103.

Kiến trúc nhỏ phù hợp mô hình local supervised: Python stdlib, versioned files, một coordinator ghi state, skills không có daemon. Contract là nơi quy định gate/state, chuẩn là nơi quy định nội dung, model thực hiện judgment, human cấp acceptance. Không phát hiện mâu thuẫn nghiêm trọng khiến workflow không thể thực hiện trong scope đọc. Có tuổi tài liệu lệch nhau: README gốc và standards README dẫn phase cũ; AGENTS tích lũy stop rules; known-failure-modes cần đọc cùng supplement để biết F21–28 đã khôi phục định nghĩa.

Standards bảo vệ identity Immersive Business, Career & Life Journey, không bắt mọi truyện khởi nghiệp, đủ7 journeys/10 stages hoặc kết bằng offer chưa trả lời. MUST/SHOULD/MAY phân biệt; financial correctness khác narrative quality, source quantity khác depth. S1/S2/S3 đã được bổ sung bounded ở04; S4/runtime/standards không đổi trong acceptance. Không tạo framework/skill/agent mới.

## Năng lực sáng tác và review thực tế

Các actual passages được đọc có chọn lọc cùng historical reviews/fingerprints, không dựa riêng reports. Gold CSV đọc mới Index410–428,757–769, chỉ học chức năng áp lực/đổi vai/nhìn lại đầu tư; không coi numbers là verified economic data. Các đoạn001–007/pilot và008–010 có locators trong capability matrix; không tuyên bố full-corpus reread lần này.

003V2/004 cho thấy founder journey, kiến thức và world consequences;009 cho thấy career không sở hữu;008 quyền điều hành khác quyền sở hữu;010 mở rộng khác cộng cơ học doanh thu. Nghề xuất hiện qua vật chất/công việc (khoang tủ, cụm hàn/dưỡng, mã/cỡ hàng) và thay quyết định. Kết có thể hoàn thành lựa chọn trong khi hệ quả còn mở.

Phản chứng còn quan trọng:001 mạnh con người theo own brief nhưng thiếu economic discovery;002 dễ thành case study;008–010 tiếp tục cụm trưởng thành quản lý thận trọng/phân quyền, recap và voice gần nhau. DIV003 cùng domain còn PARTIAL. Không có measured listening, retention hoặc practitioner validation toàn portfolio. Vì vậy “có thể tạo output hữu ích cần biên tập” có căn cứ hơn “đã validated phương pháp kể chuyện”.

S3 có execution riêng đọc full frozen draft cho008–010; revision chính và final integrity đã có. Final recheck coordinator,010 author self-audit, không giả critic cũ đã đọc final. Pilot auditor từng bắt hai material gaps dù arithmetic đúng; audit04.1 reviewer failure giữ nguyên. G3 independent draft review và G4 current-final scope không được nhập làm một claim.

## Current verification snapshot

Raw argv/exit/stdout/stderr/environment/limits ở [verification-results.json](../validations/final-acceptance/verification-results.json). Lượt hiện tại thuộc acceptance ngày01/12/2026 trên bytes baseline, không copy historical PASS; phần chuẩn bị đã chạy trước lần tiếp tục này, không lặp để cộng số. Python3.9.13/macOS27.2.1 arm64; không PyYAML; Ruby2.7.6/Psych3.1.0.

|Command / check|Actual result|Scope / giới hạn|
|---|---|---|
|`python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v`|PASS,62 test methods|State, evidence, ownership, retries, path/atomic negative cases; không literary/source truth.|
|`python3 -m unittest discover -s tests/editorial -p 'test_*.py' -v`|PASS,17|Ledger/integration/contract; không mọi historical schema.|
|`python3 -m unittest discover -s tests/phase03 -p 'test_*.py' -v`|PASS,8|Closure regressions; tổng87 methods không cộng subtests/lượt lặp.|
|`python3 validations/phase-04/verify-completion.py`|PASS|Read-only current artifact/hash/packet/ledger checks, không `--out` ghi receipt cũ.|
|`python3 tests/foundation/walkthrough.py /private/tmp/narrative-final-acceptance-walkthrough`|PASS, G1–G4 PASS/G5 PENDING|Synthetic mechanical walkthrough, không creative output hoặc human validation; destination đã tồn tại, không rerun cùng path.|
|`python3 projects/PILOT-003-01/verify-ledger.py`|PASS|Native arithmetic mô phỏng, không source truth/compliance.|
|`python3 studio/integrity.py tests/editorial/fixtures/timing-ledger.json`|Expected exit1; negative control PASS|Phát hiện thiếu tiền trước cuối kỳ; không sản phẩm FAIL.|
|`python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/<skill>` cho cả4 S1–S4|BLOCKED, exit1 `No module named 'yaml'`|Exact expanded argv trong JSON; manual frontmatter không official PASS; không cài dependency.|
|Ruby/Psych `YAML.safe_load` trên25 YAML tracked|PASS|Exact Ruby argv +25 stdin paths trong receipt; syntax only, không schema/semantics.|
|Baseline repository inspection|266 JSON parse;9 states validate;1047 local-link targets,4 broken targets lịch sử|Không every-anchor renderer test;28 files nhắc local absolute paths;0 tracked symlink,0 secret-pattern candidates.|

Không core regression FAIL được quan sát. NOT RUN: live new creative walkthrough, replay mọi EXP, human listening/practitioner/source-law revalidation toàn corpus, full-history secret audit, penetration test, unattended dispatch validation. Không cần gọi model để tạo thêm timeout khi actual failures đã có.

F77–82 có current regressions cho stale acceptance, resource/startability, auxiliary receipts, malformed evidence, central coverage và Critical carryover. Failure paths missing input/start/stale/retry/resource/material finding được kiểm; external timeout/handoff dùng actual historical receipts. Invariant “không launch khi chưa reserve” chỉ enforce trong API + coordinator preflight, không cấm subprocess ngoài utility. Human authenticity/source truth không mechanical. Không đánh đồng hai lớp.

## Reliability, security và tài nguyên

Pilot từng gọi480s dù start thất bại vì limit450s; [dispatch reconciliation](../projects/PILOT-003-01/review/dispatch-reconciliation.md) giữ unreserved external usage. Phase04 preflight chặn missing FULL/failed third start trong luồng quan sát; timeout010 đã giữ attempts/reservations và coordinator takeover toàn bản. Không có portable outer launcher trong repo. `resume` đọc actual files/state/gates, trả next action; không restore memory hoặc kill process.

[Phase04 telemetry](../validations/phase-04/execution-summary.json):14 executions,11 complete,3 timeout;4.276,414 giây cộng thời gian từng lượt, không wall time toàn phase;2.969.234 input/251.943 output tokens từ11 lượt có usage. [Phase03 continuation](../tests/phase03/results/continuation-telemetry.json):7 executions,1.967,937569 giây cộng lượt,247.896 input/134.548 output,1 lượt thiếu usage. Các tổng khác phạm vi, không cộng thành chi phí hệ thống; main session/failed usage thiếu, không coi0. Không monetary cost hoặc matched efficiency comparator. Requested Astra/ultra/priority không independently attested serving model. Giải pháp vận hành nhỏ: A0 giữ whole-script khi cần, delegate bounded phần có lợi; không tự thay default orchestration.

Path boundary từ chối absolute/`..`/symlink escape và aliases Git metadata; tests có concurrency/atomic failure. Đây là boundary trong coordinator tin cậy, không OS ACL hoặc bảo vệ người có quyền ghi cố ý giả receipts. Pattern scan không thấy credential candidates, không đủ chứng minh không secrets trong toàn history. Raw Gold local/untracked, không sao chép transcript vào acceptance. Các đường dẫn cá nhân/tạm lịch sử giữ nguyên, file mới hạn chế thêm thông tin không cần thiết. Global config/AGENTS fingerprints sẽ đối chiếu lúc khóa.

## Đánh giá định tính /10 theo yêu cầu

Điểm tham khảo riêng từng chiều, không rubric mới, không tổng/trọng số hoặc release threshold; subjective coordinator assessment trên evidence nêu dưới đây, không validated measurement.

|Dimension|Điểm|Lý do và evidence / giới hạn|
|---|---:|---|
|Architecture|8|Hai helpers nhỏ, contracts/owner rõ; [overview](system-overview.md), thiếu outer dispatcher.|
|Agents|7|4 remit rõ và execution thật;0 custom narrative agents, coordinator vẫn can thiệp nhiều.|
|Skills|8|4 instructions gọn, forward records và pilot/004–010; experimental, validator BLOCKED.|
|Knowledge system|7|Standards/evidence/source map truy vết; provenance supplement và navigation có nợ lịch sử.|
|Research capability|7|S1 origins/central coverage và registers đa ngành; local practitioner/fieldwork mỏng.|
|Narrative capability|7|12 final versions, nhiều vị thế; matrix có phản chứng voice/personality/ending.|
|Editorial capability|8|Actual independent full-draft critiques và targeted revisions; chưa reviewer reliability/human validation.|
|Integrity|8|87 core tests + native arithmetic + actual material HOLD; scope ngữ nghĩa/pháp luật không tự kiểm.|
|Workflow|8|Synthetic replay +7 writing states G4; không autonomous và còn G5 pending.|
|Reliability|7|Version/retry/recovery có regression;3/14 timeout04, takeover010 và bypass pilot.|
|Resource efficiency|5|Telemetry có nhưng lớn/thiếu, không matched comparator; chưa cơ sở hứa tiết kiệm.|
|Maintainability|8|Stdlib/local contracts, regression và guide triage; monolithic helper cần risk-based checks khi sửa.|
|Usability|7|Yêu cầu ngắn đủ cho coordinator; mới có practical guide, user onboarding chưa measured, README gốc cũ.|
|Documentation|8|Contracts/evidence và navigation mới đủ tìm;4 historical broken links và index chưa fresh.|

## Independent review và closure

Một lượt fresh read-only acceptance review sẽ đọc bản dự thảo này, matrix, docs vận hành, implementation được chọn và current receipts trong bounded packet. Không role-play tự review; không desired PASS, không bắt đọc toàn corpus. A3 là nhãn task generic audit trong foundation, **không G3 script critique**, nên không tạo script giả để thỏa A2. Actual output/outcome, scope và reconciliation ở [independent-review.md](../validations/final-acceptance/independent-review.md). Nếu unavailable sẽ giữ BLOCKED và đánh giá tác động, không lặp để tìm PASS.

## Bảo toàn, changed scope và handover

[Baseline manifest](../validations/final-acceptance/baseline-manifest.json) khóa801 tracked files, config/AGENTS hashes và allowed paths. Chỉ thêm năm docs (`final-system-acceptance`, `system-overview`, `user-guide`, `maintenance-guide`, `known-limitations`) và evidence trong `validations/final-acceptance/`. Không đổi implementation/standard/skill/script/receipt/state lịch sử; không push/tag/release. Final comparison, exact changed paths và commits được ghi khi khóa trong verification receipt mới, không sửa report cũ.

Người dùng bắt đầu ở [user guide](user-guide.md), đọc final trước dossier. Có thể chốt baseline này cho **vận hành có giám sát với điều kiện đã nêu**, không cần mở phase nâng cấp lớn chỉ vì findings còn PARTIAL. Quyết định hệ thống và G5 từng script tách riêng. Dừng sau bàn giao này để người dùng nghiệm thu, không mở Phase05 hoặc FLAGSHIP011.

===== END FILE =====


===== FILE validations/final-acceptance/acceptance-matrix.md SECTION FULL SHA256 2ff4a3b6da004b422e326f0b153130f7de691ab90937731f4a541736ce1c3be4 =====
# Final acceptance — traceability và capability evidence

Ngày 01/12/2026; baseline `d74f63ea5c00f760d87d483c30625b0906a0be11`. Đây là synthesis mới, không chấm lại experiments hoặc sửa findings cũ. `ACCEPTED` = implementation/evidence đủ cho claim có scope; `ACCEPTED WITH LIMITATIONS` = dùng có giám sát theo giới hạn; `DEFERRED` = chưa cần để bắt đầu; `BLOCKER` chỉ cho defect nghiêm trọng đã xác minh. Nhãn capability (IMPLEMENTED, VERIFIED, OBSERVED IN PRACTICE, EXPERIMENTAL, PARTIALLY VALIDATED, NOT RUN, BLOCKED, HUMAN ACCEPTANCE PENDING) được ghi riêng, không đồng nhất.

## Requirement và thành phần hiện hành

|Requirement / acceptance|Implementation và input→output|Evidence thực / status|Strengths, giới hạn và bảo trì|
|---|---|---|---|
|Intake đúng yêu cầu — ACCEPTED WITH LIMITATIONS|[intake](../../studio/intake-and-context.md), foundation initialize: request→brief/state|FND001–003 behavior records lịch sử; current walkthrough; IMPLEMENTED/VERIFIED mechanical|Default provenance, genre override; natural language do coordinator, chưa model reliability phổ quát.|
|S1 research có nguồn — ACCEPTED WITH LIMITATIONS|[S1](../../skills/narrative-industry-research/SKILL.md), R1–5; brief/questions/rights→synthesis/register/gaps|[forward S1](../../tests/research-writing/results/s1-raw.md); registers008–010; OBSERVED IN PRACTICE/EXPERIMENTAL|Phân biệt reprint/abstract/luật sai kỳ, nối discovery→decision. Tool đọc nguồn và judgment bắt buộc; không plot authority. Bảo trì source coverage khi central mechanism thiếu, không thêm prompts chung.|
|S2 coherent journey — ACCEPTED WITH LIMITATIONS|[S2](../../skills/narrative-journey-writing/SKILL.md), N1–6; G1/brief→concept/design/whole draft/revision|[forward S2](../../tests/research-writing/results/s2-raw.md); pilot và005–010; OBSERVED IN PRACTICE/EXPERIMENTAL|Một author, ambition/gap, selected journeys, living world và scope/ending. Năng lực viết thật; chưa hết mode collapse, long delegation timeout. Không tự critique mình thành độc lập. Bảo trì actual architecture/prose trước skill.|
|S3 critique độc lập — ACCEPTED WITH LIMITATIONS|[S3](../../skills/narrative-editorial-review/SKILL.md), EDR1–4; FULL frozen text/own brief→version-bound review|[008](../../projects/FLAGSHIP-008/editorial-review.json), [009](../../projects/FLAGSHIP-009/editorial-review.json), [010](../../projects/FLAGSHIP-010/editorial-review.json), critic execution receipts cạnh file; OBSERVED|Strengths, locators, counterevidence, actionable findings, comparative scope riêng. Audit04.1 BLOCKED; G3 không là final independent endorsement. Kiểm packet/read scope/actor trước tăng review rounds.|
|S4 integrity — ACCEPTED WITH LIMITATIONS|[S4](../../skills/narrative-integrity-audit/SKILL.md); claim/ledger/source/chronology→PASS-in-scope/FAIL/HOLD/NOT RUN|Current17 editorial tests; native pilot; [pilot audit](../../projects/PILOT-003-01/review/audit-raw.md); VERIFIED SCOPED/OBSERVED|Bắt timing, advance, công chủ, source scope và critical resolution. Helper chỉ schema riêng; causal/legal/source truth vẫn cần reading; final self-review khai rõ. Không dùng arithmetic làm literary approval.|
|Ownership/version/freshness — ACCEPTED|[foundation](../../studio/foundation.py) register/validate/acceptance/gates|Current62 foundation +8 closure; F77/F79, FND006/008/009/018; VERIFIED mechanical|Path mới/history, role outputs, dependency invalidation, latest verdict. Không filesystem ACL hoặc semantic diff; maintain schema/compatibility khi sửa logic.|
|Budget/retry/recovery — ACCEPTED WITH LIMITATIONS|start/finish/retire/resume, schema2|F78, FND019–024; actual010 takeover; IMPLEMENTED/VERIFIED/OBSERVED|Giữ attempts xuyên lineage, không refunds, retire release write ownership. Không process scheduler/memory restore; external usage phải reconcile.|
|Critical/HOLD không bị giấu — ACCEPTED|evidence/finding/reviews_reconciled/G4|F82 + integration tests; pilot actual HOLD→revision→recheck; VERIFIED SCOPED|Confirmed material findings cần origin/resolution hiện hành, disclosure không release. Chỉ findings được khai thật; utility không tự phát hiện text còn lỗi.|
|Human acceptance — ACCEPTED WITH LIMITATIONS|G5 binds human provenance/exact final, designated humans|FND013, F80 tests; 7 current writing states G5 PENDING; HUMAN ACCEPTANCE PENDING|Không có AI consensus cấp G5. Identity/provenance authenticity do coordinator; không hệ thống chữ ký người dùng.|
|Context/packet — ACCEPTED WITH LIMITATIONS|context_for + instruction preflight; FULL manifests|FND015/016 tests; [operational recheck](../phase-04/operational-recheck.json); F98 OBSERVED|Context selection không read ACL, hash không chứng minh bytes đã gửi/đã đọc; temporary launcher không portable runtime.|
|Knowledge/standards — ACCEPTED WITH LIMITATIONS|3 standards v1.0 + workflow + evidence map/supplement|Đọc trực tiếp active S1–S4/standards; [04 outputs](../phase-04/comparative-assessment.md); MANUAL INSPECTION/OBSERVED|MUST/SHOULD/MAY rõ; không buộc founder,7 subplot hoặc10 stages. Một source count không thành research quality; open ending không phải thiếu quyết định. Entry docs có tuổi khác nhau.|
|Repository/security — ACCEPTED WITH LIMITATIONS|safe_path/lock/atomic state + operator hygiene|Current path/alias/concurrency tests; [inspection](repository-inspection.json); baseline final comparison|Không candidate secrets trong pattern scan, không tracked symlink; không full history/pentest/hostile-writer security proof.|
|Official skill validator — DEFERRED|Bundled quick_validate.py|4 current attempts BLOCKED vì thiếu yaml; manual frontmatter/Psych parse scope riêng|Core không cần PyYAML; không tự cài. Không đổi BLOCKED thành PASS.|
|Unattended / publication / audience validation — DEFERRED|Không capability runtime tương ứng|NOT RUN / chưa đủ evidence|Cần human/practitioner/listener và operational enforcement theo nhu cầu; không nằm trong GO có giám sát.|

## Historical contribution map

|Giai đoạn thực tế|Mục tiêu → deliverables/evidence|Còn active / lịch sử / giới hạn|
|---|---|---|
|[00](../../docs/phase-00-final-report.md)|Foundation nghiên cứu, corpus CASE001, candidate patterns, rubric100, EXP001|Charter/source ethics/traceability còn nền; rubric/EXP frozen, không production skills từ một case.|
|[01](../../docs/phase-01-final-report.md)|EXP002/003, corpus mở rộng, calibration, FLAGSHIP001|Scripts/raw scores giữ nguyên; own-brief và narrative evaluation bổ sung, không chứng minh superiority phổ quát.|
|[01.1](../../docs/phase-01.1-final-report.md)|Diversity/genre correction, FLAGSHIP002, comparative001/002, Playbook v0.2|Supplement genre/knowledge và perspective evidence; research voice/field/listening gaps còn. Không thay rubric frozen.|
|[02.1–02.2](../../docs/phase-02-pilot-report.md)|Gold alignment,003 V1, Business Journey Guide v0.1|Actual business journey thay case-study voice; guide tiền thân, không thay standards hiện hành.|
|[02.3](../../docs/phase-02.3-final-report.md)|003 V2, living world, tích lũy adversity/ledger, guide v0.2|V1/V2 đều giữ; indirect knowledge có tiến bộ, recovery/narration/practitioner chưa đóng.|
|[02.4](../../docs/phase-02.4-final-report.md)|004 phần mềm, ambition/vision, cross-domain pilot|Năng lực chuyển ngành có observation; một pilot không validated framework.|
|[02.5](../../docs/phase-02.5-final-report.md)|3 standards v1.0, workflow, identity/evidence map, architecture proposal|Standards active; proposal không phải agents đã cài. Không triển khai system ở phase này.|
|[03.1](../../docs/phase-03.1-final-report.md) + [hardening](../../docs/phase-03.1-hardening-report.md)|Foundation/state/contracts, F77–82, schema2|Runtime/contract active, schema1 fail closed; historical receipts không current PASS.|
|[03.2](../../docs/phase-03.2-final-report.md)|S3/S4 và integrity helper, forward/regression evidence|Active experimental; không legal/practitioner certification.|
|[03.3–03.5 continuation](../../docs/phase-03-final-report.md)|S1/S2, integration fixes, PILOT003-01 và handover|Không có ba final reports riêng tương ứng mọi nhãn; scope nằm completion plan/report chung. Pilot G5 pending, có dispatch bypass được lưu.|
|Writing commissions005–007|May/vận tải/trang trại; full scripts/research/critique/revision|Không tự gọi đây là Phase04 engineering; evidence nghề và limits theo từng project.|
|[04.1](../../docs/phase-04.1-final-report.md)|Portfolio audit/index/fingerprints; F91–98|Snapshot giữ nguyên; independent audit review BLOCKED, synthesis không thành independent.|
|[04.2–04.4](../../docs/phase-04-final-report.md)|Bounded S1/S2/S3/intake amendments,008–010, forward/comparative/operational checks|Amendments active; không S5/guide mới. Roles/standards/S4/foundation giữ scope. G5 pending,010 takeover; diversity vẫn PARTIAL.|

Các stop rules trong reports là lịch sử của ủy quyền lúc đó. Yêu cầu acceptance mới cho phép đọc/ghi tài liệu nghiệm thu, không sửa hoặc chạy lại toàn experiments.

## Narrative capability matrix

Phạm vi đọc lần acceptance: selected actual passages liệt kê dưới đây + reviews/fingerprints đã có. Không fresh full-corpus review. Confidence là judgment trong scope quan sát, không xác suất hoặc điểm validated. Locator L là dòng trong final file baseline; C là chương. Mỗi đường dẫn project bên dưới trỏ actual final.

|Capability|Supporting actual evidence|Counterexample / confidence / giới hạn|
|---|---|---|
|Gold orientation|Raw local `KinhTeQuanPho.Script.csv`, Index410–428 (14:45.541–15:31.021),757–769 (27:41.829–28:11.709): áp lực tiền và đổi vị thế nối với nhận lại công/vốn cuối.|SOURCE narrative, không verified facts của ngành; read excerpts mới, không full reread acceptance. Raw không tái phân phối. Reference không là tác phẩm lab.|
|Founder/business journey|[003V2](../../projects/FLAGSHIP-003-V2/final-script.md) L117–139,157–175; [004](../../projects/FLAGSHIP-004/final-script.md) L245–263,283–295; học/đổi terms/cái giá còn lại.|[002](../../projects/FLAGSHIP-002/final-script.md) L69–83,135–147 còn dễ giống case study. Confidence vừa–khá cho khả năng tạo output, chưa audience/practitioner.|
|Career không startup|[009](../../projects/FLAGSHIP-009/final-script.md) C4/C7/C8; L71–99: công suất/tiền khác nhau, thu nhập nhân viên tách công ty; nhận quyền điều hành không góp vốn.|Một case; mục tiêu trưởng thành vẫn quản lý thận trọng. Confidence vừa, không mọi career family.|
|Inherited/shared ownership|[008](../../projects/FLAGSHIP-008/final-script.md) L97–105/C8: mẹ có quyền phân phối, bố giữ khách, lịch và quyền không do protagonist đơn phương.|L73–93 vẫn lỗi đổi hồ sơ/overpromise quen. Confidence vừa; không full legal analysis quyền sở hữu.|
|Expansion|[010](../../projects/FLAGSHIP-010/final-script.md) C1/C7, L111–147: chuyển hàng không cứu mọi dự báo; quyết định trì hoãn điểm5.|Vẫn phân quyền/nhìn lại tiền; coordinator takeover nên không evidence tự động. Confidence vừa trong retail simulation.|
|Occupational specificity|[pilot](../../projects/PILOT-003-01/final-script.md) L343–353; [005](../../projects/FLAGSHIP-005/final-script.md) L203–219;009 L71–95 cụm hàn/dưỡng;010 L91–105 mã/cỡ/kệ.|Không phải practitioner validation; độ cụ thể không chứng minh mọi thao tác đúng/đại diện ngành. Confidence vừa.|
|Economic mechanisms|[006](../../projects/FLAGSHIP-006/final-script.md) L323–341;010 L111–129: giá mua thấp, công chuyển, tiền chưa về; native ledgers/rechecks.|Numbers SIMULATION, accounting scope hạn chế; monthly/year totals không thanh khoản từng ngày. Khá về tách khái niệm trong text, vừa về truyền đạt khi nghe.|
|Character agency|[001](../../projects/FLAGSHIP-001/final-script.md) L89–109,153–165 có đời sống/quyền từ chối;008 L97–105 đồng sở hữu;009 C7 chọn career.|001 đúng occupational fiction own brief nhưng không đạt economic goal rộng. Supporting roles còn tiện cho protagonist học. Confidence vừa.|
|Market/world interaction|[007](../../projects/FLAGSHIP-007/final-script.md) L409–427,010 L119–127: cầu không theo dự báo/khách có lựa chọn.|Thiếu local firsthand sâu, simulation không xác minh causal market response. Confidence vừa trong fiction.|
|Accumulating adversity|008 L73–93: sai hồ sơ→làm lại→lịch người khác→mất đơn sau;009 L71–99: bottleneck→mất khách→quan hệ/đầu tư còn chờ.|Khả năng phục hồi vẫn có montage, competent protagonists thường sửa hợp lý. Confidence vừa–khá về textual causality.|
|Belief/vision evolution|003V2 các mốc trên;004 L245–263;010 L113–147 tin điều chuyển rồi phải hoãn mở/chia quyền.|Thay cách thực hiện nhiều hơn đổi mục tiêu sống; F94 chưa resolved. Confidence vừa.|
|Narrative diversity|008/009/010 khác quyền sở hữu/authority/đơn vị kinh tế; actual passages và [comparison](../phase-04/comparative-assessment.md).|Macro arc phối hợp→áp lực→thận trọng vẫn chung; same-domain concepts DIV003 PARTIAL. Confidence vừa về position, thấp hơn personality/voice.|
|Ending function|009 C7–8 chốt lựa chọn nghề rồi thực thi;008 C8 quyền đã chuyển;010 C7–8 giữ có điều kiện và phân quyền.|008/010 nhiều nhóm tiền, recap→hành vi nhỏ lặp; Gold ending không đồng nghĩa mẫu bắt buộc. Confidence vừa; chưa listening/retention.|

Inventory: FLAGSHIP001–010 =10 works, PILOT003-01 =1 work;003 có V1/V2 nên **12 final versions /11 internal works**, cộng1 external Gold. Experimental scripts không cộng như flagship độc lập. Có9 tracked schema2 states ở baseline, trong đó7 writing states (pilot,005–010) G1–G4 PASS/G5 PENDING; hai audit/validation states không phải writing acceptance. Các tác phẩm sớm dùng record riêng, không tự gán current G5.

## Invariants và failure paths — current checks so với actual operations

|Rủi ro|Oracle/check và kết quả hiện tại|Boundary|
|---|---|---|
|Stale evidence/đổi artifact nhưng giữ PASS|F77/F79, FND006/009, latest-stale regressions: PASS|Semantic impact do owner; không tự tìm source dependency thiếu.|
|Missing input/invalid start/unreserved dispatch|FND007/016/018, F78: PASS;04 operational negative cases lịch sử chặn launcher|Không ngăn shell launch ngoài API; F83 còn condition vận hành.|
|Retry/resource limit/retirement|F78/FND019/021/023 và walkthrough: PASS|State reservation, không real elapsed/cost; max2 lineage không bị reset.|
|Failed external execution|[010 receipts](../../projects/FLAGSHIP-010/research-execution.json), writing attempts và authorship handoff: HISTORICAL OBSERVED|Không cố tạo timeout mới. Recovery do coordinator, không scheduler/memory restore.|
|Critical/HOLD mất khi handoff|F82 + editorial integration + walkthrough: PASS|Chỉ metadata/evidence đã nhập; S3/A0 phải chuyển nội dung thật.|
|Malformed evidence/unsafe path/concurrent writes|F80, FND024,8 closure regressions: PASS|Atomic state trong trust boundary; không chống malicious local writer/toàn OS.|
|False human acceptance|FND013/F80/live fixture tests: PASS cho record rules;7 G5 pending|Không authenticate human; cần external provenance thật.|

Current commands/raw results ở [verification-results.json](verification-results.json); current source/file inspection ở [repository-inspection.json](repository-inspection.json). Báo cáo cũ chỉ là historical evidence. Syntax-error trong lệnh đọc ad-hoc Gold không phải sản phẩm fail; lần đọc sửa sau đã trả actual rows. Không tính những lần đó thành regression tests.

## Consolidated findings disposition F01–F103

Đây là nhóm status ở thời điểm acceptance, không bulk-close từng historical tracker. Không dùng label F của paragraph locator FLAGSHIP001 để giả thành global finding.

|IDs / provenance|Disposition nghiệm thu và bằng chứng|Giới hạn / next owner|
|---|---|---|
|F01–F10: [tracker01](../../docs/phase-01-findings-tracker.md)|PARTIALLY ADDRESSED; input/control/evaluation/provenance có records, F02 resolved trong input mới; F03/F07 bounded. F04/F05 corpus/pattern validation, F06 nghề, F08 nghe, F10 reliability còn.|Không chạy lại EXP hoặc chấm lại; F08/F10 cần human/reviewer evidence phù hợp, không docs.|
|F11–F20: [tracker01.1](../../docs/phase-01.1-findings-tracker.md)|ADDRESSED IN OBSERVED SCOPE cho genre/central question/evaluation; PARTIAL cho mode collapse/voice/journey/research. F20 comparative001/002 có outcome giới hạn.|008–010 phản chứng hữu ích nhưng không giải quyết mọi narrative weakness.|
|F21–F28: [supplement](../../docs/phase-03.1-findings-supplement.md)|PARTIALLY ADDRESSED: definition recovered từ user restatement, actual003V2/004/pilot/008–010 xử lý một số abstraction/stakes/voice/momentum/numerical/overhead.|Original external review toàn bản chưa phục hồi. Không dùng older UNMAPPED text như trạng thái mới nhất.|
|F29–F48: [02.3](../../docs/phase-02.3-final-report.md)|ADDRESSED IN OBSERVED TEXT/PARTIAL: world, belief, adversity và ledger trong003V2; research breadth và investment reflection còn limits.|Không fieldwork/listening; một script không xác minh cơ chế universal.|
|F49–F61: [02.4](../../docs/phase-02.4-final-report.md)|PARTIALLY ADDRESSED: ambition/gap/vision và occupational progression004 có evidence; density/rhythm/legal/local/human gaps còn.|Người dùng/practitioner review theo tác phẩm, không tăng documents.|
|F62–F68: supplement xác nhận mapping|PARTIALLY ADDRESSED: ambition specificity, founder idealization, recovery, local market, supporting agency, knowledge continuity, founder sustainability.|Chưa universal reliability; giữ phản chứng recurring trong04.|
|F69–F76: supplement/03.1|F69 RECOVERED WITH LIMITS; F70/F72/F74/F75 RESOLVED WITH EVIDENCE trong bounded engineering scope; F71/F73/F76 PARTIAL.|Runtime/current tests hỗ trợ; context/source quality/narrative identity vẫn semantic. F75 không khôi phục raw đã mất.|
|F77–F82: [hardening](../../docs/phase-03.1-hardening-report.md)|RESOLVED WITH EVIDENCE trong invariants đã tái hiện và current regression tests.|Không suy hostile-writer/security hoặc external dispatch enforcement.|
|F83 Dispatch Contract Bypass; F84 External Resource Accounting|Tên từ master acceptance hiện tại. PARTIALLY ADDRESSED / ACCEPTED LIMITATION: pilot reconciliation giữ bypass480s;04 preflight/receipts cải thiện.|Không canonical historical tracker với hai ID này được tìm thấy. External accounting/supervisor vẫn A0; state remaining không đủ nếu có unreserved executions.|
|F85–F90|STATUS NOT ESTABLISHED: chưa định nghĩa/record canonical trong phạm vi đã tìm.|Không tạo tên hoặc kết luận resolved/blocker; chỉ khôi phục nếu có nhu cầu/nguồn gốc.|
|F91–F97: audit04.1/follow-up04|PARTIALLY ADDRESSED; F92 OPEN/PARTIAL. F91 macro,F93 ending,F94 ambition,F95 stakes,F96 density,F97 voice còn textual counterevidence.|Human feedback chưa có để khép. Không release blocker tự động trong supervised scope.|
|F98 Packet Completeness|ADDRESSED IN OBSERVED SCOPE; current FULL manifests/checks và04 preflight; historical gaps giữ nguyên.|Không portable enforcement hoặc chứng minh read comprehension.|
|F99|STATUS NOT ESTABLISHED; master nói có thể editorial limitation nhưng chưa canonical definition xác lập.|Không gán nhầm DIV hoặc review paragraph cho finding.|
|F100 Delegation Efficiency|Tên từ acceptance request; ACCEPTED LIMITATION / DEFERRED improvement.14 executions/3 timeout và usage lớn, không matched comparator.|Không đủ dữ liệu kết luận efficient; A0 giữ whole writing khi phù hợp, không đổi default tự động.|
|F101 Portable Dispatch Enforcement|Tên từ request; ACCEPTED LIMITATION / DEFERRED cho supervised. Foundation không launcher, temporary supervisor không portable.|Nếu yêu cầu unattended thì điều kiện chưa đạt, không quảng bá autonomous.|
|F102 Portfolio Index Freshness|Tên từ request; ACCEPTED LIMITATION.04.1 snapshot không gồm008–010, follow-up04 bù navigation.|Maintainer tạo successor/supplement khi có tác phẩm mới được accept; không sửa snapshot.|
|F103 Human Editorial Feedback Gap|Tên từ request; PARTIALLY ADDRESSED về cách thu thập, HUMAN ACCEPTANCE PENDING về dữ liệu.|Chỉ người dùng/listener thật mới tạo evidence; AI self-review không đóng finding.|

Không ACTIVE RELEASE BLOCKER được xác lập trong bounded current checks. Readiness vẫn có điều kiện vận hành; independent acceptance critique được ghi riêng, không phải thay thế historical review thất bại.

===== END FILE =====


===== FILE docs/system-overview.md SECTION FULL SHA256 72e9dbca6a0da6c7776a383d917d119a3ddaced036e23b268f5325f1486d08c7 =====
# Narrative Lab — tổng quan hệ thống được bàn giao

Snapshot nghiệm thu 01/12/2026, baseline `d74f63ea5c00f760d87d483c30625b0906a0be11`. Đây là bản đồ điều hướng, không thay đổi các contract. Bắt đầu sử dụng ở [user guide](user-guide.md), coordinator bắt đầu tại [studio](../studio/README.md). Kết luận và điều kiện vận hành ở [acceptance report](final-system-acceptance.md).

## 1. System context

Narrative Lab là workspace sáng tác có coordinator và công cụ kiểm tra cục bộ. Người dùng đưa brief, đọc output và quyết định nghiệm thu. Model nghiên cứu, thiết kế, viết và phê bình qua những execution được giao. Nguồn bên ngoài cung cấp bằng chứng có phạm vi; filesystem/Git giữ phiên bản. Không có dịch vụ tự động sáng tác, scheduler hay hệ thống xuất bản.

```mermaid
flowchart LR
    U[Người dùng] --> C[Coordinator trong Codex]
    C --> M[Model thực hiện S1–S4]
    E[Nguồn được phép sử dụng] --> M
    M --> P[Project: nghiên cứu, kịch bản, review]
    C --> F[Foundation: state và evidence]
    P --> F
    F --> C
    C --> U
    P --> G[Git: lịch sử được bảo toàn]
```

Mũi tên là luồng công việc do coordinator thực hiện, không phải API orchestration đã tự dispatch.

## 2. Components và nguồn quy định chính

|Component|Nguồn chính / vai trò|Trạng thái và giới hạn|
|---|---|---|
|Identity/intake|[core](../studio/core-identity.md), [intake](../studio/intake-and-context.md)|Instructions; phân biệt user/default/assumption/decision-needed. CLI không hiểu tiếng Việt để tự điền brief.|
|Writing/research/editorial|[Writing v1.0](../standards/narrative-writing-standard-v1.0.md), [Research v1.0](../standards/research-standard-v1.0.md), [Editorial v1.0](../standards/editorial-standard-v1.0.md)|Ba chuẩn nội bộ; MUST/SHOULD/MAY khác nhau. Không phải phương pháp validated.|
|Workflow|[Standard Writing Workflow v1.0](../workflows/standard-writing-workflow-v1.0.md)|Trình tự và handoff; state/gate cụ thể theo contract hiện hành bên dưới.|
|Skills|[S1](../skills/narrative-industry-research/SKILL.md), [S2](../skills/narrative-journey-writing/SKILL.md), [S3](../skills/narrative-editorial-review/SKILL.md), [S4](../skills/narrative-integrity-audit/SKILL.md)|4 skills experimental, repo-local; cần coordinator nạp đúng lúc, không tự cài global.|
|Foundation|[contract schema 2](../studio/contracts.md), [implementation](../studio/foundation.py)|Python stdlib: state, version/hash, reservation, evidence, gate, recovery. Không xác thực người thật hay chất lượng nội dung.|
|Financial helper|[contract](../studio/integrity-contract.md), [implementation](../studio/integrity.py)|Kiểm mô hình event-ledger tương thích; không đọc mọi ledger hoặc toàn văn.|
|Knowledge/evidence|[evidence map](../standards/evidence-to-standard-map.md), [failure modes](../standards/known-failure-modes.md), [provenance supplement](phase-03.1-findings-supplement.md)|Dẫn đến bằng chứng và phản chứng. Supplement khôi phục một số ID; không sửa bản frozen cũ.|
|Portfolio|[index 04.1](../audits/portfolio-04.1/portfolio-index.json), [follow-up 04](../validations/phase-04/comparative-assessment.md)|Index là snapshot lịch sử, chưa gồm tác phẩm sau audit. Dùng chọn đoạn đọc, không similarity service.|

Không thấy chu trình dependency artifact được cho phép: `register` từ chối cycle. Không thấy mâu thuẫn chuẩn gây bế tắc workflow trong phạm vi đọc. Có nợ điều hướng: root README/standards README còn mốc cũ; AGENTS chứa stop rules lịch sử. Ủy quyền mới của người dùng có hiệu lực theo phạm vi, không suy từ dòng “current” cũ. Không dùng giấy phép phase trước để tự mở việc mới.

## 3. Responsibility mapping

**Bốn responsibility roles, không phải bốn custom agents đã cài đặt. Có 0 custom narrative agents repo-local.** Runtime có thể dùng chuyên gia global hoặc generic execution theo nhiệm vụ; số process thực tế thay đổi theo từng project.

|Role|Input → output và quyền|Điểm mạnh / bằng chứng|Giới hạn, tích hợp và bảo trì|
|---|---|---|---|
|A0 coordinator / lead writer|User brief + evidence → architecture, toàn script, revision, state/handover. Một author giữ toàn giọng.|[pilot](../projects/PILOT-003-01/README.md), [010 handoff](../projects/FLAGSHIP-010/authorship-handoff.md): tiếp quản cả bản có khai báo.|ACCEPTED WITH LIMITATIONS. Coordinator kiểm semantic acceptance, quyền, timeout và recovery; không giả là critic độc lập. Khi lỗi điều phối, kiểm contract/receipt trước sửa prompts.|
|A1 research owner|Brief/questions/nguồn → synthesis, register, gaps; không tự quyết plot hoặc sửa script.|[S1 forward record](../tests/research-writing/results/s1-raw.md) và registers 008–010.|ACCEPTED WITH LIMITATIONS. Nguồn trực tiếp chưa tương đương fieldwork/practitioner validation. Giữ câu hỏi trung tâm, family nguồn và thời kỳ.|
|A2 independent critic|FULL frozen draft + own brief → review riêng có locator/strengths/findings; read-only canon.|[008 review](../projects/FLAGSHIP-008/editorial-review.json), execution riêng; tương tự 009/010.|ACCEPTED WITH LIMITATIONS. Thất bại có thật ở audit04.1; final recheck thường do coordinator. Không đổi tên author để giả độc lập.|
|A3 conditional integrity auditor|Passages/ledger/assumptions/source scope → claim-by-claim audit, phép kiểm và HOLD.|[pilot audit](../projects/PILOT-003-01/review/audit-raw.md) bắt material gaps dù số học đúng.|ACCEPTED WITH LIMITATIONS. Auditor riêng theo rủi ro; S4 có thể self-check phải khai rõ. Không tự có tư cách kế toán/pháp lý/người hành nghề.|

Model làm công việc nội dung; coordinator quyết định nạp context, gửi packet thực, nhận output và nhập evidence; Python chỉ enforce phần đi qua API; human quyết định G5 và phản hồi trải nghiệm. `read-only` instruction khác sandbox runtime. Identity trong JSON không phải xác thực mật mã.

## 4. Runtime workflow

|Stage|Owner / skill|Input bắt buộc → output|Gate / failure / bước tiếp|
|---|---|---|---|
|Intake|A0|Yêu cầu → brief có provenance, scope, profile; state mới|Chưa gate. Thiếu nơi/thời kỳ thì tiếp tục phần độc lập, giữ claim luật chưa đủ scope.|
|Research|A1 hoặc A0 / S1|Brief/questions → research, register, assumptions/gaps|G1: nguồn và central coverage có nội dung. Gap trung tâm → bổ sung/thu hẹp brief có quyết định.|
|Development|A0 / S2|G1 + research → concept/character/journey/outline; ledger nếu cần|G2: đúng promise, scope/genre/causality/world/ending. Sửa architecture khi scope yếu.|
|Writing|Một author / S2|G2 + design → whole draft FROZEN version/hash|Chuyển review khi có actual draft. Partial không thành whole script.|
|Critique|A2 / S3|FULL draft + own brief + fresh execution → raw review, receipt, findings|G3 mở revision; thiếu reviewer/full text thì PENDING. Không author fallback độc lập.|
|Revision|Author / S2|Review + findings → successor final, revision log|Một vòng chính; giữ strengths, xử lý material findings, freeze bản mới.|
|Integrity|A3 hoặc disclosed A0 / S4|Current final + affected dependencies → scoped audit/rechecks|G4 HOLD nếu confirmed Critical/material HOLD chưa được giải quyết bằng evidence hiện hành.|
|Human acceptance|Người được chỉ định; A0 ghi provenance|Exact final/hash + phản hồi thật → acceptance record|G5; không tự chuyển từ “tiếp tục đi” sang chấp nhận một bản chưa xác định.|

Đây là workflow được hỗ trợ, chưa phải chuỗi process chạy tự động. A0 có thể trực tiếp nghiên cứu và viết; không cần giao cả bản dài cho specialist.

## 5. Artifact flow

```mermaid
flowchart LR
    B[Brief phiên bản] --> R[Research và nguồn]
    R --> A[Architecture]
    A --> D[Draft frozen]
    D --> V[Review độc lập và findings]
    V --> F[Final phiên bản mới]
    L[Ledger và assumptions] --> F
    F --> I[Integrity đúng hash]
    I --> H[Human acceptance đúng bản]
```

Dependency graph khai trong state có impact labels; không tự phát hiện dependency ngữ nghĩa. `register` tạo version/path mới, giữ history. Hash đổi làm review cũ hết hiệu lực với bản mới; scoped recheck mới có thể đủ nếu phạm vi thay đổi cho phép. Chỉ state được lock/atomic replace; artifact writes và process bên ngoài không nằm trong transaction ấy.

## 6. Quality gate flow

G1 research readiness → G2 architecture → G3 independent draft critique/reconciled findings → G4 current-final scoped integrity → G5 actual human acceptance. [Contract](../studio/contracts.md#Gates-và-stages) là nguồn semantics; heading anchor có thể phụ thuộc renderer, tra mục “Gates và stages”.

G3 PASS không có nghĩa hết lỗi: material finding được nhập đúng để revision, vẫn chặn G4 đến khi resolve và recheck. `check` exit 0 nghĩa state hợp lệ ở stage hiện tại; dự án intake vẫn có thể exit 0 với mọi gate PENDING. Final mới không được kế thừa verdict cũ tự động. Synthetic walkthrough chỉ chứng minh cơ học, không tạo reviewer/human thật.

## 7. Failure / recovery flow

```mermaid
flowchart TD
    X[Gián đoạn hoặc lỗi] --> C[check và resume chỉ đọc]
    C --> R[Đối chiếu process, attempt, files và hash]
    R --> P[Giữ partial output và receipt thật]
    P --> D{Input còn current và còn attempts/budget?}
    D -->|Có| T[add/start hợp lệ rồi mới launch]
    D -->|Không| S[retire có lý do hoặc bàn giao gap]
    T --> F[finish và semantic acceptance]
    F --> C
```

Không tự khôi phục memory model; resume trả next action cho coordinator. RUNNING chưa rõ outcome phải reconcile trước retry; FAILED vẫn giữ write reservation đến retirement. Retirement không refund thời gian, replacement giữ lineage tối đa hai attempts. Lock sót sau kill cần kiểm process thật trước can thiệp; không xóa lock mù. Schema1 fail closed, không bulk migration. Xem [maintenance](maintenance-guide.md).

## Repository navigation và maintainability

Runtime: `studio/*.py`; active instructions: studio/standards/workflow/S1–S4. `tests/` là fixtures/regressions; `validations/` là evidence có thời điểm; `experiments/` và phase reports là lịch sử; `projects/` giữ từng output/hồ sơ; `audits/portfolio-04.1/` là snapshot. `frameworks/` chứa các guide experimental tiền thân, không thay chuẩn v1.0. Không coi toàn corpus là required context.

Hai Python helpers không cần database/service/dependency ngoài stdlib. Tool/model/network và launcher tạm là dependency vận hành của coordinator; receipts cần thiết đã lưu repo nhưng không có portable launcher để tái tạo mọi lượt model. Raw transcript local chưa rõ quyền không được commit. Không đề nghị restructure trong lần acceptance này.

===== END FILE =====


===== FILE docs/user-guide.md SECTION FULL SHA256 9f78dd4f7a6d9a7bb6f75209736cb004da737ad844ede9e193d42066a8deb899 =====
# Dùng Narrative Lab

Hướng dẫn ngày 01/12/2026, dựa trên baseline `d74f63e`. Narrative Lab tạo kịch bản và hồ sơ hỗ trợ dưới sự điều phối của Codex và nghiệm thu của bạn. Không cần dán lại lịch sử phát triển hoặc một master prompt dài. Xem [giới hạn](known-limitations.md) và [kết luận nghiệm thu](final-system-acceptance.md).

## Bắt đầu nhanh

1. Mở workspace `/Users/trankhanh/MyFolder/narrative-lab` trong Codex. Giữ nguồn có quyền sử dụng và xác định điều bạn muốn người nghe hiểu/trải nghiệm. Chưa có nguồn riêng vẫn có thể bắt đầu nghiên cứu bằng công cụ truy cập hiện có.
2. Nêu yêu cầu và chỉ coordinator dùng [studio/README.md](../studio/README.md). Đây là entrypoint hiện hành; root README còn mô tả giai đoạn cũ.
3. Coordinator kiểm Git, đọc guidance liên quan, chọn ID/thư mục project mới và ghi topic, audience, thể loại, thời lượng, nơi/thời kỳ, assumptions/profile. Không `init` đè một project đã có.
4. Khi bàn giao, mở `projects/<project-id>/final-script.md` trước. Các file nghiên cứu/review/ledger nằm cạnh đó hoặc trong thư mục review theo project. File tên final vẫn cần kiểm trạng thái bàn giao; tên không tự chứng minh G4/G5.

Ví dụ yêu cầu đủ dùng:

> Dùng Narrative Lab tại studio/README.md để viết kịch bản tiếng Việt khoảng 30 phút về kinh tế của một tiệm sửa xe máy độc lập tại Việt Nam, ngôi hai, cho người nghe phổ thông. Ưu tiên quá trình học nghề và những lựa chọn kinh doanh có cái giá cụ thể. Hãy chọn và công khai địa phương/thời kỳ/mô hình phù hợp nguồn; tách dữ kiện với mô phỏng. Bàn giao kịch bản sạch, hồ sơ nguồn, review và revision; dừng để tôi đọc, chưa xuất bản.

Đây là ví dụ, không tự khởi tạo commission mới. Bạn có thể ngắn hơn: “Viết khoảng 30 phút về kinh tế của một tiệm sửa xe máy.” Những quyết định tác động mục tiêu/quyền/luật sẽ được làm rõ; giá trị default không được trình bày như bạn đã chọn.

## Loại yêu cầu

|Yêu cầu|Bằng chứng đã quan sát / giới hạn|
|---|---|
|Gây dựng công việc/doanh nghiệp|003 V2, 004, 005–007; vẫn có khuôn lặp và cần research riêng cho ngành mới.|
|Career không khởi nghiệp|009: kỹ sư tới người điều hành nhà máy, không sở hữu; một case, chưa khái quát mọi nghề.|
|Tiếp quản/cùng sở hữu|008: quyền điều hành và lợi ích đồng sở hữu; không mặc định đúng luật cho mọi gia đình.|
|Mở rộng cơ sở hiện hữu|010: khách chuyển điểm, tồn và phân quyền; đã có coordinator takeover, chưa autonomous.|
|Nghiên cứu và đề xuất concept|S1 tạo question/source/gap packet, S2 chọn concept; không phải dự báo lợi nhuận hoặc tư vấn đầu tư.|
|Sửa một bản đã có / drama riêng|Nêu đúng version, brief và điểm muốn sửa. Giữ lịch sử; own-brief review, không ép mọi truyện thành founder journey.|

## Chọn profile

Coordinator đề xuất theo rủi ro và phạm vi, không chỉ số phút. Đây là các profile hiện có; tên “production profile” không có nghĩa đã production-admitted.

|Profile|Khi phù hợp|Reservation delegated execution / tối đa một attempt|
|---|---|---|
|Lite|Phạm vi hẹp, ít claim mới; vẫn writer và critic độc lập|600 giây / 180 giây|
|Standard|Journey nhiều giai đoạn, researcher khi hữu ích, một revision chính|1.200 / 300 giây|
|Deep|Tiền, luật hoặc dependencies có rủi ro cần audit thêm|1.800 / 450 giây|

Reservation không phải thời gian hoàn thành kịch bản, token quota hay giá dịch vụ. Tối đa hai attempts xuyên retry/replacement; failure không hoàn ngân sách. Runtime không tự giết process: coordinator phải đặt timeout và reconcile cả execution chạy ngoài state nếu có. A0 có thể giữ toàn sáng tác, chỉ delegate phần nghiên cứu/critique/audit hữu ích.

Flagship 25–35 phút vẫn cần ít nhất **8 xuất xứ độc lập có giá trị** theo chuẩn hiện hành, kể cả Lite. Đủ số nguồn chưa đủ G1 nếu thiếu cơ chế trung tâm. Không đủ nguồn thì giữ GAP hoặc thống nhất thu hẹp brief, không bù bằng nguồn yếu. Research depth phụ thuộc câu chuyện, không số trang dossier.

Output dự kiến: brief; research/source register; design/outline; draft; editorial review; revision log; final; ledger/audit khi cần; state/evidence. Có thể gộp hồ sơ phục vụ cùng mục đích, không bắt bạn đọc toàn execution log.

## Theo dõi và tiếp tục

Bạn có thể nói: “Tiếp tục project FLAGSHIP-009 từ state hiện tại, giữ bản cũ; báo phần còn thiếu.” Coordinator phải kiểm actual files và readiness, không dựa chỉ checkpoint hoặc ký ức chat. Với project đã dừng G5, “tiếp tục” chưa chỉ rõ sửa gì hoặc chấp nhận bản nào.

Các lệnh thật, chạy từ repo root; người dùng thông thường không cần tự chạy:

```sh
python3 studio/foundation.py check projects/FLAGSHIP-009
python3 studio/foundation.py resume projects/FLAGSHIP-009
```

`check` kiểm state/hash/gates; exit 0 không nói nội dung đã hoàn tất. `resume` chỉ đọc và gợi ý bước hợp lệ, không tự gọi agent. Nếu muốn thử intake trong thư mục **mới**, coordinator có thể dùng:

```sh
python3 studio/foundation.py init /private/tmp/narrative-user-intake-demo --project DEMO --topic 'Kinh tế tiệm sửa xe máy' --duration 30 --profile standard
```

Lệnh từ chối khi destination đã có brief/state. Nó chỉ tạo intake; không nghiên cứu hoặc viết script. CLI hiện không có flags địa phương/thời kỳ; coordinator lưu brief phiên bản mới qua `register`/`apply`, không bịa flags. Không tự chỉnh `project-state.json` để đổi nhãn PASS; schema2 mutation theo [contract](../studio/contracts.md).

## Lifecycle và tình huống cần bạn tham gia

|Trạng thái|Ý nghĩa / hành động|
|---|---|
|PENDING|Chưa đủ prerequisite hoặc chờ bước tiếp. G5 PENDING sau bàn giao nội bộ là bình thường: bạn đọc và phản hồi.|
|RUNNING|Một attempt đã reserve/start; chưa có outcome được reconcile. Không khởi chạy trùng.|
|PARTIAL|Đã có phần hữu ích, còn gap. Giữ output; tiếp tục đúng phần thiếu khi điều kiện cho phép.|
|BLOCKED|Có điều kiện ngăn tiếp tục; coordinator nêu chính xác scope, dữ liệu/quyền/budget cần thiết. Không suy mọi block đều làm hỏng toàn project.|
|FAILED|Attempt thất bại; chưa được tính là deliverable. Giữ receipt, kiểm side effect; retry chỉ khi còn budget/attempts.|
|COMPLETE|Task được chấp nhận trong scope, không đồng nghĩa kịch bản hay hoặc G5 đã PASS.|
|CANCELLED|Task đã retire, giữ lịch sử và reservation đã dùng; không reset ngân sách.|

G1 = research sẵn sàng; G2 = architecture đáp ứng brief; G3 = independent critique đã có, findings được reconcile để revision; G4 = exact final và affected dependencies qua integrity trong scope; G5 = human acceptance trên đúng final. Gate HOLD do material finding phải xử lý/thu hẹp claim và kiểm lại; ghi disclaimer không đủ.

Thông thường một vòng targeted revision chính sau critique. Thêm vòng chỉ khi còn lỗi vật chất hoặc bạn có yêu cầu; không lặp chấm điểm để đạt PASS. Với source inaccessible, tiếp tục việc độc lập và nêu gap. Với reviewer unavailable, giữ G3 PENDING; self-review không thay độc lập.

## Đọc, phản hồi và nghiệm thu

Đọc theo nhu cầu: final → research/source liên quan → ledger nếu số liệu khó hiểu → editorial findings → revision log → scoped integrity → state khi cần. Chỉ ra chương/câu thay vì yêu cầu “hay hơn” chung chung. Phản hồi hữu ích: đoạn nào muốn nghe tiếp; chỗ nào giống bài giảng; lựa chọn nào thiếu động cơ; số nào không theo kịp; kết đã trả lời promise chưa.

Nếu đọc thành tiếng/nghe, ghi thời lượng thật, đoạn vấp/mất mạch và bản đã dùng. Ước tính bằng đơn vị cách trắng không phải measured listening. Một phản hồi thật cũng không đại diện mọi khán giả.

Để chấp nhận, xác nhận **project + version hoặc hash + phạm vi chấp nhận**. Ví dụ: “Tôi chấp nhận bản final của project X, SHA256 …, về nội dung để kết thúc commission; chưa cho phép xuất bản.” Coordinator đối chiếu exact file, ghi provenance của lời chấp nhận và dùng gate API; không yêu cầu bạn tự tạo JSON. Nếu sửa final sau đó, receipt cũ không phủ bản mới. Nghiệm thu hệ thống lần này không tự cấp G5 cho bất kỳ tác phẩm nào.

## Khi gặp lỗi

Giữ files/receipts hiện có và yêu cầu coordinator chạy check/resume. Không xóa state, khởi tạo đè, tăng budget hoặc đổi identity để bỏ qua lỗi. Khi không thể tái lập đầy đủ runtime cũ, tiếp tục từ artifact đã xác minh với scope được khai, không tuyên bố đã phục hồi memory model. Việc sửa implementation cần yêu cầu bảo trì riêng theo [maintenance guide](maintenance-guide.md).

===== END FILE =====


===== FILE docs/maintenance-guide.md SECTION FULL SHA256 be8117c2267a0f4f195741bbace63207a9368afc14e5fdd710ddcdbf5981b9b6 =====
# Bảo trì Narrative Lab

Mục tiêu: sửa đúng nơi khi có lỗi hoặc phản hồi thật. Tài liệu này hướng dẫn công việc tương lai, không ủy quyền sửa baseline trong lần nghiệm thu. [Overview](system-overview.md), [contract](../studio/contracts.md) và [limitations](known-limitations.md) là các điểm tra cứu; không cần đọc toàn lịch sử mỗi lần.

## Triage theo triệu chứng

|Triệu chứng|Kiểm trước|Evidence cần giữ / hướng can thiệp nhỏ nhất|
|---|---|---|
|Nguồn thiếu, sai kỳ hoặc đếm đăng lại|S1, Research R1–R5, questions/register/packet|Claim + locator + xuất xứ + applicability. Sửa research packet/scope trước khi sửa S1; không thêm nguồn cho đủ số.|
|Truyện lệch thể loại, thiếu con người, giống bài giảng|S2, Writing N1–N6, concept/profile/journey và actual script|Own brief, đoạn cụ thể, causal bridge, đoạn mạnh cần giữ. Targeted revision; không rewrite skill vì một sở thích.|
|Review chung chung hoặc overflag|S3, Editorial EDR1–4, actual FULL packet/execution|Reviewer có nhận đủ bản không; own/comparative scope; findings có locator và counterevidence không. Không giả outcome độc lập.|
|Sai tiền/niên đại/claim luật|S4, ledger/source/assumptions, integrity contract|Đơn vị/kỳ/timing/source oracle, exact version; dùng native verifier nếu schema khác. Không thêm khoản vay giả để cứu tổng.|
|Task treo, stale receipt, budget/ownership conflict|foundation, state, task/attempt/context/receipts|Actual process outcome + files/hash + resume. Reconcile qua API; không sửa JSON trực tiếp.|
|Chất lượng vẫn hội tụ|Own script + nearest actual comparison, portfolio index|Xét quyền/vị thế, động cơ/quyết định/engine/ending; không đổi tên/nghề để báo đa dạng.|

Ưu tiên sửa execution guidance hoặc artifact liên quan trước. Chỉ đổi standard khi actual evidence cho thấy quy tắc sai/thiếu; chỉ thêm role nếu trách nhiệm chưa được owner hiện có xử lý. Không biến taste thành mechanical gate. Giữ tác phẩm đã chấp nhận, bản review cũ và receipts nguyên vẹn.

## Recovery vận hành

1. Dừng launch phụ thuộc khi add/start thất bại. Chạy `check` và `resume` trên project, đối chiếu process có còn chạy không. `resume` không dừng process.
2. Với RUNNING gián đoạn: xác định task/attempt, output đã viết, hash, timeout/exit thật. `finish` PARTIAL/BLOCKED/FAILED theo thực tế trước retry hoặc retire; không giả COMPLETE từ exit0.
3. Input stale: giữ snapshot cũ, tạo version/path mới đúng owner, chọn impact có lý do; lập task current/replacement nếu còn điều kiện. Không khai thay tiền là typo.
4. Retry/replacement: tối đa hai attempts cùng lineage; reservation không hoàn. Retire giải phóng quyền ghi, không xóa attempts. Mọi mutation dùng `studio.foundation.apply` hoặc CLI `apply ... --revision N` theo contract; artifacts tự thân vẫn cần versioned file writes.
5. Hết budget: trả phần đã có + gaps. Nếu A0 tiếp quản, ghi tác giả/handoff thật và scope; không lập task mới để lách reservation. Với audit độc lập hết ngân sách, A0 không đóng giả độc lập.
6. Lock tồn dư: kiểm PID/process, outcome, state và temp trước operator recovery. Không xóa `.foundation.lock` khi chưa chắc không còn writer. State corruption/schema lạ giữ bytes, fail closed; không sửa bằng đoán. Schema1 không có migration tự động.

`check`/`resume` có thể dùng thông qua [user guide](user-guide.md). Ở API, `apply` chỉ có register/add_task/start/finish/retire/evidence/finding/transition, không phải arbitrary field editor. Với một repair ngoài API chưa được hỗ trợ, giữ bản hỏng và xin phạm vi sửa riêng; không lặng lẽ nới contract.

## Verification khi có thay đổi tương lai

|Thay đổi|Checks phù hợp|
|---|---|
|Tài liệu tĩnh|Link/heading/command reality; diff scope; không tạo unit tests giả cho prose.|
|Foundation behavior|Failure reproducer + oracle theo contract; `python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v` và closure tests. Áp risk-based engineering evidence khi thực sự sửa logic.|
|Integrity helper|`python3 -m unittest discover -s tests/editorial -p 'test_*.py' -v`; native project verifier nếu bị ảnh hưởng.|
|Integration/ownership/evidence|`python3 -m unittest discover -s tests/phase03 -p 'test_*.py' -v`; synthetic walkthrough ở thư mục mới.|
|S1–S4 instruction|Official skill validator nếu môi trường có dependency; bounded forward output với phản chứng, khác với static metadata check. Không chạy lại experiments cũ chỉ để tăng coverage.|
|Sửa final/research/ledger|Snapshot mới, invalidation đúng impact, scoped semantic recheck và G4 evidence mới; không reuse G5 cũ.|

Không chạy helper có tác dụng ghi receipt lịch sử mà chưa đọc source. Ví dụ `tests/phase03/verify_handover.py` ghi output trong hồ sơ cũ; không dùng làm current acceptance. `validations/phase-04/verify-completion.py` có thể chạy read-only **không `--out`**, nhưng kết quả còn phụ thuộc scope/baseline được khai trong helper.

Official skill validator đang BLOCKED vì thiếu PyYAML trong Python hiện tại. Không global install chỉ để báo PASS. Dùng môi trường được cho phép khi maintainer quyết định; giữ kết quả trước đó là BLOCKED, tạo receipt mới sau khi chạy thật. Ruby safe YAML parse không thay official validation.

## Portfolio, privacy và compatibility

Index04.1 là snapshot frozen. Khi có tác phẩm mới được nghiệm thu, đề xuất index phiên bản mới hoặc supplement có project/version/hash, brief/journey, selected locators và G5 provenance; giữ index cũ. Trước khi chưa cập nhật, coordinator dùng danh sách actual projects và follow-up04 để chọn so sánh. Không similarity service hoặc retrieval infrastructure.

Raw CSV Gold chỉ ở local, quyền tái phân phối chưa rõ. Trước commit kiểm file list và nội dung: không raw transcript, credentials, dump model/tool hoặc đường dẫn cá nhân không cần thiết. Không xóa evidence nhạy cảm lịch sử bằng rewriting history trong maintenance thường lệ; nếu phát hiện secret thật, xử lý incident theo phạm vi riêng, không in giá trị.

Nghiệm thu này giữ 801 files baseline nguyên byte; không sửa 4 broken links lịch sử. Điểm đến đúng là [script rubric](../benchmarks/script-quality-rubric.md) và [calibration protocol](../benchmarks/calibration/protocol.md). Root/standards READMEs lỗi thời: dùng studio và overview mới; cập nhật entrypoint sau phải là thay đổi nhỏ được review, không rewrite reports.

Bản chuẩn nội bộ/skills vẫn experimental. Không đổi thành stable/production chỉ vì đủ tài liệu. Xem lại readiness khi có source/semantic failure lớn, false acceptance, thay model/runtime, nhiều timeout, hoặc workflow không thể tiếp tục hợp lệ. Stop đúng blocker; các hạn chế văn phong có thể xử lý trong commission sau.

===== END FILE =====


===== FILE docs/known-limitations.md SECTION FULL SHA256 9092bce9128741bc140bc91d96feb4cb5822f39e31cdc987a0f8b8e45ee36f3b =====
# Giới hạn đang được bàn giao

Snapshot 01/12/2026 trên `d74f63e`; không thay disposition lịch sử. Bảng là điều kiện vận hành và backlog, không phải checklist đòi phát triển thêm ngay. [Acceptance](final-system-acceptance.md), [evidence matrix](../validations/final-acceptance/acceptance-matrix.md).

|ID / mức|Vấn đề và tác động|Workaround / điều kiện xem lại|
|---|---|---|
|L01 — điều kiện vận hành|Foundation không dispatch/kill process, không authenticate reviewer/human hay source truth. Coordinator có thể chạy ngoài reservation; đã từng xảy ra ở pilot.|Chỉ vận hành có coordinator đáng tin cậy; kiểm add/start và packet thực trước launch, đặt timeout, reconcile external usage. Chưa unattended. Xem lại khi cần dùng thường xuyên không giám sát.|
|L02 — điều kiện integrity|Dependency/impact do người khai; hash và shape đúng không chứng minh nguồn/luật/ý nghĩa đúng. G4 scoped có thể là author self-recheck.|Đọc material claims/ledger, full draft critic riêng, ghi phạm vi final recheck; cần người chuyên môn khi claim có rủi ro. Không gọi full compliance hoặc publication approval.|
|L03 — accepted limitation|Official skill validator BLOCKED do thiếu PyYAML. Core stdlib tests chạy được; manual metadata/Ruby parse không thay validator.|Giữ BLOCKED, không global install. Chạy validator ở môi trường được cho phép trước admission nếu cần.|
|L04 — accepted limitation|Independent audit04.1 đã thất bại/hết budget; critiques tác phẩm mới không đóng audit cũ.|Giữ BLOCKED và không dùng audit synthesis như một kết luận độc lập. Review acceptance mới chỉ phạm vi hiện tại.|
|L05 — partial evidence|Nguồn địa phương/trải nghiệm người làm thật chưa phủ sâu mọi ngành; không có fieldwork/practitioner toàn bản hoặc kiểm luật toàn diện.|S1 khóa câu hỏi, source family/time/model; giảm claim không đủ căn cứ; chọn review chuyên môn theo project. Không suy lợi nhuận mô phỏng thành thực tế.|
|L06 — human pending|Chưa có bộ dữ liệu nghe/đọc đo và audience retention; lời hứa sẽ nghe không phải kết quả. Bảy state writing hiện đều G5 PENDING.|Người dùng đọc exact final, ghi đoạn cụ thể và thời lượng thật nếu đo. System GO không cấp G5 hàng loạt.|
|L07 — narrative partial|F91–F97: đa dạng hơn quyền/vị thế nhưng vẫn nhiều nhân vật quản lý thận trọng, phân quyền, recap cuối và nhịp giải nghĩa gần nhau.|So nearest actual passages theo brief, giữ motif hữu ích. Human feedback quyết định correction; không ép vice/bi kịch/phi tuyến để đổi vẻ ngoài.|
|L08 — resource uncertainty|Phase04 có 3 timeout/14 execution;010 cần takeover. Không đủ main/failed usage, cost hoặc matched comparator.|A0 giữ whole-script khi phù hợp; delegate bounded research/critique/audit. Giữ requested config khác serving identity. Không hứa chi phí hoặc thời gian từ reservation.|
|L09 — portability/navigation debt|Root/standards README cũ; index04.1 chưa cập nhật; 4 broken targets ở2 calibration files;28 files nhắc local paths; launcher/model logs tạm không portable.|Dùng studio/guide mới và explicit project list. Receipt/hash bền vững không thay raw đã mất; không claim mọi model run replay được. Cập nhật nhỏ sau khi có nhu cầu, giữ history.|
|L10 — scope security|Secret pattern scan không thấy candidate; chưa full-history secret audit/pentest. Artifact path boundary không OS ACL; state lock không tự hồi phục sau kill.|Kiểm tracked diff trước commit, quyền nguồn, read-only sandbox cho reviewer; operator kiểm process/lock. Không claim chống malicious local writer hoặc mọi TOCTOU.|
|L11 — evidence gaps|F85–F90/F99 chưa có canonical definition xác lập trong phạm vi đã tìm. F83/F84/F100–F103 có tên trong yêu cầu acceptance hiện tại, không giả là tracker lịch sử.|Ghi STATUS NOT ESTABLISHED cho ID chưa định nghĩa; giữ provenance supplement F21–28/F62–76. Không coi không tìm thấy record là resolved.|

Không có confirmed release blocker được xác lập từ các checks đã hoàn tất tại thời điểm soạn. Quyết định cuối và review độc lập ở acceptance report; đây không là bảo đảm không còn defect chưa phát hiện.

===== END FILE =====


===== FILE studio/contracts.md SECTION FULL SHA256 f83e1afb8efb0374c7d9d9f11fa1142759d5511302e515d2245f769f1de11f67 =====
# Foundation contracts v2 — experimental

## Representation và ownership

`project-state.json` schema version 2, UTF-8, một coordinator ghi. Project root là trust boundary cho **artifact paths**: relative path, không `..`, absolute, symlink escape hoặc `.git`. State gồm identity/mode/profile, brief, author/designated humans, stage, artifacts, tasks, evidence, findings, assumptions, budget và checkpoint. `synthetic` chỉ cho fixtures; record `fixture` không được áp live.

Artifact key và kind ổn định, record có path/kind/owner/version/sha256/status/dependencies/history. Kinds: brief, research, architecture, script, ledger, evidence, other. Status: PARTIAL, READY, FROZEN, STALE. Whole draft gửi review và final phải là `script` FROZEN. Thay version tạo **path mới**, giữ file/history cũ. Owner scalar là một execution identity; giao writer khác phải quyết định explicit, helper không tự chuyển. Artifact phụ thuộc lưu impact labels và version/hash đã dùng, không chỉ tên file. Task writers chỉ có quyền với outputs thuộc owner của họ, không cùng giữ một path. Đây là kiểm dispatch contract, không OS ACL.

Hash mới cần `impact` + `reason`: `brief`, `research`, `financial`, `narrative`, `editorial`, `all`. `all` lan mọi dependency; còn lại chỉ lan cạnh có impact hoặc `all`. Thay số tiền không được khai typo. Helper không thể phân loại semantic diff; owner chịu lý do và recheck. Review receipt luôn bind exact hashes: dù typo vẫn stale review, có thể **scoped recheck** mới thay full review khi phù hợp EDR4. Không tự làm stale unrelated source research. Brief đổi trọng yếu dùng impact `all`.

## Task và output

Task cần ID/project/purpose/role/actor, inputs `{artifact: {version, sha256}}`, required context với section/reason, permissions, writes, outputs, acceptance criteria, limit_seconds, stop_conditions, failure_behavior, escalation. Vai A2 không writes vào script; output review do coordinator lưu từ stdout có thể dùng owner khác được chỉ định qua task chỉ khi không trao quyền canon. Trong helper actor phải sở hữu mọi write/output; reviewer sở hữu review artifact riêng.

`start` reserve toàn bộ limit_seconds vào project budget **trước dispatch**; thất bại vẫn tiêu reservation. Tối đa hai attempts trong cả lineage task → replacement, không refund/reset. Thời gian reservation không là measured usage. Supervisor/coordinator đặt timeout bên ngoài utility; không claim utility enforcement process. Task active mới start lại bị từ chối; sau interruption ghi PARTIAL/BLOCKED/FAILED hoặc reconcile trước retry. Budget không còn thì chỉ tổng hợp phần có và gaps, không dispatch.

`finish` nhận status COMPLETE/PARTIAL/BLOCKED/FAILED, scope, evidence (attachment IDs), gaps, unresolved và next_action. Helper chụp actual_outputs và evidence_inputs; output từng attempt được giữ. COMPLETE cần outputs fresh READY/FROZEN đúng owner, declared inputs hiện hành, không gaps/unresolved và current acceptance. Thiếu acceptance hợp lệ hạ PARTIAL; malformed record bị từ chối trước commit.

Acceptance có dạng `{"evidence": {"receipt-id": {"version": 1, "sha256": "…"}}}`. Receipt phải là evidence artifact chứa JSON: `task_id`, `attempt` (số lượt của task hiện tại), `inputs`, `outputs` (snapshot mappings), `mode`, `checked_by`, `method`. Identity, attempt, inputs và outputs phải khớp; receipt snapshot phải mới so với lúc start và hiện hành. `PRODUCED`/`UPDATED` cần ít nhất một output snapshot khác lúc start; `REUSED`/`REVALIDATED` cho phép output cũ với receipt mới cho chính task/attempt này. Không lấy timestamp, version tăng, exit 0 hoặc file có chữ làm semantic acceptance. `checked_by`/`method` mô tả việc coordinator đã kiểm nội dung; utility không biết synthesis có tốt không hoặc authenticate người kiểm.

`retire` chỉ nhận PENDING/PARTIAL/BLOCKED/FAILED với reason và chuyển CANCELLED, giải phóng write reservation. FAILED vẫn giữ quyền ghi đến retirement; RUNNING phải reconcile bằng finish trước. Không xóa output/attempts, không hoàn thời gian đã reserve. Replacement khai `replaces` và `replacement_reason`, predecessor CANCELLED, cùng output set, current inputs, không fork; hai attempts tính xuyên lineage. Hết hai attempts thì retire để giải phóng ownership và replan phạm vi với người điều phối; không tạo replacement chỉ để lách retry. Một nhiệm vụ mới cùng outputs ngay sau CANCELLED phải khai lineage. Đây là contract cho coordinator đáng tin cậy, không suy luận semantic identity khi cố tình đổi tên output.

## Gates và stages

Evidence gate là record bound tới artifact version/hash cùng một output evidence artifact: actor_id, execution_id, kind (`assessment`, `independent_review`, `human_acceptance`, `fixture`), scope, limitations, result và details. Raw/normalized content có thật; target phải khớp file. Không dùng một boolean `independent: true` làm bằng chứng thực thi. Independent record cần execution receipt artifact và identity khác author lẫn owner thực tế của draft; coordinator chịu kiểm authenticity, utility chỉ kiểm liên kết. Verdict mới nhất supersede verdict trước: nếu receipt mới stale thì gate pending, không fallback sang PASS cũ.

|Gate|Điều kiện cơ học + nội dung cần người kiểm|
|---|---|
|G1|Brief+research fresh; receipt có source origins, coverage question/status/implication/gap/locator. Đủ minimum theo brief, có ít nhất một central question, mọi central question COVERED, pháp lý scoped nếu applicable. Count/filled fields không chứng minh source value.|
|G2|G1 và architecture fresh; assessment trả narrative promise, ambition/vision/gap khi primary, scope/genre/causality/industry/world/ending. Nội dung là judgment, không string score.|
|G3|G2; actual FROZEN script; full-read scope; reviewer khác author/execution context; receipt; strengths/findings/disposition/limitations và material findings đã được reconcile canonical. Fictional fixture chỉ ở synthetic.|
|G4|G3; current final script và scoped integrity assessment đúng hash, rechecked dependencies. Không confirmed Critical hoặc material HOLD chưa được giải quyết bằng evidence hiện hành. Disclosure không là resolution.|
|G5|G4; designated human actual acceptance có external provenance, exact final hash/version. AI consensus/approval phase cũ không hợp lệ. Helper không authenticate con người; coordinator kiểm provenance.|

G4 kiểm freshness của toàn bộ dependency closure được khai cho final và assessment targets; một phương án cũ STALE không thuộc scope không tự chặn G4. Confirmed Critical/material HOLD vẫn chặn cho tới khi có resolution đúng scope. Manifest/file corruption ở bất kỳ artifact đã đăng ký vẫn chặn kiểm state: selective semantic invalidation không cho phép bỏ qua mất file hoặc bytes bị sửa ngoài versioning. Dependency graph do coordinator khai, máy không tự tìm dependency còn thiếu.

Stage tiến một bước: intake → research → architecture (G1) → drafting (G2) → review (draft frozen) → revision (G3) → final_integrity (final có) → human_acceptance (G4) → accepted (G5). Khi dependency stale, không xóa lịch sử stage; readiness báo HOLD/recheck. Cho phép rewind có reason về stage trước, nhưng không tự reset budget hoặc bằng chứng cũ. Readiness hiện tại luôn suy lại; state không giữ authoritative cached PASS.

Finding record: id/severity/confirmed/material_hold/disposition, affected artifact IDs; resolution cần changed_or_removed_claim, evidence và rechecked snapshot targets. Disposition thuộc open/acknowledged/disclosed/resolved/deferred/rejected; confirmed Critical/material HOLD chỉ được giải phóng bởi resolved + current evidence + recheck đủ affected scope.

G3 `findings` là list object: id ổn định, severity (Critical/Major/Minor), confirmed và material_hold boolean, affected IDs, summary và locator. Không dùng free-text string thay finding. Canonical finding từ review giữ `origins` là list snapshot mappings của report gốc. G3/G4 đối chiếu tất cả review đã ghi, kể cả historical/superseded: mọi confirmed Critical hoặc material HOLD phải có canonical record cùng identity/severity/materiality/affected, origin chính xác và disposition. G3 được PASS với acknowledged finding để mở revision; G4 vẫn HOLD đến resolution. Minor không bắt buộc chuyển state. Duplicate ID trong một review/canonical collection và conflicting metadata bị từ chối. Update canonical giữ lịch sử, không hạ materiality hoặc xóa origins; duplicate update bị từ chối. Stable ID mô tả một defect/scope; muốn phân loại lại cần review có lý do ngoài patch, không âm thầm sửa metadata.

Mọi verdict-bearing auxiliary evidence (acceptance, execution_receipt, resolution.evidence) dùng `{artifact_id: {version, sha256}}`; không nhận ID đơn. G3 execution receipt và acceptance mỗi cái một evidence artifact, resolution có thể nhiều evidence. Snapshot phải tồn tại trong current/history, freshness khi cấp verdict cần current READY/FROZEN + hash thật. Supersede auxiliary receipt buộc recheck verdict tương ứng; record lịch sử vẫn giữ. G1–G5 validates consumed fields trước atomic commit: text/list/object/boolean, coverage enum, legal scope, structured findings, snapshot membership. Các assessment G2/G4 dùng nonempty text; G2 historical shape không phụ thuộc genre của brief mới (các field primary nếu có phải đúng kiểu, còn yêu cầu hiện hành được áp ở readiness); acceptance được cung cấp phải chứa binding JSON đúng cấu trúc dù status PARTIAL/BLOCKED/FAILED hoặc COMPLETE có gap; legal.scope_checked và full_read là boolean thật. Shape validation không đánh giá chất lượng nguồn/luật hay substantive completeness. `disclosed` vẫn open. Scope thu hẹp phải thật sự thay claim; máy không phán quyết nội dung. Không dùng handover partial để biến HOLD thành PASS. G5 pending là trạng thái bình thường sau internal handover.

## Persistence, resume và recovery

`apply` validate JSON và action, lock `.foundation.lock` bằng exclusive create, so revision, ghi temp+fsync+atomic replace. Chỉ state được transaction; không tự sửa artifact. Lock không tự xóa nếu process bị kill: xem PID/outcome, kiểm state và temp rồi mới operator recovery; không blind retry. Sau timeout có side effect chưa rõ phải reconcile identity/path/hash trước. Lỗi parse/unknown schema/path/hash/missing file trả BLOCKED, giữ bytes; không chữa state bằng guess.

`resume` kiểm state+actual files, checkpoint lịch sử, stale/incomplete tasks và remaining budget. Thứ tự: repair inconsistency → reconcile active task → kiểm startability (retry/input/ownership/budget; blocked trả RETIRE_OR_REPLAN_TASK hoặc BUDGET_EXHAUSTED) → recheck dependencies STALE → complete missing scope (giữ partial receipts) → bước hợp lệ theo gate hiện hành. `stale_tasks` liệt kê COMPLETE task có input/output/acceptance/attachment snapshot đã superseded; outcome lịch sử không bị ghi lại và không tự dispatch lại. Coordinator dùng dependency/gate và impact để quyết định có cần task mới; danh sách này không là yêu cầu chạy lại mọi task. Không khởi chạy agent. Partial có năm nguồn hợp lệ được giữ; retry chỉ câu còn thiếu. Source inaccessible trả gap và claim limitation; reviewer unavailable giữ G3 pending, không tự đổi vai. Network/capacity timeout ghi outcome/partial artifact; max retry và budget vẫn giữ.

Checkpoint có thể ghi một stage cao hơn readiness hiện tại sau revision. Khi không còn task đang xử lý, resume tìm prerequisite đầu tiên không còn PASS trước khi đề nghị bước tiếp; ví dụ final đổi hash ở `human_acceptance` thì quay về recheck G4, không tiếp tục xin nghiệm thu trên receipt cũ. Checkpoint lịch sử vẫn giữ để reconcile.

## Portable review evidence

Lưu output được phép tại project: execution identity/role, actual inputs/version/hash/scope, findings có locators/strengths/limits/disposition. Normalized review được phép khi raw nhạy cảm; ghi normalized-by, raw provenance/hash nếu có, storage reference chỉ khi thật tồn tại. Hash không thay nội dung đã mất. Không commit credentials, full runtime logs, transcript hạn chế hoặc absolute user paths không cần thiết. Fixture rõ `synthetic`, không mang tên reviewer giả. Không di chuyển hồ sơ review lịch sử.

## CLI actions

`apply` đọc JSON action có `op`; dispatch hữu hạn: `register` (key/path/kind/owner/status/dependencies/impact/reason), `add_task` (task), `start` (task_id), `retire` (task_id/reason), `finish` (task_id/output), `evidence` (record), `finding` (record), `transition` (stage/reason). Template/state tạo bằng `init`; examples replay được trong walkthrough. Không cho raw arbitrary field mutation qua CLI. JSON schema thực thi là `validate` + action validation; contract này là human-readable specification, không thêm một schema framework song song.

## Schema compatibility — hardening patch

Schema 1 thiếu attempt binding và auxiliary snapshots nên **fail closed** trong check/resume/apply; không tự nâng version hoặc gán binding giả. Giữ nguyên state/receipts lịch sử. Muốn tiếp tục một project v1: coordinator lưu nguyên thư mục cũ, khởi tạo project v2 ở thư mục mới, khai lại artifact hiện có theo quyền sử dụng và dependency scope, tạo task revalidation/current receipts và gate assessments mới. Không copy nhãn COMPLETE/PASS hoặc reset budget để tiếp tục cùng work; phải mang phần resource đã dùng vào quyết định ngân sách mới bên ngoài helper. Patch không cung cấp migration tự động/bulk replay. Historical Phase 03.1 verification files vẫn là bằng chứng cho code cũ, không xác nhận code v2.

===== END FILE =====


===== FILE studio/foundation.py SECTION 33-46,99-124,141-187,241-344,465-548,653-790 SHA256 776b0439a0f6b4bf7d47576ca8f846f9864af29ae592c847ecb45bfb8788dc98 =====
33: def safe_path(root, name):
34:     need(isinstance(name, str) and name.strip(), 'empty artifact path')
35:     p = Path(name)
36:     need(not p.is_absolute() and '..' not in p.parts and '.git' not in p.parts,
37:          'unsafe path: ' + name)
38:     base = Path(root).resolve()
39:     result = (base / p).resolve()
40:     need(result != base and base in result.parents, 'path escapes project: ' + name)
41:     need('.git' not in result.relative_to(base).parts, 'resolved artifact inside .git')
42:     git_root = (base / '.git').resolve()
43:     need(result != git_root and git_root not in result.parents, 'artifact aliases git metadata')
44:     return result
45: 
46: 
99: def validate_acceptance(s, root, acceptance):
100:     need(isinstance(acceptance, dict), 'acceptance object required')
101:     data = receipt_content(s, root, acceptance.get('evidence'))
102:     for key in ['task_id','mode','checked_by','method']:
103:         need(text_value(data.get(key)), 'acceptance field: ' + key)
104:     need(type(data.get('attempt')) is int and data['attempt'] > 0, 'acceptance attempt')
105:     validate_refs(s, data.get('inputs')); validate_refs(s, data.get('outputs'))
106:     need(data['mode'] in {'PRODUCED','UPDATED','REUSED','REVALIDATED'}, 'acceptance mode')
107:     return data
108: 
109: 
110: def acceptance_valid(s, root, t, output, current=True):
111:     if 'acceptance' not in output: return False
112:     data = validate_acceptance(s, root, output['acceptance'])
113:     refs = output['acceptance']['evidence']
114:     attempt = t['attempts'][-1]
115:     same = (data['task_id'] == t['id'] and data['attempt'] == attempt['attempt'] and
116:             data['inputs'] == t['inputs'] and data['outputs'] == output['actual_outputs'])
117:     new_receipt = all(attempt['artifacts_at_start'].get(k) != v for k,v in refs.items())
118:     produced = (data['mode'] in {'REUSED','REVALIDATED'} or
119:                 any(attempt['artifacts_at_start'].get(k) != v for k,v in data['outputs'].items()))
120:     now = (not current or (targets_current(s, root, refs) and targets_current(s, root, data['inputs']) and
121:                            targets_current(s, root, data['outputs'])))
122:     return same and new_receipt and produced and now
123: 
124: 
141: def initialize(root, project_id, topic, mode='live', genre='primary', duration=None,
142:                profile='standard', geography=None, period=None):
143:     root = Path(root)
144:     root.mkdir(parents=True, exist_ok=True)
145:     with state_lock(root):
146:         return _initialize_locked(root, project_id, topic, mode, genre, duration,
147:                                   profile, geography, period)
148: 
149: 
150: def _initialize_locked(root, project_id, topic, mode, genre, duration,
151:                        profile, geography, period):
152:     duration_supplied = duration is not None
153:     duration = 30 if duration is None else duration
154:     need(profile in PROFILES and mode in {'live', 'synthetic'}, 'invalid profile/mode')
155:     need(genre in {'primary', 'workplace-drama'}, 'unsupported genre label; use explicit brief extension')
156:     need(isinstance(duration, (int, float)) and 0 < duration <= 180, 'invalid duration')
157:     need(isinstance(topic, str) and topic.strip() and project_id.strip(), 'topic/project required')
158:     need(not (root / 'project-state.json').exists() and not (root / 'brief.json').exists(),
159:          'refusing to overwrite project')
160:     root.mkdir(parents=True, exist_ok=True)
161:     brief = {'topic': {'value': topic, 'origin': 'user'},
162:              'audience': {'value': 'Người nghe phổ thông', 'origin': 'default'},
163:              'objective': {'value': 'Immersive Business, Career & Life Journey Storytelling'
164:                            if genre == 'primary' else 'Workplace drama',
165:                            'origin': 'default' if genre == 'primary' else 'user'},
166:              'duration_minutes': {'value': duration, 'origin': 'user' if duration_supplied else 'default'},
167:              'geography': {'value': geography, 'origin': 'user' if geography else 'decision-needed'},
168:              'period': {'value': period, 'origin': 'user' if period else 'decision-needed'},
169:              'perspective': {'value': 'second-person', 'origin': 'default'},
170:              'genre': genre, 'references': [], 'constraints': [],
171:              'identity_requirements': ['ambition', 'vision', 'experience_gap'] if genre == 'primary' else [],
172:              'questions': ['Chốt địa phương/thời kỳ trước factual legal claims'] if not geography or not period else [],
173:              'assumptions': ['Defaults có thể đổi; chưa research hoặc viết script'],
174:              'minimum_source_origins': 8 if 25 <= duration <= 35 else 1}
175:     (root / 'brief.json').write_text(json.dumps(brief, ensure_ascii=False, indent=2) + '\n')
176:     s = {'schema_version': 2, 'project_id': project_id, 'mode': mode, 'revision': 0,
177:          'profile': profile, 'stage': 'intake', 'author_id': 'author',
178:          'designated_humans': ['user'], 'brief': brief, 'artifacts': {}, 'tasks': {},
179:          'evidence': [], 'findings': [], 'assumptions': brief['assumptions'][:],
180:          'budget': {'limit_seconds': PROFILES[profile][0], 'reserved_seconds': 0},
181:          'checkpoint': {'stage': 'intake', 'reason': 'initialized; no writing capability claimed'},
182:          'changes': []}
183:     register(s, root, 'brief', 'brief.json', 'brief', 'author', 'READY')
184:     atomic_write(root / 'project-state.json', s)
185:     return s
186: 
187: 
241: def validate_task(s, root, task):
242:     for k in ['id', 'project_id', 'purpose', 'role', 'actor', 'inputs', 'context', 'permissions',
243:               'writes', 'outputs', 'acceptance_criteria', 'limit_seconds', 'stop_conditions',
244:               'failure_behavior', 'escalation']:
245:         need(k in task, 'missing task field: ' + k)
246:     need(text_value(task['id']), 'task id must be nonempty string')
247:     need(task['project_id'] == s['project_id'] and task['role'] in {'A0', 'A1', 'A2', 'A3'}, 'task identity/role')
248:     need(all(task[k] for k in ['id','actor','purpose','acceptance_criteria','stop_conditions','failure_behavior','escalation']), 'empty task contract')
249:     need(targets_current(s, root, task['inputs']), 'task inputs stale/missing')
250:     need(isinstance(task['limit_seconds'], int) and 0 < task['limit_seconds'] <= PROFILES[s['profile']][1], 'task resource limit')
251:     need(task['permissions'] in {'read-only', 'project-owned'}, 'invalid permission mode')
252:     need(task['outputs'] and set(task['writes']) == set(task['outputs']), 'explicit output ownership required')
253:     for item in task['context']:
254:         need(all(item.get(k) for k in ['path', 'section', 'reason']) and 'required' in item, 'invalid context entry')
255:     for a in task['writes']:
256:         if a in s['artifacts']:
257:             need(s['artifacts'][a]['owner'] == task['actor'], 'conflicting artifact owner')
258:         for tid, other in s['tasks'].items():
259:             if tid != task['id'] and other['status'] in {'PENDING', 'RUNNING', 'PARTIAL', 'BLOCKED', 'FAILED'}:
260:                 need(a not in other['writes'], 'conflicting task write reservation')
261:     if task['role'] == 'A2':
262:         need(task['permissions'] == 'read-only', 'critic must be read-only at execution')
263:         scripts = [s['artifacts'][i] for i in task['inputs'] if s['artifacts'][i]['kind'] == 'script']
264:         need(scripts and all(a['status'] == 'FROZEN' for a in scripts), 'full frozen actual script required')
265:         need(all(any(c['path'] == a['path'] and c['section'] == 'FULL' and c['required']
266:                      for c in task['context']) for a in scripts), 'FULL script context required')
267:         need(not any(s['artifacts'].get(i, {}).get('kind') == 'script' for i in task['writes']), 'critic cannot edit canon')
268: 
269: 
270: def lineage_attempts(s, t):
271:     count = len(t['attempts']); seen = {t['id']}
272:     while t.get('replaces'):
273:         parent = t['replaces']
274:         need(parent in s['tasks'] and parent not in seen, 'invalid replacement lineage')
275:         seen.add(parent); t = s['tasks'][parent]; count += len(t['attempts'])
276:     return count
277: 
278: 
279: def add_task(s, root, task):
280:     need(task['id'] not in s['tasks'], 'duplicate task identity')
281:     validate_task(s, root, task)
282:     prior = task.get('replaces')
283:     if prior:
284:         need(prior in s['tasks'] and s['tasks'][prior]['status'] == 'CANCELLED', 'retire before replacement')
285:         need(text_value(task.get('replacement_reason')), 'replacement reason required')
286:         need(set(task['outputs']) == set(s['tasks'][prior]['outputs']), 'replacement must preserve work lineage')
287:         need(not any(t.get('replaces') == prior for t in s['tasks'].values()), 'replacement already exists')
288:     for key in task['writes']:
289:         previous = next((t for t in reversed(list(s['tasks'].values())) if key in t['writes']), None)
290:         if previous and previous['status'] == 'CANCELLED':
291:             need(prior == previous['id'], 'replacement lineage required; no retry reset')
292:     candidate = dict(copy.deepcopy(task), status='PENDING', attempts=[], output=None)
293:     need(lineage_attempts(s, candidate) < 2, 'retry lineage exhausted; replacement cannot reset attempts')
294:     s['tasks'][task['id']] = candidate
295: 
296: 
297: def check_startable(s, root, t):
298:     need(t['status'] in {'PENDING','PARTIAL','BLOCKED','FAILED'}, 'task not startable')
299:     validate_task(s, root, t)
300:     need(lineage_attempts(s, t) < 2, 'retry limit reached')
301:     need(s['budget']['reserved_seconds'] + t['limit_seconds'] <= s['budget']['limit_seconds'], 'budget exhausted')
302: 
303: 
304: def start(s, root, task_id):
305:     t = s['tasks'][task_id]; check_startable(s, root, t)
306:     amount = t['limit_seconds']; s['budget']['reserved_seconds'] += amount
307:     t['attempts'].append({'attempt':len(t['attempts']) + 1, 'reserved_seconds':amount,
308:                           'artifacts_at_start':snapshots(s, s['artifacts'])})
309:     t['status'] = 'RUNNING'
310: 
311: 
312: def retire(s, root, task_id, reason):
313:     t = s['tasks'][task_id]
314:     need(t['status'] in {'PENDING','PARTIAL','BLOCKED','FAILED'}, 'reconcile running task before retirement')
315:     need(text_value(reason), 'retirement reason required')
316:     t['status'] = 'CANCELLED'; t['retirement'] = {'reason':reason}
317: 
318: 
319: def finish(s, root, task_id, output):
320:     t = s['tasks'][task_id]
321:     need(t['status'] == 'RUNNING', 'no running attempt')
322:     need(isinstance(output,dict) and output.get('status') in {'COMPLETE','PARTIAL','BLOCKED','FAILED'}, 'invalid output status')
323:     need(all(text_value(output.get(k)) for k in ['scope','next_action']), 'output scope/action required')
324:     need(all(isinstance(output.get(k),list) and all(text_value(x) for x in output[k])
325:              for k in ['gaps','unresolved','evidence']), 'output list types')
326:     output = copy.deepcopy(output)
327:     # General attachments are captured now; verdict-bearing acceptance is explicitly supplied as a snapshot.
328:     need(all(k in s['artifacts'] for k in output['evidence']), 'unknown output evidence')
329:     output['evidence_inputs'] = snapshots(s, output['evidence'])
330:     output['actual_outputs'] = snapshots(s, [i for i in t['outputs'] if i in s['artifacts']])
331:     if 'acceptance' in output:
332:         validate_acceptance(s, root, output['acceptance'])
333:     if output['status'] == 'COMPLETE':
334:         ok = (all(fresh(s, root, i) and s['artifacts'][i]['owner'] == t['actor'] for i in t['outputs'])
335:               and targets_current(s, root, t['inputs']) and not output['gaps'] and not output['unresolved']
336:               and targets_current(s, root, output['evidence_inputs'])
337:               and acceptance_valid(s, root, t, output))
338:         if not ok:
339:             output['status'] = 'PARTIAL'
340:             output['gaps'].append('Current task/attempt/output/acceptance incomplete; terminal success ignored')
341:     t['status'] = output['status']; t['output'] = output
342:     t['attempts'][-1]['output'] = copy.deepcopy(output)
343: 
344: 
465: def valid_evidence(s, root, gate, required):
466:     for r in reversed(s['evidence']):
467:         if r['gate'] != gate: continue
468:         # The newest decision supersedes older decisions even when its evidence goes stale.
469:         if r['kind'] == 'fixture' and s['mode'] != 'synthetic': return None
470:         if not set(required) <= set(r['targets']): return None
471:         if not targets_current(s, root, r['targets']): return None
472:         if not targets_current(s, root, {r['report']: r['report_input']}): return None
473:         return r
474:     return None
475: 
476: 
477: def unresolved_finding(s, root, finding):
478:     if not (finding.get('severity') == 'Critical' and finding.get('confirmed') or finding.get('material_hold')):
479:         return False
480:     resolution = finding.get('resolution') or {}
481:     return not (finding.get('disposition') == 'resolved' and resolution.get('changed_or_removed_claim')
482:                 and targets_current(s, root, resolution.get('evidence', {}))
483:                 and set(finding['affected']) <= set(resolution.get('rechecked', {}))
484:                 and targets_current(s, root, resolution.get('rechecked', {})))
485: 
486: 
487: def dependency_closure(s, roots):
488:     pending = list(roots); seen = set()
489:     while pending:
490:         key = pending.pop()
491:         if key not in seen:
492:             seen.add(key)
493:             pending.extend(s['artifacts'][key]['dependencies'])
494:     return seen
495: 
496: 
497: def gates(s, root):
498:     result = {g: 'PENDING' for g in ['G1','G2','G3','G4','G5']}
499:     if validate(s, root):
500:         return {g: 'HOLD' for g in result}
501:     required = {'G1':['brief','research'], 'G2':['brief','research','architecture'],
502:                 'G3':['brief','architecture','draft'], 'G4':['final'], 'G5':['final']}
503:     for gate in result:
504:         if gate != 'G1' and result['G' + str(int(gate[1]) - 1)] != 'PASS':
505:             continue
506:         r = valid_evidence(s, root, gate, required[gate])
507:         if not r: continue
508:         if r['result'] != 'PASS': result[gate] = r['result']; continue
509:         d = r['details']; ok = True
510:         if gate == 'G1':
511:             duration = s['brief']['duration_minutes']['value']
512:             minimum = max(s['brief']['minimum_source_origins'], 8 if 25 <= duration <= 35 else 1)
513:             coverage = d.get('coverage', [])
514:             legal = d.get('legal', {})
515:             ok = (len(set(d.get('source_origins', []))) >= minimum and bool(coverage) and any(c['central'] for c in coverage)
516:                   and all(all(k in c for k in ['domain','question','status','central','implication','gap','locator'])
517:                           and c['status'] in {'COVERED','PARTIAL','UNSUPPORTED','NOT_APPLICABLE'}
518:                           and (not c['central'] or c['status'] == 'COVERED') for c in coverage)
519:                   and isinstance(legal.get('applicable'), bool)
520:                   and (all(legal.get(k) for k in ['geography','period','model','official_locator','scope_checked'])
521:                        if legal.get('applicable') else bool(legal.get('reason'))))
522:         elif gate == 'G2':
523:             keys = ['promise','scope','genre','causality','industry','world','ending']
524:             if s['brief']['genre'] == 'primary': keys += ['ambition','vision','experience_gap']
525:             ok = all(d.get(k) for k in keys)
526:         elif gate == 'G3':
527:             # Execution receipt may be the normalized report itself, never just a boolean.
528:             producer_ids = {s['author_id'], s['artifacts']['draft']['owner']}
529:             ok = (r['actor_id'] not in producer_ids and r['execution_id'] not in producer_ids
530:                   and r['kind'] in {'independent_review','fixture'} and d.get('full_read') is True
531:                   and s['artifacts']['draft']['status'] == 'FROZEN'
532:                   and s['artifacts']['draft']['kind'] == 'script' and bool(d.get('strengths'))
533:                   and isinstance(d.get('findings'), list) and bool(d.get('disposition'))
534:                   and targets_current(s, root, d.get('execution_receipt', {}))
535:                   and reviews_reconciled(s))
536:         elif gate == 'G4':
537:             ok = (s['artifacts']['final']['kind'] == 'script' and s['artifacts']['final']['status'] == 'FROZEN'
538:                   and bool(d.get('rechecks')) and bool(d.get('claims')) and bool(d.get('limits'))
539:                   and reviews_reconciled(s) and all(not unresolved_finding(s, root, f) for f in s['findings'])
540:                   and all(fresh(s, root, key) for key in dependency_closure(s, r['targets'])))
541:         elif gate == 'G5':
542:             ok = (r['kind'] == 'human_acceptance' and r['actor_id'] in s['designated_humans']
543:                   and r['actor_id'] != s['author_id'] and bool(d.get('external_reference'))
544:                   and d.get('decision') == 'accepted')
545:         result[gate] = 'PASS' if ok else 'HOLD'
546:     return result
547: 
548: 
653: def resume(s, root):
654:     errors = validate(s, root)
655:     if errors:
656:         return {'status':'BLOCKED','action':'REPAIR_STATE_OR_ARTIFACT','errors':errors,
657:                 'note':'Preserve bytes; reconcile before retry. No automatic repair.'}
658:     remaining = s['budget']['limit_seconds'] - s['budget']['reserved_seconds']
659:     result = {'status':'PENDING','remaining_seconds':remaining,'gates':gates(s, root),
660:               'checkpoint':s['checkpoint'],'partial_artifacts':[i for i,a in s['artifacts'].items() if a['status']=='PARTIAL'],
661:               # COMPLETE remains a historical outcome; superseded snapshots need scope assessment, not automatic rerun.
662:               'stale_tasks':[i for i,t in s['tasks'].items() if t['status']=='COMPLETE' and
663:                              (not acceptance_valid(s, root, t, t['output']) or
664:                               not targets_current(s, root, t['output']['evidence_inputs']))]}
665:     running = [i for i,t in s['tasks'].items() if t['status']=='RUNNING']
666:     if running: result.update(action='RECONCILE_RUNNING_TASK', tasks=running); return result
667:     incomplete = [i for i,t in s['tasks'].items() if t['status'] in {'PARTIAL','FAILED','BLOCKED','PENDING'}]
668:     blocked = {}; startable = []
669:     for i in incomplete:
670:         try: check_startable(s, root, s['tasks'][i]); startable.append(i)
671:         except ContractError as exc: blocked[i] = str(exc)
672:     if blocked:
673:         result.update(status='BLOCKED', action='BUDGET_EXHAUSTED' if remaining <= 0 else 'RETIRE_OR_REPLAN_TASK',
674:                       tasks=list(blocked), reasons=blocked, startable_tasks=startable,
675:                       recovery='Retire with reason; preserve attempts/reservations. Replacement requires current inputs and remaining lineage attempts.')
676:         return result
677:     stale = [i for i,a in s['artifacts'].items() if a['status']=='STALE']
678:     if stale: result.update(action='RECHECK_DEPENDENCIES', artifacts=stale); return result
679:     if startable: result.update(action='CONTINUE_PARTIAL', tasks=startable); return result
680:     prerequisites = [('G1','architecture','COMPLETE_RESEARCH_READINESS'),
681:                      ('G2','drafting','ASSESS_ARCHITECTURE'),
682:                      ('G3','revision','OBTAIN_INDEPENDENT_REVIEW'),
683:                      ('G4','human_acceptance','RECHECK_FINAL_INTEGRITY'),
684:                      ('G5','accepted','RECHECK_ACCEPTANCE')]
685:     for gate, stage, action in prerequisites:
686:         if STAGES.index(s['stage']) >= STAGES.index(stage) and result['gates'][gate] != 'PASS':
687:             result.update(status='BLOCKED', action=action)
688:             return result
689:     defaults = {'intake':'CONFIRM_SCOPE_OR_PLAN_RESEARCH','research':'COMPLETE_RESEARCH_READINESS',
690:                 'architecture':'ASSESS_ARCHITECTURE','drafting':'WRITE_AND_FREEZE_DRAFT',
691:                 'review':'OBTAIN_INDEPENDENT_REVIEW','revision':'REVISE_TARGETED',
692:                 'final_integrity':'RECHECK_FINAL_INTEGRITY','human_acceptance':'AWAIT_DESIGNATED_HUMAN',
693:                 'accepted':'STOP_ACCEPTED_SCOPE'}
694:     result['action']=defaults[s['stage']]
695:     next_actions={'G1':('research','DESIGN_ARCHITECTURE'), 'G2':('architecture','WRITE_AND_FREEZE_DRAFT'),
696:                   'G3':('review','REVISE_TARGETED'), 'G4':('final_integrity','AWAIT_DESIGNATED_HUMAN')}
697:     for gate,(stage,action) in next_actions.items():
698:         if s['stage']==stage and result['gates'][gate]=='PASS': result['action']=action
699:     return result
700: 
701: 
702: def load(root):
703:     try:
704:         return json.loads((Path(root)/'project-state.json').read_text())
705:     except (OSError, ValueError) as exc:
706:         raise ContractError('Cannot load state; preserve/recover actual file: ' + str(exc)) from exc
707: 
708: 
709: def atomic_write(path, state):
710:     fd, tmp = tempfile.mkstemp(prefix='.state-',suffix='.json',dir=str(path.parent))
711:     try:
712:         with os.fdopen(fd, 'w', encoding='utf-8') as handle:
713:             json.dump(state,handle,ensure_ascii=False,indent=2);handle.write('\n');handle.flush();os.fsync(handle.fileno())
714:         os.replace(tmp,path)
715:     finally:
716:         if os.path.exists(tmp): os.unlink(tmp)
717: 
718: 
719: @contextmanager
720: def state_lock(root):
721:     lock = Path(root)/'.foundation.lock'
722:     try:
723:         fd=os.open(str(lock),os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
724:     except FileExistsError as exc:
725:         raise ContractError('State locked: inspect process/outcome; no automatic lock deletion') from exc
726:     try:
727:         with os.fdopen(fd,'w') as h: h.write(str(os.getpid()))
728:         yield
729:     finally:
730:         lock.unlink()
731: 
732: 
733: def apply(root, action, expected_revision):
734:     root = Path(root)
735:     with state_lock(root):
736:         return _apply_locked(root, action, expected_revision)
737: 
738: 
739: def _apply_locked(root, action, expected_revision):
740:     try:
741:         s=load(root);need(not validate(s,root), 'invalid existing state: '+str(validate(s,root)))
742:         need(s['revision']==expected_revision,'stale writer revision')
743:         op=action['op'];a={k:v for k,v in action.items() if k!='op'}
744:         if op=='register': register(s,root,**a)
745:         elif op=='retire': retire(s,root,a['task_id'],a['reason'])
746:         elif op=='add_task': add_task(s,root,a['task'])
747:         elif op=='start': start(s,root,a['task_id'])
748:         elif op=='finish': finish(s,root,a['task_id'],a['output'])
749:         elif op=='evidence': add_evidence(s,root,a['record'])
750:         elif op=='finding':
751:             record_finding(s,root,a['record'])
752:         elif op=='transition': transition(s,root,a['stage'],a['reason'])
753:         else: raise ContractError('unknown operation')
754:         s['revision']+=1
755:         errors=validate(s,root);need(not errors,'invalid proposed state: '+str(errors))
756:         atomic_write(root/'project-state.json',s)
757:         return s
758:     except (KeyError, TypeError, AttributeError) as exc:
759:         raise ContractError('invalid action shape: ' + str(exc)) from exc
760: 
761: 
762: def main():
763:     p=argparse.ArgumentParser(description=__doc__)
764:     p.add_argument('command',choices=['init','check','resume','apply']);p.add_argument('root',type=Path)
765:     p.add_argument('action',nargs='?');p.add_argument('--revision',type=int)
766:     p.add_argument('--project');p.add_argument('--topic');p.add_argument('--mode',default='live',choices=['live','synthetic'])
767:     p.add_argument('--genre',default='primary',choices=['primary','workplace-drama'])
768:     p.add_argument('--duration',type=int);p.add_argument('--profile',default='standard',choices=PROFILES)
769:     args=p.parse_args()
770:     try:
771:         if args.command=='init':
772:             need(args.project and args.topic,'--project and --topic required')
773:             s=initialize(args.root,args.project,args.topic,args.mode,args.genre,args.duration,args.profile)
774:             out={'status':'INTAKE_ONLY','project_id':s['project_id'],'next':resume(s,args.root)}
775:         elif args.command=='apply':
776:             need(args.action and args.revision is not None,'action file and --revision required')
777:             s=apply(args.root,json.loads(Path(args.action).read_text()),args.revision)
778:             out={'revision':s['revision'],'next':resume(s,args.root)}
779:         else:
780:             s=load(args.root);errors=validate(s,args.root)
781:             out=resume(s,args.root) if args.command=='resume' else {'errors':errors,'gates':gates(s,args.root),'stage':s.get('stage')}
782:             if errors:
783:                 print(json.dumps(out,ensure_ascii=False,indent=2));return 2
784:         print(json.dumps(out,ensure_ascii=False,indent=2));return 0
785:     except (ValueError,OSError,KeyError,TypeError,AttributeError) as exc:
786:         print(json.dumps({'status':'BLOCKED','error':str(exc)},ensure_ascii=False));return 2
787: 
788: 
789: if __name__=='__main__':
790:     raise SystemExit(main())

===== END FILE =====


===== FILE tests/foundation/test_hardening.py SECTION 32-101,131-170,197-268 SHA256 e02a5605f9daef82b175b0a553aba5e3d0ac169109f84c5ba8dce446c808ea0a =====
32:     def test_F77_existing_output_and_old_acceptance_are_not_current_work(self):
33:         self.artifact('research');self.artifact('acceptance',kind='evidence')
34:         tid=self.task();f.start(self.s,self.root,tid)
35:         output={'status':'COMPLETE','scope':'expand research','gaps':[],'unresolved':[],
36:                 'next_action':'G1','evidence':['research'],
37:                 'acceptance':{'checked_by':'author','method':'read','evidence':'acceptance'}}
38:         try:f.finish(self.s,self.root,tid,output)
39:         except f.ContractError:pass
40:         self.assertNotEqual('COMPLETE',self.s['tasks'][tid]['status'])
41: 
42:     def test_F78_exhausted_partial_not_offered_as_startable(self):
43:         tid=self.task()
44:         for _ in range(2):f.start(self.s,self.root,tid);self.partial(tid)
45:         with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
46:         self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])
47: 
48:     def test_F78_stale_pending_not_offered_as_startable(self):
49:         tid=self.task();self.change_brief()
50:         with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
51:         self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])
52: 
53:     def test_F78_positive_but_insufficient_budget_detected_before_dispatch(self):
54:         self.s['budget']['limit_seconds']=50;tid=self.task()
55:         with self.assertRaises(f.ContractError):f.start(self.s,self.root,tid)
56:         self.assertNotEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])
57: 
58:     def test_F79_execution_receipt_supersession_requires_new_assessment(self):
59:         self.ready('G3');self.artifact('execution',kind='evidence')
60:         r=copy.deepcopy(self.s['evidence'][-1]);r['details']['execution_receipt']=self.ref('execution')
61:         f.add_evidence(self.s,self.root,r)
62:         self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
63:         self.artifact('execution','different execution record',kind='evidence')
64:         self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
65: 
66:     def test_F80_bad_execution_receipt_rejected_before_commit(self):
67:         self.ready('G3');f.atomic_write(self.root/'project-state.json',self.s)
68:         before=(self.root/'project-state.json').read_bytes()
69:         r=copy.deepcopy(self.s['evidence'][-1]);r['details']['execution_receipt']=['not a receipt']
70:         with self.assertRaises(f.ContractError):f.apply(self.root,{'op':'evidence','record':r},0)
71:         self.assertEqual(before,(self.root/'project-state.json').read_bytes())
72:         self.assertEqual('PASS',f.gates(f.load(self.root),self.root)['G3'])
73: 
74:     def test_F81_all_noncentral_is_not_research_readiness(self):
75:         self.ready('G1');self.s['evidence'][0]['details']['coverage'][0]['central']=False
76:         self.assertNotEqual('PASS',f.gates(self.s,self.root)['G1'])
77: 
78:     def test_F82_review_critical_cannot_disappear_in_handoff(self):
79:         self.ready()
80:         review=next(r for r in self.s['evidence'] if r['gate']=='G3')
81:         review['details']['findings']=[{'id':'CRITICAL-1','severity':'Critical','confirmed':True,
82:             'material_hold':False,'affected':['draft'],'summary':'Synthetic chronology failure','locator':'paragraph 1'}]
83:         self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])
84: 
85:     def completion(self, tid, mode='REVALIDATED', **overrides):
86:         t=self.s['tasks'][tid]
87:         data=dict(task_id=tid,attempt=len(t['attempts']),inputs=t['inputs'],
88:                   outputs=f.snapshots(self.s,t['outputs']),mode=mode,checked_by='fixture-owner',method='controlled semantic inspection')
89:         data.update(overrides)
90:         self.artifact('acceptance',json.dumps(data),kind='evidence')
91:         return {'status':'COMPLETE','scope':'controlled work','gaps':[],'unresolved':[],
92:                 'next_action':'readiness','evidence':t['outputs'],
93:                 'acceptance':{'evidence':f.snapshots(self.s,['acceptance'])}}
94: 
95:     def reject_atomic(self, action):
96:         f.atomic_write(self.root/'project-state.json',self.s)
97:         before=(self.root/'project-state.json').read_bytes()
98:         with self.assertRaises(f.ContractError): f.apply(self.root,action,self.s['revision'])
99:         self.assertEqual(before,(self.root/'project-state.json').read_bytes())
100:         self.assertFalse(f.validate(f.load(self.root),self.root))
101:         f.gates(f.load(self.root),self.root);f.resume(f.load(self.root),self.root)
131:     def test_F79_completed_receipt_supersession_preserves_history_but_reports_stale(self):
132:         self.artifact('research');tid=self.task();f.start(self.s,self.root,tid)
133:         f.finish(self.s,self.root,tid,self.completion(tid))
134:         old=copy.deepcopy(self.s['tasks'][tid])
135:         self.artifact('unrelated','unrelated',kind='evidence')
136:         self.assertEqual([],f.resume(self.s,self.root)['stale_tasks'])
137:         self.artifact('acceptance','{}',kind='evidence')
138:         self.assertEqual([tid],f.resume(self.s,self.root)['stale_tasks'])
139:         self.assertEqual(old,self.s['tasks'][tid])
140:         self.assertFalse(f.validate(self.s,self.root))
141: 
142:     def replacement(self, tid, new_id):
143:         t=copy.deepcopy(self.s['tasks'][tid]);t.update(id=new_id,replaces=tid,replacement_reason='current scope, same work',inputs=f.snapshots(self.s,['brief']))
144:         f.add_task(self.s,self.root,t);return new_id
145: 
146:     def test_F78_retirement_replacement_keeps_attempts_outputs_budget(self):
147:         tid=self.task();f.start(self.s,self.root,tid);self.artifact('research',status='PARTIAL');self.partial(tid)
148:         history=copy.deepcopy(self.s['tasks'][tid]['attempts']);self.change_brief()
149:         self.assertEqual('RETIRE_OR_REPLAN_TASK',f.resume(self.s,self.root)['action'])
150:         f.retire(self.s,self.root,tid,'scope stale; retain old work')
151:         new=self.replacement(tid,'T2');self.assertEqual(100,self.s['budget']['reserved_seconds'])
152:         f.start(self.s,self.root,new);self.partial(new)
153:         self.assertEqual(200,self.s['budget']['reserved_seconds'])
154:         self.assertEqual(history,self.s['tasks'][tid]['attempts'])
155:         with self.assertRaises(f.ContractError):f.start(self.s,self.root,new)
156:         f.retire(self.s,self.root,new,'lineage exhausted')
157:         with self.assertRaises(f.ContractError):self.replacement(new,'T3')
158:         with self.assertRaises(f.ContractError):self.task('RESET')
159:         self.assertEqual(200,self.s['budget']['reserved_seconds'])
160: 
161:     def test_F78_running_retirement_rejected_and_pending_replacement_allowed(self):
162:         tid=self.task();f.start(self.s,self.root,tid)
163:         self.reject_atomic({'op':'retire','task_id':tid,'reason':'unknown side effects'})
164:         self.assertEqual('RECONCILE_RUNNING_TASK',f.resume(self.s,self.root)['action'])
165:         self.partial(tid);f.retire(self.s,self.root,tid,'reconciled partial')
166:         with self.assertRaises(f.ContractError):f.retire(self.s,self.root,tid,'again')
167:         new=self.replacement(tid,'T2')
168:         self.assertEqual('CONTINUE_PARTIAL',f.resume(self.s,self.root)['action'])
169:         with self.assertRaises(f.ContractError):self.replacement(tid,'T3')
170:         self.assertEqual('PENDING',self.s['tasks'][new]['status'])
197:     def test_F80_valid_legal_human_and_schema1_fails_closed(self):
198:         self.ready();d=self.s['evidence'][0]['details']
199:         d['legal']={'applicable':True,'geography':'fixture locale','period':'fixture period','model':'fixture model','official_locator':'fixture only','scope_checked':True}
200:         self.assess('G5',['final'],kind='human_acceptance',actor_id='user',details={'decision':'accepted','external_reference':'synthetic human fixture only'})
201:         self.assertEqual('PASS',f.gates(self.s,self.root)['G5'])
202:         self.s['schema_version']=1
203:         f.atomic_write(self.root/'project-state.json',self.s);before=(self.root/'project-state.json').read_bytes()
204:         self.assertEqual('BLOCKED',f.resume(self.s,self.root)['status'])
205:         with self.assertRaises(f.ContractError):f.apply(self.root,{'op':'transition','stage':'research','reason':'begin'},0)
206:         self.assertEqual(before,(self.root/'project-state.json').read_bytes())
207: 
208:     def test_F81_central_partial_and_scoped_peripheral_gap(self):
209:         self.ready('G1');d=self.s['evidence'][0]['details']
210:         for status in ['PARTIAL','UNSUPPORTED','NOT_APPLICABLE']:
211:             d['coverage'][0]['status']=status;self.assertEqual('HOLD',f.gates(self.s,self.root)['G1'])
212:         d['coverage'][0]['status']='COVERED'
213:         c=copy.deepcopy(d['coverage'][0]);c.update(central=False,status='UNSUPPORTED',gap='No verified peripheral evidence',implication='Exclude peripheral claim')
214:         d['coverage'].append(c);self.assertEqual('PASS',f.gates(self.s,self.root)['G1'])
215: 
216:     def review_finding(self, **kw):
217:         r=next(r for r in self.s['evidence'] if r['gate']=='G3')
218:         finding={'id':'REVIEW-1','severity':'Critical','confirmed':True,'material_hold':False,'affected':['draft','final'],
219:                  'summary':'fixture chronology contradiction','locator':'paragraph 1'}
220:         finding.update(kw);r['details']['findings']=[finding]
221:         return finding,r
222: 
223:     def canonical(self,finding,review):
224:         c=copy.deepcopy(finding);c.update(disposition='acknowledged',resolution=None,origins=[{review['report']:review['report_input']}])
225:         f.record_finding(self.s,self.root,c);return c
226: 
227:     def test_F82_critical_or_material_hold_transfer_and_current_resolution(self):
228:         for fields in [{},{'severity':'Major','confirmed':False,'material_hold':True}]:
229:             with self.subTest(fields=fields):
230:                 self.setUp();self.ready();finding,r=self.review_finding(**fields)
231:                 self.assertNotEqual('PASS',f.gates(self.s,self.root)['G3'])
232:                 c=self.canonical(finding,r)
233:                 self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
234:                 self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
235:                 self.artifact('resolution',kind='evidence')
236:                 c.update(disposition='resolved',resolution={'changed_or_removed_claim':'fixture corrected scope','evidence':f.snapshots(self.s,['resolution']),
237:                         'rechecked':f.snapshots(self.s,['draft','final'])})
238:                 f.record_finding(self.s,self.root,c)
239:                 self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
240:                 self.artifact('unrelated',kind='evidence');self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
241:                 self.artifact('resolution','changed verification',kind='evidence')
242:                 self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
243:                 self.assertEqual('acknowledged',self.s['findings'][0]['history'][0]['disposition'])
244: 
245:     def test_F82_new_review_cannot_erase_old_unresolved_finding(self):
246:         self.ready();finding,r=self.review_finding();self.canonical(finding,r)
247:         self.artifact('new-review',kind='evidence');latest=copy.deepcopy(r);latest.update(report='new-review');latest['details']['findings']=[]
248:         f.add_evidence(self.s,self.root,latest)
249:         self.assertEqual('PASS',f.gates(self.s,self.root)['G3'])
250:         self.assertEqual('HOLD',f.gates(self.s,self.root)['G4'])
251:         self.s['findings']=[]
252:         self.assertNotEqual('PASS',f.gates(self.s,self.root)['G4'])
253: 
254:     def test_F82_minor_not_global_blocker_duplicates_conflicts_rejected(self):
255:         self.ready();finding,r=self.review_finding(severity='Minor',confirmed=False)
256:         self.assertEqual('PASS',f.gates(self.s,self.root)['G4'])
257:         duplicate=copy.deepcopy(r);duplicate['details']['findings'].append(finding)
258:         self.reject_atomic({'op':'evidence','record':duplicate})
259:         c=self.canonical(finding,r)
260:         self.reject_atomic({'op':'finding','record':c})
261:         changed=copy.deepcopy(c);changed['severity']='Major'
262:         self.reject_atomic({'op':'finding','record':changed})
263:         lost=copy.deepcopy(c);lost['origins']=[]
264:         self.reject_atomic({'op':'finding','record':lost})
265:         changed=copy.deepcopy(r);changed['details']['findings'][0]['severity']='Major'
266:         self.reject_atomic({'op':'evidence','record':changed})
267: 
268: 

===== END FILE =====


===== FILE tests/phase03/test_closure_hardening.py SECTION FULL SHA256 d14d9074db6cdb086fa286646058ed707da0018767b141259eb3448bee79d66a =====
"""Contract-derived regressions for independent full-foundation review findings."""
import copy
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest import mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'foundation'))
import test_state as helpers
f=helpers.f

class ClosureTests(unittest.TestCase):
    setUp=helpers.FoundationTests.setUp
    artifact=helpers.FoundationTests.artifact
    task=helpers.FoundationTests.task
    ready=helpers.FoundationTests.ready
    assess=helpers.FoundationTests.assess

    def test_init_excludes_other_init_until_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); reached=threading.Event(); release=threading.Event(); errors=[]
            original=f.need
            def pause(condition,message):
                original(condition,message)
                if message=='refusing to overwrite project' and threading.current_thread().name=='init-A':
                    reached.set()
                    if not release.wait(5): raise RuntimeError('test synchronization timeout')
            def first():
                try:f.initialize(root,'A','first')
                except Exception as e:errors.append(e)
            with mock.patch.object(f,'need',side_effect=pause):
                thread=threading.Thread(target=first,name='init-A');thread.start()
                try:
                    self.assertTrue(reached.wait(5))
                    # A has passed the empty-root check, before any brief/state write.
                    with self.assertRaises(f.ContractError):f.initialize(root,'B','second')
                finally:release.set();thread.join(5)
            self.assertFalse(errors);self.assertFalse(thread.is_alive());self.assertEqual('A',f.load(root)['project_id'])

    def test_init_respects_existing_apply_lock(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/'.foundation.lock').write_text('another live coordinator')
            with self.assertRaises(f.ContractError):f.initialize(root,'B','second')
            self.assertFalse((root/'brief.json').exists());self.assertFalse((root/'project-state.json').exists())
            self.assertEqual('another live coordinator',(root/'.foundation.lock').read_text())

    def test_numeric_task_identity_rejected_before_roundtrip(self):
        with self.assertRaises(f.ContractError):self.task(task_id=1)
        self.assertEqual({},self.s['tasks'])

    def test_validation_rejects_nonstring_task_identity(self):
        self.task();t=self.s['tasks'].pop('T1');t['id']=1;self.s['tasks'][1]=t
        self.assertTrue(f.validate(self.s,self.root))

    def test_new_reviewer_output_cannot_later_become_script(self):
        self.artifact('draft',kind='script',status='FROZEN')
        self.task();t=copy.deepcopy(self.s['tasks'].pop('T1'))
        t.update(role='A2',actor='critic',permissions='read-only',writes=['review-output'],outputs=['review-output'],
                 inputs=f.snapshots(self.s,['brief','draft']),context=f.context_for('A2',self.s['artifacts']['draft']['path']))
        f.add_task(self.s,self.root,t);f.start(self.s,self.root,'T1')
        with self.assertRaises(f.ContractError):self.artifact('review-output',kind='script',status='FROZEN',owner='critic')
        self.assertNotIn('review-output',self.s['artifacts'])
        self.artifact('review-output',kind='evidence',owner='critic')
        self.assertEqual([],f.validate(self.s,self.root))
        self.s['artifacts']['review-output']['kind']='script'
        self.assertTrue(f.validate(self.s,self.root))

    def test_gate_report_requires_evidence_kind(self):
        self.ready('G1');r=copy.deepcopy(self.s['evidence'][-1]);r['report']='brief'
        with self.assertRaises(f.ContractError):f.add_evidence(self.s,self.root,r)
        r['report_input']=f.snapshots(self.s,['brief'])['brief'];self.s['evidence'].append(r)
        self.assertTrue(f.validate(self.s,self.root));self.assertNotEqual('PASS',f.gates(self.s,self.root)['G1'])

    def test_resolved_git_alias_is_not_an_artifact(self):
        (self.root/'.git').mkdir();(self.root/'.git'/'config').write_text('not a secret fixture')
        (self.root/'metadata').symlink_to(self.root/'.git',target_is_directory=True)
        with self.assertRaises(f.ContractError):f.register(self.s,self.root,'alias','metadata/config','other','author')
        self.assertNotIn('alias',self.s['artifacts'])

    def test_git_directory_itself_symlinked_is_excluded(self):
        (self.root/'git-data').mkdir();(self.root/'git-data'/'config').write_text('metadata fixture')
        (self.root/'.git').symlink_to(self.root/'git-data',target_is_directory=True)
        (self.root/'metadata').symlink_to(self.root/'.git',target_is_directory=True)
        with self.assertRaises(f.ContractError):f.register(self.s,self.root,'alias','metadata/config','other','author')
        self.assertNotIn('alias',self.s['artifacts'])

if __name__=='__main__':unittest.main()

===== END FILE =====


===== FILE validations/final-acceptance/verification-results.json SECTION FULL SHA256 378654661455ba2fe3d61e45144b827602dd6b02cb27eb8c81788d362ebcf173 =====
{
  "date": "2026-12-01",
  "baseline": "d74f63ea5c00f760d87d483c30625b0906a0be11",
  "environment": {
    "python": "3.9.13 (main, Jun 22 2025, 18:09:46) \n[Clang 16.0.0 (clang-1600.0.26.3)]",
    "executable": "/Users/trankhanh/.pyenv/versions/3.9.13/bin/python3"
  },
  "commands": [
    {
      "id": "foundation",
      "command": [
        "python3",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests/foundation",
        "-p",
        "test_*.py",
        "-v"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "duration_seconds": 1.084,
      "test_methods_run": 62,
      "status": "CURRENT RUN PASS",
      "stdout": "",
      "stderr": "test_F77_existing_output_and_old_acceptance_are_not_current_work (test_hardening.HardeningTests) ... ok\ntest_F77_produced_and_reused_with_current_acceptance (test_hardening.HardeningTests) ... ok\ntest_F77_snapshot_changes_invalidate_acceptance (test_hardening.HardeningTests) ... ok\ntest_F77_wrong_task_old_attempt_and_unchanged_production (test_hardening.HardeningTests) ... ok\ntest_F78_exhausted_partial_not_offered_as_startable (test_hardening.HardeningTests) ... ok\ntest_F78_positive_but_insufficient_budget_detected_before_dispatch (test_hardening.HardeningTests) ... ok\ntest_F78_retirement_replacement_keeps_attempts_outputs_budget (test_hardening.HardeningTests) ... ok\ntest_F78_running_retirement_rejected_and_pending_replacement_allowed (test_hardening.HardeningTests) ... ok\ntest_F78_stale_pending_not_offered_as_startable (test_hardening.HardeningTests) ... ok\ntest_F79_completed_receipt_supersession_preserves_history_but_reports_stale (test_hardening.HardeningTests) ... ok\ntest_F79_execution_receipt_supersession_requires_new_assessment (test_hardening.HardeningTests) ... ok\ntest_F80_bad_execution_receipt_rejected_before_commit (test_hardening.HardeningTests) ... ok\ntest_F80_malformed_completion_and_resolution_never_commit (test_hardening.HardeningTests) ... ok\ntest_F80_malformed_gate_details_never_commit (test_hardening.HardeningTests) ... ok\ntest_F80_valid_legal_human_and_schema1_fails_closed (test_hardening.HardeningTests) ... ok\ntest_F81_all_noncentral_is_not_research_readiness (test_hardening.HardeningTests) ... ok\ntest_F81_central_partial_and_scoped_peripheral_gap (test_hardening.HardeningTests) ... ok\ntest_F82_critical_or_material_hold_transfer_and_current_resolution (test_hardening.HardeningTests) ... ok\ntest_F82_minor_not_global_blocker_duplicates_conflicts_rejected (test_hardening.HardeningTests) ... ok\ntest_F82_new_review_cannot_erase_old_unresolved_finding (test_hardening.HardeningTests) ... ok\ntest_F82_review_critical_cannot_disappear_in_handoff (test_hardening.HardeningTests) ... ok\ntest_HR1_historical_G2_survives_genre_change_then_requires_recheck (test_hardening.HardeningTests) ... ok\ntest_HR2_malformed_acceptance_never_persists_on_partial_paths (test_hardening.HardeningTests) ... ok\ntest_FND004_initial_valid (test_state.FoundationTests) ... ok\ntest_FND005_cannot_jump_to_accepted (test_state.FoundationTests) ... ok\ntest_FND006_stale_draft_hash (test_state.FoundationTests) ... ok\ntest_FND007_missing_file (test_state.FoundationTests) ... ok\ntest_FND008_financial_selective (test_state.FoundationTests) ... ok\ntest_FND009_typo_preserves_research_but_review_not_reused (test_state.FoundationTests) ... ok\ntest_FND010_critical_blocks (test_state.FoundationTests) ... ok\ntest_FND011_disclosed_hold_blocks (test_state.FoundationTests) ... ok\ntest_FND012_resolution_requires_current_recheck (test_state.FoundationTests) ... ok\ntest_FND013_no_human_acceptance (test_state.FoundationTests) ... ok\ntest_FND014_self_review_rejected (test_state.FoundationTests) ... ok\ntest_FND015_research_context_excludes_corpus (test_state.FoundationTests) ... ok\ntest_FND016_critic_needs_actual_full_script (test_state.FoundationTests) ... ok\ntest_FND018_ownership_conflict (test_state.FoundationTests) ... ok\ntest_FND019_partial_recovery_and_budget_preserved (test_state.FoundationTests) ... ok\ntest_FND020_acknowledgement_not_complete (test_state.FoundationTests) ... ok\ntest_FND021_reservation_not_reset_by_retry (test_state.FoundationTests) ... ok\ntest_FND022_unavailable_reviewer_not_self_fallback (test_state.FoundationTests) ... ok\ntest_FND023_interrupted_active_reconciles (test_state.FoundationTests) ... ok\ntest_FND024_corrupt_json_not_overwritten (test_state.FoundationTests) ... ok\ntest_atomic_failure_preserves_state (test_state.FoundationTests) ... ok\ntest_complete_requires_nonempty_scope_and_acceptance (test_state.FoundationTests) ... ok\ntest_declared_duration_is_not_default (test_state.FoundationTests) ... ok\ntest_fixture_verdict_rejected_in_live_project (test_state.FoundationTests) ... ok\ntest_g4_stale_unrelated_work_does_not_block_current_final (test_state.FoundationTests) ... ok\ntest_init_does_not_overwrite (test_state.FoundationTests) ... ok\ntest_invalid_evidence_shape_fail_closed (test_state.FoundationTests) ... ok\ntest_lite_does_not_bypass_eight_or_coverage (test_state.FoundationTests) ... ok\ntest_path_and_schema_fail_closed (test_state.FoundationTests) ... ok\ntest_resume_reopens_failed_prerequisite_before_human_acceptance (test_state.FoundationTests) ... ok\ntest_resume_reports_superseded_completed_task_without_rewriting_history (test_state.FoundationTests) ... ok\ntest_resume_uses_ready_gate_not_stale_checkpoint_label (test_state.FoundationTests) ... ok\ntest_review_R1_stale_latest_hold_never_revives_old_pass (test_state.FoundationTests) ... ok\ntest_review_R2_actual_draft_owner_cannot_self_review (test_state.FoundationTests) ... ok\ntest_review_R3_gate_artifact_kind_enforced (test_state.FoundationTests) ... ok\ntest_review_R3_kind_identity_cannot_silently_change (test_state.FoundationTests) ... ok\ntest_review_R4_malformed_resolution_is_rejected_without_write (test_state.FoundationTests) ... ok\ntest_stale_writer_and_existing_lock (test_state.FoundationTests) ... ok\ntest_two_concurrent_writers_cannot_both_commit (test_state.FoundationTests) ... ok\n\n----------------------------------------------------------------------\nRan 62 tests in 0.966s\n\nOK\n",
      "scope": "synthetic deterministic mechanics",
      "limitations": "No literary, source-truth, live dispatch or human validation."
    },
    {
      "id": "editorial-integrity",
      "command": [
        "python3",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests/editorial",
        "-p",
        "test_*.py",
        "-v"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "duration_seconds": 0.461,
      "test_methods_run": 17,
      "status": "CURRENT RUN PASS",
      "stdout": "",
      "stderr": "test_caller_decimal_context_cannot_change_result (test_contract.LedgerContractTests) ... ok\ntest_cli_exit_status_and_never_rewrites_input (test_contract.LedgerContractTests) ... ok\ntest_decimal_arithmetic_matches_integer_cents (test_contract.LedgerContractTests) ... ok\ntest_deep_json_returns_blocked_without_traceback (test_contract.LedgerContractTests) ... ok\ntest_strict_shapes_precision_and_unknown_inputs (test_contract.LedgerContractTests) ... ok\ntest_zero_and_upper_precision_no_rounding (test_contract.LedgerContractTests) ... ok\ntest_current_primary_G2_requires_primary_fields_even_when_fresh (test_integration.EditorialIntegrationTests) ... ok\ntest_missing_whole_read_and_author_identity_cannot_grant_review (test_integration.EditorialIntegrationTests) ... ok\ntest_review_handoff_resolution_current_final_and_human_pending (test_integration.EditorialIntegrationTests) ... ok\ntest_advance_is_obligation_not_earned_revenue (test_integrity.IntegrityTests) ... ok\ntest_cannot_collect_or_earn_more_than_obligation (test_integrity.IntegrityTests) ... ok\ntest_duplicate_or_reverse_chronology_rejected (test_integrity.IntegrityTests) ... ok\ntest_invalid_inputs_rejected_and_untouched (test_integrity.IntegrityTests) ... ok\ntest_owner_draw_and_equipment_are_not_operating_expense (test_integrity.IntegrityTests) ... ok\ntest_profit_is_not_cash_and_owner_labor_unknown (test_integrity.IntegrityTests) ... ok\ntest_same_totals_different_timing (test_integrity.IntegrityTests) ... ok\ntest_valid_full_flows_and_labor_scoped (test_integrity.IntegrityTests) ... ok\n\n----------------------------------------------------------------------\nRan 17 tests in 0.366s\n\nOK\n",
      "scope": "synthetic deterministic mechanics",
      "limitations": "No literary, source-truth, live dispatch or human validation."
    },
    {
      "id": "closure",
      "command": [
        "python3",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests/phase03",
        "-p",
        "test_*.py",
        "-v"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "duration_seconds": 0.096,
      "test_methods_run": 8,
      "status": "CURRENT RUN PASS",
      "stdout": "",
      "stderr": "test_gate_report_requires_evidence_kind (test_closure_hardening.ClosureTests) ... ok\ntest_git_directory_itself_symlinked_is_excluded (test_closure_hardening.ClosureTests) ... ok\ntest_init_excludes_other_init_until_commit (test_closure_hardening.ClosureTests) ... ok\ntest_init_respects_existing_apply_lock (test_closure_hardening.ClosureTests) ... ok\ntest_new_reviewer_output_cannot_later_become_script (test_closure_hardening.ClosureTests) ... ok\ntest_numeric_task_identity_rejected_before_roundtrip (test_closure_hardening.ClosureTests) ... ok\ntest_resolved_git_alias_is_not_an_artifact (test_closure_hardening.ClosureTests) ... ok\ntest_validation_rejects_nonstring_task_identity (test_closure_hardening.ClosureTests) ... ok\n\n----------------------------------------------------------------------\nRan 8 tests in 0.022s\n\nOK\n",
      "scope": "synthetic deterministic mechanics",
      "limitations": "No literary, source-truth, live dispatch or human validation."
    },
    {
      "id": "phase04",
      "command": [
        "python3",
        "validations/phase-04/verify-completion.py"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "duration_seconds": 0.319,
      "test_methods_run": null,
      "status": "CURRENT RUN PASS",
      "stdout": "{\n  \"status\": \"PASS\",\n  \"errors\": [],\n  \"projects\": [\n    {\n      \"project\": \"FLAGSHIP-008\",\n      \"draft_sha256\": \"36deb52c1a79221dba3b1cf3b1ed38e87555ad74ef0ddbe7658f96655275425e\",\n      \"final_sha256\": \"72582026500cb48223fc700427907b9feb2e2e7a4713e824786064b0e6bd6287\",\n      \"draft_units\": 8427,\n      \"final_units\": 7290,\n      \"whole_file_estimate_minutes\": [\n        29.16,\n        34.71\n      ],\n      \"chapters\": 8\n    },\n    {\n      \"project\": \"FLAGSHIP-009\",\n      \"draft_sha256\": \"19c35010753aa3c537bff1246fb931cd55f3a776ab5402be2423dee70218064b\",\n      \"final_sha256\": \"e2aa86878489881f724ee17cd7edb07f40f37f097b136479e3cf67aa1f0c8a5e\",\n      \"draft_units\": 8101,\n      \"final_units\": 6894,\n      \"whole_file_estimate_minutes\": [\n        27.58,\n        32.83\n      ],\n      \"chapters\": 8\n    },\n    {\n      \"project\": \"FLAGSHIP-010\",\n      \"draft_sha256\": \"8deab37d87e45c134d2886dd6ec35da1d6bf226068a2f92df1c7dad3104f1339\",\n      \"final_sha256\": \"98af2e7e8412868b5c0f52d5c3a442c12616f35007e64481c91521bafe73a873\",\n      \"draft_units\": 6470,\n      \"final_units\": 6576,\n      \"whole_file_estimate_minutes\": [\n        26.3,\n        31.31\n      ],\n      \"chapters\": 8\n    }\n  ],\n  \"protected_baseline\": {\n    \"ref\": \"4693cd0\",\n    \"unchanged_files\": 666,\n    \"authorized_existing_edits\": [\n      \"AGENTS.md\",\n      \"skills/narrative-editorial-review/SKILL.md\",\n      \"skills/narrative-industry-research/SKILL.md\",\n      \"skills/narrative-journey-writing/SKILL.md\",\n      \"studio/README.md\",\n      \"studio/intake-and-context.md\"\n    ],\n    \"unexpected_changes\": []\n  }\n}\n",
      "stderr": "",
      "scope": "current Phase04 artifact and ledger verification",
      "limitations": "No literary, source-truth, live dispatch or human validation."
    },
    {
      "id": "walkthrough",
      "command": [
        "python3",
        "tests/foundation/walkthrough.py",
        "/private/tmp/narrative-final-acceptance-walkthrough"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "duration_seconds": 0.463,
      "test_methods_run": null,
      "status": "CURRENT RUN PASS",
      "stdout": "{\n  \"mode\": \"synthetic\",\n  \"result\": \"PASS_CONTRACT_WALKTHROUGH\",\n  \"not_claimed\": \"No actual source/editorial/human validation\",\n  \"trace\": [\n    {\n      \"step\": \"intake_and_profile\",\n      \"revision\": 0,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 1200,\n        \"gates\": {\n          \"G1\": \"PENDING\",\n          \"G2\": \"PENDING\",\n          \"G3\": \"PENDING\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"intake\",\n          \"reason\": \"initialized; no writing capability claimed\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"CONFIRM_SCOPE_OR_PLAN_RESEARCH\"\n      }\n    },\n    {\n      \"step\": \"interrupted_running_task_requires_reconcile\",\n      \"revision\": 4,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 1100,\n        \"gates\": {\n          \"G1\": \"PENDING\",\n          \"G2\": \"PENDING\",\n          \"G3\": \"PENDING\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"research\",\n          \"reason\": \"Begin synthetic research contract\"\n        },\n        \"partial_artifacts\": [\n          \"research\"\n        ],\n        \"stale_tasks\": [],\n        \"action\": \"RECONCILE_RUNNING_TASK\",\n        \"tasks\": [\n          \"research\"\n        ]\n      }\n    },\n    {\n      \"step\": \"partial_recovery_preserves_work\",\n      \"revision\": 5,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 1100,\n        \"gates\": {\n          \"G1\": \"PENDING\",\n          \"G2\": \"PENDING\",\n          \"G3\": \"PENDING\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"research\",\n          \"reason\": \"Begin synthetic research contract\"\n        },\n        \"partial_artifacts\": [\n          \"research\"\n        ],\n        \"stale_tasks\": [],\n        \"action\": \"CONTINUE_PARTIAL\",\n        \"tasks\": [\n          \"research\"\n        ]\n      }\n    },\n    {\n      \"step\": \"stale_partial_requires_retirement\",\n      \"revision\": 6,\n      \"resume\": {\n        \"status\": \"BLOCKED\",\n        \"remaining_seconds\": 1100,\n        \"gates\": {\n          \"G1\": \"PENDING\",\n          \"G2\": \"PENDING\",\n          \"G3\": \"PENDING\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"research\",\n          \"reason\": \"Begin synthetic research contract\"\n        },\n        \"partial_artifacts\": [\n          \"research\"\n        ],\n        \"stale_tasks\": [],\n        \"action\": \"RETIRE_OR_REPLAN_TASK\",\n        \"tasks\": [\n          \"research\"\n        ],\n        \"reasons\": {\n          \"research\": \"task inputs stale/missing\"\n        },\n        \"startable_tasks\": [],\n        \"recovery\": \"Retire with reason; preserve attempts/reservations. Replacement requires current inputs and remaining lineage attempts.\"\n      }\n    },\n    {\n      \"step\": \"replacement_current_acceptance_preserves_budget\",\n      \"revision\": 12,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 1000,\n        \"gates\": {\n          \"G1\": \"PENDING\",\n          \"G2\": \"PENDING\",\n          \"G3\": \"PENDING\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"research\",\n          \"reason\": \"Begin synthetic research contract\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"COMPLETE_RESEARCH_READINESS\"\n      }\n    },\n    {\n      \"step\": \"execution_receipt_supersession_invalidates_G3\",\n      \"revision\": 33,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 800,\n        \"gates\": {\n          \"G1\": \"PASS\",\n          \"G2\": \"PASS\",\n          \"G3\": \"HOLD\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"review\",\n          \"reason\": \"Actual short synthetic draft frozen\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"OBTAIN_INDEPENDENT_REVIEW\"\n      }\n    },\n    {\n      \"step\": \"disclosure_does_not_release_hold\",\n      \"revision\": 40,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 800,\n        \"gates\": {\n          \"G1\": \"PASS\",\n          \"G2\": \"PASS\",\n          \"G3\": \"PASS\",\n          \"G4\": \"HOLD\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"final_integrity\",\n          \"reason\": \"Final exists, assessment not acceptance\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"RECHECK_FINAL_INTEGRITY\"\n      }\n    },\n    {\n      \"step\": \"old_integrity_receipt_stale_after_version_change\",\n      \"revision\": 41,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 800,\n        \"gates\": {\n          \"G1\": \"PASS\",\n          \"G2\": \"PASS\",\n          \"G3\": \"PASS\",\n          \"G4\": \"PENDING\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"final_integrity\",\n          \"reason\": \"Final exists, assessment not acceptance\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"RECHECK_FINAL_INTEGRITY\"\n      }\n    },\n    {\n      \"step\": \"stop_with_G5_pending\",\n      \"revision\": 45,\n      \"resume\": {\n        \"status\": \"PENDING\",\n        \"remaining_seconds\": 800,\n        \"gates\": {\n          \"G1\": \"PASS\",\n          \"G2\": \"PASS\",\n          \"G3\": \"PASS\",\n          \"G4\": \"PASS\",\n          \"G5\": \"PENDING\"\n        },\n        \"checkpoint\": {\n          \"stage\": \"human_acceptance\",\n          \"reason\": \"Fixture internal readiness only; no human receipt\"\n        },\n        \"partial_artifacts\": [],\n        \"stale_tasks\": [],\n        \"action\": \"AWAIT_DESIGNATED_HUMAN\"\n      }\n    }\n  ],\n  \"final_state_sha256\": \"8a52a755fd14debe88e345f1c91eb2bbf4e4df6045a890d50982f302208fe168\",\n  \"artifact_hashes\": {\n    \"brief-v2.md\": \"75895d7bb67656e4b9be64b8ee2b1e7819e17347fd361b2abc68c779fe80aad8\",\n    \"research-v2.md\": \"70407f6115291796115fb4f1be150ac680386f65f695f71a08b1e755abf62876\",\n    \"acceptance-research-current-v1.md\": \"4c5a28126a2da88b2eb5e5b20be255dd348c342046bcc52a56828b611442df07\",\n    \"review-G1-v1.md\": \"8eb4804bb8ee954093e52ca810882b2a93ce71a30f17fdf41cd4dcc58769fbd8\",\n    \"architecture-v1.md\": \"2674578f9ac332b3035e8462f47495fb377fd5715bc057ffeea26052b2b9cc56\",\n    \"acceptance-architecture-v1.md\": \"d54d18ed70633f58ab752c9f008561ccaa49d2dd9d02383cb8ae412899a3ebad\",\n    \"review-G2-v1.md\": \"ac4560b9ab4a628a747b621ba44a84ced7980211368ca3bf6a40f834eb84f3ce\",\n    \"draft-v1.md\": \"1916a31147d05935b96cef3bf53a84ed6b3fe9a40b299e8b58ffbad88df4ca70\",\n    \"review-G3-v1.md\": \"73d14b391aedbead84c946bb27ede13c3adc7b6fd052fa9f1f66ca6c89c8c5a2\",\n    \"acceptance-critique-v1.md\": \"ca80dd043760c7142d7425d1b3e1a894ec0b81563b818b57c3b9285981c30bf7\",\n    \"execution-G3-v2.md\": \"63a0fae6627d40624ed60a325190b9f52edc15cc2f4847f3fa4235dc4dc8f51e\",\n    \"final-v2.md\": \"e4b2bfd214303c9fed5686c3ceb94bffdd32ad31bacc86ff3c9bfb066c7e0f66\",\n    \"review-G4-v2.md\": \"e75880ed413dfcd9e61f7193dcb2d34cf799c29732329d47e2736ed2e5b44391\"\n  },\n  \"stage\": \"human_acceptance\",\n  \"gates\": {\n    \"G1\": \"PASS\",\n    \"G2\": \"PASS\",\n    \"G3\": \"PASS\",\n    \"G4\": \"PASS\",\n    \"G5\": \"PENDING\"\n  },\n  \"reserved_seconds\": 400\n}\n",
      "stderr": "",
      "scope": "synthetic deterministic mechanics",
      "limitations": "No literary, source-truth, live dispatch or human validation."
    },
    {
      "id": "native-pilot",
      "command": [
        "python3",
        "projects/PILOT-003-01/verify-ledger.py"
      ],
      "cwd": "repository root",
      "exit_code": 0,
      "expected_exit": 0,
      "duration_seconds": 0.032,
      "test_methods_run": null,
      "status": "CURRENT RUN PASS",
      "stdout": "{\n  \"input\": \"ledger-v2.json\",\n  \"sha256\": \"2de337be306fbbc144b71afd93ccff364d2950d1ac1d479b8e5f4a63e712c9f8\",\n  \"simulation\": true,\n  \"result\": \"PASS\",\n  \"checks\": [\n    {\n      \"check\": \"savings split\",\n      \"computed\": \"60\",\n      \"declared\": \"60\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"setup cash\",\n      \"computed\": \"14\",\n      \"declared\": \"14\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P1 opening continuity\",\n      \"computed\": \"14\",\n      \"declared\": \"14\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P1 ending cash\",\n      \"computed\": \"12\",\n      \"declared\": \"12\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P2 opening continuity\",\n      \"computed\": \"12\",\n      \"declared\": \"12\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P2 ending cash\",\n      \"computed\": \"20.30\",\n      \"declared\": \"20.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P3 opening continuity\",\n      \"computed\": \"20.3\",\n      \"declared\": \"20.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P3 ending cash\",\n      \"computed\": \"20.3\",\n      \"declared\": \"20.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P4 opening continuity\",\n      \"computed\": \"20.3\",\n      \"declared\": \"20.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P4 ending cash\",\n      \"computed\": \"25.3\",\n      \"declared\": \"25.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P5 opening continuity\",\n      \"computed\": \"25.3\",\n      \"declared\": \"25.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P5 ending cash\",\n      \"computed\": \"18.3\",\n      \"declared\": \"18.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"service total\",\n      \"computed\": \"234\",\n      \"declared\": \"234\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"goods total\",\n      \"computed\": \"5.9\",\n      \"declared\": \"5.9\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"operating cost\",\n      \"computed\": \"146\",\n      \"declared\": \"146\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"three trial units sold/no remainder\",\n      \"computed\": \"0\",\n      \"declared\": \"0\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"trial net\",\n      \"computed\": \"0.30\",\n      \"declared\": \"0.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P2 trial receipts\",\n      \"computed\": \"0.9\",\n      \"declared\": \"0.9\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P2 trial purchase\",\n      \"computed\": \"0.45\",\n      \"declared\": \"0.45\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P2 trial material\",\n      \"computed\": \"0.15\",\n      \"declared\": \"0.15\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"forty unit reconciliation\",\n      \"computed\": \"40\",\n      \"declared\": \"40\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"forty lot receipts\",\n      \"computed\": \"5\",\n      \"declared\": \"5\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"forty lot cash loss\",\n      \"computed\": \"2\",\n      \"declared\": \"2\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"all owned goods receipts\",\n      \"computed\": \"5.9\",\n      \"declared\": \"5.9\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"all owned goods outlay\",\n      \"computed\": \"7.60\",\n      \"declared\": \"7.60\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P3 inventory at purchase cost\",\n      \"computed\": \"4.20\",\n      \"declared\": \"4.2\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"P4 inventory exhausted\",\n      \"computed\": \"0\",\n      \"declared\": \"0\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"cash operating surplus before setup/equipment/owner labor\",\n      \"computed\": \"86.30\",\n      \"declared\": \"86.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"whole journey closing cash\",\n      \"computed\": \"18.30\",\n      \"declared\": \"18.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"last period closing cash\",\n      \"computed\": \"18.3\",\n      \"declared\": \"18.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"cash increase since setup\",\n      \"computed\": \"4.3\",\n      \"declared\": \"4.3\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"equipment historical cost\",\n      \"computed\": \"20\",\n      \"declared\": \"20\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"owner withdrawals\",\n      \"computed\": \"78\",\n      \"declared\": \"78\",\n      \"pass\": true\n    },\n    {\n      \"check\": \"personal reserve whole period\",\n      \"computed\": \"17\",\n      \"declared\": \"17\",\n      \"pass\": true\n    }\n  ],\n  \"limits\": [\n    \"Native arithmetic only; author implementation, independent auditor checked predecessor by hand\",\n    \"No monthly personal reserve or daily business liquidity established\",\n    \"No real prices, economic profit, depreciation, source truth, legal compliance or human outcome verified\"\n  ]\n}\n",
      "stderr": "",
      "scope": "native declared arithmetic",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "negative-liquidity-fixture",
      "command": [
        "python3",
        "studio/integrity.py",
        "tests/editorial/fixtures/timing-ledger.json"
      ],
      "cwd": "repository root",
      "exit_code": 1,
      "expected_exit": 1,
      "duration_seconds": 0.036,
      "test_methods_run": null,
      "status": "CURRENT RUN PASS",
      "stdout": "{\n  \"status\": \"FAIL\",\n  \"simulation\": true,\n  \"unit\": \"million VND\",\n  \"scope\": \"Declared arithmetic and event order only; not narrative, factual, legal or accounting approval\",\n  \"balances\": {\n    \"cash\": \"60\",\n    \"receivables\": \"0\",\n    \"payables\": \"0\",\n    \"advances\": \"0\",\n    \"debt\": \"0\",\n    \"assets\": \"0\",\n    \"owner_capital\": \"20\"\n  },\n  \"earned_revenue\": \"100\",\n  \"incurred_costs\": \"60\",\n  \"owner_draws\": \"0\",\n  \"operating_surplus\": \"40\",\n  \"economic_surplus\": null,\n  \"findings\": [\n    {\n      \"event\": \"P1\",\n      \"code\": \"NEGATIVE_CASH\",\n      \"cash\": \"-40\"\n    }\n  ],\n  \"trace\": [\n    {\n      \"event\": \"I1\",\n      \"date\": \"2026-06-01\",\n      \"balances\": {\n        \"cash\": \"20\",\n        \"receivables\": \"100\",\n        \"payables\": \"0\",\n        \"advances\": \"0\",\n        \"debt\": \"0\",\n        \"assets\": \"0\",\n        \"owner_capital\": \"20\"\n      }\n    },\n    {\n      \"event\": \"C1\",\n      \"date\": \"2026-06-02\",\n      \"balances\": {\n        \"cash\": \"20\",\n        \"receivables\": \"100\",\n        \"payables\": \"60\",\n        \"advances\": \"0\",\n        \"debt\": \"0\",\n        \"assets\": \"0\",\n        \"owner_capital\": \"20\"\n      }\n    },\n    {\n      \"event\": \"P1\",\n      \"date\": \"2026-06-10\",\n      \"balances\": {\n        \"cash\": \"-40\",\n        \"receivables\": \"100\",\n        \"payables\": \"0\",\n        \"advances\": \"0\",\n        \"debt\": \"0\",\n        \"assets\": \"0\",\n        \"owner_capital\": \"20\"\n      }\n    },\n    {\n      \"event\": \"R1\",\n      \"date\": \"2026-06-30\",\n      \"balances\": {\n        \"cash\": \"60\",\n        \"receivables\": \"0\",\n        \"payables\": \"0\",\n        \"advances\": \"0\",\n        \"debt\": \"0\",\n        \"assets\": \"0\",\n        \"owner_capital\": \"20\"\n      }\n    }\n  ]\n}\n",
      "stderr": "",
      "scope": "expected negative fixture",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "official-skill-narrative-editorial-review",
      "command": [
        "python3",
        "/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py",
        "skills/narrative-editorial-review"
      ],
      "cwd": "repository root",
      "exit_code": 1,
      "expected_exit": 0,
      "duration_seconds": 0.027,
      "test_methods_run": null,
      "status": "BLOCKED",
      "stdout": "",
      "stderr": "Traceback (most recent call last):\n  File \"/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py\", line 10, in <module>\n    import yaml\nModuleNotFoundError: No module named 'yaml'\n",
      "scope": "official skill metadata validator",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "official-skill-narrative-industry-research",
      "command": [
        "python3",
        "/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py",
        "skills/narrative-industry-research"
      ],
      "cwd": "repository root",
      "exit_code": 1,
      "expected_exit": 0,
      "duration_seconds": 0.028,
      "test_methods_run": null,
      "status": "BLOCKED",
      "stdout": "",
      "stderr": "Traceback (most recent call last):\n  File \"/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py\", line 10, in <module>\n    import yaml\nModuleNotFoundError: No module named 'yaml'\n",
      "scope": "official skill metadata validator",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "official-skill-narrative-integrity-audit",
      "command": [
        "python3",
        "/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py",
        "skills/narrative-integrity-audit"
      ],
      "cwd": "repository root",
      "exit_code": 1,
      "expected_exit": 0,
      "duration_seconds": 0.036,
      "test_methods_run": null,
      "status": "BLOCKED",
      "stdout": "",
      "stderr": "Traceback (most recent call last):\n  File \"/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py\", line 10, in <module>\n    import yaml\nModuleNotFoundError: No module named 'yaml'\n",
      "scope": "official skill metadata validator",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "official-skill-narrative-journey-writing",
      "command": [
        "python3",
        "/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py",
        "skills/narrative-journey-writing"
      ],
      "cwd": "repository root",
      "exit_code": 1,
      "expected_exit": 0,
      "duration_seconds": 0.022,
      "test_methods_run": null,
      "status": "BLOCKED",
      "stdout": "",
      "stderr": "Traceback (most recent call last):\n  File \"/Users/trankhanh/.codex/skills/.system/skill-creator/scripts/quick_validate.py\", line 10, in <module>\n    import yaml\nModuleNotFoundError: No module named 'yaml'\n",
      "scope": "official skill metadata validator",
      "limitations": "Not a prose, source-truth, source-rights or human-acceptance test."
    },
    {
      "id": "yaml-safe-parse",
      "command": [
        "ruby",
        "-ryaml",
        "-rjson",
        "-rdate",
        "-e",
        "files=JSON.parse(STDIN.read); errors=[]; files.each do |p|; begin; YAML.safe_load(File.read(p), permitted_classes: [Date, Time], aliases: true); rescue => e; errors << {path:p,error:e.class.to_s,message:e.message}; end; end; puts JSON.generate({files:files.length,errors:errors,ruby:RUBY_VERSION,psych:Psych::VERSION}); exit(errors.empty? ? 0 : 1)"
      ],
      "stdin_files": [
        "experiments/EXP-001/run-manifest.yaml",
        "projects/FLAGSHIP-001/narrative-ledger.yaml",
        "projects/FLAGSHIP-001/world-model.yaml",
        "projects/FLAGSHIP-002/knowledge-progression-map.yaml",
        "projects/FLAGSHIP-002/narrative-ledger-v0.2.yaml",
        "projects/FLAGSHIP-002/narrative-ledger.yaml",
        "projects/FLAGSHIP-002/world-model.yaml",
        "projects/FLAGSHIP-003-V2/ledger.yaml",
        "projects/FLAGSHIP-003-V2/world-model.yaml",
        "projects/FLAGSHIP-003/ledger.yaml",
        "projects/FLAGSHIP-004/ledger.yaml",
        "research/corpus/CASE-001/metadata.yaml",
        "research/corpus/CASE-001/narrative-map.yaml",
        "research/corpus/CASE-002/metadata.yaml",
        "research/corpus/CASE-002/narrative-map.yaml",
        "research/corpus/CASE-003/metadata.yaml",
        "research/corpus/CASE-003/narrative-map.yaml",
        "research/corpus/CASE-004/metadata.yaml",
        "research/corpus/CASE-004/narrative-map.yaml",
        "research/corpus/CASE-005/metadata.yaml",
        "research/corpus/CASE-005/narrative-map.yaml",
        "research/synthesis/narrative-diversity-matrix.yaml",
        "templates/case-metadata.yaml",
        "templates/knowledge-progression-map.yaml",
        "templates/narrative-map.yaml"
      ],
      "exit_code": 0,
      "status": "CURRENT RUN PASS",
      "duration_seconds": 0.103,
      "test_methods_run": null,
      "stdout": "{\"files\":25,\"errors\":[],\"ruby\":\"2.7.6\",\"psych\":\"3.1.0\"}\n",
      "stderr": "",
      "scope": "tracked YAML syntax using installed Ruby/Psych",
      "limitations": "No schema or semantic validation; not official skill validator."
    }
  ]
}

===== END FILE =====


===== FILE validations/final-acceptance/repository-inspection.json SECTION FULL SHA256 f522e7dba389741f7cae7e039531d805572f7ba842df831c8bffba2a4368d794 =====
{
  "date": "2026-12-01",
  "tracked_files": 801,
  "json_files": 266,
  "json_errors": [],
  "markdown_local_targets_checked": 1047,
  "missing_local_targets": [
    {
      "path": "benchmarks/calibration/rubric-calibration-revision1.md",
      "target": "script-quality-rubric.md"
    },
    {
      "path": "benchmarks/calibration/rubric-calibration-revision1.md",
      "target": "calibration/protocol.md"
    },
    {
      "path": "benchmarks/calibration/rubric-candidate-v0.1.md",
      "target": "script-quality-rubric.md"
    },
    {
      "path": "benchmarks/calibration/rubric-candidate-v0.1.md",
      "target": "calibration/protocol.md"
    }
  ],
  "secret_pattern_candidates": [],
  "absolute_local_paths_file_count": 28,
  "absolute_local_paths_sample": [
    "audits/portfolio-04.1/execution/audit-draft-frozen.json",
    "audits/portfolio-04.1/voice-analysis.md",
    "docs/phase-01-portability.md",
    "docs/phase-02.5-final-report.md",
    "experiments/EXP-001/prompts.md",
    "experiments/EXP-001/review-prompt.md",
    "experiments/EXP-001/run-manifest.yaml",
    "projects/FLAGSHIP-003-V2/editorial-review.md",
    "projects/FLAGSHIP-004/editorial-review.md",
    "projects/FLAGSHIP-005/source-register.md",
    "projects/FLAGSHIP-006/review/audit-attempt1-failed.json",
    "projects/FLAGSHIP-006/review/critic-attempt1-failed.json"
  ],
  "tracked_symlinks": [],
  "gold": {
    "available": true,
    "tracked": false,
    "sha256": "d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af"
  },
  "states": [
    {
      "path": "audits/portfolio-04.1/execution/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PENDING",
        "G2": "PENDING",
        "G3": "PENDING",
        "G4": "PENDING",
        "G5": "PENDING"
      },
      "resume": {
        "status": "BLOCKED",
        "remaining_seconds": 0,
        "gates": {
          "G1": "PENDING",
          "G2": "PENDING",
          "G3": "PENDING",
          "G4": "PENDING",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "intake",
          "reason": "initialized; no writing capability claimed"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "BUDGET_EXHAUSTED",
        "tasks": [
          "corpus-1",
          "corpus-2",
          "corpus-3",
          "portfolio-redteam"
        ],
        "reasons": {
          "corpus-1": "budget exhausted",
          "corpus-2": "budget exhausted",
          "corpus-3": "budget exhausted",
          "portfolio-redteam": "budget exhausted"
        },
        "startable_tasks": [],
        "recovery": "Retire with reason; preserve attempts/reservations. Replacement requires current inputs and remaining lineage attempts."
      }
    },
    {
      "path": "projects/FLAGSHIP-005/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 900,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "G4 scoped pass; deliver current final to user. G5 stays pending, no inferred acceptance."
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/FLAGSHIP-006/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 0,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Scoped G4 completed; deliver exact final for actual user review, not inferred approval"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/FLAGSHIP-007/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 450,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Scoped integrity complete; final offered to user, no assumed human approval"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/FLAGSHIP-008/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 150,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Exact final scoped G4 passed; stop for actual human review without assigning G5"
        },
        "partial_artifacts": [],
        "stale_tasks": [
          "research-008"
        ],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/FLAGSHIP-009/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 150,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Exact final scoped G4 passed; stop for actual human review without assigning G5"
        },
        "partial_artifacts": [],
        "stale_tasks": [
          "research-009"
        ],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/FLAGSHIP-010/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 150,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Exact final scoped G4 passed; stop for actual human review without assigning G5"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "projects/PILOT-003-01/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PASS",
        "G2": "PASS",
        "G3": "PASS",
        "G4": "PASS",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 1350,
        "gates": {
          "G1": "PASS",
          "G2": "PASS",
          "G3": "PASS",
          "G4": "PASS",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "human_acceptance",
          "reason": "Internal G1-G4 ready; user has not yet reviewed this final version; stop for G5"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "AWAIT_DESIGNATED_HUMAN"
      }
    },
    {
      "path": "validations/phase-04/project-state.json",
      "schema": 2,
      "errors": [],
      "gates": {
        "G1": "PENDING",
        "G2": "PENDING",
        "G3": "PENDING",
        "G4": "PENDING",
        "G5": "PENDING"
      },
      "resume": {
        "status": "PENDING",
        "remaining_seconds": 1200,
        "gates": {
          "G1": "PENDING",
          "G2": "PENDING",
          "G3": "PENDING",
          "G4": "PENDING",
          "G5": "PENDING"
        },
        "checkpoint": {
          "stage": "intake",
          "reason": "initialized; no writing capability claimed"
        },
        "partial_artifacts": [],
        "stale_tasks": [],
        "action": "CONFIRM_SCOPE_OR_PLAN_RESEARCH"
      }
    }
  ],
  "manual_skill_metadata": [
    {
      "path": "skills/narrative-journey-writing/SKILL.md",
      "manual_metadata_pass": true,
      "official": "BLOCKED missing PyYAML"
    },
    {
      "path": "skills/narrative-editorial-review/SKILL.md",
      "manual_metadata_pass": true,
      "official": "BLOCKED missing PyYAML"
    },
    {
      "path": "skills/narrative-integrity-audit/SKILL.md",
      "manual_metadata_pass": true,
      "official": "BLOCKED missing PyYAML"
    },
    {
      "path": "skills/narrative-industry-research/SKILL.md",
      "manual_metadata_pass": true,
      "official": "BLOCKED missing PyYAML"
    }
  ],
  "limits": [
    "Pattern scan is not proof of no secrets; no values emitted. No full history secret scan.",
    "Local path existence only, not every anchor/rendered Markdown.",
    "Actual-source truth/legal efficacy not revalidated.",
    "Native ledger schemas preserved; integrity helper is not forced onto old models."
  ]
}

===== END FILE =====


===== FILE projects/PILOT-003-01/review/dispatch-reconciliation.md SECTION FULL SHA256 75a4c3aa772fe64f5ff023d40ecf3f4b910735af58d1fe0aea492305cafb3996 =====
# Dispatch reconciliation

Initial dispatch rejected 480 seconds because the deep profile maximum is 450. Draft registration and review transition had already succeeded. The coordinator erroneously continued external CLI execution after this failure. Neither initial execution had a state task/reservation. This is an observed coordinator integration failure, not a successful enforcement claim.

Actual audit completed in 448.085s; critic timed out at 480.016s with no complete review. Runtime transport retries were observed. Read-only supplied-packet executions; no reviewer edits. Both processes terminated; process inventory after interruption found no remaining reviewer process. No retroactive tasks, acceptance or budgets invented.

Recovery: one new critic task reserved 450s before actual dispatch, linked to external failed receipt. This is actual execution #2, even though foundation task attempt=1. No further retry. External measured 928.101s + reserved recovery 450s = 1378.101s, below the project 1800s planning limit. State reservation alone understates external usage; consult these execution receipts. Future dispatch must depend on successful start, not merely on shell completion. Source/architecture work was direct coordinator work, not fabricated specialist tasks.

===== END FILE =====


===== FILE validations/phase-04/operational-recheck.json SECTION FULL SHA256 2ff01dded5a5f3f83e94b6295582aba313b95674a90d5cc2893225063af6d567 =====
{
  "scope": "Actual temporary launcher preflight; synthetic fixtures, no model subprocess for negative cases. Does not authenticate external models or enforce malicious coordinator behavior.",
  "helper_sha256": "89640715183b192b00c1e0d6e0fd7bc906266390e54d79ae18a05164630dd089",
  "cases": [
    {
      "case": "missing-full",
      "result": "PASS",
      "exit_code": 1,
      "start_error": null,
      "output": "",
      "error": [
        "AssertionError: Required task context omitted from actual packet: /private/tmp/n04-missing-full-v9rzjgrx/input.md"
      ],
      "no_process_log": true,
      "reserved_seconds": 1
    },
    {
      "case": "failed-start",
      "result": "PASS",
      "exit_code": 1,
      "start_error": "retry limit reached",
      "output": "",
      "error": [
        "AssertionError"
      ],
      "no_process_log": true,
      "reserved_seconds": 2
    },
    {
      "case": "valid",
      "result": "PASS",
      "exit_code": 0,
      "start_error": null,
      "output": "PREFLIGHT PASS; no process launched",
      "error": [],
      "no_process_log": true,
      "reserved_seconds": 1
    }
  ],
  "timeout": "NOT RUN in this continuation; existing foundation tests cover state-side timeout/failure accounting, not external timeout enforcement"
}

===== END FILE =====


===== FILE validations/phase-04/timeout-observation.json SECTION FULL SHA256 d2b000e7ed087a529d1c4cf0f23462f7fe41a3444540ad03b3d81ad775313fdd =====
{
  "date": "2026-12-01",
  "scope": "Additive OP04 evidence after historical operational-check/recheck snapshots; no overwrite",
  "status": "PASS_SCOPED",
  "observed": [
    {
      "receipt": "projects/FLAGSHIP-010/research-execution.json",
      "project": "FLAGSHIP-010",
      "task_id": "research-010",
      "outcome": "TIMEOUT",
      "elapsed_seconds": 450.039,
      "usage": null,
      "requested_model": "gpt-6-astra",
      "requested_effort": "ultra",
      "requested_tier": "priority",
      "serving_model": "not independently attested"
    },
    {
      "receipt": "projects/FLAGSHIP-010/writing-attempt1-execution.json",
      "project": "FLAGSHIP-010",
      "task_id": "write-010",
      "outcome": "TIMEOUT",
      "elapsed_seconds": 450.015,
      "usage": null,
      "requested_model": "gpt-6-astra",
      "requested_effort": "ultra",
      "requested_tier": "priority",
      "serving_model": "not independently attested"
    },
    {
      "receipt": "projects/FLAGSHIP-010/writing-attempt2-execution.json",
      "project": "FLAGSHIP-010",
      "task_id": "write-010-retry",
      "outcome": "TIMEOUT",
      "elapsed_seconds": 400.05,
      "usage": null,
      "requested_model": "gpt-6-astra",
      "requested_effort": "ultra",
      "requested_tier": "priority",
      "serving_model": "not independently attested"
    }
  ],
  "state_evidence": "projects/FLAGSHIP-010/project-state.json: original FAILED receipts retained in attempt outputs; failed tasks retired CANCELLED, no third writing attempt;1650 reservation remains after critic",
  "interpretation": "Actual external deadlines terminated research010 and two writing attempts; no returned prose was accepted. Coordinator takeover is explicit; not autonomous success. No refunds or resets.",
  "limits": "Does not prove universal process-tree termination or adversarial enforcement; previous NOT RUN text describes its earlier observation window, superseded only for this new scope."
}

===== END FILE =====
