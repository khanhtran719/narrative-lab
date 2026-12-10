# G4 — đối soát ba bản v2 đã được chọn

Ngày 10/12/2026, Asia/Ho_Chi_Minh. Baseline đối soát: `eadf629d311628863dd9558bd05b9cb5278c2793`. Owner giao: “Oke, hoàn tất đối soát G4 cho cả ba bản v2 rồi chuẩn bị bản nghiệm thu Phase 13 đi.” Đây là ủy quyền kiểm và chuẩn bị hồ sơ, chưa phải G5 hoặc nghiệm thu Phase 13.

**Kết quả: cả ba bản G4 PASS_IN_SCOPE — SELF_REVIEW.** Đã đọc toàn văn hiện hành, đối chiếu phần sửa và các phụ thuộc, nối với review độc lập của bản tiền nhiệm. Không phát hiện confirmed Critical hoặc material HOLD trong phạm vi chính văn và mô hình đã kiểm. Sáu Minor cũ có disposition ở dưới; không dùng điểm cũ làm điểm v2. [Receipt kiểm tra và snapshot](evidence/g4-reconciliation-verification.json) phân biệt kiểm cơ học với nhận định nội dung của coordinator.

| Bản hiện hành | Phạm vi đọc trong lượt này | SHA-256 chính văn | G4 |
|---|---|---|---|
|[B002-v2](editorial-revisions/B002-v2/script.md), bàn giao `c498660`|L1–112, toàn bản|`a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71`|PASS_IN_SCOPE|
|[C003-v2](editorial-revisions/C003-v2/script.md), bàn giao `4067e84`|L1–99, toàn bản|`58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742`|PASS_IN_SCOPE|
|[B001-v2](editorial-revisions/B001-v2/script.md), bàn giao `4067e84`|L1–95, toàn bản|`08c73f63428f46fef1bafcf178b4da8c7c1f3451146a7ffbf49ab94f8c303f53`|PASS_IN_SCOPE|

## Người kiểm, phương pháp và phạm vi

Coordinator hiện tại thực hiện S4, cùng vai trò đã biên tập các v2: **SELF_REVIEW**, không independent reviewer mới, không đổi vai để tự tạo G3. Áp dụng [S4](../../../skills/narrative-integrity-audit/SKILL.md), [EDR1/EDR4](../../../standards/editorial-standard-v1.0.md), [workflow G3–G5](../../../workflows/standard-writing-workflow-v1.0.md) và [CF-01–08](../../../benchmarks/script-quality-rubric.md). G4 được phép do coordinator hậu kiểm sau targeted revision; chỉ cần review mới khi sửa lớn làm nhận định cũ hết hiệu lực hoặc còn lỗi quan trọng cần xử lý.

Đã đọc ba script đầy đủ, brief từng truyện, ledger 002/003, dossier 001 và phần A001 chứa oracle máy xay; đọc các finding/S4 của review cũ, source-context kế thừa, disposition và sáu đề nghị AI advisory. Đã đối chiếu toàn bộ diff tiền nhiệm → v2. JSON receipt/lock được parse và đối chiếu hash; việc hash khớp không chứng minh reviewer đã hiểu đúng văn bản. Evidence về phạm vi đọc của reviewer là receipt tự báo cùng báo cáo thực có và execution exit 0 đã lưu, không xác thực lại danh tính/model phục vụ.

Phán quyết này áp dụng cho final integrity của ba **bản biên tập trong Phase 13**. Không ghi lại gate hay state của các dự án YT-EXP cũ, không dùng G4 của một final-script khác hash, không thay kết quả master đã nhận. G5 của ba v2 vẫn PENDING theo [quyết định chọn bản](owner-review.md).

## Tiền nhiệm được review và lý do tái sử dụng G3

| Bản | Chuỗi bằng chứng đã đối chiếu | Phần thay đổi và phụ thuộc đã kiểm lại |
|---|---|---|
|B002-v2|[B002](../rewrites/script-02/B-targeted.md) trùng byte V7335 trong [packet02](../rewrites/review-packets/set-02/V7335.md); [raw review02](../rewrites/review-02/Review.md) L21–62, [receipt](../rewrites/review-02/Receipt.json), [lock](../rewrites/review-02-lock.json), [execution](../rewrites/review-02-execution.json)|Chỉ C2 cũ L17–27 → mới L17–23 và C7 cũ L103–107 → mới L99–101. Động cơ giữ đội, quyền Duyên/Hương/Lợi, lịch chuyển, sửa lỗi và kết còn nguyên chức năng. Nén lời dẫn không đổi hợp đồng hay kết quả.|
|C003-v2|[C003](../rewrites/script-03/C-structural.md) trùng byte V6817 trong [packet03](../rewrites/review-packets/set-03/V6817.md); [raw review03](../rewrites/review-03/Review.md) L39–83, [receipt](../rewrites/review-03/Receipt.json), [lock](../rewrites/review-03-lock.json), [execution](../rewrites/review-03-execution.json)|Chỉ bốn đoạn L33,39,49,53. Kiểm chuỗi hai tối 2023, hồi về 2015, quyền biết tại L55/67/77, các lần giao quyền L65–85 và kết L89–99. Không đảo thứ tự cấu trúc, đổi chủ thể hay rút một tuyến.|
|B001-v2|[B001](../rewrites/script-01/B-targeted.md) trùng byte V2510 trong [packet01](../rewrites/review-packets/set-01/V2510.md); [raw review01](../rewrites/review-01/Review.md) L17–60, [receipt](../rewrites/review-01/Receipt.json), [lock](../rewrites/review-01-lock.json), [execution](../rewrites/review-01-execution.json)|Chỉ C5 cũ L61–73 → mới L61–67. Hai shop đúng brief; kiểm lại phép so máy xay, điều kiện kỹ thuật, cước đã chi và giới hạn môi trường, rồi nối sang điều kiện bán giày L69–83. Ngoài khối này nguyên byte.|

Cả ba receipt tiền nhiệm ghi full_read=true; 39 input entries và 15 output entries trong ba lock khớp hash tại lượt này. Đây là số mục kiểm, không phải 54 nguồn độc lập. Các raw review không báo Critical, Major hoặc material HOLD cho các bản được chọn trong phạm vi chính văn/oracle. [Selection cũ](../rewrites/selection-and-dispositions.md) và [red-team disposition](../council/final-red-team-disposition.md) giữ phản chứng và giới hạn.

**G3 tiền nhiệm đủ làm căn cứ cho targeted revision này**, cùng đối soát G4 mới dưới đây. Đây không phải G3 mới cho v2 hay chuyển điểm v1 sang v2. Phần sửa có rủi ro cụ thể (giảm chỗ nghỉ ở đoạn tiền; giảm chi tiết nghề; nêu thời gian trực tiếp hơn), nhưng sau đọc toàn văn không làm mất cơ chế/động cơ nền hoặc đổi phạm vi brief. Vì vậy chưa có căn cứ bắt buộc một fresh final review theo EDR1. Nhận định này là judgment của coordinator, không đồng thuận độc lập mới.

## B002-v2 — các claim và phụ thuộc trọng yếu

Oracle: [brief 002](../../../projects/YT-EXP-002/brief.md) L3–9; [ledger 002](../../../projects/YT-EXP-002/financial-simulation.md) L3–20. Đơn vị **triệu VND/một công trình hư cấu năm 2024**. Giá và thỏa thuận là SIMULATION; VERIFIED-arithmetic chỉ xác nhận phép tính từ mô hình.

| ID / CF | Locator v2 và điều cần kiểm | Đối chiếu, kết quả và giới hạn |
|---|---|---|
|G4-002-01 · CF02|L7–23,43,51: tiền có khác khoản phải trả|PASS: 120 vốn + 600 khách đã chuyển − 692 đã trả = 28. 64 công + 42 vật liệu = 106 đã phát sinh, chưa chi ở mốc thứ Năm. Thiếu 78 để trả cả hai hoặc 36 nếu chỉ trả công; không cộng 300 chưa về. Ledger L7–10,20.|
|G4-002-02 · CF02/03|L61–75,87–95: lời hẹn → tiền vào → trả|PASS: thứ Năm mới hẹn 80, thứ Sáu nhận rồi trả; 28 + 80 − 64 − 42 = 2. Thứ Hai nhận 300 − 80 = 220, số dư 222. Ledger L11–14; không dùng chênh cuối kỳ để chi trước.|
|G4-002-03 · CF02/08|L95,99–101: chênh, vốn, số dư|PASS: thu 600 + 80 + 220 + 240 + 82 = 1.222; trả 692 + 64 + 42 + 210 + 102 = 1.110; chênh 112 trước thuế/công quản lý. Số dư cuối 232 gồm 120 vốn cũ. Chi ghi nhận 692 + 106 + 266 + 46 cũng bằng 1.110; không cộng lần nữa 56 phải trả, 16 mái hoặc 10 sửa đã trong ledger L15–18. Chưa có lợi nhuận sau công chủ hay số dư thấp nhất từng ngày trong kỳ gộp.|
|G4-002-04 · CF03/05/06/07|L17–21 → L27–35,43–75 → L91,95,97,108–112|PASS nội tại: ký thứ Tư, biết dời thứ Năm, Duyên gọi bên tủ rồi tự quyết; mất lượt tủ có setup, Hương giữ hạn nhập, Lợi có quyền về/nhận việc khác. Lỗi thoát nước do đội chịu, khác phần mái thiếu giá/ranh giới; gạch máng tính trùng trước ký thêm. Không có nguồn tiền hoặc nhân lực xuất hiện vô cớ.|
|G4-002-05 · CF01/04/08|L3,19–23,27,73,95,99: fact/fiction và brief|PASS trong script: khoản giữ lại, sửa lỗi và thuế chưa tính là phạm vi thỏa thuận hư cấu; không gán tỷ lệ luật, thủ tục nghiệm thu bắt buộc hay tỷ suất ngành. [Source-context02](../rewrites/review-packets/set-02/source-context.md) L3–15 chỉ giữ bối cảnh/giới hạn nguồn; không dùng làm legal clearance.|

## C003-v2 — các claim và phụ thuộc trọng yếu

Oracle: [brief 003](../../../projects/YT-EXP-003/brief.md) L3–9; [sổ mô phỏng 003](../../../projects/YT-EXP-003/financial-simulation.md) L3–13; các đoạn liên kết trong chính văn. Tiền tính bằng **triệu VND/người/tháng được kể**, không ngoại suy tài sản chín năm.

| ID / CF | Locator v2 và điều cần kiểm | Đối chiếu, kết quả và giới hạn |
|---|---|---|
|G4-003-01 · CF02/06/08|L13–15,51,85: lựa chọn với rổ chi chưa đầy đủ|PASS: 7,2 − 1,5 = 5,7; 6,0 − 0,6 = 5,4 là hai số dư bộ phận khác rổ. Chênh 0,3 không xếp hạng tiết kiệm. 6,5 − khoảng 2 − 1 ≈ 3,5 trước chi khác; khoản định gửi 2 khác khoản đã gửi 1. Chỗ ở mẹ là hỗ trợ hiện vật, không giả giá thuê. Không đủ số để tính tiền ròng khi nhận việc 2024.|
|G4-003-02 · CF03|L5–11,21–39,45,55,65–89: chronology|PASS: 2015 chung ca → 2017 chia phòng → 2019 đổi vị thế → 2021 giảm ca/lập gia đình → 2023 lỡ hẹn sửa tem trước tối chỉ gửi ảnh → cuối 2023/đầu 2024 đơn nhãn, các lần thử → giữa/cuối 2024. “Tháng sau” của cuối 2023 không bị ép vào 2023. 2024 − 2015 = 9 năm; 2024 − 2017 = 7 năm.|
|G4-003-03 · CF03/05|L33–35,49,53,55,67,77,91: quyền biết|PASS: Mai không biết lời nhờ chưa gửi ở tối ảnh; khi lỡ hẹn sửa tem, Mai chưa biết hạn giao của Vân, Vân chưa biết cuộc kiểm của Mai. Biết sửa file không đồng nghĩa biết bản khách duyệt. Năm 2024 Mai mới biết học viên từng mua thêm sổ; không dùng thông tin tương lai để giải quyết việc cũ.|
|G4-003-04 · CF05/06/07|L49,53 → L59,65–85; L89–99|PASS: phiếu/bảng qua ca không tự thành tăng lương hoặc quyền dừng; nhận thêm khách sau các lần giao thành công. Mai thử hai tháng trước chốt trách nhiệm, tăng lương thấp hơn điều phối. Vân thương lượng hai chiều, chồng đổi một, một chiều gửi trễ từ tiền chung; mẹ giữ giờ tập. Đơn sổ có chờ báo giá/duyệt bìa trước lúc có sổ ở lớp; không tự xác minh giờ giao thứ Bảy.|
|G4-003-05 · CF01/04/08|L3,15,23,49,51,81–87: phạm vi nghề/đời sống|PASS trong script: không dùng mức lương, giảm đơn, thử mã hoặc lựa chọn hai phụ nữ làm kết luận về địa phương/giới/chuẩn kỹ thuật. [Source-context03](../rewrites/review-packets/set-03/source-context.md) L3–23 có giới hạn đại diện; scene mã in không tuyên bố đạt GS1 hay hướng dẫn chỉnh máy. Hai ngôi và kết mở giữ brief, chưa đo độ nghe.|

## B001-v2 — các claim và phụ thuộc trọng yếu

Oracle: [brief 001](../../../projects/YT-EXP-001/brief.md) L3–11; [dossier 001](../rewrites/script-01/Dossier.md) L32–42; số máy tại [A001](../rewrites/script-01/A-original.md) L61–69. **Không có financial-simulation.md riêng cho 001.** Không tạo ledger giả để bổ sung bằng chứng.

| ID / CF | Locator v2 và điều cần kiểm | Đối chiếu, kết quả và giới hạn |
|---|---|---|
|G4-001-01 · CF02/03/08|L7–25: hai giao dịch và trạng thái|PASS nội tại: COD chưa thu tiền giày nên không có khoản ấy để hoàn; Hạ đã trả tiền rồi được duyệt trả. Thời điểm hoàn tiền không xác định thời điểm kiểm kho. Cước theo hợp đồng của ca dựng, không chính sách chung.|
|G4-001-02 · CF03/05/06/07|L29–57,69–83,95: quyền quyết định và bán lại|PASS: Vinh kiểm/chụp, shop chọn mô tả, khách chấp nhận đúng tình trạng/giá/cước rồi shop rút khỏi lô, Vinh xuất đúng mã. Giữ hạn hai ngày và phương án lô nếu chưa có người mua. Người hỏi đầu không trở thành người mua sau; Hạ không biết diễn biến trong kho. Kết không xác nhận giày đã vừa.|
|G4-001-03 · CF02/06|L61–65: máy của shop khác, hai phương án|VERIFIED-arithmetic/PASS trong mô phỏng, **nghìn VND/một máy tại thời điểm chọn**: dự kiến 220 − 120 = 100 nếu bán được; 130 − 100 = 30 nghiêng về bán linh kiện. Cước quay về đã chi chung, không trừ hai lần. Không có giá vốn hoặc kết quả toàn vòng để gọi 100/130 là lãi. Chủ thể shop gia dụng đúng brief L7.|
|G4-001-04 · CF04/05/08|L61–67: kỹ thuật và môi trường|PASS trong giới hạn claim: Vinh chờ cơ sở kỹ thuật, phương án sửa còn yêu cầu thay/kiểm và mô tả đúng tình trạng. Không kết luận an toàn chỉ từ vết nứt, không hướng dẫn sửa. Tập kết chưa là tái chế; chưa biết nơi nhận/cách xử lý để suy tác động môi trường ròng.|
|G4-001-05 · CF01/02/04/07/08|L3,19–25,53,87–95: phí, chi cũ và kết|PASS: thu phí của kho khác lãi; bán lại không xóa chi cũ hoặc đảm bảo có lãi toàn vòng. Thêm số đo không thành tỷ lệ giảm trả đã đo. [Source-context01](../rewrites/review-packets/set-01/source-context.md) L3–27 chỉ cung cấp cơ chế có giới hạn. R09/R10 vẫn thiếu bằng chứng cho quyền pháp định; script không đưa quyền/thời hạn/phí luật cụ thể cần lấy chúng làm oracle.|

## Disposition hiện hành của findings và đề nghị biên tập

Các ID dưới đây giữ severity **Minor**, confirmed=true về dấu hiệu văn bản, material_hold=false như raw review. Việc giảm câu không tự xác minh đã hết khó nghe. Đây là disposition cho v2, không ghi đè bảng lịch sử.

| Finding / nguồn | Vị trí v2 | Disposition và phản chứng còn giữ |
|---|---|---|
|001 F01, review01 L23|L61–69|PARTIALLY_ADDRESSED / RESIDUAL_ACKNOWLEDGED: nhánh máy và môi trường ngắn hơn, vẫn phải rời đôi giày; giữ một đoạn giới hạn môi trường trước khi quay lại. Không tuyên bố đã hết mất mạch.|
|001 F02, review01 L24|L69|ACKNOWLEDGED_UNCHANGED: câu điều kiện chốt lô còn dài, giữ nguyên để không mất hạn, tình trạng, giá/cước và fallback. Nội dung điều kiện rõ trên chữ; tải nghe chưa đo.|
|002 S02-03, review02 L59|L31–35|ACKNOWLEDGED_UNCHANGED: giải thích hai hồ sơ vẫn lặp trước hành động rút tờ mái. Không thuộc C2/C7 đã giao; giữ nhu cầu phân biệt khoản đủ hồ sơ và mái thiếu giá/ranh giới.|
|002 S02-04, review02 L60|L99–101|REWORKED / RESIDUAL_ACKNOWLEDGED: rút quyết toán, giữ trang sổ và ảnh thứ Sáu; 112 và 120 nay cùng đoạn nên ít chỗ nghỉ hơn. Loại/kỳ/giới hạn tiền đạt đối soát; độ hiểu khi nghe chưa được chứng minh.|
|003 S03-04, review03 L78|L21,33,39|PARTIALLY_ADDRESSED / RESIDUAL_ACKNOWLEDGED: neo rõ 2015 trước chia phòng 2017 và tách hai tối 2023. Tuyến Vân vẫn đi dài trước Mai; không đổi cấu trúc để xóa trade-off hai góc nhìn.|
|003 S03-05, review03 L79|L77, phụ thuộc L33/55/65–75|ACKNOWLEDGED_UNCHANGED: đoạn thoại dày còn nguyên. Đọc trên chữ vẫn gắn được đêm lỡ hẹn và buổi nhà trẻ; hai người cùng nhận phần thiếu thông tin. Ngắt hơi/khả năng theo bằng tai NOT_RUN.|
|003 S03-01, review03 L75; [packaging disposition](../packaging-analysis/phase10-packaging-disposition.md)|Heading L1 và chronology L11/39/89|Giữ RESOLVED_IN_RECOMMENDATION_BY_EXISTING_ALTERNATIVE cho concept cũ; bản được chọn mang tên “Tấm ảnh Vân gửi thay cho một lời nhờ”. T003-1 vẫn HOLD_FOR_REWORDING_BEFORE_USE, không thuộc script được cấp G4. Không chấp nhận toàn bộ packaging theo việc chọn script.|

Sáu đề nghị [AI market-listener](market-listener-review/report.md) L44–49,76–81,108–113 đã có phần sửa tương ứng: B002 C2/C7; C003 mốc Mai và L49/53, bảo vệ L67–75/81–83; B001 máy/môi trường. HIGH/MEDIUM trong review này là ưu tiên biên tập, không severity Critical/Major. L33 của C003 bổ sung neo hai tối khi biên tập; không gán đề nghị này cho reviewer nếu raw không ghi.

Không có finding Critical/Major hoặc material HOLD mới được xác nhận trong lượt này. Các khoảng thiếu về luật/chính sách/ngành không được đổi thành đã xác minh: các kết luận đó không được đưa vào script hiện hành. Nếu dùng một claim bị thiếu nguồn hoặc title đang HOLD ở bước sau, phải kiểm lại trước khi dùng.

## Kết luận bàn giao và giới hạn

CF-01/04/08: PASS trong việc tách fact/fiction và phạm vi claim của từng script, không chứng nhận mọi nguồn ngoài repo. CF-02: PASS theo các oracle mô phỏng đã nêu. CF-03/05/06/07: PASS trong chuỗi sự kiện, quyền biết, động cơ và hệ quả đã đọc toàn văn. Không chấm lại rubric, không xác lập cải thiện chất lượng/CTR/retention từ việc ngắn hơn.

External source re-authentication, legal/technical sign-off, đối chiếu sao chép với corpus bên ngoài, đo thời lượng thực và human listening: NOT_RUN. Đây không phải công cụ phát hiện đạo văn hoặc xác nhận an toàn/pháp lý thực tế. Không bổ sung trích dẫn nguồn thật, số thị trường hay hướng dẫn kỹ thuật trong các đoạn v2; giới hạn này không được dùng để che một claim trọng yếu chưa kiểm trong script.

**G4: PASS_IN_SCOPE cho cả ba. G5: PENDING. Nghiệm thu Phase 13: DRAFT_AWAITING_OWNER_ACCEPTANCE.** Owner selection đã có; việc đã đọc và chấp nhận nội dung chưa được owner xác nhận. [Bản nghiệm thu dự thảo](acceptance-draft.md) tách hai quyết định, giữ audience SKIPPED_BY_OWNER / NOT_RUN, media NOT_RUN, Studio UNKNOWN và KEEP_CURRENT_SYSTEM. Không sửa script, baseline, receipt cũ hoặc mở production/publish/push.
