# Một lượt sửa chính — Ngày em đổi ca

Ngày 04/12/2026. Cùng tác giả `author` sở hữu [draft v1](draft-v1.md) và [bản cuối](final-script.md). Đây là revision theo [review độc lập thực tế](review/raw-review-supplement.md), không phải một lượt review độc lập mới của tác giả.

|Phiên bản|SHA256|
|---|---|
|Draft v1 đóng băng|`de803c0dbdd61d06c35c38ec4ee8e91ed461daa9988f6944961445bdd321775f`|
|Final v1, lần sửa nội dung thứ hai|`292293b87c0ca7b82f3ead507f1c5277a80b441f77fe7ca4130cbf00b699f0c1`|

## Finding và quyết định

**PL23-S3-EXCEPTION-01-F01 — Minor, nhận sửa.** Ở C02, đoạn bắt đầu “Đến tối, Lan gọi bố”, draft kể một động tác thị giác của bố nhưng chưa neo nguồn biết của Lan. Tác giả đổi “Ông đang phân loại …; có cuốn…” thành “Ông kể mình đang phân loại …, có cuốn…”. Chi tiết hiện được Lan nghe từ chính bố. Không cần thêm cuộc gọi có hình hoặc một lần gặp mới.

Oracle hậu kiểm: đọc trọn đoạn C02 và cuộc gọi tiếp theo từ góc Lan; chỉ ra được chủ thể cung cấp thông tin là bố, không phải người kể toàn tri. **VERIFIED-textual, PASS trong phạm vi này.** Đối chiếu [diff](revision.diff) xác nhận chỉ một dòng nội dung thay đổi, thêm hai đơn vị phân cách bằng khoảng trắng. Không thêm claim nghề, y khoa, số tiền, lịch hoặc tri thức mới. Bản draft vẫn giữ lỗi mơ hồ nguyên trạng; disposition resolved chỉ áp dụng cách xử lý trong bản final.

Không có finding bị bỏ qua, từ chối hoặc hoãn. Reviewer không xác lập Critical, Major hay material HOLD từ packet; điều đó không phải bảo đảm tuyệt đối không có lỗi.

## Những điểm giữ lại

- C05: Hạnh từng nói lớp bảng tính vô ích, nên sự hiểu nhầm của gia đình có căn cứ; khoản tiền của Lan vẫn được thừa nhận.
- C06/C08: phát hiện đúng một vấn đề không làm Hạnh hết thiếu kinh nghiệm; cô vẫn phân loại sai, chậm và cần người hướng dẫn.
- C07/C09/C11: Lan mất một lượt được quan sát cụ thể, Quỳnh làm tốt; cơ hội không được hoàn trả bằng một lần thăng chức bù.
- C03/C05/C07/C11: cha giữ mong muốn, quan hệ, quyền đồng ý và từ chối; kết không chọn người thắng.

Các đoạn này không đổi bytes so với draft. Sự có ích của chúng là INTERPRETATION trong review, chưa là hiệu quả khán giả đã đo.

## Hậu kiểm và thời lượng

[S4 bản cuối](final-integrity.md) ghi tự kiểm của tác giả trên toàn văn, trọng tâm là C02 và các phụ thuộc; không suy review draft bao phủ tự động final. Theo EDR3–4, một lỗi Minor đã sửa cục bộ và không thay kết cấu không đòi một vòng độc lập mới. Ngoại lệ một lượt bổ sung đã dùng xong.

[Metrics cuối](final-metrics.json): 5.729 đơn vị; 29,38 phút ở 195 đơn vị/phút; khoảng 27,28–31,83 phút ở 210–180. Giữ estimator đã khóa trước viết; chưa đo đọc/nghe. G5 chờ người dùng trên đúng hash final, không được suy từ quyền tiếp tục hoặc ngoại lệ review.
