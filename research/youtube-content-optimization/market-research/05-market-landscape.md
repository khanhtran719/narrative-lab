# 05 — Bản đồ thị trường và độ phủ

Snapshot công khai ngày **09/12/2026**, Asia/Ho_Chi_Minh. Phương pháp: mẫu thuận tiện có chọn chủ đích, sàng metadata theo [protocol](../sources/benchmark-retrieval-protocol.md), tách đọc nội dung khỏi biết performance. Không là mẫu đại diện hoặc tổng điều tra thị trường.

|Tầng|Độ phủ thực|Ý nghĩa|
|---|---:|---|
|Truy vấn YouTube|15|275 observations, 268 video ID duy nhất trước sàng|
|Loại theo metadata|60|Short/live/tutorial/không liên quan; lý do ở exclusions|
|Benchmark metadata|209 video / 67 channel ID|208 retained từ search + video tham chiếu người dùng; identity đã sửa bằng watchpage khi có|
|Watch page có metadata cụ thể|55|Ngày đăng theo ICT, duration, views; không phải video đã xem|
|Quy mô kênh có public subscriber display|11|5 lớn ≥1 triệu, 4 vừa 100 nghìn–<1 triệu, 2 nhỏ <100 nghìn; ngưỡng quy ước nghiên cứu|
|Đọc sâu caption export|30|30 hồ sơ; hai lượt bổ sung hoàn tất phần trước đó PARTIAL; FULL chỉ phạm vi export|
|Timeline cần có|12|Receipt phải đối chiếu artifact; xem errata và content-25-timeline|
|Actual video/audio/thumbnail review|NOT_RUN|Không suy dựng, giọng, hình hoặc click từ transcript|

Nguồn: [videos](../datasets/benchmark-videos.csv), [channels](../datasets/benchmark-channels.csv), [search snapshots](../datasets/public-search-observations.json), [watch snapshots](../datasets/public-watch-observations.json), [provenance nội dung](../sources/content-provenance.json). Trường UNKNOWN là chưa quan sát, không phải 0. 56 kênh chưa biết subscriber; “kênh mới có video vượt trội” chưa xác minh bằng channel launch/cohort. Phủ con số tối thiểu không đồng nghĩa đã phủ mọi tầng lấy mẫu.

## Sáu nhóm và phạm vi chuyển giao

A economic storytelling: Chuyện Lợi/Modern MBA cung cấp cơ chế ngành, lựa chọn và hậu quả. B business success/failure: Company Man, câu chuyện kinh doanh của Medio; không đồng nhất thất bại doanh nghiệp trong câu chuyện với video underperform. C animated narrative: TheOdd1sOut là lead format và transcript hài công việc; hình hoạt hình chưa được kiểm trong lượt đọc. D video essay: Sâu Kén và Modern MBA; E human/social: VTV24, Vietcetera, DW; F tiếng Việt trực tiếp/gián tiếp: Chuyện Lợi, Chuyện Làng Chuyện Xóm, Nguyên Lê và Đời Thừa tham chiếu. Các nhóm giao nhau; không đếm thành sáu tập độc lập. Genre được mô tả ở case, không tự gán mọi video của một kênh.

**KinhTeQuanPho:** đã xác nhận [Kinh Tế của Quán Phở](https://www.youtube.com/watch?v=E98nMOJu9ww) là video của Chuyện Lợi, channel `UCFl2fxV6u95-sx84tbsaN0Q`; search có nhãn cộng tác Chuyện Thâm. Không đủ bằng chứng nói “KinhTeQuanPho” là tên một kênh riêng. Không đánh tráo danh tính.

Video [Đời Thừa tham chiếu](https://www.youtube.com/watch?v=gIJc8EReOm0) có title “Biến nhà mình thành homestay ở Đà Lạt, rồi sao nữa?”, đăng 08/12/2026 ICT, duration 21:55; snapshot HTML mới nhất 31 views. Quan sát trình duyệt trước đó 25 views được giữ là snapshot khác, không là mâu thuẫn cần chọn số đẹp hơn. Một ngày tuổi và số quan sát nhỏ không xác minh thành bại. Public likes/comments chưa có snapshot thống nhất trong dataset, giữ UNKNOWN.

## Giới hạn và lịch sử truy cập

Lượt researcher đầu không truy cập được web; báo cáo checkpoint cũ không phải kết quả hiện hành. Coordinator sau đó lấy HTML công khai qua curl được cấp quyền và transcript qua API trình duyệt hỗ trợ. Web connector vẫn trả404; một caption timeout được thay bằng nguồn24 trước đọc. Transcript/raw HTML chỉ ở thư mục tạm, không commit; dữ liệu xuất bản ở đây là metadata và diễn giải có locator. Lỗi caption, transcript thiếu câu kết và khác biệt genre hạn chế suy luận. Không có comments coding, survey hay Studio. Ngôn ngữ phụ đề của 30 nguồn là quan sát ở video, không cho phép phân loại nhân khẩu học cả kênh.

## Độ phủ danh tính sau final audit

[RT-01](../council/final-red-team/audit.md) thu hẹp cách đọc số 67: đây là 67 ID kênh quan sát từ search/watch, không phải 67 kênh đều được xác minh bằng watchpage. 55 watchpage thuộc 13 ID kênh; 54 ID còn lại không có watchpage trong snapshot này. Registry giữ nhãn nguồn lịch sử 11 WATCH_CANONICAL_ID / 56 PUBLIC_SEARCH_CHANNEL_ENDPOINT; hai ID trong nhóm search cũng xuất hiện trong watch snapshot. 11 subscriber displays là chỉ số khác, không dùng thay số kênh được xác minh danh tính. Raw CSV và snapshot giữ nguyên.
