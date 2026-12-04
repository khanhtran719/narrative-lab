# R — Checkpoint, phạm vi thực thi và số liệu có thể biết

Ngày 04/12/2026. Cửa sổ này tiếp tục từ bfac1af, không reset budget hoặc thay receipts trước. [Intake](intake.json) khóa hash mọi tracked file lúc bắt đầu; [retrieval ledger](retrieval-ledger.json) ghi các remote calls; [verification mới](verification.json) kiểm phần thay đổi. Đọc theo câu hỏi A/C/R và nguồn cần thiết; không nạp toàn bộ corpus vào một reviewer mới.

## Đối chiếu lại Master §23

Yêu cầu gốc là ghi actual execution metrics **“nếu khả dụng”**, không suy chi phí từ counters thiếu thông tin. Vì vậy việc thiếu tổng token/chi phí lịch sử không tự khiến workstream R vĩnh viễn PARTIAL. Trạng thái trước đã gộp yêu cầu quản trị tài nguyên với khả năng phục dựng telemetry không còn có; đây là sửa cách đánh giá completion, không tạo số liệu hoặc xóa ngoại lệ.

R hoàn tất khi có phạm vi, checkpoint, counters khả dụng, giới hạn thực thi, điều chưa biết và bàn giao có thể tiếp tục từ repository. Nguyên nhân config drift lịch sử vẫn UNKNOWN; đó là ngoại lệ kiểm chứng môi trường, không điều kiện để bịa một kết luận. Không đọc hoặc khôi phục nội dung cấu hình toàn cục.

## Số liệu và oracle

|Metric|Giá trị/phạm vi|Oracle và giới hạn|
|---|---|---|
|Search batches trong continuation A/C/R|9 / trần16|31 queries, mỗi batch3–4; gồm một batch output bị orchestration bỏ sót và không dùng làm evidence. Ledger của cửa sổ này, không tổng lịch sử.|
|Remote operations được ghi|21 calls:9 search,11 open/click bundles,1 HTTP bundle|Một bundle có nhiều targets; không gọi đây là21 requests hoặc tổng tool calls. Local reads/edits không nằm trong mẫu số.|
|HTTP bundle|8 targets;6 responses tải được,2 HTTP errors|Fetch record cục bộ; P31 trả challenge HTML, P11 là PDF image-only, nên6 downloads không là6 nguồn đã đọc.|
|Review độc lập đã hoàn thành trước cửa sổ này|1 attempt;412,205 giây;exit0|[Execution receipt](../review-execution/live/execution-receipt.json); không chạy lại.|
|Review reservation|450 / tổng1.800 giây|Reservation được giữ; không hoàn lại hoặc reset từ thời gian thực tế.|
|Tokens của riêng lượt review|Input281.808;output34.521; tổng số học316.329 tokens|Hai counters trong receipt; tổng này không phải toàn nhiệm vụ. Không suy actual model từ config.|
|Actual review model|UNAVAILABLE|Configured model/effort trong receipt khác với actual runtime evidence.|
|Tokens của coordinator/cửa sổ A/C/R|UNAVAILABLE|Không có counters đáng tin cho toàn cửa sổ.|
|Monetary cost; tổng retrieval/tokens lịch sử|UNAVAILABLE|Không có price/model/billing đầy đủ; không tính từ suy đoán.|
|Review/delegation mới trong cửa sổ này|0|Coordinator trực tiếp nghiên cứu và tự kiểm; không claim specialist participation.|

## Checkpoint và những gì được giữ

Không viết đè samples, raw review, revisions, method v0.2, receipts, standards hoặc runtime. Chỉ thêm dossier trong completion và cập nhật các entrypoints/trạng thái hiện hành. Hai ngoại lệ baseline đã được ủy quyền ở commit4d2c523 vẫn là lịch sử; cửa sổ này không mở thêm ngoại lệ code.

Các công việc có thể đọc theo nhu cầu: [A](market-closure.md) cho audience/format, [C](psychology-closure.md) cho cơ chế, [source register](source-register.json) cho locator, [handover](handover.md) cho trạng thái/giới hạn. Raw sources chỉ dùng tạm cục bộ; không đưa vào Git. Không dùng search snippets như body đã đọc.

Một số call ledger trước khi bàn giao context chưa được persist; đã phục hồi từ tool history/handoff, kể cả batch mất output. Đây là hạn chế checkpoint thực tế, được ghi thay vì tuyên workflow hoàn hảo. Counter chỉ áp dụng cửa sổ có thể đối soát; không cộng với các “query groups” khác đơn vị ở checkpoint cũ.

**R COMPLETE trong phạm vi Master §23.** Cửa sổ tìm kiếm dừng tại9/16; phần chưa biết vẫn UNAVAILABLE. Không thêm retry để tìm verdict thuận lợi hoặc truy nguyên cấu hình bằng cách mở rộng truy cập.
