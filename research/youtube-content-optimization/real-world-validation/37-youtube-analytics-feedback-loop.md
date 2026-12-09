# 37 — Vòng phản hồi sau xuất bản

**ĐỀ XUẤT / NOT_RUN.** Không có quyền Studio hoặc dữ liệu người xem trong study. Ngày đối chiếu tài liệu09/12/2026. Owner/channel operator là người xuất dữ liệu nếu sau này cho phép; coordinator phân tích bản xuất đã loại thông tin cá nhân.

## Lịch quan sát đề xuất

|Mốc|Việc làm|Điều chưa được kết luận|
|---|---|---|
|Trước phát hành|Khóa script/hash, giọng/bản dựng, title/thumbnail, ngày giờ/múi giờ, audience promise, primary question|Điểm text không dự báo lượt xem|
|24 giờ|Lưu exposure/nguồn traffic, lỗi phát hành, thay đổi packaging; giữ ô chưa xử lý là pending|Không gọi video thất bại vì mẫu sớm nhỏ|
|7 ngày|Đọc retention và nguồn traffic nếu có; liên kết timestamp bản phát với đoạn script|Dip không tự chứng minh câu văn là nguyên nhân|
|28 ngày|So cùng upload-age và nguồn traffic với video kênh tương đồng; lưu cả mẫu số/giới hạn|Không dùng views thô để bỏ chủ đề hoặc phê agent|
|90 ngày và các quý tiếp theo nếu owner chọn|Quan sát evergreen, truy vấn và người quay lại trên cửa sổ định nghĩa trước|Không so cumulative90 d với video7 d; không tự tạo automation|

YouTube nói dữ liệu retention thường cần1–2 ngày xử lý; Intro là tỷ lệ còn xem sau30giây. Các key moments được đánh dấu khi phát hiện và có điều kiện về độ dài/lượt xem; đó là điều kiện hiển thị công cụ, không ngưỡng đủ để suy luận thống kê. Spike có thể do xem lại vì thích hoặc khó hiểu. [YouTube Help, Intros/Spikes và note về key moments](https://support.google.com/youtube/answer/9314415?hl=en).

## Từ điển đo và phạm vi

|Trường|Đơn vị/cửa sổ/mẫu số|Quy tắc|
|---|---|---|
|Impressions|Số lần thumbnail được nền tảng tính; cùng video/cửa sổ/nguồn|Giữ actual Studio count, không suy từ views|
|Impression CTR|%; views phát sinh từ impressions được tính / impressions tương ứng|Không lấy tất cả views chia impressions|
|Traffic source|Browse, Suggested, Search, external, channel và mục có trong export|Giữ taxonomy/version, UNKNOWN nếu không có|
|Retention|% theo timestamp, đối tượng/cửa sổ/report được xuất|Ghi cả plot gốc và time map; không suy mẫu số người duy nhất nếu Studio không cung cấp|
|First30 sec|% còn xem sau30 s trong report|Không gọi đây là luật hook3 s|
|AVD|Thời lượng trung bình được Studio báo, giây/phút và cohort|Không trộn Shorts với long-form; kiểm định nghĩa tại lần xuất|
|APV|% trung bình đã xem được Studio báo, cùng video/cohort|Không suy từ AVD của cohort khác|
|Watch time|Giờ; cùng kỳ và nguồn|Không cộng các snapshot cumulative chồng nhau|
|Returning viewers|Định nghĩa/kỳ của audience report|Ghi rõ channel-level khi không có video-level; không quy về một script|
|Subscribers gained|Số tăng gán video/kỳ theo export|Nếu báo rate, ghi mẫu số views và1000 views; không thay bằng net channel subscribers|
|Comments/satisfaction proxies|Số comment đọc/đủ điều kiện, cách lấy mẫu, likes/shares/not interested nếu có|Tự chọn người comment; không đại diện toàn khán giả hoặc khảo sát satisfaction của nền tảng|

Theo CTR FAQ, không phải mọi lượt xem bắt nguồn từ impressions được tính; CTR thay đổi theo nơi xuất hiện và người được tiếp cận. Video mới/mẫu nhỏ có thể dao động rộng. Vì vậy giữ cả nguồn traffic và exposure, không lấy một target CTR chung hoặc đổi title liên tục rồi gọi chênh lệch là A/B causal. [YouTube Help, “How do I know…”, “Why doesn't…”, “What should I avoid…”](https://support.google.com/youtube/answer/7628154?hl=en).

## Phân tích và quyết định

1. Kiểm version/cửa sổ/múi giờ, cumulative hay interval, missing/suppressed và title/thumbnail change log. Không nhập ô trống thành0. Lưu file gốc, checksum và bảng phái sinh riêng.
2. Đọc các nguồn traffic riêng **khi report thực hỗ trợ**. Không giả định retention theo mọi nguồn có thể xuất. Nếu chỉ có source-level CTR và retention tổng, báo hai mức scope khác nhau, không join thành insight của cohort không tồn tại.
3. So cùng tuổi upload, độ dài, chủ đề, định dạng và kỳ; kênh nhỏ thiếu đối chứng thì giữ descriptive. Nhìn effect và mẫu số/uncertainty. Các exposure lặp không độc lập hoàn toàn; CI nhị thức giản lược chỉ dùng nếu công khai giả định, không biến thành bằng chứng causal.
4. Lập ba giả thuyết cạnh tranh ở điểm đáng chú ý: promise sai, diễn đạt khó hoặc phân phối đổi; thêm production nếu timestamp gắn giọng/dựng. Đối chiếu comment/recall có consent và text locus. Không suy cảm xúc hoặc nguyên nhân từ curve riêng lẻ.
5. Chọn tối đa một câu hỏi/can thiệp tiếp theo; giữ đối chứng và bản cũ. Có thể giữ nguyên khi tín hiệu chưa đủ. Native test nếu Studio của kênh thực có hỗ trợ phải kiểm eligibility, outcome và randomization tại lúc chạy; không mặc định công cụ hoặc target CTR.
6. Chỉ chuyển finding sang đề xuất sửa S1/S2/S3 khi có lỗi lặp, evidence gắn stage và thử sửa có regression check. Một video viral hoặc thất bại không chứng minh trách nhiệm của model/agent.

Ba hướng xử lý: **ít exposure**→chưa đủ kết luận về script; **click và kỳ vọng lệch**→kiểm promise/packaging; **hiểu nhầm cùng đoạn qua nhiều nguồn**→kiểm câu/giọng/nhịp và đối chứng. Đây là câu hỏi điều tra, không chẩn đoán tự động. CTR/AVD tốt vẫn có thể ít impressions vì tập khán giả và cạnh tranh khác. [Performance FAQ, Home/Suggested/Search](https://support.google.com/youtube/answer/141805?hl=en).

Chỉ báo cần owner quyết định: sửa sai factual ngay khi xác nhận; thử lại một đoạn khi comprehension lỗi lặp; giữ tác phẩm khi thay đổi đánh mất identity hoặc chưa có lợi ích đáng kể. Xem [mẫu review](post-publication-review-template.md). Không tự triển khai, gửi thư, đăng video hoặc lên lịch chạy.
