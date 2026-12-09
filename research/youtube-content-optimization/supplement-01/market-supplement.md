# S02 — Quy mô kênh và đối chiếu tương đồng bổ sung

**Kết quả:** đã quan sát subscriber display cho 66/67 kênh trong mẫu; còn một UNKNOWN là Đời Thừa. Bộ lọc tuổi/thời lượng xác định 11 cặp, nhưng chỉ hai cặp cùng nhóm chủ đề ở mức tiêu đề. Hoàn tất thu thập và phép tính bổ sung; suy luận hiệu suất vẫn PARTIAL, không có cohort đối chứng đủ để quy khác biệt views cho script.

## Quy mô và danh tính

**SOURCE/VERIFIED hẹp:** đọc public about page của cả 56 kênh thiếu subscriber ở baseline, đối chiếu cả `channelMetadataRenderer.externalId` và `aboutChannelViewModel.channelId` với ID đã lưu: 56/56 khớp. Có 55 display mới; thêm 11 display lịch sử ngày 09/12 thành 66/67. Phần mới thu ngày 10/12/2026 ICT; không hồi tố các số này thành subscriber ở ngày xuất bản video. [56 observations với JSON locator, URL, giờ và SHA](channel-observations-complete.json), [coverage toàn mẫu](channel-coverage.csv), [receipt phép tính](market-computation-receipt.json).

Theo ngưỡng mô tả có sẵn nhỏ <100 nghìn, vừa từ 100 nghìn đến dưới một triệu, lớn từ một triệu subscriber: **30 nhỏ, 19 vừa, 17 lớn, một UNKNOWN**. Số K/M là display làm tròn, không count chính xác. Quy mô không đồng nghĩa chất lượng hoặc xác suất được phân phối. Không tính views/subscriber vì không có denominator cùng snapshot cho tất cả.

Lượt đầu lấy 19 kênh theo quy tắc đã công khai; lượt mở rộng lấy **toàn bộ 37 kênh UNKNOWN còn chưa quan sát**, không chọn theo views. Giữ cả [lựa chọn ban đầu](channel-selection.json), [lượt mở rộng](channel-selection-extension.json) và 19 quan sát ban đầu. Đây là bổ sung coverage của mẫu tiện lợi, không mẫu ngẫu nhiên của YouTube.

| Kênh / source ID | Subscriber display / joined display | Ý nghĩa và giới hạn |
|---|---|---|
| Chuyện Lợi / channel-UCFl2fxV6u95-sx84tbsaN0Q | 7,49K; 29/07/2026 | Kênh nhỏ, join gần thời điểm nghiên cứu; không biết trước đó có chuyển hướng nội dung hay phân phối ngoài nền tảng |
| Anh Tài Làm Kinh Tế / channel-test | 1,19K; 22/10/2026 | Mẫu có kênh nhỏ và mới theo ngày join; không suy tăng trưởng từ một snapshot |
| The Untold Stories / channel-UCY0cSBmpllqw2jZFewqRMiQ | 290; 20/11/2026 | Có trường hợp quy mô rất nhỏ; không gọi views thấp là kịch bản kém |
| Đời Thừa / channel-UCLzAxxO7HLyBUlKrVhOK3-Q | UNKNOWN; 07/12/2026 | Xác minh ID và ngày join theo nguồn; không gán subscriber=0 |

## Đối chiếu hiệu suất

Quy tắc đã khóa trước bảng tỷ số mới: cùng channel ID, cùng ngày snapshot, tuổi ≥7 ngày, chênh tuổi ≤30 ngày, max/min tuổi ≤1,25, max/min duration ≤1,20. Chạy lại trên 209 hàng tái tạo đúng 11 cặp, không bỏ cặp sau xem views. Phân loại chủ đề bằng tiêu đề trước tính tỷ số; coordinator đã biết dataset cũ nên **không blind hoặc prospective trên dữ liệu chưa thấy**. [Selection](market-pair-selection-before-views.json), [topic classification](market-topic-classification-before-views.json), [đủ 11 kết quả](market-pair-results.csv).

VPD = lượt xem tích lũy / số ngày lịch tuổi tại snapshot 09/12/2026. Đơn vị là lượt/ngày lịch bình quân từ xuất bản, không tốc độ 24 giờ hiện tại. Tỷ số = VPD lớn hơn / VPD nhỏ hơn; chỉ mô tả cặp, không threshold thắng/thua toàn kênh.

| Cặp gần chủ đề | Views / tuổi / duration của A và B | VPD A / B | Tỷ số cao/thấp |
|---|---|---:|---:|
| SUPPAIR-01: phở / cà phê, Chuyện Lợi | A 354.365 / 32 ngày / 1.691 giây; B 123.393 / 27 ngày / 1.446 giây | 11.073,91 / 4.570,11 | 2,423 |
| SUPPAIR-11: Work Stories / Annoying Customers, TheOdd1sOut | A 98.547.267 / 3.905 ngày / 423 giây; B 118.738.839 / 3.893 ngày / 407 giây | 25.236,18 / 30.500,60 | 1,209 |

**INTERPRETATION:** cặp đầu chung kinh tế quán phục vụ đồ ăn/uống nhưng khác sản phẩm, nhu cầu và lời hứa; cặp sau chung chuyện công việc/khách hàng nhưng khác tình huống. Chưa xác minh cùng intent. Chín cặp còn lại khác ngành/vấn đề và bị loại khỏi nhóm gần chủ đề, vẫn giữ trong CSV. Không dùng cùng kênh hoặc cùng chữ “kinh tế” làm bằng chứng cùng topic.

**Counterevidence và phạm vi:** cặp hoạt hình đã hơn mười năm tuổi, tỷ số tích lũy che lịch phân phối; nhóm Chuyện Lợi rất mới. Thumbnail, nguồn traffic, exposure, audience mix, lịch đăng và độ hấp dẫn từng chủ đề chưa kiểm soát. Các cặp chung video không độc lập; không chạy kiểm định ý nghĩa hoặc suy nhân quả. Những case C1 cao/views thấp ở báo cáo 06/29 vẫn là phản chứng với lời hứa “điểm cao thì views cao”. Metadata bổ sung không thay đổi B001/B002/C003 hay nâng điểm text.

**Phần còn thiếu cụ thể:** một cohort cùng intent, cùng cửa sổ tuổi, đủ video trên mỗi kênh và theo dõi nhiều snapshot. Subscriber display cho Đời Thừa chỉ có thể bổ sung khi nguồn hiển thị hoặc owner cung cấp; không cần sửa giả thành zero. Việc thu thập đã dừng sau toàn bộ baseline UNKNOWN được thử, không cần tiếp tục chọn nguồn theo outcome.
