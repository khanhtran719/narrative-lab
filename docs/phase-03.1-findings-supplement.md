# Findings supplement — Phase 03.1

Liên kết [known failure modes](../standards/known-failure-modes.md); không sửa record frozen. P1: External Editorial Review — Phase 01.1, định nghĩa F21–F28 do người dùng cung cấp lại trong master task Phase 03.1 §5. Không truy xuất được toàn original review/conversation. P2: mapping F62–F68 từ external review FLAGSHIP-004 được người dùng xác nhận lại tại cùng §5; mapping confirmed không có nghĩa finding resolved. P3: engineering findings mới của master task §5, verified behavior phải xem test evidence.

|ID / tên|Provenance / status|Owner|Handling|Verification / giới hạn|
|---|---|---|---|---|
|F21 — Character Abstraction|P1; definition recovered, OPEN|S2/S3|Nhân vật là người có đời sống/quyền chọn, không đại diện mô hình|Đọc actual choices/stakes. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F22 — Research Voice Leakage|P1; definition recovered, OPEN|S2/S3|Tách dossier khỏi narration|Đọc lời dẫn và đoạn giải thích. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F23 — Insufficient Personal Stakes|P1; definition recovered, OPEN|S2/S3|Gắn kết quả với đời sống|Đọc stakes qua hành động. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F24 — Modular Narrative|P1; definition recovered, OPEN|S2/S3|Kiến thức/sự kiện trước đổi giai đoạn sau|Deletion/dependency trên actual text. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F25 — Mechanical Immersion|P1; definition recovered, OPEN|S2/S3|Quyền biết/quyền chọn thay đổi đại từ|Đọc full perspective. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F26 — Weak Narrative Momentum|P1; definition recovered, OPEN|S2/S3|Không giải đáp discovery trước chức năng tò mò|Đối chiếu setup/reveal. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F27 — Numerical Density|P1; definition recovered, OPEN|S2/S3/S4|Số có chủ thể/kỳ/decision|Textual và human listening. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F28 — Workflow Overhead|P1; definition recovered, OPEN|A0|Context theo nhiệm vụ, không hồ sơ vô ích|Observed calls/output; chưa có cost comparison. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F62 — Ambition Specificity|P2; mapping confirmed, OPEN/PARTIAL historical|S2/S3|Tham vọng cụ thể đáng tin|Actual protagonist design. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F63 — Founder Idealization|P2; mapping confirmed, OPEN/PARTIAL historical|S2/S3|Blind spot có hậu quả; không ép ngốc|Actual decisions/counterevidence. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F64 — Recovery Compression|P2; mapping confirmed, OPEN/PARTIAL historical|S2/S4|Nối khách/capacity/giao/thu|Actual recovery và ledger. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F65 — Local Market Depth|P2; mapping confirmed, OPEN/PARTIAL historical|S1|Nguồn địa phương đúng mô hình|Practitioner/local source scope. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F66 — Supporting Character Utility|P2; mapping confirmed, OPEN/PARTIAL historical|S2/S3|Agency/lợi ích riêng|Actual supporting choices. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F67 — Knowledge Episode Fragmentation|P2; mapping confirmed, OPEN/PARTIAL historical|S2/S3|Kiến thức đổi chức năng sau|Dependency qua chương. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F68 — Founder Economic Sustainability|P2; mapping confirmed, OPEN/PARTIAL historical|S1/S2/S4|Phân biệt sống của công ty và chủ|Ledger/đời sống đúng phạm vi. Không đánh giá lại output cũ hoặc đóng finding bằng tài liệu.|
|F69 — Findings Provenance|P3; RECOVERED WITH LIMITS|A0|Giữ provenance/limits mới|Supplement + frozen-byte audit. Phần original review chưa phục hồi.|
|F70 — Workflow State Contract|P3; IMPLEMENTED + TESTED, bounded|A0|Versioned manifest, derived gates|FND-004–014. Semantic truth không do schema.|
|F71 — Skill Loading Granularity|P3; PARTIAL|A0/S1–S4|Context manifest, S2 modules|FND-015–016. Scope instruction không read ACL.|
|F72 — Test Oracle Design|P3; IMPLEMENTED + TESTED, foundation only|A0/QA|Requirement trước test; negative cases|Scenario matrix và receipts. Không chứng minh narrative quality.|
|F73 — Research Coverage|P3; PARTIAL|S1/A0|Central gaps và source origins|G1 negative tests. Source value cần judgment.|
|F74 — Resume & Recovery|P3; IMPLEMENTED + TESTED, local manifest|A0|Actual bytes, retries/budget/checkpoint|FND-019–024. Không recovery process/runtime memory tự động.|
|F75 — Portable Review Evidence|P3; IMPLEMENTED for new evidence|A2/A3/A0|Normalized permitted evidence|Review record/input hash check. Hash không thay raw đã mất.|
|F76 — Narrative Identity Enforcement|P3; PARTIAL|A0/S2|Default ambition/vision/gap; override|FND-001–003. Brief đúng chưa chứng minh script đúng.|

Disposition sau thực thi và trạng thái từng test được chốt trong [final report](phase-03.1-final-report.md), không lấy việc tạo file làm RESOLVED. F69 có thể khôi phục định danh trong phạm vi user restatement; narrative/practitioner/listening findings vẫn cần output/human evidence ngoài phase.

Verification closure: [actual results](../tests/foundation/test-results/results.md) nối scenario, execution và hậu review. F70/F74 có counterexamples thực và regression trên file tạm; outcome cũ không bị sửa. F71/F73/F76 vẫn PARTIAL vì context selector, coverage fields và intake identity chưa chứng minh chất lượng nguồn hoặc tác phẩm. F75 giữ review pre-fix và hashes; hậu sửa là coordinator tests, chưa có independent re-review. Không đóng các narrative findings bằng kết quả engineering.
