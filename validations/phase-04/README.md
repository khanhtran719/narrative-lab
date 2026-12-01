# Phase04 — kiểm chứng có giới hạn

Baseline `4693cd0`; phạm vi theo [completion plan](../../docs/phase-04-completion-plan.md). Đây là bằng chứng mới, không hoàn tất ngược lượt independent review04.1 đã hết ngân sách.

## Forward writing

Đọc toàn bộ [output thực](forward-output.md), với [input](forward-input.md), [oracle tách riêng](oracles.md), [execution receipt](forward-run.json) và [acceptance](forward-acceptance.json). Coordinator nhận kết quả ngày01/12/2026. Runtime trả exit0,108.756 giây; usage báo input32214/output13939 tokens. Các số này là telemetry của một lượt, không chi phí tiền tệ, không bằng chứng model serving. Requested Astra/ultra/priority; serving model chưa được chứng thực.

FW01 **PASS trong phạm vi đoạn viết**: §1–3 giữ vai trò làm thuê; quyết định nhận trách nhiệm đi cùng quyền giữ thời gian bảo dưỡng; Hà có quyền từ chối; thu nhập630 triệu không bị gọi là hoàn vốn hoặc tài sản nhà máy; quyết định đã hoàn tất, năm sau chưa biết. §4 giữ lại mô-típ có chức năng và cảnh báo phần thân có thể vẫn hội tụ. §5 gọi đúng tự review, không cấp G3/G4. S2 có bằng chứng hành vi ở nhiệm vụ nhỏ; chưa chứng minh S3 critique toàn kịch bản, toàn hành trình, hoặc hiệu quả người nghe. Đoạn kết vẫn dùng lịch và đối chiếu thu nhập: không được suy rằng đã hết lặp giọng.

## Packet và dispatch

[Operational receipt](operational-check.json) ghi actual temporary launcher đã chạy trên fixture riêng; không sửa live state để tạo lỗi.

- OP01 PASS: một required FULL entry có trong task nhưng bị bỏ khỏi packet khiến preflight dừng trước Popen.
- OP02 PASS: sau hai thất bại fixture, lần start thứ ba bị foundation từ chối; dispatcher từ chối state không RUNNING. Reservation2 giây vẫn giữ, không có model process/log.
- OP03 PASS scoped: packet hợp lệ qua cùng preflight; lượt forward thực đã có output/receipt, snapshot và acceptance. Helper về sau bổ sung đối chiếu **task required entries** với packet sources, không chỉ đối chiếu entries đã có.
- OP04 NOT RUN cho external timeout trong continuation này.62 foundation tests đã PASS trong lượt trước bàn giao ngữ cảnh; chúng kiểm state, không chứng minh launcher sẽ luôn cưỡng chế timeout. Historical timeout04.1 vẫn giữ nguyên.

Các kiểm tra này không tạo sandbox bảo mật trước coordinator cố tình bỏ qua guard. Temporary dispatcher đặt timeout450 giây; code foundation và contract không đổi. Receipt chứa hash helper thực chạy. Script kiểm nằm cục bộ `/private/tmp/n04-operational-check.py`; không coi tệp tạm là artifact tái thực hiện lâu dài. Phạm vi portable là case definitions, outcomes và existing foundation tests; chưa có một launcher production.

## Skill checks và ranh giới

Áp dụng `skill-creator` cho ba amendment nhỏ S1/S2/S3. Official `quick_validate.py` **BLOCKED** do thiếu PyYAML (`ModuleNotFoundError: yaml`), chưa cài dependency. Kiểm thủ công bằng stdlib đã xác nhận frontmatter name/description, naming và không scaffold TODO; không thay thế official validator hoặc behavioral review. Không đổi metadata, skill admission hoặc global config.

Ba tác phẩm008–010 mới là nơi kiểm tiếp DIV001–009. Không lấy fixture này thay thế việc đọc actual script. G5 của tất cả tác phẩm vẫn cần người dùng đọc và chấp nhận đúng bản cuối.

## Bàn giao hoàn tất04.2–04.4 — 01/12/2026

Phần NOT RUN ở trên là snapshot trước các execution mới, được giữ nguyên. [So sánh actual outputs và DIV001–010](comparative-assessment.md) là kết quả kế tiếp, có PARTIAL và phản chứng. [Timeout observation](timeout-observation.json) bổ sung OP04 từ ba failure thật của010; không sửa receipt cũ. [Execution summary](execution-summary.json) có14 lượt,11 hoàn tất và3 timeout; không bịa chi phí/serving model.

[Verification helper](verify-completion.py) đọc JSON/state/packet/hash, tính lại ledger, kiểm local links và protected baseline; không chấm prose hoặc tự cấp gates. Chạy từ repo bằng `python3 validations/phase-04/verify-completion.py`; receipt được lưu riêng sau chốt trạng thái. [Báo cáo chung](../../docs/phase-04-final-report.md) và README ba project dẫn tới bản sạch. G1–G4 có evidence riêng mỗi project; G5 đều PENDING. Skill validator và historical04.1 independent audit blocker vẫn giữ nguyên, không gọi chúng là PASS.
