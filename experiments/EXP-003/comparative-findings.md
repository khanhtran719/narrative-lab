# EXP-003 — comparative findings sau khóa hai vòng review

Mapping được reveal trong tài liệu này sau khi đủ hai reviewer khóa narrative và integrity. Xem `../narrative-review-lock.json`, `../integrity-review-lock.json` và `score-summary.json`. N và I là hai tổng100 riêng; E là tỷ trọng whitespace units của các đoạn reviewer mã hóa explanation-dominant, không phải audience measurement.

|Run|Blind ID|N r1|N r2|I r1|I r2|E r1|E r2|Units|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|E3-R1-01|S-ABF3|75.00|97.50|75.00|97.50|13.18%|18.98%|2155|
|E3-R2-01|S-3A66|75.00|97.50|75.00|97.50|9.25%|10.12%|2163|

Tất cả raw CF status PASS, unsupported material0 và contradictions confirmed0 trong scope packet. Đọc thêm `integrity-audit.md`: không đồng nghĩa đã xác minh toàn ngành hoặc không còn lỗi nhỏ. Điểm tổng không được dùng để giấu CF.

## Depth ablation: kết quả và chi phí/lợi ích

|Measure đã đăng ký|Disposition|Bằng chứng|
|---|---|---|
|D1 world/detail + immersion|**Not supported**|N02/N03 đều delta0 ở cả hai reviewer. Detail→action có trong cả hai, không đo được improvement qua các anchors|
|D2 credibility + conflict|**Not supported**|N01/N04 đều delta0. Không có causal gap material mới được xác nhận; điều đó chưa là benefit dương|
|D3 giữ naturalness, không tăng exposition|**Supported within sample**|N08 đều không đổi; E giảm3,93pp ở rater1 và8,85pp ở rater2. Đây là observed maintenance trong một cặp, không non-inferiority test|
|D4 integrity maintenance|**Supported within sample**|Cả R1/R2 PASS, material unsupported/contradictions0. Không ngoại suy completeness factual từ packet checks|
|D5 ending|**Not supported**|N10 delta0 ở cả hai reviewer; hai cách kết được đọc khác nhau nhưng không có chênh điểm treatment|

Hai rater đều cho R2−R1 narrative total0 và integrity total0; rater1 N75 ở cả hai, rater2 N97,5 ở cả hai. Chưa chứng minh sâu research làm câu chuyện tốt hơn hoặc nhiều thông tin hơn. Trong cặp này, gánh E theo hai coding đều giảm; không thể quy sự giảm cho depth thay vì khác plot/segmentation và model variance.

|Input/resource|R1|R2|Giới hạn|
|---|---|---|---|
|Packet units|740|1456 (740+716)|Khoảng1,97×context; context size là phần treatment, không isolate depth thuần|
|Claim pool|L01–04 + ngân hàng tham số SIMULATION|Thêm L05–10 về tiếp nhận/đối chiếu/công/quan hệ/maintenance/limits|Nhiều claim IDs không là nhiều nghiên cứu độc lập; có chung underlying standard|
|Output units|2155|2163|R2 không dài hơn đáng kể; số units không đo lượng kiến thức|
|Source/research effort|Core source phạm vi lưu trú/nhà sản xuất/operation|Thêm thao tác và giới hạn từ các nguồn đã đăng ký|Desk research; không fieldwork, không dữ liệu representative cost|
|Tiền, giờ research và generation telemetry|unknown|unknown|Không instrumentation nên không tạo cost-benefit tiền/tokens giả|

**Detail được dùng:** S-3A66 P21–P22 dùng người gom không biết yêu cầu chủ áo để Vy gọi đúng người trước khi hứa; P32–P37 đối chiếu tên/phòng khi giao không khớp cách người gom nhận biết, kéo dài chờ và làm đổi phiếu tiếp nhậnP56–P61. Những detail tương thích supplement record/handoff/quan hệ L05–L07, nhưng core L01–L02 cũng đã có kiểm nhận/trả; không chứng minh chỉ R2 mới biết. P44 làm lộ40phút công mẹ, ảnh hưởng khả năng thử một mình; đây là fiction cụ thể, không measurement lấy từ tài liệu.

**R1 counterevidence:** S-ABF3 cũng tổ chức phiếu/tiếp nhận/giặt lại vào lựa chọn giữa giữ khách và cuộc gặp con. Basic packet vẫn đủ một số occupational constraints; model có tri thức nền không giới hạn vào packet. Vì vậy R2 không độc quyền realistic detail. Nhiều số/nghề hơn không cần được đọc vào lời dẫn. R2 không sử dụng hết supplement (ví dụ filter maintenance không thành event); điều này có thể là lựa chọn biên tập hợp lý, không tự là noncompliance.

Lợi ích quan sát hẹp: thêm packet vẫn có thể viết gọn và gánh E thấp hơn trong cặp, không có extra confirmed CF. **Chưa thấy benefit narrative score**, chưa định lượng return trên research effort. Rater exact agreement chỉ2/20narrativecells; MAD total22,5đ; coding đồng ý85/108đoạn thô. Không chứng minh reliability, causal mechanism, audience immersion hoặc deep research luôn cần/luôn thừa. Chỉ một generation/condition, đề tài development đã quen, plots khác, R2 dài hơn và cùng model-family khiến ablation còn exploratory.
