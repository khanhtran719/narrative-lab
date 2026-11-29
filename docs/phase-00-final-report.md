# Phase 00 — Final report

Ngày: 2026-11-29, Asia/Ho_Chi_Minh. Phạm vi: **Phase 00 Foundation**. Báo cáo phân biệt deliverable đã thực hiện, kết quả kiểm tra, giới hạn nghiên cứu và user acceptance. Không triển khai Phase 01.

## 1. Repository structure

```text
narrative-lab/
├── AGENTS.md, README.md, CHANGELOG.md, .gitignore
├── docs/                 governance, plan, source expansion, review, verification, report
├── research/
│   ├── corpus/CASE-001/   metadata, provenance, analysis, narrative map, claims
│   ├── sources/          source registers và access/rights records
│   └── synthesis/        findings CASE-001 có locator
├── knowledge/            admission contract; chưa có knowledge base thị trường
├── patterns/             sáu candidate/hypothesis, chưa validated
├── frameworks/           admission contract; chưa chuẩn hóa framework narrative
├── agents/, skills/      admission contract; không production implementation
├── templates/            sáu biểu mẫu nghiên cứu
├── experiments/EXP-001/   input freeze, prompts, notes, raw/final A/B, config, review, replay
├── benchmarks/           rubric 100 điểm và critical failure conditions
└── projects/             intake contract; chưa mở project production
```

`KinhTeQuanPho.Script.csv` là file người dùng cung cấp, giữ cục bộ tại gốc và bị Git ignore; không là raw corpus được phép tái phân phối. Các README admission có mục đích xác định dữ liệu được nhận vào từng thư mục, không phải implementation giả.

## 2. Completed deliverables

| Sub-phase | Đầu ra thực tế | Kết quả và giới hạn |
|---|---|---|
| 00.1 | Git repository, hướng dẫn và cấu trúc đủ | Không runtime, frontend/backend hoặc production pipeline |
| 00.2 | 9 governance documents + execution/architecture records | Vision/mission/scope, workflow, evidence, DoD, decision rights và gates rõ |
| 00.3 | 6 templates + corpus contract | Metadata, analysis, map, pattern và findings; null/unknown và quyền tách riêng |
| 00.4 | [CASE-001 dossier](../research/corpus/CASE-001/README.md) | Đã đọc toàn file 769 cues; analysis, claims và source provenance; video alignment/ngoại kiểm còn mở |
| 00.5 | [6 patterns](../patterns/CASE-001-candidates.md) | Candidate/Hypothesis, có source/example/counterexample/experiment proposal; chưa production skill |
| 00.6 | [Rubric v0.1](../benchmarks/script-quality-rubric.md) | Đủ 100 điểm, 5 mức neo/chiều, 8 critical failures override điểm |
| 00.7 | [EXP-001 dossier](../experiments/EXP-001/protocol.md) | Hai bản thực, input/prompt/config/raw/final/review và hướng dẫn tái kiểm; n=1 topic |
| 00.8 | [12 reference candidates](reference-expansion-plan.md) | Nguồn thật, 4 publishers; một số transcript chưa truy cập/đọc toàn văn; chưa import corpus |

Các checks cụ thể và trạng thái PASS/FAIL/BLOCKED/NOT RUN ở [verification record](verification-record.md). Việc file tồn tại không thay evidence check.

## 3. Research methodology

Intake câu hỏi → provenance/quyền/version → đọc toàn nguồn được cung cấp → mã hóa beat/chapter/state → findings có locator → kiểm số học/chronology → claim ledger/ngoại kiểm theo ưu tiên → diễn giải cạnh tranh → candidate patterns → editorial review → bàn giao có giới hạn. Xem [methodology](research-methodology.md).

Evidence taxonomy: SOURCE (nguồn nêu), INTERPRETATION, HYPOTHESIS, VERIFIED có phạm vi/oracle, SIMULATION. CASE-001 dùng alias OBS-SOURCE và VERIFIED-ARITHMETIC, không nâng assertion thành fact. Timestamp + CSV Index truy về file SHA-256; không cộng duration cue chồng lấn. Một hash chỉ chứng minh version, không chứng minh nội dung đúng.

Đã tái sử dụng skill expert-orchestration và hai role global có thật: `research_assistant`, `ai_engineer`. Coordinator giữ trách nhiệm narrative/methodology/editorial integration. Không tạo các agent tương ứng toàn bộ chức danh trong vision. Role/model configured của từng tác vụ được ghi ở EXP manifest; exact backend snapshot và generation parameters không quan sát được.

## 4. CASE-001 findings

Đọc [analysis](../research/corpus/CASE-001/analysis.md), [claims](../research/corpus/CASE-001/claims.md), [map](../research/corpus/CASE-001/narrative-map.yaml) và [synthesis](../research/synthesis/case-001-findings.md) cho locator chi tiết.

- Số cân xương bắt đầu như tri thức nghề, trở thành chỉ dấu cho câu hỏi sức khỏe quán và quay lại ở kết; motif giúp nối quá trình chuyển vai. Đây là cách đọc cấu trúc, chưa có đo lường immersion/retention (Index21–30;752–769).
- Ngôi hai gắn tri thức người đọc với người giao hàng rồi chủ quán. Nhân vật chủ động đi đếm khách trước khi mua nhưng mẫu năm buổi không tách được nguyên nhân vị trí/chất lượng khỏi mùa/giá/đối thủ (Index78–100).
- Các “Bậc” tổ chức hành trình từ quan sát, vốn, học nghề, nghĩa vụ vận hành đến biến động và hạch toán. Chia acts là diễn giải của researcher, không khẳng định cấu trúc có chủ ý của tác giả.
- Các lựa chọn có đánh đổi dễ theo dõi: chất lượng với lãng phí, giá với lượng, app với biên, lao động gia đình với thu nhập. Sự nối tiếp văn bản chưa chứng minh các causal claims đúng thực tế (Index399–428;609–640;679–717).
- Kết không tuyên bố chiến thắng: so 105m thu về với 143m lương cơ hội, công của mẹ và vốn chưa hoàn; định nghĩa cash/profit/capital recovery vẫn chưa đầy đủ (Index731–769).

Số học tự tính lại: 90+175=265m; giá vốn 26.8k làm tròn 27k; tháng đầu 78−55−22−18=−17m; tháng 12 dư 29.7m≈30m. Đây chỉ là consistency của số được kể. Tổng 105m, vốn235/265m, tiền cọc và dòng tiền theo tháng chưa tái lập trọn vẹn. Claim pháp lý, giá/nguồn cung, app và báo cáo ngành còn trong queue; không dùng như hướng dẫn pháp luật/kinh doanh đã xác minh.

## 5. Candidate narrative patterns

| ID | Giả thuyết kỹ thuật | Status |
|---|---|---|
| PAT-001 | Một chỉ dấu nghề nghiệp lặp để tổ chức hành trình | Candidate |
| PAT-002 | Nhân vật thu thập dữ liệu để thử giả thuyết cạnh tranh | Candidate |
| PAT-003 | Vật chứng đổi công năng để biểu đạt chuyển vai | Candidate |
| PAT-004 | Quyết định đi với hệ quả vận hành cụ thể | Candidate |
| PAT-005 | Biến cố bộc lộ chi phí/giới hạn của phép tính ban đầu | Hypothesis |
| PAT-006 | Kết quả kinh doanh đối chiếu lao động và chi phí cơ hội | Candidate |

Mỗi hồ sơ có mechanism, scope, preconditions, limitations, failure modes, source evidence, example, counterexample synthetic được gắn nhãn và đề xuất phép thử. Confidence tách occurrence/mechanism/audience effect. Candidate và Hypothesis là nhãn nghiên cứu, không là một thứ hạng hiệu quả. Không pattern nào validated. EXP-001 so sánh hai workflow soạn thảo, chưa là phép thử riêng cho cả sáu pattern.

## 6. Baseline experiment results

[Version A](../experiments/EXP-001/version-a.md) và [Version B](../experiments/EXP-001/version-b.md) được hai context mới soạn độc lập bằng cùng named role/configured model; cùng packet, brief, POV, rubric, budget. A dùng outline conventional có năng lực; B dùng state/decision/consequence note. Input được hash trước invocation; mỗi condition một draft, initial/final byte-identical, không chọn best-of và không sửa theo điểm.

| Chỉ tiêu | A | B |
|---|---:|---:|
| Whitespace units phần script | 564 | 588 |
| Critical failures được xác nhận trong scope | 0 | 0 |
| Research /20 | 10 | 10 |
| Causality /20 | 15 | 15 |
| Realism /15 | 11.25 | 11.25 |
| Structure /10 | 7.5 | 7.5 |
| Curiosity proxy /10 | 7.5 | 7.5 |
| Setup/payoff /10 | 7.5 | 7.5 |
| Writing /10 | 7.5 | 7.5 |
| Theme /5 | 3.75 | 3.75 |
| **Tổng /100** | **70** | **70** |

Nguồn: [evaluation độc lập, không mù](../experiments/EXP-001/evaluation.md). Reviewer khác cả hai tác giả; coordinator tự kiểm integrity/arithmetic riêng. **H1 không được hỗ trợ trên cặp này**: B không tăng mức neo nhân quả/nhất quán. **H2 được duy trì trên cặp này**: writing/structure bằng A. Đây là hòa ở độ phân giải rubric, không là chứng minh hai phương pháp tương đương, càng không xác nhận hiệu quả phổ quát.

A cô đọng hơn; B thiết lập quy tắc rõ hơn nhưng đôi chỗ nặng thuyết minh. Cả hai giữ cash/profit/capex và nhánh giảm giá riêng. Cùng source pack nhỏ nên không gán research depth cao hơn cho B chỉ vì diễn đạt rõ. Số liệu kinh doanh đều hư cấu minh bạch, không là nghiên cứu thị trường Việt Nam.

Oracle sự cố: 360−16=344 đơn; tiền dư trước thuế 560k; kế toán sau khấu hao −1.44m; cash cuối 10.56m gồm 10m đầu tháng. Đã kiểm bằng Decimal và reviewer tính độc lập. Mục tiêu 4–5 phút chưa đọc đo; không có người xem, human rating, retention hoặc telemetry compute. Xem [manifest](../experiments/EXP-001/run-manifest.yaml), [freeze](../experiments/EXP-001/input-freeze.json), [reproduce](../experiments/EXP-001/reproduce.md). Seed/temperature/backend snapshot unknown nên chỉ hứa artifact audit/procedural replication.

## 7. Quality rubric

Trọng số: research 20, causality 20, realism 15, structure 10, curiosity 10, setup/payoff 10, writing 10, theme 5 = 100. Mỗi chiều có anchors 0/25/50/75/100%; điểm=weight×anchor/100, không nội suy. NE không đổi thành 0 hoặc tính tổng thiếu chiều.

Tám critical failures: bịa nguồn; số tài chính mâu thuẫn; chronology sai; factual claim vật chất thiếu hỗ trợ; major plot holes; quyết định thiếu motivation; hệ quả thiếu cause; nhập nhằng fact/fiction. Confirmed→FAIL dù tổng cao; nghi vấn cần kiểm→HOLD. Không đặt ngưỡng tổng như bảo đảm “script tốt”; rubric v0.1 chưa hiệu chuẩn.

## 8. Identified weaknesses

CASE-001 thiếu cash-flow reconciliation, causal controls và nguồn gốc nhiều facts; nhân vật phụ thiên chức năng; mật độ thủ tục/số liệu có thể tạo cảm giác chính xác vượt evidence. Shortlist thiên tiếng Anh và documentary/talk. EXP-001 có packet hẹp, số kinh doanh giả định và một lần sinh; authoring model/system không kiểm soát hoàn toàn, reviewer không mù, chưa có inter-rater calibration. Điểm 70 là judgment trong scope, không quality certification.

Trong quá trình review đã phát hiện và sửa timecode đảo/lệch CSV Index, diễn đạt encoding và coverage chia act; reviewer EXP ban đầu tham chiếu số dòng như số đoạn cũng được sửa. Các finding thật và recheck được ghi ở [independent review](independent-review.md); không che sửa lỗi bằng một nhãn pass chung.

## 9. Research gaps

Chưa xác minh transcript khớp video, ngày đăng và thời lượng media. Chưa có quyền tái phân phối raw. Chưa đầy đủ ngoại kiểm pháp luật/giá/báo cáo nguồn của CASE-001. Chưa có hóa đơn, đo chu kỳ/capacity, phỏng vấn chủ tiệm, dữ liệu khách/giá thuê/thuế Việt Nam cho giặt sấy. Chưa audience study, negative-case corpus, nhiều tác giả Việt Nam hoặc immersive fiction có quyền. Chưa có dữ liệu đủ admit skill.

## 10. Architecture decisions

[ADR-001…006](architecture-decisions.md): Markdown/YAML/Git vì đủ cho câu hỏi và quy mô; local pointer/hash vì quyền raw chưa rõ; evidence labels vì tránh trộn fact/fiction; dùng specialist sẵn có vì chưa có workflow lặp được chứng minh; rubric/arithmetic oracle vì chất lượng cần nhiều loại evidence; paired drafting thủ công vì Phase00 cần exploratory evidence, không API harness. Chi phí: audit thủ công và hạn chế replay nguồn. Điều kiện xem lại được ghi trong ADR, không tự mở rộng kiến trúc.

## 11. Git commit history

| Commit | Nội dung |
|---|---|
| `74aed56` | docs: establish Phase 00 lab governance and repository boundaries |
| `38b0549` | docs: define corpus templates and critical-failure quality rubric |
| `444c81a` | research: shortlist twelve diverse references with access and rights limits |
| `c989fb3` | research: analyze CASE-001 with evidence locators and six candidate patterns |
| `a66b364` | experiment: run matched laundry scripts with frozen inputs and independent review |
| HEAD tại bàn giao | docs: complete Phase 00 handover and verification records |

Commit bàn giao chứa chính báo cáo này nên được nhận diện bằng title/HEAD tại thời điểm bàn giao; hash thực xem bằng `git log --reverse --oneline`. Năm hash trên đã được đọc từ Git. Không push/publish hoặc thay đổi cấu hình agents global.

## 12. Proposed Phase 01 plan — chưa triển khai

Người dùng review Phase 00 và chọn câu hỏi/nguồn ưu tiên → lấy 3–4 case có quyền và đủ transcript đa tác giả, kèm negative case → hiệu chuẩn annotation/rater → thử nhiều brief/replicate cùng model snapshot, counterbalance, holdout → kiểm ablation giữa research richness và causal planning → quyết định giữ/sửa/bỏ patterns. Chỉ đề xuất agent/skill sau admission evidence và nhu cầu lặp. Xem [roadmap](roadmap.md). Có thể tiếp tục thủ công nếu không có lợi ích rõ cho automation.

## 13. Risks and blockers

- **Rights/source gap:** raw giữ local; người nhận clone không tự có file CASE-001. Muốn replay cần người dùng cung cấp bản cùng hash theo quyền phù hợp; không truy tải thay thế lén lút.
- **Access gap:** YouTube cache miss, một số PBS lỗi403/502; một URL thật không đồng nghĩa fulltext đã đọc. Metadata missing để unknown.
- **Evidence risk:** số học đúng có thể làm mô phỏng trông như market data; nhãn simulation ở đầu cả A/B và claim ledger giúp giới hạn, chưa thay được research thực địa.
- **Evaluation risk:** cùng hệ AI tạo/chấm, không mù, một topic; thiếu serving config/variance; không suy nhân quả từ điểm hòa hay hiệu quả audience.
- **Over-standardization risk:** nhiều file không có nghĩa đã có một hệ thống narrative validated; agents/skills/frameworks chỉ có admission contracts.

Các gap trên không chặn việc bàn giao foundation có giới hạn; chúng chặn ngoại kiểm toàn diện, tái phân phối transcript, claim hiệu quả phổ quát hoặc nâng lên production skill.

## 14. Phase 00 acceptance checklist

- [x] Đọc global AGENTS, kiểm role/skill và tái sử dụng năng lực phù hợp.
- [x] Repository và tất cả thư mục/tài liệu/template được yêu cầu; không placeholder nghiệp vụ vô nghĩa.
- [x] Governance có scope/non-goals, workflow, evidence, quyết định, DoD và admission.
- [x] CASE-001 đọc toàn file, phân tích đủ nhóm, có locators, claim ledger và limitations.
- [x] Sáu patterns chỉ Candidate/Hypothesis, đủ trường; không production skill/agent mới.
- [x] Rubric đúng 100 và critical override; hai bản cùng packet/prompt scope/budget, raw/config/review được lưu.
- [x] Editorial review độc lập không mù, số học/hash/độ dài/link/YAML và checks tái kiểm được ghi.
- [x] Danh sách 12 references thật có trạng thái access/transcript/rights; không giả transcript đầy đủ.
- [x] Git commits theo chủ đề; raw không tracked; không push/publish; dừng tại Phase 00.
- [ ] Ngoại kiểm đầy đủ CASE-001, alignment video, quyền redistribution: **chưa đạt**, không cần giả hoàn tất để bàn giao foundation.
- [ ] Audience evidence, measured duration, inter-rater calibration, exact generation replay: **chưa thực hiện/chưa đủ khả năng**.
- [ ] Người dùng chấp nhận Phase 00 và ủy quyền Phase 01: **chờ review**.

Trạng thái bàn giao: foundation và thí nghiệm thăm dò được thực hiện với giới hạn công khai. User acceptance chưa được suy ra từ việc tạo tài liệu hay các checks PASS.
