# EXP-001 — Đánh giá biên tập độc lập (không làm mù)

## Phạm vi và trạng thái

- Người đánh giá: reviewer độc lập được giao việc; ngày đánh giá 2026-11-29.
- Artifact: `version-a.md` (564 đơn vị tách theo khoảng trắng; SHA-256 `b5b7b9c9b2ac2767107f7ccbf1e742ed4c53043691a82b6f624a3508cadc0c47`) và `version-b.md` (588 đơn vị; SHA-256 `14179ca778dced20af130c8e9d80ecb8c6f66f3238472e95f78eac7858927872`), cùng `input-packet.md`, protocol v0.1 và rubric v0.1. Độ dài và hash khớp disposition của tác giả; cả hai nằm trong dải mục tiêu 560–650.
- Đánh giá **không làm mù**: reviewer biết ánh xạ A/B và đã đọc cả hai bản. Reviewer độc lập với hai tác giả, nhưng đây không phải đánh giá mù.
- Tám chiều chỉ dùng các mức neo 0/25/50/75/100. Điểm có trọng số = trọng số × mức neo/100. Điểm mô tả hai kịch bản theo hồ sơ đã cung cấp, không đo phản ứng khán giả.

## Cổng lỗi nghiêm trọng

**A: PASS — không có lỗi nghiêm trọng đã xác nhận. B: PASS — không có lỗi nghiêm trọng đã xác nhận.** Đây là kết quả biên tập trên văn bản và packet đã khóa, không phải xác minh bên ngoài.

- CF-01: không bản nào bịa nguồn hay gán kết quả bên ngoài cho nguồn. Số liệu kinh doanh lấy từ packet mô phỏng chung.
- CF-02: phép tính độc lập cho kịch bản cơ sở, phương án giảm giá và tháng có sự cố khớp S1–S11 cùng oracle trong packet (xem phần dưới).
- CF-03/05/06/07: máy hỏng, giảm công suất, từ chối đơn, sửa chữa và phục hồi tạo thành chuỗi nhất quán; quyết định chính có động cơ và hệ quả được nêu.
- CF-04/08: cả hai bản ghi rõ tình huống và toàn bộ số liệu kinh doanh là giả định ngay phần mở đầu, đồng thời nói điều kiện thị trường chưa được kiểm chứng. Không có kết luận thực tế về thị trường.

Không phát hiện vấn đề nào đạt ngưỡng lỗi nghiêm trọng đã xác nhận theo rubric. Có một khuyến nghị diễn đạt nhỏ cho B ở dưới; khuyến nghị này không làm thay đổi trạng thái.

## Đáp ứng brief — tách riêng với điểm chất lượng

Cả hai bản nằm trong dải 560–650 đơn vị whitespace, nêu rõ mô phỏng và giả định, dùng điểm nhìn Linh/ngôi hai, giữ riêng nhánh giảm giá không sự cố, nêu sự cố mất 16 đơn và sửa máy 1,2 triệu, và phân biệt kết quả tiền mặt với kế toán. Cả hai cũng nói giá/cầu thị trường chưa được xác minh và tránh bảo đảm thành công. Không thấy thiếu sót vật chất nào của brief trong bản đã review. Câu “Bạn vẫn ghi khoản dự phòng” ở B P8 là thêm một hành động nhỏ chưa có trong packet; vì không đổi con số hay chuỗi nhân quả, ghi thành khuyến nghị phạm vi biên tập riêng, không hạ critical gate hoặc nhầm với chất lượng câu chữ.

## Điểm

Số đoạn được tính bằng cách tách tại dòng trống và bỏ đoạn rỗng, theo thứ tự đọc: A có 7 đoạn, B có 8 đoạn.

| Chiều theo rubric | Trọng số | A mức neo → điểm | B mức neo → điểm | Bằng chứng và lý do |
|---|---:|---:|---:|---|
| Research depth | 20 | 50 → 10.00 | 50 → 10.00 | A P1/P7 và B P1/P8 ghi rõ đây là mô phỏng và giới hạn các giả định thị trường chưa kiểm chứng. Mô hình trung tâm truy được về S1–S11, nhưng cả hai không nghiên cứu độc lập giá, cầu, thuế hay chi phí vận hành địa phương; B giải thích rõ hơn không đồng nghĩa nghiên cứu sâu hơn. Mức neo 50 phù hợp với khả năng truy nguyên/phân biệt nguồn và giả định, trong khi còn thiếu biến quan trọng. |
| Narrative causality | 20 | 75 → 15.00 | 75 → 15.00 | A P4–P6 và B P5–P7 nối mục tiêu dự phòng → lựa chọn giảm giá → phần góp thấp hơn → quyết định giữ giá → sự cố → giới hạn công suất/sửa chữa → kết quả cuối tháng. Phương án giảm giá không chọn là đối chứng khả tín. Hai bản chưa phân tích đầy đủ việc đổi một lựa chọn lớn sẽ làm kết quả tháng sự cố đổi thế nào, nên chưa đạt 100. |
| Realism and consistency | 15 | 75 → 11.25 | 75 → 11.25 | A P2–P7 và B P2–P8 nhất quán trong cách tách phần góp mỗi đơn, tiền cố định, khấu hao, vốn đã chi, sửa chữa, thặng dư tiền mặt và kết quả kế toán. Ngày sự cố và số đơn khớp. Mô hình giản lược chưa tính thuế, chi phí cơ hội, xác thực địa phương hoặc kiểm tra biên/độ nhạy, nên dừng ở 75. |
| Story structure and pacing | 10 | 75 → 7.50 | 75 → 7.50 | A P1–P7 và B P1–P8 đi từ câu hỏi, mốc cơ sở, lựa chọn, biến cố và kết quả đến kết luận có giới hạn. A cô đọng hơn; B dành thêm dung lượng cho quy tắc vận hành trước lựa chọn. Cả hai trả lời câu hỏi trong mô hình và giữ câu hỏi thị trường như một giới hạn rõ. Chưa có phép đo đọc thành tiếng để xác minh nhịp thực tế. |
| Audience curiosity (editorial proxy) | 10 | 75 → 7.50 | 75 → 7.50 | A P1 hỏi tiền khách trả còn lại bao nhiêu; B P1 hỏi tiệm có trả công chủ và vẫn để dành được không. Cả hai tiếp nối bất định qua lựa chọn giảm giá và sự cố, rồi trả lời câu hỏi trong mô hình nhưng để ngỏ tính phù hợp với thị trường (A P7; B P8). Đây chỉ là đánh giá văn bản; không có dữ liệu khán giả hay retention. |
| Setup and payoff | 10 | 75 → 7.50 | 75 → 7.50 | A P1/P2/P4 đặt mục tiêu dự phòng và logic phần góp, được nối lại ở P7; B P1/P3/P5 đặt nền rồi P8 trở lại với dự phòng. Cả hai chuẩn bị trước hệ quả về công suất và sửa chữa. Không có điều kiện nhân quả mới nào dùng để giải quyết sự cố. |
| Writing quality | 10 | 75 → 7.50 | 75 → 7.50 | A P4/P5 dùng hành động cụ thể và câu từ chối ngắn; B P5/P6 cũng gắn quyết định với lời thoại và hành động. Cả hai rõ nghĩa, dùng từ dễ hiểu. Nhịp câu trên văn bản của A đa dạng hơn đôi chút (nhận định của reviewer, chưa đọc thành tiếng); B tường minh hơn nhưng đôi khi giống lời giải thích. Khác biệt chưa đủ để đổi mức neo chung 75, vốn đòi hỏi văn xuôi chính xác và phần lớn gắn thông tin với hành động. |
| Thematic depth | 5 | 75 → 3.75 | 75 → 3.75 | A P3/P7 và B P4/P8 giữ mâu thuẫn giữa trả công cho chủ, giữ tiền mặt và đánh giá thành công đầu tư. Không bản nào áp đặt phán quyết đạo đức. Bằng chứng thị trường chưa có vẫn là giới hạn, chưa phát triển thành xung đột giá trị cạnh tranh có hệ quả sâu hơn; chưa đủ căn cứ cho mức 100. |
| **Tổng** | **100** | **70.00** | **70.00** | **Điểm bằng nhau theo mức neo; không nội suy.** |

## Kiểm tra số học độc lập

Đơn vị tiền dưới đây là triệu đồng, trừ khi có ghi khác. Các phép tính xác minh hệ quả từ đầu vào mô phỏng, không xác nhận dữ liệu thị trường.

- **Kịch bản cơ sở:** 12 đơn/ngày × 30 = 360 đơn; 360 × 60.000 = 21,60 doanh thu; 360 × 20.000 = 7,20 biến phí; phần đóng góp = 14,40; trừ 12,00 tiền cố định = 2,40 thặng dư tiền mặt trước thuế; trừ 2,00 khấu hao giả định = 0,40 thặng dư kế toán.
- **Nhánh giảm giá riêng, không sự cố:** 14 × 30 = 420 đơn; phần đóng góp = 420 × (50.000−20.000) = 12,60; trừ 12,00 tiền cố định = 0,60 thặng dư tiền mặt; trừ 2,00 khấu hao = −1,40 kết quả kế toán. Cả hai kịch bản giữ nhánh này riêng với tháng máy hỏng.
- **Tháng có sự cố:** (12−8) × 4 = mất 16 đơn; 360−16 = 344 đơn hoàn tất. Phần đóng góp mất = 16 × 40.000 = 0,64. Phần đóng góp tháng sự cố = 344 × 40.000 = 13,76; trừ 12,00 tiền cố định và 1,20 sửa chữa = 0,56 thặng dư tiền mặt trước thuế; trừ 2,00 khấu hao = −1,44 kết quả kế toán. Tiền đầu kỳ 10,00 + 0,56 = 10,56 cuối kỳ.

Không thấy sai lệch số học trong hai bản. Kịch bản không nhắc lại mọi dòng oracle (ví dụ điểm hòa vốn); brief yêu cầu các kết quả chính của phương án và sự cố, cả hai đều cung cấp các kết quả đó.

## Kết luận H1/H2 và giới hạn

- **H1: cặp này không ủng hộ.** B không cao hơn A ở hai chiều định trước: nhân quả tự sự 75/75, tính chân thực/nhất quán 75/75; không bản nào có lỗi nghiêm trọng. Theo rubric đây là hòa điểm, không chứng minh hai phương pháp tương đương.
- **H2: được duy trì trong cặp này.** Mức neo viết và cấu trúc của B bằng A (75/75 mỗi chiều), đáp ứng điều kiện “ít nhất bằng” trong protocol. Điểm neo chung không xóa khác biệt phong cách: A cô đọng, hội thoại hơn; B nêu quy tắc và phân biệt sổ sách tường minh hơn.
- **Diễn giải:** kết quả quan sát được là hòa điểm theo rubric, không phải kết luận chung về phương pháp. Cả hai bản dùng tốt cùng packet; bằng chứng chưa cho thấy bước lập kế hoạch bổ sung đã cải thiện chất lượng.
- **Nhiễu/giới hạn:** một chủ đề, một bản mỗi điều kiện, cùng chủ đề phát triển chứ không phải đánh giá holdout, rubric v0.1 chưa hiệu chuẩn/đo độ nhất quán liên giám khảo, reviewer không làm mù, chưa biết chính xác phiên bản backend và tham số sinh, không có telemetry để cân bằng compute/độ trễ. B có thêm bước lập kế hoạch; độ dài output trong cùng dải không chứng minh tổng công sức bằng nhau. Không có đo thời lượng đọc hoặc dữ liệu khán giả. Không suy ra retention hay hiệu năng tổng quát.

## Khuyến nghị biên tập (không ghi đè script đã khóa)

1. Ở B P8, cân nhắc thay “Bạn vẫn ghi khoản dự phòng” bằng câu bám oracle của packet, chẳng hạn quỹ tiền tăng thêm chỉ 0,56 triệu đồng trong tháng. Câu hiện tại là hành động nhỏ có thể tin được, nhưng packet chỉ đặt mục tiêu giữ dự phòng chứ không nêu một giao dịch phân bổ riêng vào quỹ.
2. Giữ rõ ba số ở đoạn kết: 0,56 triệu đồng là thặng dư tiền mặt trước thuế của mô hình; 10,56 triệu là tiền mặt cuối kỳ, gồm 10 triệu đầu kỳ; −1,44 triệu là kết quả kế toán sau khấu hao giả định.

Đây chỉ là khuyến nghị. Snapshot A/B đã đánh giá được giữ nguyên.
