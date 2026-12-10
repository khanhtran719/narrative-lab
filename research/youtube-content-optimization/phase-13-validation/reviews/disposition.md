# F01–F02 — đối soát sau independent readiness review

Raw review ở `raw-final.json` được khóa trước sửa. Cả hai Major được chấp nhận; sửa trong Stage A trước bất kỳ collection nào. Protocol/coding/analysis/dictionary của EXP-HUMAN-001 lênv1.1; concept và allocation giữv1.0. Không sửa chín script, oracle kinh tế, n hoặc kết quả nghiên cứu để có winner.

## F01 — construct loại/kỳ

Thay quy tắc numeric slip tự động PARTIAL bằng đánh category theo nội dung kinh tế khi target xác định rõ; thêm `numerical_note` trong coding template và dictionary. Ví dụ khoảng110 thay112 nhưng đủ loại/kỳ/giới hạn và không lẫn target được xử lý giống bỏ hẳn con số. Nhầm vốn120 thành lời mới vẫn MATERIAL_MISUNDERSTANDING. Target không thể xác định vẫn UNRESOLVED, không suy từ số gần nhất.

Self-replay bằng đọc đối chiếu ba nơi: coding guide mục Quy tắc ưu tiên/ví dụ; dictionary `numerical_note`; analysis gate. Không còn câu bắt buộc hạ category chỉ vì nhắc sai số. **PASS trong phạm vi tính nhất quán quy tắc**; chưa phải coder agreement hoặc construct validity thực nghiệm.

## F02 — phân hoạch và denominator

Dictionary v1.1 có quy tắc ưu tiên missing → excluded → valid trên all allocated; withdrawal là một missing reason. Theo từng target: validR00 = coded + unresolved; tổng bốn category = coded. Tỷ lệ category dùngcoded, báo unresolved/valid và missing/excluded/allallocated riêng. Gate đủ6 nghĩa cả ba target đều6coded/0unresolved trong mỗi nhánh; không chỉ6R00 đã hỏi.

Self-replay **SIMULATION quy tắc, không participant rows**:

| Tình huống | Kết quả định trước |
|---|---|
|6 validR00, một target có3 CORRECT+1 PARTIAL+1 MATERIAL+0 NOT_RECALLED+1 UNRESOLVED|N_coded5; CORRECT3/5; unresolved1/6; gate đủ6 không đạt|
|R00 bỏ qua hoặc mất raw|Missing response; không NOT_RECALLED; số được hỏi/tổngallocated giữ riêng|
|R00 hợp lệ nhưng không nhắc target|NOT_RECALLED; thuộc coded, không unresolved|
|R00 được trả lời nhưng exposure/order không đủ hoặc UNKNOWN|Excluded first-pass, không xóa raw; không gộp vào valid|
|Rút phản hồi và có deviation|Withdrawal theo consent; chỉ một ô trong flow tổng, không double-count|
|Sensitivity có thể gán category thuận lợi cho target bất đồng|Chỉ trình bày độ nhạy; không được vượt gate hỗ trợ can thiệp/giữA khi điều kiện đủ mẫu chưa đạt|

Đối chiếu coding/dictionary/analysis/collection-lock template đã thống nhất. **PASS self-review tài liệu**; raw/derived consistency với participant thực chưa có để kiểm. Không có independent re-review sau sửa; giữ giới hạn đó trong acceptance.

## Các chỉnh sửa nhỏ cùng lượt

Chuẩn hóa khoảng trắng và cách viết trong prose coordinator; sửa locator H07 từ Q5/Q6 thành Q4/Q5 theo câu hỏi thực của concept. Không đổi nội dung card, baseline, n=12, allocation sequence hoặc hypotheses. Raw review/source commission không chỉnh sửa. Final design freeze khác review input freeze; cả hai giữ riêng để truy vết.
