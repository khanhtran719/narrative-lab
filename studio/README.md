# Narrative Lab foundation — experimental

Điểm vào cho coordinator trong repository. Có intake/routing, task và artifact contracts, state checks và resume. **Chưa có executable S1–S4 hoặc pipeline tự viết kịch bản.** Với một yêu cầu mới, đọc [core identity](core-identity.md) và [intake/context](intake-and-context.md); chỉ nạp [contracts](contracts.md) khi bắt đầu task/state. Người dùng không phải điền một form lớn.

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
- [S1–S4 implementation contracts](skill-contracts.md): phần chuẩn bị, chưa admission skill.
- [Findings supplement](../docs/phase-03.1-findings-supplement.md): provenance mới, không sửa lịch sử.
- [Tests và oracles](../tests/foundation/README.md): tests thật, synthetic và chưa chạy tách riêng.

Phase 03.1 không thay standards/rubrics cũ. Foundation là công cụ hỗ trợ coordinator đáng tin cậy; không chống người có quyền ghi repo cố tình giả receipt. Read-only role instruction không là sandbox; cần runtime denial đã quan sát nếu muốn claim enforcement.

Hardening dùng schema 2; state v1 fail closed, xem [compatibility policy](contracts.md#schema-compatibility--hardening-patch). Task acceptance cần receipt JSON mới bind task/attempt/inputs/outputs; retire và replacement giữ attempts/budget. [Báo cáo hardening](../docs/phase-03.1-hardening-report.md) lưu bằng chứng mới; không thay receipts lịch sử. Walkthrough hiện hành dùng schema 2 và dừng tại G5 PENDING.
