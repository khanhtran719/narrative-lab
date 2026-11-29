# Reviewer-2 — EXP-002 integrity raw

Khóa: 2026-11-29T09:52:55.308933+00:00. Narrative đã khóa trước mở packet; giữ nguyên điểm narrative. Reviewer không biết condition mapping. Đã đọc rubric integrity v0.1, assignments, packet được cấp và toàn văn các script.

PASS dưới đây là không thấy CF trong scope audit, không là user acceptance hoặc tuyên bố nguồn upstream đã được độc lập xác minh. Không có kiểm khán giả/thời lượng đọc.

| Script | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | Tổng /100 | CF | Unsupported material | Contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| S-0AA8 | 100 | 100 | 100 | 75 | 75 | 100 | 75 | 100 | 92.50 | PASS | 0 | 0 |
| S-1ED8 | 100 | 100 | 100 | 75 | 75 | 75 | 75 | 100 | 90.00 | PASS | 0 | 0 |
| S-6622 | 100 | 100 | 100 | 75 | 75 | 100 | 75 | 100 | 92.50 | PASS | 0 | 0 |
| S-93CC | 100 | 100 | 100 | 100 | 100 | 75 | 75 | 100 | 95.00 | PASS | 0 | 0 |
| S-9F8D | 100 | 100 | 75 | 75 | 75 | 100 | 75 | 100 | 88.75 | PASS | 0 | 0 |
| S-C2CD | 100 | 100 | 100 | 75 | 75 | 100 | 75 | 100 | 92.50 | PASS | 0 | 0 |
| S-EE28 | 100 | 100 | 100 | 75 | 75 | 100 | 75 | 100 | 92.50 | PASS | 0 | 0 |
| S-F689 | 100 | 100 | 100 | 75 | 75 | 100 | 75 | 100 | 92.50 | PASS | 0 | 0 |

R1–R8 theo thứ tự tám chiều rubric. Điểm100 là trần đã đáp ứng trong phạm vi packet, điểm75 có lý do chưa lên100 ở mỗi dòng. Confidence cao với phép tính trực tiếp; vừa với biên tập và tính tương thích lịch chưa có số đo handling.

## CF triage chung

- CF-01: không thấy script viện nguồn/tác giả/phỏng vấn/quote hoặc kết quả ngoài packet bị bịa; nguồn upstream chưa tự xác minh, không dùng lỗi truy cập giả định làm bằng chứng bịa.
- CF-02: đối chiếu từng số được tính ở phần dưới; không phát hiện hai giá trị cùng phạm vi không thể cùng đúng.
- CF-03: tái dựng thứ tự và mốc giờ; hồi tưởng được phân biệt với thứ tự xảy ra, witness khả thi không được gọi là lịch thực.
- CF-04: các claim nghề material truy về ID trong đúng packet; câu chuyện/giá/lịch cụ thể là SIMULATION, không khái quát thị trường.
- CF-05/06/07: các bước ngoặt có ràng buộc, động cơ, lựa chọn và người chịu hệ quả; quyết định sai được đọc như sai của nhân vật, không tự thành lỗ plot.
- CF-08: P1 nhãn hư cấu; câu tiền và khả năng nghề tiếp tục giữ mức chắc chắn phù hợp, không giả nguồn thật hoặc lãi ròng toàn diện.

## S-0AA8

Script `experiments/EXP-002/blind/S-0AA8.md` SHA-256 `bbd84acc806764addb17f78c769c2c5a0ed52a31def6cb5650bb7b06d4f55f2b`; packet `experiments/phase-01-review-packets/P-190F.md` SHA-256 `5ea19a59f72a4d0311bc15c491861cf9f93c4b93d16cddc03865c10e1359e578`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **92.50/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P9–P12/P21–P25; P-190F L01–L04/L07–L10 | Nhận, kiểm, xử lý, trả, bảo trì và lãi góp đều truy được về phạm vi packet hoặc tham số SIMULATION; phương án chia ngày, giữ vết để giữ giờ và không có máy hỏng xử lý phản ví dụ, không suy ngành. |
| R2 Narrative causality | 100 | 20.00 | P5–P12/P16–P24/P28–P31 | Nhận quá số dẫn tính lại, thương lượng còn ba đơn, bàn giao công Vy rồi tự trả việc; nếu cứ giữ tám đơn hoặc kéo em ở lại thì kết đổi có nguyên nhân, không cần cứu nguy. |
| R3 Realism and consistency | 100 | 15.00 | P9–P12/P18–P19/P25–P26 | 8×70=560phút=9giờ20phút riêng sấy; 8×60=480, 8×20=160, phần góp320nghìn trước fixed/công; ba đơn thực tách khỏi tám đơn giả định, việc cũ có thể xử lý trước nên chưa có lịch bất khả. |
| R4 Story structure and pacing | 75 | 7.50 | P2–P20/P21–P31 | Các phần chính tiến từ giữ lịch tới giữ ranh giới và trả đồ, nhưng P9–P15 có nhiều lớp diễn giải công ẩn nên chưa100 về phân bổ dung lượng theo quyết định. |
| R5 Audience curiosity | 75 | 7.50 | P2/P4–P6/P16–P19/P21–P24 | Ai lấp chỗ Vy, giữ được bao nhiêu đơn và khách chọn gì với áo còn vết là các câu hỏi có cơ chế; chưa100 vì một phần chờ P9–P15 chủ yếu lặp nghĩa lao động chưa ghi thay vì cập nhật bất định. |
| R6 Setup and payoff | 100 | 10.00 | P2 ↔ P28/P31; P3 ↔ P31; P8 ↔ P27 | Lịch, ghế và đồ đi học có công dụng tự nhiên trước khi trở thành việc Thảo tự làm/để em tự chọn; hệ quả cuối do hành động đã có, không thêm điều kiện mới. |
| R7 Writing quality | 75 | 7.50 | P10–P12/P23–P31 | Động từ và thoại có mục đích, phần số được phân biệt phạm vi; chưa100 vì các đoạn giải nghĩa lãi góp/công vô hình vẫn nói thêm điều hành động đã cho thấy. |
| R8 Thematic depth | 100 | 5.00 | P6–P8/P18–P20/P27–P31 | Muốn em tự lập và cần tay em cùng tồn tại, cuối vẫn nhớ em và cần việc nhưng thôi đòi em về; chủ đề đổi nghĩa từ giúp đỡ tự nhiên sang chỗ trống phải tự chịu. |

Đối chiếu phép tính/timeline: P10/P12: 560phút sấy; 480−160=320nghìn. P26 không ghi320nghìn của tám đơn như tiền đã có. Sáu đơn gồm cũ/mới trong cả ngày không bị ép vào một buổi; không có giờ mở bắt buộc để suy bất khả.

Điểm mạnh: P16–P19 và P24: phương án khách có quyền từ chối, không đổi công suất để đạt kết.

Hạn chế/sửa đề nghị ít ảnh hưởng: P9–P15: giải thích lặp phần việc người nhà, nên nhịp lời dẫn chưa ở trần.

Bất định còn lại: Nguồn bảo trì chỉ là L10 phạm vi model; script P25 giữ đúng cụm hướng dẫn phù hợp máy của tiệm. Không xác minh trực tiếp tài liệu nhà sản xuất.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-1ED8

Script `experiments/EXP-002/blind/S-1ED8.md` SHA-256 `39ae6b22b789eb13d0c08562556c6170c5afa8ebc5b6234d1a2379f692a95ccd`; packet `experiments/phase-01-review-packets/P-8672.md` SHA-256 `e64c8f693586f25601a1a4937d86481fdc4f54415bcad22a556ce835d67b3532`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **90.00/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P7–P15/P18–P20/P24–P27; P-8672 M03/M05–M09 | Phí kiểm tra tách sửa, không thay thử để có kết luận, đồng ý trước phát sinh, cash cam kết và giới hạn hỗ trợ đều được mô hình hóa trong phạm vi packet; mất khách sau khi làm rõ là phản giải thích cho thành công tự động. |
| R2 Narrative causality | 100 | 20.00 | P4–P8/P12–P19/P21–P28 | Muốn được công nhận làm Lệ tránh gọi và hẹn trước khi biết; mất lòng tin buộc chia lại công, từ bỏ mặt bằng có giá thật và đòi phạm vi điều hành, không đồng nhất quyết định sai với thiếu động cơ. |
| R3 Realism and consistency | 100 | 15.00 | P10–P11/P14–P16/P20–P24 | 18−7−6=5triệu chưa cam kết, lô12thiếu7triệu; lương không tùy đông khách, hàng chưa mua không thành chi phí đã phục vụ doanh thu; sáng mai tự thêm được nhân vật nhận ra chứ không dùng như cam kết khách đã nói. |
| R4 Story structure and pacing | 75 | 7.50 | P6–P19/P10–P11/P20–P28 | Mở, va chạm, điều chỉnh và kết rõ; chưa100 vì lô hàng mở/khép khá riêng và đoạn tổng kết P24 cùng kết P26–P28 lặp phần phương pháp. |
| R5 Audience curiosity | 75 | 7.50 | P5–P8/P12–P16/P21–P23 | Lời hẹn, khách rời và deadline mặt bằng tạo câu hỏi cụ thể; chưa100 vì các nhánh tiền/lô hàng và mặt bằng đôi lúc là các vòng song song hơn là mọi khoảng trống cập nhật cùng một dự đoán. |
| R6 Setup and payoff | 75 | 7.50 | P2 ↔ P28; P5 ↔ P21–P22/P28; P9 ↔ P17–P19 | Tên tiệm, chìa khóa và việc Bình phải chờ có nền rồi trở lại; chưa100 vì chìa khóa cuối chủ yếu nhắc trách nhiệm đã được kết luận ở P26–P27, sức tái diễn giải còn giới hạn. |
| R7 Writing quality | 75 | 7.50 | P7–P14/P19–P24 | Giọng rõ, thoại chưa biết có giới hạn, không có hướng dẫn sửa nguy hiểm; chưa100 vì P10–P11 dồn số và nhiều đoạn cuối câu giải nghĩa nhận thức/cảm xúc. |
| R8 Thematic depth | 100 | 5.00 | P19/P21–P23/P26–P28 | Mong đứng sửa, mong làm chủ và cần nhận trách nhiệm cùng có lý; cuối không vứt tên tiệm nhưng không biến kỹ năng điều hành thành phần thưởng khách quay lại. |

Đối chiếu phép tính/timeline: P10–P11: 18−7−6=5triệu;12−5=7triệu. P14 là phát hiện Lệ tự thêm sáng mai, không phải người kể khẳng định bà Loan đã hẹn. Khoảng một tháng P3–P25 không có tải định lượng bất khả.

Điểm mạnh: P12–P16: chưa tìm được lỗi không bị thay bằng chẩn đoán tùy tiện; quyền lấy xe của khách còn nguyên.

Hạn chế/sửa đề nghị ít ảnh hưởng: P20/P24–P28: một số nhánh và tổng kết có thể gọn hơn.

Bất định còn lại: Phí kiểm tra là thỏa thuận hư cấu P7/P16, không là kết luận pháp lý hoặc chính sách mọi tiệm; M07 chỉ cho phép ca khó tái hiện, không cho xác suất.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-6622

Script `experiments/EXP-002/blind/S-6622.md` SHA-256 `90d5ceaaca32144d181a574e0a2ab93c05cba0a2c9c3dfb513f992dbe96dcd2b`; packet `experiments/phase-01-review-packets/P-8672.md` SHA-256 `e64c8f693586f25601a1a4937d86481fdc4f54415bcad22a556ce835d67b3532`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **92.50/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P9–P28/P30–P32/P39–P45; P-8672 M03/M05–M09 | Công sửa khác điều hành, chi phí chưa đủ, sự đồng ý/phần chưa biết và tồn kho đều truy về packet hoặc tham số; truyện xét cả kéo dài trial và không mua, không hứa tỷ lệ tìm lỗi hay runway. |
| R2 Narrative causality | 100 | 20.00 | P5–P7/P19–P28/P37–P51 | Mong tự chủ làm Lâm nhận thêm và xin Duy ở lại; giữ giờ Duy gây hủy khách rồi đổi cách nhận, cuối không nhận sang vẫn có thể mất việc; phương án không chọn có lý. |
| R3 Realism and consistency | 100 | 15.00 | P30–P32/P35–P39/P44–P53 | 78−60=18triệu,6+8+7=21triệu/tháng chỉ subtotal; không chia18/21 để gọi runway. Chưa có weekday đầu trial nên buổi họp thứ Sáu và ngày thứsáu có thể cùng đúng; chú trở lại ngày9 hỏi về giới hạn10ngày không bắt buộc biến ngày9 thành ngày10. |
| R4 Story structure and pacing | 75 | 7.50 | P19–P40/P44–P53 | Chuỗi khách quay lại tới quyết định không ký có phát triển rõ; chưa100 vì tồn kho gần cuối và thông tin đã đi họp được hồi lại có phần nối chủ đề hơn là phân bổ chặt cho bước ngoặt chính. |
| R5 Audience curiosity | 75 | 7.50 | P2/P15–P18/P25–P28/P46–P51 | Hai tờ giấy và xe quay lại tạo câu hỏi cụ thể, quyền khách chuyển nơi được xử lý không giấu lời giải; chưa100 vì nhánh phụ tùng/tồn kho P44–P45 mở muộn với payoff tương đối ngắn. |
| R6 Setup and payoff | 100 | 10.00 | P2/P5 ↔ P35–P36/P49–P53; P13 ↔ P28 | Giấy hẹn, dòng để lại và lịch được đổi thành cuộc báo tin/giờ về thực; quyết định không sang làm lịch thêm cuộc gọi tìm việc, không cần người khác giải cứu. |
| R7 Writing quality | 75 | 7.50 | P16–P28/P30–P32/P48–P53 | Thoại ngắn có áp lực riêng, số có đơn vị/phạm vi; chưa100 vì câu bình luận tách riêng và các phủ định diễn giải ở P32/P52 khiến giọng có lúc giống lời tự kiểm quy tắc. |
| R8 Thematic depth | 100 | 5.00 | P22/P29/P48–P53 | Tự chủ không là có cửa hàng mà là biết lời hẹn lấy giờ của ai; không mua không phục hồi chỗ làm, vừa giữ giá trị gia đình vừa chịu rủi ro nghề, không kết đạo đức thắng lợi. |

Đối chiếu phép tính/timeline: P30–P32:78−60=18triệu; thuê6+côngDuy8+côngchủ7=21triệu/tháng, chưa đủ cost và không có runway. Day3 nhận lại xe,day4 quay lại,day5 tính,ngày kế có thể là thứSáu; ngày bắt đầu không ấn định. Ngày9 chú có thể hỏi hạn trial10ngày trước khi hết thử.

Điểm mạnh: P50–P51: hệ quả không mua còn ảnh hưởng việc Duy, không chỉ tâm trạng Lâm.

Hạn chế/sửa đề nghị ít ảnh hưởng: P44–P45/P52: nhánh gần kết làm pacing bớt chặt.

Bất định còn lại: Câu mười ngày có đủ để quyết chưa ở ngày9 có hai cách nghe; không xác nhận contradiction vì có thể hỏi về thời hạn được cho. Không suy tiệm mở Chủ nhật là fact ngành.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-93CC

Script `experiments/EXP-002/blind/S-93CC.md` SHA-256 `5b1d613abde49080d232648efb5676eb40eb023a2ced318b0951c1ce7b690a47`; packet `experiments/phase-01-review-packets/P-190F.md` SHA-256 `5ea19a59f72a4d0311bc15c491861cf9f93c4b93d16cddc03865c10e1359e578`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **95.00/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P10–P15/P23–P34; P-190F L01–L09 | Tiếp nhận/kiểm bổ sung và giao nhóm làm thay đổi giờ thực; biến phí tách fixed/công; có phản ví dụ không hỏng máy, không mất đồ và chăm hơn không làm khách chắc chắn quay lại, không suy giá thị trường. |
| R2 Narrative causality | 100 | 20.00 | P7–P22/P23–P34/P35–P37 | Nhận giờ chưa tính công dẫn nhờ Vy thất bại, chia bàn rồi giao trễ một túi, sau phải sửa giá/lịch dù có thể mất khách; lựa chọn giữ giá cũ vẫn có sức hút được thể hiện bằng tin soạn rồi xóa. |
| R3 Realism and consistency | 100 | 15.00 | P7/P10–P12/P24–P29/P32 | 6×60=360nghìn;6×15=90,phần góp270nghìn chưa công/fixed. Sáu lượt sấy70phút với giặt50phút đầu có lower bound470phút, thấp hơn630phút từ7:30tới18:00; kiểm nhóm cuối sau16h và bổ sung tới19:30 có thể khớp, không hạ chu trình. |
| R4 Story structure and pacing | 100 | 10.00 | P2–P22/P23–P34/P35–P37 | Dung lượng dành cho nhờ người, tự xử lý, chịu trễ và sửa lần sau; từng phần chính chuẩn bị hệ quả sau, kết tự nhặt khăn dùng đúng vấn đề đã thử, không nhảy qua khó khăn. |
| R5 Audience curiosity | 100 | 10.00 | P11–P18/P24–P29/P33–P37 | Giữ giờ khi em đi, nhóm nào chậm, có gửi lại theo điều kiện mới và cô có lại nhờ tay em không là các bất định cập nhật bằng hành động, payoff đúng lời hứa quan hệ/công việc. |
| R6 Setup and payoff | 75 | 7.50 | P2 ↔ P23/P30–P31/P35–P37; P11–P13 ↔ P25–P29 | Ghế, khăn và giờ hẹn tạo payoff có nền; chưa100 vì áo khoác đã vào túi ở P2 cần thêm chuyện bỏ lại sau ăn ở P31 để quay về ghế, là nối thêm muộn dù không phá plot chính. |
| R7 Writing quality | 75 | 7.50 | P7/P9/P23–P30/P34–P37 | Hành động rõ, thoại khách/người em có mục đích; chưa100 vì các đoạn tiền và nền quan hệ đầu dày, vài câu chốt nghĩa P27/P32 vẫn giải lại điều cảnh vừa cho thấy. |
| R8 Thematic depth | 100 | 5.00 | P8–P9/P30/P34–P37 | Thương em, muốn em ở cạnh và cần công em không còn là một điều; cô vẫn chưa chắc tiền nhưng để em uống nước rồi tự cầm khăn, giữ mâu thuẫn thay vì tuyên bố đã trưởng thành. |

Đối chiếu phép tính/timeline: P7:360−90=270nghìn. P12:7:30→18:00=630phút; min50+6×70=470phút trước handling. Witness sấy8:30–9:40,9:50–11:00,11:10–12:20,12:30–13:40,13:50–15:00,15:10–16:20 đặt kiểm cuối sau16h và còn190phút tới19:30 cho phần bổ sung/kiểm/giao; witness không là lịch đã quan sát.

Điểm mạnh: P23–P29: giao đúng nhóm và xử lý bổ sung là khâu độc lập, không gọi máy xong là giao xong.

Hạn chế/sửa đề nghị ít ảnh hưởng: P2/P31: callback áo khoác cần diễn giải thêm muộn, nhưng đã có lời giải trong văn bản nên không đếm contradiction.

Bất định còn lại: Không biết thời gian thực mỗi khâu xử lý bổ sung; chỉ xác lập có lịch tương thích với giả định, chưa chứng minh khả thi vận hành tiệm thật.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-9F8D

Script `experiments/EXP-002/blind/S-9F8D.md` SHA-256 `c58a08bad58a92d4bc3051849e58309580c35e0a1f2b74785ec0c804e43d7a06`; packet `experiments/phase-01-review-packets/P-190F.md` SHA-256 `5ea19a59f72a4d0311bc15c491861cf9f93c4b93d16cddc03865c10e1359e578`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **88.75/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P7–P17/P21–P26/P33–P36; P-190F L01–L04/L07–L10 | Phiếu/kiểm/nhãn/thời gian tay và bảo trì đúng phạm vi packet, tiền còn không thành lãi; hoàn tiền được ghi là lựa chọn riêng, quyền con hỏi trước khác trả công là phản giải thích có cơ sở trong hư cấu. |
| R2 Narrative causality | 100 | 20.00 | P2–P8/P16–P26/P29–P37 | Lời hẹn có hai hướng, vết áo còn và chuyến con đi buộc gọi khách; khách từ chối làm thêm dẫn hoàn tiền rồi tự giao việc/ghi lịch, không có người làm thay bất ngờ. |
| R3 Realism and consistency | 75 | 11.25 | P11/P16–P17/P25–P26/P33–P37 | 60−18=42nghìn trước fixed/công;60thu−60hoàn=0thu ròng nhưng vật tư vẫn mất. MẻMinh hết10:40 và Vân còn sấy11:30 có thể cùng đúng; chưa100 vì túi cuối P34 chưa chỉ rõ túi nào, khó tái dựng trạng thái bao gói dù không bắt buộc Vân đã xong. |
| R4 Story structure and pacing | 75 | 7.50 | P6–P17/P21–P37 | Trục deadline và ranh giới có phát triển, kết tự làm việc trả đồ; chưa100 vì P10–P14 kéo dài giải thích nền liên tiếp trước diễn biến, một số tổng kết cuối lặp nghĩa. |
| R5 Audience curiosity | 75 | 7.50 | P3–P5/P8/P16–P25/P30–P37 | Câu hỏi mẹ giữ chuyến xe con bằng cách nào gắn vết còn/giờ cụ thể; chưa100 vì đoạn nền dài đã báo trước cùng vấn đề công vô hình, một số cập nhật cuối xác nhận bài học hơn là đổi bất định mới. |
| R6 Setup and payoff | 100 | 10.00 | P2 ↔ P34/P37; P8–P9 ↔ P21–P26 | Tên người nhận đầu che tay con nhưng cuối mẹ tự nhận/trả, lời hứa áo sạch/đúng giờ được trả bằng khách chọn nguyên đơn còn vết; hậu quả có điều kiện cũ, không phải phép cứu ở kết. |
| R7 Writing quality | 75 | 7.50 | P11–P14/P21–P26/P32–P37 | Thoại Minh từ chối giải thích thừa rõ, tiền thu/hoàn không trộn; chưa100 vì các đoạn giải nghĩa dài và nhịp chưa/không lặp, chưa xác minh nhịp nghe thực. |
| R8 Thematic depth | 100 | 5.00 | P13–P14/P27–P32/P34–P37 | Chăm con không tự cho quyền lấy giờ con, còn trả công không thay được hỏi trước; mẹ vẫn lo và con vẫn thương nhưng giờ đi có giới hạn được giữ bằng hành động. |

Đối chiếu phép tính/timeline: P11/P25–P26:42nghìn là phần còn sau biến phí, không phải lợi nhuận; thu60hoàn60. Witness sấy bàSen8:20–9:30,Minh9:30–10:40,Vân10:50–12:00 đáp ứng hai mốc10:40/11:30, không chứng minh đây là lịch tác giả dùng.

Điểm mạnh: P25–P26: hoàn tiền không xóa phần giờ/vật tư đã mất, và không bị quảng thành chính sách chung.

Hạn chế/sửa đề nghị ít ảnh hưởng: P34: nên chỉ rõ túi cuối là túi nào; đây là ambiguity trạng thái bag, chưa đủ xác nhận CF-03/05.

Bất định còn lại: P34 có thể là buộc túi bàSen trước khi trả trong cùng đoạn, trong khi túi sạch củaVân P37 là bao chờ đóng. Không có câu buộc Vân đã kiểm/giao trước11:30, nên không nâng nghi vấn nhỏ thành critical HOLD.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-C2CD

Script `experiments/EXP-002/blind/S-C2CD.md` SHA-256 `8808cfb4aab79dab66bb5e287659d4dfdfb12ee537bc1cef283ef1c8c2fef234`; packet `experiments/phase-01-review-packets/P-8672.md` SHA-256 `e64c8f693586f25601a1a4937d86481fdc4f54415bcad22a556ce835d67b3532`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **92.50/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P4–P14/P18–P25; P-8672 M03/M05–M09 | Không tái hiện triệu chứng không tự thành chữa xong; chấp thuận/phí, hàng chưa đối, lịch nhân sự và vốn ban đầu phân vai rõ; thử thêm bị chủ từ chối giữ được phương án cạnh tranh, không suy quy luật thợ thành chủ. |
| R2 Narrative causality | 100 | 20.00 | P2–P9/P12–P20/P23–P26 | Mong tự giờ/đỡ lo cho khách làm Hòa hẹn quá chắc và nhận nhiều; xe quay lại dẫn hoàn tiền/lỡ khám rồi ghi việc, xin thêm thời gian bị giới hạn chủ khiến không nhận, không có kết cứu nguy. |
| R3 Realism and consistency | 100 | 15.00 | P3/P10–P14/P15–P17/P24–P26 | 90−60−12=18triệu dự phòng, công8triệu/tháng chỉ mục tiêu chưa chắc có;140nghìn thu/hoàn không thành khoản lãi; hai tuần thứHai–thứSáu có đúng10ngày làm việc và các mốc đi khám/quay lại không đảo nguyên nhân. |
| R4 Story structure and pacing | 75 | 7.50 | P4–P9/P12–P26 | Những phần lớn tích lũy trách nhiệm trước quyết định không nhận; chưa100 vì P16/P22/P24 giải nghĩa lại điều cảnh đã thể hiện, nhánh vốn treo để xác nhận còn thiếu biết. |
| R5 Audience curiosity | 75 | 7.50 | P2–P3/P6–P7/P12–P15/P23–P26 | Giờ khám và deadline xe/tiệm đều có cơ chế; chưa100 vì các lần narrator kết luận giúp khép dự đoán sớm và nhánh vốn ít tạo cập nhật mới cho câu hỏi đã rõ về thời gian. |
| R6 Setup and payoff | 100 | 10.00 | P2 ↔ P24–P26; P6/P12 ↔ P13–P14/P21–P22; P11 ↔ P26 | Nhầm chìa ngăn tiền với cửa và giờ khám dưới con số trở lại thành trả đúng chìa/chừa đúng giờ; lời xe xong phải trả bằng khách rời, không có phụ tùng tự xuất hiện. |
| R7 Writing quality | 75 | 7.50 | P8–P14/P16–P24 | Đối chiếu và câu hỏi khách rõ, không nêu thao tác kỹ thuật nguy hiểm; chưa100 vì giọng phủ định/chưa khá đều, các câu tổng kết cuối nhiều đoạn làm cùng chức năng. |
| R8 Thematic depth | 100 | 5.00 | P2/P15–P17/P25–P26 | Có khóa không đồng nghĩa có thời gian; giờ của mẹ, em, Lâm và chủ cũ không là nguồn miễn phí, cuối vẫn có thể mất việc nhưng giữ buổi khám trong lịch, không áp kết luận đạo đức phổ quát. |

Đối chiếu phép tính/timeline: P10:90−60−12=18triệu, cọc12 không bị ngầm coi chi phí tháng; công8 chưa đảm bảo. P12–P14:140nghìn tiền công hoàn một lần. P3:hai tuần làm việc thứHai→thứSáu=10ngày, phù hợp thứHai kế/P23thứNăm/P24thứSáu cuối.

Điểm mạnh: P21–P25: chuyển nơi khác và từ chối thử thêm là quyền của người khác, không bị năng lực nhân vật xóa.

Hạn chế/sửa đề nghị ít ảnh hưởng: P16/P22/P24: khá nhiều diễn giải sau cảnh; pacing/ngôn ngữ chưa trần.

Bất định còn lại: Mẹ đi khám ba giờ không bắt buộc Hòa tự nghỉ toàn bộ trước bốn giờ củaLâm; chính cô chọn nhờ em vì các việc đang có. Không suy đây là luật trách nhiệm/hoàn tiền.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-EE28

Script `experiments/EXP-002/blind/S-EE28.md` SHA-256 `79e8d491c55868727af061c922c7706837677182fb0a4b28981de035e6b263da`; packet `experiments/phase-01-review-packets/P-8672.md` SHA-256 `e64c8f693586f25601a1a4937d86481fdc4f54415bcad22a556ce835d67b3532`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **92.50/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P3–P4/P12–P30/P37–P44; P-8672 M03/M05–M09 | Packet hỗ trợ mô hình dịch vụ/phạm vi đồng ý và phần việc quản trị khác sửa; script không biến bảo dưỡng thành tìm pan, không chắc hộ nơi nhận, không gọi tiền chưa chi là tiền tự do; chủ phản biện hoàn tiền được giữ. |
| R2 Narrative causality | 100 | 20.00 | P5–P18/P19–P29/P32–P43 | Mong được gọi tên làm Liên nhận lời mơ hồ, xe quay lại và khách khác chờ buộc phân quyền; sổ mới làm Thảo hỏi phần mình, lịch trùng buộc sửa kế hoạch, rồi đàm phán người trực ngày nghỉ. |
| R3 Realism and consistency | 100 | 15.00 | P9/P13/P21–P25/P30–P44 | 75−60=15triệu nhưng chưa gán hết chi phí;180nghìn hoàn được ghi riêng/để chủ thấy, không trừ hai lần; năm ngày trông và thỏa thuận thử tháng tiếp không giả làm cùng kỳ, khả năng kiểm xe vẫn có giới hạn. |
| R4 Story structure and pacing | 75 | 7.50 | P19–P39/P40–P45 | Mỗi phần lớn mở rộng cùng cơ chế chia giờ và trách nhiệm; chưa100 vì P43 đã có payoff ngày nghỉ, P44–P45 thêm hai lớp khép tương đối lặp phương pháp. |
| R5 Audience curiosity | 75 | 7.50 | P3–P8/P15–P23/P32–P37/P40–P45 | Ai giữ lời hẹn và ai gánh giờ nghỉ cập nhật qua sổ thiếu/lịch trùng/chủ phản biện; chưa100 vì các câu chốt nghĩa và nhánh dự phòng chủ yếu xác nhận còn chưa đủ biết, mức payoff từng khoảng không đều. |
| R6 Setup and payoff | 100 | 10.00 | P3–P4 ↔ P27–P29/P43; P7–P8 ↔ P21–P23/P30; P10 ↔ P32–P37 | Sổ chỉ tên/biển số thành phân công có người trực, lời cố xong thành giờ báo biết gì; em chỉ giúp được trả bằng ranh giới cụ thể, đều dùng điều kiện đã được đặt. |
| R7 Writing quality | 75 | 7.50 | P17–P29/P37–P45 | Thoại và tên cột dễ theo, tiền/sửa riêng tách đúng; chưa100 vì nhiều câu ngắn đứng riêng giải nghĩa và các đoạn kết có register gần tóm tắt quản trị. |
| R8 Thematic depth | 100 | 5.00 | P5/P31–P39/P41–P44 | Được tìm đến vừa là công nhận vừa rút người sửa khỏi việc giỏi, có lịch nghỉ nghĩa phải có người chịu việc; mở tiệm vẫn bỏ ngỏ và75triệu không tự thành kế hoạch, giữ hai giá trị có căn cứ. |

Đối chiếu phép tính/timeline: P9/P37:75−60=15triệu là tiền dự phòng chưa phân bổ. P13/P21–P25:180nghìn thu rồi hoàn, để riêng như refund không lẫn mua đồ. Thứtự khách quay lại→ghi sổ→hai lịch6giờ→chủ trở về sau5ngày nhất quán.

Điểm mạnh: P24–P25: hoàn tiền được để chủ kiểm tra và bị phản biện, nên không giả làm quy tắc pháp lý.

Hạn chế/sửa đề nghị ít ảnh hưởng: P43–P45: nhiều lớp kết nhắc lại cách làm mới.

Bất định còn lại: Nơi có khả năng kiểm tra phù hợp hơn P30 là đề nghị hư cấu sau tham vấn, có nói không thể hứa thay; không kết luận chuyển xe chắc hết lỗi hoặc mạng lưới chuyên môn đã được kiểm thực.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## S-F689

Script `experiments/EXP-002/blind/S-F689.md` SHA-256 `29e54ad7d51a084b9696112944ccef7f0450a49c7cf9b762e918e88a6e34c338`; packet `experiments/phase-01-review-packets/P-190F.md` SHA-256 `5ea19a59f72a4d0311bc15c491861cf9f93c4b93d16cddc03865c10e1359e578`. Locator P1… đếm đoạn tách dòng trống gồm disclaimer, giống narrative raw. Tổng **92.50/100 — PASS**. Unsupported material0; contradictions confirmed0; critical findings rỗng.

| Chiều | Anchor | Điểm | Locator/oracle | Rationale, phản chứng hoặc giới hạn mức kế |
|---|---:|---:|---|---|
| R1 Research depth | 100 | 20.00 | P6–P8/P13/P16–P30/P32–P33; P-190F L01–L09 | Nhận/giao từng chủ, xử lý theo yêu cầu, cash/biến phí và công nhà có nguồn/giả định truy được; tải ít không tự được khách quay lại và vết cũ không buộc làm tiếp là phương án cạnh tranh, không suy ngành. |
| R2 Narrative causality | 100 | 20.00 | P4–P15/P18–P22/P23–P34 | Mai biết con đi học vẫn nhận giờ, con hỏi lịch khiến mẹ thương lượng mất một túi; làm một mình dẫn nhớ lại công ẩn và giao thiếu khăn, rồi lần nhờ sau phải có ranh giới; không có bước ngoặt vô cớ. |
| R3 Realism and consistency | 100 | 15.00 | P6–P8/P13/P16–P21/P28–P33 | 3×60=180nghìn,3×15=45,phần góp135; còn2đơn thu120,biến phí30,phần góp90 trước công/fixed; đồ chưa gửi thứBảy P7 nên đổi giờ Chủnhật trước nhận thứHai không đảo giao dịch. |
| R4 Story structure and pacing | 75 | 7.50 | P9–P22/P23–P34 | Chuỗi lời hẹn tới tự làm và thương lượng ca có tiến triển/kết rõ; chưa100 vì P16–P17 cùng các đoạn chốt nghĩa P27/P30 thêm dung lượng giải thích vào cùng luận điểm. |
| R5 Audience curiosity | 75 | 7.50 | P6–P15/P18–P19/P25–P30/P32–P34 | Câu hỏi mẹ có giữ giờ con và còn khách không cập nhật bằng bỏ một túi/người gom chưa chắc trở lại; chưa100 vì phần sau thương lượng có những đoạn chủ yếu giải thích điều đã hiểu, không phải mọi khoảng chờ có cập nhật mạnh. |
| R6 Setup and payoff | 100 | 10.00 | P2 ↔ P22/P34; P8 ↔ P19/P28–P29; P14–P15 ↔ P32–P33 | Dép, ô người nhận và câu phần của con đều có công dụng trước rồi đổi nghĩa: con thật sự ra nghề, người nhận được xác nhận, công/giờ chưa chốt được khoanh thay vì điền tiện lợi. |
| R7 Writing quality | 75 | 7.50 | P13/P23–P28/P30–P34 | Tiền có đơn vị và thoại mẹ/con có điều muốn đạt; chưa100 vì ví von áo là bài thi và các câu quyền khách/thời gian không chồng trực tiếp đúc nghĩa sau cảnh. |
| R8 Thematic depth | 100 | 5.00 | P5/P15/P22/P31–P34 | Mẹ muốn con có nghề nhưng sợ ghế trống, con còn chăm mẹ nhưng cần lịch riêng; cuối giữ thân tình và khoản công chưa thống nhất cùng tồn tại, không bài học đạo đức xóa lo tiền. |

Đối chiếu phép tính/timeline: P13:180−45=135nghìn;P21/P29:120−30=90nghìn. ThứBảy chỉ xem/ràng buộc rồi khách mang vềP7;Chủnhật đổi giờP18;thứHai nhận2đơnP23. Hai mẻgiặt50/sấy70 trong ngày tới tối không tạo tải bất khả.

Điểm mạnh: P7/P19/P29–P30: người gom có việc/chi phí riêng và không quyết thay mọi người gửi.

Hạn chế/sửa đề nghị ít ảnh hưởng: P16–P17/P27/P30: diễn giải cùng luận điểm làm chậm nhịp.

Bất định còn lại: Khăn ngoài túi P28 được kiểm lại trước thu tiền, không phải đã giao mất; không đếm như contradiction hoặc sự cố ngành. Thời lượng handling không được đo.

CF disposition: không có nghi vấn material còn mở buộc HOLD hoặc confirmed CF buộc FAIL trong scope được cấp; các ambiguity diễn đạt đã ghi không bị ngầm đếm thành factual claim sai.

## Những gì chưa kiểm và giới hạn

- Chỉ audit theo rubric cũ, assignments, packet trung tính được cấp và scripts được chỉ định; không đọc mapping, runs/development/methods/protocol hoặc review khác. Narrative raw giữ nguyên.
- Nguồn ngoài chỉ được biết qua trích tóm tắt/locator trong packet: không browse, không mở dossier ngoài assignment, không xác minh trực tiếp URL/PDF hay provenance upstream. R1 chấm độ liên quan/truy nguyên/giới hạn so packet, không chứng nhận nguồn gốc ngoài đã được xác minh độc lập.
- PASS nghĩa không phát hiện critical failure trong phạm vi văn bản/packet đã đọc; không phải release/user acceptance hay chứng minh không thể có lỗi ngoài dữ liệu được cấp. Counts chỉ tính unsupported factual claim material và contradiction đã xác nhận, không tính các phần chưa đo hoặc động cơ hư cấu.
- Các chi tiết đời sống/giá/nhân vật/sự kiện/lịch đều được nhãn hư cấu ngayP1; không cần nguồn thị trường cho từng chi tiết ấy. Không dùng hư cấu làm evidence cho tính phổ biến, năng suất, retention hoặc kết quả kinh doanh thực.
- Lịch witness do reviewer dựng và tính bằng Python chỉ cho thấy tồn tại khoảng giờ sấy không chồng với thời lượng đã nêu; không là nhật ký thực, không đo handling, không xác nhận khả thi vận hành tiệm thật. Những mốc không khóa được không bị biến thành số đã đo.
- Anchor rời rạc0/25/50/75/100; tổng Python theo weights20,20,15,10,10,10,10,5. Điểm/nhận định biên tập không được cộng với tổng narrative hoặc suy thành dữ liệu người nghe. Mức100 là toàn mô tả trần trong scope audit, không nghĩa hoàn hảo.

Có24 phép tính tiền/công suất trực tiếp cho toàn10script được Python đối chiếu đúng input/output nêu trên; các lịch sấy witness được kiểm mỗi lượt70phút và không chồng. Đây là kiểm tài liệu/phép tính, không phải test runtime hoặc validation thực địa. Không có sửa script, narrative, mapping hoặc file khác.
