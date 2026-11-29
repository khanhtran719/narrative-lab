# Narrative Lab

Phase 01 hiện được ủy quyền: xem [execution plan](docs/phase-01-execution-plan.md) và [findings tracker](docs/phase-01-findings-tracker.md). Phase 00 đã được người dùng chấp nhận với phạm vi Foundation; các artifact của phase đó được giữ như hồ sơ lịch sử.

Phòng R&D về chất lượng kịch bản: nghiên cứu chuyên ngành → thế giới/nhân vật → quyết định và hệ quả → cấu trúc → viết → phản biện và fact-check.

Phase 00 đặt nền nghiên cứu và thử nghiệm; không phải hệ thống tự động viết kịch bản đã được chứng minh. Không bắt chước tác giả cụ thể. Không có pipeline sản xuất phim.

Bắt đầu từ [charter](docs/lab-charter.md), [kế hoạch thực hiện](docs/execution-plan.md), [rubric 100 điểm](benchmarks/script-quality-rubric.md), [CASE-001](research/corpus/CASE-001/README.md), [EXP-001](experiments/EXP-001/protocol.md) và [bàn giao Phase 00](docs/phase-00-final-report.md).

| Thư mục | Cách sử dụng |
|---|---|
| docs/ | Governance, phương pháp, roadmap, báo cáo và quyết định |
| research/corpus/ | Hồ sơ từng case; nguồn thô chỉ khi quyền cho phép |
| research/sources/ | Provenance và claim-source mapping, không kho tải transcript |
| research/synthesis/ | Tổng hợp có locator, không trộn giả thuyết với kết quả |
| knowledge/ | Tri thức chuyên ngành đã kiểm tra, có thời hạn/phạm vi |
| patterns/ | Kỹ thuật ứng viên, phản ví dụ và bằng chứng thử nghiệm |
| frameworks/ | Chỉ nhận mô hình tổng hợp đã có nhu cầu và bằng chứng |
| agents/, skills/ | Điều kiện admission; chưa có production agent/skill |
| templates/ | Biểu mẫu dùng trong intake, phân tích và discovery |
| experiments/ | Input/prompt/output/config/review theo từng run |
| benchmarks/ | Rubric và điều kiện không được chấp nhận |
| projects/ | Hồ sơ kịch bản riêng khi được giao; chưa có dự án Phase 01 |

Tất cả ngày nghiên cứu dùng Asia/Ho_Chi_Minh, ngày khởi tạo 2026-11-29. Tài liệu tiếng Việt; ID/field giữ tiếng Anh để dễ đối chiếu. Xem [kiểm chứng nguồn](docs/source-verification-policy.md) trước sử dụng lại dữ liệu.

## Tái kiểm tra

Không cần cài package. Dùng Python 3 tiêu chuẩn để đọc CSV/JSON và Ruby/Psych có sẵn để parse YAML (PyYAML không có, không cài thêm); công thức EXP-001 có bảng oracle để kiểm bằng máy tính độc lập. Mở lần lượt protocol → input → prompts → manifest → output → evaluation. Snapshot/hash lưu trong manifest và [verification record](docs/verification-record.md). Chạy lại model có thể tạo văn bản khác; không hứa bit-for-bit replay.
