# Hai Ngã Rẽ — Phase 01 research handover

Cập nhật 04/12/2026, Asia/Saigon. **Review độc lập đã COMPLETE: 16 mẫu, một lượt thực thi; tổng thể Master vẫn PARTIAL với 15 workstreams COMPLETE, 3 PARTIAL (A/C/R), 0 BLOCKED.** Human acceptance PENDING; Phase 02 chưa được phép.

Bắt đầu từ [bàn giao đợt review](review-execution/handover.md), [báo cáo chính](../../../docs/parallel-lives-phase-01-report.md), [disposition](review-execution/disposition.md) và [method v0.2](review-execution/method-v0.2.md). Kết quả cũ và 16 frozen samples được giữ; bốn bản sửa là derivatives riêng. Chỉ hai ngoại lệ baseline đã được cho phép để gỡ chặn đăng ký: Foundation genre hữu hạn và phần append contracts; broader integration chưa triển khai.

## Coverage map

|Workstream|Artifact chính|Trạng thái hiện hành|
|---|---|---|
|A Market/audience|[Research](market-and-audience-research.md), [register](market-corpus.json), [bổ sung Việt](review-execution/research-addendum.md)|PARTIAL: 25 screened, 19 admissions; 12 selected comment units; thiếu video Việt/khán giả đích|
|B Corpus/deep/patterns|[Corpus](reference-corpus.md), [close readings](supplement/narrative-close-readings.md), [patterns](transferable-patterns.md)|COMPLETE trong phạm vi corpus: 18 works, 6 full-text analyses + 1 bounded documentary analysis|
|C Psychology|[Cards](decision-psychology-and-behavioral-economics.md), [P23–27](review-execution/research-addendum.md)|PARTIAL: thêm nguồn có phạm vi đọc rõ; chưa đóng mọi mechanism gap|
|D Path dependency|[Life development](path-dependency-and-life-development.md)|COMPLETE proposal, chưa causal validation Việt Nam|
|E/F/G/H/J Families/structure/characters/world/fairness/ending|[Design proposals](narrative-design-proposals.md)|COMPLETE proposal; counterevidence mới ở disposition|
|I Comparative economics|[Proposal](comparative-economics-standard-proposal.md)|COMPLETE toy arithmetic/proposal; chưa market calibration|
|K Concepts|[24 concepts, shortlist 8](concept-discovery-and-shortlist.md)|COMPLETE candidate scope|
|L Experiments|[Protocol](experiments/protocol.md), [freeze](experiments/freeze.json), [self-evaluation](experiment-results.md)|COMPLETE 001–006 writing; 007–009 chỉ merged/PARTIAL|
|M Independent review|[Review](independent-editorial-review.md), [raw verdict](review-execution/live/raw-review.md)|COMPLETE phạm vi review; Q14 vẫn có Major được giữ như seeded control|
|N Failure modes|[Registry](parallel-lives-failure-modes.md)|COMPLETE scoped observations; không biến mọi candidate thành confirmed|
|O Method/evidence|[v0.2](review-execution/method-v0.2.md), [evidence map](evidence-to-method-map.md)|COMPLETE experimental proposal; chưa validated capability|
|P Integration|[Comparison](integration-feasibility-and-skill-proposal.md), [scoped fix](review-execution/plan.md)|COMPLETE proposal + minimal registration fix; chưa triển khai Option C|
|Q Pilots|[Three briefs](pilot-validation-plan.md)|COMPLETE briefs; chưa viết full pilots|
|R Resource/checkpoint|[State](research-state.json), [final checks](review-execution/final-verification.json)|PARTIAL: có telemetry lượt mới, tổng lịch sử/chi phí và nguyên nhân config drift chưa biết|

## Evidence và giới hạn

[Source register](source-register.md), [access ledger](supplement/source-access-ledger.md) và [research addendum](review-execution/research-addendum.md) giữ provenance/access/locators. CORR01 sửa gán nhầm M04: canonical M04 là Homentor SS02 EP04; VTV là AUX-VTV01, không thêm admission. [Baseline manifest](baseline-manifest.json) không đổi. [Kiểm chứng hiện hành](verification.md) phân mechanical checks, review judgment và phần chưa chạy.

Reviewer đã nhận full inline texts và neutral packet, không protocol/mapping/author verdict. Hash trong raw report là manifest chép lại; coordinator kiểm bytes riêng. Che nhãn method không phải double-blind. Một AI reviewer không là human acceptance, audience research hoặc kiểm khả năng viết dài. Raw nguồn ngoài và runtime logs không đưa vào Git; không push hoặc publication.
