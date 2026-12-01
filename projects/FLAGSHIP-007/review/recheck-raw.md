**Kết luận: PASS trong phạm vi recheck F007-IN-01–05 về tính nhất quán nội bộ của mô phỏng.** Các sửa đổi xử lý được vấn đề đã nêu, không chỉ thêm disclaimer. Không phát hiện Critical mới. Kết luận này không xác nhận năng suất, chi phí hay khả năng vận hành thực tế tại Đơn Dương.

Actor: `f007-recheck`; tác giả: `author`. Tôi áp dụng S4 được cung cấp, đọc đủ chín phần final và toàn bộ packet; đây không phải review mù. Phiên bản kiểm: final v1, SHA khai báo `78f767047298…`; ledger hiện hành được cung cấp dưới tên `ledger-v2.json`, SHA `225e954033b9…`; capacity SHA `b92db77d934b1…`. Đề bài gọi ledger là “ledger-final v1”; kết luận dưới đây chỉ gắn với nội dung ledger sửa đã cung cấp, không với một bản khác. Ledger cũ và audit cũ được dùng để đối chiếu lịch sử. Không dùng công cụ, tính lại hash, truy cập nguồn ngoài hoặc sửa canon.

**PASS — cầu nối tài chính được tính lại.** Đơn vị: triệu đồng. Oracle là các dòng kỳ trong ledger hiện hành, không lấy tổng cuối làm bằng chứng duy nhất.

| Kỳ | Doanh thu | Thu tiền | Khoản vận hành | Chi vận hành tiền mặt | Capex | Rút sống |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 370 | 365 | 282 | 282 | 80 | 51 |
| 2024 | 415 | 414 | 466 | 464 | 32 | 39 |
| 01–05/2025 | 160 | 154 | 127 | 126 | 0 | 20 |
| Tổng | 945 | 933 | 875 | 872 | 112 | 110 |

Bốn nhóm khoản vận hành: `339 + 285 + 50 + 201 = 875`. Cầu tiền: `240 + 20 + 933 − 872 − 112 − 110 = 99`. Tính riêng chín kỳ cho chuỗi tiền cuối `109, 130, 174, 192, 210, 146, 100, 91, 99`; các số đầu kỳ nối đúng. Phải thu/phải trả cũng nối đúng từng kỳ; cuối kỳ lần lượt `945 − 933 = 12` và `875 − 872 = 3`.

Quỹ sống: `174 − 110 = 64` lấy từ dự phòng; `100 − 64 − 20 = 16`. Không cần tiền cứu từ Nhung. `99 − 3 − 72 = 24` đúng số học, nhưng chưa chứng minh ngân sách 72 đủ cho mùa sau. Final §9 giữ đúng phân biệt tiền rút sống, hoàn vốn, tài sản chưa bán và tiền vận hành. Cả doanh thu 945 lẫn tiền nhận 933 đều phù hợp cách nói “gần một tỷ”.

**F007-IN-01 — PASS; đóng HOLD về mẫu số diện tích.**

Locator: final v1 §4, đoạn “ba nghìn mét vuông đất mới…”; §5, đoạn “Bốn nghìn mét vuông thực trồng…”; ledger `land`, `harvest_decision`; capacity mục “Các ô và lứa”.

Sửa đổi xác định thật sự lô gồm `E3.000 + A1.000 = 4.000 m²` thực trồng, không còn đồng nhất với toàn bộ đất thuê thêm. Đất cũ `A1.000 + B1.500 + C2.000 + D2.000 = 6.500`; đất mới `E3.000 + F300 = 3.300`. Hai phần không vượt diện tích trồng đã khai báo.

Trên 0,4 ha, khối lượng đứng 18 tấn tương ứng 45 tấn/ha; dự kiến nhận 14 tương ứng 35; thực nhận 9 tương ứng 22,5. Đây là ba trạng thái khối lượng khác nhau. F300 và B1.500 không nằm trong lô này. Phép chia và định nghĩa đã khớp; năng suất thực địa vẫn chưa được xác minh. Không còn sửa bắt buộc để đóng finding này.

**F007-IN-02 — PASS; đóng HOLD về tiền thuê trả trước.**

Locator: ledger `rent_policy`, `revision_scope`, `end`; final §9.

Chính sách mới phân bổ đều khoản 18 cho năm 2025: `18/12 = 1,5` mỗi tháng; đã sử dụng `1,5 × 5 = 7,5`; còn trả trước `1,5 × 7 = 10,5`. Đây là sửa phân loại, không tạo thêm tiền.

Tài sản thuần mô phỏng: `99 + 12 + 8 + 65 + 10,5 − 3 = 191,5`. Phần dư trước công chủ: `945 − (875 − 8 − 10,5) − 47 = 41,5`. Cầu vốn kiểm chéo: `260 + 41,5 − 110 = 191,5`. Giá trị thiết bị còn lại `112 − 47 = 65` cũng khớp.

Vì 875 bao gồm cây dở dang và tiền thuê tương lai, không được gọi nguyên số đó là chi phí dồn tích đã tiêu dùng. Ledger hiện hành đã nói rõ giới hạn này. Khoản trả trước không phải tiền có thể rút ngay; 65 không phải giá thanh lý. PASS chỉ cho chính sách mô phỏng đã chọn, chưa là xác nhận kế toán pháp định hoặc tính đầy đủ ngoài packet.

**F007-IN-03 — PASS trong phạm vi đã thu hẹp; đóng HOLD cũ về tổng sản lượng và kiểm năng lực tại cảnh trọng yếu.**

Locator: ledger `capacity_scope`, `labor_scenario`; capacity hai mục ô/lứa và công thuê; final §3–§8.

Các tổng 70/86/30 tấn đã bị loại khỏi ledger hiện hành, nên không còn dùng chúng làm bằng chứng cho doanh thu hay năng suất năm. Đây là loại bỏ claim thực sự. Doanh thu còn lại là kết quả kịch bản, chưa phải dự báo suy từ sản lượng và giá.

Lịch mới không buộc một ô chứa hai lứa đồng thời: E thu lứa đầu trong Q1, lứa sau xuống đầu tháng Tư và thu cuối tháng Sáu; A kết thúc bắp cải rồi chuyển đậu trước tháng Mười. B thu tháng Bảy, sau đó có cây cùng họ, xử lý góc yếu và chỉ đưa B500 vào thử nghiệm tháng Mười Một. Lịch theo tháng có khoảng để thực hiện những việc này; chưa thấy chồng diện tích bắt buộc. Tuy nhiên, nó chưa kiểm được thời gian sinh trưởng và chuẩn bị đất của giống cụ thể.

Ngân sách công `90/153/42` chia giả định `0,3 triệu/ngày công` cho `300/510/140 ngày công`. Đỉnh thu: `6 × 2 = 12 ngày công`; `12 × 0,3 = 3,6`; cộng vận chuyển/phụ trợ 3,2 thành 6,8. Các khoản này nằm trong ngân sách Q2, không cộng lần nữa. `9.000/12 = 750 kg được nhận/ngày công` chỉ là tỷ số mô phỏng, chưa gồm đầy đủ lượng phải xử lý và công Minh.

Hai ngày Minh đi bán có hệ quả đầu tưới tắc; không xuất hiện người thay thế miễn phí. Các giả định đủ tương thích cho phạm vi truyện đã chọn. **NOT RUN:** năng lực cả năm, định mức lao động địa phương và khả năng tạo doanh thu 945 ngoài thực tế. Bản tóm tắt S09 không thay được kiểm chứng đó.

**F007-IN-04 — PASS; đóng HOLD về lựa chọn bỏ thu.**

Locator: final §5, đoạn mới “Bạn hỏi thêm tiền dọn…”; ledger `no_harvest_decision`.

So hai phương án với khoản tương lai đầy đủ:

- Thu bán: `1,2 − 1,8 − 0,4 = −1,0`.
- Không thu: `0 − 0,7 = −0,7`.
- Bỏ thu giữ thêm `−0,7 − (−1,0) = 0,3`.

Vì vậy câu giữ được tiền có căn cứ trong giả định hiện hành. Điều quyết định là chênh xử lý `0,7 − 0,4 = 0,3`, nhỏ hơn hụt thu bán 0,6. Nếu chênh xử lý vượt 0,6, kết luận sẽ đảo. Khoản 0,7 được khai báo nằm trong Q2 vận hành khác 33; 0,4 là phản thực, không ghi thêm vào chi thực tế.

Cảnh LOT-2406 vẫn khớp: bán ngay dự kiến `14.000 × 1.200/1.000.000 − 7,8 = 9`; sau chờ `9.000 × 1.500/1.000.000 − 6,8 = 6,7`; trừ chi chìm 28 thành `−21,3`. Chênh 2,3 không phải tổn thất nhân quả đã đo. Final giữ giới hạn này. Các giá xử lý mới là giả định tác giả, không báo giá đã khảo sát.

**F007-IN-05 — PASS; đóng HOLD về chronology và claim tiền đều hơn.**

Locator: final §8; capacity các dòng Huyền; ledger `contract_scope`, Q4/2024 và Jan–May/2025.

Huyền đến tháng 10/2024; A1.000 trồng tháng Mười, giao tháng Giêng; B500 trồng tháng Mười Một, giao tháng Hai; C500 trồng tháng Mười Hai, giao tháng Ba. Đó là ba ô khác nhau. Cảnh giá tốt chuyển sang tháng Ba, sau hai lượt giao, nên không còn nén “vài lứa” vào một khoảng không xác định. Q4 không ghi doanh thu Huyền, phù hợp chưa giao lứa đầu.

Claim “tiền về đều hơn” đã được bỏ. Claim thay thế là biết lịch nhận/hạn trả, còn tiền phụ thuộc nghiệm thu và có khoản chờ. Hạn 14 ngày tương thích với mô tả này; không chứng minh thu đều hoặc thu đúng hạn thực tế. Không có ngày nghiệm thu/thu tiền chi tiết để kiểm từng chuyến.

Thu trừ chi vận hành tiền mặt Q4 là `99 − 99 = 0`; năm tháng sau `154 − 126 = 28`; trừ rút sống 20 làm tiền tăng 8. Các số này không xác định phần cải thiện do Huyền. Final không còn dùng chúng để khẳng định hợp đồng gây phục hồi. Không cần dựng subledger chi tiết chỉ để chứng minh một claim đã được bỏ.

**Phụ thuộc mới và giới hạn bàn giao.** Hai nhãn `peak_LOT2405` và tham chiếu LOT-2405 trong `no_harvest_decision.plot` còn cũ. `legacy_id` đã nối sang LOT-2406 nên chưa gây mâu thuẫn số học; nên đồng bộ nhãn hiện hành để tránh nối nhầm. Final §6 “được trồng sau lô vừa mất” nên làm rõ là xuống cây muộn hơn lô ấy, tránh cách hiểu trồng sau thiệt hại cuối tháng Sáu rồi thu ngay đầu tháng Bảy. Đây là điểm rõ nghĩa, chưa phải lỗi chronology đã xác nhận.

**NOT RUN:** xác thực nguồn gốc và nội dung nguyên bản S01–S09, giá lịch sử, kiểm chứng nông học/người thực hành, thanh khoản từng ngày, pháp lý đầy đủ và lợi nhuận sau công chủ. Không cấp xác nhận Astra/ultra/priority vì packet không có bằng chứng cấu hình chạy. Không còn material HOLD trong năm finding được giao; kết quả này không thay chấp nhận văn chương hoặc G5 của người dùng.