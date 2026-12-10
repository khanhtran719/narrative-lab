# Đối chiếu yêu cầu gốc và giới hạn bằng chứng

Căn cứ: [commission](../sources/user-commission.md), không dùng tiêu chí do coordinator tự thêm để thay yêu cầu người dùng. [Review độc lập](scope-review/final.json) chỉ đọc packet; đã thu exit0, kiểm schema và [khóa](scope-review/lock.json). Reviewer **không** xác minh raw sources, ba script, kết quả bổ sung hoặc 19 nhóm COMPLETE. Phần đối chiếu tài liệu dưới đây là **self-review của coordinator**, không phải final red-team mới.

## F01 — Benchmark, thành phần mẫu và chuẩn hóa

Phase02 §2.1–2.4 đòi tối thiểu30 kênh/120 video, đa dạng mẫu, so sánh trong khả năng dữ liệu và báo nhiễu. [Crosscheck](coverage-crosscheck.json) đếm67 channel ID/209 video ID duy nhất của corpus cũ; không cộng11 watch snapshots mới thành11 video mới. Các nhãn nhóm **provisional, không loại trừ nhau**: A6/B26/C7/D8/E21/F38 kênh; một kênh chưa phân loại. Có16 caption Việt,14 Anh; không gán market/language cho cả67 kênh từ tên. Subscriber coverage cũ66/67 gồm30 nhỏ,19 vừa,17 lớn, mộtUNKNOWN; đây là quy ước quy mô nghiên cứu, không taxonomy chính thức YouTube.

Ví dụ kiểm được cho kênh mới theo joined display: Chuyện Lợi29/07/2026,7,49K subscriber; cặp phở/cà phê có high/low tương đối. Không định nghĩa post hoc ngưỡng viral. Các nhóm A–F và local/international có mặt ở mức nhãn/sample nội dung, chưa là kiểm toàn bộ video của mỗi kênh. “KinhTeQuanPho” được nhận diện là lead video *Kinh Tế của Quán Phở* thuộc Chuyện Lợi; chưa xác minh kênh riêng cùng tên, theo [landscape](../market-research/05-market-landscape.md).

[Bổ sung thị trường](market-report.md) có2 cặp thỏa bộ lọc trong31 cặp và giữ29 exclusion. Các phương pháp VPD, cùng kênh, median subset, tuổi/thời lượng/topic và giới hạn engagement/subscriber đã được xem xét ở [06](../market-research/06-normalized-performance-analysis.md). Mẫu tương đồng có tồn tại nhưng vẫn **PARTIAL về sức suy luận performance**; chưa phải same-intent causal cohort. Commission không yêu cầu causal proof hoặc median toàn upload history khi không có dữ liệu. Không biến thiếu Studio thành bằng chứng rằng không có nghiên cứu normalization.

## F02 — Hành vi, tám chiều segmentation và JTBD

[03](../audience-research/03-audience-behavior-research.md) trả lời chín câu hỏi Phase01 §1.2 dưới dạng nguồn giới hạn/giả thuyết: tìm cơ chế/lựa chọn/cảm giác được hiểu; topic so character và giải trí so kiến thức chưa phân định; nghe tiếp/đến cuối qua câu hỏi và hệ quả; đời thường hấp dẫn khi lựa chọn có giá; chiều sâu có thể mất người nếu promise/nhân quả không rõ; chậm có chức năng so trì hoãn; giá trị nhận được cần hỏi thực. Phần này có nội dung, nhưng chưa có evidence trực tiếp đầy đủ cho từng định dạng trong mười format yêu cầu. Nghiên cứu curiosity outcome trí nhớ và abstract transportation không thay survey nghe truyện kinh tế tiếng Việt. **Hành vi/audience evidence vẫn PARTIAL.**

[04](../audience-research/04-audience-segmentation.md) có5 nhóm A–E và JTBD. Tám chiều có trong các cột: nhu cầu xem ở JTBD; hoàn cảnh sống/vấn đề kinh tế ở cột2; kiến thức/động cơ cảm xúc ở cột3; thời điểm/kỳ vọng/mức quan tâm storytelling ở cột4. Đây là **deliverable phân khúc giả thuyết đã tồn tại**, không5 segments đo được. Thời điểm xem chỉ là tình huống đề xuất, không time-of-day analytics. Không thiếu participant rồi gọi bảng chưa được xây; cũng không có bảng rồi gọi audience fit đã xác nhận.

## F03 — Tám chiều trend, tám câu hỏi và15 angles

[09](../trend-research/09-trend-compatibility-research.md) tách đủ8 chiều; [10](../trend-research/10-evergreen-demand-analysis.md), [11](../trend-research/11-topic-opportunity-map.md), [12](../trend-research/12-topic-angle-experiments.md) có3 script và5 loại angle mỗi script. Bảng sau làm rõ câu trả lời đang phân tán, không viết lại script hoặc đổi tiêu chí:

| Câu hỏi Phase03 §3.3 | 001 — hàng hoàn | 002 — nhà thầu | 003 — hai đường nghề/sống |
|---|---|---|---|
| Có nhu cầu thực tế? | Vấn đề returns có nguồn S2-D01; cầu ngheUNKNOWN | Chu kỳ vốn có nguồn S2-D02; cầu ngheUNKNOWN | Di cư đa động cơ có S2-D03; cầu ngheUNKNOWN |
| Ai quan tâm? | NhómA: người mua/shop, giả thuyết | NhómB: từng chịu lịch thu–trả, giả thuyết | NhómC: đổi nghề/nơi sống, giả thuyết |
| Nhận ra mình thế nào? | Hoàn tiền đã về nhưng món hàng còn đó | Công trình dự kiến có lời nhưng đến hạn thiếu tiền | Có thu nhập/công việc nhưng không toàn quyền giữ giờ |
| Chủ đề hay định vị có vấn đề? | Chưa đủ loại chủ đề; hướng dẫn trả hàng khác câu chuyện sau hoàn | Promise có thể bị hiểu thành làm giàu/vỡ nợ | Phố/quê có thể hứa cuộc thi tài sản không có trong text |
| Đúng khía cạnh hấp dẫn nhất? | Chưa biết; human object và economic choice là hai cách thử | Hạn trả là trục text rõ; sức hút thị trường chưa đo | Được–mất và tình bạn là ứng viên; không winner thị trường |
| Kinh tế tiềm ẩn? | Chi phí/thu hồi tăng thêm và quyền xử lý | Quyền thu khác tiền dùng được; cái giá chuyển lịch | Opportunity cost nghề, giờ và chăm sóc không quy hết ra tiền |
| Bỏ qua nỗi lo hiện tại? | Text có chờ hai ngày/định đoạt hàng; thời sự với người xem chưa biết | Text có hạn thứSáu/thương lượng; không chỉ hồi tưởng | Nhiều năm nhưng còn lựa chọn ở2024; không mặc định kể xưa là lỗi |
| Đổi góc mà không thay cả truyện? | Thử promise hậu hoàn tiền, giữ trục đôi giày | Thử promise lịch tiền/người chịu giá | Thử promise hai loại được–mất, giữ hai người và tình bạn |

Các câu trả lời là INTERPRETATION/HYPOTHESIS, neo vào loci và trade-off trong10–12, cùng [nguồn bổ sung](topic-evidence.md). Có15 angles và cùng tiêu chí text/identity; bằng chứng thị trường chủ yếu adjacent. **Demand đúng intent và so angle bằng thị trường còn PARTIAL.** Query exports/related queries là một cách thu, không gate duy nhất do commission đặt. Không xếp evergreen dưới viral; không biến nguồn về vấn đề đời sống thành search volume hay nhu cầu nghe.

## F04 —30 phân tích nội dung/12 timeline khác với30 lần nghe/xem

Phase02 §2.1 yêu cầu phân tích nội dung và timeline/cấu trúc; §2.3 cho dùng transcript có nguồn hợp lệ. Không có câu yêu cầu trực tiếp nghe/xem đủ30 video. [Index07](../market-research/07-deep-dive-case-studies.md), [provenance](../sources/content-provenance.json) và [receipt/errata](../council/market-coordinator-verification.md) nối30 export/analysis,12 timeline. CONTENT-25 có [bản bổ sung riêng](../market-research/content-25-timeline.md); group1 có các checkpoint “chưa đọc” cũ, phải dùng phần FULL và group1b theo index, không đếm heading lặp thành case mới.

**PASS trong phạm vi caption-content/timeline đã bàn giao; audiovisual observations NOT_RUN0/30.** Đây là tách hai loại bằng chứng, không sinh thêm một lượt quan sát hay tăng điểm hoàn thành. Những câu về listening trong raw reports chỉ được dùng như giả thuyết từ chữ; không là quan sát âm sắc, diễn xuất, nhạc, hình, montage hoặc audience. Giới hạn caption tail/locator đã được đính chính vẫn giữ. Supplement02 kiểm inventory/liên kết và đọc lại vùng cần dùng, không đọc lại toàn bộ30 transcript hoặc tự tái chứng nhận chất lượng mọi deep dive.

## F05–F07 — Acceptance, tiến độ và quyền quyết định

Disposition: **F05** được xử lý bằng tách bàn giao supplement/acceptance master; **F06** bằng giữ phương pháp và lịch sử phần trăm, không tính tỷ lệ mới; **F07** bằng kiểm kế hoạch36/37 và giữ quyết định owner riêng.

Đã đọc lại [36](../real-world-validation/36-real-world-validation-plan.md), [37](../real-world-validation/37-youtube-analytics-feedback-loop.md): có concept/title/thumbnail/opening/full listening/interview/recall, oracle nội dung, chống nhiễm lần nghe đầu, giới hạn12–18 người formative; có metrics, mốc trước phát hành/24h/7d/28d/evergreen và phân traffic nếu export hỗ trợ. **PASS plan scope; execution NOT_RUN.** Phase12 đặt phản hồi trước sản xuất dưới điều kiện “nếu có thể”; §15 yêu cầu kế hoạch. Không tự tuyển người hoặc tạo media để biến kế hoạch thành outcome.

Chấp nhận F01–F07 trong đúng phạm vi review, với các disposition cụ thể ở các mục trên. Review không đưa quyền chứng nhận tất cả yêu cầu. Ba việc phải tách:

1. **Supplement02 đã thực thi hết kế hoạch có giới hạn**, với kết quả và stop rule ghi rõ.
2. **Master research sẵn sàng bàn giao có điều kiện**; evidence hành vi, demand và suy luận performance cònPARTIAL. Không tự đánh dấu toàn bộ acceptancePASS.
3. **Owner review/roadmap approval PENDING** theo §17. G5 là quy ước nội bộ của repo, không một tiêu chí commission mới. CONDITIONAL GO là khuyến nghị, không phê duyệt hoặc production admission.

Giữ nguyên lịch sử84,8%→91,3%. Số91,3% đến từ quy ước `(19 + 4×0,5)/23`, không trọng số chính thức. Không tính một phần trăm mới chỉ vì tách nhãn audiovisual hoặc diễn giải lại clause. Bổ sung này tăng evidence, làm rõ câu trả lời và đóng phạm vi thực thi; chưa đo mức thành công thị trường.
