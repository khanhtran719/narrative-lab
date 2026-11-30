# Addendum kiểm tra nguồn và phép tính — p011_comparative_2

## Phạm vi và dấu kiểm

Đây là addendum sau khi raw đã khóa; không sửa 48 nhận định văn bản hoặc 12 preference. Tôi đọc `comparative-source-packets/manifest.json` và đọc đủ bốn tệp neutral được manifest chỉ định: hai source summaries và hai assumptions JSON. SHA-256 của cả bốn tệp khớp manifest. SHA-256 raw JSON reviewer được ghi trong JSON addendum: `8db48567ebcfe24ba4252e8d0564598420222ee45962464901818d4b742be9bc`.

Tôi **không mở primary URL**. Vì vậy đây là kiểm tra dựa trên packet, không phải source audit độc lập; không xác nhận nội dung/trạng thái hiện tại của trang. Tôi không tìm hiểu thêm thị trường hay thực địa, phù hợp với việc hai thế giới đều được đánh dấu SIMULATION.

## K2/K7 hậu packet

| Script | Brief | K2 | K7 | Cơ sở ngắn |
|---|---|---:|---:|---|
| Q-0F5A | own | 2 | 3 | Packet giới hạn nguồn công khai vào workflow sửa chữa riêng của hãng và tách khỏi giá, supplier, shop độc lập; assumptions đánh dấu ca, tiền, deadline và kết quả là SIMULATION. Ranh giới fact/fiction rõ; K2 chưa lên 3 vì tôi không mở URL hoặc kiểm từng claim trực tiếp. |
| Q-0F5A | common | 2 | 3 | Các cơ chế kinh tế chính—cọc, đặt hàng, hoàn tiền, tiền sẵn có—được khai báo là giả định của ca; không được trình bày như số liệu thị trường. Disclaimer và packet phân biệt khoản lãi gộp giả định, nghĩa vụ cọc, khoản đòi nhà bán đang chờ và tiền mặt. |
| Q-DED0 | own | 2 | 3 | Source packet chỉ hỗ trợ premise hẹp về dịch vụ sửa, đổi máy có điều kiện và kênh linh kiện; giá, MOQ 4, mã K, mix khách và outcomes đều hư cấu. Assumptions công khai công thức và chi phí bị loại trừ. K7 rõ nhờ disclaimer, ledger và giới hạn kết luận. |
| Q-DED0 | common | 2 | 3 | Kết luận kinh tế là arithmetic của kịch bản, không có dữ liệu đo về nhu cầu, chi phí hoặc phản ứng nhân quả. Text/packet phân biệt tiền thu, vật tư đã dùng, tồn kho đã trả, công trực tiếp, biến động cash và overhead chưa tính. |

K2=2 phản ánh khả năng truy dấu và ranh giới được trình bày trong packet, đồng thời giữ rõ rằng chưa kiểm tra trực tiếp nguồn. K7=3 là đánh giá cách văn bản/packet gắn nhãn và phân biệt fact với fiction; không có nghĩa người đọc thực sự nhận ra hoặc học được các ranh giới đó. Bốn profile và locator chi tiết nằm trong JSON. Đây là các K2/K7 **post-packet riêng**; raw vẫn giữ K2=NE.

## Kiểm tra phép tính và diễn tiến

- Q-0F5A cash witness khớp: 2.500.000 + 800.000 − 1.100.000 − 50.000 − 250.000 − 800.000 − 1.000.000 = **100.000 VND**. Cọc nhận và hoàn đều 800.000; khoản khách chưa trả không thành doanh thu. Yêu cầu nhà bán hoàn 1.100.000 còn pending, không phải cash.
- Theo timeline packet, Thu làm thứ Sáu 08:00–11:30; nguồn linh kiện khác giao trưa thứ Bảy trong khi Lan cần máy trước 09:00. Có thêm tiền cũng không mua được deadline đó; packet không đặt Thu ở hai nơi cùng lúc hoặc làm sau khi đã rời tiệm.
- Q-DED0 công thức từng tuần W1–W6 khớp ledger. Riêng W2: 12 lượt hỏi, 12 lượt kiểm, 4 việc sửa, 8 lượt chỉ kiểm; tổng 11,2 giờ. 3.000.000 − 2.000.000 − 1.120.000 = **−120.000 VND** sau mức công giả định.
- W5–W6: 6.700.000 thu − 3.200.000 vật tư đã dùng = 3.500.000 trước công; 16,2 giờ × 100.000 = 1.620.000; residual **1.880.000 VND**. Cash tăng 1.480.000 cộng một kit K tồn theo historical cost 400.000 = 1.880.000. W5 mua 4 kit K, dùng 2; W6 dùng thêm 1, còn 1. Ba repair W5 (hai K, một loại khác) và bốn W6 (một K, ba loại khác) khớp assumptions.

Những phép kiểm này chỉ xác nhận consistency với giả định đã khai báo, không xác nhận tính thực tế của giả định, kỹ thuật sửa chữa, giá thị trường, khả năng bán hàng hoặc lợi nhuận cả tiệm.

## Ghi chú làm rõ sau raw lock

Coordinator lưu ý cụm phản chứng trong own-brief Q-0F5A G3 về việc không so sánh workflow và không xác lập mô hình chung của cửa hàng vượt quá brief occupational fiction một ca. Tôi đồng ý: đây là giới hạn khái quát hóa, không phải thiếu hụt so với own brief và không nên dùng để phạt genre-fit của brief đó.

Raw G3 đã khóa và không đổi. Tôi không chấm lại trong addendum này. Tuy vậy, cách dùng phản chứng ban đầu làm căn cứ chưa tách rõ “một ca không tổng quát hóa” khỏi anchor G3; vì thế ghi nhận **scope/anchor ambiguity** trong cơ sở raw G3 thay vì âm thầm sửa hoặc khẳng định basis ban đầu hoàn toàn phù hợp.

## Giới hạn và handoff

Không mở URL nguồn, không làm fieldwork, không xác minh nguồn trang hiện hành, kỹ thuật, wages/margins hay phản ứng khách thật. Không có human/listener validation hoặc causal proof. `critical_flags` để trống vì trong phạm vi packet và replay assumptions không phát hiện sai lệch trọng yếu; điều đó không phải chứng minh thế giới giả định đúng ngoài đời. Raw preferences giữ nguyên. Không có tổng điểm.
