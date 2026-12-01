# Narrative Lab foundation — experimental

Điểm vào cho coordinator trong repository. Có intake/routing, task và artifact contracts, state checks và resume. **Có S1–S4 experimental repo-local; coordinator trực tiếp điều phối, chưa có autonomous writing pipeline hoặc production admission.** Với một yêu cầu mới, đọc [core identity](core-identity.md) và [intake/context](intake-and-context.md); chỉ nạp [contracts](contracts.md) khi bắt đầu task/state. Người dùng không phải điền một form lớn.

Ví dụ: “Viết kịch bản khoảng 30 phút về kinh tế của một xưởng may nhỏ.” Coordinator ghi brief ngắn: phần user đã cho, default, assumption và câu hỏi trọng yếu. Nếu địa phương/thời kỳ chưa rõ, vẫn chuẩn bị câu hỏi nghề; không xác nhận luật áp dụng. Giữ ambition/vision/experience gap. Chưa có research/draft thì readiness là chưa đủ, không tạo success giả.

## Dùng utility

Python ≥3.9, standard library, chạy từ repo root. Không cần install.

```sh
python3 studio/foundation.py init /private/tmp/narrative-demo --project DEMO --topic 'Kinh tế xưởng may nhỏ'
python3 studio/foundation.py check /private/tmp/narrative-demo
python3 studio/foundation.py resume /private/tmp/narrative-demo
python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v
python3 tests/foundation/walkthrough.py /private/tmp/narrative-walkthrough
```

`init` tạo brief JSON và state mới, từ chối ghi đè. CLI `apply PROJECT ACTION_JSON --revision N` chạy một thao tác đã chốt trong [contract](contracts.md), kiểm before/after, lock và atomic replace state. Không tự dispatch, tìm nguồn, viết script, authenticate reviewer hay xin human approval. Coordinator kiểm semantic output trước khi nhập acceptance evidence. Dùng project mới có quyền; không init lên flagship cũ.

`check` exit 0 nghĩa state/artifacts/gates nhất quán **ở stage hiện tại**, không có nghĩa hoàn tất truyện. `resume` chỉ đọc và trả next action; chưa triển khai specialist thì dừng đúng boundary, không bịa output. Trạng thái gate được suy lại từ actual files, không tin nhãn PASS do người sửa JSON điền.

## Đọc theo việc

- [Intake, profiles và context](intake-and-context.md): chọn việc và gói đọc; không filesystem read ACL.
- [Contracts](contracts.md): owner, versions, gates, recovery và portable evidence.
- [S1–S4 implementation contracts](skill-contracts.md): trách nhiệm, handoff và trạng thái triển khai; chưa production admission.
- [Findings supplement](../docs/phase-03.1-findings-supplement.md): provenance mới, không sửa lịch sử.
- [Tests và oracles](../tests/foundation/README.md): tests thật, synthetic và chưa chạy tách riêng.

Phase 03.1 không thay standards/rubrics cũ. Foundation là công cụ hỗ trợ coordinator đáng tin cậy; không chống người có quyền ghi repo cố tình giả receipt. Read-only role instruction không là sandbox; cần runtime denial đã quan sát nếu muốn claim enforcement.

Hardening dùng schema 2; state v1 fail closed, xem [compatibility policy](contracts.md#schema-compatibility--hardening-patch). Task acceptance cần receipt JSON mới bind task/attempt/inputs/outputs; retire và replacement giữ attempts/budget. [Báo cáo hardening](../docs/phase-03.1-hardening-report.md) lưu bằng chứng mới; không thay receipts lịch sử. Walkthrough hiện hành dùng schema 2 và dừng tại G5 PENDING.


## Editorial & Integrity — Phase 03.2

- [S3 — narrative-editorial-review](../skills/narrative-editorial-review/SKILL.md): reviewer độc lập đọc toàn script, giữ strengths, trả findings gắn version/hash. Đây là skill được coordinator nạp bằng đường dẫn, không tự cài global hay tự dispatch.
- [S4 — narrative-integrity-audit](../skills/narrative-integrity-audit/SKILL.md): audit claim/chronology/financial và phạm vi nguồn; dùng [ledger helper contract](integrity-contract.md) khi cơ chế phù hợp. CLI chỉ kiểm số học mô phỏng, không tự cấp G4.
- [Ca thử và evidence](../tests/editorial/README.md), [bàn giao](../docs/phase-03.2-final-report.md). Stage/gate/state tiếp tục dùng foundation schema 2; không có orchestrator mới. Human acceptance vẫn cần người thật trên phiên bản hiện hành.

`python3 -m unittest discover -s tests/editorial -p 'test_*.py' -v`

Ví dụ `python3 studio/integrity.py tests/editorial/fixtures/timing-ledger.json` chủ ý exit 1: tiền cuối kỳ dương nhưng đã thiếu 40 ở ngày thanh toán. Đây là fixture lỗi, không lỗi runner.

## Research & Writing — phần còn lại Phase 03

- [S1 — narrative-industry-research](../skills/narrative-industry-research/SKILL.md): evidence phục vụ câu hỏi trung tâm, kiểm xuất xứ/phạm vi/gaps; không đủ nguồn thì giữ PARTIAL.
- [S2 — narrative-journey-writing](../skills/narrative-journey-writing/SKILL.md): một writer sở hữu journey, toàn draft và revision; nạp module theo việc, không chia chương cho nhiều writer.
- [Forward-test results](../tests/research-writing/results/adjudication.md): hai lượt độc lập với input có phản chứng; không chứng minh chất lượng dài hạn hay lợi thế phổ quát.
- [Pilot tích hợp](../projects/PILOT-003-01/brief.md): câu chuyện nghề sửa trang phục, state live và review riêng. Trạng thái thật đọc bằng `check`/`resume`; đủ G4 vẫn chưa có G5.

Dispatch chỉ được thực hiện sau `add_task` và `start` thành công. Deep profile tối đa **450 giây mỗi task**, 1800 giây reservation/project. Supervisor chịu trách nhiệm timeout thực; không suy rằng shell tiếp tục nghĩa state đã chấp nhận. Khi process chạy ngoài contract, giữ receipt thật và reconcile sai lệch, không tạo lịch sử task giả. [Pilot reconciliation](../projects/PILOT-003-01/review/dispatch-reconciliation.md) ghi một lỗi điều phối đã quan sát.

Ledger pilot dùng JSON native; helper `integrity.py` không đọc mọi schema. Chỉ dùng helper khi đúng contract, hoặc kiểm phép tính native và lưu oracle/phạm vi. Không chuyển schema bằng cách bỏ mất giao dịch.

[Bàn giao toàn Phase 03](../docs/phase-03-final-report.md) và [kịch bản pilot cuối](../projects/PILOT-003-01/final-script.md) đã có. Internal G1–G4 PASS trong phạm vi hồ sơ; G5 PENDING chờ người dùng, không tự mở phase tiếp.

## Phase 04 — portfolio diversity validation

[Audit04.1](../docs/phase-04.1-final-report.md) đã được bàn giao với blocker review độc lập. Người dùng sau đó cho phép [hoàn tất Phase04](../docs/phase-04-completion-plan.md). S1/S2/S3 có bổ sung nhỏ cho quyền/vị thế, chọn concept và comparative scope; standards/foundation/S4 giữ nguyên. Đây là thay đổi experimental cần actual output và forward evidence, chưa production admission. Historical index chỉ giúp chọn đoạn so sánh; không quota hoặc plot template.
