# FLAGSHIP-018 — S1 partial, bổ sung nguồn Việt Nam

Ngày 11/12/2026, Asia/Ho_Chi_Minh. **KEEP_CURRENT_SYSTEM**; một coordinator/author trong thread hiện có, không dispatch. Bản hiện hành thay [research v2](research-v2.md); giữ nguyên các snapshot trước. Brief [v2](brief-v2.json) và [research plan](research-plan.md) không đổi.

**SOURCE_PARTIALLY_FEASIBLE; S1 PARTIAL; G1 HOLD_FOR_SOURCE_EVIDENCE.** Tổng cộng sáu tài liệu hữu ích, **3/8 nhóm xuất xứ** theo cách đếm bảo thủ hiện hành. Đã dùng **20/20 lượt**, còn **0**. Cần quyết định ngân sách trước truy xuất tiếp; không còn yêu cầu owner phải tự tìm URL. S2 và full script chưa thực hiện.

## Phạm vi và reconciliation

Lệnh owner hiện hành: tự tìm thêm nguồn Việt Nam trong ba lượt còn lại, nếu không đủ thì đề xuất tăng ngân sách, giữ nguyên hệ thống và chỉ chạy một Codex. Lệnh này thay khuyến nghị trong v2 về việc owner cung cấp lead; không tự cấp ngân sách mới, quyền truy cập hoặc G1 PASS.

Trước R18: HEAD `cb482b5ef090fb599a5fe8cac9a981bdfba337f2`, branch main, worktree sạch, ahead origin/main 2 local commits. YCIEL `idle` qua metadata; không gửi message khởi động lại. Foundation resume: revision 14, stage research, tasks rỗng, G1 HOLD, G2–G5 PENDING, không stale tasks/partial artifacts. Reservation vẫn 0/1.200 giây; đây không phải wall time coordinator. Không đổi model/profile.

Giữ giả định tác giả: Minh, 32 tuổi, sáu năm giao nhận; kho nhỏ sở hữu bàn ghế, thuê kho và vận chuyển; vùng ven Biên Hòa trong 2024; khoảng 30 phút. Chưa khóa pháp nhân, số lượng, giá, vốn hoặc cốt truyện. Nguồn sự kiện trọn gói chỉ dùng ở phần bàn ghế liên quan; không mở rộng sang rạp, sân khấu, điện, âm thanh hoặc nấu tiệc.

## Nhật ký và ngân sách R01–R20

R01–R05 giữ trong [v1](research.md#nhật-ký-truy-xuất-và-ngân-sách); R06–R17 giữ trong [v2](research-v2.md#nhật-ký-r01r17-và-ngân-sách). Không xóa failures hoặc reset. V2 SHA-256: `5841ade02948912688485ce8e93b64a496bd7ee2d5dd5522d2ff65d2e0bb5ad0`.

|Lượt|Thao tác thực tế|Kết quả / disposition|
|---|---|---|
|R18|Cùng in-app browser, mở trực tiếp `https://viet-power.vn/cho-thue-ban-ghe/` để tìm tài liệu operator Việt Nam; không qua Google.|Trang chuyển đến `https://viet-power.vn/cho-thue-ban-ghe-khai-truong/`. Đọc toàn thân bài qua accessibility tree, gồm bảng giá và phần thông tin nhà cung cấp. Hữu ích S05. Redirect tự động là một navigation khởi tạo, không có lần thử URL biến thể tiếp theo.|
|R19|Click link thực thấy trong S05, nhãn “cho thuê bàn ghế sự kiện”, URL `https://viet-power.vn/cho-thue-ban-ghe-su-kien/`.|Link mở tab mới; tab cũ không đổi. Inventory xác định tab mới rồi đọc toàn thân bài, các bảng và mục kinh nghiệm. Không điều hướng lại. Hữu ích S06, cùng origin S05.|
|R20|Mở trực tiếp ứng viên `https://cybershow.vn/cho-thue-ban-ghe/` nhằm tìm operator thứ hai.|Trang hiển thị 404/không tìm thấy nội dung, có link về homepage. Không có nội dung nghiệp vụ; không tính nguồn. Không mở homepage hoặc thử URL khác vì hết budget. Đây là 404 của website, khác lỗi web-tool route_not_found trước đây; không kết luận doanh nghiệp không có dịch vụ.|

Mỗi navigation/search mới tính một lượt; đọc lại trạng thái/tab đã tải, lấy href của link hiện trên trang và metadata không tính thêm. R19 chỉ một acquisition dù mở tab mới. Không retry web tool; không mở Google, browser/profile khác, curl/proxy hoặc YCIEL. Quyền Google chưa được kiểm lại hoặc phục hồi. R18–R20 không bị permission denial; không đổi saved permissions. Không gửi form, liên hệ nhà cung cấp, xin báo giá hoặc thu thông tin cá nhân.

Tổng: 17 trước + 3 mới = 20; còn 0. Hai trang hữu ích mới, một failure; không claim ba nguồn độc lập. R18/R19 tăng coverage địa phương nhưng chưa xử lý điều kiện thuê cụ thể và kinh tế đơn hàng. Dừng đúng trần.

## Source register

Ngày truy cập S01–S06: **2026-12-11**. Chỉ paraphrase/locator; không lưu/commit toàn văn, ảnh hoặc transcript. Trang công khai không mặc định public domain. SOURCE là nguồn tự phát biểu, không phải xác minh thực địa.

|ID / nhóm|Nguồn, tác giả và ngày|Phạm vi đọc / locator / giá trị|Giới hạn và applicability|
|---|---|---|---|
|S01 / O01-CORT|[FAQ — CORT Party Rental](https://www.cortpartyrental.com/faq), tổ chức CORT; không thấy ngày cập nhật.|Các câu trả lời đã mở về reservation, payment, delivery, trả đồ, thất lạc và sanitation; read scope chi tiết giữ tại v2. Hỗ trợ policy, chuẩn bị và nghĩa vụ dịch vụ.|Operator vùng Seattle/Washington; không chính sách Việt Nam hoặc bằng chứng policy 2024. Động cơ thương mại, không quan sát giao dịch.|
|S02 / O02-ARA-INTERVIEWS|[New rental operators share challenges, hopes and wins](https://news.ararental.org/new-rental-operators-share-challenges-hopes-and-wins), Connie Lannan, 2024-01-25.|Đã đọc toàn thân bài; thách thức, mentor, câu hỏi phát triển của các operator Mỹ. F03/F06.|Lời kể qua báo ngành; selection/survivorship bias. Tenting/mobile bars không đồng nhất bàn ghế. Không có sổ sách.|
|S03 / O02-ARA-INTERVIEWS|[Should you offer linens or expand your existing inventory?](https://news.ararental.org/should-you-offer-linens-or-expand-your-existing-inventory), Connie Lannan, 2024-11-04.|Đã đọc toàn thân bài; Beaver, Pearse, Fortenberry về tự sở hữu/xử lý và thuê bổ sung. F04.|Linens, quy mô Mỹ; các bên có lợi ích khác nhau. Không tự là tri thức nhân vật đầu 2024 hoặc hiệu quả ở Biên Hòa.|
|S04 / O02-ARA-INTERVIEWS|[Storage best practices: Ideas for tables, chairs and furniture](https://news.ararental.org/storage-best-practices-ideas-for-tables-chairs-and-furniture), Connie Lannan, 2024-11-24.|Đã đọc toàn thân bài; bàn, ghế, nội thất, quy trình/vị trí kho. F05.|Operator self-report; không time study hay chứng nhận an toàn. Không chuyển chi tiết xếp/tải thành hướng dẫn.|
|S05 / O03-VIETPOWER|[Cho thuê bàn ghế khai trương chất lượng giá rẻ nhất](https://viet-power.vn/cho-thue-ban-ghe-khai-truong/), byline VIETPOWER, ngày hiển thị 10/12/2021.|R18 đọc toàn thân bài, các loại đồ, mục “Lưu ý khi lựa chọn bàn ghế khai trương”, bảng giá và giới thiệu cuối. Locator chính: mục con 3 “Chất lượng bàn ghế”, mục con 5 “Giá thuê bàn ghế”; bảng ghi ĐVT/đơn giá theo ngày. F07/F09.|Nguồn bán dịch vụ Việt Nam, nhấn Hà Nội; có địa chỉ chi nhánh TP.HCM nhưng không xác minh vận hành Biên Hòa. Ngày đăng 2021 không chứng minh nội dung hiện đọc là bản 2021/2024: trang có tham chiếu nội dung 2027, không có lịch sử sửa đổi đã kiểm. Lời quảng cáo công suất, nhu cầu/độ phổ biến và nghĩa vụ đền bù không được nhận làm fact.|
|S06 / O03-VIETPOWER|[Dịch vụ cho thuê bàn ghế sự kiện chuyên nghiệp, giá tốt](https://viet-power.vn/cho-thue-ban-ghe-su-kien/), tổ chức VietPower; không thấy ngày đăng, mục giá ghi 2025.|R19 đọc toàn thân bài, hai bảng giá, mục “Đơn vị cho thuê bàn ghế sự kiện uy tín tại Hà Nội” và “Kinh nghiệm thuê bàn ghế sự kiện không nên bỏ qua”. Locator: bullet làm sạch trước giao; bullet vận chuyển/lắp đặt/thu hồi; mục kinh nghiệm 3 về thời gian/phí/xử lý hư hỏng, mục 4 về dịch vụ đi kèm. F08/F09.|Nguồn trực tiếp cho lời chào bán, không SOP kho hoặc hợp đồng đã ký. Quy mô nhà tổ chức lớn khác kho nhỏ. Bảng ghế ghi VNĐ/bộ nhưng chưa rõ bộ gồm bao nhiêu/thuê bao lâu; không chuyển thành đơn giá chiếc/ngày hoặc dùng cho ledger 2024.|

**Count:** ba nhóm O01/O02/O03. S05 và S06 cùng thương hiệu/domain và byline tổ chức, chỉ một origin. S02–S04 giữ cách nhóm bảo thủ của v2; không tách các nhân vật được phỏng vấn thành nguồn mới trong lần này. Không có bằng chứng quan hệ nguồn mới để thay count. CyberShow chỉ là lead thất bại, không S07. Đây là count cho readiness hiện hành, không quy luật mọi bài cùng báo luôn có cùng xuất xứ.

## Findings, phản chứng và implications

F01–F06 được kế thừa, không nâng mức bằng chứng; locator đầy đủ tại [findings v2](research-v2.md#findings-và-phản-chứng):

|ID / Q|Kết luận có giới hạn|Locator / giới hạn cho tác giả|
|---|---|---|
|F01 / Q1|SOURCE: CORT công bố làm sạch/kiểm tra/vệ sinh. INTERPRETATION: nhận lại và sẵn sàng giao tiếp có thể là hai mốc.|S01, sanitation/trả đồ sạch. Chưa có thời gian xử lý hoặc kho Việt Nam.|
|F02 / Q2–Q3|SOURCE: quote/reservation, giao nhận và các khoản dịch vụ có điều kiện riêng.|S01, ordering/delivery/payment. Không áp deposit Mỹ thành cọc/luật Việt Nam.|
|F03 / Q2–Q4–Q6|SOURCE: operator gặp giới hạn người/quy trình, cân nhắc mua và thuê bù.|S02, thách thức/mentor. Phản chứng cho giả thuyết chỉ cần thêm ghế; chưa có kết quả tài chính kiểm chứng.|
|F04 / Q1–Q3–Q4|SOURCE: lời kể về tự xử lý linens và thuê bổ sung có trade-off vốn, kho, công.|S03, ba operator. Tự sở hữu vẫn có thể hợp lý; bên cung cấp thuê ngoài có lợi ích bán hàng.|
|F05 / Q1–Q2|SOURCE: vật liệu và vị trí kho liên quan cách bảo vệ/chuẩn bị.|S04, bàn/ghế/quy trình kho. Không suy định mức công hoặc chuyển hướng dẫn tải/xếp.|
|F06 / Q6|INTERPRETATION: chuyển từ làm việc sang tổ chức người/quy trình là câu hỏi nghề đáng kiểm.|S02, thách thức/câu hỏi cuối. Không xác minh lịch sử hay tâm lý Minh.|
|F07 / Q2–Q3|SOURCE: ViệtPower khuyên kiểm tra khi bàn giao và làm rõ giá gồm những dịch vụ gì. INTERPRETATION: một con số thuê đồ chưa đủ xác định tổng nghĩa vụ hoặc phần còn lại cho chủ.|S05, Lưu ý mục 3 và 5. Lời nói về bồi thường trong bài thương mại không phải legal finding. Chưa có điều khoản cọc/hủy, khách cụ thể, phí hay chứng từ chi.|
|F08 / Q1–Q2|SOURCE: ViệtPower quảng bá làm sạch/chuẩn bị trước giao và vận chuyển–lắp đặt–thu hồi; khuyên thống nhất thời gian, phí và hỗ trợ sau sự kiện.|S06, mục đơn vị cung cấp và kinh nghiệm mục 3–4. Đây là bằng chứng tồn tại lời chào dịch vụ tại Việt Nam, không xác nhận thực hành. Chưa biết quá trình sau nhận lại, phân loại đồ hỏng, công suất hay thời gian quay vòng. HYPOTHESIS nhiều trạng thái được hỗ trợ thêm nhưng chưa khóa chuỗi.|
|F09 / Q3–Q4|INTERPRETATION: không thể so sánh trực tiếp giá hai trang khi mẫu số/thời gian/gói chưa khớp. Một trang nêu giá chiếc/ngày; trang kia có bảng ghế VNĐ/bộ thiếu định nghĩa.|S05, bảng giá và Lưu ý mục 5; S06, bảng ghế và đoạn mở mục giá 2025. Không tự sửa giá, giả định số ghế trong bộ hay chọn giá thuận cho plot. Không tính lãi/hoàn vốn từ hai bảng này.|
|F10 / Q2–Q4|INTERPRETATION: tính đồng bộ và phạm vi dịch vụ có thể giới hạn khả năng thay đồ; mua/thuê bù thêm ghế không tự bảo đảm đáp ứng toàn lời hẹn.|S06, bullet thiết bị đồng bộ và kinh nghiệm mục 1/4; S05, màu sắc/kiểu dáng. Đây là gợi ý câu hỏi đối tác, chưa có trường hợp thuê bù thất bại thực tế. Phản chứng: lựa chọn kiểu đồ và gói dịch vụ có thể linh hoạt; không mặc định mọi khách buộc giống hệt.|

Phản chứng/khác phạm vi cần giữ: S05 nhắc giá có thể tách phí; S06 quảng bá dịch vụ trọn gói. Hai cách chào bán có thể tương thích với các gói khác nhau, không đủ căn cứ gọi sai hoặc chọn một làm chuẩn toàn ngành. Quảng cáo khả năng đáp ứng lớn không phủ định giới hạn kho nhỏ, cũng không chứng minh thiếu công suất đang phổ biến. Không finding ngành nào gắn VERIFIED. Không có phỏng vấn mới, xác nhận độc lập, hành vi khán giả hoặc dự báo nhu cầu.

## Coverage và gaps hiện hành

|Q|Trạng thái|Tiến bộ có căn cứ|Thiếu trước G1|
|---|---|---|---|
|Q1 CENTRAL|PARTIAL|F01/F04/F05/F08: có thêm operator Việt Nam nói làm sạch, chuẩn bị trước giao và thu hồi.|Quy trình sau thu hồi/kiểm tra/phân loại/sửa, nguồn người làm kho nhỏ, thời gian và trạng thái đủ dùng. Không tự đặt một đêm xử lý làm fact.|
|Q2 CENTRAL|PARTIAL|F02/F03/F07/F08: kiểm tra bàn giao, thống nhất lịch và phạm vi giao–thu hồi có thêm scope Việt Nam.|Điều kiện đặt/ứng/cọc/hủy/trả trễ cụ thể; ai ký nhận, ai chịu chi; bối cảnh 2024 và khả năng thay đổi của khách.|
|Q3 CENTRAL|PARTIAL|F02/F04/F07/F09: cần tách tiền đồ, dịch vụ và mẫu số giá; đã nhận diện dữ liệu không đủ dùng.|Chi phí đơn, công chủ, chi kho/xe/vệ sinh/sửa, kỳ thu chi, vốn/tuổi thọ, nghĩa vụ hoàn tiền. Không có ledger hoặc margin.|
|Q4 CENTRAL|PARTIAL|F03/F04/F10: sở hữu/thuê bù có trade-off; đồng bộ/phạm vi là câu hỏi mới cần kiểm.|Trường hợp người vận hành Việt Nam mua/thuê lại/từ chối, chi phí và lịch đối tác, khi nào phương án không dùng được.|
|Q5 CONDITIONAL LEGAL|UNSUPPORTED|Không nhận lời quảng cáo bồi thường làm luật; chưa đưa operative legal claim vào concept.|Chủ thể và điều/hiệu lực đúng 2024 nếu cần; không suy miễn nghĩa vụ hoặc đã legal-check.|
|Q6 SUPPORTING|PARTIAL|Lời kể Mỹ và câu hỏi tổ chức năng lực còn giá trị; chưa thêm practitioner voice Việt Nam.|Khoảng cách nghề của Minh vẫn là HYPOTHESIS/SIMULATION, không chân dung người thật.|

## Quyết định và bước tiếp

Khuyến nghị nội dung: **CONTINUE_CURRENT_CONCEPT có điều kiện**, tiếp tục kiểm chứng cơ chế “đồ thuộc sở hữu chưa chắc sẵn sàng cho lời hẹn mới”. Việc đọc được nguồn Việt Nam làm tăng tính khả thi của nghiên cứu; chưa đủ chọn hướng A/B/C, content promise, ending hoặc architecture. Không thu hẹp thời lượng/profile để vượt ngưỡng 8.

Trạng thái vận hành: **HOLD_FOR_SOURCE_EVIDENCE / OWNER_DECISION_REQUIRED — retrieval budget exhausted**. S1 còn partial; [G1 v3](evidence/g1-r2.1-v3.json) HOLD, S2 NOT_RUN, G2–G5 PENDING. READY của artifact chỉ là report đã hoàn chỉnh/fresh để đọc và bind hash.

Đề xuất **+12 lượt, tổng trần 32**, chưa được duyệt hoặc sử dụng. Phân bổ, checkpoint sau 6 lượt, điều kiện dừng và lead chưa mở nằm trong [handover v3](phase-r2.1-handover-v3.md). Không truy xuất R21 trước quyết định owner; không cần owner tìm URL thay tác giả. Ngân sách reservation vẫn 0/1.200 giây, hệ thống không đổi.
