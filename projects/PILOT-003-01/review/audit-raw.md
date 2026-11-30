**A3 — actor `pilot-audit`; tác giả `author`; không phải tự review.** Áp dụng skill `narrative-integrity-audit` được cung cấp. Đã đọc toàn bộ tám phần draft, native ledger và hồ sơ kèm theo; tính thủ công, không dùng công cụ, duyệt web, sửa canon hay delegation.

Phạm vi phiên bản, SHA256 **do người giao cung cấp, chưa tái băm**:

- `projects/PILOT-003-01/draft-v1.md`: `0c9262fc9938cfe56e5339f2bb1f838096b8a8b1c814c8c9058dd3592491a258`
- `projects/PILOT-003-01/ledger.json`: `c65f9fd6d5e46cf886887ac3eb83a21fcb9347e44b36ce857e20bc91c8dcd93d`

**Kết quả:** số học ledger khớp; có **hai material HOLD** về đối chiếu truyện–ledger và thời điểm tự trang trải đời sống. Chưa đủ căn cứ cho PASS toàn phạm vi. PASS dưới đây chỉ xác nhận phép tính hoặc tính nhất quán của SIMULATION, không xác nhận kinh doanh thực tế.

**Đối chiếu tiền từng kỳ.** Đơn vị: triệu đồng. Công thức: tiền đầu + thu sửa + thu hàng − chi vận hành − mua hàng − phụ liệu hàng − thiết bị − rút chủ.

|Kỳ / locator ledger|Phép tính tiền cuối kỳ|Cuối kỳ|Thay đổi lũy kế từ 14 sau setup|Kết quả|
|---|---|---:|---:|---|
|`periods[P1]`, 10–12/2023|14 + 36 − 26 − 12|12|−2|PASS|
|`periods[P2]`, 01–03/2024|12 + 54 − 30 − 16|20|+6|PASS|
|`periods[P3]`, 04–06/2024|20 + 51 + 2 − 30 − 6 − 1 − 16|20|+6|PASS|
|`periods[P4]`, 07–09/2024|20 + 48 + 3 − 29 − 17|25|+11|PASS|
|`periods[P5]`, 10–12/2024|25 + 45 − 31 − 4 − 17|18|+4|PASS|

Các số mở kỳ nối đúng số đóng kỳ trước. Tổng thu sửa = **234**; thu hàng = **5**; chi vận hành = **146**; mua hàng và phụ liệu = **7**; mua thêm thiết bị = **4**; rút chủ = **78**.

- Setup: **40 − 16 − 6 − 4 = 14**. Khoản 26 đã chi gồm thiết bị 16, setup không thu hồi 6 và cọc 4; không thể gọi toàn bộ 26 là chi phí mất hẳn.
- Thặng dư tiền trước setup, thiết bị và rút chủ: **234 + 5 − 146 − 6 − 1 = 86**. Chưa định giá công chủ hay khấu hao.
- Toàn kỳ: **14 + 86 − 4 − 78 = 18**; đối chiếu từ vốn đầu: **40 − 26 + 86 − 4 − 78 = 18**.
- Quỹ sống cuối kỳ: **20 + 78 − 81 = 17**. Đúng tổng kỳ, chưa chứng minh được phân bố theo tháng.

**Kiểm từng claim trọng yếu.** Locator draft dùng số phần và cụm chữ định vị; locator ledger dùng khóa dữ liệu. Oracle là phép tính độc lập trên đầu vào mô phỏng hoặc đối chiếu nội dung được cung cấp.

|Claim / locator|Status và bằng chứng|
|---|---|
|§3, “sáu mươi triệu… hai mươi… bốn mươi”|**PASS.** `initial_savings`, `owner_capital`, `personal_reserve_initial`: 60 = 40 + 20; không thấy dòng bơm quỹ sống vào tiệm trong ledger.|
|§3, “còn lại mười bốn triệu”; “gần hai phần ba”|**PASS.** `setup`: còn 14; đã dùng 26/40 = **65%**, phù hợp cách diễn đạt gần hai phần ba.|
|§4, “Ba tháng đầu, mỗi tháng… bốn triệu”|**PASS về tổng:** 3 × 4 = 12, khớp P1. Nhịp tháng 4–4–4 được draft đặt, ledger chỉ có tổng quý; chưa có oracle tháng độc lập.|
|§4, “Đến cuối tháng ba… không còn phải lấy thêm” từ quỹ sống|**HOLD — PIL-IN-02.** Tổng chi sống 81 không xác lập được mốc tháng 3/2024.|
|§5, “Ba món đầu tiên bán khá nhanh”|**HOLD — PIL-IN-01.** Chưa nối được ba món này với 40 món và các khoản thu/chi trong ledger.|
|§5–6, lô 40 món; mua 6, phụ liệu 1, thu 5; hết hàng tháng 9|**PASS cho riêng lô đã khai báo.** `inventory_experiment`: 12 + 28 = 40; 5 − 6 − 1 = **−2**. P3 còn 28 × 0,15 = **4,2** theo quy ước giá mua; P4 hết tồn. Không xác nhận đây là định giá tồn kho kế toán chuẩn.|
|§6, “Chưa có đồng nào trả cho những buổi…”|**PASS trong phạm vi lô hàng.** Thu bán không bù nổi mua hàng và phụ liệu. 80 giờ tại `unpaid_owner_hours` là đầu vào SIMULATION, không phải đo thời gian thực; các chi phí chung chưa phân bổ có thể làm kết quả lô thấp hơn.|
|§7, mua thiết bị 4 triệu cuối tháng 10|**PASS về phân loại và kỳ.** P5 có `equipment_purchase=4`; nguyên giá cuối = 16 + 4 = **20**. Ledger quý không xác minh riêng ngày thanh toán hoặc hiệu quả thiết bị.|
|§8, “Sau mười lăm tháng… bảy mươi tám triệu”|**PASS số học.** 10/2023–12/2024 gồm 15 tháng; 12 + 16 + 16 + 17 + 17 = **78**. Rút chủ không phải chi phí vận hành, cũng không tự chứng minh hoàn vốn.|
|§8, “Tiệm còn mười tám triệu”; thiết bị chưa biết giá bán; cọc còn ở chủ nhà|**PASS trên ledger khai báo; HOLD về tính đầy đủ của toàn truyện theo PIL-IN-01.** `closing`: tiền 18, thiết bị nguyên giá 20, cọc 4; không cộng thiết bị/cọc thành tiền sẵn dùng.|
|§8, “chưa lấy riêng lại khoản vốn”|**PASS về cách phân biệt.** `capital_return_explicit=0`; 78 là rút sống. Không suy rằng rút sống đồng nghĩa thu hồi vốn hoặc nguồn tiền rút luôn là lợi nhuận.|
|Lợi nhuận kế toán, lợi nhuận kinh tế, giá bán thiết bị|**HOLD nếu cần kết luận những đại lượng này.** Ledger để `null`, thiếu khấu hao/định giá công chủ/giá bán. Draft không tuyên bố các kết quả đó, nên không tạo blocker mới.|

**PIL-IN-01 — HOLD; severity: Major; confirmed: false; material_hold: true; affected=[draft,ledger].**

Bằng chứng: §4 kết bằng ý tìm đồ để bán; §5 kể “Ba món đầu tiên bán khá nhanh”, rồi kể mua lô 40 món tháng tư. §6 chốt thu 5 triệu cho lô 40 món. Trong ledger, P1/P2 không có thu hàng; toàn bộ mô hình hàng hóa chỉ khai báo mua 40, bán 12 + 28 và thu tổng 5 (`periods`, `inventory_experiment`, `claims.goods_revenue_total`).

Cách kể hiện tại gợi một đợt thử ba món trước lô lớn, nhưng chưa xác định chắc ba món nằm trong hay ngoài 40 món, bán kỳ nào và thu/chi bao nhiêu. Đây là khoảng trống đối chiếu trọng yếu, **chưa phải bằng chứng xác nhận thiếu một số tiền cụ thể**. Không được tự cho rằng ba món đã nằm trong 5 triệu hoặc gán vào doanh thu sửa.

Correction/recheck: tác giả cần chốt quan hệ hai nhóm. Nếu ba món thuộc lô 40, làm rõ thứ tự và mapping tới 12/28 món. Nếu là đợt riêng, bổ sung mua, phụ liệu, bán và kỳ tương ứng; hoặc bỏ claim. Sau disposition, kiểm lại số lượng, thu hàng, tiền từng kỳ và cuối kỳ trên **cả draft lẫn ledger phiên bản mới**. Không tự sửa tổng để giữ kết quả 18.

**PIL-IN-02 — HOLD; severity: Major; confirmed: false; material_hold: true; affected=[draft,ledger].**

Bằng chứng: §4 xác lập bước ngoặt cuối tháng 3 không cần lấy thêm quỹ sống. `closing.personal_living_spend=81`, `personal_reserve=17` chỉ cho biết thiếu ròng **3** trong cả 15 tháng; không có lịch chi sống hoặc chuyển quỹ theo tháng.

Phản chứng số học — **hai lịch SIMULATION minh họa, không phải giao dịch đã xảy ra**: chi sống P1–P5 bằng **15,16,16,17,17**, hoặc **13,18,16,17,17**, đều tổng 81 và đều kết thúc quỹ 17. Lịch đầu đặt thiếu hụt ở P1; lịch sau còn thiếu 2 ở P2, có thể rơi vào tháng ba. Do đó cùng tổng cuối kỳ không xác nhận được mốc kể trong draft.

Correction/recheck: nếu giữ bước ngoặt này, bổ sung lịch tối thiểu của chi sống, rút chủ và sử dụng quỹ quanh tháng ba; ghi rõ đó là giả định mô phỏng. Hoặc thu hẹp/bỏ claim về mốc thời gian. Kiểm lại khả năng trang trải đúng thời điểm, tổng 81 và quỹ cuối 17. Tổng rút quý tăng cũng chưa chứng minh nhịp rút “đều hơn” ở §8.

**Niên biểu và cơ chế nghề.**

- **PASS trong phạm vi văn bản:** học từ hè 2022 đến 9/2023; nghỉ xưởng rồi mở tháng 10/2023; lô hàng 4–9/2024; Vy báo thay đổi cuối tháng 9, giảm giờ tháng 10, dọn tháng 12. Không phát hiện nhân vật biết trước thông tin tương lai. Nút ba món vẫn theo PIL-IN-01.
- **PASS về giới hạn diễn giải:** chuyện không khẳng định khách chuyển chỗ chắc chắn quay lại, địa điểm đông chắc chắn sinh lời, hay mất khách có một nguyên nhân đã được đo. §7 còn nêu sự không chắc chắn giữa shop vắng và thời gian dành cho hàng cũ. Ledger không chứng minh quan hệ nhân quả hay năng suất.
- **NOT RUN — xác minh nguồn gốc:** S1–S8 là hồ sơ truy cập và paraphrase do `author` cung cấp. Tôi không mở bài/PDF, không xác nhận nguyên văn, metadata, tám xuất xứ độc lập hay tính đầy đủ của locators. Các cảnh gấu quần (§2; S5), ghép khóa (§6; S6), kiểm máy (§3; S7) phù hợp hướng mô tả trong packet, nhưng chưa được tôi xác minh bằng tài liệu gốc hay practitioner review.
- **NOT RUN — pháp luật/compliance:** §3 chỉ kể hành động đăng ký hộ kinh doanh của nhân vật; thời điểm không mâu thuẫn với phạm vi S8 tác giả khai báo. Không xác nhận điều kiện áp dụng, tỷ lệ, thủ tục hay đủ mọi nghĩa vụ. Draft không đưa các kết luận đó, nên không tạo HOLD pháp lý mới từ những claim vắng mặt.
- **NOT RUN — thanh khoản ngày, giá thị trường, công suất thực tế:** tiền cuối quý dương không chứng minh thanh toán được mọi ngày. Không thấy claim khả năng trả tiền theo hạn cụ thể cần thêm blocker riêng.

Kiểm toán A3 đã hoàn tất trong phạm vi được giao, với **hai material HOLD và không có sai số cộng/trừ được xác nhận trong ledger**. Coordinator cần giữ các HOLD để disposition và recheck; kết quả này không cấp G4 hay thay thế human acceptance G5.