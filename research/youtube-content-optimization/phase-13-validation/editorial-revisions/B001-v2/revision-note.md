# B001-v2 — Kiện hàng có hai địa chỉ

Ngày 10/12/2026. **Biên tập hoàn tất; PENDING_OWNER_REVIEW.** [Toàn văn](script.md) · [Bản B001 gốc](../../../rewrites/script-01/B-targeted.md) · [Đối soát](verification.json).

Owner nói “Oke, triển khai tiếp di” sau đề nghị làm C003-v2 rồi B001-v2 và bàn giao bộ ba bản sửa. Baseline lượt này: `c49866044f0478658b6d90f483cf1d29d444d8d6`. Coordinator trực tiếp viết và tự kiểm theo S2/S4; không gọi reviewer mới. [AI review trước đó](../../market-listener-review/report.md#b001---kiện-hàng-có-hai-địa-chỉ) là ý kiến về bản gốc, không đánh giá v2 hoặc xác nhận thị hiếu.

| Snapshot | SHA-256 |
|---|---|
|B001 gốc|`af3c526474a74dbde650eeee37d09a5c3abfc1249cf5835323dcdc13e52c12c9`|
|B001-v2|`08c73f63428f46fef1bafcf178b4da8c7c1f3451146a7ffbf49ab94f8c303f53`|

## Trước / sau

Locator tính cả dòng trống từ dòng 1. Bản gốc 101 dòng, v2 95 dòng. Chỉ thay phần đầu C5; giữ nguyên tiêu đề, disclosure, C1–C4/C6–C7 và hai đoạn cuối C5 từng byte.

| Phạm vi | Bản gốc → v2 | Giữ lại và đánh đổi |
|---|---|---|
|Nhánh máy xay, HIGH|L61–69: năm đoạn → L61–65: ba đoạn.|Gọi rõ máy thuộc shop gia dụng khác theo mô hình trong brief. Giữ cối nứt cần cơ sở kỹ thuật kiểm, hai phương án 130 hoặc dự kiến 220 trừ 120, bán đúng tình trạng, cước cũ đã trả và rủi ro đầu ra của người mua linh kiện. Bỏ lời khái quát lặp về cách so thu/chi; các con số tập trung trong một đoạn thay vì hai.|
|Giới hạn môi trường, MEDIUM|L71–73: hai đoạn → L67: một đoạn.|Giữ hàng chưa có nơi nhận, lợi ích gom chuyến chỉ là khả năng kèm chỗ/thời gian chờ, tập kết không chứng minh tái chế, phải biết nơi nhận/cách xử lý. Bỏ liệt kê riêng từng loại hàng chờ; bớt độ rộng minh họa.|
|Trở lại đôi giày|L75–77 → L69–71, nguyên văn.|Giữ phần thu dự kiến sau chi thêm nhỉnh hơn lấy lô, hạn hai ngày, phương án giao lô nếu không có người chịu tình trạng/giá/cước. Không cắt điều kiện này để làm đoạn ngắn hơn.|

**VERIFIED — phép đếm:** khối sửa 364 → 237 đơn vị cách trắng; thân truyện 1.976 → 1.849, giảm 127 (6,43%). Bỏ heading, dòng trống và disclosure 33 đơn vị. Dùng giả định cũ 175 đơn vị/phút và nghỉ thêm 10–25%: khoảng 11,62–13,21 phút. Không có audio để đo; số chữ giảm chưa chứng minh theo chuyện tốt hơn.

## Tự đối soát và giới hạn

Đã đọc toàn văn gốc L1–101 và v2 L1–95; sau lượt đọc toàn bản v2, đọc lại L63 đã làm rõ lời chào mua và chi phí dự kiến. Oracle: [brief](../../../../../projects/YT-EXP-001/brief.md), [dossier](../../../rewrites/script-01/Dossier.md), [A001 L61–69](../../../rewrites/script-01/A-original.md#c5--giá-cao-hơn) cho số máy xay. **Case 001 không có ledger riêng**; dùng khoản mô phỏng trong A001, không tạo sổ hay dữ liệu thực giả. Đây là SELF_REVIEW, không điểm rubric mới hoặc G3/G5.

| Phạm vi | Locator v2 / oracle | Kết quả |
|---|---|---|
|Hai phương án máy xay|L63–65; A001 L63–69 và dossier “Máy xay của shop khác”|PASS-arithmetic: 220 − 120 = 100; 130 − 100 = 30. Đơn vị nghìn VND cho một máy tại thời điểm chọn. 220/120 là dự kiến; 100 chỉ còn thu sau phần chi thêm nếu bán được, không lợi nhuận toàn vòng. Lời chào mua 130 kèm tự nhận hàng, không bịa thêm phí vận chuyển nhánh đó.|
|Chi phí cũ và phần còn phải làm|L65,89–91; A001 L69,93–97|PASS trong tự đọc: cước máy quay về đã trả trước lựa chọn và không đổi theo nhánh, vẫn là chi phí cũ. Người mua linh kiện phải tách/kiểm/tìm đầu ra; khoản thu phí kho/vận chuyển không chứng minh họ có lãi. Không biết giá vốn/kết quả toàn vòng.|
|An toàn và mô tả hàng|L61–63; L31–41,75–83; brief|PASS trong phạm vi lời kể: Vinh không tự xác nhận máy an toàn từ vết nứt; nhánh bán lại phải thay, kiểm lại và mô tả đúng. Đôi giày có vệt được đăng riêng, khách chấp nhận đúng đôi trước khi xuất. Không đưa hướng dẫn sửa máy hoặc chứng nhận kỹ thuật thực.|
|Môi trường|L67; B001 gốc L71–73|Giữ giới hạn kết luận: chưa biết nơi nhận/cách xử lý thì chưa xác nhận tái chế; gom chuyến có đổi chỗ/thời gian chờ. Không suy tác động môi trường ròng hay tuyên bố mọi hàng hoàn đều tái chế. Đây là kiểm tính nhất quán với giới hạn cũ, không xác minh cơ sở xử lý có thực.|
|Trình tự, lựa chọn và quyền biết|L7–25,35–41,45–57,69–83,95; dossier|PASS trong tự đọc: COD chưa thu tiền khác đơn của Hạ đã thanh toán/hoàn; shop quyết định, Vinh thực hiện. Người hỏi đầu vẫn im lặng, một người khác mua trong điều kiện đã báo; shop mới rút đôi khỏi lô và xuất đúng mã. Hạ không biết những diễn biến ở kho.|
|Lời hứa và giới hạn claim|L1–11,87–95 nguyên byte; brief; disclosure L3|Giữ câu hỏi hai hộp và câu trả lời hai giao dịch mới; tiền bán lại không xóa chi cũ, kết chưa xác nhận giày vừa hay tỷ lệ giảm trả. Không thêm chính sách sàn, quyền pháp lý, nguồn hoặc kết quả khán giả. Không phát hiện lỗi Critical mới theo CF-01–08 trong phạm vi đã đọc/đối chiếu.|

Receipt ghi kiểm bảo toàn baseline và B002-v2, phạm vi diff, số học mô phỏng, đếm chữ và liên kết. Các kiểm cơ học không xác minh chất lượng văn học. Nhánh máy xay vẫn là một lần rời đôi giày; bản này giữ nó để giải thích lựa chọn thu thêm/chi thêm. Chưa biết người nghe thật có thấy nhịp ấy hợp lý hơn.

**INDEPENDENT_REVIEW_OF_V2: NOT_RUN. OWNER_ACCEPTANCE: PENDING_OWNER_REVIEW; G5 PENDING.** Audio/nhóm người nghe vẫn SKIPPED_BY_OWNER / NOT_RUN. Master research giữ tại `bab083d`; không thay baseline, raw review, B002-v2, agents/skills hoặc workflow.
