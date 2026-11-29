# Execution plan — Phase 00

Mục đích: quản lý phụ thuộc và kiểm tra từng sub-phase, không triển khai Phase 01. Bắt đầu 2026-11-29. Workspace ban đầu trống; đọc `~/.codex/AGENTS.md`, skill expert-orchestration và roster. Không có runtime/project có sẵn để tái sử dụng. Không cài dependency.

| Bước | Đầu ra | Gate trước bước phụ thuộc | Owner |
|---|---|---|---|
| 00.1 | Cấu trúc, AGENTS, README, changelog, Git | Đường dẫn đủ, không mã giả/placeholder | Coordinator |
| 00.2 | 9 tài liệu governance | Scope, evidence labels, DoD và admission thống nhất | Coordinator |
| 00.3 | 6 templates + corpus contract | Fields đầy đủ, null/unknown và quyền riêng biệt | Coordinator |
| 00.4 | CASE-001 analysis/map/claims/provenance | Parse toàn CSV, locator đúng, tính toán có oracle | Research Assistant, coordinator tích hợp |
| 00.5 | Candidate patterns | Từng pattern đủ trường, nguồn và phản ví dụ; chưa validated | Research Assistant |
| 00.6 | Rubric 100 | Tổng trọng số=100, anchors rõ, critical override | AI Engineer |
| 00.7 | Hai script giặt sấy + hồ sơ run | Input/prompt/rubric đóng băng trước viết; cả hai được cùng kiểm tra | Coordinator + authors + reviewer |
| 00.8 | 12 references thật | Link chính xác, access/transcript/rights không nhập nhằng | Research Assistant |
| Handover | Báo cáo, receipts, commit history | Link, YAML, số liệu, output/config nhất quán, Git sạch | Coordinator |

00.2/00.3 có thể soạn song song research nguồn, nhưng không dùng case chưa đọc để rút pattern; không viết baseline trước khi khóa input/protocol. Không đánh đồng file tồn tại với gate đạt. Biên bản gate và giới hạn thực tế ở [verification record](verification-record.md).

## Routing đã chọn

Research Assistant (`research_assistant`) tái sử dụng cho nguồn mở rộng và phân tích narrative với remit giới hạn; Principal AI Engineer (`ai_engineer`) cho thiết kế đánh giá. Narrative Researcher, Screenwriter, Editorial Director và Methodologist là trách nhiệm trong nhiệm vụ, chưa phải custom roles đã cài. Không tạo mười role tương ứng danh sách tầm nhìn. Skill video/stickman/game/frontend không phù hợp scope. Không dùng skill tạo skill vì chưa có kỹ thuật đủ admission.

## Phụ thuộc và dừng

CASE-001 chỉ phân tích sau khi nhận `KinhTeQuanPho.Script.csv`; video fetch thất bại nên không xác nhận bản CSV khớp video. Quyền raw chưa rõ → chỉ phân tích cục bộ và không stage raw. Thiếu metadata không được điền bằng suy đoán. Việc chấm editorial được thực hiện sau khi cả hai output chốt; báo cáo rõ blindness và confounds thực tế.
