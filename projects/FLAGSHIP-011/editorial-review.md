# S3 — Trạng thái phản biện độc lập

**BLOCKED — chưa có báo cáo của reviewer.** Đây là hồ sơ thực thi, không phải critique. Không có điểm, verdict thẩm mỹ hoặc findings do một reviewer chưa chạy tạo ra.

Task `n011-editorial-1`, A2 `n011-independent-critic-1`, được add/start trước dispatch. Whole draft `draft-v1.md` v1, SHA-256 `c9720a3a888a673a0f63d25b81650904bb3677d964d118531462d2310e04ed9c`, cùng structured brief, prose brief, core identity, S3 và EDR1–4 đã được đưa đủ vào [packet](review-input.md). [Manifest](review-packet.json) ghi hashes và phạm vi; không có desired verdict, development notes hoặc điểm cũ. Đã preflight bytes của từng phần. Việc cấp đủ input **không chứng minh reviewer đã đọc**.

|Lượt|Kết quả quan sát|Phạm vi review thật|
|---|---|---|
|1|[Receipt](review-execution.json): CLI exit1 sau 0,194giây; sandbox chặn khởi tạo in-process app-server client. Không có model session/output.|Chưa đọc; không critique.|
|2|[Receipt](review-execution-2.json): sau escalation được phép, runtime có thread ID nhưng trả HTTP429, reconnect5lần rồi turn.failed; exit1 sau37,013giây.|Không có output để xác nhận đọc; không critique.|

Đã yêu cầu `gpt-6-astra`, `ultra`, `priority` theo lựa chọn của user; đây là generic specialist assignment dùng S3, không phải custom-role TOML. Serving model không được attested. CLI ephemeral, reviewer sandbox read-only; không chạy thử write denial nên không claim đã kiểm enforcement. Không có token/cost telemetry thành công. Reservation900giây là hai lượt450, không phải thời gian model đã dùng. Logs tạm không được đưa vào repo; các event kết thúc/lỗi cần thiết nằm trong receipts.

Theo [foundation contract](../../studio/contracts.md), hai attempts của lineage đã hết; task được finish FAILED rồi retire, giữ nguyên bằng chứng và budget. Không tạo task mới đổi tên để lách retry. **G3/G4/G5 vẫn PENDING.** Yêu cầu “tiếp tục” được dùng để hoàn thành phần độc lập còn làm được; không diễn giải là quyền sửa retry policy hoặc tự cấp gate.

## Phần tác giả đã làm tiếp

Đọc trọn draft, tự biên tập thành [candidate-script.md](candidate-script.md), ghi [revision log](revision-log.md) và [scoped S4 self-audit](integrity-review.md). Đây chưa phải vòng targeted revision sau independent critique. Không tạo `final-script.md` mang danh bản đã hoàn tất quy trình.

Các điểm tự biên tập và giới hạn còn lại là nhận định của cùng tác giả. Không chuyển chúng thành raw reviewer records hoặc dùng để cấp G3. Để đóng commission vẫn cần reviewer độc lập đọc toàn bản hiện hành, xử lý kết luận, rồi kiểm lại đúng final. Việc mở thêm lượt delegated sau lineage này cần quyết định replan có căn cứ của người điều phối/người dùng theo contract, không tự reset lịch sử. Có thể dùng phản biện của một người thật nếu thực sự nhận được và có provenance.
