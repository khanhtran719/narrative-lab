# Owner cung cấp Studio — v1.0

Video đích: [gIJc 8 EReOm 0](https://youtu.be/gIJc8EReOm0). Không yêu cầu xuất bản mới hoặc cấp mật khẩu. Owner/channel operator tự xuất file từ tài khoản mình được phép truy cập; chỉ giao bản loại dữ liệu nhận dạng. Đây là checklist intake tái sử dụng [37](../../real-world-validation/37-youtube-analytics-feedback-loop.md), **không xác minh lại giao diện hay tài liệu nền tảng ngày 10/12/2026**. Khi export, ghi đúng tên report/định nghĩa hiện trên Studio; nếu UI không hỗ trợ trường/cohort thì ghi NOT_AVAILABLE, không tìm cách suy ra.

## Một gói tối thiểu có thể phân tích

1. Video ID, URL, ngày giờ phát hành kèm timezone, duration thực và phạm vi video (long-form/khác). Ghi version bản dựng/script nếu biết; nếu chưa biết thì UNKNOWN, không gắn video vào B002.
2. Chọn một observation window rõ start/end/timezone; ưu tiên snapshot 24 h/7 d/28 d từ upload nếu còn có thể xuất. Đây là lịch đề xuất, không tự dựng snapshot lịch sử đã bỏ lỡ. Ghi ngày export và report cumulative hay interval. Với video hiện tại, lấy cửa sổ thực có sẵn rồi giữ tên chính xác.
3. CSV/export hoặc ảnh report có đủ tiêu đề, đơn vị, filter và cửa sổ. Giữ bản gốc trong kho riêng, tạo SHA-256; gửi bản sanitized và ghi hash riêng nếu đã làm sạch. Không commit raw Studio vào repo trước kiểm quyền.
4. Ghi title/thumbnail từng version với thời điểm bắt đầu/kết thúc. Nếu không có lịch thay đổi, ghi UNKNOWN. Cung cấp thumbnail pointer/file chỉ khi có quyền; không tạo thumbnail mới. Không cộng snapshot cumulative chồng nhau.
5. Điền [analytics intake](../templates/analytics-intake-template.csv) theo một row/một metric/một scope/một cửa sổ; retention có một row/timestamp. Không đổi blank/suppressed thành 0.

## Trường cần lấy và giới hạn

| Metric | Đơn vị và mẫu số/phạm vi cần giữ | Nếu thiếu |
|---|---|---|
|Impressions|count do Studio tính, video/window/traffic scope|UNKNOWN, không suy từ views|
|Impression CTR|%, mẫu số impressions được tính; numerator views từ các impressions tương ứng nếu report cung cấp|Giữ CTR báo cáo, không lấy total views/impressions|
|Views|lượt xem, window/cohort và nguồn report|Không nhầm unique viewers|
|Watch time|hours, cùng window/scope|Không cộng cửa sổ chồng|
|AVD/APV|seconds hoặc minutes / %, đúng đơn vị export và cohort|Không suy APV từ AVD khác cohort|
|Audience retention|% theo timestamp giây; source report và cohort, bản plot/table gốc|Không suy số người duy nhất nếu report không có|
|First 30 s retention|% tại 30 giây nếu report cho; ghi chính xác timestamp|Không interpolate thành measured nếu không có điểm 30 s|
|Traffic sources|nhãn và counts/rates theo taxonomy export|Không chia retention theo source khi chỉ có retention tổng|
|Search terms|term, metric, scope, mẫu số và suppression nếu có|Không dùng như volume thị trường; bỏ truy vấn có nhận dạng|
|Relevant comments|số comment đọc/đủ điều kiện, thời gian/phương pháp chọn, paraphrase khử nhận dạng|Không userhandles/URLs cá nhân; tự chọn comment không đại diện audience|
|Packaging|title/thumbnail reference, version, time interval|UNKNOWN nếu không giữ lịch, không quy toàn kỳ cho một version|

Chọn comments theo toàn bộ comments có sẵn trong cửa sổ hoặc quy tắc mẫu định trước (ví dụ tối đa 20 theo thời gian), giữ cả phản hồi tiêu cực; nêu exclusion. Quote chỉ nếu có quyền phù hợp, mặc định paraphrase. Không xuất private accountID/email hoặc participant ID.

## Kiểm trước phân tích

Kiểm file đúng video, timestamp/timezone, metric units, source/filters, denominator và missingness; ghi `exported_at` khác observation window. Đối chiếu các totals chỉ khi cùng scope; không ép tổng traffic khớp nếu export có hidden/suppressed rows. Nêu denominator UNKNOWN nếu Studio không cho. Không có CTR/retention threshold chung; ít views hoặc exposure sớm không đủ chẩn đoán script. So sánh khác video chỉ khi tuổi upload/format/duration/scope phù hợp và phải giữ nhiễu.

Giữ ít nhất ba diễn giải cạnh tranh: promise, lời kể/production, distribution. Retention dip riêng lẻ không chứng minh nguyên nhân; direct media cần timestamp. Phân tích chỉ bắt đầu cho phần có data phù hợp; không đợi đủ mọi metric để mô tả phần đã có. Không tự chuyển sang sửa workflow/agents hoặc native platform test.
