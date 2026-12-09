# EXP-006 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Thứ tự hé lộ có thể giảm nhầm mà giữ điều cần biết
- Baseline/intervention: 001 mở nguyên bản selective non-linear;chronological;progressive problem discovery
- Controlled variables và trade-off dự kiến: Cùng tình trạng hai hộp/quyền biết,không thêm twist giả
- Primary/decision đã khóa: O/Q;không mặc định phi tuyến tốt hơn
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Khám phá dần có preference từ reviewer1; reviewer2 hòa với trình tự thời gian. Không chọn tuyến tính hay phi tuyến làm quy tắc toàn cục.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V57288|156|4/3/3/3/NE/4|3/2/3/2/3/3|
|chronological|V86400|154|3/3/4/3/NE/4|4/3/4/3/3/4|
|progressive-discovery|V56412|149|4/3/4/3/NE/4|4/3/4/3/3/3|

Reviewer1: **prefer**, V56412. Đặt hai hộp cùng khung trước lịch sử giúp định hướng, giữ câu hỏi đường bán. V57288 đổi thời gian nhiều hơn; V86400 dễ theo nhưng promise đến muộn. Không coi trật tự này luôn tốt hơn.

Reviewer2: **tie**, V86400, V56412. Lịch sử đi trước (L154–158) giảm nối ngược; vật thể đi trước (L162–166) tạo khám phá vẫn rõ. Hai lợi ích cho O/Q ngang nhau; mơ hồ kiểm L166 là chi phí I nhỏ chưa đủ quyết định trật tự nào hơn. V57288 thêm tải người/bàn (L170–174). Không mặc định tuyến tính tốt hơn.

Quyết định theo quy tắc đã khóa: **KEEP_OR_TEST_HUMAN**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
