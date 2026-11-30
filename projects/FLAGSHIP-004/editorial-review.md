# Editorial review — FLAGSHIP-004

30/11/2026. Hai invocation AI mới, khác phiên tác giả: `flagship004_editorial` đọc toàn draft004, final003V2 và769 dòng gold trước khi đọc ledger/research; `flagship004_integrity` dùng hướng dẫn của Research Assistant để đọc sáu hồ sơ004 và tính lại tài chính. Chạy CLI tạm thời, read-only, không agent production hoặc chat sidebar. Yêu cầu `gpt-6-astra / ultra / priority` theo chỉ đạo người dùng; flags được truyền tại invocation, serving model chưa được xác nhận độc lập. TOML mặc định của Research Assistant khác cấu hình yêu cầu; đây là generic invocation mang role instructions, không tuyên bố đã sửa TOML.

**Phạm vi verdict: bản nháp** [draft-v1](draft-v1.md), hash `b686120442d290d0329c9ed71b394d4aca7eb8aa77a4d828c2db911490227edd`. Các reviewer chưa đọc [final](final-script.md). Phần đối soát sau sửa bên dưới là coordinator self-review; không chuyển verdict của draft thành phê chuẩn final hoặc human validation.

## Kết luận có phản chứng

Critic nhận ra câu chuyện riêng: công ty bán năng lực giúp khách tiếp quản, và thực hiện lời hứa có thể mất khoản hỗ trợ. Nghề phần mềm có vai trò không thể thay bằng quầy bánh: quyền dùng lại code, kiến thức ngầm, người bảo trợ phía khách, khả năng phục hồi và quyền vận hành. C1/C4/C9 là các đoạn nghề mạnh. Tuy vậy, nhịp cuối draft còn gần003: chọn khách → giao quyền → có thời gian cho người thân → so lương → lời mời quay lại làm thuê → lịch cá nhân bỏ ngỏ. Nguy cơ business case study nằm ở chuỗi IP/dữ liệu/onboarding/AI và lời giải nghĩa sau cảnh; workplace drama chưa chi phối.

Critic yêu cầu sửa bốn nhóm: (1) sai lầm phải khớp người có kinh nghiệm; sửa động cơ cuối và chronology C5; (2) tách phần bàn giao tự bù với việc mới được trả phí; (3) chọn số tiền có tác dụng với quyết định và làm rõ khả năng trả công chủ; (4) giảm giọng tự giải thích, tập trung ending. Các khuyến nghị thêm bi kịch, cú sốc hay thủ tục pháp lý **không** được đặt ra; không mở rộng truyện cho đủ checklist.

Audit độc lập thực hiện258 đẳng thức bằng Decimal, không chênh lệch; không phát hiện critical arithmetic/consistency trong snapshot. Hai advisory: A01 không khẳng định giá bán thiết bị chắc khác giá sổ; A02 tránh đổi ngược mục tiêu ban đầu. Gaps còn lại: lịch tháng aggregate chưa là giao dịch/hợp đồng thật, chưa định lượng giờ founder/nhà thầu/nghĩa vụ bảo hành, chưa legal sign-off hay field validation. Lịch tiền tháng là một phương án khả thi; stress chi toàn quý trước thu có hai quý âm đã công khai.

## Đối soát sau một vòng sửa chính — coordinator

|Finding từ raw review|Xử lý tại final và giới hạn|
|---|---|
|Năng lực ban đầu bị hạ quá mức|C4 dùng giả định quy trình của khách trước; C9 từng phục hồi được bằng môi trường/quyền của Duy, chưa thử người khác tiếp quản. Không dựng người giỏi thành người không biết backup.|
|Động cơ và chronology|C1 thêm quyền quyết định về giá/đợt bàn giao muốn tự chịu; C10 không còn câu từng muốn khách luôn tìm tới mình. C5 diễn tiến từ đầu tháng7, không lùi từ nửa cuối năm về mùa hè.|
|Gói180 dễ bị hiểu thu hai lần|C9: tài liệu/quyền cũ thiếu tự bù;180 cho chuyển môi trường, ghép đăng nhập và tập huấn bổ sung. Giờ tự bù chiếm một cơ hội khảo sát. Chưa có margin dự án riêng; không suy180 bù được một năm hỗ trợ.|
|Thị trường/hồi phục còn tóm tắt|C8 khách chọn nối luồng thay đổi đơn thay vì thay toàn hệ thống; đợt được chấp nhận/trả trong tháng9 tạo giờ đi bán và việc xây tiếp. C9 Huy có lịch riêng. Vẫn không hồ sơ fieldwork hoặc procurement thật.|
|Tài chính/quyền chọn chưa rõ|C7 xấp xỉ105 chi và67 thu mỗi tháng Q2; C10 gần346 kết quả sau dự phòng trước công chủ so768 proxy lương. Có thể dành tiền công ty cho chủ theo phương án hợp lệ; quỹ riêng cạn không đồng nghĩa công ty hết tiền.|
|Giọng giải thích và kết giống003|C7 dùng lịch/cột chờ và trách nhiệm gọi khách; rút AI, nối với quyền dữ liệu. C10 bỏ lời mời trở lại làm thuê và airport ending; giữ phản hồi báo giá về tập huấn/diễn tập. Đời sống Trang còn một đoạn, không làm lời kết.|
|A01 giá bán thiết bị|C10 chưa có người chào mua, không suy giá thị trường từ book value.|

Final6.710 bodyunits so với draft6.152; tăng ròng558 (9,1%) để làm rõ các lựa chọn và giao dịch, không thêm chương. Một vòng revision chính, không chạy lại experiment hoặc chấm điểm. [Revision log](revision-log.md) lưu thay đổi và hashes. Coordinator chạy lại242 đối soát ledger sau sửa; so cấu trúc dữ liệu với snapshot audit xác nhận chỉ thêm mô tả `transfer_boundary`, không thay số/công thức. Kiểm kỹ thuật phục hồi được bổ sung bằng S05 AWS snapshot2023 trong [register](source-register.md), do coordinator đọc; không gán việc này cho auditor.

**Erratum locator, không sửa raw:** critic ghi đoạn GOLD Index729–769 bắt đầu00:26:34.949. Đối chiếu CSV cho thấy Index729 bắt đầu **00:26:37.389**; kết00:28:11.709 đúng. Năm nhóm locator còn lại trong raw đã đối chiếu đúng. Đây là sửa locator, không chứng minh factual claims của gold.

Chưa có fresh independent review của final, read-aloud đo thời gian hoặc phản hồi người nghe. Final được bàn giao để người dùng đánh giá; không phê chuẩn xuất bản. Các khả năng nhập vai, tự cân nhắc đầu tư và chuyển giao phương pháp chưa được đo.

## Raw records

Hai phần dưới giữ nguyên văn output cuối của hai invocation, bao gồm đường dẫn tuyệt đối và hashes snapshot. Các dòng số trong raw trỏ tới draft/snapshot cũ, không phải final. Nội dung raw chỉ là review, không có toàn văn transcript. Runtime/prompt đầy đủ giữ ngoài Git vì có thể chứa nguồn local-only. Không chỉnh verdict, lỗi locator hoặc cấu hình tự khai trong raw để làm kết quả đẹp hơn.


### Raw editorial

SHA-256 nguyên bản: `148560456d7ea99b53390bcdc13832a3e77835da11bbbe4e94769a75e0347060`.

<!-- BEGIN RAW editorial -->
**004 có câu chuyện riêng đáng giữ, nhưng bản nháp cần một vòng sửa tập trung để làm rõ độ tin cậy nghề nghiệp, cái giá của chuyển giao và lựa chọn kinh tế ở cuối.** Tham vọng của Duy có thật và vượt ra ngoài kiếm tiền: xây một đội có thể giao cho khách khả năng tiếp tục vận hành. Xung đột đặc sắc nhất là khi thực hiện được lời hứa ấy, công ty mất doanh thu hỗ trợ. Tuy nhiên, phần cuối vẫn khá gần 003 về thứ tự các bước: học giao quyền, có thời gian cho người thân, đối chiếu với lương cũ, nhận một khả năng quay lại làm thuê, rồi kết bằng lịch cá nhân còn bỏ ngỏ.

Đây là nhận định biên tập độc lập của nhiệm vụ `flagship004_editorial`. Tôi dùng **004** cho [draft-v1.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/draft-v1.md), **003** cho [final-script.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-003-V2/final-script.md), và **GOLD** cho CSV đối chiếu. Locator dưới đây là chương và dòng của đúng các bản có hash cuối báo cáo. Các đánh giá là **INTERPRETATION**; nhân vật, giao dịch và số liệu 004 là **SIMULATION**. Tôi không xem gold là chuẩn xác thực pháp lý hay kinh tế.

1. **Độ đáng tin của tham vọng.** Duy bỏ một công việc có lương, dành vốn riêng và đặt thời hạn thử hai năm; hành động tương xứng với mong muốn xây đội, không chỉ phát biểu lý tưởng (004, C1, d.27–31; C3, d.69–81). Tham vọng có quy mô vừa phải nhưng có đối tượng cụ thể: người sử dụng không phải sống bằng việc gọi đúng một lập trình viên. Điểm chưa thật sắc là lý do phải mở công ty: trải nghiệm bàn giao thất bại và bất mãn với quản lý đã gợi được động cơ, song chưa làm rõ quyền quyết định nào Duy chỉ có khi tự chịu trách nhiệm kinh doanh. Đây là chỗ có thể tăng sức thuyết phục bằng một chi tiết, chưa cần thêm tuyến truyện.

2. **Tầm nhìn khởi nghiệp.** C2, d.49–59 xác lập được mô hình: hiểu vài loại công việc, nối các phần đang dùng, giữ phần kế toán còn tốt, chuẩn bị năng lực dùng lại và bàn giao được. Tầm nhìn này có nội dung nghề nghiệp, không phải khẩu hiệu tăng trưởng. Tuy vậy, câu đội sẽ sống bằng những việc khó hơn vẫn là lời hứa chưa được thử đủ trên trang. Khi mất hỗ trợ định kỳ, khách mới mua điều gì ở đội này và tại sao trả đủ để nuôi năng lực ấy? C8 bắt đầu trả lời bằng khảo sát có phí, nhưng chưa nối rõ với khả năng sống tiếp ở C10. Không cần biến Duy thành người muốn mở công ty lớn; cần làm rõ một đội nhỏ như vậy kiếm sống bền vững bằng loại giá trị nào.

3. **Khoảng cách kinh nghiệm.** Khoảng cách giữa giỏi làm và giỏi bán, định phạm vi, hướng dẫn người khác được thể hiện tốt: Duy sửa miễn phí khi còn làm thuê, giữ phần khó vì tự làm nhanh hơn, rồi tuyển trước công việc đã ký (C1, d.27; C5, d.145–157). Hai chi tiết lại hạ năng lực Duy quá mạnh: người đã nhiều năm xuống kho vẫn thiết kế hàng chỉ có trong/ngoài kho (C4, d.103), và người dẫn đội chỉ xem có tập tin là sao lưu thành công (C9, d.259). Những sai sót ấy có thể xảy ra, nhưng cần thấy cơ chế khiến chính người này mắc: chấp nhận một giả định khảo sát quá sớm, hoặc chỉ từng phục hồi trên môi trường do mình kiểm soát. **Đây là must-fix về tính nhất quán nhân vật**, không phải yêu cầu người giỏi không được sai.

4. **Quyền chủ động của nhân vật.** Duy gây ra phần đáng kể khó khăn của mình: tuyển Khoa theo kỳ vọng, tạo thói quen sửa thêm miễn phí, giữ kiến thức trong đầu, rồi chủ động từ chối dự án thiếu điều kiện và chấp nhận khách tự vận hành (C5, d.153–157; C7, d.193–213; C9, d.245–269). Việc giữ Khoa có chi phí và không được biến thành sự hy sinh của nhân viên. Đây là nền tốt. Ở đoạn kết, quyền chủ động yếu đi: thư mời việc và khách dời lịch xuất hiện để giữ tương lai mở, trong khi quyết định Duy thực sự có thể đưa ra ngay—bắt đầu trả công mình, giữ mức dự phòng nào, nhận công việc trong giới hạn nào—mới nằm ở dự toán chung. Kết mở vẫn cần một cam kết hiện tại rõ.

5. **Độ sống nghề.** Các đoạn mạnh nhất là lỗi gửi lại lệnh, hàng đã về nhưng chưa được bán, hai thao tác cùng báo thành công và phục hồi phải kiểm bằng công việc kho (C1, d.11–23; C4, d.95–117; C9, d.255–267). Người không biết lập trình vẫn hiểu điều gì sai và ai chịu hậu quả. Kiến thức tiếp tục phát triển ở cuối truyện, đáp ứng lời hứa chuyển ngành. Điểm yếu ngoài vấn đề kinh nghiệm là một số vật cản bị gọi quá chung: quyền lấy “một thứ cần thiết” ở d.255 làm cảnh chuyển giao mất độ cụ thể. Chỉ cần gọi rõ đó là loại quyền hay tài nguyên gì bằng ngôn ngữ phổ thông; không cần thêm kiến trúc kỹ thuật hoặc thuật ngữ.

6. **Nền tảng kinh doanh.** Hợp đồng có phạm vi, nghiệm thu, người phía khách tham gia; tiền ứng gắn với việc chưa làm; sửa thiếu sót khác với nhận mở rộng; khảo sát có đầu ra dù khách dừng (C3, d.83–87; C4, d.105–123; C8, d.217–229). Những cơ chế này thực sự tạo lựa chọn. Nhưng giao dịch trung tâm 180 triệu ở C9, d.245–249 còn quá mờ. Duy đã hứa khả năng tiếp quản từ đầu; bản nháp nói có phần mới bán và phần cũ tự bù, nhưng không cho thấy mỗi phần là gì. **Phải làm rõ một hạng mục thuộc trách nhiệm cũ và một hạng mục khách mới mua**, cùng tác động lên công sức hoặc phần còn lại của gói. Nếu không, cảnh quan trọng nhất vừa có nguy cơ giống thu tiền hai lần, vừa chưa chứng minh được tính kinh doanh của lý tưởng chuyển giao.

7. **Chiều sâu thị trường.** C2, d.37–57 có phản chứng tốt: có vấn đề không đồng nghĩa muốn mua; thêm hệ thống có thể chỉ tạo thêm nơi thiếu dữ liệu; người trả tiền quan tâm ai tiếp quản. C6, d.173–179 cho thấy khách có phương án khác với lý do tổ chức hợp lý. Tuy nhiên, những khách giúp công ty vượt một tỷ doanh thu và phục hồi cuối năm phần lớn không có hình dạng. C8 cho thấy Duy bán tốt hơn, nhưng chưa đủ để hiểu vì sao một khách chọn đội nhỏ này trước công cụ sẵn hoặc nhà cung cấp khác. Có thể làm sâu ngay khách phân phối vật tư đã có, bằng một tiêu chí mua hoặc một điều kiện ngân sách. Không cần thêm báo cáo thị trường hay hàng loạt cuộc gặp.

8. **Chiều sâu quy định và ranh giới pháp lý.** Quyền mã nguồn ở C5, d.137–145 có tác dụng tự sự rõ: thứ tưởng là tài sản tái dùng hóa ra không mặc nhiên thuộc quyền sử dụng của đội. Phần dữ liệu cá nhân ở d.147–149 cũng tạo chi phí và trì hoãn cụ thể. Việc đọc hợp đồng trước khi kết luận quyền là điểm đáng giữ. Độ sâu hiện tại chủ yếu nằm ở nhận biết ranh giới; nhiều vấn đề được xử lý sau một lần nhờ rà hồ sơ rồi rời truyện. Điều này không bắt buộc phải sửa thành tranh chấp, thanh tra hay tiền phạt. Nên nối một ranh giới đã có với lựa chọn làm việc về sau, hoặc rút bớt phần trình bày. Tôi đánh giá tác dụng tự sự ở đây, **chưa xác minh tính đầy đủ hoặc đúng luật của hồ sơ**.

9. **Thế giới sống ngoài nhân vật chính.** Chị Vân đổi việc, Minh Thái hợp nhất hệ thống, Khoa có lời mời khác, Trang nhận công trình riêng: mọi người có lịch và lợi ích riêng (C5, d.153–155; C6, d.173–179; C8, d.237–241). Trang không bị mặc định thành quỹ cứu doanh nghiệp. Phản chứng là phần lớn nhân vật phụ vẫn rất thuận tiện cho bài học của Duy: Lan thường hỏi đúng câu, Khoa tạo cải tiến, Huy làm lộ thiếu sót, Trang phản chiếu lý tưởng chịu trách nhiệm trọn vẹn. Chỉ cần một người có ưu tiên cụ thể làm thay đổi kế hoạch trong cảnh hiện có—chẳng hạn khả năng dành thời gian tiếp quản của Huy. Không cần tạo xung đột tình cảm hoặc cung phát triển cho tất cả.

10. **Nghịch cảnh tích lũy.** Chuỗi đầu khá chắc: khảo sát thiếu → sửa trong giá cũ → dời cuộc gặp → mất cơ hội bán; thành quả ban đầu → tuyển theo triển vọng → thiếu việc thu tiền; chiều khách quá mức → khó thu phí lại (C4, d.105–119; C5–C7). Những hậu quả này hợp lý vì phát sinh từ cam kết trước đó. Điểm hụt nằm ở chiều phục hồi: công việc mới bắt đầu tới, cách bán được cải thiện và cuối năm thuận lợi, nhưng số việc thực sự trả cho sự phục hồi chủ yếu nằm trong ledger. **Cần một cầu nối ngắn giữa thay đổi cách làm và tiền/công việc được giải phóng**, không cần thêm tai nạn để tăng kịch tính.

11. **Đảo chiều niềm tin.** Cặp d.27 và d.193–201 là một trong những cấu trúc tốt nhất: Duy từng thấy quản lý lạnh lùng khi hỏi lấy giờ ở đâu; đến lượt mình, anh vừa hiểu câu hỏi ấy vừa phải học giải thích cho Phúc. Cặp d.145 với d.263–265 cũng có sức nặng: tốc độ tự làm từng được xem là hiệu quả, giờ phải nhường chỗ cho năng lực người khác. Nhưng d.299 diễn giải lại quá khứ không khớp: ngay d.31 và d.59, Duy đã muốn thoát sự phụ thuộc vào số điện thoại mình và giao hệ thống có thể tiếp quản. **Must-fix:** kết cần gọi đúng thay đổi trong niềm tin về cách thực hiện và cái giá phải trả; không dựng một tham vọng cũ trái với phần đầu để tạo cảm giác chuyển hóa lớn hơn.

12. **Sự từng trải có được bằng trải nghiệm.** Các đoạn đáng tin là sau khi từ chối dự án, Duy chỉ thấy khoản tiền bỏ lỡ; Phúc làm chậm và hỏi khác cách anh; diễn tập phải làm lại nhiều lần (C7, d.207–209; C8, d.235; C9, d.261–267). Sự trưởng thành không chỉ đến từ nghe lời khuyên. Tuy vậy, lời dẫn thường lập tức giải thích ý nghĩa đạo đức hoặc quản trị của hành động. Khi cảnh đã đủ rõ, phần kết luận ấy làm sự từng trải giống đáp án được chuẩn bị sẵn. Có thể giữ nguyên hành động và giảm lời xác nhận. Không cần làm Duy phạm thêm lỗi chỉ để chứng minh anh chưa hoàn hảo.

13. **Nhân quả tự sự.** Tuyến Minh Thái có liên kết tốt: tìm thấy vấn đề thật → làm hệ thống → tích lũy hiểu biết → kỳ vọng giai đoạn hai → thay người bảo trợ và phương án → khách muốn tiếp quản. Tuyến hàng trả quay lại thành ca kiểm phục hồi cũng rất có ích. Có một lỗi chuyển thời gian cần sửa gọn: C5 bắt đầu ở “nửa cuối năm” (d.131), rồi chuyển sang “Đến mùa hè” và hiệu lực tháng bảy (d.147), khiến thứ tự đọc bị lùi mà không báo. Các đoạn quyền mã nguồn, dữ liệu và AI còn hơi giống những mục được ghé lần lượt. Không phải tất cả đều cần trở thành tuyến lớn; nên giữ phần nào tác động trực tiếp đến lời hứa chuyển giao và mô hình kinh doanh.

14. **Độ nhập vai.** Mở đầu có tình thế và vật chứng ngay: hai phiếu, chiếc xe phải quay lại, người kho đang chờ. Thùng móp và vị trí đặt hàng biến quy tắc nghiệp vụ thành thứ nhìn thấy được (C1, d.7–21; C4, d.95–115). Giữa truyện, nhiều tháng được kể bằng tổng kết và các cuộc trao đổi rất gọn; căn phòng làm việc ít có nhịp vật chất hoặc sự bất tiện ngoài lịch giao. TP.HCM hiện chủ yếu là định vị trong lời giới thiệu. Có thể thêm một chi tiết công việc tái diễn trong cảnh sẵn có để tạo cảm giác ngày tháng sống qua. Không cần trang trí bằng địa danh, thời tiết hay tiếng lóng nếu chúng không tác động đến hành động.

15. **Lời kể tự nhiên.** Câu hỏi của người kho, phản ứng của Phúc khi bị bảo dừng, người chủ hỏi về trả phí khảo sát đều có nhu cầu giao tiếp cụ thể (C1, d.21; C7, d.193–197; C8, d.221). Những chỗ yếu thường là lời dẫn tự bảo vệ luận điểm: không đưa bảng tiền để mọi người thương công ty (d.199), không dùng một lần thử để phủ nhận AI (d.233), hoặc giá trị tạo thêm “theo những giả định đang tính” (d.283). Cụm cuối kéo người đọc từ đời Duy về bàn mô hình của tác giả. Cần giữ các phân biệt quan trọng, nhưng diễn đạt chúng bằng điều nhân vật đang kiểm hoặc quyết định. Tôi chưa đo đọc thành tiếng, nên không kết luận thời lượng hoặc độ trôi chảy khi nghe.

16. **Truyền đạt tài chính.** Bản nháp phân biệt đúng về mặt trình bày giữa vốn góp, tiền ứng, tiền còn trong công ty, công chủ và tiền đã về tài khoản cá nhân (C3, d.69–87; C10, d.279–289). Vấn đề là các mốc quyết định lại bị làm mờ: doanh thu vượt một tỷ, kết quả dương, tiền giảm hơn nửa, kết quả chưa bằng nửa lương cũ. Sau khi đọc ledger, tôi thấy thông tin đã có, chưa được chọn lên trang. Ledger đặt kết quả sau dự phòng hai năm là **345,6 triệu đồng, trước công Duy**, so với **768 triệu đồng** lương cũ giả định trong 24 tháng. Một vài con số như vậy sẽ cho phép tự cân, thay vì chỉ nhận kết luận của người kể. Không cần đọc toàn bộ bảng kế toán trong kịch bản.

17. **Sức nặng đoạn kết.** C9, d.271–275 có kết quả mạnh: doanh thu mất là cụ thể, người kho tìm được Huy, Duy đọc mà không chen vào. Tiêu đề có ý nghĩa mới nhờ hành động. C10 cần thiết để cân lại giá phải trả, nhưng hiện mở thêm nhiều kết nhỏ: quỹ sống, so lương, chuyến đi, kế hoạch trả công, lời mời làm thuê, khách mới, dời lịch. Dư âm chuyển giao bị phân tán. Chuyến đi cũng chưa thành một mục tiêu cảm xúc được tích lũy từ sớm như căn phòng của 003. Nên tập trung đoạn cuối vào một câu hỏi: doanh nghiệp đã giao được quyền tự chủ cho khách, giờ có trả nổi cho người chủ để tiếp tục lời hứa ấy không?

18. **Cơ sở suy ngẫm về đầu tư.** Câu chuyện đã cho cơ sở suy ngẫm thực: có năng lực và khách hàng vẫn có thể trả công chủ thấp; tạo giá trị trong doanh nghiệp khác với lấy tiền về; quyền tự chủ nghề nghiệp có chi phí. Tuy nhiên, hai số hơn 600 triệu ở công ty và 10 triệu ở cá nhân cần được đặt cạnh lựa chọn sử dụng tiền rõ hơn. Ledger cho biết tài sản thuần mô phỏng là 745,6 triệu, bao gồm vốn và kết quả tích lũy; điều đó không phải giá bán doanh nghiệp hay toàn bộ tiền có thể rút. Đồng thời, quỹ cá nhân gần hết cũng chưa tự chứng minh công ty không thể trả công Duy. **Must-fix là làm rõ ràng buộc hoặc lựa chọn giữ tiền**, để sức ép cuối truyện xuất phát từ quyết định kinh doanh, không chỉ từ việc đặt hai tài khoản cạnh nhau.

**004 thực sự khác 003 ở vấn đề trung tâm, nhưng chưa khác đủ ở nhịp kết.** Hạnh học rằng có đơn lớn và làm ra sản phẩm tốt chưa bảo đảm dòng tiền, thời gian hay quyền tự chọn. Duy học cách biến năng lực cá nhân thành năng lực có thể chuyển giao, trong khi chính chuyển giao làm mất một nguồn thu. Quyền mã nguồn, kiến thức ngầm, người bảo trợ phía khách và diễn tập tiếp quản tạo ra các xung đột không thể thay bằng tủ bánh hoặc công nợ. Đây là khác biệt thực, không chỉ thay ngành nghề.

Phần gần nhau đáng chú ý nằm ở cấu trúc muộn: 003 C8–C10, d.129–175 và 004 C8–C10, d.217–301 cùng đi qua việc chọn khách kỹ hơn, giao quyền cho đồng nghiệp, có một khoảng thời gian cho người thân, so với thu nhập làm thuê, xem lại tương lai và kết bằng một thông báo công việc chen vào kế hoạch cá nhân. Cùng ngôi kể và cùng mười chương làm tương đồng dễ nhận ra hơn. Đây chưa phải căn cứ gọi sao chép; nó là lý do biên tập để cho chuyển giao Minh Thái quyết định hình dạng phần cuối mạnh hơn.

So với GOLD, khoảng cách đáng học là **cách một vật chứng nghề nghiệp đổi nghĩa qua nhiều vai và cách các con số trở lại đúng lúc phải chọn**. Sổ và lượng hàng ban đầu cho nhân vật khả năng quan sát; sau đó quay lại trong tình thế chính người ấy phải xin chịu tiền hàng: CSV Index 19–36, 00:00:38.800–00:01:21.560; Index 421–428, 00:15:10.381–00:15:31.021. Phép tính giá vốn trước mở cửa và đối chiếu sau hành trình có nhiều mốc cụ thể để theo dõi: Index 350–379, 00:12:32.859–00:13:41.619; Index 729–769, 00:26:34.949–00:28:11.709. Đây là quan sát về cách tổ chức văn bản, không xác nhận các phép tính hoặc kết luận nguồn là đúng ngoài đời.

004 đã có mô-típ tương ứng đủ riêng: từ người kho gọi Duy, đến tài liệu còn ghi liên hệ Duy, rồi người kho tự hỏi Huy. Nó cũng có ưu điểm riêng là tiếp tục đưa kiến thức nghề mới vào cuối hành trình. Khoảng thiếu hiện tại là sự gắn kết giữa mô-típ ấy với giá bán, chi phí phục vụ và khả năng nuôi đội. Không cần mượn thêm bậc hành trình, biến cố hay nhịp kết của gold.

Gold cũng không phải đáp án phải vượt trên mọi phương diện. Các đoạn thủ tục và thuế của nó dành nhiều thời lượng cho giải thích trực tiếp—Index 214–330, 00:07:41.655–00:11:53.738; Index 538–589, 00:19:38.903–00:21:32.705. Đưa lượng trình bày tương tự vào 004 có thể làm gián đoạn câu chuyện. Phần kết gold còn thu gọn quyền quyết định vào một biến nghề nghiệp, dù trước đó nhân vật đã thay giá, giờ bán và kênh bán. Vì vậy, tôi không yêu cầu 004 có cùng mật độ quy định hoặc một kết luận gọn tương tự.

**Nguy cơ lùi thành business case study có thật ở một số đoạn; nguy cơ thành workplace drama chưa chi phối toàn bộ truyện.** Các khúc IP → dữ liệu → onboarding → khảo sát có phí → AI dễ tạo cảm giác lần lượt đi qua bài học quản trị. Còn các cảnh cả đội đặt câu hỏi đúng cho Duy có thể làm doanh nghiệp giống lớp học thu nhỏ. Nhưng lựa chọn vốn, bán hàng, quyền khách rời đi và chi phí cơ hội vẫn giữ được trục hành trình kinh doanh. Hướng sửa phù hợp là gắn kiến thức chặt hơn với một vài giao dịch và hệ quả đã có; không tăng mâu thuẫn đồng nghiệp hay thêm nhiều thất bại.

Tôi đề nghị một vòng sửa với bốn nhóm tác động cao:

- **Must-fix — giữ nhất quán năng lực và niềm tin của Duy.** Chỉnh nguyên nhân lỗi hàng trả và thiếu sót phục hồi để khớp người đã có kinh nghiệm; sửa cách đoạn cuối mô tả tham vọng ban đầu. Đồng thời chỉnh mốc thời gian C5. Có thể làm bằng những thay đổi ngắn trong cảnh hiện tại.
- **Must-fix — làm rõ giao dịch chuyển giao.** Cho thấy cụ thể phần nào đội tự bù, phần nào khách mua thêm, vì sao khách chấp nhận gói 180 triệu và nó tiêu tốn năng lực gì. Giữ khoản 15 triệu/tháng bị mất làm hậu quả, nhưng không xem 180 triệu thu một lần là tự động bù được một năm hỗ trợ: hai phần có công việc và chi phí khác nhau.
- **Must-fix — đưa vài mốc tài chính vào đúng điểm quyết định.** Một mốc chi/thu hoặc lượng tiền còn ở giữa năm; kết quả hai năm cạnh thu nhập đối chiếu; và lý do năm sau phải đổi cách trả công chủ. Giữ rõ tài sản còn lại và nghĩa vụ, tránh dựng cảm giác vốn đã mất hoặc toàn bộ tiền công ty đều không dùng được. Dữ liệu nền đã có, không cần nghiên cứu rộng thêm để sửa phần này.
- **Ưu tiên biên tập — giảm lời giải thích và tập trung phần kết.** Giữ các cảnh người khác thực sự làm được việc; giảm những câu người kể xác nhận thái độ đúng. Cho quyết định tiếp tục mô hình chuyển giao dẫn tới lựa chọn đời sống cuối truyện. Đoạn AI có thể rút ngắn nếu chưa tạo hậu quả riêng; không bắt buộc phát triển thành tuyến mới.

Các sửa tùy chọn là làm rõ thêm một tiêu chí mua của khách phân phối vật tư, một ưu tiên riêng của Huy hoặc đồng nghiệp, và một chi tiết sinh hoạt nghề tái diễn. Tôi không xem việc thiếu thêm cảnh pháp lý, thiếu cú sốc vĩ mô, thiếu tranh cãi tình cảm hoặc thiếu bi kịch nhân sự là lỗi phải bổ sung.

Phạm vi đọc và kiểm tra thực tế:

- Đọc toàn bộ 004: **301 dòng**; toàn bộ 003: **175 dòng**; toàn bộ GOLD: **769 dòng dữ liệu**, cộng một dòng header. CSV có Index liên tục 1–769 và không có trường Text trống. Nguồn gold chỉ được đọc cục bộ; báo cáo này không chép lại các đoạn nguồn.
- Đọc toàn bộ brief 004; global AGENTS tại `/Users/trankhanh/.codex/AGENTS.md`, AGENTS repository, charter, scope, methodology; hướng dẫn `expert-orchestration` và roster. Áp dụng ủy quyền Phase 02.4 hiện tại cho nhiệm vụ giới hạn này.
- Chỉ sau khi hình thành nhận định từ ba văn bản, đọc toàn bộ `projects/FLAGSHIP-004/ledger.yaml` và `research.md`. Không đọc báo cáo biên tập trước, revision log, outline, journey map hoặc character profile. Không truy cập các nguồn ngoài được dẫn trong research.
- **VERIFIED trong phạm vi hẹp:** hash và số dòng nêu trên; phép cộng kết quả hai năm 195,2 + 150,4 = 345,6 triệu; đối chiếu 32 × 24 = 768 triệu; phép cộng tài sản thuần cuối kỳ 745,6 triệu; tiền công ty từ 544 xuống 251,2 triệu tương ứng giảm hơn một nửa. Đây là kiểm tra số học của mô phỏng, không phải xác minh doanh nghiệp, kiểm toán toàn ledger, thẩm định luật hoặc dự báo khả năng sống tiếp.
- Không sửa file, không tạo chat, không gọi subagent, không nghiên cứu mở rộng. Cấu hình được yêu cầu là `gpt-6-astra / ultra / priority`; tôi không có bằng chứng runtime để xác nhận serving model hoặc các thiết lập đó.

SHA-256 của đúng các văn bản đã đọc:

| Văn bản | SHA-256 |
|---|---|
| `projects/FLAGSHIP-004/draft-v1.md` | `b686120442d290d0329c9ed71b394d4aca7eb8aa77a4d828c2db911490227edd` |
| `projects/FLAGSHIP-003-V2/final-script.md` | `e1033f609c3cbaa8776837a4e2b2b2df0152554c8d4c5054594d18bde1455aa6` |
| `KinhTeQuanPho.Script.csv` | `d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af` |
<!-- END RAW editorial -->

### Raw integrity

SHA-256 nguyên bản: `2ab44d0ff0c378aa425bdcb35ae381bb5997274cd049a80f759311b32798baa0`.

<!-- BEGIN RAW integrity -->
Báo cáo kiểm toán AI — `flagship004_integrity`, Phase 02.4, ngày 30/11/2026.

**Kết luận:** Không phát hiện lỗi critical về số học, đối chiếu tài chính hoặc mâu thuẫn nhân quả buộc phải bác bỏ bản thảo trong sáu đầu vào đã đọc. Các tổng quý, năm, lịch tiền tháng, doanh thu–ứng trước–phải thu và tài sản ròng khớp nhau. Có hai lưu ý biên tập nhỏ và những giới hạn bằng chứng được trình bày riêng dưới đây. Kết luận này xác nhận tính nhất quán nội bộ của mô phỏng, không xác nhận kết quả doanh nghiệp thật, tuân thủ pháp luật hay khả năng thanh toán trong một lịch giao dịch khác.

**Phạm vi thực hiện:** Đã đọc toàn bộ sáu tệp; tính lại bằng Python `Decimal` từ dữ liệu chi tiết, không chỉ đọc tổng có sẵn; đối chiếu 258 đẳng thức, không có chênh lệch. Đã tính thêm các cầu nối, tỷ lệ và đối chiếu kịch bản ghi trong báo cáo này. Đây là phép kiểm tài liệu và số liệu, không phải kiểm thử phần mềm. Không sửa hoặc tạo tệp, không delegation, không tạo chat, không đọc review trước, không truy cập nguồn mạng và không ghi ra hệ thống ngoài. Đây là lượt rà soát AI mới, không phải xác nhận độc lập của con người.

Cấu hình người dùng yêu cầu là `gpt-6-astra / ultra / priority`. Phiên này không cung cấp telemetry để tôi xác nhận ba thuộc tính thực thi đó. TOML Research Assistant được đọc ghi mặc định `gpt-6-luna / high`; tôi không dùng thông tin cấu hình ấy để tuyên bố model thực tế hoặc tự đổi model.

**Đầu vào và locator:** Các ký hiệu D/L/R/S/B/C dưới đây dùng cho mọi dẫn chiếu tiếp theo; `D:205` nghĩa là dòng 205 của bản thảo đã khóa bằng SHA256. Hash của cả sáu tệp không đổi giữa lần kiểm đầu và lần kiểm cuối.

| Ký hiệu | Tệp đã đọc toàn bộ | Số dòng | SHA256 |
|---|---|---:|---|
| D | [draft-v1.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/draft-v1.md:1) | 301 | `b686120442d290d0329c9ed71b394d4aca7eb8aa77a4d828c2db911490227edd` |
| L | [ledger.yaml](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/ledger.yaml:1) | 549 | `dea112bf61b0b29676468508829723e0f39def0af2cdc025e2f7244659fc4daf` |
| R | [research.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/research.md:1) | 43 | `0689280c7f8bf0415b6571ba64bf448d80a33884a5b428b08cc6ad477c254da6` |
| S | [source-register.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/source-register.md:1) | 45 | `57884ce55745170afe9c31476ea9fa343bcf1ac6c1e967289d65f148bdac4870` |
| B | [brief.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/brief.md:1) | 29 | `0ab1b218a15afa4573ae7f4623cc7f12ea3f5cd8b498c20bb99a3385707f7bf4` |
| C | [character-profile.md](/Users/trankhanh/MyFolder/narrative-lab/projects/FLAGSHIP-004/character-profile.md:1) | 25 | `c89c18c34bf8ae5e6c2a9433102a074625d359327b9f2ba2600a1523a7c2c615` |

**Lỗi critical:** Không phát hiện trong phạm vi đã kiểm. Không có việc cộng gói chuyển giao hai lần, lấy tiền ứng làm lợi nhuận, trừ sinh hoạt cá nhân vào chi phí công ty, ghi tiền phải thu thành tiền mặt, hoặc gọi vốn chưa phân phối là vốn đã mất. Không phát hiện thiếu hụt tiền trong chính lịch tháng được khai báo. Những kết quả này đều phụ thuộc các giả định của ledger.

**VERIFIED — cầu nối quý và năm.** Đơn vị tài chính trong toàn bộ bảng là triệu VND; dấu chấm là dấu thập phân. “Chi tiền” gồm payroll, nhà thầu, vận hành, setup, mua thiết bị, đặt cọc và thuế đã trả; không gồm khấu hao.

Công thức đã thực hiện cho từng quý:

- Tiền cuối = tiền đầu + tiền thu − tổng chi tiền.
- Kết quả trước dự phòng thuế = doanh thu − payroll − nhà thầu − vận hành − setup − khấu hao.
- Tiền đầu quý sau = tiền cuối quý trước.

| Quý | Tiền đầu | Thu | Tổng chi tiền | Thay đổi tiền | Tiền cuối tính lại | Kết quả trước dự phòng |
|---|---:|---:|---:|---:|---:|---:|
| 2023Q1 | 400 | 140 | 262 | -122 | 278 | -64 |
| 2023Q2 | 278 | 200 | 234 | -34 | 244 | 0 |
| 2023Q3 | 244 | 340 | 260 | 80 | 324 | 94 |
| 2023Q4 | 324 | 520 | 300 | 220 | 544 | 214 |
| 2024Q1 | 544 | 170 | 348.8 | -178.8 | 365.2 | -103 |
| 2024Q2 | 365.2 | 200 | 314 | -114 | 251.2 | -143 |
| 2024Q3 | 251.2 | 440 | 324 | 116 | 367.2 | 147 |
| 2024Q4 | 367.2 | 610 | 364 | 246 | 613.2 | 287 |

Bằng chứng: L:22–198. Tất cả kết quả tính lại bằng đúng giá trị được khai báo.

| Khoản tổng hợp | 2023 | 2024 | Hai năm |
|---|---:|---:|---:|
| Doanh thu | 1200 | 1500 | 2700 |
| Payroll trọn gói | 534 | 912 | 1446 |
| Nhà thầu | 150 | 100 | 250 |
| Vận hành | 228 | 264 | 492 |
| Setup ghi chi phí | 20 | 0 | 20 |
| Khấu hao | 24 | 36 | 60 |
| Tổng chi phí tính kết quả | 956 | 1312 | 2268 |
| Kết quả trước dự phòng | 244 | 188 | 432 |
| Dự phòng thuế theo giả định | 48.8 | 37.6 | 86.4 |
| Kết quả sau dự phòng | 195.2 | 150.4 | 345.6 |
| Billings | 1280 | 1460 | 2740 |
| Tiền thu | 1200 | 1420 | 2620 |
| Mua thiết bị | 72 | 36 | 108 |
| Đặt cọc | 12 | 0 | 12 |
| Thuế trả bằng tiền | 40 | 38.8 | 78.8 |

Bằng chứng: cộng lại L:22–198, đối chiếu L:200–240.

Các cầu nối tiền đã tính riêng:

```text
2023: 400 + 1200 − 534 − 150 − 228 − 20 − 72 − 12 − 40 = 544
2024: 544 + 1420 − 912 − 100 − 264 − 36 − 38.8 = 613.2
Hai năm: 400 + 2620 − 2208 − 108 − 12 − 78.8 = 613.2
```

Trong dòng cuối, 2208 là chi hoạt động bằng tiền, gồm setup nhưng không gồm khấu hao, thiết bị, đặt cọc hoặc thuế. Tổng tiền chi hai năm là 2406.8.

Cầu nối từ kết quả trước dự phòng sang thay đổi tiền cũng khớp:

```text
2023: 244 + 24 − 80 + 80 − 40 − 72 − 12 = +144
2024: 188 + 36 − 40 − 40 − 38.8 − 36 = +69.2
```

Các điều chỉnh lần lượt phản ánh khấu hao, thay đổi phải thu, thay đổi tiền ứng, thuế tiền mặt, thiết bị và đặt cọc. Không đánh đồng lợi nhuận với tiền thu được.

**VERIFIED — doanh thu, billings, ứng trước và phải thu.** Đã kiểm hai quan hệ cho cả tám quý, với số dư đầu năm 2023 bằng 0:

```text
Billings = doanh thu + ứng cuối kỳ − ứng đầu kỳ
Phải thu cuối = phải thu đầu + billings − tiền thu
```

| Quý | Doanh thu | Billings | Tiền thu | Phải thu cuối | Ứng trước cuối |
|---|---:|---:|---:|---:|---:|
| 2023Q1 | 120 | 180 | 140 | 40 | 60 |
| 2023Q2 | 240 | 180 | 200 | 20 | 0 |
| 2023Q3 | 360 | 360 | 340 | 40 | 0 |
| 2023Q4 | 480 | 560 | 520 | 80 | 80 |
| 2024Q1 | 210 | 130 | 170 | 40 | 0 |
| 2024Q2 | 180 | 180 | 200 | 20 | 0 |
| 2024Q3 | 480 | 480 | 440 | 60 | 0 |
| 2024Q4 | 630 | 670 | 610 | 120 | 40 |

Toàn kỳ: `2740 = 2700 + 40`; `120 = 2740 − 2620`; tương đương `2620 = 2700 + 40 − 120`. Billings là trường của mô hình, không được kết luận là lịch hóa đơn hợp pháp chỉ từ các phương trình này. Bằng chứng: L:5,22–198,288–295.

Hợp đồng Minh Thái đầu tiên có ba tổng độc lập cùng bằng 360:

- Ghi nhận doanh thu: `120 + 240 = 360`.
- Billings: `180 + 180 = 360`.
- Thu: `140 + 200 + 20 = 360`.

Số dư riêng hợp đồng sau Q1/Q2/Q3 lần lượt là phải thu `40/20/0`, ứng trước `60/0/0`. Việc tháng tư phát sinh sửa trong phạm vi, nghiệm thu trễ và còn khoản thu sang Q3 không mâu thuẫn với việc ghi nhận đủ doanh thu vào cuối Q2. Ledger không cung cấp ngày nghiệm thu cụ thể hơn để xác nhận lịch thực tế. Bằng chứng: L:242–259; D:95–125.

Doanh thu Q4/2024 được phân rã đúng: `180 chuyển giao + 360 xây dựng + 90 hỗ trợ = 630`. Phí Minh Thái `15 × 3 = 45` nằm trong 90 hỗ trợ, để lại 45 hỗ trợ khách khác. Không cộng thêm 180 vào 630. Khoản ứng 40 dành cho việc 2025 chưa vào doanh thu; phải thu 120 chưa thành tiền. Mức `15 × 12 = 180` chỉ là phép quy đổi một năm của phí bị dừng, không phải doanh thu 2025 đã ghi nhận hoặc được bảo đảm. Bằng chứng: L:260–262; D:245–271.

**VERIFIED — toàn bộ 24 tháng.** Đã tính tuần tự từ 400 ban đầu, kiểm tiền đầu tháng, mức tiền trước thu và tiền cuối tháng; cộng ba tháng trở lại từng quý; kiểm setup/thiết bị/cọc ở tháng đầu quý và thuế ở tháng cuối quý.

```text
Mức tiền trước thu = tiền đầu − chi thường − chi khác
Tiền cuối = mức tiền trước thu + tiền thu
```

| Tháng | Tiền đầu | Chi thường | Chi khác | Thu | Trước thu | Tiền cuối |
|---|---:|---:|---:|---:|---:|---:|
| 2023-01 | 400 | 52.666667 | 104 | 46.666667 | 243.333333 | 290 |
| 2023-02 | 290 | 52.666667 | 0 | 46.666667 | 237.333333 | 284 |
| 2023-03 | 284 | 52.666666 | 0 | 46.666666 | 231.333334 | 278 |
| 2023-04 | 278 | 78 | 0 | 66.666667 | 200 | 266.666667 |
| 2023-05 | 266.666667 | 78 | 0 | 66.666667 | 188.666667 | 255.333334 |
| 2023-06 | 255.333334 | 78 | 0 | 66.666666 | 177.333334 | 244 |
| 2023-07 | 244 | 86.666667 | 0 | 113.333333 | 157.333333 | 270.666666 |
| 2023-08 | 270.666666 | 86.666667 | 0 | 113.333333 | 183.999999 | 297.333332 |
| 2023-09 | 297.333332 | 86.666666 | 0 | 113.333334 | 210.666666 | 324 |
| 2023-10 | 324 | 86.666667 | 0 | 173.333333 | 237.333333 | 410.666666 |
| 2023-11 | 410.666666 | 86.666667 | 0 | 173.333333 | 323.999999 | 497.333332 |
| 2023-12 | 497.333332 | 86.666666 | 40 | 173.333334 | 370.666666 | 544 |
| 2024-01 | 544 | 101.333333 | 36 | 56.666667 | 406.666667 | 463.333334 |
| 2024-02 | 463.333334 | 101.333333 | 0 | 56.666667 | 362.000001 | 418.666668 |
| 2024-03 | 418.666668 | 101.333334 | 8.8 | 56.666666 | 308.533334 | 365.2 |
| 2024-04 | 365.2 | 104.666667 | 0 | 66.666667 | 260.533333 | 327.2 |
| 2024-05 | 327.2 | 104.666667 | 0 | 66.666667 | 222.533333 | 289.2 |
| 2024-06 | 289.2 | 104.666666 | 0 | 66.666666 | 184.533334 | 251.2 |
| 2024-07 | 251.2 | 108 | 0 | 146.666667 | 143.2 | 289.866667 |
| 2024-08 | 289.866667 | 108 | 0 | 146.666667 | 181.866667 | 328.533334 |
| 2024-09 | 328.533334 | 108 | 0 | 146.666666 | 220.533334 | 367.2 |
| 2024-10 | 367.2 | 111.333333 | 0 | 203.333333 | 255.866667 | 459.2 |
| 2024-11 | 459.2 | 111.333333 | 0 | 203.333333 | 347.866667 | 551.2 |
| 2024-12 | 551.2 | 111.333334 | 30 | 203.333334 | 409.866666 | 613.2 |

Bằng chứng: L:331–549. Các phần chia ba được cân bằng ở tháng cuối; không có sai lệch thập phân trong các đẳng thức đã kiểm. Sáu chữ số thập phân ở đơn vị triệu VND tương ứng độ chia 1 VND, không phải độ chính xác quan sát của dữ liệu thật.

Mức thấp nhất theo lịch này là **143.2 triệu, tháng 07/2024**. Phép stress “trả hết quý trước bất kỳ khoản thu nào” cho kết quả theo thứ tự tám quý: `138; 44; -16; 24; 195.2; 51.2; -72.8; 3.2`. Hai số âm Q3/2023 và Q3/2024 đúng như hồ sơ công khai. Bằng chứng: L:13,297–330.

Vì vậy, ledger chứng minh có một lịch tháng giả định không cần vay hoặc góp thêm. Nó không chứng minh mọi lịch thu đều đủ tiền, cũng không xác nhận ngày trả lương thực tế. D:151,205,211 phù hợp với thế giới mô phỏng này; kết luận không được mở rộng thành bằng chứng thanh khoản của doanh nghiệp thật.

**VERIFIED — payroll và năng lực.** Lịch nhân sự khớp: Phúc từ Q1/2023, Lan từ Q2/2023, Khoa từ Q1/2024; cuối 2024 có ba nhân viên cộng Duy là bốn người. Bằng chứng: L:7; C:15–17; D:77,109,161,279.

Có thể tái dựng một phương án ngân sách không tăng mức chi cá nhân: Phúc `84/3 = 28` triệu/tháng; Lan `(150−84)/3 = 22`; Khoa `(228−150)/3 = 26`. Khi đó:

```text
2023: 28 × 12 + 22 × 9 = 534
2024: (28 + 22 + 26) × 12 = 912
```

Đây là phân rã suy ra từ tổng, không phải bảng lương cá nhân được hồ sơ xác nhận; cũng không phải lương net hay phép tính nghĩa vụ lao động. Payroll được định nghĩa là ngân sách trọn gói, Duy không nhận lương. Bằng chứng: L:7; R:33.

Ngân sách giờ khớp giả định 160 giờ/người/tháng: `480/960/960/960` trong bốn quý 2023 và `1440` mỗi quý 2024. Tổng 2023 là `160 × (12+9) = 3360`; năm 2024 là `160 × 3 × 12 = 5760`.

| Chỉ tiêu | 2023 | 2024 |
|---|---:|---:|
| Giờ ngân sách | 3360 | 5760 |
| Giờ gắn việc khách | 2480 | 3140 |
| Tỷ lệ tương ứng | 73.81% | 54.51% |
| Phần giờ còn lại | 880 | 2620 |

Tỷ lệ từng quý 2024 là 41.67%, 33.33%, 68.06%, 75%. Những số này phù hợp diễn biến bận nhưng thiếu việc tạo thêm thu nhập. Chúng không phải tỷ lệ giờ xuất hóa đơn: delivery hours có cả sửa không tính thêm; giờ founder và nhà thầu chưa đo. Không thể dùng chúng để xác nhận năng suất, đơn giá giờ hoặc khả năng giao dự án ngoài đời. Bằng chứng: L:12,130–153,174–197,214–235; D:181,199–211.

Doanh thu năm hai tăng 300 nhưng chi phí tăng 356: payroll `+378`, nhà thầu `−50`, vận hành `+36`, setup `−20`, khấu hao `+12`. Vì vậy kết quả trước dự phòng giảm `300−356 = −56`, từ 244 xuống 188; sau dự phòng giảm 44.8. D:279 đúng với mô hình. Đây là phân rã kế toán, chưa chứng minh tuyển Khoa là nguyên nhân duy nhất của thay đổi kết quả.

**VERIFIED — thiết bị, dự phòng thuế và tài sản.** Thiết bị 72 mua đầu 2023, phân bổ 36 tháng, tạo khấu hao 2/tháng; thiết bị 36 mua đầu 2024 tạo thêm 1/tháng. Khấu hao quý 2023 là 6, quý 2024 là 9. Giá trị sổ sách cuối tám quý lần lượt là `66, 60, 54, 48, 75, 66, 57, 48`.

Cuối 2024: lô đầu `72−72/36×24 = 24`; lô sau `36−36/36×12 = 24`; tổng 48. Không có vốn hóa code, công chủ, thương hiệu hoặc goodwill trong các số này. Bằng chứng: L:10–11,22–198.

Kịch bản thuế được tính trên kết quả cả năm, không cộng thuế của riêng các quý lãi:

```text
2023: max(244,0) × 20% = 48.8
Còn dự phòng chưa trả: 48.8 − 40 = 8.8
2024: max(188,0) × 20% = 37.6
Thuế tiền mặt 2024: 8.8 + 30 = 38.8
Còn cuối 2024: 8.8 + 37.6 − 38.8 = 7.6
Hai năm: 86.4 dự phòng − 78.8 đã trả = 7.6
```

Khoản trả 8.8 trong Q1/2024 không bị tính thêm lần nữa vào chi phí kết quả 2024. Phép tính này chỉ kiểm kịch bản dự phòng: không xác nhận thuế suất áp dụng, điều kiện ưu đãi, chi phí được trừ, lịch nộp hay hồ sơ quyết toán. Bằng chứng: L:9,127,193,217–239; R:31.

Tài sản ròng cuối 2023:

```text
544 tiền + 80 phải thu + 48 thiết bị + 12 cọc − 80 ứng − 8.8 thuế
= 595.2 = 400 vốn + 195.2 kết quả sau dự phòng
```

Tài sản ròng cuối 2024:

```text
Tổng tài sản: 613.2 + 120 + 48 + 12 = 793.2
Nghĩa vụ đã mô hình hóa: 40 + 7.6 + 0 = 47.6
Tài sản ròng: 793.2 − 47.6 = 745.6
Đối chiếu vốn: 400 + 345.6 = 745.6
```

Bằng chứng: L:264–277. Giá trị phải thu, khả năng hoàn cọc, giá bán thiết bị và nghĩa vụ chưa mô hình hóa không được xác nhận bằng bằng chứng thực tế. Ngay cả `613.2−40−7.6 = 565.6` cũng không tự trở thành số tiền có thể phân phối: còn vốn vận hành và điều kiện phân phối nằm ngoài phép trừ đó.

**VERIFIED — quỹ cá nhân, thu hồi vốn và so lương.** `650 = 400 góp công ty + 250 giữ riêng`; `10 × 24 = 240` sinh hoạt; `250−240 = 10` còn lại. Quỹ ban đầu tương đương 25 tháng ở mức chi giả định, nên “khoảng hai năm” tại D:69 hợp lý. Cuối kỳ còn một tháng chi theo cùng mức giả định. Bằng chứng: L:15–20,279–286; C:3; D:69,283–289.

Duy đã nhận `0` lương, `0` phân phối lợi nhuận và `0` hoàn vốn. Do đó chưa có dòng tiền thu hồi 400 vốn về cá nhân. Điều này không có nghĩa 400 đã mất: tài sản ròng mô hình còn 745.6. Không có cơ sở tính thời điểm hoàn vốn hoặc giá bán công ty.

So với mức lương net giả định cũ:

```text
32 × 24 = 768
345.6 / 768 = 45%
345.6 − 768 = −422.4
345.6 / 24 = 14.4 mỗi tháng, bình quân kết quả công ty trước công chủ
```

Câu “chưa bằng một nửa” tại D:289 đúng: 345.6 thấp hơn 384, tức một nửa của 768. Khoản 14.4 không phải tiền Duy thực nhận. Chênh lệch −422.4 không phải lỗ kế toán của công ty và không phải phép đo đầy đủ lợi nhuận kinh tế: chưa so đồng nhất giờ làm, quyền lợi, rủi ro vốn, khả năng duy trì việc làm hoặc khoản thực nhận khi phân phối.

Một đối chiếu bổ sung cho thấy không trừ sinh hoạt hai lần: tài sản ròng công ty cộng dự phòng riêng là `745.6+10 = 755.6`, bằng `650+345.6−240`. Mức tăng sổ sách sau chi sống là 105.6. Nếu giữ toàn bộ 650, nhận đủ 768 lương và vẫn chi 240, kết quả đối chứng đơn giản là 1178; chênh lệch vẫn −422.4. Đây là đối chứng có điều kiện, không phải dự báo tài sản hoặc định giá thị trường.

**INTERPRETATION — sự kiện, thời gian và nhân quả.** Những điểm trọng yếu sau đã được đối chiếu:

| Nội dung | Kết quả và locator |
|---|---|
| Hai năm lập trình vào 2018; bảy năm kinh nghiệm khi mở công ty 2023 | Có thể cùng xuất phát từ 2016; không thấy xung đột. D:15; C:3. |
| Phạm vi công ty bắt đầu đầu 2023, theo dõi đến cuối 2024 | Khớp 24 tháng ledger; phần 2018–2022 là tiền sử nghề nghiệp. D:3,73; L:3. |
| Lan vào tháng tư 2023, Khoa đầu 2024 | Khớp payroll và năng lực theo quý. D:95–109,161; L:7. |
| Tuyển trước khi ký mở rộng, Vân rời vị trí, Minh Thái dừng mở rộng tháng tư 2024 | Chuỗi thời gian nhất quán; việc chưa ký không bị kể thành khoản khách đã cam kết rồi phá hợp đồng. D:153–191. |
| Tiền cuối tháng sáu giảm hơn nửa | `(544−251.2)/544 = 53.8235%`; đúng. L:106,150; D:205. |
| Suy giảm tiền nửa đầu 2024 | Kết quả trước dự phòng −246; cầu nối `−246+18+60−80−8.8−36 = −292.8`, đúng mức giảm tiền. |
| AI và cơ hội Đà Nẵng ở nửa sau 2024 | Không xung đột thời gian; AI là thử nội bộ hư cấu, không được dùng làm dữ liệu về cả ngành. D:231–241; C:19; R:22. |
| Chuyển giao Q4; dừng hỗ trợ từ 2025 | Không làm mất ngược doanh thu hỗ trợ Q4/2024. D:245–271; L:261–262. |
| Kết quả công ty dương nhưng tài khoản riêng chỉ còn 10 | Do mô hình chủ không nhận lương hoặc phân phối, không phải chứng minh công ty không thể trả bất cứ khoản nào cho chủ. D:281–293; L:274–286. |

Chuỗi “tuyển người có năng lực nhưng công việc kỳ vọng không ký → tăng cam kết chi và thời gian đào tạo → phải điều chỉnh cách bán/phạm vi” có hỗ trợ nội bộ. Khoa không bị biến thành người tuyển sai chỉ vì khách đổi kế hoạch. Thành công chuyển giao làm mất gói hỗ trợ cũ nhưng vẫn có thể tạo công việc khác; bản thảo không chứng minh mô hình đã tự vận hành hoặc đã tăng quy mô thành công. Bằng chứng: D:167–181,211,245–269,293–301; C:17,25.

Các tình huống thử lại thao tác, hàng trả chưa được bán, sửa đồng thời và phục hồi sao lưu được kể như tình huống kỹ thuật hư cấu có giới hạn, không như bằng chứng hệ thống thật đã được kiểm tra. Việc diễn tập có lỗi, sửa rồi thử lại ở D:255–267 không mâu thuẫn với thành công bàn giao sau đó.

Đã đếm 6152 đơn vị cách trắng phần lời kể, loại tiêu đề và disclaimer đầu; toàn tệp có 6263. Theo tốc độ giả định của brief, phần lời kể tương đương `6152/240 = 25.63` đến `6152/200 = 30.76` phút, nằm trong mục tiêu 25–35 phút. Chưa đo đọc thành tiếng; đây không phải kết quả narration thực tế. Bằng chứng: B:3; D:5–301.

**SOURCE — số nguồn và provenance theo hồ sơ.** Đếm trực tiếp được 15 hồ sơ S01–S15, không trùng ID, chứa 27 URL khác nhau. Hai mươi bảy liên kết không phải 27 nguồn xác nhận độc lập.

Cách đếm 11 nhóm xuất xứ trong R:3 và S:45 tái lập được từ cách gom của chính hồ sơ: Fowler/Thoughtworks, thoughtbot, cơ quan Anh, Atomic Object, AWS, CMU SEI, Test Double, Barrel, ITviec, nhóm công quyền Việt Nam và Stripe. S12–S15 được gom cùng nhóm công quyền Việt Nam với S10; nhiều bài trong S02/S04/S07/S09 không làm tăng số nhóm. Đây là phân loại provenance, không phải bằng chứng rằng 11 nhóm đều độc lập về dữ liệu hoặc cùng xác nhận một kết luận.

Ba nguồn operator/founder trực tiếp được hồ sơ chỉ định là S04, S07, S08; S02 bổ sung practitioner. Case khó khăn S08 là lời kể về cắt giảm sau kỳ vọng không thành, không phải phá sản. S07 là phản chứng thích hợp đối với diễn giải “thiếu việc tất yếu phải sa thải”. S03 là phản chứng đối với phủ định mọi fixed-price. Các giới hạn quốc gia, mô hình kinh doanh và tự thuật đã được ghi. Bằng chứng: S:9–21,43; R:9,20.

Tôi chỉ xác nhận được nội dung register khai báo: không mở lại 27 URL, không xác minh độc lập tác giả, ngày, timestamp, điều luật hoặc việc các trang đã thực sự được đọc trong phiên trước. Cụ thể:

- S06 khai chỉ đọc abstract, chưa đọc PDF; không thể nâng thành bằng chứng đã thẩm định toàn bộ tài liệu kỹ thuật.
- S09 khai đọc một số trang; S10 chưa đọc báo cáo nền và thiếu phương pháp mẫu; không thể dùng làm khảo sát đại diện giá hoặc cầu custom software tại TP.HCM.
- S02/S11 tự nêu trang hiện tại không phải snapshot 2023.
- S:43 ghi invocation nghiên cứu có stdout nhưng kết thúc `turn.failed`; tôi không xác minh telemetry và không đổi trạng thái đó thành một lượt chạy thành công.
- R:39 ghi hash và locator gold; tôi không đọc gold hoặc bản 003 trong lượt này, nên không xác nhận lại nội dung hoặc hash nguồn ấy.

**Phạm vi pháp lý:** Bản thảo nhìn chung ở trong các ranh giới mà dossier đã chọn. Góp vốn/tách tiền tại D:69–85, không tự ý coi code là thư viện tại D:137–149, nghĩa vụ bàn giao còn lại tại D:269 và chưa rút vốn/chia lợi nhuận tại D:283 tương thích với R:27–35 và các mô tả S12–S15.

Câu quy định dữ liệu có hiệu lực tháng bảy tại D:147 khớp mốc mà S15 ghi. Đây chỉ là đối chiếu giữa bản thảo và dossier; tôi không xác minh hiệu lực pháp luật ngoài hồ sơ. Bản thảo không tuyên bố làm dữ liệu giả là đủ mọi nghĩa vụ, không hứa ưu đãi thuế phần mềm, không tuyên bố toàn bộ payroll đã tuân thủ, và không mô tả chuyển giao là xóa mọi trách nhiệm cũ. Không phát hiện sự mở rộng phạm vi pháp lý đáng kể; không có legal sign-off.

**Advisory A01 — khẳng định quá chắc về giá bán thiết bị.** D:281 viết “bán đi sẽ không giữ nguyên giá trị ấy”. Ledger chỉ nói không định giá bán lại theo book value, không cung cấp giá thị trường hoặc chứng minh tiền bán chắc chắn khác 48. Bằng chứng: L:10,267. Đây là diễn đạt vượt mức bằng chứng, không làm sai bảng tài chính hiện tại. Có thể sửa thành “giá trị trên sổ không bảo đảm là số tiền bán được”.

**Advisory A02 — câu kết có thể làm lệch động cơ ban đầu.** D:299 nói trước đây Duy muốn làm đủ tốt để khách luôn tìm tới mình, trong khi D:29–31,53–59 và C:5–7 đã xác lập mục tiêu giúp khách tiếp quản từ trước khi thành lập. Có cách đọc dung hòa: muốn được khách tin tưởng quay lại khác với buộc khách phụ thuộc hằng ngày. Vì vậy chưa đủ để gọi là mâu thuẫn critical. Tuy nhiên, câu kết nên làm rõ thay đổi nằm ở cách thực hiện và tổ chức trách nhiệm, thay vì gợi rằng mục tiêu tự chủ của khách chỉ xuất hiện cuối truyện.

**Scope gap G01 — lịch tiền chưa gắn từng hợp đồng và ngày nghiệm thu.** Cầu nối tháng là phân bổ giả định; số dư ứng/phải thu từ các khách khác chủ yếu là aggregate. Không thể xác nhận lịch này phù hợp một bộ điều khoản thực tế chưa được cung cấp. Đặc biệt, không có căn cứ gán 80 tiền ứng cuối 2023 cho giai đoạn mở rộng Minh Thái chưa ký. Đây là thiếu chi tiết, không phải mâu thuẫn đã chứng minh. Bằng chứng: L:5–6,13,258.

**Scope gap G02 — payroll, giờ làm, tài sản và nghĩa vụ ngoài mô hình.** Không có bảng lương gross/net, lịch giờ founder/nhà thầu, hồ sơ overtime, tuổi nợ, xác suất thu hồi, định giá bán thiết bị hoặc bảng nghĩa vụ bảo hành được lượng hóa. Do đó chỉ có thể xác nhận tính khớp của ngân sách và giả định phải trả cuối quý bằng 0, không xác nhận chi phí kinh doanh đầy đủ hoặc thanh lý được 745.6. Bằng chứng: L:6–12; R:33,43.

**Scope gap G03 — nguồn thực tế và kiểm nghề.** Giá hợp đồng, mức lương, số giờ, quyết định mua và thành quả khách hàng đều SIMULATION. S05/S06 hỗ trợ cơ chế kỹ thuật ở mức dossier mô tả, chưa xác minh quy trình khôi phục cụ thể hoặc độ sống nghề của toàn script. Chưa có founder Việt, người lao động và khách hàng cùng kiểm tra tình huống; chính R:15,43 đã công khai khoảng trống này. Không được dùng số nguồn hoặc phép tính đúng để đóng khoảng trống đó.

**Scope gap G04 — diễn giải nguyên nhân và thu nhập.** Các số tổng hợp không tách được mức đóng góp riêng của thay đổi người bảo trợ, hiring, sửa việc cũ, mất cơ hội sales và điều chỉnh giao dịch. Các cảnh cho một cơ chế hư cấu hợp lý, không phải đo lường hiệu quả nhân quả. Tương tự, quỹ riêng còn 10 là hệ quả của lựa chọn không nhận tiền từ công ty; nó không chứng minh Duy mất khả năng nhận thu nhập từ mọi phương án. Bản thảo hiện đã nêu lựa chọn không rút/chia tại D:283 và không có bảo đảm tương lai tại D:293–301; cần giữ các giới hạn đó.

**Handoff:** Trong snapshot này, không có phép tính trọng yếu nào cần sửa để khớp ledger. Host/coordinator có thể xử lý A01 và cân nhắc A02 như chỉnh diễn đạt; việc nhận kịch bản, đóng phase hoặc xác nhận ngoài thực tế vẫn nằm ngoài kết luận kiểm toán này. Tôi không chấm điểm, không xác nhận review của con người và không đề xuất mở phase tiếp theo.

**Hash hướng dẫn đã đọc thêm**, phục vụ provenance; đây không phải các nguồn chứng minh nội dung tài chính hoặc nguồn ngoài:

```text
AGENTS.md
6d5aec5e23d5a5ac5a6a4e07b1fcd7e25c0c08973ef8ea52743172d9753c748e

docs/lab-charter.md
250586acb9d98bb00a0315f61547be7ccc8ac1d9f0933f3c7b9a0ba0bff147ff

docs/scope-and-boundaries.md
9c431cac4e46a4cd986fe92c04d3bbbf24bde8e89fa12f12d73c42837fcd76e7

docs/research-methodology.md
51a23ee04bcb691f18613e0065c5a57361e3a7efdf417301caf3dc06001e86ba

/Users/trankhanh/.agents/skills/expert-orchestration/SKILL.md
64fb944abe0669b10c23fa05d485abc9b7f6226168650e173fe08b254a756f03

/Users/trankhanh/.agents/skills/expert-orchestration/references/roster.md
d789280adcce397e7815c7fb74e1851384c1f51f889a2f55e2aa13d10e1f10ec

/Users/trankhanh/.codex/agents/research_assistant.toml
1d448c09e5aa03e0401a6d949aff88ece60885e66687b2e8eb6b15eed064b101
```
<!-- END RAW integrity -->
