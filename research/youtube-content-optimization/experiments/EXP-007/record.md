# EXP-007 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Kết làm rõ phần hoàn tất vẫn giữ phần chưa biết
- Baseline/intervention: 001 C7 nguyên bản;central-resolution variant;open-but-fulfilled variant
- Controlled variables và trade-off dự kiến: Cùng bán lại và phí cũ,người nhận biết vệt;không hoàn vốn giả
- Primary/decision đã khóa: P/I;không đóng mọi nhánh
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Central-resolution có mặt trong lựa chọn cả hai, nhưng reviewer2 hòa với open-but-fulfilled. Không coi kết mở là lỗi hoặc dùng điểm tổng chọn bản đóng hơn.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V16699|282|NE/4/3/4/4/4|NE/3/3/3/4/4|
|central-resolution|V19949|279|NE/4/4/4/4/4|NE/4/4/4/4/4|
|open-but-fulfilled|V25529|254|NE/4/3/4/4/4|NE/4/4/4/4/4|

Reviewer1: **prefer**, V19949. P/I đều mạnh; V19949 đặt chi cũ/chi mới liền nhau và kết ở quyền biết người sau gọn rõ. Khác biệt O và độ gọn trong cùng bậc P/I đủ cho preference biên tập, không phải hiệu quả nghe.

Reviewer2: **tie**, V19949, V25529. Cả hai khép hai đường hàng, đủ chi cũ/mới, giữ giới hạn lãi/giảm trả (L109–117; L133–141). V19949 gọi rõ câu hỏi bàn kiểm; V25529 gọn, kết nhìn vệt. Chưa có căn cứ P/I ép hơn kém. V16699 khép tốt nhưng câu tính cần nối chi cũ (L123).

Quyết định theo quy tắc đã khóa: **KEEP_OR_TEST_HUMAN**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
