# EXP-001 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Điểm vào lựa chọn/kinh tế làm promise dễ nhận ra hơn
- Baseline/intervention: 001 C1 nguyên bản;economic dilemma;character decision;consequence-first
- Controlled variables và trade-off dự kiến: Cùng hai hộp, tiền hoàn/tiền COD, quyền quyết định;đổi trọng tâm có thể mất người mua
- Primary/decision đã khóa: Q;O/I guardrail
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Không chọn một opening thắng. Economic-dilemma thuộc tập ưa thích của cả hai nhưng reviewer1 còn hòa với character-decision: chưa đạt quy tắc đồng thuận duy nhất. Không suy lựa chọn người xem.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V16114|156|4/3/3/3/NE/4|3/2/3/2/NE/3|
|economic-dilemma|V37744|149|4/4/4/4/NE/4|4/4/4/3/NE/4|
|character-decision|V68781|149|4/4/4/3/NE/4|4/3/4/3/NE/4|
|consequence-first|V86129|155|4/3/3/4/NE/4|4/3/4/3/NE/4|

Reviewer1: **tie**, V37744, V68781. V37744 rõ bàn kiểm/shop và tiền/hàng; V68781 dừng tay cụ thể rồi cho quyền biết từng hộp. Cả hai Q/O/I rõ, lợi thế E của V37744 không bắt buộc thắng mục tiêu này. Hai bản còn lại cần nối thời gian/chủ thể nhiều hơn.

Reviewer2: **prefer**, V37744. Cho Q/O/I, lời hứa rõ và phân vai người kiểm/shop chọn (L84–88). V68781/V86129 cũng mạnh, gọi giá/phí cụ thể hơn (L68–80); V16114 tốn định vị, gom quyền vào kiểm (L92–96). Không dự báo hấp dẫn.

Quyết định theo quy tắc đã khóa: **KEEP_OR_TEST_HUMAN**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
