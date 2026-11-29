# Generation disposition — condition A

- Condition: A; Conventional AI Scriptwriting, outline mở–triển khai–kết.
- Agent task: `/root/baseline_author_a`; remit `ai_engineer` theo giao việc. Model identifier được runtime xác nhận cho tác giả: `unknown`; không dùng role label làm model ID. Coordinator cần lấy bằng chứng invocation nếu runtime của coordinator có cung cấp model/config.
- Temperature, seed, token usage, cost, latency và toàn bộ system prompt tái lập được: `unknown`. Không suy compute từ độ dài output.
- Thời điểm ghi kiểm tra: 2026-11-29T15:28:58.311284+07:00. Không coi đây là telemetry thời gian generation.
- Context đọc: giao việc condition A; `prompts.md`, toàn bộ `input-packet.md`, `protocol.md`, rubric; hướng dẫn workspace; charter, scope, methodology, execution plan; `input-freeze.json`. Rubric được đọc lại riêng sau kết quả công cụ gộp bị cắt. Không đọc script, development note hoặc evaluation của condition khác. Không browse; không spawn agent; không commit.
- Development note được tác giả tạo trước khi ghi script, là outline công khai, không phải bản dựng lại suy nghĩ nội bộ.
- Công cụ: `exec_command` để đọc và kiểm tra bằng Python tiêu chuẩn; `apply_patch` để ghi artifacts. Không gọi dịch vụ trả phí riêng cho validation.

## Disposition

Một draft duy nhất được ghi ở `raw/version-a-initial.md`. Đếm bằng Python `len(text.split())`: initial **564**, final **564**; development note cả header **162**, dưới giới hạn 180. Initial hợp dải 560–650 nên không sửa nội dung/format; `version-a.md` là bản sao byte-identical. Không có bản length-N.

SHA-256 của initial và final: `b5b7b9c9b2ac2767107f7ccbf1e742ed4c53043691a82b6f624a3508cadc0c47`.

Sau ghi script, tính SHA-256 packet, prompts, protocol và rubric đều khớp `input-freeze.json`. Đây là kiểm tra tính nguyên vẹn input, không xác nhận dữ liệu thị trường hoặc độ đúng của nguồn.

## Kiểm tra có giới hạn, không tự chấm rubric

Đọc chéo script với oracle của packet: baseline 360 đơn, 21,6 triệu doanh thu, 7,2 triệu biến phí, 2,4 triệu tiền dư trước thuế, 0,4 triệu thặng dư kế toán; counterfactual giảm giá riêng trong tháng không sự cố cho 0,6 triệu tiền dư và −1,4 triệu kế toán; sự cố mất 16 đơn, hụt 0,64 triệu đóng góp, repair 1,2 triệu, còn 0,56 triệu tiền dư, −1,44 triệu kế toán và 10,56 triệu tiền mặt cuối tháng. Đây là đối chiếu của chính tác giả với oracle S1–S11, không phải independent editorial review. Không chỉnh sau kiểm tra hoặc xem điểm.

Giới hạn: chỉ fictional economic simulation từ packet; không xác minh giá/cầu thị trường. Chưa đọc đo 4–5 phút, chưa có phản hồi khán giả; không có claim retention. Không tự chấm chất lượng. Việc review độc lập, đối chiếu invocation/config và diễn giải cặp A/B thuộc coordinator/reviewer, chưa thực hiện trong nhiệm vụ này.
