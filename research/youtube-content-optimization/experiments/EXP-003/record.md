# EXP-003 — hồ sơ thí nghiệm

Trạng thái: COMPLETE_TEXT_REVIEW. Hai bộ kết quả đã khóa trước coordinator đối chiếu mapping.

- Hypothesis/mục tiêu: Gọn nền hoặc gắn lại hạn hiện tại giúp định hướng
- Baseline/intervention: 002 C2 nguyên bản;reduced exposition;increased causal progression
- Controlled variables và trade-off dự kiến: Giữ năng lực,đội,tủ,vốn và chi đã trả;độ dài là một phần treatment
- Primary/decision đã khóa: O/C;không cắt cảnh yên chỉ vì ít biến cố
- Expected benefit: làm rõ đúng cơ chế mục tiêu trong văn bản, chưa là cải thiện khán giả đo được.
- Method: [thiết kế chung](../24-experiment-design.md), hai reviewer mới nhận context giống nhau, mã ẩn và thứ tự khác nhau; [khóa stimulus](../stimuli-freeze.json). Vector C1 là phán đoán editorial; không p-value.
- Actual stimuli và độ dài/hash: [mapping](../condition-mapping.json) chỉ coordinator đọc trước khóa; control001–008 có locator nguyên văn.
- Results/acceptance: xem kết quả đã khóa dưới đây. Next owner: coordinator thực hiện phần010 khả thi, sau đó whole-script review; Project Owner/người nghe quyết định ngoài phạm vi AI text.
- Evidence limitations: một nguồn truyện/bộ; bản ngắn có thể khác tải nghe; nhiều biến thể chia sẻ nội dung, không độc lập thống kê. Không có audio, người nghe, impressions hoặc retention.

## Kết quả thực thi

Reduced-exposition ngắn41,9% là một phần treatment, không cân bằng độ dài. Causal-progression ngắn22,4%, được reviewer2 chọn nhưng reviewer1 hòa với original. Không đủ cơ sở cắt các cảnh yên toàn hệ thống.

|Condition|Mã ẩn|Đơn vị tách bởi khoảng trắng|R1 Q/C/O/E/P/I|R2 Q/C/O/E/P/I|
|---|---|---:|---|---|
|original|V91059|501|NE/4/4/4/NE/4|NE/3/3/3/NE/4|
|reduced-exposition|V36711|291|NE/3/4/3/NE/4|NE/3/4/3/NE/4|
|causal-progression|V22252|389|NE/4/4/4/NE/4|NE/4/3/4/NE/4|

Reviewer1: **tie**, V22252, V91059. V22252 neo phiếu/tiền hiện tại rồi giải thích; V91059 tích lũy nghề, đội, lịch đúng rồi quay về phiếu. Cả hai nhân quả rõ, cảnh yên có chức năng; không yêu cầu tốc độ để ép chọn. V36711 gọn nhưng nối động lực/dòng tiền ít cụ thể hơn.

Reviewer2: **prefer**, V22252. Cho O/C, mở28, nối nghề không thay tiền và lịch cũ dẫn hẹn đội (L241–249) làm nền có nhân quả. Chấp nhận đổi mốc/câu dày. V36711 nhẹ hơn nhưng lược nối (L253–261); V91059 giàu cảnh yên nhưng nút tiền muộn (L227–237). Không chấm nhanh mặc định tốt hơn.

Quyết định theo quy tắc đã khóa: **KEEP_OR_TEST_HUMAN**. Eligible for combination: False. Reviewers do not both prefer one same variant.

[Raw review1](../review-1/review.md) · [raw review2](../review-2/review.md) · [lock](../ratings-lock.json). PASS-in-scope của critic chỉ đối chiếu excerpt với fact pack hư cấu; không là integrity approval toàn script/ngành. Không sửa raw scores.
