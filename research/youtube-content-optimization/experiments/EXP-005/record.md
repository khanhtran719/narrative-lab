# EXP-005 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Nêu rủi ro gần gũi giúp nhận ra ý nghĩa mà không giảng đạo
- Baseline/intervention: 001 ending đoạn riêng original;variant nối khoản hoàn với phần việc phía sau
- Controlled variables và trade-off dự kiến: Cùng hiện vật,phí/quyền,không phổ quát chính sách;nguy cơ overexplain
- Primary/decision đã khóa: Q/I;không đo self-relevance thật
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Cả hai hòa giữa hình ảnh riêng và lời nối ý tường minh. Bản relevance dài24,6% hơn control. Lợi ích diễn giải có thể đổi lấy giải thích lặp; chưa có self-relevance test.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V73615|65|3/3/4/2/4/4|3/3/4/NE/4/4|
|relevance|V14068|81|4/3/3/3/4/4|4/3/3/NE/4/4|

Reviewer1: **tie**, V14068, V73615. V14068 tường minh ý tiền đã xong/hàng đi tiếp; V73615 để hình ảnh mang ý và định hướng gọn hơn. Mục tiêu nhận diện ý nghĩa và tránh giảng đạo không phân định một thứ tự duy nhất.

Reviewer2: **tie**, V73615, V14068. V73615 để tem/vệt mang ý nghĩa (L210); V14068 gọi rõ tiền xong nhưng việc tiếp (L214), đổi lại lặp ý. Theo Q/I hai lợi ích cân nhau, cùng giữ disclosure. Không có người nghe để phân xử rõ thực tế.

Quyết định theo quy tắc đã khóa: **KEEP_OR_TEST_HUMAN**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
