# CASE-001 — Claim ledger và số học nội bộ

**Nguyên tắc:** “Được transcript nói” không đồng nghĩa “được xác minh”. Số học dưới đây chỉ kiểm tra phép cộng/trừ/nhân từ các đầu vào được kể. Tình trạng pháp lý, giá, lượng bán và sự kiện bên ngoài vẫn cần nguồn độc lập đúng thời điểm và địa bàn.

## Các phép tính có thể kiểm tra từ văn bản

| ID | Claim theo transcript | Vị trí | Kiểm tra nội bộ | Trạng thái |
|---|---|---|---|---|
| C01 | Mẹ có 90 triệu, nhân vật có 175 triệu, tổng 265 triệu. | 00:03:57.412–00:04:17.094; Index 109–116 | 90 + 175 = 265. | VERIFIED-ARITHMETIC; đầu vào chưa xác minh |
| C02 | Sang nhượng 115 triệu gồm việc xử lý nợ xương 14 triệu; thuê mới cần 90 triệu; sau ký còn 60 triệu. | 00:04:44.014–00:06:01.814; 131–168 | Nếu 115 là tổng thanh toán gồm 14 trả chủ sạp: 265 − 115 − 90 = 60. Cách trình bày “trừ vào tiền sang nhượng” hỗ trợ cách hiểu này, nhưng thiếu bảng giao dịch/chi phí sau đó. | VERIFIED-ARITHMETIC có điều kiện |
| C03 | Giá vốn một bát tái 27.000đ từ bánh 2.300 + bò 15.000 + xương 4.000 + gia vị 1.000 + rau 1.500 + gas/điện 3.000. | 00:12:32.859–00:13:00.179; 350–359 | Tổng các hạng mục = 26.800đ, làm tròn gần 27.000đ. Giá bán 40.000 − 27.000 = 13.000đ, khớp phần còn trước các chi phí khác. | VERIFIED-ARITHMETIC; giả định đơn vị/định lượng chưa kiểm |
| C04 | Hòa vốn cần hơn 100 bát/ngày. | 00:12:52.499–00:13:15.779; 358–367 | Nếu lãi góp là 13.000đ/bát và chi phí ngày cố định khoảng 1,2 triệu + 1.600đ thuế/bát thì (1.200.000)/(13.000−1.600) ≈ 105,3 bát. Kết quả hợp lý về số học nếu không có chi phí khác/khác biệt mix món. | VERIFIED-ARITHMETIC có điều kiện |
| C05 | 30 ngày đầu: doanh thu 78m; nguyên liệu/thải bỏ 55m; lương/điện/nước/thuế 22m; tiền nhà đưa kết quả lỗ 17m. | 00:14:42.621–00:15:14.621; 409–421 | 78 − 55 − 22 − 18 = −17 triệu, với tiền nhà 18m/tháng như ở Index 146. “Tiền nhà đã trả trước” giải thích tiền mặt và chi phí kỳ khác nhau nhưng phần tính lỗ vẫn đưa khoản thuê vào. | VERIFIED-ARITHMETIC |
| C06 | Tháng 12: doanh thu 212m; nguyên liệu/gas 133m; thuê 18m; lương/bảo hiểm 14m; điện nước 6m; thuế 8,3m; lặt vặt 3m; còn khoảng 30m. | 00:17:47.462–00:18:24.063; 490–504 | Tổng chi được liệt kê = 182,3m; 212 − 182,3 = 29,7m, làm tròn 30m. | VERIFIED-ARITHMETIC |
| C07 | Tháng 4 năm sau doanh thu 170m, nguyên liệu/gas 116m, còn 8m sau các khoản khác. | 00:23:02.906–00:23:26.786; 632–640 | Còn 54m trước thuê, lương, điện/nước, thuế và chi phí khác; transcript không liệt kê đủ trị giá các khoản để tái lập 8m. | Chưa tái lập đầy đủ |
| C08 | 13 tháng quán mang về 105m, so với lương cơ hội 143m; vốn “thật sự nằm lại” khoảng 235m. | 00:26:42.229–00:27:22.269; 731–746 | 11m × 13 = 143m đúng theo mức lương khởi điểm. Nhưng 11m là lương được nêu ở đầu câu chuyện và không có lịch tăng/định nghĩa gross-net; khoản 105m và 235m không có bảng tháng/cash-flow để tính lại. | Phép nhân đúng; cơ sở so sánh/đầu vào chưa xác minh |
| C09 | 265m ban đầu, sau 13 tháng “đã lấy về 105”, vẫn chưa hoàn vốn. | 00:26:42.229–00:28:11.709; 731–769 | Nếu 105m là tổng tiền kinh doanh trả lại vốn, còn 265m là vốn ban đầu, thì chưa thu hồi đủ. Nhưng transcript đồng thời so với 235m vốn “thật sự nằm lại” và nêu 36m tiền cọc có thể lấy lại; các khái niệm này cần hòa giải. | Hướng kết luận hợp lý nhưng định nghĩa vốn chưa đủ |
| C10 | Giá tăng từ 40k lên 45k; lượng bán giảm 140 xuống 115/ngày tuần đầu. | 00:22:13.865–00:22:49.786; Index 609–624 | Doanh thu tổng không thể tính chỉ từ lượng vì có mix giá 45k/55k, app/tại quán, và khoảng thời gian so sánh không nêu mùa/ngày trong tuần. Không suy ra độ co giãn hoặc tác động nhân quả. | SOURCE; không có causal verification |

## Mệnh đề cần fact-check ngoài transcript

Các mệnh đề này ưu tiên kiểm tra bằng văn bản gốc còn hiệu lực ở đúng ngày sự kiện; danh sách không khẳng định chúng sai.

| Claim | Vị trí | Tình trạng trong hồ sơ | Nguồn/việc cần làm |
|---|---|---|---|
| Từ 1-7-2025 Hà Nội chuyển đăng ký hộ kinh doanh về cấp phường sau thay đổi đơn vị hành chính; hồ sơ và thời hạn cấp giấy nêu trong chuyện. | 00:07:59.815–00:08:28.777; Index 223–235 | Chỉ xác minh metadata văn bản trên Cổng văn bản Chính phủ: Nghị định 168/2025/NĐ-CP, ngày ban hành 30-6-2025, ngày hiệu lực 1-7-2025. Chưa đối chiếu điều khoản/hướng dẫn Hà Nội; metadata văn bản không xác nhận mệnh đề thủ tục trong transcript. | [Nghị định 168/2025/NĐ-CP, Cổng văn bản Chính phủ](https://vanban.chinhphu.vn/?classid=1&docid=214334&pageid=27160&typegroupid=4). |
| Mốc doanh thu 1 tỷ, hóa đơn khởi tạo từ máy tính tiền, mức VAT/PIT và kỳ khai thuế 2025–2026. | 00:08:35.537–00:09:16.457; 240–256; 00:19:38.903–00:21:32.705; 538–589 | Chưa xác minh chi tiết; chính sách thay đổi theo giai đoạn và loại hộ. | Đối chiếu Nghị định 70/2025/NĐ-CP, luật/nghị quyết sửa đổi và văn bản hợp nhất 25/2026/VBHN-NĐ-BTC trên cổng chính thức; phân biệt tỷ lệ thuế, ngưỡng doanh thu, phương pháp tính và ngày hiệu lực. [VBHN 25/2026/VBHN-NĐ-BTC](https://vanban.chinhphu.vn/?classid=0&docid=219194&pageid=27160). |
| Thuế khoán và lệ phí môn bài kết thúc 1-1-2026; ngưỡng không nộp thuế ban đầu 500m rồi tăng 1 tỷ có hiệu lực hồi tố. | 00:19:38.903–00:20:25.945; 538–559 | Chưa xác minh điều kiện, ngày áp dụng, hoặc phạm vi chủ thể từ văn bản gốc. | Cần tra nghị quyết/luật chính thức có hiệu lực theo từng mệnh đề và văn bản hướng dẫn; không dùng lời tóm tắt báo chí làm căn cứ duy nhất. |
| Nghĩa vụ BHXH bắt buộc và tỷ lệ 21,5% cho hợp đồng từ 1 tháng; PCCC dưới 100m²; giấy ATTP, phí thẩm định và nhiệt độ tủ mát. | 00:09:24.897–00:11:53.738; 262–330 | Chưa xác minh. Có thể phụ thuộc loại hình, người lao động, thời điểm, quy mô và quy định ngành. | Đối chiếu luật/nghị định/thông tư gốc tại ngày mở quán 2025, hồ sơ địa phương và quy định liên quan; cần luật sư/kế toán nếu dùng để tái hiện chính xác. |
| Báo cáo ngành: hơn 50.000 cửa hàng đóng cửa, cả nước còn khoảng 299.900 cửa hàng; báo cáo năm 2025 tăng 2%. | 00:15:31.021–00:15:50.541; 430–436; 00:24:30.707–00:24:48.067; 673–678 | Transcript không nêu tên báo cáo/định nghĩa đơn vị đo. | Truy nguồn báo cáo gốc; xác định cửa hàng hay cơ sở, phạm vi “F&B”, thời kỳ, mẫu và cách đo. |
| Giá xương/thịt/gas/bánh phở và chi phí một quán ở Hà Nội giai đoạn 2025–2026. | Ví dụ 00:11:58.058–00:12:37.619; 334–350; 00:21:29.745–00:22:15.905; 590–608 | Chưa xác minh; giá nhà cung cấp cụ thể có thể khác trung bình địa phương. | Hóa đơn/bảng giá nhà cung cấp cùng ngày, quy cách, địa điểm; không thay bằng giá bán lẻ chung nếu claim là giá mua của quán. |
| Tết Bính Ngọ ngày 17-2-2026, các mốc lịch mở quán một năm. | 00:18:24.063–00:19:41.943; 506–537; 00:26:09.388–00:26:30.467; 718–724 | Lịch có thể tra độc lập; câu chuyện vẫn là mô phỏng. | Đối chiếu lịch âm/dương chính thức; xác định năm kinh doanh theo các đoạn thời gian. |
| Tỷ lệ app 25%, tăng giá app 15%, biên còn dưới nửa. | 00:25:06.908–00:25:45.507; 688–704 | Chưa có hợp đồng app, cấu phần khuyến mại/thuế/bao bì hoặc công thức so sánh. | Cần chính sách phí và bảng lãi góp cho đơn cụ thể, cùng thời điểm/địa bàn. |

## Nhất quán thời gian và định nghĩa

- Transcript tự định vị khai trương 15-9-2025, “tròn 1 năm” 15-9-2026 và đoạn cuối là giữa tháng 10-2026 (Index 381, 718–740), phù hợp một mạch thời gian khoảng 13 tháng. Đây là kiểm tra nhất quán nội tại, không xác nhận video xuất bản sau thời điểm ấy.
- Dữ liệu đầu cho quán cũ: 22 cân hai năm trước, 9 cân mùa xuân 2025, giảm còn 8 cân tuần trước; đoạn hồi cứu nói cực đại 25 cân và cực tiểu 8 cân (Index 44–61, 78–82). Không đủ chuỗi ngày để kiểm tra cực đại/cực tiểu.
- “1 cân xương ≈ 10 bát” là lời chủ sạp trong mô phỏng và quy tắc nội tại (Index 21–25, 205–210, 399–400). Không phải quy chuẩn nấu chung; loại xương, công thức, tỷ lệ, kích thước bát và món khác nhau.
- Các kết quả “còn lại”, “lãi”, “thu nhập hai người”, “vốn thật sự nằm lại”, “tiền cọc lấy lại” có thể theo cash/accrual hoặc trước/sau trả công chủ. Nếu không thống nhất định nghĩa, đối chiếu 105m với 235/265m hoặc 143m lương cơ hội dễ gây hiểu nhầm.

## Khuyến nghị biên tập fact-check

Trước khi phát hành lại hay dùng như tư liệu phi hư cấu, gắn nguồn và thời điểm cho từng nhóm pháp lý, báo cáo ngành, sự kiện quốc tế và giá đầu vào; lập phụ lục dòng tiền tháng; khai rõ tỷ lệ nào là mô phỏng; ghi các giả định về ngày mở cửa, số bát, cơ cấu món, lương chủ, khoản cọc và chi phí chìm. Hiện trạng: **fact-check chưa hoàn tất**.
