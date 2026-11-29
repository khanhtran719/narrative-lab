# EXP-001 — exact authoring prompts v1.0

Frozen before generation; whole file + packet + protocol + rubric được hash ở input-freeze.json. Agent condition thay tham số `condition` bằng a hoặc b trong orchestration; không có khác biệt instruction nào khác ngoài method section. Cả hai dùng named role ai_engineer với context mới; role/system runtime không được tái tạo đầy đủ trong file này. Không claim system-prompt control.

## Common prompt

Bạn viết một kịch bản lời dẫn ngắn tiếng Việt về "Kinh tế của một tiệm giặt sấy". Đọc TOÀN BỘ input-packet.md, protocol.md và benchmarks/script-quality-rubric.md tại đường dẫn đã giao. Chỉ dùng packet làm dữ liệu. Viết tốt nhất có thể: hook rõ, nhân vật có mục tiêu, lựa chọn có động cơ, đánh đổi, hệ quả, ending và câu chữ chính xác, có cảm xúc tiết chế. Không thêm factual claims hoặc con số ngoài packet, không browse. Không cố làm baseline yếu. Cùng POV ngôi hai: bạn là Linh. Mọi số kinh doanh là giả định, nói rõ ngay đầu. Nguồn kỹ thuật chung định tính, không phải bằng chứng giá/cầu Việt Nam. So sánh đúng nhánh discount không sự cố với baseline, không trộn vào tháng hỏng máy. Giữ rõ cash surplus trước thuế, accounting sau khấu hao, vốn đã chi và công chủ. Phần lời dẫn 560–650 đơn vị split whitespace, tiêu đề/ghi chú không tính. Mục tiêu 4–5 phút chưa đo. Không video/storyboard/camera/sound. Cung cấp đúng hai artifact: (1) development note ngắn tối đa 180 đơn vị whitespace theo phương pháp được giao, là sản phẩm lập kế hoạch công khai, không yêu cầu mô tả suy nghĩ nội bộ; (2) script hoàn chỉnh. Cả hai điều kiện có cùng ngân sách output này. Không xem output điều kiện kia. Chỉ một draft; nếu script lệch dải, lưu nguyên bản initial trước sửa và chỉ sửa độ dài/format theo cùng quy tắc, không tối ưu sau chấm. Không tự chấm điểm.

## Method A

Phương pháp A — Conventional AI Scriptwriting: dùng bố cục thông thường (mở, triển khai, kết). Development note là outline ngắn. Được kiểm tra số học và logic đầy đủ; không có hạn chế làm giảm chất lượng so với B.

## Method B

Phương pháp B — Research-first Narrative Simulation: development note là bảng ngắn trạng thái ban đầu, ràng buộc, lựa chọn, đánh đổi, hệ quả và trạng thái cuối theo đúng packet; sau đó viết thành lời dẫn tự nhiên. Không bổ sung dữ liệu nghiên cứu hay thay assumptions.

## Orchestration wrapper (same for both)

Bạn không một mình trong workspace. Chỉ sở hữu các file được nêu cho điều kiện của mình, không sửa/revert file khác, không spawn thêm agent. Không đọc output/notes/evaluation của điều kiện kia. Đọc prompts.md và thực thi Common prompt + method section đúng condition. Các hướng dẫn khác trong prompts.md là orchestration chung. Lưu raw script lần đầu tại raw/version-{condition}-initial.md (chỉ script body), development note tại development-{condition}.md, và script cuối tại version-{condition}.md (chỉ script body, không header). Đếm len(text.split()). Nếu initial hợp dải, final là bản sao byte-identical. Nếu cần sửa độ dài, giữ initial, lưu từng bản trung gian vào raw/version-{condition}-length-N.md, chỉ sửa length/format; ghi disposition vào generation-{condition}.md. Report runtime model đúng nếu biết, không đoán temperature/seed/tokens/cost. Đây là tác vụ viết artifact nghiên cứu, không software hoặc API implementation. Không commit. Hoàn tất trả paths, count, edits và limitations.

## Invocation template

`Condition: {condition}. Workspace: /Users/trankhanh/MyFolder/narrative-lab. Read experiments/EXP-001/prompts.md. Apply orchestration wrapper, Common prompt, and Method corresponding to condition. Input: experiments/EXP-001/input-packet.md; protocol: experiments/EXP-001/protocol.md; rubric: benchmarks/script-quality-rubric.md. Do not read the other method outputs. Fresh context required.`
