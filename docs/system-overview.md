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

G1 research readiness → G2 architecture → G3 independent draft critique/reconciled findings → G4 current-final scoped integrity → G5 actual human acceptance. [Contract](../studio/contracts.md#gates-và-stages) là nguồn semantics.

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
