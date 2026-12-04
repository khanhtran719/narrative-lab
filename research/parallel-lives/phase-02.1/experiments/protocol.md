# Protocol khóa trước viết — EXP-PL-LIT-001–004

Ngày04/12/2026. Tác giả/coordinator: `pl21-author`. Tất cả nhân vật, nơi làm, mốc, tình huống và tiền dưới đây là **SIMULATION**, quyết định tác giả cho micro-text; không đại diện ngành/giá thị trường. Người nghe mục tiêu: phổ thông tiếng Việt. Bốn complete pairs, 400–900 whitespace units/bản tính riêng thân prose; không phút đọc thực. Các ID trung tính chỉ phục vụ review, không che việc một tác giả viết cả hai.

Khóa file này cùng [facts](common-facts.md), [brief](review-brief.md), [mapping](coordinator-mapping.json) bằng protocol-freeze.json và commit **trước khi có sample**. Sau viết khóa tám original bằng freeze.json/commit. Không sửa original sau freeze. Revision nếu cần nằm đường dẫn mới, có old/new hashes, không thay vào cặp thí nghiệm hoặc tính lại winner.

## Thiết kế và điều có thể bác bỏ

|ID|Hypothesis / thao tác|Đối chứng và controls|Falsifier / giới hạn suy luận|
|---|---|---|---|
|EXP-PL-LIT-001|Selective observation, subtext và một lời tự biện hộ có thể cho cảm xúc mâu thuẫn cụ thể hơn.|A: reflective narration rõ/logic theo phương pháp hiện có; B: ngôi ba gần Thu, để một số suy luận mở. Cùng quyền biết chủ yếu ở Thu; facts C1–C8.|B không thêm insight có locator, khó hiểu hơn, hoặc cần đổi động cơ/outcome mới có vẻ sâu. Không yêu cầu B thắng. Bundle gồm phân bố detail, nhịp, độ giải thích; không isolate subtext.|
|EXP-PL-LIT-002|Hai trường chú ý có thể tạo thêm nghĩa cho cùng sự kiện mà vẫn rõ người đang nghĩ.|A: unified reflective narrator; B: hai tiêu điểm theo diễn tiến, không kể lại sự kiện như một lần thứ hai. Facts D1–D8 và lời thoại quyết định giữ cùng nghĩa.|Chỉ đổi tên/biệt ngữ; chuyển đầu gây lẫn; lợi ích chỉ do thêm fact/động cơ. Thay distance, vocabulary, nhịp cùng lúc là bundle.|
|EXP-PL-LIT-003|Selected scenes nối bằng summary có thể làm cảm được thay đổi quan hệ trong tám năm mà giữ causal clarity.|A: chronological reflective summary; B: chọn ba cảnh2016/2020/2024, nối2018/2022. Facts T1–T9; cùng outcomes.|Thiếu bridge nghề/quan hệ, phát sinh biến cố lớn, hoặc A rõ và giàu cảm xúc ngang/hơn. Phân bố thời lượng/scene density là treatment, không cô lập riêng memory. Không long-form validation.|
|EXP-PL-LIT-004|Hiệu chỉnh nhịp/hội thoại/đối chiếu có thể giữ kiến thức kinh tế trong một quan hệ thật hơn.|A: current clear reflective approach; B: literary-calibrated bundle. Facts E1–E10, cùng cash timing, hạn mức, order/outcomes.|Sai/mờ tiền, biết trước sai thời điểm, người có tiền bị đạo đức hóa, subtext chỉ là trang trí hoặc A tự nhiên hơn. Cả hai hợp đồng là mô hình hữu hạn, chưa research thị trường.|

## Controls và nhiễu chung

Cùng một tác giả biết hypothesis; không double-blind, không independent author replication. Tác giả viết A trước B ở001/003, B trước A ở002/004 để không luôn dành lần sửa tư duy thứ hai cho B; vẫn không triệt tiêu learning/order bias. Hai bản giữ cùng facts material, được khác vi hành động/chi tiết không đổi outcome, mật độ đối thoại và cách đặt thông tin; mọi khác biệt có khả năng đổi động cơ phải ghi ở control audit. Không chủ động gây lỗi vào A, không bỏ kỹ thuật đã có của phương pháp hiện tại.

Giữ độ dài cùng khoảng, mục tiêu chênh dưới20% nhưng không padding cho cân. Nếu vượt, ghi confound, không quy chênh quality cho technique riêng. Không điểm tổng, không kiểm định thống kê; n=1 pair mỗi premise. Bốn bối cảnh khác nhau cho kiểm phạm vi, không đủ phổ quát hóa.

## Evaluation đã chốt

Dùng toàn [review brief](review-brief.md):15 dimensions,10 mandatory questions, facts/agency/fairness và read-aloud ở cấp text. Reviewer chỉ nhận brief+facts của nhóm, S3/EDR và complete pairs trung tính+freeze, không protocol, mapping, nghiên cứu hoặc kết luận tác giả. Hai tasks, nhóm001/002 và003/004; mỗi task360s, tổng720/1800 Deep; register/start thành công trước process. Same brief, không cắt variant. Native delegation nếu có; nếu không có dùng fresh ephemeral CLI theo convention cũ, ghi model actual khi available. Không sửa runtime để review PASS.

Phân loại kết quả: SUPPORTED-IN-SAMPLE / MIXED / NOT-SUPPORTED / INCONCLUSIVE; kết luận luôn có locator và trade-off. Nếu reviewer nghiêng A, giữ kết quả. Independent judgment là evidence khác với author control audit, không là human acceptance hoặc fact về độc giả.

Sau review: tối đa một vòng sửa có mục tiêu cho lỗi đáng sửa, giữ originals. Chỉ mở **một optional probe** nếu bốn cặp chưa giải câu hỏi trọng yếu và có hypothesis mới khóa trước; không dùng probe để tìm winner. Nếu chỉ là câu mơ hồ cục bộ, sửa derivative và self-check rõ nhãn, không gọi probe. Dừng khi dossier đủ bàn giao; không pilot script hoặc Phase02.2.
