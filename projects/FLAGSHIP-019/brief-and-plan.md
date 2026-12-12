# FLAGSHIP-019 — brief và kế hoạch Stage A

Ngày 11/12/2026. Owner giao master task Stage A; [brief canonical](brief-v2.json). Tên tạm **Người thợ không muốn mở tiệm thứ hai**, chưa chọn kết cục. Audience là giả thuyết người Việt phổ thông quan tâm nghề, bản sắc và cách định nghĩa thành công; không có bằng chứng nhu cầu YouTube.

Owner yêu cầu câu chuyện kinh tế–đời sống giàu động cơ, nghề và quan hệ; chỉ research/concept/architecture. Default hệ thống: tiếng Việt, ngôi hai, primary journey. Tác giả đề xuất người chủ đã có tiệm, phạm vi tập trung khoảng22phút; chưa khóa nhân vật/địa phương/năm, không biến tên truyện thành kết luận chống mở rộng. Thời lượng sẽ được kiểm theo số biến cố/cảm xúc cần thiết, không theo018. Nếu kiến trúc cần25–35phút thì áp đủ ngưỡng8xuất xứ trướcG1.

Content promise ban đầu: theo một người có tay nghề đối diện lựa chọn phát triển có thể đổi loại công việc, quyền tự chủ và quan hệ đã làm nên tên tuổi. Chưa khẳng định khách luôn chọn thợ, quản lý kém vui hơn hoặc tiệm thứ hai có lời.

## S1 — câu hỏi và họ nguồn

|Câu hỏi|Họ nguồn ưu tiên|Đủ để quyết định gì; giới hạn|
|---|---|---|
|Q1 nghề/chất lượng/học nghề|Hãng hoặc chương trình nghề sửa xe máy; người thợ được phỏng vấn có tên|Tách việc lặp và chẩn đoán; không hướng dẫn sửa kỹ thuật.|
|Q2 tin cậy/khách chọn|Lời kể thợ/khách trong báo chí Việt Nam, quy trình dịch vụ|Đặt cạnh lựa chọn theo địa điểm/giá/thương hiệu; không suy mọi khách trung thành với cá nhân.|
|Q3 kinh tế/công|Tài liệu kinh tế dịch vụ/garage có định nghĩa; điều khoản operator|Tách phụ tùng, công, thời gian không billable, rework, fixed costs; giá quảng cáo không là margin.|
|Q4 thêm người/cơ sở/đối tác|Tài liệu quản trị cơ sở dịch vụ, operator, đào tạo kỹ thuật|Đối chiếu lợi ích và chi phí quản lý; không khẳng định phương án thắng trước mô hình.|
|Q5 bản sắc/động cơ|Nghiên cứu nghề nghiệp/chuyển vai hoặc cơ sở nghiên cứu uy tín|Cơ chế khái niệm, không tâm lý thực nghiệm riêng của thợ Việt.|
|Q6 bối cảnh;Q7 luật/kỹ thuật|Nguồn địa phương/chính thức chỉ khi claim làm đổi lựa chọn|Không nghiên cứu thị trường toàn quốc; bỏ claim pháp lý/kỹ thuật không cần thiết.|

Reuse chỉ khi source/locator/applicability phù hợp. Search snippets là lead, không nguồn đã đọc. Mỗi finding cần source/locator/ngày/phạm vi/phản chứng/giới hạn/hệ quả truyện. Tách SOURCE, INTERPRETATION, HYPOTHESIS, SIMULATION, VERIFIED với oracle. Không dump raw nguồn vào Git.

## Nguồn lực và điểm dừng

- Ceiling24lượt acquisition. Mỗi query search hoặc URL/page retrieval là1lượt dù gộp trong một tool call; retry/failure vẫn tính. Read/scroll trong cùng tài liệu không tính thành nguồn mới. Metadata công cụ và đọc hồ sơ nội bộ không là acquisition mới.
- Checkpoint sau8,16,24; sớm hơn khi có blocker hoặc đủ bằng chứng. Giữ lịch sử failures; không reset hoặc nới trần thiếu owner authorization.
- Standard:1200giây reservation delegated, tối đa300giây/task. Không có delegated task StageA; không suy token/cost/thời gian tiết kiệm.
- G1 cần Q1–Q5 đủ support đúng scope, không dùng1nguồn floor của CLI làm substantive coverage. Chưa đủ thì HOLD; không canonicalS2/G2.
- S2 sauG1: một hướng chọn, character journey, model nhỏ theo xung đột, kiến trúc có lý do thời lượng. So actual đoạn018 và tối đa1case phù hợp; không chấm lại tác phẩm cũ.
- StageA dừng trướcD1. Bất kỳ task viếtD1 được giao sau này phải **STOP_AFTER_D1_FREEZE_BEFORE_S3**, trước reviewer/YCIEL/D2/G3–G5. Không tạo packet hoặc script hashplaceholder ởStageA.

## Đối soát A0

NarrativeLab HEAD8221a6384ce17292faa6e991b44767236172bc82, worktree sạch trướcinit. FLAGSHIP-019 trống; không foundation taskRUNNING trongprojects.018đãaccepted, không mở lại. YCIEL HEAD10f800ba2802ff2815f20b1741c1253c8c4367af, worktree sạch, threadmetadataidle. Chỉ đọc trạng thái/contract YCIEL, không dispatch hoặc sửa repo.

Metadata main thread báo modelgpt-6-astra, effortultra; đây là thông tin app, không independently attested serving model. Giữ nguyên cấu hình. Dùng S1 narrative-industry-research và S2 narrative-journey-writing có sẵn. Tránh nạp rawlogs, toàn lịch sử hoặc toàn portfolio. Một số output đọc gộp bị cắt; chỉ tính các đoạn thực đọc, đọc lại đúng phần cần khi cần.
