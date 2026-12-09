# YT-EXP-001 — Revision 02 và hậu kiểm

Ủy quyền: người dùng yêu cầu sửa ba kịch bản theo master task rồi giao người chấm. Tác giả/hậu kiểm: coordinator trong chat hiện tại; không reviewer độc lập. Bản mới [final-script-v2.md](final-script-v2.md), bản trước [final-script.md](final-script.md) giữ nguyên. Hash khóa tại [manifest v2](../../docs/youtube-content-experiment-round-01-revision-02-verification.json).

## Thiết kế sửa

Giữ Economic Investigation/Object Journey, ngôi dẫn điều tra, kho/shop giả định và khoảng 10–15 phút như giả thuyết. Câu hỏi vẫn là hàng và chi phí đi đâu sau thao tác trả. C1 phân hai loại đơn; C2 lần theo hàng/tiền; C3 kiểm và đổi tình trạng bán; C4 có người hỏi nhưng chưa mua; C5 so số thu sau phần chi thêm và chọn chờ có hạn; C6 tìm người nhận đúng món, đặt cạnh gom lô/xử lý; C7 trả cả số phận và sổ chi phí.

Shop bán lẻ/bán lô là quyết định chưa xong khi đối chứng máy xay xuất hiện. Không giấu việc đã chọn mục mở hộp để kéo tò mò. Chờ hai ngày có phương án mua lô còn khả dụng; người hỏi đầu không được biến thành người mua ở kết. Các nhân vật vẫn có vai trò minh họa, không thêm tiểu sử để ép thành journey nghề.

## Dispositions

|Finding từ lượt tái review|Quyết định của tác giả|Phần sửa và hậu kiểm|
|---|---|---|
|R01-001-01 Major|ACCEPTED_CHANGED|C4–C6: tách được bán như thế nào khỏi có ai chịu mua; phép so máy xay quay về lựa chọn bán lẻ/bán lô của shop. Đọc lại C1–C7 để kiểm người mua/đôi giày/kết. Chưa xác nhận nhịp tốt hơn bằng người nghe.|
|R01-001-02 Minor|ACCEPTED_CHANGED_WITH_LIMIT|C2 ghi thỏa thuận phí của ca cụ thể; caveat chung gom một đoạn. C6 vẫn giữ đoạn phân biệt gom với tái chế và hạn chế kết luận môi trường vì đây là lời hứa master task. Không xóa giới hạn factual để đổi lấy giọng chắc chắn.|
|R01-001-03 Minor|ACCEPTED_CHANGED|Không còn chuỗi “đi đi qua”; đoạn kết được viết lại theo giao dịch và người nhận tiếp theo.|

Giữ điểm mạnh: hai hộp, quyền kiểm khác quyền bán, vệt đế và điều kiện mô tả đúng. Thêm [ba opening v2](openings-v2.md), đối chiếu [packaging v2](packaging-v2.md). Không tự chấm điểm lại.

## Nguồn và giả định

Tái sử dụng [research](research.md), nhất là R02/R03 về kiểm–tái bán/phí và R06 về vận chuyển; R05/R08 chỉ giới hạn khái niệm tái chế, không chuyển luật EU/Mỹ vào Việt Nam. Đây là tái dùng hồ sơ nguồn, không một lượt truy cập/xác minh nguồn mới.

SIMULATION mới: người hỏi bỏ vì tổng giá nhận; đề nghị mua lô mẫu lẻ; hai người hỏi thêm; giới hạn chờ hai ngày; đối chiếu lót và ảnh trước khi đặt. Đây là người/giao dịch dựng, không dữ liệu shop thật. Không thêm tỷ lệ hoàn hàng, giá đôi giày, phát thải, điều khoản nền tảng hoặc hướng dẫn khiếu nại. Không kết luận lợi nhuận toàn vòng của shop khi thiếu giá vốn và phí đầy đủ.

## Integrity trên v2

|Phạm vi|Oracle/phép đối chiếu|Kết quả và giới hạn|
|---|---|---|
|C1–C3 luồng hàng/tiền/quyền|Đọc chéo trạng thái COD chưa thu, Hạ đã trả tiền và được hoàn; Vinh kiểm, shop quyết; đối chiếu phạm vi R01–R03/R06 trong hồ sơ|PASS cho nhất quán mô phỏng; không xác nhận chính sách hiện hành.|
|C4–C6 cơ chế người mua|Chưa mua ở C4; có phương án lô trước quyết định chờ; thêm người hỏi trước khi có đơn; đơn đúng ảnh trước lệnh xuất|PASS cho nhân quả trong truyện. Không xác nhận thị trường có xác suất bán như vậy.|
|C5 phép so tiền|Đơn vị nghìn đồng/một máy: 220−120=100; 130−100=30. Cước đã chi không bị chuyển thành tiền thu thêm|PASS số học mô phỏng; chưa biết lãi toàn vòng và không giả lợi nhuận của người mua linh kiện.|
|C6 môi trường|Nội dung chỉ nói điểm gom chưa chứng minh tái chế và chưa đủ để so tác động môi trường|Không có claim tác động ròng cần giả số; tính hợp pháp thực tế của cơ sở không được kiểm/chứng nhận.|
|C7/packaging|Title hỏi điểm đến; cả hai hộp có kết cục; thu phí tách khỏi có lãi; giả định hư cấu đặt đầu bản|PASS về khớp văn bản. Không phải CTR/retention.|

Không thấy confirmed Critical mới trong phạm vi đọc và phép tính trên. Tái kiểm nguồn độc lập/practitioner/listening: NOT RUN. S3/G3/G4 cũ của 001 vẫn BLOCKED do genre; v2 không nhận gate mới bằng hậu kiểm này. Human scoring và G5 v2 PENDING.
