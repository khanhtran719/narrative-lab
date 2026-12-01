# Intake và context routing

## Intake là công việc của coordinator

Ghi topic, audience, objective, duration, geography, period, perspective, reference/quyền, constraints và profile. Mỗi giá trị phân biệt **user / default / assumption / decision-needed**. Không hỏi lại giá trị đã có. Default có thể đảo ngược: tiếng Việt, người nghe phổ thông, primary journey, ngôi hai, khoảng 30 phút nếu user chưa chỉ định; ghi rõ chưa là lựa chọn đã được human chấp thuận. Explicit workplace drama ngắn giữ đúng drama, không ép ambition hoặc mở công ty.

Địa phương/thời kỳ/mô hình pháp lý chưa rõ: lập câu hỏi nghề và sources plan trước, hỏi đúng phạm vi trước claim luật. Quyền nguồn chưa rõ: chỉ pointer/phần được phép, không commit transcript. Bất định thay mục tiêu/nguồn luật/quyền cần quyết định thật; timeout không là câu trả lời. Brief chính giữ ba **yêu cầu thiết kế** ambition/vision/experience gap, chưa bịa chi tiết nhân vật để điền form.

Utility `init` nhận topic và structured flags; không phải parser tiếng Việt hoặc agent. Natural-language intake thực sự do coordinator thực hiện theo phần trên. Output: brief có provenance và pending decisions + state tại intake. Không báo “research complete” từ việc đã chọn workflow.

## Profiles

|Profile|Contexts dự kiến|Phạm vi và review|Hạn mức khởi đầu cho fixture; dự án thật phải chốt|
|---|---|---|---|
|Lite|Owner + critic riêng|Ngắn, hẹp, ít claim mới. MUST và G3 giữ nguyên.|600 giây tổng, 180 giây tối đa mỗi lượt|
|Standard|Owner; researcher khi hữu ích; critic|Journey nhiều giai đoạn, một revision chính.|1.200 giây tổng, 300 giây/lượt|
|Deep|Standard + auditor có lý do|Claim luật/tiền quyết định, nhiều dependency.|1.800 giây tổng, 450 giây/lượt|

Đây là conservative reservations cho delegated execution, **không token/cost quota hoặc dự báo thời gian sáng tác**. Mỗi lượt gồm retry giữ trong cùng ngân sách; coordinator/supervisor phải đặt timeout thực tế. Utility chỉ cấp reservation, không giết process. Không bắt đủ contexts; không đoán capacity. Độ dài không tự chọn Deep: xét complexity/risk. Yêu cầu flagship 25–35 phút vẫn ít nhất tám xuất xứ có giá trị ở mọi profile, kể cả Lite. Cơ chế trung tâm unsupported vẫn chặn G1 dù đạt số nguồn. Vượt phạm vi/rủi ro thì báo gap, xin quyết định thay brief nếu cần; không tự reset budget.

## Context manifest trong task

Mỗi entry có `path`, `section` (`FULL` khi toàn bản), `reason`, `required`, `sha256` cho input đã khóa; có `excluded` và optional refs. Thứ tự: L0 core+objective+permissions → L1 role đúng trách nhiệm → L2 standard sections → L3 current project/input/findings → L4 historical evidence **chỉ có lý do**. Hash toàn file của excerpt không chứng minh đã đọc toàn file; read scope riêng.

|Task|Role và canonical standard|Project input bắt buộc|Không mặc định nạp|
|research|A1; R1–R5|brief, questions, nguồn tái sử dụng đúng quyền, gaps|historical scripts, gold, điểm reviewer|
|architecture|A0; N1–N3, N5/N6 khi liên quan|brief, research, state; ambition/vision/gap|toàn bộ S2, full corpus|
|scriptwriting|A0; N4, chosen architecture|brief, design, relevant research|catalog/phase reports|
|whole-script critique|A2; EDR1–4|**FULL actual script**, brief, hash/version|desired verdict, scores/development notes; comparative chỉ khi giao|
|financial/claim audit|A3; N5, R3–4, EDR3–4|actual affected passages, ledger, assumptions và source scope|gold và mọi chapter không liên quan|
|handover/resume|A0; contracts recovery|state, changed/missing inputs, current blockers|đọc lại toàn lịch sử|

`context_for(role, whole_script=...)` là deterministic selector, không đọc file hoặc ngăn agent tự mở file khác. `validate_task` yêu cầu input whole script và FULL record cho critic. Với runtime có tool/file allowlist dùng quyền thật; khi chưa có, chỉ có scope instruction + read receipts. Global/repo instructions vẫn được runtime nạp; không tuyên bố packet là toàn context model đã nhận.

Trước dispatch, coordinator đối chiếu **nội dung packet thực** với từng entry required: đúng bytes toàn bản hoặc đúng excerpt đã khai; prose brief không thay structured brief nếu cả hai được yêu cầu. Hash manifest không chứng minh packet đã chứa nội dung. Chỉ launch sau khi add/start đều thành công; nếu lỗi phải dừng đường launch. Sau execution, reconcile scope đã đọc, output và attempt thật; thiếu input thì PARTIAL/BLOCKED, không dựng acceptance trọn gói. Dùng manifest/receipt hiện có, không tạo thêm lớp state.

Comparative review chỉ khi task giao: current script/own brief trước, index và historical excerpts liên quan sau; không nạp điểm cũ hoặc toàn corpus mặc định. Ghi rõ excerpt và scope, không gọi informed comparison là blind. Index04.1 là snapshot lịch sử ứng viên, không tự cập nhật hay tự loại concept bằng similarity.

## Ranh giới vai

A0 giữ state, một giọng, script/revision. A1 sở hữu research được giao, không tự chọn plot. A2 fresh context, output review riêng, không canon writes; author đổi vai vẫn self-review. A3 conditional, oracle riêng và không tự cấp legal/practitioner credential. Reuse global specialist hoặc generic assignment thay cài custom agent. Cấu hình yêu cầu phải ghi tách runtime identity quan sát được. Không chia chương cho nhiều writers; tối đa ba subagents khi thật cần theo runtime/global policy.
