# CAL-001 — protocol hiệu chuẩn reviewer

Ngày thiết kế: 2026-11-29, Asia/Ho_Chi_Minh. Trạng thái: **thiết kế, chưa có kết quả calibration trong tài liệu này**. Mục đích là phát hiện định nghĩa mơ hồ của [Narrative Quality candidate](../narrative-quality-rubric.md) trước experiment chính. Không dùng script EXP-002/003 hoặc flagship để sửa thang điểm hậu nghiệm. Không viết lại rubric cũ hay EXP-001.

## Mẫu và reviewer

Dùng bốn [samples](samples.md) nguyên gốc C17/C42/C63/C88, cùng chủ đề đời sống vườn chung, cùng brief. Độ dài body theo Python `len(text.split())`: 182/200/181/187 đơn vị whitespace; ba bản C17/C63/C88 gần cùng độ dài (181–187). Chênh độ dài nhỏ vẫn là giới hạn, không claim matched tuyệt đối. ID do người thiết kế đặt, không phải bằng chứng randomization; coordinator có thể tráo thứ tự gửi bằng phép hoán vị được lưu. Không đưa ý đồ sáng tác hoặc nhãn chất lượng cho reviewer.

Hai reviewer khác tác giả mẫu và khác nhau về context thực thi; ghi role/model configured và backend/config unknown nếu không lộ. Các lượt chấm dùng context mới, không đọc nhận xét của nhau hoặc của coordinator. Hai agent cùng hệ/model family vẫn có bias chung, không được gọi là hai người chấm thực địa hoặc independent population samples. User không yêu cầu thuê/cài dịch vụ mới.

Đây là micro-scripts hoàn chỉnh để thử đủ mười chiều trong brief nhỏ. Nếu reviewer cho rằng một chiều không áp dụng hoặc thiếu evidence, ghi NE cùng lý do, không ép tổng100. Bài thiên giải thích không tự là thất bại; phải nêu thiếu evidence của chiều nào theo brief, không gọi giáo dục là kém vì không có drama lớn.

## Trình tự và lưu dấu

1. Trước gửi reviewer, coordinator lưu snapshot/hash candidate rubric, samples, protocol và timestamp. Đây là khóa vòng calibration, **chưa phải freeze cuối cho experiment**. Nếu sau đó sửa rubric, giữ bản candidate và điểm gốc để tái kiểm.
2. Mỗi reviewer nhận đúng snapshot rubric + sample brief/body, không nhận mục đích chất lượng của từng mẫu. Chấm N01…N10, mức0/25/50/75/100 hoặc NE, points, locator P01… và lý do chưa lên mức kế. Xem các chi tiết là fiction có nhãn; không bịa nguồn để chấm integrity.
3. Lưu điểm gốc, nhận xét và file hash từng reviewer trước mọi trao đổi. Không thay raw scores bằng điểm hòa giải. Các artifact raw do coordinator đặt trong thư mục calibration, có ID người chấm và input hashes.
4. Coordinator lập bảng mẫu × chiều × reviewer; tính absolute anchor difference và weighted point difference. Chỉ thống kê mô tả. Điểm tổng chỉ so khi cả hai có đủ dimensions; nếu có NE so từng chiều có evidence chung, không tự bù.
5. Với mọi chênh từ một bậc neo trở lên, yêu cầu đọc evidence hai bên: mơ hồ do định nghĩa, khác cách lấy locator, khác brief interpretation, hay judgment hợp lệ? Không coi reviewer cho điểm thấp là sai. Ghi adjudication không buộc đồng thuận giả.
6. Chỉ sửa định nghĩa khi có lý do cụ thể từ calibration và tác động lên tiêu chí; ghi before/after, dimension và lý do. Giữ weights10/10/15/10/15/10/10/10/5/5 trừ khi có quyết định mới có căn cứ trước freeze. Nếu sửa tiêu chí vật chất, hai reviewer chấm lại trên đúng rubric mới, giữ cả vòng cũ; nếu không thể, ghi residual ambiguity và trạng thái calibration limited.
7. Freeze rubric final v0.1 và scoring protocol **trước lượt sinh đầu EXP-002/003**: lưu hash/time, corpus/source packet versions, calibration disposition và mọi giới hạn. Không sửa thang theo kết quả experiment; phát hiện mới để thành đề xuất revision tương lai.

## Câu hỏi calibration định trước

- N01/N06: người kể giải thích một nguyên tắc có đủ bằng chứng về lựa chọn/thay đổi, hay reviewer tự bổ sung causal chain?
- N02/N03: chi tiết nào thực sự hạn chế hành động? Ngôi kể và nhiều đồ vật có bị cho điểm immersion tự động không?
- N04/N07: chi phí nhỏ và im lặng có được nhận diện như stakes phù hợp, hay phải có khủng hoảng lớn mới được điểm?
- N05/N09/N10: một câu hỏi chưa đóng là open ending có căn cứ hay thiếu payoff? Reviewer chỉ ra lời hứa cụ thể nào?
- N08: nhận định “tự nhiên” có locator và nhịp câu/cụm từ cụ thể không? Có nhầm diễn đạt trau chuốt với bằng chứng đã đọc nghe không?
- Hai reviewer có tách quality khỏi genre fit, fact/fiction và critical failure không? Có dùng cùng một nhược điểm làm giảm mọi chiều mà không giải thích không?

## Tiêu chí hoàn tất và giới hạn

Hoàn tất calibration vận hành khi có hai phiếu raw độc lập cho bốn mẫu, bảng bất đồng theo chiều, quyết định sửa/giữ từng ambiguity material, snapshot và final freeze trước generation. Nếu thiếu lượt chấm/mẫu hoặc có tiêu chí chưa giải quyết, báo PARTIAL và giới hạn trước khi thực nghiệm; không đánh dấu resolved chỉ vì tạo rubric. Không cần cưỡng ép độ đồng thuận để “đạt”.

Bốn mẫu cùng chủ đề, cùng người thiết kế, hai model reviewers và chưa có human listener không đủ xác lập validity/reliability, đánh giá các genre khác hoặc claim ngưỡng chất lượng xuất bản. Không tính p-value, Cohen's kappa hay correlation như chứng minh kiểm định từ dữ liệu nhỏ, thang thứ bậc và nhãn chưa ổn định. Có thể báo agreement descriptively kèm denominators; không coi agreement là đúng. Các critical failures của rubric cũ vẫn có hiệu lực trong experiments, nhưng calibration narrative này không thay một nghiên cứu fact-check độc lập.

## Mẫu lời giao reviewer

> Bạn là reviewer biên tập. Chỉ đọc snapshot rubric và bốn samples được giao, không xem output của reviewer khác hoặc notes của người viết. Chấm mỗi ID độc lập theo cùng brief và mười chiều, anchor hợp lệ hoặc NE, points và locator theo đoạn. Giữ riêng nhận xét về brief, critical concerns và tính hạn chế của đoạn ngắn. Không giả định thứ tự ID là chất lượng; không bắt mọi văn bản phải có drama lớn. Lưu điểm gốc trước trao đổi. Không đổi sample/rubric, không tự tạo nguồn, không tạo audio. Ghi model/config biết và unknown trung thực. Trả ít nhất một điểm định nghĩa khó áp dụng nếu thực sự gặp; nếu không gặp, nói không thấy, không tạo bất đồng giả.
