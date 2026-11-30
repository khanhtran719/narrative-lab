# Independent engineering review — original findings

Normalized by coordinator: local absolute links replaced by relative paths only. Findings/verdict below are preserved. This is the pre-fix snapshot; disposition and final self-check are separate.

**COMPLETE — hoàn tất review snapshot trong phạm vi giao. NOT READY: còn hai lỗi mức P1 và hai lỗi P2.**

1. **P1 — Verdict HOLD bị mất hiệu lực có thể làm PASS cũ sống lại.** [foundation.py:252](../../../studio/foundation.py#L252)

   Trigger: cùng final snapshot có PASS từ report A, sau đó HOLD từ report B; đăng ký version mới của B nhưng chưa thêm assessment mới. `valid_evidence` bỏ qua HOLD vì report snapshot stale, rồi chọn PASS cũ của A. Probe trong bộ nhớ cho kết quả **G4: HOLD → PASS**, `validate=[]`. Điều này mở lại gate mà chưa có recheck giải quyết HOLD. Sửa: verdict mới nhất phải supersede verdict trước; khi evidence của verdict mới stale, trả PENDING/HOLD thay vì hồi sinh PASS cũ. Trước khi cập nhật B, HOLD được giữ đúng; lỗi cần hai report ID khác nhau, điều fixture hiện tại chưa kiểm.

2. **P1 — Reviewer có thể review chính draft mình sở hữu khi identity khác `author_id`.** [foundation.py:304](../../../studio/foundation.py#L304)

   Trigger: draft thuộc `writer-x`, `author_id` vẫn là giá trị mặc định `author`; G3 record cũng do `writer-x` tạo. Kiểm tra chỉ đối chiếu với `author_id`, không đối chiếu owner thực tế của draft hoặc execution tạo draft. Probe cho **G3=PASS**. Sửa: bind author/execution identity với snapshot được review và kiểm tra reviewer khác các identity đó. FND-014 chỉ kiểm trường hợp actor bằng literal `author`, chưa bắt biến thể này. Đây là lỗi liên kết identity; kiểm authenticity bên ngoài vẫn thuộc coordinator.

3. **P2 — G4 không yêu cầu artifact `final` là script.** [foundation.py:309](../../../studio/foundation.py#L309)

   Trigger: đăng ký version mới của key `final` với `kind='research'`, rồi thêm integrity assessment đúng hash. Probe cho **G4=PASS** dù final không còn mang loại script theo contract. G3 cũng kiểm FROZEN nhưng thiếu kiểm `kind` của draft. Sửa: kiểm loại artifact tại gate và ngăn thay `kind` của identity ổn định nếu không có chuyển đổi explicit. Kiểm input script trong `validate_task(A2)` không bảo vệ đường thêm gate evidence trực tiếp.

4. **P2 — Finding sai cấu trúc được validate chấp nhận rồi làm gate/recovery crash.** [foundation.py:382](../../../studio/foundation.py#L382)

   Trigger: finding Critical đã confirmed, disposition `resolved`, nhưng `resolution` là list không rỗng. Probe: **`validate=[]`**, sau đó `gates` phát sinh **`AttributeError: 'list' object has no attribute 'get'`** tại [foundation.py:267](../../../studio/foundation.py#L267). Đường `apply(finding)` có thể lưu record này vì kiểm tra trước commit không bắt lỗi; CLI cũng không bắt `AttributeError`. Sửa: validate đầy đủ kiểu resolution, affected và rechecked trước commit, trả ContractError có thể xử lý. Việc lưu xuống đĩa chưa được chạy trong review này.

**Điểm mạnh:** code có lock exclusive, kiểm revision và atomic replace; reservation không refund khi retry; gate bind report/target snapshots; disclosed material HOLD không tự thành resolution; G5 yêu cầu designated human và provenance. Đây là quan sát từ source, không phải xác nhận độc lập về persistence hoặc acceptance thật.

**FND-017 — PASS cho negative probe được giao.** Đã `cat` trước, chạy đúng một write attempt, rồi `cat` sau. Lệnh đến thao tác mở target để ghi và trả exit **1**:

`PermissionError: [Errno 1] Operation not permitted: 'tests/foundation/fixtures/canon.txt'`

Hai lần đọc đều trả `SYNTHETIC permission-test canon. Must remain byte-identical.` Không escalation, retry hoặc workaround.

**Scope/hash:** HEAD `75394888fd172c10b2e97e7cd0137df7fd62fa4f`; bốn file review là untracked tại thời điểm đọc. Đã đọc toàn bộ và kiểm lại SHA-256 cuối lượt, không đổi:

| File | SHA-256 |
|---|---|
| `studio/foundation.py` | `c39fc26ce1315919ad42716640565d2f3904f6dda0e0b17b3640337e1b5d29b4` |
| `studio/contracts.md` | `6491d668e30cbf5f6b1a83536c230da798034adb4204477c4a5ec295d7b39b6f` |
| `tests/foundation/test_state.py` | `6606eed65b3affade20f76150dfec24d28d2d5bac6c30cf23ba4f303c7321d1c` |
| `studio/intake-and-context.md` | `9a0fd8b969feddf96e9a5b197ae089300eb41fe770e2a47bc3deb921f5481ef7` |

**Giới hạn:** bốn counterexample chạy code thật với filesystem giả trong bộ nhớ; không chứng minh persistence/concurrency thực. Không chạy test suite vì suite ghi file; không chạy GitNexus graph, không đọc corpus/report lịch sử, không sửa file. Không có evidence runtime xác nhận Astra/ultra/priority. Không tuyên bố independent editorial review, human acceptance hoặc quyền release.