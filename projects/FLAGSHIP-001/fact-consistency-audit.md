# FLAGSHIP-001 — fact / consistency audit, v1

Ngày: 2026-11-29. Auditor: lượt `ai_engineer` độc lập với tác giả; biết đây là flagship và đã đọc hồ sơ phát triển được giao. Không blind, không human expert review, không field verification. Không đọc editorial critique để hình thành kết luận; không sửa draft hoặc hồ sơ khác.

**Disposition: HOLD để làm rõ hai trạng thái cục bộ A01/A02; chưa xác nhận critical failure nào.** Arithmetic, quyền quyết định và chuỗi nguyên nhân lớn khớp trong mô phỏng. HOLD không có nghĩa bằng chứng cho thấy nghề thực tế sai, cũng không được đổi thành PASS chỉ vì ledger có self-check. Author cần sửa mục tiêu hẹp rồi kiểm lại văn bản cuối. Báo cáo này không chấm tổng hai rubric và không là acceptance/publication approval.

## Artifact, locator và phương pháp

Đã đọc toàn bộ actual [draft-v1](draft-v1.md), [world model](world-model.yaml), [narrative ledger](narrative-ledger.yaml), [character bible](character-bible.md), [research dossier](research-dossier.md), [source register](source-register.md), [rubric gốc](../../benchmarks/script-quality-rubric.md) và charter/scope/methodology/Phase 01 plan. Chỉ dùng ledger làm đối chiếu; kiểm kết luận trên actual draft.

Locator `P001–P078`: đếm các block phân cách bằng dòng trống, bỏ heading; P001 là disclaimer, P002 bắt đầu “Chị Lan hỏi”, P078 bắt đầu “Một người bước vào”. Đây là locator của hash dưới đây; không áp nguyên số P cho revision khác. Với YAML dùng key/decision ID, với dossier dùng CLM-ID và heading.

SHA-256 lúc audit:

| Artifact | SHA-256 |
|---|---|
| draft-v1.md | `bc8e938f3405f8526d4672fa085ac342ef14f3ab91f832a7dd0d9da51f34a13f` |
| world-model.yaml | `3e07f2a422dc8eeb43ec07868e5973cfb1a09a5c1d3cfbc8584ebc9021e0baa8` |
| narrative-ledger.yaml | `9e3debf391a1b1518e25a1e9c4565cc67de6d0ff784f4652677560cb0db2ec56` |
| character-bible.md | `1b1ec38f7f71eb2378e85cee7542c62445dd1a60ffff87e795a639b2e8818220` |
| research-dossier.md | `43c913eb007c60222bd1b5dfba4f355e055749627b3664d48186a16523b32338` |
| source-register.md | `9980c8436e369d781a86bd482901b246aef27fbecc005d41a4e8061cf2d11e66` |

Checks đã thực hiện: đọc chéo thực văn; Python integer arithmetic từ các input trong draft; hash SHA-256; đếm `str.split()`; mở tám URL nguồn để xác nhận trang tồn tại, kiểm sâu hai claim hãng thực sự gợi ràng buộc của world model. Không có runtime hoặc test suite cần chạy cho prose.

## Tiền: replay từ actual draft

Mọi input dưới đây là **SIMULATION**; `VERIFIED` chỉ nói công thức cho hệ quả đúng của input đã đặt. Đơn vị tiền là VND; kỳ là ca Lan từ thứ Năm tới thứ Sáu, sau đó khoản thuê đến hạn thứ Hai. Không có mẫu số thị trường, thuế suất, doanh thu tháng hoặc vốn lịch sử được đặt.

| ID | Input và công thức | Kết quả / actual locator | Đối chiếu và giới hạn |
|---|---|---|---|
| M01 | Giá ca 1.600.000 − cọc 800.000 | Còn phải nhận nếu thành công: 800.000. P014–P018 | `accepted_quote`, D01. Phần này không thực thu vì Lan dừng. |
| M02 | 1.600.000 − linh kiện 1.100.000 − giao đi 50.000 | 450.000 trước công và chi phí tiệm. P018 | Khớp exact text; không được gọi là lợi nhuận ròng hoặc công của Hạnh. |
| M03 | Tiền dùng được đầu ca 2.500.000 − thuê dành sẵn 1.000.000 − phí buổi Thu 250.000 | 1.250.000 ngoài hai khoản dành sẵn. P033 | `opening_thursday`, `initial_state`. Một triệu là phần thuê còn phải trả kỳ này, không phải giá thuê tháng. |
| M04 | 2.500.000 + cọc 800.000 − linh kiện 1.100.000 − giao đi 50.000 | Tổng cash sau đặt: 2.150.000. P016/P018/P033 | D01 đúng; draft không cần nêu mọi subtotal nhưng không mâu thuẫn chúng. |
| M05 | 2.150.000 − thuê 1.000.000 − công buổi 250.000 | 900.000 ngoài hai khoản. P033 | Khớp chính con số trong text. |
| M06 | 900.000 − nghĩa vụ hoàn cọc 800.000 | 100.000 có thể dùng nếu bảo vệ cả thuê/công/cọc. P033/P073 | Cọc là cash kèm nghĩa vụ, không thu nhập. Cụm “tiền dùng được” ở đầu P033 là số dư gộp; các câu tiếp đã tách phần ràng buộc. |
| M07 | Giá nguồn hai 1.250.000 + giao 50.000 | Cần trả 1.300.000. P031/P034 | `alternative_friday`, D03. Nếu dùng cả 900.000 gồm cọc: thiếu 400.000; nếu bảo vệ cọc: thiếu 1.200.000. Dùng tiền thuê có thể lấp thiếu tiền nhưng không lấp thiếu thời gian. |
| M08 | 2.150.000 − công buổi Thu 250.000 | 1.900.000 sau Thu rời tiệm. P049 | D03; vẫn gồm thuê 1.000.000 + nghĩa vụ cọc 800.000 + 100.000 còn lại. Phí Thu là cả buổi, không có bằng chứng phân bổ toàn bộ cho riêng ca Lan. |
| M09 | 1.900.000 − hoàn Lan 800.000 | 1.100.000 cash; nghĩa vụ cọc 800.000 nhận − 800.000 hoàn = 0. P062/P067/P073 | `closing_after_friday`, D04. Doanh thu dịch vụ ca Lan = 0 theo điều kiện không phí kiểm ở P014. |
| M10 | 1.100.000 − phần thuê thứ Hai 1.000.000 | 100.000 cash. P077 | `monday_after_rent_payment`, D05 đúng, với giả định không có cash flow khác giữa các mốc. Text không cho thấy thu tiền ca khác. |
| M11 | Toàn đường tiền: 2.500.000 + 800.000 − 1.100.000 − 50.000 − 250.000 − 800.000 − 1.000.000 | 100.000 cuối thứ Hai. P016/P018/P033/P049/P067/P073/P077 | `cash_witness` đúng. Giảm cash 2.400.000 không đồng nhất lỗ ca hoặc lỗ tiệm. |
| M12 | Khoản yêu cầu hoàn linh kiện 1.100.000 chưa được kiểm/chấp thuận; phí giao đi 50.000 đã trả; giao trả thêm 0 theo thỏa thuận mô phỏng | Chưa cộng 1.100.000 vào cash; chưa kết luận chắc được hoàn hoặc chắc mất. P030/P034/P073/P075/P077 | Khớp world `supplier_terms`, `supplier_rejects_return`; trạng thái vật lý cần làm rõ A02. Không có khoản chuyển trả ẩn bị bỏ khỏi phép tính hiện tại. |

Sensitivity, không phải sự kiện đã xảy ra: nếu được hoàn sớm 1.100.000 thì cash tự do bảo vệ các nghĩa vụ tăng từ 100.000 lên 1.200.000, vẫn thiếu 100.000 để đặt món khác giá 1.300.000. Nếu Lan ứng nốt 800.000 thì phần cash ngoài thuê/công tăng từ 900.000 lên 1.700.000, nhưng nghĩa vụ hoàn cho khách nếu dừng tăng từ 800.000 lên 1.600.000; tiền tự do vẫn 100.000. P034 chỉ nghĩ đến phương án này, không thực hiện. Với báo giá khách giữ 1.600.000, chênh của món nguồn hai là 1.600.000 − 1.250.000 − 50.000 = 300.000 trước công/overhead và trước phí giao đi 50.000 đã mất của lần đầu; không được dùng 450.000 cũ cho phương án mới. Draft không làm phép đánh tráo ấy. Các nhánh này không đưa được hàng về trước 09:00 thứ Bảy, cũng không buộc Lan tiếp tục.

## Thời gian, thông tin, quyền và trạng thái

| ID | Actual evidence và oracle | Kết quả / counterevidence / giới hạn |
|---|---|---|
| T01 | P010/P019 nói mai có Thu; P022 ghi tối thứ Năm; P023 sáng nhận hàng; P052 nói trưa mai; P075 thứ Bảy; P077 thứ Hai | Lịch lớn dựng được: nhận thứ Năm, thử thứ Sáu, Thu đi rồi mới gọi Lan, trả ca chiều thứ Sáu, mở một mình thứ Bảy, trả thuê thứ Hai. D01 ghi 10:00–11:00, D02 ghi 08:00–10:00, D04 ghi 12:00 là độ chính xác do ledger đặt; actual không khóa đầy đủ các giờ đó. Không gọi phút/giờ này đã được text xác minh. |
| T02 | P019 tới 08:00; P022/P037 hẹn về 11:30; P049/P050 trả công rồi đi | 11:30 − 08:00 = 3 giờ 30 phút = 3,5 giờ có mặt tối đa theo lịch buổi. Chuỗi kiểm, gọi và nói chuyện không có thời lượng tối thiểu được đặt làm nó bất khả thi. Không đủ dữ liệu xác nhận năng suất nghề. Thu không quay lại cứu ca; chúc chuyển phòng và bữa ăn P074 không phải ca làm thêm. |
| T03 | P002/P006/P017: Lan cần trước 09:00; P031: sớm nhất trưa thứ Bảy; P052/P056 lặp đúng giới hạn | Trưa sau 09:00 nên không đủ target dù có tiền. Hạnh chỉ hứa cập nhật thứ Sáu, không hứa chắc sửa xong. Cuộc gọi sau Thu đi vẫn trong thứ Sáu; chậm báo sáng là lỗi giao tiếp được Lan nêu P053/P054, không là tác giả bỏ quên deadline. |
| T04 | P009/P011/P014–P017/P025/P028/P052/P068 | Hạnh nghi màn hình, biết phép thử không đạt sau khi làm; không biết nguyên nhân vật lý, không kết luận cả máy vô phương. Nhân vật không dùng kết quả thử trước khi có. Việc kiểm không nêu model/test/software và không có credentials không tự chứng minh bất khả thi; khả năng kỹ thuật cụ thể chưa được kiểm độc lập. |
| T05 | P019/P020/P022/P038–P048 | Hạnh đã biết việc mới nhưng hy vọng thay đổi lựa chọn; Thu có lịch riêng, mục tiêu học nghề, không muốn làm chủ. Hạnh quên một cuộc trao đổi rồi nhớ ra qua P048, không phải Thu giấu thông tin mà narrator đã biết. Đây là động cơ/nhận thức mô phỏng, không quy luật tâm lý phổ quát. |
| T06 | P009/P014/P015/P017/P059/P062/P067 | Lan quyết định đặt, dừng, nhận cọc; Hạnh không tự đặt nguồn hai hoặc tăng giá. Cam kết không sửa thì hoàn đủ được thực hiện. Quyền định đoạt tiền khách không bị thay bởi công sức Hạnh đã bỏ. |
| T07 | P023/P028/P032/P049/P066–P068 | Có setup giữ linh kiện gốc và thu xếp trả nguyên tình trạng; cuối ca khách nhận triệu chứng cũ, không có lời tuyên bố sửa xong. Text nói kết quả thử với món hàng đó chưa đạt, không xác nhận món hàng lỗi do nhà cung cấp hoặc lỗi màn hình là diagnosis cuối. Khả năng tháo/thử/trả thực tế với model cụ thể chưa verified. |
| T08 | P005/P009/P053/P063/P066/P071 | Chiếc mượn ở P009 thuộc người đi cùng; chiếc em gái ở P005 là khả năng tối thứ Sáu, tới P066 đã có vào hẹn 18:00 và P071 nói đã chuyển thứ cần dùng. Không đủ bằng chứng kết luận contradiction: có thể giao tối/đầu tối như đã nêu, hoặc Lan điều chỉnh được sau cuộc gọi. “Hỏi mượn ... được mấy hôm” ở P063 có cách hiểu mượn để dùng vài hôm, không bắt buộc là đã cầm máy vài ngày. Có thể sửa gọn nếu muốn tránh đa nghĩa. |

## Findings cần author xử lý

### A01 — HOLD, tri thức về cuộc hẹn xuất hiện sớm hơn setup

Actual P049: Hạnh nhờ Thu viết lại kiểm tra và nói “chiều khách tới”; nhưng P051 mới bắt đầu cuộc gọi, P057 Lan mới quyết định rút máy, P060/P061 mới hỏi và chốt sáu giờ. D04 cũng đặt quyết định này sau Thu rời tiệm. Nếu “chiều khách tới” là điều Hạnh đã biết thì thiếu nguồn thông tin trong actual text. Counterevidence: Hạnh có thể chỉ đang dự tính một lần khách tới; câu không bắt buộc chứng minh một lịch hẹn bí mật, và chưa có hành động quyết định nào dựa vào biết chính xác 18:00. Vì vậy không kết tội confirmed CF-03.

Sửa mục tiêu hẹp: đổi P049 thành một điều kiện/dự định như “khi trả máy, chị muốn nói đúng từng phần”, giữ cuộc gọi sau Thu đi và giữ quyền Lan quyết lúc nào tới. Không cần thêm một cuộc gọi trước đó vì sẽ làm yếu cảnh Lan phản ứng về việc chậm báo.

### A02 — HOLD, trạng thái vật lý hàng trả chưa rõ

P030 mới thỏa thuận nhận hàng về kiểm; P034 nói hàng trả về bên đầu “đang chờ kiểm”; P049 vẫn dặn cất riêng món hàng gửi trả; P064 gọi xác nhận nơi nhận; P073 nói “đang gửi kiểm”; P075 người bán “đã chờ nhận hàng trả”. Các câu có thể chỉ nói toàn bộ hồ sơ trả hàng đang chờ, không xác nhận nó đã tới nơi, nhưng cũng dễ đọc thành linh kiện vừa ở shop vừa đã về người bán. Ledger D02 chỉ cần khoản yêu cầu hoàn chưa thành cash, không yêu cầu giả một thời gian hoàn. Chưa đủ bằng chứng gán mâu thuẫn vật lý confirmed.

Sửa mục tiêu hẹp: chọn một chuỗi rõ (đã tách món hàng, chờ người nhận; đã giao trả; đã tới nơi chờ kiểm) và dùng đúng các từ ấy tại P034/P049/P064/P073/P075. Giữ không thu phí giao trả theo P030 và không có tiền về tới P077. Không cần thêm chi tiết thao tác/đơn vận chuyển.

### A03 — metadata nguồn và cách đếm độ dài, non-critical

- Source register SRC-06 ghi trang không hiện ngày xuất bản. Lần mở độc lập của auditor thấy heading “Ngày cập nhật gần nhất: 30-09-2026”, line 42 trên [trang Samsung](https://www.samsung.com/vn/support/mobile-devices/use-warranty-and-care-on-samsung-galaxy-devices/). Ngày cập nhật khác ngày xuất bản; nên bổ sung ngày cập nhật đã hiển thị thay vì để người đọc tưởng không có timestamp phiên bản nào. Không tác động kết quả ca sửa; không CF-01/04 của draft.
- Python `str.split()` xác nhận toàn file 3.649 đơn vị, gồm 4 của heading và 55 của disclaimer; bỏ heading còn 3.645, bỏ cả disclaimer còn 3.590. Estimator 200–240 đơn vị/phút cho phần kể 3.590 là khoảng 14,96–17,95 phút, không phải số đo đọc thật. Nếu gate 3.600–4.000 áp phần kể thì thiếu 10 đơn vị; nếu áp script gồm disclaimer thì nằm dải. Coordinator cần ghi đúng mẫu số và thống nhất với brief, không gọi toàn file 3.649 là riêng narration. Thêm câu làm rõ A01/A02 có thể xử lý đồng thời nhưng phải đếm lại final.

## Nguồn, fact/fiction và triage CF-01–08

P001 công khai nhân vật/sự kiện/giá là hư cấu, giới hạn tài liệu hãng trong chương trình riêng và phủ nhận đây là mặt bằng giá Việt Nam. Actual P002–P078 không phát biểu tên/model/policy hãng, quy định luật, tần suất lỗi/ngành hoặc mức lợi nhuận tiệm thật. Những lời về kinh nghiệm và khách của Hạnh là chi tiết trong thế giới đã gắn SIMULATION, không biến thành dữ liệu khảo sát. Không yêu cầu tạo nguồn thị trường giả cho giá hư cấu.

Ngày audit đã mở đủ SRC-01–08 qua URL trong register: cả tám trả đúng trang hãng tồn tại. Chỉ kiểm sâu hai claim trực tiếp gợi world: [Apple Service and Repair for iPhone](https://support.apple.com/en-vn/iphone/repair), heading “How do I get an estimate for repair?”, line 24: AASP đặt phí và ước tính sau inspection; [Google Get your device repaired](https://support.google.com/pixelphone/answer/13516446?hl=en), “Warranties & repair cost”, lines 152–161: partner inspection/estimate và approval khi tăng chi phí. Đây là **SOURCE** về chính workflow hãng, không xác minh cách mọi shop phải vận hành. Không kiểm độc lập toàn bộ paraphrase, legal terms, calibration hoặc security semantics của tám trang. Không dùng URL mở được để chứng minh mọi claim đúng.

| CF | Triage v1 | Bằng chứng, phản chứng và phạm vi |
|---|---|---|
| CF-01 Fabricated sources | PASS trong phạm vi sử dụng của draft | Tám URL tồn tại; hai claim gợi world được kiểm sâu như trên; không quote giả/nhân chứng/field result trong actual. Chưa full re-audit claim ledger của dossier. |
| CF-02 Contradictory financial data | PASS | M01–M12 replay actual; cash/cọc/phần thuê/phí buổi và chênh trước công nhất quán. Supplier claim chưa ghi thành cash/lãi. A02 là vị trí vật lý mơ hồ, không làm một khoản hoàn xuất hiện. |
| CF-03 Invalid chronology | HOLD | T01–T08 cho lịch lớn khả thi; A01/A02 cần điều kiện hóa/làm rõ trước khóa cuối. Không đủ căn cứ khẳng định critical chronology failure; cũng không tự bỏ qua bằng cách dẫn ledger. |
| CF-04 Unsupported factual claims | PASS cho actual fiction draft | Không tìm thấy direct real-world factual claim vật chất chưa support trong actual; P001 và lời có điều kiện P011/P028/P068 giữ giới hạn. Giá/giờ/return terms là mô phỏng. Realism ngành và kỹ thuật chưa được xác nhận ngoài thực tế, không bị gọi PASS technical accuracy. |
| CF-05 Major plot holes | PASS | Linh kiện gốc, quyền dừng, nguồn hai muộn và nghĩa vụ hoàn cọc có setup; máy/cọc được trả, khoản supplier mở. A01/A02 cục bộ chưa phá bước ngoặt hoặc kết quả. P065 “Hạnh làm, nhưng khách chọn...” hơi đa nghĩa; nên đổi thành “Hạnh có nhận việc ấy, nhưng...” hoặc câu tương đương để rõ không có giao dịch bị bỏ khỏi cash. Chưa có bằng chứng cho một khoản thu thực sự. |
| CF-06 Decisions without motivation | PASS | Hạnh hy vọng sửa/giữ cộng sự P013/P018–P022/P040; Thu muốn học/giờ/thu nhập dự kiến P039/P043/P046; Lan cần giờ/giữ ngân sách/quyền chọn P004–P008/P053–P063. Không phải ai cũng nhận giá trị “làm chủ” như Hạnh. |
| CF-07 Consequences without causes | PASS | Phép thử chưa đạt → không đủ điều kiện bàn giao → nguồn khác muộn và thiếu cash → Lan dừng; công/cọc/thuê được trả từ nguồn đã có, không có cứu vốn/khách thưởng ở ending. Tiệm tương lai/ca mới vẫn chưa biết kết quả. |
| CF-08 Misleading fact/fiction | PASS | Nhãn ở đầu actual, số tiền/sự kiện không được gọi là invoice/interview/observed data. Không claim retention hoặc kết quả khán giả. P077 giữ hoàn tiền là pending, không giả kết quả khảo sát/nghiên cứu. |

## Giới hạn và bàn giao

**Đã kiểm:** arithmetic mô phỏng; distinction cash/deposit liability/spread; chronology ở độ chính xác actual cho phép; scope/authority/motivation; parts/cọc đến ending; sự tồn tại nguồn và hai SOURCE claims dùng làm gợi ý. **Chưa kiểm:** model-specific technical feasibility của thử cảm ứng/giữ nguyên trạng khi trả; market quotes, wage/rent/parts availability/return customs tại Việt Nam; interviews/job sheets; security test; bất kỳ khả năng đại diện ngành; narration đo thật và audience response. Những gap này phù hợp việc giữ tác phẩm là fiction nghề, không được dùng report để quảng bá factual accuracy ngoài phạm vi.

Author nhận lại A01/A02 để sửa tối thiểu; coordinator xử lý metadata/count A03. Giữ bản audit v1 này, khóa hash revision mới và làm delta check trên actual final trước chuyển HOLD → PASS. Không thay kết luận v1 bằng lịch sử sửa sau đó, không cần viết lại plot hoặc mở scope kỹ thuật/sản xuất.

### Clarification lúc khóa audit v1

Coordinator xác nhận phép đếm đã định cho gate là `len(text.split())` toàn file, gồm heading/disclaimer. Vì vậy 3.649 **đạt gate độ dài đã định**; nhận xét phần kể 3.590 ở A03 chỉ làm rõ mẫu số estimator, không tạo một gate bắt buộc mới. Coordinator cũng báo đã bổ sung ngày cập nhật SRC-06 và correction note sau lượt audit; hash register trong bảng trên giữ nguyên phiên bản thực sự đã đọc, không bị thay thành hash sau sửa. A01/A02 vẫn HOLD chờ actual final delta check.
