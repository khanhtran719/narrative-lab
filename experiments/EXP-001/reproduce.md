# EXP-001 — tái kiểm tra và tái thực hiện

Mục đích: người khác có thể audit cặp bản thảo đã lưu mà không cần API, và hiểu giới hạn khi sinh lại. Chạy từ gốc repository, Python 3 tiêu chuẩn; không cài dependency. Bản CSV CASE-001 không cần cho EXP-001.

## Audit input và output đã đóng băng

```sh
python3 - <<'PY'
from pathlib import Path
import hashlib, json
freeze=json.loads(Path('experiments/EXP-001/input-freeze.json').read_text())
for f, expected in freeze['sha256'].items():
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==expected, f
for condition in 'ab':
    root=Path('experiments/EXP-001')
    raw=root/f'raw/version-{condition}-initial.md'
    final=root/f'version-{condition}.md'
    assert raw.read_bytes()==final.read_bytes()
    count=len(final.read_text().split())
    assert 560<=count<=650
    print(condition, count, hashlib.sha256(final.read_bytes()).hexdigest())
print('PASS: input hashes, initial/final identity, length')
PY
```

Đếm whitespace không xác nhận số từ ngôn ngữ học hay phút đọc. Hash không xác nhận tính đúng của dữ kiện.

## Tính lại oracle bằng tiền đồng

```sh
python3 - <<'PY'
from decimal import Decimal as D
price, cost, fixed, depreciation, repair = map(D, ['60000','20000','12000000','2000000','1200000'])
normal_orders=12*30
lost_orders=(12-8)*4
actual_orders=normal_orders-lost_orders
normal_cash=normal_orders*(price-cost)-fixed
actual_cash=actual_orders*(price-cost)-fixed-repair
assert normal_orders==360 and lost_orders==16 and actual_orders==344
assert normal_cash==2400000
assert normal_cash-depreciation==400000
assert actual_cash==560000
assert actual_cash-depreciation==-1440000
assert D('10000000')+actual_cash==10560000
assert 14*30*(D('50000')-cost)-fixed==600000
print('PASS: financial implications of simulation assumptions')
PY
```

Sau phép tính, đọc script theo đoạn và đối chiếu S1–S12, CF-01…08 và tám chiều rubric. Editorial score không được xác nhận bằng các assertions này. Muốn chấm lại: chốt snapshot/hash, ghi reviewer có biết phương pháp không, chấm anchor và rationale gốc trước đọc evaluation hiện có. Không ghi đè kết quả cũ.

## Sinh lại hai bản

1. Lấy input-freeze, packet, protocol, rubric và prompts đúng revision. Chọn cùng role/model snapshot/config nếu có; nếu thiếu ghi unknown/deviation.
2. Mở hai context mới, mỗi context chỉ được xem chung packet và condition tương ứng; dùng invocation template lưu trong prompts. Không cho condition sau đọc output trước; lưu toàn bộ context bổ sung thực sự đọc.
3. Lưu development artifact và initial; chỉ sửa length/format nếu vi phạm, lưu từng revision. Không best-of selection; không sửa riêng B sau thấy điểm A.
4. Reviewer khác authors, cùng rubric; nếu ẩn condition hãy lưu mapping và khả năng reviewer đoán được. Không claim blind chỉ vì đổi nhãn.
5. Tạo RUN-ID mới với model/config/unknowns, input/output hashes, deviations và review. Không thay thế RUN-001. Không chạy lại tự động trong Phase 00 này.

Snapshot backend, seed, temperature và full system prompt của RUN-001 không quan sát được. Tái thực hiện được phương pháp không đồng nghĩa văn bản giống byte-for-byte hoặc đã tái lập hiệu quả nhân quả.
