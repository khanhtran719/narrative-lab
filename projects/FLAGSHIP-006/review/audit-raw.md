Audit hoàn tất, không PARTIAL. **Kết luận: HOLD hẹp tại F006-IN-01; không phát hiện sai số tài chính trong ledger.** Đây là thiếu bằng chứng cho một so sánh biên tiền của chuyến cụ thể, chưa phải lỗi số đã xác nhận.

Actor: `f006-audit`; tác giả: `author`. Áp dụng S4 được cung cấp, thực hiện độc lập với người viết. Đã đọc toàn bộ bảy tệp trong gói; không gọi công cụ, truy cập nguồn gốc, sửa tệp hay chấm điểm.

Phạm vi phiên bản:

- `draft`, version 1 — SHA256 `8ccdd6e2c8069bb6680910344d5c3817623747746b97118630a5fa3b1912464e`.
- `ledger` — SHA256 `28461ac3e74c55e77f6f445603d4743190c4417d8e02d3a3b7e81292d8a398cc`.

Các mã băm trên do gói cung cấp, không được tự tính lại. `source-register.md` là hồ sơ bằng chứng của tác giả, không phải nguồn gốc tôi đã đọc độc lập.

**PASS — số học và ranh giới tiền trong mô phỏng.** Oracle là phép cộng lại từng khoản chi và các phương trình chuyển kỳ trên đủ 24 tháng, không dựa riêng vào `summary`. Đơn vị dưới đây: triệu đồng.

| Khoản | 2022 | 2023 | Hai năm |
|---|---:|---:|---:|
| Cước lập hóa đơn, gồm khoản thuế theo giả định | 1.436 | 1.589 | 3.025 |
| Tiền khách đã trả | 1.371 | 1.568 | 2.939 |
| Chi vận hành | 1.062 | 1.288 | 2.350 |
| Lãi vay | 29,4 | 15 | 44,4 |
| Trả gốc | 120 | 120 | 240 |
| Chủ rút để sống | 108 | 144 | 252 |

Từng tháng đều khớp tổng chi thành phần, tồn đầu–cuối, chuyển phải thu, lãi trên dư nợ đầu tháng và giảm gốc. Không tìm thấy dòng vay mới hoặc góp bổ sung trong các phép đối chiếu.

- **Vốn ban đầu, draft §3 / `initial`: PASS.** `640 = 480 + 160`; tiền công ty sau chuẩn bị là `480 + 300 − 600 − 30 − 10 = 140`. Xe, chi phí khởi đầu và cọc hoàn lại được tách đúng.
- **Khoản vay / `loan`, `monthly`: PASS.** `300 − 24 × 10 = 60` gốc còn lại; 6 tháng còn lại phù hợp kỳ hạn 30 tháng. Tổng lãi `12 × (3 + 1,9)/2 + 12 × (1,8 + 0,7)/2 = 44,4`. Đây chỉ là hợp đồng vay mô phỏng.
- **Vốn lưu động, draft §4, §6: PASS.** Cuối tháng 6/2022 có 123,5 tiền và 55 phải thu; cuối năm 2022 có 191,6 tiền, cao hơn 140 lúc mở. Bản thảo không coi phải thu là tiền sẵn dùng hoặc coi số dư tăng là lợi nhuận.
- **Chuyến mẫu, draft §4 / `example_round`: PASS.** `2,8 + 1,8 − 1,7 = 2,9`. Bản thảo giữ đúng đây là phần còn trước các khoản khác, không phải lợi nhuận ròng hoặc số bình quân mọi chuyến.
- **Dàn xếp tổn thất, draft §6 / tháng 9/2022: PASS.** Khoản 8 đã nằm trong chi vận hành 102; không cộng lại lần hai, không có khoản bảo hiểm hoặc đối tác hoàn trả ngầm cho công ty.
- **Kết thúc, draft §9: PASS trong phạm vi đã nói.** `140 + 2.939 − 2.350 − 44,4 − 240 − 252 = 192,6`; “gần 193” đúng. Phải thu cuối kỳ `3.025 − 2.939 = 86`. Quỹ cá nhân còn `160 − (24 × 12 − 252) = 124`, giảm 36. Rút năm 2023 là 12/tháng, thấp hơn lương cũ giả định 18/tháng.

Không có căn cứ tính lợi nhuận kế toán, lợi nhuận kinh tế hoặc thời điểm hoàn vốn. Khoản rút 252 vẫn là dòng tiền chủ đã nhận; việc đã tiêu dùng không tự nó quyết định cách đánh giá hoàn vốn. Căn cứ cho cách kết luận thận trọng ở đây là chưa tách giá trị công chủ, hao mòn và giá trị thanh lý, đồng thời ledger không ghi hoàn trả vốn góp.

**PASS — cầu tiền trong tháng 4/2023, draft §7 / `timing_checks`.** Tính lại đầy đủ chuỗi tồn tiền:

`192,5 → 216,5 → 196,5 → 171,5 → 201,5 → 180,5 → 237,5 → 211,5 → 195,5 → 184 → 172`.

Thu `24 + 30 + 57 = 111`; tổng chi 131,5. Hai đợt dầu/đường/thuê ngoài `20 + 21 = 41`, đúng bằng `18 + 5 + 18` trong tháng. Sửa/bảo dưỡng 25, lương 26, chi chung/nghĩa vụ mô phỏng 16, gốc/lãi 11,5 và rút sống 12 đều được chứa trong lịch, không bị bỏ hoặc đếm đôi. Đáy ghi nhận là 171,5 sau trả sửa ngày 10/4.

Thậm chí, với đúng tập khoản chi đã khai báo, trả toàn bộ 131,5 trước khi thu khách vẫn còn `192,5 − 131,5 = 61`. Vì vậy, khả năng trả sửa và thuê ngoài không phụ thuộc vào một khoản khách trả vừa kịp được dựng để cứu tình thế. Kết luận này chỉ áp dụng cho mô phỏng; không xác minh lịch giao dịch thực tế hoặc nghĩa vụ bị bỏ sót.

**PASS về cơ chế kể chuyện; chưa xác minh định lượng toàn bộ năng lực.** Ở §7, tiền đủ nhưng xe thay thế không tự xuất hiện: Dũng nhận hai chuyến, từ chối chuyến tiếp; hãng khác cần xác nhận hàng và thanh toán; một khách chấp nhận lùi giờ, một khách chuyển hãng. Đây là cầu nối nguồn lực có điều kiện và có mất việc, không phải khủng hoảng tiền giả hoặc cứu nguy miễn phí.

Ở §8, thỏa thuận dự phòng có chi phí, phạm vi giữ lịch và quyền từ chối; hãng mới được thử trước. Payroll tăng từ 26 lên 32 đúng tháng Thảo bắt đầu, tháng 8/2023. Chi thuê vận tải cộng lại là 230 năm 2022 và 384 năm 2023. Ledger ghi tổng cước dịch vụ cùng chi hãng thực hiện, phù hợp mô hình công ty đứng hợp đồng, không ghi toàn cước như hoa hồng thuần.

Tuy nhiên, giới hạn 22 vòng/tháng là giả định, chưa có số vòng thực hiện, phân bổ cước xe nhà/thuê ngoài, thời gian nằm xưởng hoặc phân loại phí giữ lịch. **NOT RUN:** kiểm chứng định lượng công suất và giá thành dự phòng. Không được lấy chuyến mẫu 4,6 nhân 22 để suy trần doanh thu, vì hồ sơ nói rõ đó không phải cước bình quân và còn chuyến thuê ngoài. Chưa thấy bằng chứng công suất bất khả thi; cũng chưa có căn cứ gọi công suất là VERIFIED.

**PASS trong phạm vi đối chiếu hồ sơ tác giả — thời gian và claim pháp lý hẹp.** Draft §3 chỉ kể phần chuẩn bị; §5 nói giới hạn thời gian làm việc và lái liên tục, không biến thời gian chờ thành nghỉ hoặc tuyên bố được lái liên tục cả ca. Những câu này không vượt phạm vi S08 đã ghi cho kỳ 2022–2023. Tình huống tháng 8/2022 không dựa vào hiệu lực tháng 9/2022 của NĐ47. Dàn xếp tổn thất và điều kiện hủy lịch được trình bày là thỏa thuận cụ thể, không thành quy tắc bồi thường áp dụng chung.

Có lệch khai báo nguồn: `research.md` Q2/Q4/Q6 dẫn Điều 72–74 Luật23, trong khi hàng S08 chỉ ghi đã đọc Điều 64–67 của luật này. Tôi không dùng phần Điều 72–74 làm bằng chứng pháp lý đã xác nhận. Các câu về trách nhiệm trong draft được hiểu theo hợp đồng hư cấu đã mô tả, không như kết luận luật phổ quát.

**NOT RUN:** kiểm tra bản gốc, chuỗi hiệu lực đầy đủ, tính hợp pháp của từng giao dịch/rút tiền và toàn bộ tuân thủ doanh nghiệp. Không cấp chứng nhận pháp lý từ hồ sơ nguồn này.

Không phát hiện nhân vật sử dụng kiến thức từ tương lai: S06 có đường dẫn 2024 không xuất hiện như tài liệu Quân cầm năm 2022; S09 không được dùng để tạo khoản bảo hiểm cứu công ty; diễn biến sau Tết không bị suy thành suy thoái toàn ngành. Trình tự nghỉ việc cuối 2021, mở công ty 2022, sửa xe tháng 4/2023 và thuê Thảo tháng 8/2023 tương thích với ledger. Ngày hoàn tất thủ tục và lịch làm việc từng chuyến không được kiểm chứng.

**F006-IN-01** — `status=HOLD`; `severity=medium`; `confirmed=false`; `material_hold=true`; `affected=["draft"]`.

- **Locator:** draft v1, §5, đoạn “dành gần hết phần dư của chuyến chiều về”; đối chiếu `ledger.monthly[month=2022-08]` và `example_round`.
- **Problem:** câu này khẳng định tỷ lệ chi phí khá cụ thể trong quyết định thuê chuyến thay thế, nhưng hồ sơ không cho phép tính tỷ lệ ấy. Đây là claim tiền hỗ trợ bài học trung tâm về giá của việc giữ lịch.
- **Evidence/oracle:** tháng 8 có tổng chi thuê ngoài 20, không tách chuyến cứu lịch. Chuyến mẫu ở §4 không được gắn với sự kiện này; cũng không cung cấp giá thuê thay thế, chi phí tự chạy được tránh và phần dư riêng của chiều về. Chưa xác định “gần hết” nói toàn tiền thuê hay chi phí tăng thêm sau bù trừ.
- **Change đề nghị:** bỏ định lượng “gần hết phần dư”, chỉ giữ việc phải trả chi phí thuê chuyến để giữ hẹn; hoặc bổ sung một giao dịch mô phỏng có cước, chi phí liên quan và cách đối chiếu vào tổng tháng. Không cần tạo khoản vay hay đổi ngày thu tiền.
- **Recheck:** đọc lại đúng phiên bản draft đã sửa. Nếu giữ định lượng, tính lại phần dư và chi phí tăng thêm theo định nghĩa rõ ràng, đối chiếu giao dịch với ledger hiện hành và kiểm tra không đếm đôi. Hiện chưa có sửa đổi hoặc tái kiểm.

Không có FAIL số học được xác nhận. HOLD trên cần được xử lý trước PASS toàn phạm vi audit này. Đánh giá không thay cho xác nhận thị trường, review người làm nghề hoặc human acceptance; không thay đổi canon hay trạng thái G5.