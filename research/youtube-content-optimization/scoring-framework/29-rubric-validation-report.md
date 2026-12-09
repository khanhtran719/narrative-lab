# 29 — Kiểm định rubric: đủ dùng để hỏi, chưa đủ để dự báo

Ngày 09/12/2026. **C1 EXPERIMENTAL; NO-GO thay thế rubric hiện hành bằng một điểm YouTube tổng mới.** Có thể dùng vector và bằng chứng bên cạnh rubric cũ trong nghiên cứu. Không dùng điểm để phê duyệt production hoặc dự báo thị trường.

## Điều được kiểm và điều chưa được kiểm

|Câu hỏi|Evidence/oracle|Kết quả|Giới hạn|
|---|---|---|---|
|Điểm có được gắn đúng phiên bản?|Baseline freeze, forensic receipt, report26 erratum|VERIFIED hẹp: v1 và v2 tách riêng; v2 không UNKNOWN|Không phải đo thay đổi do phương pháp|
|Reviewer có cho cùng mức?|24 đoạn biến thể, hai lượt fresh, ratings khóa|85/114 cặp numeric trùng,114/114 chênh≤1|Không phải114 mẫu độc lập; Q/P có bất đồng NE|
|Agreement có đủ để gọi reliable?|Kappa từng chiều tại28|Chưa: từ−0,067 đến0,641; ceiling và coverage khác|Hai AI cùng họ; không có rater dân số rộng|
|Consistency lặp?|Một control nguyên văn lặp dưới context khác|Reviewer1 giữ vector; reviewer2 đổi P NE→3|Không washout, không test–retest chính thức|
|Ranking ổn định với trọng số?|Bỏ/tăng đôi mỗi trục trên coverage chung|14/18 set×reviewer đổi tập top ít nhất một lần|Có thay đổi chỉ là tạo tie; không chọn lại weights|
|Phân biệt văn bản có ích?|Preference riêng của001–009 và vector|008 đủ promising;004 hỗ trợ giữ agency nguyên bản|Đây là phân biệt đoạn trong packet, không gold standard chất lượng|
|Điểm có dự báo performance?|12 case timeline đã đăng ký; join video_id, VPD từ metadata|NOT_ESTIMABLE.6D n11 rhoVPD≈0,162;5D n12≈−0,205; bỏ25≈0|Age/channel/genre/distribution confounded; không Studio|
|Holdout có xác nhận rubric?|8development/4holdout theo channel;3holdout đủ6D|NOT_ESTIMABLE về validity; giữ split và raw vector|Chỉ một scorer/case, mẫu tiện lợi khác genre, không dùng sửa C1|
|Audience criterion?|Human comprehension/choice/retention|NOT_RUN/UNKNOWN|AI text không thay người nghe|

[Phép tính snippet](snippet-calibration.json), [calibration28](28-scoring-calibration-report.md), [phép tính thị trường](market-coordinator-calculations.json), [market CSV](../market-c1-comparison.csv) và [ghi chú thị trường](../market-calibration-notes.md) là evidence định lượng. [Bảng so sánh](scoring-comparison.csv) giữ các corpus, phiên bản, người chấm và coverage; không phải bảng xếp hạng chung. Các mức C1 là ordinal0–4, không là điểm phần trăm.

## Ranh giới development và holdout

Preregistration khóa C1 trước các reader chấm và tách kênh thị trường. Coordinator đã biết metadata, vì vậy không gọi holdout này hoàn toàn chưa từng thấy hoặc double-blind.003 là kiểm chuyển giao can thiệp trong văn bản đã được forensic đọc, không phải tác phẩm bí mật với coordinator. Không thay neo sau khi biết kết quả. Bất đồng I về identity, truth và representation; E về cơ chế và độ đúng; Q/P về title hay lời hứa trong transcript được giữ thành finding, không sửa lại điểm.

Phase10 sẽ áp dụng đúng rubric cũ và C1 đã khóa trên toàn văn A/B/C. Điểm full-script có scope khác đoạn trích và market captions. Bảng so sánh Phase10 bổ sung corpus riêng; không viết lại calibration này để biến rewrite thành phép xác nhận rubric. EXP010 là phép kiểm integration/transfer theo adaptation, không thêm vào114 cặp snippet ban đầu.

## Quyết định vận hành đề xuất

Giữ Narrative và Integrity tách hai hồ sơ; scorecard YouTube giữ tổng trên phần thực chấm, Demand/Competition NE khi thiếu dữ liệu. Không đổi UNKNOWN thành0. C1 dùng sáu ô và locator/counterevidence, không một chỉ số tổng về “tương thích thị trường”. Một câu tiền rõ hơn có thể tăng O mà không tăng E, chất lượng toàn truyện hoặc sự hài lòng của người xem.

Chỉ đề xuất sửa hướng dẫn trong tương lai: xác định scope của Q/P, tách evidence mechanism khỏi truth-check, ghi riêng identity và claim distortion, mô tả hành vi dẫn tới mỗi neo. Mọi sửa đổi sẽ là C2 với freeze, calibration set mới và cùng baseline; không thay C1 đang được thử. Chưa triển khai trong nghiên cứu này.

Để thay kết luận NO-GO: cần hai hoặc nhiều reviewer fresh trên corpus khác với development, thử lặp có khoảng cách/context kiểm soát, các genre được định nghĩa, đánh giá sai phân loại và độ nhạy; dùng outcome độc lập đúng construct. Ví dụ câu hỏi tiền qua nghe một lần kiểm comprehension; lựa chọn title có kỳ vọng tự thuật kiểm promise; Studio theo nguồn traffic kiểm outcome nền tảng. Không chọn weights theo views của12case rồi gọi chính12case là validation. Kích thước mẫu và ngưỡng hữu ích phải khóa theo thiết kế/budget trước thu dữ liệu, không tự đặt một số để hợp thức hóa kết quả hiện tại.

## Bàn giao

Hoàn tất audit/calibration mô tả trong phạm vi có dữ liệu. Predictive validity, criterion validity, formal test–retest và human outcome vẫn chưa được thiết lập. Owner quyết định thử vòng validation; không cấp quyền thay production từ báo cáo này.
