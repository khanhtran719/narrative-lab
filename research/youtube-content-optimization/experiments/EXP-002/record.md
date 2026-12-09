# EXP-002 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Cơ chế nhân quả cần cho việc hiểu quyết định
- Baseline/intervention: 001 đoạn chọn giày nguyên bản;context-only ablation;conflict-only variant
- Controlled variables và trade-off dự kiến: Cùng việc chờ2ngày/hạn nhận lô;ablation cố ý yếu hơn, không chứng minh original thiếu kinh tế
- Primary/decision đã khóa: E/C;chỉ necessity/maintenance nếu original thắng
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Ablation bối cảnh bị đánh giá yếu hơn về cơ chế; conflict-only và original vẫn có bất đồng preference. Không dùng thử này để nói v2 thiếu kinh tế; thiết kế cố tình bỏ quan hệ lựa chọn trong một arm.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V69521|115|NE/4/3/4/NE/4|3/4/4/4/3/4|
|context-only-ablation|V49664|127|NE/3/4/2/NE/4|2/2/3/2/3/4|
|conflict-only|V53460|130|NE/4/4/4/NE/4|3/4/4/3/3/4|

Reviewer1: **prefer**, V53460. Giá đổi lấy công nhận hàng và giá cao còn là cuộc hỏi gắn với hành động chờ có hạn. V69521 mạnh và rõ chi chờ hơn nhưng kết trừu tượng hơn; V49664 chủ yếu liệt kê. Chọn theo E/C kèm khả năng theo trên chữ, không lấy trung bình.

Reviewer2: **prefer**, V69521. Cho E/C, người trả và chi phí chờ/xử lý giải thích lựa chọn (L53–55). V53460 mạnh ở tiền/công việc/giao (L41–43) nhưng tiêu chuẩn lợi ích ròng mờ hơn; V49664 thiên danh mục (L47–49). Không kết luận chờ tối ưu.

Quyết định theo quy tắc đã khóa: **ABLATION_INCONCLUSIVE**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
