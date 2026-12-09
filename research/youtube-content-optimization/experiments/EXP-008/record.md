# EXP-008 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Tách loại tiền thành nhịp riêng giảm tải chữ nghe
- Baseline/intervention: 002 C7 đoạn112/120/2 nguyên bản;voice-over text variant
- Controlled variables và trade-off dự kiến: Giữ cash/thời điểm/vốn/trước thuế và công chủ;không có audio thật
- Primary/decision đã khóa: O/E;chỉ textual affordance
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Hai reviewer cùng chọn listening-first; O từ3 lên4 ở cả hai, E và I đều4 ở cả hai bản. Bản sửa165 đơn vị so157 (+5,1%). Đây là cơ hội định hướng tốt hơn trên chữ; cần full-context transfer và nghe thật. Không thay số tiền hay cho rằng nguyên bản sai.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V66003|157|NE/3/3/4/NE/4|NE/3/3/4/3/4|
|listening-first|V55934|165|NE/3/4/4/NE/4|NE/3/4/4/3/4|

Reviewer1: **prefer**, V55934. Ba đoạn có nhãn chênh/vốn/số dư thứ Sáu giảm việc giữ nhiều loại tiền trong một đoạn; cơ chế hai bản đều đúng phạm vi. Chưa kiểm audio.

Reviewer2: **prefer**, V55934. Cho O/E trên chữ, ba nhịp112–120–ảnh2 (L187–191) dễ tách hơn đoạn dài L197. Cả hai giữ loại tiền đúng pack; không có audio để kết luận nghe thật.

Quyết định theo quy tắc đã khóa: **PROMISING_TEXT_ONLY**. Eligible for combination: True. Primary deltas [[1, 0], [1, 0]]; no decline=True; gain=True; integrity/identity guard=True.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
