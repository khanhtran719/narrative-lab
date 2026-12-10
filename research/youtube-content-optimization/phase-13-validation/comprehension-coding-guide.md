# Coding guide — EXP-HUMAN-001 v1.1

Khóa trước collection. Chỉ dùng cho ba khoản tiền của câu chuyện 002, không phải rubric chất lượng hoặc toolkit. [Oracle SIMULATION](../rewrites/script-02/Dossier.md), bảng Tự đối chiếu; [ledger](../../../projects/YT-EXP-002/financial-simulation.md); A002 C7 L103–105 / B002 C7 L103–107. Không yêu cầu người nghe nhắc ledger 1222/1110/232 vốn không được đọc đầy đủ trong truyện.

## Target và bốn category

Đơn vị là **người × khoản × stage**. Primary dùng duy nhất R00. Cued C112/C120/C002 áp dụng cùng oracle nhưng báo riêng. Có thể nhận diện khoản không gọi đúng con số nếu mô tả duy nhất đủ rõ; mục tiêu là loại/kỳ, không thi đọc thuộc số. Nếu không xác định được khoản nào thì không đoán.

| Target | CORRECT | PARTIALLY_CORRECT | MATERIAL_MISUNDERSTANDING |
|---|---|---|---|
|112 triệu|Chênh thu–chi của dự án sau quyết toán/các khoản cuối, trước thuế và chưa tính riêng công quản lý của Tâm; không có sẵn để chi chiều thứ Sáu|Nhớ đúng chênh cuối công trình nhưng thiếu một/both giới hạn thuế/công; hoặc nêu đúng loại nhưng thiếu kỳ, không khẳng định sai vật chất|Gọi lãi ròng sau mọi chi phí, tiền có sẵn thứ Sáu, doanh thu toàn hợp đồng, hoặc gộp vốn vào lãi|
|120 triệu|Vốn riêng bỏ vào từ đầu, còn là vốn trong số dư cuối, không cộng làm chênh/lãi mới|Nói vốn ban đầu nhưng chưa phân biệt với phần chênh/số dư cuối; không khẳng định sai|Gọi lãi, doanh thu, tiền khách mới trả hoặc vốn chỉ xuất hiện vào cuối kỳ|
|2 triệu|Tiền còn khả dụng trong tài khoản chiều thứ Sáu sau trả thợ và Hương, trước khoản thu sau đó; không kết quả cuối công trình|Nhớ số dư thứ Sáu nhưng không nói sau hai khoản trả hoặc trước thu tiếp; hoặc đúng số dư tạm thời nhưng thiếu mốc|Gọi tổng lãi cuối công trình, tiền còn trước trả thợ/Hương, hoặc cộng với số dư cuối như cùng thời điểm|

**NOT_RECALLED**: R00 đã được hỏi/ghi trọn, người nói “không nhớ” hoặc có câu trả lời nhưng không đề cập/nhận diện được target đó. Đây không chứng minh họ không hiểu nếu được gợi. SKIPPED/NOT_ASKED/TECHNICAL_MISSING/WITHDRAWN hoặc mất raw không nhận category; để blank và báo missing. Với target xuất hiện không rõ và cần suy đoán, đánh UNRESOLVED, giữ câu thật và categoryblank; không ép PARTIAL.

Quy tắc ưu tiên: một khẳng định sai vật chất không được bù bằng câu đúng khác trong cùng R00; nếu người nghe tự sửa **trước lock**, dùng câu cuối đã giải thích rõ và lưu cả lỗi/tự sửa. Nếu chỉ mâu thuẫn chưa giải quyết, MATERIAL_MISUNDERSTANDING. **Không hạ category chỉ vì nhớ sai con số** nếu mô tả xác định rõ target và đáp ứng các tiêu chí loại/kỳ của target đó; ghi lỗi nhắc số riêng trong `numerical_note`. Không nhắc số và nhắc số gần đúng được xử lý như nhau về nội dung kinh tế. Chỉ dùng MATERIAL_MISUNDERSTANDING khi lời giải thích làm lẫn vốn/chênh/số dư hoặc quyền chi/thời điểm; nếu không xác định được target thì UNRESOLVED, không đoán từ số gần nhất. Không yêu cầu từ giống nguyên văn. Lời khen/chê không ảnh hưởng coding.

## Ví dụ huấn luyện coder — SIMULATION, không participant data

- “Khoản dư khi quyết toán là trước thuế, chưa kể công quản lý; đến khi các khoản cuối xong mới có” →112 CORRECT dù không nhắc số.
- “112 là lời cuối công trình” →112 PARTIALLY_CORRECT (giới hạn chưa nêu).
- “112 là tiền lời ròng anh có sẵn để trả thứ Sáu” →112 MATERIAL_MISUNDERSTANDING.
- “120 là vốn anh đem vào từ đầu, nằm trong số cuối chứ không phải lời mới” →120 CORRECT.
- “120 là vốn ban đầu” →120 PARTIALLY_CORRECT.
- “2 triệu còn sau trả thợ và cửa hàng chiều thứ Sáu, đợi tiền về sau” →2 CORRECT.
- “Chỉ còn 2 triệu lãi khi xong nhà” →2 MATERIAL_MISUNDERSTANDING.
- R00 kể lịch thợ nhưng không khoản tiền nào →cả 3 NOT_RECALLED; R00 không hỏi vì lỗi máy →cả 3 missing, không code.

## Coding lock và bất đồng

Hai ví dụ ranh giới bổ sung sau F01, đều là **SIMULATION huấn luyện**, không dữ liệu người nghe:

- “Phần chênh sau quyết toán, trước thuế và công quản lý; tới lúc thu trả xong mới có, thứ Sáu chưa dùng được. Tôi nhớ khoảng110triệu.” → target112 CORRECT nếu không có mâu thuẫn khác; `numerical_note` ghi “110 thay112”. Cùng lời giải thích bỏ con số cũng CORRECT.
- “120 vốn đem vào từ đầu chính là tiền lời mới của công trình” → target120 MATERIAL_MISUNDERSTANDING vì nhầm bản chất, không phải chỉ nhắc sai số. Nếu lời nói không đủ để biết đang nói vốn hay chênh, ghi UNRESOLVED thay vì ép một target.

UNRESOLVED chỉ áp dụng cho target chưa thể phân xử trong một R00 hợp lệ. Nó không là missing response hoặc NOT_RECALLED. Mẫu số theo từng target và đẳng thức đối soát tại [dictionary](templates/data-dictionary.md), mục Mẫu số; sensitivity không được thay unresolved bằng đáp án thuận lợi để vượt gate.

Coder 1/2 độc lập đọc bản R00 đã khử nhận dạng, không audioID/mapping, không C-cues hoặc đánh giá cảm xúc trước khi code primary. Mỗi coder điền 36 ô nếu 12 R00 đủ, evidence nguyên văn và raw rowlocator; missing vẫn có trạng thái. Giữ hai bản trước khi so. Đây là đề xuất cho người thực hiện Stage B/C, chưa có coder outcomes.

Hai coder đối chiếu bất đồng bằng oracle/câu thật; ghi originalcategories và bản adjudicated riêng. Nếu không hòa giải được, giữ UNRESOLVED và báo độ nhạy cho hai cách hợp lý; không cho coordinator chọn cách giúp B. Báo số ô đồng ý/số ô hai coder cùng mã hóa, số bất đồng theo target, không gọi validity từ agreement. Không dùng AI tạo câu trả lời hay tự đóng vai hai human coders. Nếu thiếu coder 2, báo limitation và giữ verdict INCONCLUSIVE cho intervention.

Primary bị gợi/lộ đáp án trước lock: giữ raw với deviation, không dùng như R00 sạch. Sau cues người sửa hiểu biết không được hồi tố. Raw/derived consistency phải đối chiếu bằng responseID và hash, không sửa raw cho khớp bảng.
