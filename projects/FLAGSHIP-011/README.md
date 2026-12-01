# FLAGSHIP-011 — Những căn nhà không thuộc về bạn

**Bản đọc thử hoàn chỉnh đã tự biên tập; commission chưa hoàn tất vì thiếu phản biện độc lập.** Không thay kiến trúc, agents, skills hoặc standards của lab.

Đọc [kịch bản hiện hành](candidate-script-v2.md) trước: tiếng Việt, ngôi hai,9chương,ước tính23,4–26,6phút tại220–250đơn vị khoảng trắng/phút. Chưa có người đọc đo. [Draft đầu](draft-v1.md) và [candidate đầu](candidate-script.md) được giữ nguyên.

Linh có sáu năm môi giới, muốn lập một đội bán nhà bằng thông tin thật và sự theo sát giao dịch. Khi ra riêng, cô phải trả cho cả những tháng làm nhiều nhưng chưa nhận phí, trong lúc người bán, người mua và ngân hàng có những giới hạn khác nhau. Mô hình được tác giả chọn là công ty môi giới căn hộ thứ cấp đã hoàn thành tại khu Đông TP.HCM,09/2024–06/2025; không chủ đầu tư hay đơn vị ôm hàng. Tất cả nhân vật, giao dịch, giá và số tiền là mô phỏng.

## Hồ sơ cần đọc

- [Brief](brief.md), [research](research.md), [nguồn S01–S11](source-register.md):9xuất xứ tri thức, có luật chính thức và lời kể người làm qua báo; không fieldwork.
- [Journey design](journey-design.md), [ledger](ledger.json): premise, nghề, thị trường, động lực và các mốc tiền.
- [Trạng thái phản biện độc lập](editorial-review.md), [log sửa hiện hành](revision-log-v2.md): phân biệt việc tác giả đã làm với việc reviewer chưa làm được.
- [Integrity self-review](integrity-review.md), [verification](verification.json): kiểm tiền/thời gian/claim pháp lý có phạm vi; bảo toàn820file baseline.

## Trạng thái và phần còn thiếu

G1research và G2architecture PASS. G3independent critique, G4final integrity gate và G5human acceptance **PENDING**. Không có `final-script.md` hoặc tuyên bố chất lượng xuất bản. Kiểm state bằng `python3 studio/foundation.py check projects/FLAGSHIP-011`.

Hai lượt critic đã được reserve/start thật: lượt1bị sandbox chặn trước khởi tạo; lượt2HTTP429 dù CLI khởi tạo được. Cả hai không tạo critique. Giữ [receipt1](review-execution.json), [receipt2](review-execution-2.json), [packet](review-packet.json); task đã retire, không reset ngân sách hoặc giả reviewer. Model cấu hình yêu cầu không là bằng chứng serving model.

Tác giả đã làm tiếp phần độc lập: tự biên tập toàn bản, sửa phí hợp tác và continuity, chạy kiểm native ledger, đối chiếu official legal scope và ghi giới hạn. Đây chưa thay thế chuỗi **review độc lập → revision theo critique → exact-final audit** mà user yêu cầu. Việc đọc candidate bây giờ là đọc bản đang phát triển, chưa phải yêu cầu user ký nghiệm thu một final đã qua gate.

Để đóng commission cần khôi phục được reviewer độc lập/người đọc thật với provenance, quyết định replan đúng contract sau lineage đã hết lượt, rồi hoàn thành chuỗi còn thiếu. Không tự tạo task khác tên để lách giới hạn. Người dùng chưa chấp nhận bất kỳ exact final nào của011.

## Giới hạn nội dung

Chưa có practitioner tại TP.HCM xác nhận vận hành mô phỏng; không chứng minh phí1% hay22giao dịch/10tháng đại diện thị trường. Ledger không là báo cáo kế toán/thuế hợp lệ hoặc lời khuyên mở công ty. Nhân vật Thảo vẫn khá lý trí, recovery còn tóm tắt, C9 cần người đọc kiểm mật độ số. Không suy retention hoặc phản ứng khán giả từ văn bản.

Baseline commission `bc4943c2c70ec3ccf2a137afb2ed0cebed300de3`; chỉ thêm file dưới thư mục này. Local commits có thể tra bằng `git log --oneline -- projects/FLAGSHIP-011`. Không push/publish và không mở commission khác.
