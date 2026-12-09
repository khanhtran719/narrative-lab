# S04 — Nhu cầu, intent và tái phân tích chuỗi thời gian

**Không xác nhận một trong ba truyện đang trend.** Bổ sung này kiểm lại chuỗi chỉ số thật có sẵn và khóa gói truy vấn đúng intent để thu tiếp khi có quyền truy cập. Không tạo search volume từ views, search results hay số 0 của Trends.

## Điều đã kiểm thêm

GT-VN-01: cùng một lần xuất, Việt Nam / YouTube Search / tất cả danh mục / năm search terms, 262 tuần. Bỏ tuần bắt đầu 06/12/2026 có thể chưa đủ; còn 261 tuần. Không sửa CSV lịch sử. Kiểm khoảng 0–100 và khoảng cách đúng bảy ngày; mean kỳ mới và kỳ trước dùng cùng normalization. [Quy tắc khóa trước bảng mới](trend-reanalysis-rule.md), [freeze](trend-reanalysis-freeze.json), [CSV](trend-reanalysis.csv), [receipt](trend-reanalysis-receipt.json).

52 tuần mới: 07/12/2025–29/11/2026; kỳ so sánh: 08/12/2024–30/11/2025. Mean = tổng index/52. Chênh dưới đây tính bằng **điểm index**, không phần trăm nhu cầu.

| Search term | Tuần index=0 / 261 | Mean kỳ trước → kỳ mới | Chênh điểm |
|---|---:|---:|---:|
| bỏ phố về quê | 61 | 5,37 → 30,46 | +25,10 |
| dòng tiền | 0 | 37,21 → 32,54 | −4,67 |
| trả hàng | 1 | 40,27 → 47,10 | +6,83 |
| homestay | 1 | 20,27 → 23,92 | +3,65 |
| mở quán cà phê | 185 | 1,12 → 1,15 | +0,04 |

**VERIFIED** chỉ cho phép tính từ CSV khóa. **INTERPRETATION:** tín hiệu query không đồng nghĩa nhu cầu truyện. “Bỏ phố về quê” tăng mạnh theo cửa sổ này nhưng ghi nhận related-query cũ đã có intent nhạc; không có full related-query export để định lượng nhiễu. “Dòng tiền” giảm mean nhưng không chứng minh truyện Tâm giảm nhu cầu. “Trả hàng” có thể là thao tác hoàn tiền, “homestay” có thể là đặt phòng; câu chuyện hậu trường/lựa chọn đời sống không đương nhiên phục vụ các nhu cầu đó. Cụm mở quán có nhiều tuần 0; không chuyển thành kết luận không ai muốn xem.

Nguồn GT-S01 nói dữ liệu là sample chuẩn hóa, queries nhỏ có thể thành 0 hoặc phản ánh statistical noise; không phải thăm dò dư luận. [Google Trends FAQ](https://support.google.com/trends/answer/4365533?hl=en), các mục normalization, low volume, unusual spikes, polling. Không tính p-value hoặc chọn lại cửa sổ để giúp một script thắng.

## Khoảng thiếu về đúng intent

15 search queries lịch sử có nghề nghiệp, khởi nghiệp, quán cà phê, kênh kinh tế và video essay. Chúng phù hợp discovery rộng; không phải tập đo cầu trực tiếp cho hàng hoàn, lệch thu–chi nhà thầu hoặc quyền quyết định thời gian. [SEARCH-01–15](../datasets/public-search-observations.json). Matched pairs mới cũng chưa kiểm soát cùng intent; không thay chúng thành công cụ đo demand.

| Truyện | Gói term ứng viên, chưa chạy mới | Intent cần giữ | Nhiễu/counterevidence cần loại khi mã hóa kết quả |
|---|---|---|---|
| 001 — hàng hoàn | hàng hoàn đi đâu; xử lý hàng hoàn; bán hàng hoàn theo lô; chi phí hàng hoàn; chuyện hàng bị trả lại | Hậu trường kiểm/bán lại và đánh đổi công–thu hồi giá trị | Hướng dẫn bấm hoàn tiền, mã vận đơn, quảng cáo mua lô; nhu cầu thao tác không tương đương nghe truyện |
| 002 — đội thầu | nhà thầu thiếu dòng tiền; có lãi nhưng thiếu tiền; tiền công thợ đến hạn; chủ nhà thanh toán chậm; dòng tiền công trình nhỏ | Lệch thời điểm thu–chi, quyền thương lượng và lịch của người lao động | Dòng tiền chứng khoán, khóa học đầu tư, tố cáo tranh chấp thiếu bằng chứng; ngành gần nhưng lời hứa có thể khác |
| 003 — hai người bạn | về quê làm việc; từ chối thăng chức; thời gian chăm sóc gia đình; thu nhập và thời gian; lựa chọn nghề sau nhiều năm | Quyền tự quyết, cơ hội nghề nghiệp, chăm sóc và quan hệ | Bài hát, du lịch/đặt homestay, định cư, lời khuyên bỏ việc; không ép truyện thành kết luận “về quê tốt hơn” |

Term trên là **HYPOTHESIS/proposed retrieval**, không nguồn đã quan sát. Khi thu tiếp: Việt Nam, YouTube Search, cùng cửa sổ năm năm kết thúc ở tuần hoàn chỉnh chung; trong mỗi nhóm dùng cùng term neo “dòng tiền” để nhận biết khác thang nhưng không tự so các batch nếu không rescale hợp lệ. Lưu input, CSV related/top/rising nếu có, label term/topic và session snapshot. Mã hóa intent trước nhìn trend; sparse thì ghi không ước lượng. Kiểm intent trên chính kết quả, không lọc bỏ video views thấp.

## Dừng ở đâu và điều gì còn làm được

Web connector tiếp tục trả `route_not_found`; Google browser đã bị từ chối quyền origin ở lượt trước, không bypass. Direct publisher đọc được FAQ và survey nhưng không cung cấp query panel đúng intent mới. [Access record](access-and-capabilities.json). Chưa có dữ liệu mới để xác nhận nhu cầu; **S04 giữ PARTIAL**. Có thể hoàn tất research question bằng kết luận thiếu căn cứ cho trend, nhưng không được gọi phần thực chứng cầu là PASS.

Evergreen, relevance và discoverability vẫn là các câu hỏi khác nhau. Khuyến nghị hiện hành giữ các angle để concept-test theo kế hoạch đã có, không thêm từ khóa đang tăng vào title nếu lời hứa không thuộc truyện.
