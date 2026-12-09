# 30 — So sánh ba bộ kịch bản toàn văn

**Đã hoàn tất ba review độc lập; đề xuất B001 / B002 / C003 cho owner review. Final red-team đã hoàn tất; xem [đối soát](../council/final-red-team-disposition.md).** A giữ nguyên v2; B sửa có mục tiêu; C là thử kết cấu, không mặc định tốt hơn. Ba chủ đề giữ nguyên: đường đi hàng hoàn, lịch thu/trả của một nhà thầu, hai người bạn qua chín năm. [Protocol](protocol.md) · [Phương pháp review](31-independent-blind-review.md).

## Bằng chứng trước viết

008 là can thiệp duy nhất qua gate promising trên trích đoạn; 010 tích hợp vào toàn C7 của truyện 002 được hai critic mới ưu tiên. Transfer sang 003 không có ưu tiên duy nhất đồng thuận. Vì vậy chỉ B002 nhận đúng đoạn tích hợp; B001 và B003 sửa các finding cục bộ có locator, chưa phải kỹ thuật đã được xác nhận. C của mỗi truyện là composite treatment thăm dò. [Synthesis25](../experiments/25-experiment-synthesis.md).

|Truyện|A → B|A → C|Trade-off cần critic kiểm|
|---|---|---|---|
|001 · Kiện hàng có hai địa chỉ|Làm rõ phần thu nhỉnh hơn và hạn chốt lô; chuyển hai đoạn môi trường cạnh máy xay|Đúng đôi trong ảnh: mở ở người mua sau, lần ngược vật chứng và trở về xuất hàng|B thêm giải thích; C đưa phân biệt hai tuyến thu tiền về muộn, nhánh máy có thể ngắt trục giày|
|002 · Hẹn trả vào thứ Sáu|Chỉ thay thân C7 bằng 010 integration: quyết toán → ứng dụng → ảnh thứ Sáu|Bốn rưỡi thì Lợi về: mở trước giờ đi, lùi về thứ Năm, lần lượt ai có quyền dời hạn|C giảm dung lượng nhưng dồn tiền cuối kỳ vào một đoạn; cần giữ Duyên/Hương/Lợi có quyền riêng|
|003 · Chừa chỗ cho một cái tên|Chỉ đổi “Bảy năm sau” thành “Cuối năm 2024” ở L9|Mở ở lời nhờ Vân bỏ qua, theo riêng Vân rồi Mai trước khi hội tụ năm 2024|Không biến hai rổ chi thành cuộc thi tiết kiệm; không ép kết giải quyết hết chăm sóc|

Changelog, packaging B/C và self-check có locator trong từng [Dossier001](script-01/Dossier.md), [Dossier002](script-02/Dossier.md) và [Dossier003](script-03/Dossier.md). Không dùng self-check thay review độc lập.

## Đối chiếu chức năng với thị trường

Đối chiếu dưới đây do coordinator thực hiện từ phân tích thị trường đã lưu, **không nằm trong blind review** và không là đo performance tương đương. Không mở lại holdout để sửa neo C1.

|Bộ|Cơ chế nguồn để đối chiếu|Giống, khác và giới hạn|
|---|---|---|
|001|CONTENT02, 2:22–6:10; CONTENT10, 1:28–3:00 và 16:11–19:17, [bản đồ18](../retention-analysis/18-retention-risk-mapping.md)|Điều kiện kinh tế làm đổi lựa chọn. 001 theo vật và quyền xử lý, không kể hành trình mở doanh nghiệp. Việc cho thấy điểm dừng chờ có căn cứ chức năng; không cần vay cấu trúc bậc hay hứa thành công.|
|002|CONTENT04, 13:10–20:40, [reader report, mục CONTENT04](../market-research/content-group-1.md); CONTENT18, 24:43–29:43 theo report18|Phân biệt giá hợp đồng, khoản đã ký và tiền dùng được. Nguồn04 theo nhiều công trình với thuế/vay; 002 hẹp vào một kỳ trả. Những con số ngành của nguồn vẫn chỉ SOURCE, không oracle của mô phỏng002.|
|003|CONTENT29, 21:29–24:07 L610–681 và 1:42:32–1:46:59 L2924–3051, [reader report](../market-research/content-group-3b.md)|Quyền nghề và quan hệ tạo ý nghĩa cho lời hứa cuối. 003 là hai cuộc đời hư cấu, nguồn29 là phỏng vấn; không chuyển chia sẻ riêng hay y tế thành twist, không suy độ dài podcast chứng minh người nghe thích nhịp chậm.|

Cả ba được so theo chức năng có thể quan sát trên văn bản. Các nguồn khác format/tuổi/kênh, chưa có gold standard outcome và chưa xem audiovisual; không xếp script này hơn video thị trường bằng tổng điểm.

## Kết quả, tiền và phiên bản khuyến nghị

[Self-check tiền và niên đại](economic-chronology-self-check.json) là kiểm của coordinator, **không independent approval**. Cả ba A trùng byte với v2; [inventory](script-inventory.json) ghi hash và độ dài của cả chín bản; [61 mục hash tác giả](author-receipt-verification.json) khớp. [Các packet](packet-verification.json) giữ nguyên protocol và 21 file đã khóa.

| Bộ | A / B / C: đơn vị thân truyện | Phút ước tính A / B / C, gồm nghỉ | Kết quả tiền và niên đại trong phạm vi mô phỏng |
|---|---|---|---|
| 001 | 1.946 / 1.976 / 1.805 | 12,23–13,90 / 12,42–14,11 / 11,35–12,89 | 220−120=100 nghìn, so130 nghìn là phần thu theo phương án; không lãi toàn vòng. Hạ đã nhận hoàn tiền, đơn COD chưa thu; shop chọn trạng thái trước lần bán mới. |
| 002 | 2.912 / 2.920 / 2.598 | 18,30–20,80 / 18,35–20,86 / 16,33–18,56 | Thứ Sáu28+80−64−42=2 triệu, thứ Hai nhận220. Cuối kỳ1.222−1.110=112 trước thuế/công chủ; cộng120 vốn thành232. Lợi hẹn16:30 thứ Sáu. |
| 003 | 3.977 / 3.977 / 3.607 | 25,00–28,41 / 25,00–28,41 / 22,67–25,76 | 5,7 và5,4 triệu là hai số dư bộ phận khác rổ, không so tiết kiệm. Các mốc2015/2017/2021/2023/2024 khôi phục được; lời nhờ không gửi không thành thông tin Mai biết. |

Estimator: đơn vị cách trắng, bỏ heading/disclosure L3; chia175 đơn vị/phút, cộng10–25% thời gian nghỉ. Nếu đọc disclosure cộng riêng. Không có audio hoặc thời lượng đo. Mọi con số nhân vật là SIMULATION; số học khớp không chứng minh lương, chi phí hay quy trình ngành ngoài đời.

**Lựa chọn sau review:** B001, B002 và C003, theo [31](31-independent-blind-review.md) và [dispositions](selection-and-dispositions.md). B001 làm rõ lý do chờ và điểm chuyển lô. B002 được ưu tiên dù điểm hòa A, vì chia rõ loại tiền/kỳ ởL103–107. C003 làm hai cách hiểu của lời nhờ cùng hiện ra và đổi nghĩa lần gọi cuối. Các lựa chọn không thay baseline, không chứng minh audience uplift. C003 có Q thấp hơn A/B; C001/C002 có Narrative cao hơn bản được chọn. Không bản nào thắng mọi mục tiêu.

Các critic không báo material CF/HOLD trong phạm vi chính văn và oracle mô phỏng; không xác thực ngành/luật ngoài hồ sơ. Sáu Minor của bản chọn được chấp nhận như trade-off, chưa sửa. Title003 có ambiguity mốc năm được loại khỏi đề xuất hiện tại bằng concept có sẵn *Chừa chỗ cho một cái tên*, giữ raw packet. Confidence về lựa chọn biên tập vừa vì mỗi bộ chỉ một critic; listener/CTR/retention vẫn UNKNOWN.

**Tác động vận hành lời kể:** giữ các từ gọi loại khoản/thời điểm ở002; gọi năm trong thân lời ở003 kể cả khi không đọc heading; phân biệt người mua lô, linh kiện và giày ở001. Dossier từng tác giả nêu cả nhược điểm mới và phương án title/thumbnail bằng chữ. Đây là chuẩn bị văn bản, không chỉ đạo hình/âm thanh hay sản xuất. Packaging riêng của C chưa được so trong phép review gói chung.

[31](31-independent-blind-review.md) lưu ba review hoàn tất cùng các lượt lỗi bị loại. Full review và lựa chọn đã đủ evidence theo protocol; independent final red-team đã hoàn tất cùng các finding được đối soát, giữ nguyên lựa chọn có điều kiện. Các estimator trong raw review dùng tốc độ khác; bảng ở báo cáo30 tiếp tục dùng cùng công thức175 đơn vị/phút +10–25% nghỉ cho cả chín bản, không gộp các estimate thành thời lượng đo.
