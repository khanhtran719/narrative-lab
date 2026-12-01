# S4 — kiểm tra bản cuối trong phạm vi

Ngày01/12/2026. Auditor=`author`, **self-audit**. Đây là kiểm tra nguồn và mô phỏng phục vụ kịch bản, không phải thẩm định hoạt động một hộ kinh doanh thật. Final: [Hai đầu cân](final-script.md), SHA-256 `7547cfa0bba4483eb4e6d7c881bdb697400e0c066ab45e1214307c3ed4f36bab`. Raw independent review chỉ áp dụng draft; [revision log](revision-log.md) ghi hậu kiểm bản sửa.

## Claim / oracle / kết quả

|Phạm vi actual text|Oracle và phép đối chiếu|Kết quả và giới hạn|
|---|---|---|
|C1–2: Thu có nghề nhưng mới mua bằng tiền mình; khởi sự tháng3/2023|Brief/design; hai chuyến thử đặt trong tháng3 ở final. Lịch kéo tới12/2024=22 tháng giao dịch.|PASS continuity trong hư cấu. Không phải tiểu sử người thật.|
|C2:300 vào việc,120 quỹ sống,230 còn sau setup|420=300+120;300−45 thiết bị−15 setup−10 cọc=230.|PASS simulation. Không dùng420 như mức vốn chuẩn của ngành.|
|C3–4: nhu cầu khác nhau về độ già; tổn thương nhựa có thể biểu hiện trễ|S01 ACIAR §7.2.3 trang in41–42, đọc lại nội dung; S03 FAO §2.4 đã đọc ở S1. C4 giữ các nguyên nhân khác và không chẩn đoán qua ảnh.|SOURCE-supported cơ chế, không VERIFIED nguyên nhân lô hư cấu. Không truyền công thức xử lý hóa chất.|
|C4: kỳ vọng khác thực nhận; lô3t bị lỗ|Ledger L03 và detail forecast.3.000=1.500+1.200+300kg;54,3−54−6,3=−6; forecast62,6−54−6,3=2,3.|PASS phép tính và mass balance. Kg/giá đều SIMULATION. Lỗ6 chưa gồm chi chung/thuế; không tính trùng với P2.|
|C5–6: người trồng có đầu ra khác; thị trường thuận không kéo mãi|S04/S07 khác tháng/địa bàn; S05/S06 operator accounts có giới hạn. Script chỉ kể người mua của Thu đổi nhu cầu; không nói cả vùng suy thoái hay suy một nguyên nhân toàn ngành.|PASS phạm vi claim. Cạnh tranh, lịch giao và lời thoại cụ thể là hư cấu.|
|C7: thiếu tiền trước ngày hẹn|Ledger9–13/9/2024; thứHai9/9, thứBa10/9, thứTư11/9.24+15=39<45; bán20 trước chi45 còn14. Ngày13 thu10 khoản khác còn24.|PASS tại các ngày được mô hình. Khoản90 dự kiến không được cộng vào tiền đã thu. Không có vay/góp vốn ngầm. Không chứng minh thanh khoản mọi ngày.|
|C7–8: hồi tiền và khoản90 còn dở|Detail P4: doanh thu810+35+215=1.060; thu500+75+405=980; chi760+141+189=1.090; rút14+0+14=28. Quỹ364→90→24→226. Khoản90 thu60 tháng10, còn30 cuối12.|PASS; giải quyết N012-A2-001 bằng một disaggregation có thể replay, không đổi tổng cũ. Chưa biết có thu được30 còn lại.|
|C8: hai tháng cuối và120 còn phải thu|P5 thu820=100 nợ đầu kỳ+720 doanh thu kỳ mới; nợ cuối60 cũ+60 mới=120. Trong60 cũ có30 trễ nói trên. Tiền226+820−706,5−14=325,5.|PASS. Quỹ tăng gồm73,5 chênh hoạt động+40 giảm phải thu−14 rút sống; không nhầm tăng tiền với toàn bộ lợi nhuận.|
|C8: hơn7tỷ bán, vốn chưa rút, thu nhập chủ|Tổng revenue7.337 triệu; draws144; capital distribution0. Quỹ sống120+144−176=88. Thiết bị gốc75, carrying48, giá bán chưa biết; cọc10. Không có vay; payable/inventory0 chỉ ở ranh kỳ giả định.|PASS định nghĩa trong mô hình. Thu nhập chủ không phải vốn đã hoàn lại; không tuyên bố lợi nhuận kế toán/kinh tế. Công Thu chưa định giá.|
|C2/C8: đăng ký, chứng từ, phân lô, vệ sinh|S09 văn bản chính thức Điều8(2)(b),20–24 đọc trực tiếp lại; S08 nguồn chính thức từng đọc ở S1. Script mô tả việc nhân vật làm, không tuyên bố giấy đăng ký đủ toàn bộ điều kiện.|PASS đối với phạm vi mô tả đã thu hẹp. Không có claim thuế suất, miễn giấy, phạt, deadline. Kiểm toàn bộ sửa đổi, thủ tục địa phương và tính đủ nghĩa vụ thuế: NOT RUN; không dùng phần này để ký compliance.|
|Ranh giới fiction/source|Lời dẫn có nhãn hư cấu/giá mô phỏng; research A01–A05; không đưa người thật từ nguồn vào lời thoại, không fake interview.|PASS trong các artifacts này. Không có fieldwork hay practitioner validation.|

S09 bổ sung kiểm tra chỉ hỗ trợ mô tả nguồn gốc/vệ sinh, không biến mọi hành động của cơ sở hư cấu thành tuân thủ đã xác minh. Khoản `tax_fee_cash` trong ledger là chi phí thực chi do tác giả đặt, **không** mức thuế hợp pháp đã tính. Vì final không nói đã nộp đủ mọi thuế hoặc đưa tỷ suất sau thuế, không dùng disclosure để hợp thức hóa một claim như vậy. Số325,5 chỉ là tiền theo các giao dịch đã ghi. Nghĩa vụ phát sinh ngoài mô hình chưa định lượng; payable0 không có nghĩa không còn bất kỳ nghĩa vụ pháp luật nào.

## Replay và phạm vi hậu kiểm

Chạy từ repo root:

```sh
python3 projects/FLAGSHIP-012/verify-ledger.py
```

[82 phép đối chiếu](integrity-checks.json) PASS: đầu kỳ, hàng mua/bán/loại bỏ, các thành phần chi, thu tiền/phải thu, dòng tiền ngày, cầu nối P4/P5, forecast tách actual, rút sống, tài sản và cân đối cuối. Script riêng của project chỉ đọc ledger; không đổi studio/skill/standard. [Replay trước revision](arithmetic-replay.json) giữ nguyên59 kiểm tra để đối chiếu, không được gọi độc lập với author. Công thức phụ thuộc các giả định đã khai; đây không phải82 chứng cứ thị trường.

Đã đọc toàn draft và toàn diff final, hậu kiểm liên tục C2–4 và C7–8: không đổi tổng kỳ, người mua không xuất hiện cứu tất cả hàng, khoản nợ không tự biến mất. Không tìm thấy confirmed Critical consistency failure trong phạm vi này. Việc đối chiếu sao chép chỉ gồm nội dung gốc do tác giả viết và scope trước đó FLAGSHIP-007 C1–3; không có automated toàn-internet plagiarism clearance.

Nhịp đọc: thân5.861 đơn vị cách trắng;23,4–26,6 phút ở250–220 đơn vị/phút đã đặt trước. Đã rà văn bản phần số tiền và chuyển chương; chưa có đọc/nghe thật, không đo retention hay mức hiểu. C7–8 vẫn là phần cần người nghe kiểm xem có theo kịp số tiền không.

Research giữ nguyên hồ sơ gốc; ba batches hậu kiểm ở lượt này mở S01/S09 và tìm đúng passages, tổng16/18 batches; không thêm nguồn để đếm lại origins. S01 locators: §7.2.3 trang41–42, giới hạn sample/standard error, §7.2.5 trang44–45. S09 locators như bảng; URL ở [research.md](research.md). Không lưu full nguồn.

**Kết luận:** PASS trong phạm vi continuity, claim đã thu hẹp và arithmetic mô phỏng; không legal sign-off, market validation hoặc human acceptance. G5 phải chờ người dùng đọc đúng bản cuối.
