Đã hoàn tất audit độc lập của actor `f005-audit`; tác giả là `author`. **Kết quả: FAIL về nhất quán giữa các artifact; số học dòng tiền PASS trong mô hình; một diễn giải nguồn tiền HOLD.** Không chấm điểm hoặc cấp chấp nhận bản thảo.

Đã đọc đủ sáu phần trong packet, áp dụng S4 được cung cấp. Phạm vi gắn với `draft-v1.md` SHA256 `13c7a8c2b3a5876421ee4b7ae4e1c35dece3edcc57dfc2bc05f3d4b07965bf7c` và `ledger.json` SHA256 `0464d2420d704ae75b6ebf2d55cd2a4a7379b7a7a2bb81786941df1e923c3bd8`. Đây là hash do packet ghi, chưa được tự tính lại. Không dùng công cụ, truy cập nguồn gốc hay sửa artifact.

**Các phép kiểm và kết quả**

Đơn vị dưới đây là **triệu đồng**. Tôi cộng lại các dòng tháng, không lấy mục `totals` làm oracle duy nhất.

| Kỳ | Phí được nghiệm thu | Tiền thu | Chi cho công việc của chủ | Tiền cuối kỳ |
|---|---:|---:|---:|---:|
| 7–12/2022 | 590 | 565 | 44 | 170,8 |
| 2023 | 1.045 | 1.045 | 96 | 88,2 |
| 2024 | 1.300 | 1.295 | 120 | 175,2 |
| Toàn kỳ | 2.935 | 2.905 | 260 | 175,2 |

- **PASS — vốn ban đầu, §3 / `initial`:** 390 = 300 góp công ty + 90 dự phòng cá nhân; 300 − 110 thiết bị − 12 cọc − 18 khởi sự = 160 tiền vận hành. Không thiếu khoản phân bổ.
- **PASS — 30 phương trình tiền tháng / `monthly`:** số đầu kỳ nối đúng cuối kỳ trước. Tổng chi lao động 1.869; vận hành khác 399; biến phí 234,8; sửa hàng bổ sung 12; thiết bị bổ sung 25; chi cho chủ 260; thuế/phí giả định 90. Phương trình toàn kỳ: **160 + 2.905 − (1.869 + 399 + 234,8 + 12 + 25 + 260 + 90) = 175,2**.
- **PASS — phải thu và nghĩa vụ mô phỏng:** các tháng đều khớp biến động phải thu; toàn kỳ 0 + 2.935 − 2.905 = 30, với ứng khách cuối tháng bằng 0. Biến phí mỗi tháng đúng 8% phí nghiệm thu. Dự toán thuế/phí 3 × 30 = 90, thanh toán 10 kỳ × 9 = 90, dư cuối kỳ 0. Đây không phải xác nhận cách tính thuế thật.
- **PASS — các mốc tiền của truyện:** §3 tháng đầu nghiệm thu 75, thu 50, phải thu 25, chi cho chủ 6; §5 chi phát sinh 12 và phải thu cuối tháng 50; §7 đáy cuối tháng 3/2024 là 69,4, đúng “chưa tới bảy mươi”; §10 “khoảng 175” khớp 175,2.
- **PASS có phạm vi — lao động:** sáu người ban đầu, bảy từ 10/2022 khớp giả định. Chi lao động: 3 × 53 + 15 × 62 + 12 × 65 = 1.869. Khoản này gồm chi phí chủ sử dụng lao động giả định, không phải lương thực nhận từng người. Tổng tháng không tự chứng minh cách chia thưởng hoặc thu nhập từng cá nhân.

**PASS — cầu nối tháng 6/2023**, oracle `june_2023_events`, `june_2023_recognition` và §5:

Tiền thu 65 = 30 phải thu cũ + 20 ứng + 15 thanh toán thêm. Phần tiền cho công việc tháng này là 35, **đã bao gồm ứng 20**; không được cộng ứng lần nữa. Phí nghiệm thu 85 − 35 đã thu = 50 phải thu. Ứng 20 được kết chuyển hết khi nghiệm thu, nghĩa vụ ứng cuối tháng bằng 0.

Tổng chi tháng là 110,8; 215,6 + 65 − 110,8 = 169,8. Mọi số dư sự kiện đều đúng và dương. Ngày 25/6 có 248,8 trước trả lao động 62, còn 186,8. Vì vậy cảnh đủ tiền trả người làm trong khủng hoảng này được mô hình hỗ trợ. Khoản sửa hàng 12 bổ sung cho chi lao động 62, không thay thế hoặc đếm lại khoản ấy.

1.200 chiếc được ghi rõ chưa nghiệm thu trong tháng 6, nghiệm thu tháng 7; không nằm trong phí tháng 6. Đây là giả định mô phỏng nhất quán. Không có đơn giá và phân rã đơn hàng để tự tính giá trị riêng của 1.200 chiếc hoặc kiểm chứng công suất thực tế.

**PASS có phạm vi — chủ sở hữu, tài sản và kết thúc**, oracle §10 / `ending`:

260 tiền công việc của chủ = 44 + 96 + 120; không có khoản hoàn vốn góp. Sinh hoạt giả định 10 × 30 = 300; dự phòng cá nhân còn **90 + 260 − 300 = 50**. Phần bù sinh hoạt 40 không được ghi thành vốn bổ sung cho công ty.

Thiết bị có nguyên giá 110 + 25 = 135, cọc 12 và phải thu 30 chưa phải tiền thu hồi. Không có giá thanh lý hay khấu hao để xác định lợi nhuận kế toán. Tiền công chủ chưa chứng minh chi phí kinh tế đầy đủ của lao động chủ. Kịch bản việc làm thuê 12 × 30 = 360 là đối chứng giả định, không phải thu nhập chắc chắn bị mất; truyện đã giữ giới hạn này.

**Các finding cần xử lý**

**F005-IN-01 — FAIL; severity=Major; confirmed=true; material_hold=false; affected=[draft].**

- **Locator:** §8, sau đoạn “Giữa năm…”, câu tăng khoản chi cho chủ lên 10 triệu; đối chiếu `monthly[2024-01…2024-12].owner_work_payments`.
- **Evidence/oracle:** ledger trả 10 từ tháng 1/2024, trước đáy tháng 3. Trình tự §8 đặt lần tăng sau những sự kiện giữa năm và gắn nó với tiền thu bắt đầu đều hơn. Hai artifact không thống nhất thời điểm và quan hệ trước–sau.
- **Change/recheck:** nếu giữ ledger, ghi rõ mức 10 bắt đầu từ đầu 2024 và sửa quan hệ nhân quả ở §8. Nếu chọn tăng muộn hơn, phải tính lại toàn bộ số dư, tổng 260 và dự phòng 50. Ví dụ chỉ tăng từ tháng 7 sẽ làm tổng chi cho chủ còn 248 và tiền công ty cuối kỳ thành 187,2; đây là minh họa độ nhạy, không phải đề xuất tự đổi lịch.

**F005-IN-02 — FAIL; severity=Medium; confirmed=true; material_hold=false; affected=[ledger].**

- **Locator:** `assumptions.inventory`: “No unpaid shipment carried at final”; đối chiếu tháng 12/2024 và `ending.receivables=30`.
- **Evidence/oracle:** ghi chú phủ nhận hàng giao chưa thanh toán, trong khi lịch phải thu và §10 cùng giữ 30 phí đã nghiệm thu chưa thu. Trạng thái hàng vật lý và trạng thái thanh toán đang bị diễn đạt lẫn nhau.
- **Change/recheck:** sửa ghi chú để phân biệt hàng chờ giao/nghiệm thu với phí đã nghiệm thu chưa thanh toán. Nếu ý định là không còn hàng chờ nghiệm thu, phải ghi đúng giả định đó; không xóa phải thu 30 để làm khớp câu chữ. Kiểm lại `inventory`, `ending` và §10 cùng nhau.

**F005-IN-03 — HOLD; severity=Medium; confirmed=false; material_hold=true; affected=[draft].**

- **Locator:** §4, mua thiết bị 25 triệu “lấy từ tiền công ty đã tích lại”.
- **Evidence/oracle:** cuối tháng 9/2022 có 154,8, thấp hơn quỹ mở đầu 160. Ngay cả cộng toàn bộ dòng tiền tháng 10 trước khoản mua thiết bị, quỹ chỉ thành 168: tăng ròng 8, chưa phải 25 tích lũy thêm từ hoạt động.
- **Giới hạn:** công ty đủ tiền mua; chưa xác nhận tác giả muốn nói toàn bộ 25 là tiền hoạt động tích lũy hay chỉ là tiền đang giữ trong quỹ. HOLD thuộc diễn giải nguồn tài trợ, không phải lỗi thiếu tiền.
- **Change/recheck:** dùng “chi từ quỹ vận hành” nếu đó là ý định. Nếu giữ ý tái đầu tư hoàn toàn từ tiền mới kiếm được, cần cầu nối tài chính hỗ trợ và kiểm lại §4 với các tháng 7–10/2022. Không gọi số dư tiền là lợi nhuận.

**F005-IN-04 — NOT RUN về thanh khoản từng ngày ngoài tháng 6/2023; severity=Medium; confirmed=false; material_hold=false; affected=[ledger].**

- **Locator:** `assumptions.timing`; các tháng 12/2023–6/2024.
- **Evidence/oracle:** bảy tháng này có tiền đầu tháng thấp hơn tổng chi tháng. Riêng 3/2024: đầu kỳ 71,2, chi 106,8, thu 105. Nếu chi đến trước thu, có thể thiếu tối đa 35,6; ledger không cung cấp thứ tự để loại trừ khả năng đó.
- **Change/recheck:** hiện chỉ PASS cân đối cấp tháng, không suy thành trả đúng ngày xuyên suốt 30 tháng. Muốn xác nhận điều rộng hơn, cần lịch thu/chi cho các khoảng có nguy cơ thiếu tiền. Không xác nhận đã xảy ra nợ lương hoặc âm tiền; cũng không tự thêm vay hay dời ngày trả.

**Nguồn, niên đại và giới hạn kết luận**

**PASS về nhất quán nội bộ:** vào nghề 25 tuổi, năm thứ chín 34 tuổi vào 2022; vận hành từ 7/2022 đến 12/2024 đủ 30 tháng; tuyển người thứ bảy tháng 10/2022; tháng 4/2023 có phí nghiệm thu cao nhất từ lúc mở; sửa hàng tháng 6, nhận lại đầu tháng 7. Ngoại lệ thời điểm chi cho chủ đã ghi tại F005-IN-01.

**PASS về ranh giới mô phỏng:** §2, §3, §8 và ledger cùng giữ vật liệu/bán thành phẩm thuộc khách; chỉ ghi phí gia công, không cộng giá trị vải thành doanh thu hoặc tài sản riêng. Hồi phục có khách thử, nghiệm thu, thanh toán và giao lại, đồng thời có đơn thất bại; không được trình bày thành hiệu quả năng suất đã đo hay bảo đảm thị trường.

**NOT RUN — xác minh nguồn gốc và pháp lý:** `source-register` là bản ghi của tác giả. Tôi chưa mở S01–S09, không xác nhận độc lập nội dung, ngày truy cập hoặc tám xuất xứ. Các dẫn chiếu Q2–Q7/S03–S08 hỗ trợ cách tác giả giải thích cơ chế trong packet, chưa phải xác minh của auditor. S03 có bất nhất số liệu đã được tác giả loại khỏi mô hình; S05/S06 thiếu ngày không tạo lỗi quyền biết vì nhân vật không được kể là đọc chúng. Không xác nhận tuân thủ lao động, thuế, bảo hiểm hoặc PCCC.

Bản audit hoàn tất nhưng còn FAIL/HOLD nêu trên. Sau sửa cần recheck các artifact hiện hành; kết quả số học này không tự chuyển thành xác nhận khả thi ngoài đời hoặc chấp nhận của người dùng.