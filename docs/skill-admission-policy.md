# Skill and agent admission policy

Dùng để ngăn chuẩn hóa sớm. Phase 00 không tạo production skill/agent narrative.

## Pattern → skill

`Candidate`: có occurrence và locator. `Hypothesis`: cơ chế có thể kiểm; effect chưa biết. `Tested`: có experiment với result và counterevidence, không mặc định thành công. `Validated-in-scope`: chỉ dùng sau nhiều trường hợp độc lập trong phạm vi xác định, negative cases, đánh giá có rater độc lập và checks đạt. Tên validated không bao hàm hiệu quả mọi thể loại. Một video hoặc một paired experiment không đủ.

Đề xuất admission ban đầu: ít nhất 3 case từ ít nhất 2 tác giả, 2 thử nghiệm trên brief khác nhau và ít nhất 1 counterexample được phân tích; protocol/inputs/outputs/reviews truy vết; hiệu ứng có ý nghĩa editorial được reviewer ngoài người viết tái nhận diện; không critical failure mở. Đây là ngưỡng quản trị để xem xét, không bảo đảm thống kê và không được lách bằng nhiều bản đăng cùng tác phẩm. Nếu claim về audience effect cần dữ liệu audience phù hợp; editorial rating không thay được.

Trước tạo skill: mô tả trigger, input/output, preconditions, failure modes, fallback/abstain, tài nguyên tối thiểu, tiêu chí regression và scope. Đối chiếu skill sẵn có trước. Người dùng review đề xuất admit; chưa có yêu cầu tạo ở Phase 00. Ghi version, bằng chứng, hạn chế và tiêu chí retire/revalidate khi thay domain/model.

## Agent admission

Chỉ đề xuất khi có trách nhiệm lặp lại cần context/tool/quyền riêng, workflow thủ công đã chạy và điểm nghẽn được ghi nhận. Có contract, stop/error behavior, owner, evaluation set, chi phí và quyền truy cập; so với dùng một specialist có sẵn hoặc checklist. Agent không được sinh chỉ vì một chức danh nghe hữu ích. Agent architecture không được quyết định trước câu hỏi nghiên cứu.

## Tài sản tri thức

Knowledge cần claim verified có phạm vi/ngày; pattern giữ hypothesis; framework cần tổng hợp nhiều pattern và nhu cầu thực tế, so với checklist đơn giản. Tất cả có counterevidence và đường retire. Các README rỗng nghiệp vụ là admission contracts có mục đích, không phải implementation giả.

## Lifecycle áp dụng cho discovery Phase 01

Phase 01 dùng Observed, Candidate, Hypothesis, Experiment-supported, Inconclusive, Rejected theo master task. Các nhãn này ghi rõ là quan sát cấu trúc, giả thuyết hoặc kết quả experiment trong scope; không tự tương đương Validated-in-scope hoặc admission production. Giữ trạng thái gốc Phase 00 trong hồ sơ lịch sử; catalog Phase 01 có evidence map riêng. EXP-002 kiểm workflow bundle và EXP-003 kiểm research packet, chưa isolate sáu patterns nên không tự nâng chúng từ điểm trung bình tốt. Phase 01 vẫn không cho phép tạo production agents/skills, kể cả khi một candidate đáp ứng một phần ngưỡng xem xét ở trên.
