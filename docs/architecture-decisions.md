# Architecture decisions — Phase 00

Dùng để giải thích cấu trúc tài liệu, không là software architecture spec.

| ID | Quyết định và lý do | Phương án khác / trade-off | Điều kiện xem lại |
|---|---|---|---|
| ADR-001 | Markdown + YAML + Git, không runtime: task chủ yếu đọc/viết/đối chiếu | Database/search tự động chưa có quy mô cần; manual dễ bỏ sót | Corpus lớn đến mức link/search/checklist không đủ |
| ADR-002 | Raw pointer + SHA-256, không commit transcript chưa rõ quyền | Commit raw dễ replay nhưng tái phân phối ngoài quyền | Có license/consent phù hợp cho từng source |
| ADR-003 | Source, interpretation, hypothesis, verification, simulation tách rõ | Một trường “confidence” làm mất phạm vi kiểm chứng | Tích hợp nhiều loại evidence cần schema cụ thể hơn |
| ADR-004 | Tái dùng research_assistant/ai_engineer; không tạo role mới | Tạo 10 role tăng overhead và chưa có evaluation | Workflow lặp lại với bottleneck và contract cụ thể |
| ADR-005 | Rubric thủ công + arithmetic oracle cho EXP-001 | Một tổng điểm AI dễ che critical errors | Corpus/reviewer đủ để hiệu chuẩn thang điểm |
| ADR-006 | Hai bản short script dùng cùng packet, ghi confounds | API harness có seed/config sẽ kiểm soát tốt hơn nhưng không cần/có config hiện tại | Cần kết luận so sánh nhân quả hoặc run quy mô |

Templates là biểu mẫu nghiên cứu, không claim kỹ thuật đã validated. Rubric/quality gates là quy ước quản trị để kiểm đầu ra, không bằng chứng rằng cấu trúc chuyện nào cũng hiệu quả.

## Phase 01 — quyết định trong scope đã được giao

| ID | Quyết định và lý do | Trade-off / điều kiện xem lại |
|---|---|---|
| ADR-007 | Giữ bytes EXP-001/rubric cũ; bổ sung rubric narrative riêng, không gộp hai tổng | Có hai bảng điểm cần đọc; tổng narrative không xóa CF. Chỉ sửa rubric tương lai sau calibration mới, không sửa retroactive frozen experiment |
| ADR-008 | Hai vòng review: narrative trước packet, integrity sau; randomized IDs và raw score locks | Giảm lộ condition ở vòng narrative nhưng shared filesystem/cách viết/độ dài packet vẫn có thể lộ. Không gọi double-blind hoặc OS isolation |
| ADR-009 | Dữ liệu nghiên cứu mở + prompt A/B khác nhau, cùng quyền sáng tạo/length/revision; fresh contexts | Giữ ecological freedom nhưng plot/model variance không tách; không đủ causal attribution từng pattern. Có thể cần matched-scene ablation sau này |
| ADR-010 | Corpus có admission có điều kiện và contrasting cases; không ép tỷ lệ bằng nguồn giả | Thiếu primary Vietnamese immersive case/canonical CASE-003 còn hiển thị. Khi có nguồn thật đủ điều kiện mới mở rộng |
| ADR-011 | Tái sử dụng Markdown/YAML/JSON, tính toán cục bộ và existing specialists; playbook là tài liệu thử nghiệm | Không có service/frontend/backend hoặc production role/skill mới. Nhược điểm manual checks và reviewer variance được ghi, chưa có nhu cầu kiến trúc lớn hơn |
| ADR-012 | Flagship dùng kết quả nghiên cứu để biên tập có chủ đích sau experiments; giữ draft và mọi targeted revisions | Đây là demonstration tối ưu qua critique, không đối chứng hoặc bằng chứng tổng quát. Đánh giá final riêng và giữ điểm yếu, không dùng ngưỡng tùy ý để tuyên bố xuất bản |
