# Narrative Lab — working agreement

Áp dụng cho toàn repository. Đọc [charter](docs/lab-charter.md), [scope](docs/scope-and-boundaries.md) và [methodology](docs/research-methodology.md) trước thay đổi nghiên cứu. Hướng dẫn global và quyền của người dùng vẫn áp dụng.

- Chỉ Phase 00; dừng ở báo cáo bàn giao để người dùng review. Phase 01 cần yêu cầu tiếp theo.
- Đầu ra: kịch bản và hồ sơ nghiên cứu. Không storyboard, hình ảnh, video, camera, animation, âm thanh, film production, frontend/backend.
- Research trước implementation. Tái sử dụng chuyên gia/skill có sẵn; không tạo agent, skill hoặc framework chỉ từ tên gọi hay một case thành công.
- Tách `SOURCE` (nguồn nói), `INTERPRETATION` (nhận định), `HYPOTHESIS` (giả thuyết), `VERIFIED` (đã kiểm tra với oracle cụ thể), `SIMULATION` (hư cấu/giả định). Nguồn nói X không xác minh X đúng.
- Mọi finding quan trọng có case/source ID và locator (timestamp + CSV Index, trang hoặc đoạn); ghi counterevidence, phạm vi và hạn chế.
- Không bịa nguồn, timestamp, dữ liệu, model/config, lượt chạy hay phản hồi khán giả. Không suy retention từ văn bản.
- Không tái phân phối transcript khi quyền chưa rõ. Raw người dùng cung cấp chỉ đọc cục bộ; `.gitignore` không thay thế kiểm tra quyền trước commit/publish.
- Với số liệu, ghi đơn vị, kỳ, mẫu số, giả định, công thức; phân biệt dòng tiền, lợi nhuận và vốn ban đầu.
- Áp dụng [rubric](benchmarks/script-quality-rubric.md); critical failure chặn chấp nhận dù tổng điểm cao.
- Giữ phạm vi sửa của từng người/agent riêng; không ghi đè công việc khác. Không tạo thêm chuỗi quản lý. Review độc lập phải thật sự khác người sinh output.
- Mỗi sub-phase kiểm tra gate trong [execution plan](docs/execution-plan.md). Commit nhỏ và có chủ đề; không stage raw nguồn hoặc secrets. Không push/publish mặc định.
- Không có code runtime trong Phase 00. Tài liệu kiểm tra bằng đọc chéo, link/schema, phép tính và replay thủ công; không tạo test giả cho prose.
