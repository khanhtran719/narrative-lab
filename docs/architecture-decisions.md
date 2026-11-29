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
