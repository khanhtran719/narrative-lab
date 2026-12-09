# EXP-009 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Promise-first có thể cải thiện alignment so narrative-first
- Baseline/intervention: Cùng fact pack002 cảnh thương lượng;hai tác giả fresh,mỗi người một quy trình
- Controlled variables và trade-off dự kiến: Prompt,word budget và facts chung;author confounded,n=1/arm;không generalize process causality
- Primary/decision đã khóa: Q/P/I + sequence receipt;exploratory feasibility
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

EXP-009: thứ tự lưu artifact đã được kiểm ở [receipt coordinator](../process-and-freeze-verification.json). Một tác giả/arm, author confound; fact pack do coordinator tạo (không người dùng cung cấp trực tiếp), thiếu ngày của hẹn16:30 khiến cả hai scene đặt thứNăm thay vì thứSáu của v2. Không suy causal process advantage.

## Kết quả thực thi

Hai tác giả536 và522 đơn vị cảnh. Promise-first được reviewer1 chọn; reviewer2 hòa. Chỉ xác nhận quy trình lưu hai bước thực sự đã xảy ra. Một tác giả mỗi arm, khác giọng/độ dài và cùng thiếu ngày giờ Lợi trong input: không có bằng chứng ưu thế nhân quả của promise-first.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|narrative-first|V33269|573|4/4/3/4/4/4|4/4/3/4/4/4|
|promise-first|V34272|568|4/4/4/4/4/4|4/4/4/4/4/4|

Reviewer1: **prefer**, V34272. Title và số dư mở/kết giữ chính xác tiền chưa về, vẫn giữ cái giá Duyên và lỗi Tâm. V33269 cũng hoàn tất promise nhưng nhiều vòng giải thích hơn. Chỉ preference alignment cảnh.

Reviewer2: **tie**, V34272, V33269. Cả hai thực hiện promise bằng thỏa thuận chưa là tiền về, giữ trách nhiệm (L274–318; L322–384). V34272 định vị sớm/chốt80 chưa về; V33269 cho Duyên nói chưa muốn đổi và khép Lợi về. Clarity/bản sắc là trade-off Q/P/I; không ép thua theo trung bình vì O3.

Quyết định theo quy tắc đã khóa: **EXPLORATORY_PROCESS_ONLY**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
