# Lab charter

Mục đích: xác định Narrative Lab phục vụ điều gì, ai quyết định và khi nào một kết quả được bàn giao.

## Vision và mission

Vision: AI có thể viết kịch bản sâu, hợp logic, giàu cảm xúc trên nền hiểu biết kiểm tra được. Mission Phase 00: tạo hồ sơ nghiên cứu truy vết được, phương pháp đánh giá dùng chung, một case phân tích và một thử nghiệm thăm dò để tìm câu hỏi tiếp theo. Không coi một demonstration là xác nhận hiệu quả.

Đầu ra cuối của lab: kịch bản hoàn chỉnh và research dossier hỗ trợ; mô hình kinh tế hoặc mô phỏng chỉ là công cụ phục vụ câu chuyện. Thể loại quan tâm: economic, immersive life simulation, documentary, historical, business/career, social và psychological storytelling.

## Nguyên tắc

Research trước implementation; evidence trước giả định; thử nghiệm trước chuẩn hóa; chất lượng trước số lượng; cấu trúc tối thiểu trước complexity. Tách thực tế/hư cấu, không bịa nguồn, không coi kỹ thuật đúng mọi nơi, giữ nguồn đến finding, chỉ tạo agent/skill khi có nhu cầu và bằng chứng. Kỹ thuật tổng hợp để tái sử dụng, không sao chép giọng một tác giả.

## Quyết định và trách nhiệm

Research owner chịu provenance và độ đúng locator; narrative owner chịu logic nhân vật/cấu trúc; editorial reviewer phản biện cả điểm mạnh và lỗi; coordinator hòa giải bằng chứng và giữ scope. Một người có thể kiêm vai nhưng phải ghi self-review. Không tự gắn chức danh thành credential. Người dùng quyết định chấp nhận Phase 00 và có mở Phase 01 hay không.

Quyết định nhỏ, đảo ngược được: owner xử lý trong scope. Tranh chấp claim: giữ cả hai diễn giải, ưu tiên bằng chứng trực tiếp, không bỏ phiếu để biến giả thuyết thành fact. Đổi rubric sau thấy output: tạo revision và chấm lại cả hai, ghi deviation. Quyết định kiến trúc đáng kể ghi lý do và điều kiện xem lại ở [architecture decisions](architecture-decisions.md).

## Definition of Done

Một dossier đủ dùng có câu hỏi, phạm vi, nguồn/quyền/trạng thái, findings có locator, phản chứng, claim ledger, hạn chế và bước tiếp theo. Một script đạt bàn giao có causal chain/chronology nhất quán, mọi claim vật chất được hỗ trợ hoặc gắn SIMULATION, đáp ứng brief, có editorial review và không còn critical failure mở. Điểm cao không thay fact-check hoặc business acceptance.

Phase 00 hoàn thành thực thi khi deliverables yêu cầu tồn tại, checks đã chạy được ghi, phần blocked/not-run không bị gọi là pass, báo cáo và Git có thể review. Điều này chưa phải user acceptance. Dừng sau bàn giao.

## Ủy quyền Phase 01

Người dùng đã chấp nhận Foundation tại baseline a0edf29 và giao Phase 01. Mission hiện hành: nghiên cứu nhiều tác giả, kiểm khả năng tự thiết kế hành trình từ dữ liệu mở, đánh giá độ sâu research, biên tập narration và hoàn thành một flagship có critique/revision. Execution plan và acceptance tại [Phase 01](phase-01-execution-plan.md); không tự mở Phase 02. Các mô tả Phase 00 ở trên là phạm vi lịch sử, không thu hồi ủy quyền mới.
