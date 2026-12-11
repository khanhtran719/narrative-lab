# FLAGSHIP-018 — bàn giao R2.1

Ngày 11/12/2026, Asia/Ho_Chi_Minh. **CONTINUE_CURRENT_CONCEPT — READY_FOR_FIRST_DRAFT. G1 PASS, G2 PASS; G3–G5 PENDING.** Khuyến nghị sáng tác: **GO_WITH_BOUNDED_REFINEMENT**. Đây là hoàn tất nghiên cứu và thiết kế, chưa phải nghiệm thu một kịch bản.

## Quyết định và phiên bản

Tiếp tục **Những chiếc ghế phải quay về**, lấy lời hẹn và năng lực phục vụ làm trục. Nghề cho thuê tạo ra xung đột riêng: đồ đã về chưa chắc sẵn sàng; đồ thuê bù thuộc chủ khác và có lịch trả riêng. Minh phải chọn trước khi biết tình trạng toàn bộ đồ trả về, trả đủ công cho phương án và giữ nghĩa vụ đã nhận. Concept đủ chất liệu cho hành trình nghề, không cần thêm skill hoặc đổi hệ thống.

Đầu vào hiện hành: [brief v2](brief-v2.json), [research v6](research-v6.md), [G1 v6](evidence/g1-r2.1-v6.json). Đầu ra S2: [thiết kế câu chuyện](story-design.md), [M01 — mô hình kinh tế](economic-model.json), [đối soát M01/S2](evidence/s2-model-check-v1.json), [G2 v1](evidence/g2-r2.1-v1.json). Hash/version canonical tại [project state](project-state.json); G2 bind đúng brief/research/design/model/check và G1, không chỉ tên file.

G1/G2 do tác giả/coordinator **SELF_REVIEW**. Foundation xác nhận cấu trúc, hashes và gate bindings; không xác minh nguồn nói đúng hoặc bảo đảm chất lượng lời kể. Kiểm trạng thái cuối và phạm vi thay đổi tại [verification v6](evidence/r2.1-verification-v6.json). Không dùng nhãn PASS của một phép kiểm số để suy ra gate khác.

## Nghiên cứu đã đủ gì, còn thiếu gì

57 lượt truy xuất tích lũy, 20 tài liệu hữu ích, 9 nhóm xuất xứ bảo thủ so với tối thiểu 8. CORT; nhóm phỏng vấn ARA; VietPower; Naifood; Cưới Hỏi24H; Booqable/One Party; SBA; MityLite; Event Hire UK. Nhiều trang cùng nhà cung cấp vẫn tính một nhóm; chưa audit toàn bộ quan hệ sở hữu pháp nhân. Có ba nhà cung cấp Việt Nam, chưa có phỏng vấn kho nhỏ/khách hàng tại Biên Hòa hoặc quan sát thực địa.

Q1–Q4 COVERED cho **thiết kế hư cấu có công khai giả định**: trạng thái đồ; người đặt/nhận/trả/trả tiền; chi phí–tiền ứng–cọc–công chủ; giữ dự phòng/mua/thuê bù/đổi phạm vi/từ chối. Q6 PARTIAL: lời kể nghề chỉ hỗ trợ câu hỏi, không xác minh tiểu sử hay tâm lý Minh. Q5 không có claim luật thực thi nào được chọn; nghĩa vụ pháp lý thật của cơ sở năm2024 vẫn UNKNOWN, không phải được miễn hoặc đã kiểm compliance.

Những căn cứ ảnh hưởng trực tiếp tới S2:

- F18/F21/F22: kiểm/đếm, làm sạch theo vật liệu và cách ly khác với chỉ nhận lại tài sản. Thời gian xử lý của kho Việt Nam chưa đo.
- F15/F16/F23: món đồ, vận chuyển, bốc xếp và phạm vi bàn giao không cùng một đơn vị giá. Chênh lệch bảng giá không phải chi phí thực.
- F19/F20: tiền trả trước vào dịch vụ khác khoản bảo đảm hoàn lại; vốn, chi phí kỳ và công chủ phải tách. Lỗi chia khoản theo quý cho4 trên nguồn SBA đã bị loại; nguồn có uy tín không làm mọi câu đúng.
- F24: thuê bù cần đồ phù hợp, người và lịch thật sự khả dụng. Mua có thể hợp lý khi nhu cầu lặp và năng lực đủ; khách linh hoạt hoặc thêm người đã xác nhận có thể đổi kết quả. Không kết luận luôn nên thuê hoặc luôn nên từ chối mở rộng.

Nguồn công khai thiên về bán hàng/phần mềm; dữ liệu nước ngoài và tài liệu2026 không thành giá, thực hành hoặc tri thức nhân vật Việt Nam2024. Không có biên lợi nhuận, năng suất, tuổi thọ đồ hoặc mức tiền công địa phương đã được kiểm. Không tìm thêm chỉ để tăng số nguồn khi đã đủ cho quyết định thiết kế này. Giữ mọi failed attempts trong chuỗi research; không lách nguồn bị chặn.

## Câu chuyện được chọn

Người nghe giả định: người Việt phổ thông tò mò về công việc và cái giá của một lời đồng ý. Đây là audience hypothesis, chưa được thị trường xác nhận. Minh32tuổi, sáu năm giao nhận, kho nhỏ vùng ven Biên Hòa trong2024 đều là lựa chọn hư cấu của tác giả.

Lời hứa là theo một người biết làm nghề học cách chịu trách nhiệm cả vòng giao–trả, rồi xây được một phần năng lực bàn giao cho người khác. Câu hỏi trung tâm: nhận thêm cho khách A thế nào mà không làm mất lời hẹn B sáng hôm sau, đồng thời trả đúng đồ thuê bù về chủ của nó? Không hứa công thức kinh doanh, thu nhập đủ sống hoặc thành công của ngành.

Minh có kinh nghiệm kiểm đếm/giao nhận; khoảng thiếu là quyết định nhận việc, thời gian chuẩn bị và nghĩa vụ ngoài chuyến giao. Tuấn muốn giờ/việc rõ và quyền báo chưa đạt; Nga chỉ nhận ca đã xác nhận; khách có ngân sách/lịch và quyền chọn; Liên còn lịch riêng sau khi nhận lại đồ. Không nhân vật phụ nào phải hy sinh miễn phí để bài toán của Minh đúng.

|Chặng|Chức năng và hệ quả cần giữ|
|---|---|
|C1 — Sau khi tiệc hết, tháng2|Lô hàng quay về mở ra phần việc chưa kết thúc; đặt tham vọng làm trọn vòng và xây đội nhỏ.|
|C2 — Các phạm vi phục vụ, tháng3–5|Có những lượt thuận lợi và khách chọn nơi khác; Minh học hỏi rõ việc/người nhận/giờ trả thay vì chỉ bán số ghế.|
|C3 — Công còn trong kho, tháng6–8|Bỏ sót công khiến phải ở lại; trả công, theo dõi hai lượt hư cấu và tách hàng chờ kiểm/sẵn sàng làm căn cứ cho lựa chọn sau.|
|C4 — Thiếu số đồ hay thiếu giờ, 12–13/9|A muốn tăng; tổng tài sản không giải được cửa sổ phục vụ B. Minh so lựa chọn trước khi hứa.|
|C5 — Nhận thêm có điều kiện, 13–14/9|Chốt giá bổ sung và thuê80ghế/8bàn; giữ60/6 của mình sạch nhưng nhận thêm chi phí và nghĩa vụ trả Liên.|
|C6 — Hai chuyến rời kho, 15/9|Ưu tiên xử lý100/10 cho B, giữ đồ cách ly; sau đó chuẩn bị và trả lô Liên đúng chủ. Không cứu bằng lao động miễn phí hoặc làm xuyên đêm.|
|C7 — Khép vòng vật chất và tiền, 16–17/9|Còn công chuẩn bị, sửa/kiểm và hoàn cọc. Doanh thu thêm lớn hơn phần thực còn lại sau công; không tổng kết lợi nhuận năm.|
|C8 — Người khép một vòng, tháng10–12|Một lần giao việc vừa sức được hoàn tất khi Minh không đứng ở mọi bước. Có tiến bộ nghề nghiệp, chưa có doanh nghiệp tự chạy hoặc khả năng sống đủ cả năm.|

Khoảng6.700đơn vị ngăn bằng khoảng trắng; dải viết thử6.500–7.200. Với giả định220–250đơn vị/phút, dải chéo26,0–32,7phút; mục tiêu biên tập khoảng30phút, dải27–33. Chưa có audio. Cắt quá sâu dễ mất giai đoạn thuận, khoảng lặng và quá trình giao quyền; kéo dài dễ lặp số và giải thích. Không dùng tốc độ giả định để che padding.

## Mô hình định lượng và phép kiểm

M01 chỉ mô phỏng12–17/9/2024, không phải sổ sách năm. Mọi giá, số lượng, lịch, năng suất, điều khoản và nhân sự là **SIMULATION**. Nguồn hỗ trợ cơ chế/phân loại; không chứng minh các đầu vào này là thực tế thị trường.

Kho có240ghế/24bàn. A tăng từ180/18 lên260/26, B160/16 đã nhận cho sáng sau. Thuê đúng phần thiếu20/2 dùng hết hàng sạch, khiến B cần400người-phút trong cửa sổ270. Thuê80/8 giữ lại60/6 sạch, nên chỉ cần xử lý100/10 =250người-phút. Đây là một lựa chọn khả thi trong giả định, không chứng minh80/8 là nghiệm tối ưu duy nhất.

Đồ thuê bù tách quyền sở hữu, không dùng cho B, được nhận lại lúc12:30 trước hạn14:00.12ghế/1bàn của kho bị cách ly, không tự sẵn sàng; sau sửa và kiểm tiếp mới trở lại. Ba người kho không đồng thời đi giao B: vận chuyển và nhân công tại điểm khách đã nằm trong dịch vụ thuê có trả tiền. Các ca và thời gian nghỉ giữa khối đã được ghi rõ.

|Chỉ tiêu, đơn vị VND|Kết quả và giới hạn|
|---|---|
|Doanh thu hai dịch vụ trong cửa sổ|12.600.000|
|Chi tiền trong cửa sổ|6.920.000; đã có xe/nhân công thuê, công kho, vật tư và sửa|
|Phần còn trước công chủ/overhead/vốn|5.680.000|
|Giá trị cơ hội công Minh|24giờ ×60.000 =1.440.000, không ghi thành tiền đã chi|
|Phần còn sau công chủ, trước overhead/vốn|4.240.000; không gọi lợi nhuận ròng|
|Tiền đầu/cuối cửa sổ|20.000.000 →25.680.000; không phải vốn đã thu hồi hay số được rút hết|
|Riêng phần A bổ sung|2.400.000 −2.180.000 chi tăng thêm −120.000 công chủ =100.000 trước overhead/vốn|
|Cọc hoàn lại|Khách A3triệu, B2triệu; cọc đối tác2triệu; cuối cửa sổ đều đã hoàn, không cộng doanh thu|

Đối soát thực tế có bảy nhóm: replay từng trạng thái I0–I10; giờ công/công suất và người thực hiện; chronology; từng sự kiện tiền/cọc; cầu nối chi phí–phần tăng thêm; phương án nhạy cảm; thiết kế so với mô hình. Không có số âm hoặc mất quyền sở hữu trong replay; cuối kỳ240/24 sẵn sàng, đồ thuê bù còn nợ0. Lương Tuấn24giờ, Nga10giờ đã tính; công chủ24giờ tách riêng.

**Giới hạn quyết định:** W1 còn20người-phút nhưng cửa sổ kiểm/đếm/xếp xe kế tiếp không có đệm. Thời gian xử lý tăng10% cần275người-phút, vượt270; thiếu một người cũng không đạt. Giờ trở về chậm, xe/đội thuê không sẵn hoặc sửa thất bại phải đổi trạng thái/kế hoạch, không tự đánh dấu hoàn tất. Đây là sensitivity của mô hình, không kiểm nghiệm năng suất hoặc an toàn thực địa.

Trước đăng ký đã sửa mốc hoàn tất B về08:30 sau kiểm/đếm, đưa hoàn cọc A sang13:05 ngoài cửa sổ gấp và làm rõ công vận chuyển/sửa/các ca. Không thay số doanh thu/chi phí để ép kết quả đẹp hơn.

## Chất lượng sáng tác và rủi ro còn lại

Cơ chế đồ chia lô thuộc hai chủ tạo khác biệt có ý nghĩa với006 và015 trong phạm vi actual passages đã đọc, xem bảng so tại story-design. Không chấm lại portfolio.018 chọn nhận bổ sung có điều kiện và trả đúng chủ, không lặp kết từ chối chuyến/recap năm của006 hoặc ga khô–quyền dùng nhà của015. Motif công vô hình và giới hạn lịch vẫn chung; outline khác không chứng minh văn kể sau này khác hoặc độc đáo trên toàn thị trường.

Nhân quả và quyền quyết định đủ rõ cho D1; giá trị cảm xúc dự kiến đến từ việc có người chờ, một lựa chọn có giá và tín nhiệm vừa hình thành. Chưa có dữ liệu người nghe. Rủi ro sáng tác lớn nhất là dày số và bài toán quá sạch: lời kể cần giữ ít quan hệ quyết định, công việc/thương lượng cụ thể và khoảng lặng ở C1/C3. C7 phải gọi đúng tiền/công nhưng không đọc bảng; C8 phải giải một phần tham vọng, không tặng nhân vật thành công toàn diện.

## Gates, vận hành và quan sát hệ thống

|Phần việc|Trạng thái|Bằng chứng / giới hạn|Bước sau|
|---|---|---|---|
|R2.0|Đã reconcile|Giữ [record gốc](evidence/r2.0-reconciliation.json); checkpoint/state hiện hành supersede các số nguồn/budget cũ.|Không mở commission khác.|
|S1 / G1|PASS|Research v6 và assessment đúng hash; chỉ readiness cho phạm vi hư cấu đã nêu.|Mở lại nếu thêm claim vật chất ngoài phạm vi.|
|S2 / G2|PASS|Design/M01 và đối soát thực; semantic SELF_REVIEW; foundation nhận exact targets.|Đủ đầu vào đề xuất D1, chưa thực thi.|
|G3|PENDING|Chưa có full draft hoặc independent full-read critique.|Chỉ review khi có actual frozen D1.|
|G4|PENDING|Không có final script; model check này không phải S4 final integrity.|Kiểm đúng bản sau review/revision.|
|G5|PENDING|Chưa có script để owner đọc và nhận.|Không kế thừa approval của script/Phase13 khác.|
|YCIEL live use|NOT_RUN|R1 được bàn giao accepted-with-limitations ở35b8565; không gọi hoặc sửa YCIEL ở R2.1.|Chỉ cân nhắc khi có actual draft và scope phù hợp.|

State giữ ở **architecture**, không transition sang drafting. `resume` có thể đề nghị bước kỹ thuật tiếp theo là viết draft; đề nghị đó không vượt điều kiện dừng R2.1 trong checkpoint này.

Tái sử dụng S1 Industry Evidence và S2 Journey Writing, Writing Standard N1–N3/N5/N6, Standard Workflow và foundation contracts. S1 hữu ích ở xuất xứ/locator/counterevidence; S2 hữu ích ở agency, khoảng thiếu kinh nghiệm, chuỗi hệ quả và kết. Không cần ba concept đầy đủ, đội reviewer cho concept hoặc skill mới. S3/S4 chưa được thực thi. Friction thực là quyền/route truy cập, thiên lệch nguồn công khai và cần giữ đúng version khi resume; đối soát đã phát hiện chỗ giờ/công thiếu rõ trong bản nháp. Đây là quan sát một commission, không benchmark hiệu quả hệ thống.

Owner đã [bỏ trần truy xuất](evidence/retrieval-ceiling-removal-01.json), không đặt một trần số mới hoặc xin lại12lượt. Dừng thu thập tại R57 vì đủ evidence cho quyết định tiếp theo. Lượt hoàn tất S2 này không truy xuất web thêm. Delegated task reservation vẫn0/1.200giây, tasks rỗng; không phải wall time hoặc hóa đơn. Chỉ một Codex, không agent/thread/invocation cạnh tranh, không đổi model/profile và không gửi lệnh khởi động YCIEL. Baseline trước phần chưa commit là0c715aab26521638f5a6285a716201d64dd71c81; giữ lịch sử thất bại và mọi artifact đã đăng ký.

## Bàn giao bước kế tiếp

Đề xuất **R2.2 — viết D1 liền mạch bằng hệ thống hiện có**, khoảng6.500–7.200đơn vị, giữ các giới hạn G2. Không còn quyết định nội dung thường lệ nào cần owner duyệt để đóng R2.1. Việc mở R2.2 là ranh giới nhiệm vụ tiếp theo; chưa được thực hiện ở đây.

Nếu được giao R2.2, đọc brief v2, research v6, story-design, M01 và G2; giữ một tác giả. Thay timing/định lượng/claim vật chất cần revision artifact và recheck phụ thuộc tương ứng. Khi D1 thật tồn tại mới freeze/hash và chuẩn bị scope review; không tạo packet YCIEL, script hash hoặc receipt giả trước đó. Đầu vào handoff khi ấy gồm project/script/author, brief, actual frozen full script, promise, nguồn/giới hạn và ledger. Không tự mở audio, audience, production, publish hoặc push.
