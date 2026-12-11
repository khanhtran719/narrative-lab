# FLAGSHIP-018 — Kế hoạch S1 và nhật ký khả dụng nguồn

Ngày lập: 11/12/2026. Trạng thái **PLAN_READY / RESEARCH_PENDING**. Đây là kế hoạch, không phải research packet hoặc receipt G1. Brief đầu vào: [brief-v2.json](brief-v2.json) và [brief.md](brief.md). Không có external source đã đọc; useful independent origins hiện tại: **0/8**.

## Câu hỏi cần trả lời trước architecture

|ID / vai trò|Cần tìm và nguồn ưu tiên|Quyết định truyện có thể thay đổi|Phản chứng / giới hạn phải kiểm|
|---|---|---|---|
|Q1 CENTRAL|Ngày làm thực tế; xuất, nhận lại, đếm, vệ sinh, cách ly đồ cần sửa, chuẩn bị giao. Ưu tiên người vận hành kho và hướng dẫn sản phẩm.|Giờ hẹn nào thực sự nhận được; có cần một cảnh quay lại kho sau tiệc để hiểu hệ quả?|Không mặc định mọi vật liệu cần cùng thời gian vệ sinh hoặc mọi kho giao nối ngày.|
|Q2 CENTRAL|Điều kiện thuê/hoàn trả, ai ký nhận, ai thanh toán; khách từ chối, đổi nơi/số lượng, phương án thay thế. Nguồn operator địa phương và trường hợp người mua nếu có.|Nhân vật thương lượng với đúng người; khách có lý do riêng và quyền chọn.|Policy một cơ sở không là thông lệ toàn ngành hoặc luật chung; quảng cáo không chứng minh khách thực sự mua.|
|Q3 CENTRAL|Khoản chi cho một lượt, công chủ/nhân viên, lưu kho, hao hụt, sửa/thay đồ; cách phân biệt tiền ứng, đặt cọc hoàn lại và doanh thu. Lời kể operator + khung kế toán phù hợp.|Đơn nhiều có giúp nhân vật sống được hay chiếm thêm tiền và giờ công?|Không lấy bảng giá thuê làm biên lợi nhuận; giá niêm yết không là giao dịch; chưa được suy thời gian hoàn vốn.|
|Q4 CENTRAL|Trường hợp giữ đồ dự phòng, mua thêm, thuê lại từ đơn vị khác; tính đồng bộ và giới hạn lịch của đối tác.|Nhân vật phải cân nhắc quyền chủ động, vốn và lời hẹn với khách.|Tìm lúc thuê bù không phù hợp hoặc mua thêm không giải quyết giới hạn; không chỉ thu thập case thành công.|
|Q5 CONDITIONAL LEGAL|Nguồn chính thức đúng địa bàn/thời kỳ, mô hình chủ thể, hợp đồng tài sản, lao động/an toàn/thuế nếu claim sẽ xuất hiện.|Có được đặt điều khoản hoặc hành vi ấy làm mắt xích quyết định hay cần thay phạm vi?|Chưa đủ applicability thì không đưa số thuế/thủ tục/quyền bồi thường thành fact. Claim trọng yếu chưa giải quyết giữ HOLD.|
|Q6 SUPPORTING|Lời kể về học nghề, đổi vai, giao việc, ngày vắng; lịch vận chuyển và nhân công độc lập với chủ kho.|Tạo năng lực, learning gap và bước chuyển có thời gian; ai có thể biết điều gì vào lúc nào?|Không bịa phỏng vấn hay tâm lý người thật; không mặc định làm nhiều đồng nghĩa giỏi điều hành.|

Tất cả Q1–Q6 hiện **GAP**. Nhãn CENTRAL là mức cần thiết cho concept đề xuất, không là kết quả nghiên cứu. Nếu nguồn làm đổi phạm vi, cập nhật brief bằng phiên bản mới trước G1/G2.

## Thu thập và tổng hợp có giới hạn

Tái sử dụng nguồn đúng phạm vi/quyền nếu đã có. Tìm local trong `projects/` và `research/` bằng các cụm `cho thuê bàn ghế`, `kho cho thuê`, `event rental`, `party rental` chưa cho hit; điều này không chứng minh toàn repository không có bằng chứng liên quan. Các brief cũ là nguồn so sánh nội bộ, không tính vào 8 xuất xứ ngành.

Đích tối thiểu: **8 xuất xứ độc lập có giá trị**, cân nhắc khoảng 10 nếu câu hỏi cần. Ưu tiên 2–3 lời kể trực tiếp người làm/điều hành, bằng chứng Việt Nam cho local applicability, trường hợp khó khăn/không mua/phản chứng và nguồn chính thức cho pháp lý có dùng. Hướng dẫn hãng chỉ hỗ trợ vật liệu/sản phẩm tương ứng. Nguồn nước ngoài chỉ hỗ trợ cơ chế có thể chuyển, không tự xác minh giá, mùa vụ hay luật tại Biên Hòa. Không tìm đủ số bằng bài SEO mỏng hoặc bài đăng lại cùng xuất xứ.

Giới hạn lượt truy xuất của chặng sàng lọc + S1 này: **20 lượt tổng**, gồm search/open/fetch hoặc retry; một call có nhiều query vẫn là một lượt và phải ghi queries. Hai lượt bên dưới đã tiêu; còn tối đa 18 sau khi có kênh truy cập được phép. Đây là hạn mức lập từ intake này, không claim đã đặt trước hai lần truy xuất cũ. Không âm thầm reset hạn mức khi đổi tool. Ở khoảng lượt 10 và khi chạm trần, tổng hợp coverage; dừng sớm khi nguồn mới không đổi quyết định hoặc giới hạn. Tool bị policy chặn thì không tìm đường vòng để vượt quyền.

Standard foundation có 1.200 giây reservation tổng cho delegated tasks, tối đa 300 giây/lượt theo cấu hình hiện hữu. Chưa dispatch hoặc reserve lượt nào; đây không phải thời gian coordinator đã dùng, thời gian viết dự báo hoặc chi phí. Chỉ mở task cần thiết theo contracts; không chạy đồng thời nhiều Codex. Reviewer độc lập chỉ được giao sau khi có actual draft.

Mỗi nguồn thực đọc cần: ID, origin family, URL/pointer hợp lệ, tác giả/tổ chức, ngày biết được, ngày truy cập, phần đã đọc, locator, scope, reliability/động cơ thương mại, quyền sử dụng, applicability và limitation. Từng finding nối Q-ID và source/locator, ghi SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED hoặc SIMULATION đúng nghĩa; ghi cả phản chứng và điều chưa biết. Không lưu full transcript/bài báo.

## Nhật ký đã thực hiện

|Lượt|Kênh và phạm vi|Kết quả thực tế|Cách xử lý|
|---|---|---|---|
|R01|Web tool; batch queries: `cho thuê bàn ghế đám cưới nghề mùa cưới thu dọn kinh doanh`; `site.ararental.org event rental inventory turnaround maintenance delivery`; `kinh doanh sách cũ người bán kho sách nghề`.|HTTP 404 `route_not_found`; không thu được nội dung nguồn. Query sách cũ là thăm dò ban đầu, không là chủ đề đã chọn hoặc bằng chứng thay thế.|Giữ failure; không tính nguồn hoặc market finding.|
|R02|Browser mở Google search: `cho thuê bàn ghế tiệc quy trình thu hồi vệ sinh`.|Bị browser security policy từ chối: saved user permission không cấp network egress tới origin. Không có kết quả/nguồn đọc được.|Dừng browser; không lách qua surface khác hoặc raw network để đạt cùng hành động bị chặn. Tiếp tục brief và kế hoạch cục bộ.|

Không có lời dẫn nguồn, phỏng vấn, bảng giá hoặc dữ liệu thị trường nào được xác minh từ hai lượt này. Không diễn giải failure thành bằng chứng không tồn tại ngành/nhu cầu. Research nội dung chỉ tiếp tục khi có nguồn cục bộ phù hợp hoặc kênh truy cập được cho phép; chưa cần thay hệ thống viết.

## Mô hình sẽ kiểm khi câu chuyện cần số

Chưa chọn giá, vốn hay quy mô đồ. Khi lập ledger, các bucket tài sản phải loại trừ nhau: sẵn sàng, đang cho thuê, chờ xử lý, cần sửa; hàng loại bỏ/bán/mất ghi thành biến động riêng. Tổng đầu kỳ + mua vào − thanh lý/loại bỏ/mất phải đối chiếu tổng cuối kỳ theo định nghĩa đã chốt. Đồ thuê bù thuộc người khác tách khỏi tài sản sở hữu; lời hẹn tương lai không tự tạo thêm đồ hiện có.

Tách tiền mặt, chi đầu tư đồ, chi vận hành, doanh thu theo kỳ, nghĩa vụ từ tiền nhận trước/đặt cọc, công chủ và rút tiền cá nhân. Giả định hư cấu vẫn là SIMULATION dù phép tính đúng. Không dựng hỏng hóc nghiêm trọng hoặc hướng dẫn vận hành nguy hiểm chỉ để làm drama; chi tiết an toàn trọng yếu cần support phù hợp.

## Điều kiện tiếp tục và dừng

- **G1:** brief/research fresh; đủ 8 useful origins; mọi CENTRAL có finding với locator và phạm vi đủ dùng; pháp lý có applicability hoặc thu hẹp claim có lý do. Chỉ số nguồn không cấp PASS.
- **Trước G2:** kiểm phần actual script gần nhất trong portfolio; chưa thể tuyên bố khác biệt sâu từ tên ngành/brief. Chọn concept/ending sau research, không viết outline để buộc nguồn phải ủng hộ.
- **Chạm giới hạn hoặc thiếu access:** bàn giao phần có và gap chính xác, giữ G1 PENDING/HOLD đúng evidence; không viết draft như đã nghiên cứu xong.
- **Nếu thiếu vật liệu người làm nghề hoặc central mechanism không đủ support:** xem lại phạm vi đề xuất; không hạ profile hay biến assumption thành source để đạt gate.

Điểm tiếp tục cụ thể: giải quyết khả dụng nguồn bằng quyền hợp lệ hoặc tài liệu phù hợp đã có, rồi ưu tiên Q1/Q2 trước. G5 của ba script Phase 13 không liên quan tới readiness của FLAGSHIP-018.
