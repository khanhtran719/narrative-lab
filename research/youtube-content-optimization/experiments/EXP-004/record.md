# EXP-004 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Quyết định có chủ thể làm chuỗi hành động rõ
- Baseline/intervention: 002 đoạn tách giấy nguyên bản chủ động;passive ablation
- Controlled variables và trade-off dự kiến: Cùng phạm vi chưa rõ/đãký và tờ mái bị tách;không kết luận mọi đoạn original thụ động
- Primary/decision đã khóa: C;support duy trì nếu original thắng
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Hai người chọn original có Tâm tự nhận định, định gộp rồi tách giấy. Đây là support duy trì cơ chế có sẵn, không một cải thiện mới của v2.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V28337|169|NE/4/4/4/4/4|NE/4/4/4/4/4|
|passive-ablation|V45940|162|NE/2/3/4/4/3|NE/3/3/3/3/4|

Reviewer1: **prefer**, V28337. Chủ thể muốn tiện máy, định gộp rồi đổi hành động hiện cụ thể. V45940 giữ đúng tách khoản nhưng bị động hóa người quyết định; preference theo C, không gọi bản kia sai sự kiện.

Reviewer2: **prefer**, V28337. Cho C, Tâm trực tiếp đổi từ định gộp sang tự tách có động cơ/trách nhiệm (L24–28); V45940 bị động hóa việc ấy (L16–20).

Quyết định theo quy tắc đã khóa: **MAINTAIN_MECHANISM**. Eligible for combination: False. Both prefer original/control; no improvement over control.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
