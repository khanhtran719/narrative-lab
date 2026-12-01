# Giọng kể và chức năng kết

Đối tượng: actual finals trong [inventory](corpus-inventory.md). Nhận định là textual editorial analysis, không measured naturalness, comprehension hoặc retention. Không dùng số paragraph để suy chất lượng.

## Mở truyện và nhịp

001 L5–25 bắt đầu bằng deadline của khách và nhu cầu giữ máy; 002 L5–19 mở bằng so hai khoản tiền và thử offer. Cả hai đặt câu hỏi đúng brief hẹp. 003 V1 L5–17 dùng lỗi đã quay lại với người thợ mới; V2 L7–17 kể cùng tình huống nhưng có mốc tháng và nén học nghề. Revision này là cùng một mở truyện, không một ví dụ copy giữa hai tác phẩm.

004 L7–19 mở một lỗi duplicate không lộ trên màn hình; pilot L7–31 mở từ cơ thể người mặc, chưa từ tiền đầu tư; 005 L9–25 nhìn một chiếc áo chưa hoàn thành giữa nhiều công đoạn nhanh; 006 L9–21 mở một quyết định chủ cũ từ chối hàng; 007 L9–23 mở hạn giao cây và câu hỏi đầu ra còn thiếu. Chúng cùng dùng chênh lệch giữa năng lực nhìn thấy và điều chưa hiểu. **Chức năng này nên giữ**, chưa phải lý do cấm mở bằng lỗi/đồ vật. 006 hook có bất đồng giá trị; pilot có vulnerability thân thể; không thể gọi mọi hook là cùng một “tai nạn nghề”.

Từ 003 V2 tới 005/007, đoạn trên file ngắn đi. Đối thoại 005 đưa Hòa/Thu vào tranh luận, còn V2 thường nằm trong paragraph kể dài. Cấu trúc cùng ngôi hai và nhảy tháng không đồng nghĩa nhịp nghe bằng nhau. 005 C5/C7 có căng thẳng trực tiếp, C8 nén recovery; 006 C5 khóa thời gian một chuyến, C8 nén nhiều thử hợp đồng; 007 C4–5 kéo dài đợi giá, C8 lần lượt giao các lứa. Những khác biệt scene/summary cần giữ khi sửa, không rải đều biến cố để làm đẹp biểu đồ.

## Thống kê tái thực hiện

Chạy từ repo: `python3 audits/portfolio-04.1/text-analysis.py > /private/tmp/n04-text-replay.json`, rồi so bytes với [actual output](text-statistics.json). Helper chỉ dùng standard library; không embeddings hay similarity score. NFC/casefold khi dò sáu regex lưu trong output; không lemmatize/synonym. Paragraph unit = dòng không trống, không heading, không full-line italic. **Disclaimer 001 không italic nên còn trong counts**; dòng có nhiều câu vẫn một paragraph. Sentence-start/thoại là proxy dấu câu, không parser tiếng Việt. 003 V1 không có `##` nên last-chapter null, không gán toàn truyện là ending. Gold bỏ khỏi thống kê vì CSV overlap.

|Bản|Whitespace units theo selector|Paragraph units / trung vị|Dòng bắt đầu quote/dash|Units chương cuối nếu có `##`|
|---|---:|---:|---:|---:|
|001|3823|82 / 54|21|—|
|002|3605|72 / 51|10|—|
|003 V1|5119|59 / 92|3|—|
|003 V2|6664|76 / 85|0|848|
|004|6710|141 / 50|10|746|
|Pilot|6411|177 / 39|12|598|
|005|6327|206 / 31|14|759|
|006|6497|171 / 38|10|732|
|007|6440|208 / 30|8|649|

Sáu regex tổng hit theo từng bản (thứ tự: `bạn biết…nhưng`, `không phải…mà`, `lần đầu tiên`, `khi còn làm thuê`, `bây giờ bạn hiểu`, `bạn không còn`): 001 `0/0/0/0/0/0`;002 `0/0/0/0/0/0`;003 V1 `0/0/0/0/0/1`;V2 `1/0/0/0/0/2`;004 `0/0/1/0/0/1`;pilot `0/0/2/0/1/2`;005 `0/0/0/0/0/0`;006 `1/1/0/0/0/1`;007 `0/0/1/2/1/1`. Đây là kết quả tìm **đúng mẫu hẹp**, không có nghĩa các cấu trúc tương đương vắng mặt. Không đủ bằng chứng cho nhận định sáu câu khuôn exact xuất hiện dày ở tất cả tác phẩm.

## F97: semantic cadence quan trọng hơn exact phrase

- 005 L67–77 có thử lại rồi câu “Tờ dự kiến dài hơn phần đã chắc chắn”; L109 giải lại vốn mua máy; L351 nêu hai vế không nhận mọi giá/không lấp kín lịch. Chức năng là khóa nghĩa kinh tế; nếu mỗi cảnh đều được khóa ngay sẽ ít khoảng tự suy.
- 006 L131–141 phân biệt chỗ trống bán được và contribution; L265–281 tiền không mua ngay xe đúng chỗ rồi bản vẽ thiếu giờ; L339 giải vì sao cho xe về. Riêng L339 cần cho quyết định ngược kỳ vọng; cắt toàn bộ câu giải nghĩa sẽ làm mất ngành.
- 007 L229–247 (chờ giá và sản lượng), L307 (biết họ cây nhưng làm thuận tiện), L389–397 (giá hợp đồng và lựa chọn) nối cảnh sang reflection. L307 là character specificity tốt, không “AI slop” chỉ vì có lời bình.
- Pilot L229–247 kể đường may xong nhưng chưa có người mua, giữ giá vì công đã bỏ; L279 nói mentor chưa từng cảnh báo đúng chuyện này. Câu sau chống việc bịa mentor tiên tri, dù cũng lộ nhịp giải thích thận trọng.

Điểm lặp cần thử sửa là **cảnh→một câu khái quát→đối chiếu trước/giờ→tiến sang bài toán mới**, không số lần xuất hiện một đại từ. Phản chứng: đối thoại bỏ dở của Thu ở 001 L83–109; cảnh phân cúc pilot L93–97; Nhi kể chuyện không cần kết luận 005 L379. Không có đo audience để nói các câu ấy chắc làm nhàm.

## Ending matrix — chức năng, không một thứ tự chung

|Bản / locator|Thứ tự quan sát và quyết định cuối|Điều cần bảo vệ / nguy cơ|
|---|---|---|
|Gold CSV729–769, 00:26:37.389–00:28:11.709|So vốn/công/lương cũ, quyết trả công mẹ, tiếp tục hoạt động và bất định thuê.|Open future có quyết định đã làm. Không lấy claim cuối của nguồn làm chân lý về quyền chọn.|
|001 L135–165|Bàn giao chưa sửa, hoàn cọc→quan hệ Thu→cash ngắn hạn→ca mới gọi đúng hẹn.|Emotional resolution bằng hành vi; không annual recap, không đòi founder conclusion.|
|002 L131–147|Tồn parts→số thu/chi/vật tư/công/cash→giới hạn phép so→giữ offer.|Đã chọn, không pending. Số học dày phù hợp phép thử nhưng có nguy cơ research voice.|
|003 V1 L109–121|Owner draw/công→phòng trọ→khách cũ→Mai xử lý→Hạnh đi lò.|Payoff phân công là hành động tiếp tục, không ending trước một quyết định.|
|003 V2 L157–175|Giá thuê→cash→thu nhập thay thế→tổng hành trình→tài sản→counteroffer→xem phòng.|Đời sống và vốn cùng có nghĩa; nhiều lớp số/conditional kéo dài trước hình ảnh cuối.|
|004 L245–305|Hoàn tất tiếp quản/mất phí→recap→định giá công→đề xuất giữ tập huấn→lịch sống.|CNQ đã được trả ở C9 trước C10. Recap sau emotional climax có thể làm loãng điểm kết, chưa đo nghe.|
|Pilot L339–373|Vy đi→draw/cash/tài sản/quỹ→học dựng mẫu→khách thử→tin thuê/học chưa trả lời.|Lớp học là aspiration còn sống. Pending message tương tự một số bản khác nhưng không cùng business outcome.|
|005 L391–437|Đề nghị giữ chuyền→recap owner pay/old job/cash/assets→năng lực nhóm→counteroffer→máy để trống.|Không mở bằng tổng doanh thu. Quyết định thương lượng đã xảy ra, khách chưa chốt.|
|006 L331–365|**Cho xe về trước recap**→draw/vốn/quỹ/cash/debt/assets/old salary→xe thứ hai chưa ký→Bình về.|Callback là quyết định khó có chi phí; phủ nhận mọi ending thiếu quyết đoán là sai.|
|007 L401–439|Thuê tương lai→recap thu/vốn/draw/cash/assets/quỹ→Nhung lái xe→chỉ người mới→cây vẫn lớn.|Phần đất trả đã chốt L325–331, kết còn gia hạn mới. Biologic future có ý nghĩa riêng.|

F93 CONFIRMED ở bộ chức năng lặp, không exact sequence. F96 CONFIRMED ở tập trung số/khái niệm ở các đoạn cuối; **tác động tiêu cực khi nghe chưa được kiểm**. 005 C10 có 759 selector units,006 C9 732,007 C9 649; không gọi tất cả units này là tài chính. Money-marker lines chỉ tìm nơi cần đọc, chứa cả paragraph đời sống. Không dùng threshold mới để tự động trượt.

## Khả năng khác mà vẫn giữ investment reflection

Đây là lựa chọn biên tập có phản chứng sẵn, không catalog bắt buộc: quyết định đã làm nhưng hệ quả còn tiếp (006 L337–365); mục tiêu đạt làm mất một lợi ích (004 L245–277); hành động nghề cho thấy quyền/vị thế mới (003 V1 L119–121); đổi điều muốn học (pilot L351–359); thất bại được chấp nhận (pilot L251–263). Có thể đưa những số cần thiết trước quyết định tương ứng và giữ ít số kết đủ để cân nhắc, không giấu vốn/công hay kể giả hoàn vốn. Các ending khác chưa áp dụng toàn bản mới trong audit này.
