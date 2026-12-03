# Audit độc lập trên draft v1

Hoàn tất audit trong phạm vi được giao. PASS về số học và đối chiếu nội bộ mô phỏng; không phát hiện Critical được xác nhận. HOLD đối với kết luận tiền khả dụng/khả năng chi trả cuối truyện tại A3-HOLD-01, cần thu hẹp claim hoặc bổ sung căn cứ trước G4. Xác minh nguồn gốc và nghĩa vụ pháp lý thực: NOT RUN. Không xác nhận tính khả thi thị trường hoặc nghiệm thu của người dùng.

## Phạm vi và kết quả tính lại

- Auditor A3; execution identity n016-independent-integrity-1; author identity author. Đọc toàn bộ bảy văn bản được cung cấp; tự tính lại bằng Python chỉ đọc, không sửa tệp, tìm nguồn mới hoặc phân công tiếp.
- Hướng dẫn đã đọc: studio/core-identity.md — SHA256 d2d43562616d320af4002e888cf714dd4c8c12892e3e81ab689adb86d21834dc; standards/editorial-standard-v1.0.md — 28c30efbc9a01643eb83efe8f4f6ca9b1143ba63232237f5839ddd9f59b6b0c6; skills/narrative-integrity-audit/SKILL.md — 609c05eea4536498e43ac0040094ee5294e8911be5ea9119a12eaa13384ea303.
- Hồ sơ đã đọc: projects/FLAGSHIP-016/brief.md — SHA256 6c104ccda5e5fafdd1a81dc70e81976d288f1274708a5957e732fc94f6949e00; draft-v1.md — d791f7665b034d981c312e838e3e3d47cb1c25545fd60815c5b033bd2dbec39b; ledger.json — daf683612d98c8ba10afd131ad24af9bc8a8559bdc06b1f86557b27a6ca05887; research.md — a0931ed05d63903e157bb6a0f109bffb67dae8d33f39b2a27d698741d04c6af8. Hash là định danh do người dùng cung cấp, không phải kết quả băm lại tệp.
- PASS — Vốn mở cửa, đơn vị triệu đồng: 360 = 290 vốn quán + 70 dự phòng cá nhân. Cọc 30 + thiết bị 94 + sửa quán 52 + chi trước mở cửa 14 = 190; cộng hàng đầu kỳ 5 và tiền vận hành 95 = 290. Hai câu về 190 triệu và 95 triệu ở §2 khớp.
- PASS số học — Sản lượng tháng 01–12: 1.800; 2.100; 1.900; 2.400; 2.500; 1.900; 1.800; 2.000; 2.300; 2.500; 2.450; 2.600 ly. Tổng 26.250 ly/312 ngày mở cửa = 84,13 ly/ngày; tháng một 69,23, tháng mười hai 100. Mức 100/24 = 4,17 ly/chỗ/ngày chỉ là tỷ số, không phải số vòng bàn. Có khách mang đi nên không thấy mâu thuẫn trực tiếp với 24 chỗ; chưa có giờ phục vụ, phân bố đơn cao điểm hoặc thời gian pha để xác minh công suất thực.
- PASS — Tính doanh thu từng tháng bằng số ly × giá bình quân: 63; 73,5; 66,5; 84; 87,5; 68,4; 64,8; 72; 85,1; 92,5; 90,65; 96,2 triệu đồng. Tổng 944,15 triệu, khớp câu 'hơn chín trăm bốn mươi triệu' tại §8. Giá bình quân không xác minh được từng giá món; việc một món tăng 2.000 đồng và giá bình quân tháng sáu tăng 1.000 đồng không mâu thuẫn.
- PASS — Cả 12 dòng đều khớp: recipe_consumption = cups × recipe_cost; consumed = recipe_consumption + waste; purchases = consumed + inventory_close − inventory_open. Tổng dùng theo công thức 300,2 + hao hụt 28,3 = hàng tiêu dùng 328,5 triệu; hàng mua 329,5 triệu. Đồng nhất thức tồn kho: 5 + 329,5 − 328,5 = 6 triệu. Không trừ hàng tồn hoặc hao hụt hai lần.
- PASS — Tồn cuối tháng 01–12: 5; 5; 5; 5; 7; 15; 13; 9; 6; 6; 6; 6 triệu. Hàng mua tương ứng: 20,9; 24,05; 21,75; 28,2; 33; 34,3; 22,1; 22; 26,6; 32; 31,4; 33,2 triệu. Tồn đầu mỗi tháng nối đúng tồn cuối tháng trước.
- PASS — Tính lại cash_close = cash_open + revenue − purchases − paid_operating − reserve − draw − capex. Số dư cuối tháng 01–12: 91,1; 93,55; 91,3; 82,1; 83,6; 66,7; 58,4; 56,4; 61,9; 69,4; 75,65; 85,65 triệu. Tất cả khớp ledger và nối đúng số dư đầu tháng sau; đáy cuối tháng là 56,4 triệu vào tháng tám, không phải đáy tiền trong ngày.
- PASS — Chi vận hành năm: thuê 180 + ngân sách lao động 240 + điện nước 36 + khoản khác 60 = 516 triệu. Ngân sách lao động tăng từ 17 lên 21 triệu/tháng từ tháng tư, phù hợp việc tăng hỗ trợ. Đây là ngân sách mô phỏng, không xác nhận đủ nghĩa vụ lao động thực.
- PASS — §3: ví dụ 35.000 − 11.000 = 24.000 đồng trước hao hụt và các chi phí khác. Tháng ba: 66,5 − 21,75 − 40 − 2 = 2,75 triệu, thấp hơn khoản rút 5 triệu; tiền đệm bù 2,25 triệu. Ngưỡng 1.788 ly trong scene_checks khớp ceil((42.000.000 + 1.800.000)/24.500), chưa bao gồm khoản rút của chủ và không phải hòa vốn sau thuế thực.
- PASS — §4: máy xay bổ sung 12 triệu khớp capex tháng tư; tiền cuối tháng giảm 9,2 triệu. Thiết bị nguyên giá cuối năm 94 + 12 = 106 triệu. Mua thiết bị là chuyển tiền thành tài sản, không đồng nghĩa toàn bộ là chi phí tiêu dùng trong tháng.
- PASS trong mô hình — §5: 40 kg × 380.000 = 15,2 triệu, thuộc tổng hàng mua tháng sáu 34,3 triệu; phần mua khác 19,1 triệu. Tiền đầu tháng 83,6 triệu trừ riêng hóa đơn lô lớn còn 68,4 triệu theo phép kiểm giới hạn, không phải số dư giao dịch thực. Toàn bộ hàng mua và vận hành tháng sáu là 78,3 triệu, thấp hơn tiền đầu tháng 5,3 triệu; sau tách thêm dự trữ 2 triệu còn 3,3 triệu trước khoản rút cá nhân. Điều này hỗ trợ khả năng trả các hóa đơn vận hành đã mô hình hóa, không chứng minh mọi nghĩa vụ thuế hoặc mọi thời điểm chi.
- PASS — Tháng sáu giảm 16,9 triệu: 68,4 − 34,3 − 44 − 2 − 5 = −16,9. Trong đó tồn kho tăng 8 triệu; phần chênh theo hàng đã tiêu dùng là −8,9 triệu. Sản lượng giảm 24% so với tháng năm. Không có định lượng gram/ly hoặc sổ riêng từng lô nên chưa thể kiểm tra 40 kg đã bán, loại bỏ và còn lại bao nhiêu kg; không suy ra lượng đó từ tồn kho tính bằng tiền.
- PASS số dư, không xác nhận thuế — Cả năm: 95 + 944,15 − 329,5 − 516 − 24 − 72 − 12 = 85,65 triệu tiền vận hành. Dự trữ 24 triệu vẫn là tiền được tách riêng; tổng tiền ngân hàng mô hình là 109,65 triệu. Khoản 944,15 − 328,5 − 516 = 99,65 triệu chưa trừ thuế thực, khấu hao hoặc công chủ, không phải lợi nhuận kế toán hay lợi nhuận kinh tế đã xác định.
- PASS — Chủ rút 72 triệu để sinh hoạt; chi sống mô phỏng 96 = 72 + 24 triệu lấy từ dự phòng cá nhân; dự phòng còn 70 − 24 = 46 triệu. Không có khoản 24 triệu này góp ngược vào quán. Lương đối chứng 9 × 12 = 108 triệu chỉ đúng nếu tiếp tục giữ được công việc cũ. §8 không gọi 72 triệu là hoàn vốn hoặc lương đã hạch toán.
- PASS trong giả định giao dịch — Doanh thu thu trong kỳ; cuối năm phải thu khách hàng, phải trả thương mại, khách ứng trước và nợ ngân hàng đều bằng 0 theo mô hình. Các số 0 này không xóa nghĩa vụ thuế chưa xác định hoặc cam kết thuê tương lai. Không có khoản vay hoặc ứng trước được thêm để cứu dòng tiền.
- PASS — §8: cọc 30 triệu, thiết bị nguyên giá 106 triệu và sửa mặt bằng thuê 52 triệu không được coi là giá thanh lý. Còn 24 tháng × 15 triệu = 360 triệu tiền thuê danh nghĩa nếu tiếp tục hợp đồng, không phải toàn bộ khoản phải trả ngay. Tổng các khoản tiền, tồn kho, cọc và tài sản theo nguyên giá là 303,65 triệu, khớp 290 − 14 + 99,65 − 72; đồng nhất thức này chưa phản ánh khấu hao, thuế thực hoặc giá trị thu hồi.
- PASS về trình tự nội bộ — Chuẩn bị năm 2023, mở tháng một 2024, Tết rồi tháng ba, mua máy tháng tư, tăng bán tháng năm, mua lô lớn/thay giá tháng sáu, xử lý tồn tháng bảy, phục hồi tháng tám–chín và nhóm uống nhỏ tháng mười đều nối được ledger. Không thấy nhân vật viện dẫn báo cáo 2025 hoặc tài liệu 2026 như kiến thức đã biết trong năm 2024. Ngày bắt đầu thuê cụ thể và điều kiện chấm dứt không được cung cấp.
- NOT RUN — Xác minh nguồn gốc S01–S09, nội dung luật và hiệu lực áp dụng bằng văn bản gốc. Chỉ đối chiếu ranh giới sử dụng trong dossier: nguồn thương mại/phóng sự không thành mẫu thị trường; chỉ số cà phê nhân không thành báo giá hạt rang Đà Lạt; nguồn xuất bản sau kỳ truyện không thành kiến thức nhân vật. Các số tiền, lịch khách và giao dịch vẫn là SIMULATION; phép tính độc lập không biến đầu vào của tác giả thành dữ liệu thị trường.

## Material finding

### A3-HOLD-01

**id**: A3-HOLD-01

**severity**: Major

**confirmed**: False

**material_hold**: True

**affected**: ['draft']

**locator**: projects/FLAGSHIP-016/draft-v1.md, SHA256 d791f7665b034d981c312e838e3e3d47cb1c25545fd60815c5b033bd2dbec39b, §8: 'tiền có thể dùng cho quán còn hơn tám mươi lăm triệu' và 'Bạn không thiếu tiền ngay ngày mai'; đối chiếu ledger.json: definitions.reserve, closing.

**summary**: HOLD hẹp về kết luận tiền khả dụng và khả năng chi trả: ledger xác lập số dư 85,65 triệu sau một khoản tách riêng tùy định 24 triệu, nhưng chưa xác lập nghĩa vụ thuế thực hoặc thời điểm phải nộp.

**impact**: Nếu nghĩa vụ thuế chưa nộp vượt 24 triệu, phần vượt phải lấy từ tiền vận hành hoặc nguồn khác chưa có trong mô hình. Vì vậy số dư tính đúng chưa đủ chứng minh toàn bộ 85,65 triệu khả dụng hay khẳng định không thiếu tiền ở thời điểm kế tiếp. Đây là thiếu căn cứ cho kết luận, không phải bằng chứng quán thực sự thiếu tiền hoặc tính sai thuế.

**proposed_change**: Thu hẹp hai câu ngay tại §8: gọi 85,65 triệu là 'số dư tiền vận hành sau khi tách 24 triệu dự trữ', nêu phần thuế phải bổ sung nếu có còn làm giảm số dư; bỏ hoặc thay câu 'không thiếu tiền ngay ngày mai' bằng nhận định rằng sổ mô phỏng kết năm còn tiền đệm nhưng nghĩa vụ chưa chốt vẫn ảnh hưởng phần có thể sử dụng. Không cần mở rộng thành thẩm định toàn bộ pháp luật để thực hiện cách sửa này.

**verification**: Đọc lại đúng phiên bản sửa của §8 và các câu kết phụ thuộc: còn đúng 85,65 triệu số dư vận hành, 24 triệu dự trữ, không biến dự trữ thành thuế đã nộp hoặc đủ thuế, không giữ kết luận chi trả vô điều kiện. Nếu muốn giữ kết luận mạnh, cần bổ sung căn cứ xác định nghĩa vụ và lịch đến hạn trong đúng phạm vi rồi tính lại dòng tiền.

**limitation**: Bản thảo đã nhắc 'nghĩa vụ chưa chốt', 'chưa quyết toán' và chưa hoàn vốn; đây là phản chứng quan trọng chống cách đọc rằng tác giả cố tuyên bố lợi nhuận sau thuế. Tuy nhiên các cảnh báo đó chưa giới hạn rõ hai câu kết luận nêu trên. Không giả định mức thuế hay khẳng định khoản 24 triệu thiếu.

## Giới hạn

- Chỉ có văn bản và tóm tắt nguồn trong yêu cầu; không kiểm tra bản gốc, hóa đơn, hợp đồng, tài khoản hay hồ sơ thuế thực.
- Ledger theo tháng không xác lập mọi thời điểm thanh toán; không có dữ liệu đo công suất, số gram theo món, phân bổ từng lô hoặc giá thanh lý.
- Không có tư cách pháp lý/chuyên gia hành nghề được xác nhận; audit này kiểm tra tính nhất quán và giới hạn bằng chứng, không phải ý kiến tuân thủ hay tư vấn đầu tư.

Raw: [integrity-raw-1.json](integrity-raw-1.json). Không sửa raw sau khi tác giả thu hẹp claim; final có hậu kiểm riêng.
