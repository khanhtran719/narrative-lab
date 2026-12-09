# 09 — Trend Compatibility phải tách thành tám câu hỏi

Không tìm được tổng điểm Trend Compatibility độc lập cho v2 trong hồ sơ gần nhất. Vì vậy “điểm trend thấp” chưa là một quan sát hợp lệ ở baseline này. Demand và cạnh tranh bị NE trong thang YouTube cũ không phải điểm 0. [Baseline](../baseline/01-baseline-assessment.md).

|Chiều|Định nghĩa vận hành|Bằng chứng cần có|Trạng thái ở ba script|
|---|---|---|---|
|Short-term trend|Mức quan tâm tăng trong một cửa sổ cụ thể, đúng intent|Chuỗi thời gian cùng query/topic/geo/surface và kiểm intent|UNKNOWN; chưa có tín hiệu sạch|
|Evergreen demand|Nhu cầu lặp lại qua nhiều kỳ|Cohort nội dung/search đúng intent, không chỉ tồn tại video cũ|SUPPORTED HYPOTHESIS về tính lặp của vấn đề, chưa đo cầu|
|Cultural relevance|Vấn đề có nghĩa trong bối cảnh của nhóm cụ thể|Nguồn ngành/đời sống và lời người xem, thời kỳ rõ|Các tình huống có tính khả tín trong thế giới hư cấu; độ phổ biến UNKNOWN|
|Personal relevance|Người xem nhận ra liên hệ với mình|Concept test/phỏng vấn không dẫn dắt|Giả thuyết A/B/C ở báo cáo04|
|Discussion potential|Có đánh đổi để tranh luận có căn cứ|Câu hỏi và phản hồi thực, không chỉ số comments|Có lựa chọn trong text; phản ứng UNKNOWN|
|Discoverability|Ngôn từ làm chủ đề dễ nhận ra trong Search/Browse/Suggested|Query/title intent và impressions theo nguồn|Metadata cho thấy cách gọi, chưa đo khám phá|
|Novelty|Góc nhìn có khác với mẫu so cụ thể|Content comparison có locator|Chưa suy độc đáo từ title hoặc điểm cũ|
|Audience–topic fit|Đúng người, đúng tình huống xem|Lựa chọn/hiểu/giá trị của nhóm mục tiêu|UNVERIFIED HYPOTHESIS|

## Kiểm Google Trends

SOURCE GT-VN-01: CSV 262 tuần từ 05/12/2021 đến 06/12/2026; thao tác trình duyệt chọn Việt Nam, YouTube Search, 5 năm, so năm cụm từ. Trung bình số học chỉ số chuẩn hóa: bỏ phố về quê 9,08; dòng tiền 34,81; trả hàng 37,46; homestay 22,24; mở quán cà phê 1,18. Các số là chỉ số tương đối trong truy vấn chung, không lượt tìm kiếm và không tỷ lệ người muốn xem truyện. Tuần cuối có thể chưa đủ. [CSV](../datasets/google-trends-five-terms-2026-12-09.csv).

OBSERVED PATTERN trong giao diện đã xem: related queries có ý định nghe nhạc/lời bài hát, du lịch và hướng dẫn thực dụng. Không có bản xuất related-query đầy đủ, nên quan sát này chỉ là cờ kiểm semantic contamination, không tỷ lệ nhiễu định lượng. Từ đó **không xếp hạng ba script bằng các mean trên**. Số 0 của cụm dài cũng không chứng minh không có nhu cầu. [Google Trends FAQ: sampling, normalization, low volume](https://support.google.com/trends/answer/4365533?hl=en).

Bộ dữ liệu ghi rõ input, số tuần, công thức mean=sum(index)/262 và giới hạn. Các nhóm nghỉ việc, vay vốn, mua nhà/nợ, cạnh tranh giá, mở rộng, tài sản so thu nhập vẫn là danh sách giả thuyết; không nói tất cả đang trend. Metadata truy vấn bổ sung thấy các góc về công việc phục vụ, quyền quyết định phiên bản và nhận diện rủi ro mô hình, nhưng đây là phát hiện trong mẫu chọn chủ đích.

## Phản biện và handoff

Evergreen không phải “thua viral”. Một truyện ít gắn sự kiện có thể phù hợp việc xem dài hạn; một query đang lên có thể thuộc nhu cầu hoàn toàn khác. Không gắn tin nóng vào 003 để che việc lời hứa về cái giá đời sống còn mơ hồ với người chưa biết nhân vật. Ưu tiên thử angle và promise trước đổi chủ đề; cần dữ liệu người xem mới kết luận demand.
