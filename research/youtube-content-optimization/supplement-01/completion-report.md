# Bàn giao bổ sung master research task — 10/12/2026

**Đã xử lý hết phần có thể thực hiện trong phiên này; chưa thể gọi master task đạt 100% thực chứng.** Bổ sung đã đóng kiểm trực quan, phép thử kết hợp và audit phương pháp rubric. Độ phủ quy mô kênh tăng từ 11 lên 66/67. Bốn nhóm còn PARTIAL có gap cụ thể và nguồn bằng chứng cần thêm, không được lấp bằng đánh giá AI.

Khuyến nghị phiên bản vẫn là **B001 / B002 / C003, CONDITIONAL GO để owner xem xét**. B002 hòa A trên mọi vector/điểm full-script; C003 có Q=3 so A/B=4. Sáu finding Minor trên bản chọn vẫn được giữ theo bàn giao trước, chưa sửa. Đề xuất title 003 vẫn *Chừa chỗ cho một cái tên*; T003-1 vẫn HOLD. Phép thử mới không thay thế review toàn văn hoặc đồng nghĩa người dùng đã chấp nhận bản cuối.

## Kết quả bảy phần được ủy quyền làm tiếp

| Nhóm | Đã hoàn tất thêm | Trạng thái bằng chứng |
|---|---|---|
| S01 — Maps | Xem đủ năm PNG từ SVG, đối chiếu 120 ô với dữ liệu, không clipping trong viewport đã kiểm | **COMPLETE trong phạm vi hiển thị**, vẫn là attention hypotheses; [review](visual-inspection/review.md) |
| S02 — Quy mô/matching | 56 about pages khớp canonical ID; 55 subscriber displays mới. Coverage 66/67: 30 nhỏ, 19 vừa, 17 lớn. Replay đúng 11 cặp; hai cặp gần ngành theo title | **PARTIAL về matched performance**, không same-intent causal cohort; [báo cáo](market-supplement.md) |
| S03 — Khán giả Việt | Đánh giá sáu tài liệu của DataReportal, Decision Lab, Q&Me; có survey n=200 tại Hà Nội/TP.HCM và counterevidence thế hệ | **PARTIAL về hành vi đúng audience/story**; không đại diện toàn quốc, không participant study cho ba truyện; [báo cáo](audience-evidence.md) |
| S04 — Demand/trend | Replay 262 tuần, bỏ tuần cuối chưa đủ, so hai cửa sổ 52 tuần, kiểm sparsity/intent và chuẩn bị query packet | **PARTIAL về cầu đúng intent**; connector lỗi, Google browser bị từ chối, không bypass. Chưa xác nhận truyện đang trend; [báo cáo](demand-trend-evidence.md) |
| S05 — Audiovisual | Kiểm capability và lập trạng thái đủ 30 case, giữ nguyên 12 timelines chữ | **PARTIAL: 0/30 first-hand nghe/xem**; không audio observation qua tool hiện có; [giới hạn](audiovisual-limit.md) |
| S06 — Tổ hợp | Bốn stimulus khóa trước chấm, hai critic fresh chạy tuần tự, 48 ratings tách riêng | **COMPLETE experiment; NO_COMBINED_SIGNAL.** Cả hai chọn A về tiền; đưa kết luận lên trước không giúp C theo tiêu chí khóa; [report](combined-trial/report.md) |
| S07 — Rubric | Audit độc lập tính lại agreement, sensitivity và heldout split; không rerate để tìm điểm tốt | **COMPLETE descriptive audit; C1 EXPERIMENTAL**, NO-GO thay rubric cũ. Criterion/predictive validity và same-person test–retest vẫn NOT_ESTIMABLE/NOT_RUN; [audit](method-audit/audit.md) |

S07 được đóng ở phạm vi audit vì commission cho phép giữ framework EXPERIMENTAL khi chưa đủ bằng chứng tốt hơn; không đánh đồng việc chốt audit với xác nhận validity. S06 mới là thử nghiệm thăm dò bổ sung theo ủy quyền mới; EXP-010 cũ vẫn giữ nguyên gate và kết quả, không hồi tố thành multi-method đã chạy.

## Điều kết quả mới làm thay đổi

Bằng chứng đã đủ xác nhận mẫu benchmark có kênh lớn/vừa/nhỏ và nhiều ngày join gần thời điểm nghiên cứu; thiếu quy mô diện rộng không còn là lý do chính. Vẫn không biết cohort matched cùng ý định và exposure. Hai cặp gần chủ đề cho tỷ số VPD 2,423 và 1,209, chỉ là quan sát trong từng cặp.

Survey Việt Nam giúp phân biệt platform usage với audience fit, chứ không xác nhận audience fit. 62,1 triệu ad reach, 92% trong mẫu đô thị n=200 và các tỷ lệ Decision Lab có mẫu số/cách đo khác nhau; không gộp để dựng thị trường mục tiêu.

Thử nghiệm mới cung cấp một **kết quả âm hữu ích**: tổ hợp các thao tác có vẻ hợp lý không mặc nhiên tốt hơn từng thao tác. R2 giảm C một bậc ở B và A+B; R1 giữ C=4 nhưng preference cũng nghiêng về trình tự cũ. Do đó không bổ sung thao tác B vào ba script hoặc roadmap như một cơ chế đã thành công.

Những điều không đổi: chưa có CTR, impressions, AVD/APV, retention, traffic source, returning viewers, outcome nghe hoặc preference người thật. Không đổi rubric để nâng điểm, không suy thị trường từ text. Bản sắc/financial integrity và các trade-off toàn văn vẫn cần owner đánh giá.

## Tiến độ theo cùng quy ước đã báo

[23 nhóm acceptance](acceptance-status.csv), loại owner decision khỏi mẫu số: **19 nhóm hoàn tất trong phạm vi được nêu, bốn nhóm PARTIAL**. Nếu tiếp tục quy ước minh họa COMPLETE=1 và PARTIAL=0,5, tiến độ là `(19 + 4×0,5)/23 = 91,3%`, so với 84,8% trước bổ sung. Đây là **ước lượng quản lý**, không trọng số chính thức của master task, không phần trăm chất lượng hay xác suất thành công. Chỉ tính nhóm hoàn tất trong phạm vi thì là 19/23; không che bốn gap bằng con số làm tròn.

## Bốn gap và evidence đủ để đổi trạng thái

1. **Matching:** cần cohort cùng intent/cửa sổ tuổi và đủ video mỗi kênh; không dùng hai cặp title-coherent để suy causal effect. Một subscriber display còn thiếu không chặn các phân tích đã làm.
2. **Audience:** cần dữ liệu trực tiếp từ nhóm mục tiêu cho lời hứa, tình huống sống và cách hiểu truyện; kế hoạch 36/37 đã có. Survey nền tảng chỉ đủ làm bối cảnh.
3. **Demand:** cần nguồn query/intent có thể truy cập, xuất cùng cửa sổ/geo/surface và lưu related queries. Không xin vòng prompt mới để giả lập search volume; không vượt origin approval đã bị từ chối.
4. **Audiovisual:** cần reviewer có khả năng nghe/xem nguồn trực tiếp, ghi version, khoảng đã quan sát và locator. Còn 30/30 case thiếu evidence này; caption không thay được.

Human/Studio validation là bước thực thi riêng theo kế hoạch đã bàn giao, không được tạo từ lời “tiếp tục”. Không tự mở production, flagship, global config, dịch vụ, push hoặc xuất bản. Owner decision vẫn PENDING; không biến kết quả nghiên cứu thành G5.

## Hồ sơ và kiểm chứng

Bổ sung nằm riêng `supplement-01/`, không đổi stimuli/rating/rubric/script lịch sử. Ba file entrypoint chỉ được thêm navigation mới: README, manifest, acceptance. [Verification](verification.json) kiểm hash baseline, prefix các append, hashes review và protocol, số hàng/schema, liên kết, nguồn và phép tính; phạm vi pass được ghi từng oracle. [Usage](usage-supplement.json) tách ba invocation bổ sung khỏi 31 log lịch sử, không tự cộng thành billing hoặc toàn bộ công nghiên cứu.

Audit phương pháp và hai critic là independent executions thực; kiểm nguồn, calculation và bản tổng hợp bổ sung do coordinator tự kiểm, **không gọi đây là một final red-team audit mới**. Final red-team trước bổ sung được giữ nguyên cùng sáu disposition đã xử lý. Mọi phần chưa kiểm được đã được liệt kê ở trên.
