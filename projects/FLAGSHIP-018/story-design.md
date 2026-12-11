# FLAGSHIP-018 — Những chiếc ghế phải quay về

Ngày 11/12/2026. **S2 concept/story architecture, không phải full script.** Tác giả/coordinator tự thực hiện và tự đối soát. Đầu vào: [brief v2](brief-v2.json), [research v6](research-v6.md), [G1 v6](evidence/g1-r2.1-v6.json). G1 đã được CLI xác nhận PASS trước khi tạo kiến trúc; stage architecture từ revision39. KEEP_CURRENT_SYSTEM, không reviewer/YCIEL hoặc R2.2.

## Hướng được chọn và content promise

**CONTINUE_CURRENT_CONCEPT**, lấy **B — lời hẹn và năng lực phục vụ** làm trục. Hành trình đổi vai là đường phát triển con người; vốn/mua đồ chỉ xuất hiện ở lựa chọn có tác dụng. Không ghép ba hướng thành ba bài giảng.

**Câu hỏi trung tâm:** khi cùng một kho đồ phải phục vụ nhiều cuộc hẹn, Minh có thể nhận thêm một phần việc mà vẫn đưa đủ đồ đúng tình trạng đến người đã được hứa trước, rồi trả đúng đồ thuê bù về chủ của nó không?

Nút quyết định: kho có240ghế/24bàn. Đơn A tăng từ180/18 lên260/26, còn B160/16 đã nhận cho sáng hôm sau. Nếu chỉ nhìn tổng sở hữu, A thiếu20ghế/2bàn. Nhưng thuê đúng phần thiếu sẽ dùng hết đồ sạch của kho cho A; không đủ thời gian xử lý160ghế/16bàn trả về cho B. **Thuê bù80ghế/8bàn** giữ lại60/6 đã sẵn sàng, giảm phần cần xử lý gấp xuống100/10. Đồ thuê bù có lịch phải trả riêng, không trở thành tài sản của Minh. Tất cả số/timing này là SIMULATION được kiểm trong [economic-model.json](economic-model.json), không định mức ngành.

Người nghe giả định là người Việt phổ thông tò mò về một nghề tưởng chỉ là mua đồ rồi cho thuê. Trải nghiệm mong muốn: thấy niềm vui làm tốt một việc quen, áp lực khi chính mình phải chốt lời hẹn, và sự nhẹ nhõm có giới hạn khi một vòng giao–trả được khép lại. Đây là mục tiêu sáng tác, chưa đo người nghe.

Lời hứa nội dung là theo một người có nghề học cách quản lý những gì chưa nhìn thấy trong một kho đầy ghế: tình trạng, quyền sở hữu, giờ của người khác và công để đồ quay vòng. Truyện cho thấy vì sao một đơn thêm không tự biến thành phần tiền đáng kể cho chủ. Không hứa công thức kinh doanh, giá thị trường2024, toàn cảnh ngành, doanh nghiệp thành công hoặc bài học “luôn từ chối tăng trưởng”.

Hai hướng đã cân nhắc đủ để chọn: A thuần hoàn vốn cần dữ liệu nhu cầu/tuổi thọ và dễ kéo thành phép tính đầu tư; C thuần đổi vai dễ dùng được cho bất kỳ nghề nào. Hướng B với tồn kho chia lô, đồ thuộc hai chủ và hai lần bàn giao có cơ chế cụ thể hơn. Không tạo ba concept hoàn chỉnh.

## Nhân vật và quyền quyết định

Mọi người/quan hệ dưới đây đều hư cấu. Minh32tuổi, sáu năm giao nhận, vùng ven Biên Hòa trong2024 là giả định từ brief. Bàn/ghế không bọc, không đồ phủ/rạp/điện/âm thanh/catering. Không lấy thời gian khô của vải trong S17 để gây thiếu ghế nhựa.

|Nhân vật|Muốn gì, biết gì, quyền và giới hạn|
|---|---|
|Minh|Biết kiểm/đếm, đọc điểm giao, phối hợp bốc xếp; muốn kho nuôi nghề dài hạn và đội nhỏ làm trọn vòng khi mình vắng. Ban đầu tưởng số đồ sở hữu và kinh nghiệm chạy việc cho phép nhận linh hoạt. Chưa từng chịu toàn bộ giờ xử lý, điều khoản đối tác và chi phí của lời đồng ý. Có quyền chốt giá/lịch trong phạm vi khách chấp nhận; không có quyền đổi lời hẹn B, giữ đồ Liên lâu hơn hay coi công ngoài giờ là miễn phí.|
|Tuấn, người làm kho theo lịch trả công|Muốn phần việc và giờ kết thúc rõ, có thể tự chốt lô đạt điều kiện thay vì gọi Minh cho mọi món. Biết tình trạng khi trực tiếp kiểm, không biết trước đồ trả về sẽ ra sao. Có quyền báo chưa sẵn sàng; không tự đổi hợp đồng khách. Không là nhân vật chỉ phát biểu bài học đúng lúc.|
|Nga, phụ việc có lịch đã xác nhận|Nhận những ca cụ thể; lịch khác khiến không thể gọi bất cứ lúc nào. Có kinh nghiệm với phần việc đã được hướng dẫn, không tự nhận kỹ thuật sửa hoặc gánh lỗi của chủ. Mô hình trả đủ10giờ, không lao động vô hình.|
|Chị Diễm, người đặt và trả tiền cho A|Muốn thêm chỗ ngồi để các phần gặp mặt gia đình không phải tách ra; có giới hạn tiền và quyền từ chối báo giá bổ sung. Người nhà được chỉ định cùng nhận/đếm; quyền đại diện là thỏa thuận hư cấu, không kết luận pháp luật. Đồng ý bổ sung sau khi thấy đầy đủ phạm vi/giá, không bị gán lỗi vì có nhu cầu mới.|
|Anh Hòa, người tổ chức B|Cần đồ trước10:30 để buổi gặp bắt đầu11:00. Có người nhận thay đã chốt. Có thể chọn đơn vị khác ở lần sau, không phải cứu Minh bằng việc đổi giờ. Không sửa hợp đồng cũ chỉ vì A lớn hơn.|
|Liên, chủ cơ sở cho thuê khác|Muốn có một giao dịch thuê bù minh bạch; còn phục vụ lịch riêng sau14:00Chủ nhật. Xác nhận đúng loại/số đồ và mốc trả trước khi Minh nhận phần thêm. Không phải kho dự phòng vô hạn, không nhân vật phản diện hoặc nhà tài trợ.|

Minh học từ quan sát công thật, các lần tự báo thiếu phạm vi và đối chiếu lời hẹn; không được đọc phần mềm/tài liệu2026 trong thế giới2024. Các tài liệu hậu kỳ chỉ giúp tác giả hiểu cơ chế. Giá và cách ghi phiếu là giả định của truyện, không phát biểu lịch sử công nghệ.

Không thêm bệnh tật, thiên tai, gian lận hoặc tranh chấp cọc làm động cơ. Đời sống hiện qua việc ca giao đã xong nhưng việc của chủ còn lại, lịch trả công, thời gian tập giao lại trách nhiệm. Không dựng cả gia đình như lao động miễn phí hoặc ép mâu thuẫn gia đình để tăng cảm xúc.

## Những thay đổi phải có hệ quả

|Trước|Lựa chọn/nhận biết|Sau và phần không được xóa|
|---|---|---|
|Người giỏi giao nhận hết một lượt là có thể bàn giao ca.|Minh nhận cả công chuẩn bị lại, hỏi rõ những phần giao/lắp/thu hồi trong báo giá.|Có một công việc của mình, đồng thời có những giờ không nhìn thấy trong giá từng ghế. Không biến sáu năm kinh nghiệm thành vô dụng.|
|Kho có đồ và có khách quay lại; vài lần xoay sát giờ vẫn chạy được.|Đếm giờ xử lý ở hai lượt hư cấu, thừa nhận phải trả công cả việc không giao trước mắt khách.|Thử sắp riêng hàng chờ xử lý/hàng sẵn sàng và giao quyền báo chưa đạt cho Tuấn. Chưa coi quy trình mới chắc chắn hoạt động.|
|A và B ban đầu đều phục vụ được; A xin thêm.|So các phương án bằng đồ còn sạch và thời gian, thương lượng báo giá bổ sung trước xác nhận.|Chọn thuê bù nhiều hơn số thiếu; giữ khả năng phục vụ B nhưng thêm chi phí và nghĩa vụ trả Liên. Nếu A không chấp nhận giá, phương án cũ vẫn còn, không bị ép cứu doanh nghiệp.|
|Ba người nhận hàng A về, chưa biết tình trạng đủ dùng.|Cách ly12ghế/1bàn cần kiểm thêm; ưu tiên100/10 thuộc kho để bổ sung B, rồi xử lý riêng lô Liên.|B đủ160/16; lô thuê bù về đúng chủ trước hạn. Đồ cách ly không tự khỏi và phải trả chi phí sửa/kiểm tiếp. Không quy lỗi cho khách khi chưa rõ nguyên nhân.|
|Doanh thu thêm trông lớn.|Đối chiếu thuê bù, hai chiều xe, công trả tiền và công Minh.|Phần thêm chỉ còn100.000đ sau giá trị công chủ giả định, trước overhead/vốn. Đây không là lời khuyên từ chối: quyết định có cái được nhỏ và chi phí thật. Không tuyên bố toàn kho có lãi năm.|
|Minh luôn có mặt để ra quyết định cuối cùng.|Tập giao một vòng công việc vừa sức cho Tuấn, giữ ranh giới phải báo lại và lịch đã xác nhận.|Cuối năm một lượt hoàn tất khi Minh không đứng ở mọi chỗ. Đội chưa tự vận hành mọi tình huống; tham vọng vẫn còn, đã có một biểu hiện nhỏ kiểm được trong thế giới hư cấu.|

## Kiến trúc tám chặng

Đây là chức năng chương và chuỗi nhân quả, không narration hoặc storyboard. Ngôi hai theo Minh; không đọc suy nghĩ người khác. Tháng dùng để tạo cảm giác thời gian, không để khẳng định mùa vụ thực ở Đồng Nai.

|Chặng / thời gian / ngân sách chữ dự kiến|Mục tiêu, trạng thái và thông tin mới|Quyết định → hệ quả → liên kết|Dependency / điều giữ lại|
|---|---|---|---|
|C1. Sau khi tiệc hết — tháng2; ~700 đơn vị|Mở bằng lô đầu tiên trở về kho: khách đã có đủ đồ, nhưng việc chưa xong. Minh có năng lực kiểm đếm; đây là lần anh giữ trách nhiệm cả trước và sau chuyến.|Phân loại những thứ phải làm tiếp và trả công nốt thay vì coi lượt đã giao là kết thúc. Đặt tham vọng xây một đội nhỏ làm trọn vòng.|F01/F05/F08/F22; bối cảnh/nhân vật SIMULATION. Không mở bằng ông chủ cũ từ chối một đơn rồi giải bài học cuối truyện.|
|C2. Người mua những phần khác nhau — tháng3–5; ~800|Một vài lượt thuận lợi cho thấy công việc đáng làm. Có khách chỉ lấy đồ ở kho, có người cần đưa vào đúng chỗ; một người chọn nơi khác vì giá/phạm vi.|Minh tách báo giá, hỏi người nhận và mốc thu hồi. Được khách quay lại nhưng mất một cơ hội giá thấp; không lấy tổng doanh thu làm thu nhập chủ.|F07/F15/F16/F23. Khách từ chối là người có lựa chọn, không phản chứng bịa về thị trường chung.|
|C3. Phần việc còn lại trong kho — tháng6–8; ~750|Một lượt hư cấu bị báo thiếu phần công chuẩn bị: Minh/Tuấn phải ở lại dù vận chuyển đã xong. Không tai nạn, không phá sản. Hai lần theo dõi công sau đó giúp đặt giả định xử lý cho kế hoạch tháng9.|Chọn dành chỗ cho hàng chờ kiểm, trả công rõ và thử trao quyền Tuấn báo chưa sẵn sàng. Kho chốt quy mô mô phỏng240/24; không kể như tăng trưởng tự động hoặc đã hoàn vốn.|F18/F21/F22. Thời gian2phút/ghế,5phút/bàn là giả định công việc trong truyện, không định mức nguồn. Khoảng lặng làm việc cùng nhau cần giữ để thấy quyền thay đổi.|
|C4. Thiếu hai mươi hay thiếu một buổi sáng? — 12–13/9; ~900|A180/18 và B160/16 đã nhận. A muốn thêm80/8. Phép đếm tổng cho thiếu20/2; kế hoạch xử lý sángChủ nhật lại cho thấy B sẽ thiếu đồ đạt điều kiện dù ghế đã về.|Minh chưa hứa phần thêm; kiểm lịch ba người và hỏi Liên đúng mẫu/giờ. Các lựa chọn thật sự mở ra: thuê20, thuê80, mua, không nhận bổ sung, đổi giờ nếu B đồng ý.|M01 orders/alternatives/W1; F03/F10/F17/F24. B không đồng ý đổi giờ vì sự kiện có lịch riêng; không tự rút lời hẹn cũ.|
|C5. Nhận thêm bằng một phần kho để lại — 13–14/9; ~1.150|Liên có80/8 phù hợp nhưng cần nhận lại trước14:00Chủ nhật. Mua thêm19,6triệu là phương án vốn, chưa có đủ nhu cầu lặp để khẳng định tốt hơn. Báo giá bổ sung2,4triệu cần Diễm chọn.|Chốt thuê80/8, giữ60/6 của mình sạch cho B. A chấp nhận giá bổ sung; trả phí/cọc đối tác và phân lô thuộc hai chủ. Cái được là giữ được hai lời hẹn; cái mất là biên phần thêm mỏng và thêm một tuyến trả.|M01 subrental/cash_events/incremental_A_addition. Không kể số cọc thành doanh thu; không giấu việc phương án từ chối phần thêm vẫn khả thi.|
|C6. Hai chuyến rời kho — sáng15/9; ~1.000|A trả về theo giờ đã chốt. Tình trạng chỉ biết khi kiểm:12ghế/1bàn của kho cách ly; lô Liên còn nguyên. Ba người có cửa sổ270người-phút để làm250người-phút việc cần cho B.|Ưu tiên100/10 của kho; cùng60/6 sẵn sàng tạo160/16 cho B. Sau khi xe B rời10:00, xử lý/trả80/8 của Liên, nhận lại12:30. Không lấy ghế đang cách ly, không dùng đồ Liên cho B, không cứu bằng làm xuyên đêm.|M01 I2–I7, W1/W1-load/W2; F18/F21/F23.12ghế hỏng không gây đúng một phép thiếu thuận tiện: còn68ghế thuộc kho chờ xử lý. Nút thắt là thời gian và thứ tự, không tổng tài sản.|
|C7. Phần tiền không giống phần ghế — 16–17/9; ~750|B trả về, còn cả việc trong kho sau hai sự kiện. Hai khoản cọc khách hoàn đủ; cọc đối tác đã nhận lại. Sửa/kiểm phần cách ly tiếp tục tới thứBa.|Khép vòng vật chất và chi phí, đặt khoản thêm2,4triệu cạnh phần còn100nghìn theo mô hình công chủ. Dùng ít số; dossier giữ toàn bảng. Không khép sổ cả năm hoặc so lương cũ.|M01 I8–I10/W3/W4/cash_events/summary; F19/F20. Doanh thu12,6triệu, contribution tiền5,68triệu chưa trừ overhead/vốn; không gọi đây là lợi nhuận ròng.|
|C8. Người khép một vòng — tháng10–12; ~650|Minh giữ quy mô trong phạm vi kể, tiếp tục các lượt vừa sức; thử để Tuấn tự kiểm/khép một lô với quyền báo lại rõ. Không claim tăng doanh số, thay thế chủ hoàn toàn hay đủ nuôi cả đội quanh năm.|Kết bằng một lượt bàn giao hoàn tất: đồ của khách kế tiếp ở khu sẵn sàng, đồ thuê bù được trả đúng người, phần chưa đạt vẫn được để riêng. Minh có thể đến sau một bước mà công việc không bị bỏ trống.|F06/F18/F23; nhân vật/quá trình thử là SIMULATION. Không kết bằng điện thoại hỏi đơn mới, tuyên bố “luôn nói không”, recap tài chính năm hoặc quyết định mua chưa ký.|

Điểm căng là phải chọn trước khi biết chắc từng món trở về thế nào, với một kế hoạch có dư địa hữu hạn. Không có diễn biến mọi thứ đều hỏng đúng lúc. Rủi ro trình bày quá thuận phải được xử lý bằng thương lượng, công việc cụ thể và giá của quyết định, không thêm một tai nạn để cứu kịch tính.

## Mô phỏng: điều gì đã được chọn, điều gì chưa được chứng minh

[M01](economic-model.json) mô hình một cửa sổ12–17/9/2024; không phải sổ sách năm. Tồn tiền đầu20triệu là balance hư cấu nhập vào cửa sổ, không kết luận về vốn đã thu hồi.240ghế/24bàn sở hữu được bảo toàn qua trạng thái;80/8 thuê bù tách quyền sở hữu và trả đủ.12/1 cách ly không ra đơn B; kiểm lại sau sửa mới trở về sẵn sàng. Không hướng dẫn sửa kỹ thuật. Xe và đội bốc xếp tại điểm khách nằm trong chi phí dịch vụ thuê; ba người của kho ở kho suốt cửa sổ sáng15/9, không vừa giao B vừa xử lý lô Liên. Khách nhận đồ xếp gọn tại điểm tiếp cận đã thỏa thuận, không có công bày tiệc miễn phí. Ngày17/9 mỗi người có hai khối làm việc09–11h và13–15h, nghỉ giữa hai khối; giờ công đã tính đủ. Hoàn cọc A lúc13:05 sau cửa sổ xử lý, B được kiểm/đếm xong08:30 ngày16/9. Đây đều là giả định lịch trong M01, không định mức hoặc điều kiện pháp lý ngành.

|So sánh|Kết quả mô hình và giới hạn|
|---|---|
|Thuê đúng20/2 thiếu về tổng|B cần400người-phút trong cửa sổ270: thiếu130. Có thêm hai người đã xác nhận hoặc B đổi lịch thì kết quả có thể khác; không gọi phương án này luôn sai.|
|Thuê80/8, giữ60/6 sạch|B cần250/270người-phút.20người-phút đệm nhỏ; năng suất xấu hơn đáng kể sẽ không đạt. Không hứa luôn xoay được trong90phút.|
|Mua80/8|Chi đầu tư giả định19,6triệu; không phải chi phí vận hành một lượt. Chưa model vòng đời/nhu cầu/chi phí vốn nên không tính số lượt “chắc chắn hoàn vốn”.|
|Nhận phần thêm|2,4triệu doanh thu bổ sung −2,18triệu chi tiền tăng thêm =220nghìn; trừ120nghìn giá trị2giờ công Minh còn100nghìn trước overhead/vốn. Con số nhỏ vẫn có thể chấp nhận theo mục tiêu riêng, không đạo lý ngành.|
|Hai đơn trong cửa sổ|12,6triệu doanh thu dịch vụ hoàn thành −6,92triệu chi tiền =5,68triệu; trừ1,44triệu giá trị24giờ công Minh còn4,24triệu trước overhead/vốn. Số dư tiền cuối25,68triệu không là tiền chủ được rút hết.|

Lương/công, xe, vật tư, sửa, điều kiện hoàn cọc đều là giả định. Nguồn chỉ hỗ trợ phân loại và cơ chế. Không sử dụng giá của Naifood/VietPower/Cưới Hỏi24H làm giá2024 hoặc dùng chênh gói làm chi phí. Không có kết luận luật, thuế, miễn nghĩa vụ, chế tài cọc hoặc compliance. Nếu R2.2 thêm thu nhập năm/hoàn vốn/claim pháp lý, phải bổ sung mô hình/nguồn và recheck G1/G2 trước khi dùng.

## Đối chiếu khác biệt có đọc actual passages

Chọn đúng hai case vì cùng có năng lực quay vòng và lịch:006 từ bounded portfolio index;015 từ brief comparison hiện hữu. Chỉ đọc các đoạn dưới, không chấm lại tác phẩm hoặc toàn portfolio.

|Case / phạm vi đã đọc|Gần nhau thực sự|Quyết định khác biệt ở018|
|---|---|---|
|[006 — Chuyến về](../FLAGSHIP-006/final-script.md), L1–50 và L255–365|Điều phối→chủ, xe ở đâu/giờ kho, sửa xe/đối tác, dự phòng có giá; cuối truyện từ chối chuyến về và đối soát tài chính hai năm.|018 dùng tài sản chia lô thuộc hai chủ, giữ60/6 sạch để xử lý phần100/10 kịp cửa sổ. Xe là dịch vụ thuê, không tài sản trung tâm. Cú chọn chính là thuê nhiều hơn số thiếu để nhận có điều kiện, không từ chối lượt cuối. Kết là hoàn thành vòng bàn giao/giao quyền, không recap tiền/vay/lương.|
|[015 — Bốn phòng, một căn nhà](../FLAGSHIP-015/final-script.md), L1–75 và L145–235|Người làm dịch vụ chuyển vai, đồ đã mua chưa chắc sẵn sàng, công chủ, trả cọc, giới hạn người khác; có ga cần khô và phòng phải ngừng sửa.|018 không lấy ga khô/ẩm phòng làm xung đột. Đồ di chuyển qua nhiều địa điểm, có lô thuê bù phải trả về ngoài kho, phải bảo toàn quyền sở hữu. Không tài sản của bố mẹ/quyền ở chung, không khóa ngày gia đình làm payoff, không sổ lợi nhuận năm.|

Không tuyên bố chưa từng có cốt truyện tương tự. Motif công vô hình và giới hạn lịch vẫn chung; engine và quyết định vật chất khác ở các điểm nêu trên. Bản draft sau này cần kiểm actual prose, vì outline khác chưa bảo đảm văn kể không trượt lại mẫu cũ.

## Thời lượng và tự đánh giá

Tám chức năng chương khoảng6.700đơn vị ngăn bằng khoảng trắng; dải viết thử6.500–7.200. Với giả định220–250đơn vị/phút, hai đầu chéo26,0–32,7phút. Khuyến nghị khoảng30phút, dải biên tập27–33; không hạ nguồn tối thiểu hoặc đổi brief để vượt G1. Đây là estimator văn bản, chưa audio/narration test.

Tính nguyên nhân: mỗi phần chuẩn bị lại thay phạm vi cam kết tiếp; đồ của đối tác tạo một nghĩa vụ ngoài lịch khách. Agency: Minh hỏi/so/chốt thứ tự; Tuấn được quyền báo chưa đạt; khách và Liên có lựa chọn riêng. Giá trị cảm xúc cần đến từ công việc có người chờ và sự tín nhiệm vừa hình thành, không gắn số tiền với cảm xúc bắt buộc của người nghe.

Nguy cơ chính là dày số và vẻ bài toán quá sạch. Khi viết, giữ trong lời kể ba quan hệ dễ nắm: thiếu20 nhưng chọn thuê80; phần60 sạch giữ cho B; đồ đã về cần được xử lý và đúng chủ. Các con số công/phút chỉ dùng ngắn ở quyết định, không đọc bảng. C7 phải giữ sự phân biệt tiền/công mà không liệt kê mọi dòng. Không mở subplot nhân vật phụ hoặc tăng cảnh để đủ chữ.

Deletion checks: bỏ C2 làm mất quyền lựa chọn của khách; bỏ C3 khiến năng suất và giao quyền xuất hiện tiện lợi; bỏ C5 mất giá của phương án; bỏ phần trả Liên làm mất engine hai chủ; bỏ C7 biến thêm doanh thu thành thắng lợi giả; bỏ C8 còn một bài điều phối, chưa thành hành trình nghề. C1/C3 cần khoảng lặng thao tác, không chỉ câu giải thích.

**G2 đề xuất PASS / GO_WITH_BOUNDED_REFINEMENT** cho kiến trúc này sau kiểm M01 và binding: giới hạn claim/định lượng phải giữ. Chưa có full draft, review độc lập, final integrity, G5 hoặc bằng chứng audience. Bước kế tiếp được đề xuất là R2.2 viết D1 theo hồ sơ này, **chưa thực thi trong nhiệm vụ hiện tại**. Không packet YCIEL giả hoặc script hash placeholder.
