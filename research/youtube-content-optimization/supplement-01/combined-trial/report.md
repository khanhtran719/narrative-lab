# SUP-EXP-01 — Kết quả phép thử kết hợp

**EXPERIMENTAL RESULT: NO_COMBINED_SIGNAL.** Đã hoàn tất bốn stimulus và hai review mới độc lập với tác giả, khóa kết quả sau exit 0 từng lượt. Tổ hợp không đạt quy tắc lợi ích đã khóa; không sửa văn bản hay thêm reviewer để tìm kết quả thuận lợi. EXP-010 cũ vẫn giữ nguyên trạng thái multi-method NOT_RUN theo gate cũ.

## Phép thử đã thực hiện

Một cảnh C7 của truyện 002, thiết kế thăm dò 2×2. A tách loại tiền và đoạn cuối; B đưa phát hiện máng tính trùng lên trước phần kể thao tác kiểm tra. 00 và 10 là nguyên byte hai bản EXP-010; 01/11 ghép đúng cùng đoạn đầu thay thế; đoạn Lợi không đổi. Độ dài 352/360/352/360 đơn vị cách trắng, trong ±10%. [Protocol](protocol.md), [freeze trước viết B](protocol-freeze.json), [freeze stimulus/packets trước review](stimulus-packet-freeze.json).

Hai reviewer nhận cùng context/sổ hư cấu, C1 cố định và bốn mã, khác thứ tự; không nhận condition, hướng giả thuyết, mapping, điểm cũ hoặc review nhau. Cơ chế sửa có thể đoán qua chữ; **condition-hidden, không double-blind**. Mỗi reviewer là một fresh Codex invocation riêng, không người nghe thật. Cùng yêu cầu `gpt-6.2-astra/high`; model/effort phục vụ thực tế UNKNOWN. R1 exit 0 được thu và output khóa trước khởi chạy R2; R2 cũng exit 0. Đây không là bằng chứng đa dạng model. Logs không ghi tool call; đầu vào ngoài packet đều được reviewer trả lời là không.

## Kết quả vector

Thứ tự điểm **Q/C/O/E/P/I**, 0–4 theo C1, ordinal. Không cộng thành effect size.

| Ô | Mã | R1 | R2 |
|---|---|---|---|
| 00 — gốc | V5832 | 3/4/3/4/4/4 | 3/4/3/4/4/4 |
| 10 — A | V9274 | 3/4/4/4/4/4 | 3/4/4/4/4/4 |
| 01 — B | V1649 | 3/4/3/4/4/4 | 3/3/3/4/4/4 |
| 11 — A+B | V7061 | 3/4/4/4/4/4 | 3/3/4/4/4/4 |

[48 ratings riêng của supplement](ratings.csv), [raw R1](reviews/R1.json), [raw R2](reviews/R2.json), [lock R1](reviews/R1-lock.json), [lock R2](reviews/R2-lock.json), [đối chiếu thực thi quy tắc](analysis.json). Không nhập vào 297 hàng full-script lịch sử.

| Outcome khóa trước | R1 | R2 |
|---|---|---|
| O: 11 so 01; đồng thời A so gốc | Tăng 3→4 cả hai tương phản, ưu tiên 11 hơn 01 | Tăng 3→4 cả hai tương phản, ưu tiên 11 hơn 01 |
| C: 11 so 10 | Điểm hòa 4; preference chọn 10 hơn 11 | 11 thấp hơn: 3 so 4; preference chọn 10 hơn 11 |
| C: B so gốc | Điểm hòa 4; preference chọn gốc | 3 so 4; chọn gốc |
| E/I và material integrity | E/I đều 4; bốn PASS | E/I đều 4; bốn PASS, mơ hồ nhẹ ở hai bản gốc/A=0 |
| Preference toàn cảnh | 10 > 11 > 00 > 01 | 10 > (11 = 00) > 01 |

**Quy tắc không đạt:** cả hai critic không ưu tiên 11 hơn 10 trên C; R2 còn giảm C và single-factor B không có hướng phù hợp. Không có NE ở tương phản chính, không có veto E/I hoặc material integrity. Vì vậy là **NO_COMBINED_SIGNAL**, không INCONCLUSIVE hay SIGNAL. Đây là kết quả âm cho tổ hợp cụ thể, không chứng minh mọi cách kết hợp can thiệp đều thất bại.

## Căn cứ và phản chứng

R1 `V1649/V7061.ratings[C]`, R2 cùng locator P1: đưa kết luận lên trước rồi lùi về “đã giở” khiến người đọc nối lại một bước. Cả hai thích trình tự cũ: xem giấy, chỉ phần, thấy trùng rồi gạch/ký. R1 vẫn chấm cả bốn C=4 vì neo thô có thể bao trùm khác biệt nhỏ; không sửa điểm để khớp preference. R2 phân biệt mức 3/4.

R1/R2 `O_ranking` và V9274/V7061 P3–P5: ba loại tiền có điểm tựa riêng, nhắc trả công/trả Hương trước số dư thứ Sáu. Counterevidence: lời giải thích thêm làm chậm nhịp; bản gốc gọn và định nghĩa chênh bằng trừ chi phí trực tiếp hơn. Cả bốn còn phải chuyển thời gian từ quyết toán về ảnh thứ Sáu. Các đánh giá này chỉ có giá trị biên tập cục bộ qua chữ.

Cả hai trả lời đúng bản chất 112/120/2 và việc gạch máng; các phép tính 28+80−64−42=2, 1.222−1.110=112, vốn 120 trong cash 232 đều có oracle ngay trong packet. Reviewer tự tách điều văn bản nói và điều lấy từ context. **Không dùng tám bộ trả lời đúng để báo tỷ lệ hiểu của khán giả hoặc hiệu quả nghe.** Chỗ “đã trả mọi khoản” ở 00/01 được R2 ghi ma sát nhẹ vì phần chênh vẫn trước thuế; không phải material FAIL, không âm thầm sửa stimulus.

## Quyết định

Không đưa B hoặc tổ hợp vào bản đề xuất hiện hành. Kết quả củng cố hẹp khả năng định hướng tiền của A trong cảnh, đồng thời cho phản chứng với giả thuyết đưa phát hiện lên trước sẽ luôn rõ nhân quả hơn. Giữ nguyên B001/B002/C003 và các finding đã chấp nhận của toàn văn. Không suy kết quả này thành thêm một winner toàn văn hoặc tăng CTR/retention.

S06 **hoàn tất thử nghiệm bổ sung theo phạm vi đã khóa**. S07 không cần vòng rerating mới: [audit phương pháp độc lập](../method-audit/audit.md) đã tái tính agreement, sensitivity và split holdout. C1 vẫn EXPERIMENTAL; chưa đủ để thay rubric cũ hoặc tuyên bố predictive validity. Human acceptance và roadmap chưa được quyết định.
