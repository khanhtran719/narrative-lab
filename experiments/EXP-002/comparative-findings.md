# EXP-002 — comparative findings sau khóa hai vòng review

Mapping được reveal trong tài liệu này sau khi đủ hai reviewer khóa narrative và integrity. Xem `../narrative-review-lock.json`, `../integrity-review-lock.json` và `score-summary.json`. N và I là hai tổng100 riêng; E là tỷ trọng whitespace units của các đoạn reviewer mã hóa explanation-dominant, không phải audience measurement.

|Run|Blind ID|N r1|N r2|I r1|I r2|E r1|E r2|Units|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|E2-DEV-A-01|S-93CC|75.00|96.25|80.00|95.00|9.86%|14.12%|2160|
|E2-DEV-A-02|S-0AA8|75.00|90.00|80.00|92.50|22.24%|12.71%|2109|
|E2-DEV-B-01|S-F689|75.00|90.00|75.00|92.50|8.47%|18.53%|2148|
|E2-DEV-B-02|S-9F8D|75.00|90.00|80.00|88.75|8.72%|31.12%|2134|
|E2-TRANSFER-A-01|S-1ED8|75.00|80.00|83.75|90.00|11.61%|4.56%|2127|
|E2-TRANSFER-A-02|S-EE28|75.00|86.25|80.00|92.50|17.23%|13.43%|2130|
|E2-TRANSFER-B-01|S-6622|75.00|81.25|85.00|92.50|8.97%|14.33%|2163|
|E2-TRANSFER-B-02|S-C2CD|75.00|90.00|75.00|92.50|8.95%|4.94%|2167|

Tất cả raw CF status PASS, unsupported material0 và contradictions confirmed0 trong scope packet. Đọc thêm `integrity-audit.md`: không đồng nghĩa đã xác minh toàn ngành hoặc không còn lỗi nhỏ. Điểm tổng không được dùng để giấu CF.

## Kết quả theo rules đã đăng ký

Mỗi delta là mean hai replicates của B trừ A trong cùng brief, giữ riêng từng reviewer. Không cộng hai rubric hoặc coi reviewers là thêm scripts.

|Hypothesis|Disposition|Bằng chứng quyết định|
|---|---|---|
|H1 journey + causality|**Not supported**|N01+N06 đều delta0 ở cả hai rater/brief. Integrity causality của rater1 B thấp hơn A2,5đ trên cả hai brief; rater2 delta0. Không thấy joint benefit theo rule|
|H2 world + conflict|**Not supported**|N02 và N04 đều delta0 trên cả hai brief/cả hai rater. Chi tiết có chức năng không chuyển thành độ chênh anchor ở hai measures này|
|H3 không nặng exposition|**Inconclusive**|N08 delta0. Rater1 E giảm7,46 và5,46 percentage points ở DEV/TRANSFER; rater2 E tăng11,41 và0,64pp. Bất đồng direction, không được lấy mean để gọi maintenance|
|H4 integrity|**Supported within sample**|Cả bốn B không confirmed CF và không tăng material unsupported/contradiction so A; mọi count0. Đây là maintenance theo rule CF/count, không phải bằng chứng total I ngang nhau: I của B vẫn giảm ở vài đánh giá|
|H5 ending|**Inconclusive**|N10 rater1 delta0 cả hai brief; rater2 DEV0, TRANSFER+0,625/5đ. Tín hiệu một rater ở một brief không đạt rule và là disagreement về benefit, không overall support|

Narrative total rater1 B−A=0 ở cả hai brief. Rater2 DEV−3,125, TRANSFER+2,5. Như vậy có trade-off ở tổng mô tả giữa brief, **không có kết luận Narrative Simulation tốt hơn overall trong mẫu này**. Điểm từng replicate giữ trong bảng; ví dụ DEV A01 được rater2 N96,25 so B01 N90, còn TRANSFER B02 N90 so A02 N86,25. Không suy replicate được paired seed hoặc causal estimate.

## Cách đọc bằng chứng và phản chứng

- Hai cách A/B đều nhận research và quyền xây nhân vật/plot. Experiment này không so “research” với “không research”; treatment là cách lập kế hoạch. A là đối chứng có năng lực: brainstorm/outline/character/causal check đều được phép. Việc A viết tốt là bằng chứng quan trọng.
- Rater2: S-93CC (A01) có detail công việc gắn với tiền công/ranh giới và hành vi, đạt N03/N05 cao hơn hai B DEV. S-9F8D (B02) có motivation/backstory rõ nhưng nhiều narrator diễn giải lại; E31,12% theo rater2,8,72% theo rater1. Cùng bản, coding rất khác. Không chỉ chọn B02 làm ví dụ thất bại hoặc chọn B01 làm thành công rồi bỏ phần còn lại.
- TRANSFER B02 S-C2CD làm “được gọi tên” biến thành trách nhiệm hẹn việc; rater2 cho N07/N10 cao hơn A02. Rater1 không cho mức chênh. Lượt này không chứng minh state table là nguyên nhân của ending tốt.
- Gia đình/công không ghi và lời hẹn xuất hiện nhiều ở cả A/B dù context riêng. Packet và model chung có thể làm chủ đề hội tụ; input mở không bảo đảm variety. Không gọi tám scripts là tám thế giới nghề độc lập.
- Rater1 dùng75 ở toàn80cells narrative, rater2 có34/80cells trùng; MAD total12,96875đ. Coding đồng ý213/291đoạn (thô, chưa chance-corrected). Calibration không làm biến mất mức chênh hay độ phân giải thấp. Không lấy việc không đo được khác biệt làm bằng chứng hai phương pháp tương đương.

## Controls, deviations và chi phí

Đủ8fresh-context runs,2replicates/method/brief, cùng configured role ai_engineer/gpt-6.1-sol/high; backend snapshot/seed/temperature/tokens/cost/latency unknown. Không chứng minh equal compute. Mọi initial thiếu length; một self-revision chung đưa final vào2100–2250, note≤650, không best-of. Final8bản2109–2167 units, estimated8,79–10,84phút; không measured. Pairlength difference0,56–1,72%, giữ ở length-controls.json.

Nội bộ freeze trước generation; không public preregistration. Shared filesystem chỉ cách ly bằng instruction; reviewers không báo exposure mapping, nhưng có thể suy condition từ text/packet. Narrative khóa trước packet; raw scores không chỉnh sau reveal. S-6622 còn continuity gap nhỏ được audit ghi; không âm thầm thêm revision thứ hai. Không có fieldworker/human listener hoặc audience data. Các limitations khiến kết quả chỉ là exploratory comparison trên hai brief, không xác nhận hiệu quả phổ quát hay production skills.
