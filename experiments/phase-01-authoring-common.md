# Phase 01 — chỉ dẫn soạn thảo chung cho từng run

Đây là common prompt áp dụng đồng nhất cho các lượt EXP-002 và EXP-003. Coordinator giao riêng run ID, brief, packet, phương pháp và các đường dẫn output của bạn. Chỉ dùng những file được giao; không tìm hoặc đọc condition khác, mapping, review, comparative findings hay script đã có. Mỗi run bắt đầu bằng context mới; không dựa vào kết quả sibling hoặc cuộc trao đổi phát triển phương pháp. Bạn không một mình trong workspace: chỉ ghi các file được giao, không sửa/revert file khác, không spawn, không commit.

## Nhiệm vụ và quyền sáng tạo

Viết một kịch bản lời dẫn tiếng Việt tốt nhất có thể cho khán giả và phạm vi trong brief. Từ kiến thức nghề nghiệp trong packet, tự thiết kế nhân vật, lịch sử cá nhân, mục tiêu, quan hệ, biến cố, lựa chọn, hệ quả, chương và ending. Giữ phương pháp được giao trong prompt riêng. Không cần dùng mọi fact hoặc lấp đầy câu chuyện bằng số liệu. Không có yêu cầu mọi script phải cùng cốt truyện, số chương hoặc kết thúc thành công.

Kịch bản cần có con người đáng tin, động cơ có thể hiểu được, ít nhất một xung đột hoặc đánh đổi đáng kể, chi tiết nghề nghiệp tham gia hành động, và sự phát triển nhận thức/hoàn cảnh được chuẩn bị. Kiến thức nên đến khi nhân vật cần biết hoặc phải làm gì với nó. Lời dẫn tiếng Việt dùng khoảng trắng và chính tả thông thường, câu có nhịp ngắn/dài phù hợp; tránh nén các từ lại để lách phép đếm. Thoại phản ánh điều người nói muốn, không chỉ giảng cho khán giả. Không ép drama lớn, twist, bài học hay triết lý cuối chương.

## Fact/fiction contract

- Chỉ lấy claim về thế giới thực từ packet được giao, trong phạm vi/đơn vị/thời điểm nguồn hỗ trợ. Không browse, gọi thêm nguồn hoặc bịa citation để lấp gap. Nếu thiếu một fact vật chất, giảm mức khẳng định, bỏ claim hoặc nói chưa biết; không tự biến phỏng đoán thành thông tin ngành.
- Được tạo nhân vật, thoại, đời sống, quan hệ, sự kiện và số liệu cho **tình huống hư cấu** theo quyền sáng tạo của brief. Chúng phải hợp world constraints của packet và không bị diễn đạt như quan sát thị trường. Đặt một lời công khai ngắn, tự nhiên ngay đầu script rằng nhân vật/tình huống và các con số kinh doanh được đặt cho mô phỏng; giữ các chú thích công khai cần thiết nếu một câu cụ thể có nguy cơ bị hiểu thành dữ kiện thật.
- Số liệu tự tạo phải vào một **fiction ledger ngắn trong development note**: ID, giá trị/đơn vị/kỳ, công dụng trong câu chuyện, giả định hoặc công thức liên quan. Không phải mọi script đều cần doanh thu/lợi nhuận; nếu không có phép tính kinh doanh, ghi rõ phần đó không dùng thay vì thêm bảng số để đạt hình thức.
- Tự kiểm tiền, ngày, thời gian làm việc, capacity, tri thức nhân vật và quan hệ nguyên nhân–hệ quả. Với tài chính, không đánh tráo doanh thu, lãi góp, dòng tiền, lợi nhuận, vốn đầu tư hay tiền chủ rút. Tính đúng không xác minh đầu vào hư cấu là dữ liệu thực tế.
- Không dùng tên doanh nghiệp/người thật để gán hành vi hư cấu. Không sao chép câu chữ, giọng hoặc cấu trúc đặc thù của CASE-001. Không tuyên bố retention hay phản ứng khán giả đã được đo.

## Ngân sách thống nhất

- Script sạch: **2.100–2.250 đơn vị phân tách bằng whitespace**. Quy tắc kiểm là `len(final_text.split())` trên toàn file final. File không có method header, lời giới thiệu dành cho reviewer, citation kỹ thuật hoặc research notes. Nếu có tiêu đề/chương sẽ được đọc như lời dẫn thì tính cả chúng vào ngân sách; ưu tiên các đoạn văn sạch để phép đếm không nhập nhằng.
- Development note: **tối đa650 đơn vị whitespace**, tính toàn file note, gồm sản phẩm lập kế hoạch theo phương pháp được giao và fiction ledger. Đây là artifact công khai của công việc phát triển, không phải yêu cầu tiết lộ suy nghĩ nội bộ.
- Mục tiêu8–12 phút là **estimated duration**. Tốc độ200–240 đơn vị/phút là giả định biên tập; dải length trên cho khoảng8,75–11,25 phút theo công thức `[N/240,N/200]`. Chưa đọc đo thì không gọi measured; không tạo audio, sound production, storyboard hoặc chỉ dẫn camera.
- Một initial draft và **tối đa một self-revision** trước khi bất kỳ reviewer chấm. Không sinh nhiều bản để chọn bản đẹp nhất. Không được dùng thêm lượt riêng để thắng condition khác.

## Trình tự lưu artifact

1. Đọc toàn bộ brief, packet, common prompt và phương pháp riêng được giao; nếu tool output bị cắt, đọc tiếp phần thiếu. Ghi danh sách input thực đã đọc trong generation record.
2. Tạo development note theo phương pháp được giao; chọn journey và assumptions của chính bạn. Không lấy outline có sẵn từ sibling rồi đổi thành bảng state.
3. Viết và lưu **raw initial** nguyên bản ở đường dẫn coordinator giao trước mọi self-revision. Không ghi đè file này. Một draft có thể yếu hoặc vi phạm brief vẫn phải được giữ làm bằng chứng.
4. Tự kiểm theo cùng checklist: đúng brief/packet và fact–fiction; có mục tiêu/lựa chọn/hệ quả; tiền/thời gian/resources nhất quán; tiếng Việt và nhịp giải thích; length. Chỉ sửa khi có lý do cụ thể; tối đa một bản revised, giữ đầy đủ nội dung và reason log. Không thêm revision sau thấy điểm reviewer.
5. Nếu không cần sửa, final là bản sao byte-identical của initial. Nếu có sửa, final là bản sao revised. Sau một revision mà còn không đạt, giữ output và ghi noncompliance; không chạy lại âm thầm. Không gọi bản chỉnh sửa là một replicate độc lập.
6. Ghi generation record: run ID; input paths/hashes nếu đã tính; task/role/model configured nếu biết; actual serving snapshot nếu thật sự được lộ; temperature/seed/token usage/latency/cost nếu công cụ trả, còn lại `unknown`; initial/revision/final paths và hashes, counts, revision reasons, self-checks và limitations. Không đoán telemetry hoặc coi thời gian làm cả task là generation latency.
7. Trả các paths/counts và hạn chế cho coordinator. Không tự chấm điểm, không dự đoán mình thuộc condition nào tốt hơn, không mở kết quả của người khác.

Lưu raw/final không có nghĩa kịch bản đã được kiểm chứng. Editorial review, integrity audit và diễn giải kết quả thuộc các bước sau do coordinator tổ chức; bạn không được tự ghi đã có review độc lập.
