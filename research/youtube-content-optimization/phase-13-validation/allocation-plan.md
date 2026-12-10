# Allocation — EXP-HUMAN-001 v1.0

Mặc định 12 slot,6 N64/6 R27, permuted toàn bộ danh sách bằng SystemRandom khi chuẩn bị Stage A; realization được lưu tại [schedule](evidence/allocation-schedule.json). Đây là **lịch dự kiến**, không 12 participant hoặc 12 lượt chạy. Không chọn thứ tự theo kinh nghiệm hoặc câu trả lời. Cần đủ 12 người trong cửa sổ owner định trước; nếu ít hơn, giữ số thực và INCONCLUSIVE.

Coordinator giữ mapping và schedule ngoài packet participant/coder. Sau screening xác nhận ELIGIBLE/consent mới cấp slot kế tiếp theo thứ tự người đăng ký đủ điều kiện, rồi ghi timestamp. Facilitator chỉ nhận file của slot vừa cấp, không toàn sequence. Mapping opaque có ở manifest dành coordinator; repo không là security sandbox. Không gọi concealed nếu facilitator đã đọc mapping/schedule, phải ghi limitation.

Mỗi slot gắn tối đa một người, mỗi người một slot; sai/withdrawal không tái cấp để thay outcome. Người không eligible trước allocation không nhậnslot. Không cân bằng lại theo cảm nhận mức giỏi; ghi experience_level và quan hệ với team để mô tả imbalance. Không infer tất cả sáu người mỗi nhánh có chung đặc điểm. Participant chỉ biết có một phiên bản đang thử, không score/recommendation.

Trước phiên đầu, owner chốt run ID, ngày bắt đầu/kết thúc, người giữ schedule, coders và hash protocol/audio trong collection lock. Nếu thay n phải córevision và schedule mới trước bất kỳ outcome; giữ lịch cũ như superseded. Không đọc code của coder để chọn điều kiện tiếp theo. Analyst mở mapping sau raw/coding lock, giữ raw/bất đồng trước hòa giải. [Template](templates/session-allocation-template.csv) là header, chưa có người nào được allocation.
