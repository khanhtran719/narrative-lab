# Phạm vi gỡ chặn và review độc lập

Ngày04/12/2026. Baseline trước đợt này: cceb974. Người dùng đã chọn “Triển khai đi” sau đề xuất gỡ chặn M, review các mẫu rồi hoàn thiện phương pháp. Coordinator chọn đường reviewer AI vì không có người review bên ngoài được chỉ định. Phạm vi mới cho phép sửa tối thiểu Foundation phục vụ đăng ký review, không phải mở Phase02 hoặc admission production.

## Quyết định và giới hạn

Thêm `parallel-lives` vào danh sách genre hữu hạn dùng chung bởi init/CLI/validate; objective ghi đúng Parallel Lives, perspective để brief quyết định, không ép founder requirements. Không thay schema, gates, permissions, budget, identity hay artifact ownership. Genre được hỗ trợ không tự cho phép viết pilot hoặc cấp G3/G5. Giữ trạng thái mọi project cũ; state mới nằm riêng dưới review-execution. Không chuyển genre thành primary/workplace-drama, không dùng synthetic cho review thật.

Giữ nguyên baseline manifest và các receipt cũ. Ngoại lệ sửa baseline chỉ gồm studio/foundation.py và phần append contracts cho lựa chọn vừa thêm; có test mới riêng. Mọi script/standard/skill/global config/frozen sample vẫn được bảo vệ. Không tạo framework, services, global role/skill hoặc push.

Phương án giữ nguyên runtime không giải quyết được registration; nhờ người ngoài chưa có actor được chỉ định. Generic custom-genre loader hoặc workflow engine rộng hơn nhu cầu. Thay đổi whitelist tường minh là nhỏ nhất trong các phương án thực thi được. Old runtime không đọc được state genre mới: rollback code phải giữ state nghiên cứu riêng, không ép nó thành genre cũ. Old primary/workplace-drama states tiếp tục đọc được bởi runtime mới.

## Rủi ro và kiểm tra trước review

MEDIUM: mở một giá trị intake/validation có thể phân loại sai project hoặc vô tình làm yếu gate. Không đổi persistence/lock/budget algorithms. Oracle là brief review và schema2 contracts, không suy thành công từ exit0.

|Scenario|Invariant và failure mode|Oracle/boundary|Check|
|---|---|---|---|
|PL01|Genre/label/perspective đúng; không auto PASS|CLI init + persisted state; actual gate values|test_parallel_lives|
|PL02|A2 phải read-only/full frozen inputs; reserve trước dispatch; repeated start bị từ chối|Real apply/filesystem; budget450 giữ qua partial; corrupted input không start|test_parallel_lives|
|PL03|Default genres không đổi; unknown genre bị từ chối|Old documented defaults và CLI negative input|test_parallel_lives|
|PL04|Không làm yếu các gate/ownership/receipts đã có|Existing Foundation/editorial/phase03 contract suites|regression suites|

Red chạy trước sửa; green qua executable engineering receipt validator. Không gọi self-check là independent code review. Review narrative là lượt CLI context mới, ephemeral/read-only, không nạp mapping, protocol hoặc author results. Prompt chỉ gồm S3/EDR, neutral brief,16 full sample files và freeze metadata. Role S3/A2 là remit hiện có, không custom role mới.

## Execution contract

Một lượt editorial tối đa450s, project deep1800s; registration và start phải thành công trước process. Coordinator giữ raw stdout/report, actual model nếu runtime trả, identity, elapsed time, returncode và hashes. Không coi stderr hoặc tên model cấu hình là bằng chứng actor đã hoàn thành. Nếu process thất bại, reconcile PARTIAL/BLOCKED/FAILED và giữ reservation; không retry tới PASS. Native collaboration tool không có, dùng CLI có sẵn với context mới, không sidebar chat.

Sau verdict: disposition từng finding, sửa method và viết một revision có mục tiêu nếu cần; original16samples không đổi. Complete review không nghĩa tất cả text PASS hoặc human acceptance. Không dùng G3 cho whole-script project khi mới review các micro samples.
