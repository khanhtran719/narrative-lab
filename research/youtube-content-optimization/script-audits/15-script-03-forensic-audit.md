# Forensic audit · YT-EXP-003 · Chừa chỗ cho một cái tên

Ngày review: **2026-12-09**. Reviewer: fresh independent narrative development / economic storytelling / listening critic trong phiên được giao; role generic, không phải agent mới cài. Theo thông tin người giao, tác giả là coordinator trước; reviewer này không viết ba bản. Không nhận verdict mục tiêu, không đọc điểm/review/revision notes cũ hay baseline assessment. Đã thấy brief, packaging và chỉ dẫn commission; **không gọi đây là double-blind**. Model yêu cầu `gpt-6.1-sol`, effort `high`; actual serving model/effort **UNKNOWN, không có attestation**. Không có human listener trong lượt này.

**COMPLETE về đọc và audit văn bản; không phải S3/G3/G4/G5, không phải duyệt xuất bản.** Điểm là INTERPRETATION theo yêu cầu người dùng, tách khỏi Editorial Standard; không gộp narrative và YouTube. Integrity nguồn/ngành/luật: NOT RUN. Không thấy căn cứ textual để xác nhận Critical, nhưng đó không phải integrity PASS. Không mở financial-simulation/research sources, không dùng web; chỉ kiểm phép tính được nói trong script.

Nhãn: SOURCE = điều văn bản đầu vào nói, không xác minh thực tế; SIMULATION = thế giới/số tiền hư cấu đã công bố; INTERPRETATION = nhận định reviewer; VERIFIED chỉ dùng cho đối chiếu dòng/đếm/phép tính với oracle được nêu; mọi hệ quả khán giả đều là HYPOTHESIS. `confirmed=true` của finding chỉ xác nhận phạm vi quan sát ghi trong finding, không xác nhận phản ứng nghe.

## Snapshot và phạm vi đọc

- `projects/YT-EXP-003/final-script-v2.md` · SHA-256 `6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126` · FULL L1–145.
- `projects/YT-EXP-003/brief.md` · SHA-256 `0b0c32c8241951caf499ab7f6dddedaa0b124a92a8665be72e1bbab7c558bd16` · FULL L1–9.
- `projects/YT-EXP-003/packaging-v2.md` · SHA-256 `6cfa9695e3a01aa4ddccf1d586a05314ef9709d9691822073c17e53f6ece62bb` · FULL L1–21.

Script được đọc thành các range [[1, 49], [50, 100], [101, 145]]; không suy full read từ hash. Các locator L dưới đây thuộc **final-script-v2.md, SHA-256 `6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126`** trừ khi ghi brief/packaging. Receipt ghi thêm các chuẩn đã đọc và giới hạn output đầu.

**Phép ước tính thời gian, không phải đo:** lấy `str.split()` theo khoảng trắng trên từng dòng thân truyện; bỏ dòng trống, tiêu đề Markdown và disclosure in nghiêng L3. Một đơn vị cách trắng không đồng nghĩa một từ tiếng Việt. U là thứ tự cộng dồn. T = U/175 phút; nghỉ riêng +10% tới +25% của T (không đổi tốc độ thành tốc độ đo). Các cửa sổ dưới dùng trục **chỉ lời kể**: 0–15s ≈ U0–43,75; 15–60s ≈ U43,75–175; 1–3 phút ≈ U175–525. Ranh giới có thể cắt giữa một đơn vị/dòng. Nếu tính nghỉ vào đồng hồ, mốc 15s mới tới U35–39,77; 60s tới U140–159,09; 180s tới U420–477,27. Disclosure nếu được đọc trước phải cộng riêng; không ngầm bỏ nhãn hư cấu khỏi sản phẩm. Chưa có bản đọc để biết disclosure/heading có được nói hay tốc độ và khoảng nghỉ thực.

Đếm được **3977 U**, lời kể thuần **22.73 phút**, thêm nghỉ **25.00–28.41 phút**. Disclosure riêng **32 U**; nếu đọc cả disclosure trước thì tổng **22.91 phút** thuần, **25.20–28.64 phút** có nghỉ. Đây phù hợp khoảng thời lượng own brief theo mô hình, không xác minh thời lượng thu âm.

## Premise, lời hứa, khung mở

INTERPRETATION: không phải thí nghiệm ai giàu/hạnh phúc hơn giữa quê và phố. Own brief đặt hai người cùng nghề, sau chia đường phải xem lại quyền được gọi tên trong nghề và ở nhà. Packaging L9 hỏi được–mất, L15 khai báo hư cấu và L17 không hứa nơi nào tốt. L7–13 mở khác biệt bằng cách hỏi giá/giờ giao khi nhờ bạn, rồi cài bìa để trở lại 2015. Title rộng hơn một lô sổ nhưng bản đã theo nghề, nơi ở, chăm sóc và quan hệ tới 2024; không thấy thất hứa trọng yếu.

| Cửa sổ ước tính | Phạm vi | Chức năng và điều cần kiểm |
|---|---|---|
| 0–15 giây | phần L7 (59 U) | Biết ai về/ai ở và một phần lý do; chưa tới lô sổ năm 2024. Cả đoạn khoảng 20,23s chưa nghỉ, 22,25–25,29s có nghỉ. Sức mở dựa vào lựa chọn gần gũi, không một bí mật cần giấu. |
| 15–60 giây | cuối L7–đầu L15 | Từ 2017 sang cuộc nhờ bảy năm sau, rồi bìa dẫn về 2015. Câu “đừng hẹn khách trước” gieo khác biệt quan hệ. Ranh giới phút 1 sát bắt đầu cảnh cũ. |
| 1–3 phút | phần L15–L29 | Tên bị cắt, chia cá và mục tiêu khác nhau; lại neo 2017, nguồn việc thử và mở hai tờ lương. Với nghỉ, phút 3 khoảng L25–27, chưa chắc đã tới so lương. Cần người nghe phân biệt khung thời gian, không đòi tăng tốc kể. |

## Hai đời sống có nhân quả gì ngoài luân phiên?

Vân muốn được trực tiếp nghe khách (L33), nên chọn thử việc nơi cho quyền ấy chứ không chỉ tiết kiệm trọ. Khách gọi thẳng đem lại tiếng nói lẫn công việc tràn vào bếp (L41–43). Khi người khác mặc định cô gần nhà nên đón con, cùng cơ chế sẵn có biến quyền được gọi thành nghĩa vụ luôn sẵn. Cô hứa tiệm luôn có người trả lời nhưng chưa để lại quyền gửi bản (L93–99); vắng mặt làm hụt cuộc hẹn ở lớp và tiệm chịu chuyến lấy lại. Đổi cách bàn giao phải qua một lần còn gọi rồi mới giao được (L103–105), nên không có thủ tục thần kỳ chữa ngay mọi rối.

Mai muốn việc khó có tên mình. Bản được khách duyệt khác bản cô tự sửa khiến cô học giới hạn quyền sửa (L45–47). Giảm ca làm tiền gửi mẹ giảm, việc từ xa không thay được một người ăn cơm cùng (L53–55). Từ bảng ký tắt L57 đến chỉ trang cho người mới tự nói L89, tên mình không còn phải nằm trên mọi câu trả lời. Cô chọn vai kỹ thuật với tăng lương nhỏ hơn và vẫn chịu trách nhiệm dừng lô L113. Không phải nhân vật ở thành phố học cách sống nhờ Vân về quê.

C5 xung đột nhờ file → C7 Vân tự trải nghiệm người ngoài không biết bản nào → cuộc gọi L107 nhìn lại cả deadline chưa nói và giờ Mai bị kéo: đây là liên kết nhân quả và tái diễn giải, không chỉ hai tình huống giống nhau. Hai bên không nhận một lời xin lỗi xóa hết bực. C9 đặt đơn có giá, deadline và xác nhận làm thay đổi lời nhờ ở đầu truyện; đời sống không vì chuyên nghiệp hóa mà mất tình bạn.

## Stakes, agency và kinh tế chìm trong lựa chọn

Mẹ Vân cho đầu mối chứ không cho sẵn việc (L25–27), tự giữ điện thoại để học (L61–65), có quyền không bỏ lớp tập (L71/L115). Chồng có một ngày đổi được, ngày khác không; gia đình trả thêm bằng tiền chung thay vì bà mặc định làm thay. Mai không nhận điều phối dù lương cao hơn; người quản lý không đồng ý ngay mà yêu cầu quyền dừng lô và ca bên kia. Vân không từ bỏ muốn khách mới: L117 giữ khả năng tự nhận thêm và phải thu xếp lại. Không buộc một phụ nữ chỉ có thể chọn nghề hoặc chọn gia đình.

SIMULATION/VERIFIED arithmetic-only: ở thời điểm thử việc 2017, `7,2 − 1,5 = 5,7 triệu đồng/tháng` sau riêng trọ/điện nước ở thành phố; `6 − 0,6 = 5,4 triệu đồng/tháng` sau riêng góp chợ khi về. Hai số **không cùng một rổ chi phí sinh hoạt**, chưa trừ ăn/đi lại/phát sinh; không được dùng để tuyên bố về quê tiết kiệm hơn hoặc kém đúng 300 nghìn. Script L31 để trống dành dụm, giữ tiền xe/khoản chưa biết. L53 giảm 9 xuống 6,5 và từ dự tính gửi 2 còn gửi 1 là dòng thu/cam kết theo tháng của nhân vật, không xu hướng thị trường lương nghề in.

Ở đây không có báo cáo lợi nhuận doanh nghiệp hoặc vốn đầu tư phải cố thêm. Máy định mua bị hoãn là một kế hoạch sử dụng tiền, không chứng minh lỗ; tiền góp chợ không phải giá thị trường đầy đủ của chỗ ở mẹ. Opportunity cost cụ thể là Mai bỏ mức tăng quản lý để giữ chuyên môn, Vân nhận thêm tiền/khách nhưng mất hai chiều gần con, mẹ có buổi tập cần giữ. Không thể tự gán giá tiền cho có mặt khi khám hoặc cho tình bạn. Nguồn ngành/thu nhập/biến động 2021 chưa xác minh độc lập.

**Bỏ kinh tế thử trên cấu trúc:** tình bạn xa cách vẫn có thể tồn tại, nhưng vì sao chọn thử việc, vì sao người giỏi không nhận chức, vì sao thêm khách phải chia giờ/tiền chăm sóc sẽ mất sức giải thích. Kinh tế là hệ ràng buộc của đời sống, không cần biến truyện thành hai bảng thu nhập. Đây là khác biệt chức năng thật với 001/002, không là mức “ít kinh tế” cần chữa.

## Listening, tiếng Việt, nhịp và cảm xúc

Chín chương có 378/547/391/442/420/305/492/480/522 U. Độ dài khá đều là kết quả đếm, không tự chứng minh luân phiên máy móc: C6 chỉ theo Mai và ngắn, C7 theo Vân với hệ quả nghề, C9 hội tụ bằng một đơn chung. Mốc 2015/2017/2019/2021/2023/2024 nhìn chung được gọi rõ. Nút định hướng khó nhất tập trung ở khung mở, cộng việc phân biệt mẹ Mai/mẹ Vân; đây cần đọc nghe, không thể kết luận qua độ dài câu.

Các chi tiết lao động có tác dụng: túi gấp làm tem lệch, mã nhỏ đọc chập chờn, bản duyệt khác bản tự sửa. Câu tên-file “sửa lần cuối mới nhất” là tiếng nghề trong tình huống, không jargon được cài để khoe. L97 có hai file gần tên nhưng nói rõ duyệt/chưa gửi; L103 đưa một vật kiểm được chứ không hứa quản lý trừu tượng. Cảnh mẹ tự bấm và cô bán bánh vuốt túi cho thấy người phụ biết điều nhân vật không thể làm hộ.

Tuyến cảm xúc quan trọng là được gọi → quá sẵn để bị gọi → có thể nói rõ mình nhận gì. Cái chậu và móc L37 giữ mất mát nhỏ của việc chia phòng, không cần suy ra Vân hối hận. L73–79 một chữ “thôi/ừ” và lời nhờ bị bỏ không cho Mai biết tạo độ lệch nhận thức thực; L107 giải thích một phần nhưng còn bực. Tuyến mẹ Mai có chuyện “lần sau” ở L87 còn mở; xem finding dạng probe, không mặc định phải thêm bi kịch hoặc một cảnh về quê chữa lành.

Payoff bìa L15–17 → L125–135 không chỉ nhắc lại chữ tên: hai người kể khác nhau về cùng một việc năm xưa, giờ Vân phải có xác nhận khách/mẹ, Mai sửa đúng chỗ và đúng giờ. Mẹ giữ tờ thử, tự ghi tên tại lớp; Vân vẫn đi gặp khách mới. Bữa cá L19–21 → L141–145 trả tình bạn còn đó trong sự thiếu ghế đối diện, không biến chuyên nghiệp thành xa cách lạnh lùng. Kết này giữ cả vui và thiếu, nên bảo vệ thay vì nối một đoạn tổng kết chín năm.

## Findings có disposition, không là lệnh viết lại

### FR-003-01 · Minor · PROPOSED — chỉnh neo nhỏ nếu cần

- Artifact: `YT-EXP-003/final-script-v2.md`; version `v2`; SHA-256 `6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126`; locator **L7–15; L25**.
- `confirmed=true`; `material_hold=false`; confirmed scope: Xác nhận thao tác định hướng; không có mâu thuẫn năm và không quy cấu trúc phi tuyến là lỗi.
- **Evidence (SOURCE văn bản):** 2017 → bảy năm sau (2024) → cuối 2015 → C2 năm 2017.
- **Problem (INTERPRETATION):** Khung mở yêu cầu đổi mốc ba lần sớm; năm hiện tại của cuộc gọi được suy bằng phép cộng thay vì được gọi trực tiếp.
- **Impact:** HYPOTHESIS: lần nghe đầu có thể ghép nhầm cuộc gọi đặt sổ với thời còn ở chung.
- **Counterevidence / giới hạn:** Các mốc có tín hiệu rõ; bìa sổ nối thời gian có chức năng, và khung tương lai tạo câu hỏi quan hệ đổi thế nào. Không cần chuyển cả truyện sang tuyến tính.
- **Can thiệp đề nghị:** Thử nói rõ năm 2024 một lần ở cuộc gọi, hoặc một câu neo trở về 2017 ở đầu C2. Giữ cảnh bìa năm 2015 và câu bạn bè tính gì.
- **Validation / oracle đề nghị:** Người nghe đặt được ba việc: cùng tiệm 2015, rẽ 2017, đặt sổ 2024; kể được vì sao khung sau mở trước. NOT RUN.
- **Confidence:** Vừa.

### FR-003-02 · Minor · OPTIONAL_PROBE — không ép khép vòng

- Artifact: `YT-EXP-003/final-script-v2.md`; version `v2`; SHA-256 `6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126`; locator **L83–89; L111–113; L121–145**.
- `confirmed=false`; `material_hold=false`; confirmed scope: Xác nhận không có cập nhật trong bản này; diễn giải đó thành thiếu hụt payoff còn bất định.
- **Evidence (SOURCE văn bản):** Mai hẹn lần sau về nhìn ghi chú khám; đoạn 2024 cập nhật nghề và tình bạn, không cập nhật cụ thể cái hẹn chăm sóc này.
- **Problem (INTERPRETATION):** Câu hỏi biên tập: cái giá xa nhà của Mai còn hiện hữu ở cuối hay đã bị tuyến nghề che? Không mặc định mọi lời hẹn nhỏ phải được khép.
- **Impact:** HYPOTHESIS: một số người nghe có thể nhớ phần được của Mai rõ hơn trách nhiệm còn dang dở; chưa có bằng chứng đối xứng cảm xúc là cần thiết.
- **Counterevidence / giới hạn:** L87 chủ ý đặt chuyện chưa giải quyết lên lịch; L141–145 giữ khoảng cách đời sống qua bữa cơm, không tuyên bố Mai đã cân bằng mọi thứ. Hai đời không cần được chia cảnh bằng nhau.
- **Can thiệp đề nghị:** Giữ kết đang có. Khi đọc thử hỏi người nghe điều gì còn chưa giải quyết với Mai; chỉ thêm một dấu vết chăm sóc năm 2024 nếu thiếu ấy làm sai cách hiểu, không thêm bệnh nặng hay hòa giải bắt buộc.
- **Validation / oracle đề nghị:** Người nghe có thể nêu điều Mai chọn, khoản lương bỏ qua và giới hạn về có mặt; chấp nhận các cách hiểu có căn cứ khác nhau. NOT RUN.
- **Confidence:** Thấp về nhu cầu sửa; cao về phạm vi văn bản.

## Narrative Quality — neo frozen, INTERPRETATION

Không nội suy neo; đây là đánh giá cơ hội trên văn bản, không thang đo người nghe. Confidence các chiều: vừa, trừ đối chiếu setup/payoff và phép tính có confidence cao về text; accuracy thực tế vẫn chưa kiểm. Cột giới hạn là counterevidence/lý do không nâng mức.

| ID | Neo % | Điểm | Evidence và lý do | Counterevidence / giới hạn |
|---|---:|---:|---|---|
| N01 | 100 | 10.00/10 | L29–35/L73–79/L107/L111–117: lựa chọn có lý, thông tin thiếu và phương án không chọn hiện rõ. | Không coi mọi quyết định đúng là ưu điểm; Vân có sai bàn giao. |
| N02 | 100 | 10.00/10 | L41–47/L69–71/L95–105/L115: nghề và chăm sóc phản ứng với đổi lựa chọn. | Độ cụ thể không xác minh lương hoặc thị trường vùng. |
| N03 | 75 | 11.25/15 | L41–47/L73–79/L95–99: nhiệm vụ và giới hạn biết rõ, hai ngôi ba có tín hiệu. | Khung L7–25 đòi định hướng lại sớm; chưa đủ khẳng định 100 trên chữ nghe. |
| N04 | 100 | 10.00/10 | L83–89/L111–117: nghề, hiện diện, lương và chăm sóc không cùng đạt, người phụ có quyền. | Không đòi cân số cảnh hai người. |
| N05 | 75 | 11.25/15 | L9–13 → L73–79 → L121–135: lời nhờ đổi vì đâu được cập nhật bằng việc khác. | Giữa tuyến chín năm câu hỏi đổi qua nhiều trục; không phải mọi đoạn đều cập nhật một loop trung tâm. |
| N06 | 100 | 10.00/10 | L43/L47 → L73–79 → L97–107 → L121–135: kinh nghiệm trước đổi nghĩa sự nhờ sau. | Cấu trúc luân phiên có nhân quả, không thưởng vì có nhiều mốc năm. |
| N07 | 100 | 10.00/10 | L37/L55/L63–71/L107/L141–145: vật/quan hệ đổi nghĩa, thân và thiếu cùng tồn tại. | Tuyến mẹ Mai còn mở; không tự xem đó là lỗi bắt khép. |
| N08 | 75 | 7.50/10 | L41–47/L61–65/L125–145: giọng nói đời thường, chi tiết nghề ra hành động. | Tải mốc năm/tên mẹ và hai bản file cần kiểm nghe; không đủ khẳng định 100. |
| N09 | 100 | 5.00/5 | L15–21 → L125–135/L141–145: tên và cá có chức năng cũ lẫn hiểu biết mới. | Không đòi mọi vật đều trở lại. |
| N10 | 100 | 5.00/5 | L137–145: Vân vẫn muốn khách, Mai thiếu người đối diện, bạn còn cùng cười. | Không tuyên bố nơi nào tốt hơn hoặc mọi giới hạn đã giải quyết. |

**Narrative Quality: 90.00/100.** Brief compliance: đáp ứng lời hứa chính trong phạm vi văn bản, các giới hạn nêu trên. Không có điểm Integrity /100 trong lượt này vì không làm full integrity packet. Sau khi khóa bảng điểm này: không đoán condition ẩn; ID, brief và version đã hiện, chỉ biết đây là v2; không đọc bản trước để gán tác dụng revision.

## YouTube text potential — scorecard frozen

Không cộng vào narrative; không chuẩn hóa phần thiếu thành /100. Demand **NE/15**, khác biệt cạnh tranh **NE/5** vì không có nghiên cứu cầu/cung trong lượt được giao. Không dùng hiểu biết web nhớ lại để bù. Confidence các chiều dưới: vừa trên text, thấp về hiệu quả ngoài văn bản. Mỗi lý do đã bao gồm giới hạn/cần sửa hoặc kiểm; không là dự đoán CTR/retention.

| Chiều | Neo % | Điểm | Locator | Lý do / giới hạn / kiểm tiếp |
|---|---:|---:|---|---|
| Sức hút đề tài | 75 | 11.25/15 | L7–13/L29–35 | Lựa chọn nơi sống gắn nghề và người thân; chưa có demand. |
| Title/thumbnail | 75 | 11.25/15 | packaging L9–13; script L111–145 | Title được–mất đúng hai tuyến; concept hai người khó đánh giá nhỏ khi chưa có ảnh. |
| Hook/phút đầu | 75 | 11.25/15 | L7–25 | Lời nhờ khác tạo tò mò; định hướng năm giữ mức 75. |
| Động lượng | 75 | 11.25/15 | L73–107/L111–145 | Sai hẹn đổi cách nhờ, đổi cách giao; không nhầm ít biến cố với thiếu momentum. |
| Kiến thức/khám phá | 75 | 7.50/10 | L29–35/L53–59/L111–117 | Chi phí sống/giờ/cơ hội hiện rõ; không là kết luận đại diện hai địa phương. |
| Cảm xúc/thảo luận | 100 | 5.00/5 | L73–89/L107/L141–145 | Đồng thời thân, bực, vui, thiếu có cảnh và hành vi; không dữ liệu người xem. |
| Chuyển thể trên chữ | 75 | 3.75/5 | L7–25/L95–105; packaging L19 | Cần neo mốc/tên mẹ/duyệt file, vẫn có vật nối rõ; chưa có thử nghe. |

**YouTube text potential: 61.25/80 trọng số được đánh giá; NE=20.** Không phải 61.25/100 và không chia lại để làm đầy thang. Khả năng chuyển thể chỉ xét tính theo dõi bằng lời từ văn bản, không sản xuất storyboard/ảnh/âm thanh.

## Bàn giao

Writer có thể nhận/từ chối/hoãn từng đề nghị với lý do; các probe chưa đủ bằng chứng không bắt buộc sửa. Chưa thay một câu script hoặc packaging. Đọc thử, nguồn ngành, integrity đầy đủ, thị trường, thumbnail thực và phản ứng khán giả: **NOT RUN**. Human acceptance vẫn do người thật đối với phiên bản cụ thể. Không suy “đạt gate” từ COMPLETE hoặc điểm số. Xem phân tích chéo trong [16-cross-script-weakness-analysis.md](16-cross-script-weakness-analysis.md).
