**Kết luận: HOLD.** Các cầu nối tiền, công nợ và quỹ sống khớp số học. Chưa đủ căn cứ để đóng kiểm tra về diện tích lô, tiền thuê trả trước, năng lực sản xuất/lao động, quyết định bỏ thu và nhịp phục hồi. Không có FAIL đã xác nhận; những thiếu hụt dưới đây không được coi là bằng chứng câu chuyện sai.

Actor: `f007-audit`; tác giả: `author`. Đây là lượt kiểm tra độc lập theo S4 được cung cấp, đọc toàn bộ chín phần của draft và toàn bộ ledger trong packet. Phạm vi: `draft version1`, SHA256 khai báo `4d8ca00e995f8c6f0a01aa5d2031ed303933e0a342a401d8141d39fc44fb7139`; ledger SHA256 khai báo `2ab744139818eb2febfcdd59f9a088fcf02bb8488d1b325b90a5efaea428f48e`. Không tính lại hash, dùng công cụ, duyệt web hay sửa artifact. Nguồn bên ngoài chỉ được tiếp cận qua **bản ghi đọc do tác giả cung cấp**, không phải nguyên bản được auditor đọc độc lập.

**PASS — các phép cộng tài chính trong mô phỏng.** Đơn vị dưới đây là triệu đồng. Tôi cộng lại từng kỳ, không lấy trường tổng cuối ledger làm oracle duy nhất:

| Kỳ | Doanh thu | Thu tiền | Khoản vận hành phát sinh | Chi vận hành bằng tiền | Capex | Rút sống |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 370 | 365 | 282 | 282 | 80 | 51 |
| 2024 | 415 | 414 | 466 | 464 | 32 | 39 |
| 01–05/2025 | 160 | 154 | 127 | 126 | 0 | 20 |
| Tổng | 945 | 933 | 875 | 872 | 112 | 110 |

Bốn nhóm chi cộng thành `339 vật tư + 285 công thuê + 50 thuê đất + 201 vận hành khác = 875`. Vốn chủ đưa vào là `240 + 20 = 260`. Cầu tiền toàn kỳ:

`260 + 933 − 872 − 112 − 110 = 99`.

Áp dụng riêng từng kỳ, tiền cuối kỳ lần lượt là `109, 130, 174, 192, 210, 146, 100, 91, 99`, đúng chuỗi opening/closing. Công nợ từng kỳ cũng nối đúng: phải thu tăng bằng doanh thu trừ tiền nhận; phải trả tăng bằng khoản phát sinh trừ khoản trả. Cuối cùng `945 − 933 = 12` phải thu, `875 − 872 = 3` phải trả. Oracle: các dòng `periods`, giả định công nợ đầu kỳ bằng không.

`112 − 47 = 65` khớp giá trị tài sản còn lại theo giả định khấu hao/xóa sổ. Cộng các mục cuối kỳ được `99 + 12 + 8 + 65 − 3 = 181`. Theo phân loại hiện có, phần dư sổ sách mô phỏng là `945 − (875 − 8) − 47 = 31`; cầu vốn tương ứng `260 + 31 − 110 = 181`. **Đây là kiểm tra phép tính, chưa chấp nhận tính đầy đủ của số 181**, do vấn đề tiền thuê ở F007-IN-02.

**PASS — phân biệt tiền chủ, cây đang trồng và thu nhập.** Draft §9 không biến 110 tiền rút sống thành hoàn vốn, không gọi 99 tiền mặt là lợi nhuận, không ghi cây đang đứng thành doanh thu. WIP 8 là chi phí chưa kết thúc, không phải giá bán dự kiến. Giá trị 65 không chứng minh bán tài sản sẽ thu được 65. Chưa có giờ công chủ và giá trị công tương ứng nên lợi nhuận kinh tế vẫn chưa xác định.

Quỹ cá nhân nối đúng: `340 = 240 + 100`; sinh hoạt `174 = 110 + 64`; dự phòng cuối `100 − 64 − 20 = 16`. Không cần giả định Nhung chuyển tiền hoặc làm miễn phí. `99 − 3 − 72 = 24` đúng, nhưng ngân sách mùa sau 72 chưa được chứng minh đủ bằng lịch sản xuất. Phép đối chiếu nghề cũ `29 × 10 = 290` chỉ là phản thực; draft đã giữ giới hạn về tính liên tục của việc làm.

**PASS — số học LOT-2405 và cách dùng phản thực, với HOLD riêng về diện tích.** Oracle: `harvest_decision`, đối chiếu draft §5, từ “Lời chào mua…” tới “những bắp đã nứt…”.

- Phương án bán ngay: `14.000 × 1.200 = 16,8`; trừ chi thêm 7,8 còn 9. Nếu tính cả 28 đã bỏ vào lứa, kết quả là `−19`, trước đất, công chủ và chi chung.
- Thực tế mô phỏng: `9.000 × 1.500 = 13,5`; trừ 6,8 còn 6,7; trừ tiếp 28 được `−21,3`.
- Chênh đóng góp là `6,7 − 9 = −2,3`. Không thể gọi đây là tổn thất nhân quả đã đo do chờ sáu ngày: 14 tấn là dự kiến, còn mưa, phân hạng và điều kiện thu thay đổi.

Draft nói rõ không biết chắc phương án bán ngay sẽ thành hiện thực, phù hợp giới hạn trên. Mười tám tấn ngoài ruộng không được dùng như lượng bán. Chênh giữa khối lượng đứng, dự kiến nhận và thực nhận cũng không tự chứng minh toàn bộ phần chênh là rau hỏng. LOT-2405 được khai báo là tập con của Q2/2024: không cộng thêm 13,5 vào 945 hoặc 28 và 6,8 vào 875.

**PASS trong phạm vi văn bản — thời gian và ranh giới hiểu biết.** Tháng 1/2023 đến hết tháng 5/2025 là 29 tháng; “hai năm rưỡi chưa tròn” phù hợp. Thuê chính đến 12/2025 và trả phần mở rộng cuối 2024 khớp ledger. Khoản bổ sung 20 ở Q3/2024 không mâu thuẫn cách nói “giữa năm”; không chứng minh đây là khoản cứu một ngày mất khả năng trả tiền.

Bản ghi S04 hỗ trợ nguyên tắc khác họ cây; S08 hỗ trợ nguy cơ bắp trưởng thành nứt khi hút nước nhiều. Chúng không xác minh sáu ngày, lượng hao hụt hoặc lịch địa phương. S02 hỗ trợ các chức năng thu mua; S06 là phản chứng đối với kết luận nghề rau tất yếu thất bại, nhưng có thiên lệch chọn người thành công. Draft không đưa bài báo 2025 vào tay Minh năm 2023, không chẩn đoán bệnh, không đồng nhất hồ sơ thương mại với chứng nhận. Đây là đối chiếu với `source-register`, không xác nhận độc lập nội dung các nguồn gốc.

**F007-IN-01 — HOLD: mẫu số diện tích LOT-2405.**

`severity=Major; confirmed=false; material_hold=true; affected=["draft","ledger"]`

Locator: ledger `land.additional_cropped_m2=3300`, `harvest_decision.area_m2=4000`; draft §4 “dành phần lớn diện tích mới cho bắp cải”, §5 “đi dọc phần ruộng mới… Cả lô…”.

Phần thuê thêm có 4.000 m² nhưng chỉ 3.300 m² trồng. Trường diện tích lô chưa nói đó là diện tích thuê hay diện tích thực trồng. Nếu coi cả 4.000 m² là diện tích cây trên phần mở rộng thì vượt 700 m²; nếu là diện tích gộp, không được dùng nó làm mẫu số năng suất. Chưa đủ căn cứ xác nhận mâu thuẫn, vì định nghĩa trường còn thiếu.

Sửa: xác định diện tích thực trồng của lô, phân biệt diện tích gộp và chỉ rõ có nằm sang đất cũ hay không. Kiểm lại với sơ đồ ô và câu “phần lớn”; tính lại khối lượng trên diện tích tương ứng. Không tự sửa thành 3.300 m² nếu chưa có căn cứ cả diện tích đó thuộc lô.

**F007-IN-02 — HOLD: tiền thuê trả trước và tài sản thuần.**

`severity=Medium; confirmed=false; material_hold=true; affected=["ledger"]`

Locator: `periods[8].cost_components.land_rent=18`, `end.remaining_main_lease_rent_2025`, `end.book_net_assets=181`.

Ledger nói 18 trả tháng Giêng bao phủ cả năm 2025, nhưng tại 31/5 chưa chỉ rõ xử lý quyền sử dụng đất của bảy tháng còn lại. Theo giả định phân bổ đều, phần tương lai là `18 × 7/12 = 10,5`. Nếu ghi nhận khoản trả trước này, tài sản thuần mô phỏng thành 191,5 và phần dư thành 41,5; tiền mặt vẫn 99. Đây là phương án phân loại cần quyết định, không phải kết luận kế toán pháp định.

Sửa: nêu chính sách phân bổ và cập nhật cầu tài sản, hoặc thu hẹp tên gọi/phạm vi của 181 để không hàm ý một số tài sản thuần đầy đủ. Kiểm lại kỳ hưởng lợi, các khoản trả trước khác và cầu vốn. Draft không cần thêm chi tiết kế toán này vào lời kể.

**F007-IN-03 — HOLD: năng lực ruộng và nhân công chưa có oracle đủ phù hợp.**

`severity=Major; confirmed=false; material_hold=true; affected=["draft","ledger"]`

Locator: `crop_capacity_assumptions`, `land`, các dòng `hired_labor`; draft §3–§4 và §7 về nhiều lứa, mở rộng, chuyển cây.

Diện tích trồng là 0,65 ha ban đầu và 0,98 ha năm mở rộng. Lượng bán cộng dồn tương ứng khoảng 107,7 tấn/ha trong 2023; 87,8 trong 2024; 46,2 trong năm tháng 2025. Đây là tổng nhiều lứa và nhiều cây, không phải năng suất một vụ. Công thuê 90, 153 và 42 triệu chưa đổi được thành ngày công hoặc khả năng đáp ứng đỉnh thu hoạch.

Không có lịch ô/cây, số ngày công, đơn giá phù hợp hay kiểm tra người làm ruộng; mức thuê đất cũng chưa có đối chứng địa phương. Vì vậy chưa thể kết luận hợp lý hoặc phi lý. Sửa: bổ sung lịch sản xuất gọn, tải công ở các đợt cao điểm, giả định đơn giá và đối chứng nghề phù hợp. Kiểm lại lượng bán, công thuê, thời gian Minh đi bán trực tiếp và tổng chi; không cần dựng toàn bộ nhật ký từng ngày.

**F007-IN-04 — HOLD: chi phí xử lý trong quyết định không thu.**

`severity=Medium; confirmed=false; material_hold=true; affected=["draft","ledger"]`

Locator: `no_harvest_decision`; draft §5 “Bạn giữ phần tiền còn có thể giữ, thuê xử lý phần bỏ lại…”.

`1,2 − 1,8 = −0,6` đúng cho bán trừ công cắt/chở. Tuy nhiên, ledger nói có chi xử lý khi bỏ mà không nêu số tiền hoặc phần chi chung giữa hai phương án. Nếu gọi chi xử lý bổ sung khi bỏ là D_bỏ và khi thu là D_thu, chênh tiền của thu so với bỏ là `−0,6 + D_bỏ − D_thu`. Chưa đủ dữ liệu để chứng minh bỏ thu giữ nhiều tiền hơn.

Sửa: bổ sung khoản chênh xử lý thực sự liên quan, hoặc bỏ kết luận ưu thế tiền mặt chưa được chứng minh. Kiểm lại hai phương án và việc chi xử lý đã nằm trong Q2; không cộng hai lần. Không suy diễn rằng rau không an toàn có thể bán để cân phép tính.

**F007-IN-05 — HOLD: nhịp phục hồi và thời điểm các lứa liên kết.**

`severity=Major; confirmed=false; material_hold=true; affected=["draft","ledger"]`

Locator: draft §8 “Qua vài lứa… Số tiền về đều hơn…” rồi “Đầu năm 2025…”; ledger Q4/2024 và Jan–May/2025.

Cầu thương mại đã có: Huyền cần lượng bổ sung, thử ô nhỏ, có yêu cầu nhận, phân hạng và đầu ra ngoài hợp đồng. Tuy nhiên, thời điểm bắt đầu trước “vài lứa” chưa rõ; số gộp theo kỳ không kiểm được tiền “đều hơn”. Q4/2024 thu trừ chi vận hành bằng tiền bằng 0; năm tháng 2025 bằng 28, rút sống 20 nên tiền tăng 8. Những số này chưa tách ảnh hưởng hợp đồng khỏi giá, thu hẹp diện tích và chi phí.

Sửa: thêm mốc bắt đầu và bảng gọn các lứa liên quan, gồm nhận hàng, thu tiền, phần bị loại và chi còn giữ. Kiểm lại khả năng hoàn thành “vài lứa” trước cảnh giá tốt và nhịp nhận tiền. Có thể thu hẹp câu về độ đều nếu không xây được cầu này; không cần khẳng định hợp đồng là nguyên nhân duy nhất của cải thiện.

**NOT RUN:** xác thực nguồn gốc/độc lập của tám xuất xứ; kiểm chứng giá lịch sử, thực địa và chuyên môn nông học; thanh khoản từng ngày; rà pháp lý đầy đủ. Draft không có claim thuế, thủ tục hay tuân thủ toàn diện cần dựng thêm để kiểm.

Chưa đóng G4 khi các material HOLD còn mở. Bản sửa cần ghi phiên bản mới, thay đổi claim và snapshot bằng chứng để kiểm lại đúng phạm vi ảnh hưởng. Audit này không cấp chấp nhận văn chương hoặc thay G5 của người dùng.