# Protocol trước viết — EXP-PL-001–006

04/12/2026. Một author/coordinator, ngôn ngữ Việt, third-person, hư cấu minh bạch. Đây là controlled writing probes, không randomized experiment, không audience study. Mỗi variant mục tiêu300–800 whitespace units ở body; đếm bằng split(), không tương đương số từ tiếng Việt. Không tối ưu theo điểm reviewer. Tối đa một lượt self-review ghi findings; giữ frozen originals. Không biến seeded flaw thành lời khuyên.

## Thiết kế đã chọn

|Experiment|Premise/facts khóa|Biến đổi|Tiêu chí chính; nuisance/confound|
|---|---|---|---|
|001|Mai/Lâm, sửa đồ gỗ hư cấu, các cảnh2018/2021/2024 giống hệt|Thứ tự7 scene blocks: chronological, block lives, reunion-first|Clarity/immersion/emotional continuity/comparative meaning/transitions; cùng prose nhưng recency/ending-position là thành phần của order. Không tách structure khỏi information release.|
|002|Đề nghị đi một năm, dự án địa phương, năng lực được/mất, không outcome winner|Một Vân/hai nhánh so với Vân–Diệp cùng thế giới|Agency/attachment/counterfactual clarity/interpersonal drama/complexity; identity và quan hệ không thể giữ hoàn toàn giống nhau. Không causal isolation hoàn hảo.|
|003|Yến và Phong, lớp học hư cấu, cùng lựa chọn và kết quả|Động cơ/identity được thể hiện qua hành động thay vì chỉ quyết định|Character differentiation/agency; có thêm scene information, nên kiểm text chứ không tuyên bố effect size.|
|004|Nhi mất120triệu; Bình tăng80triệu tiền riêng; same shock/demand/initial competence|Narrator biased vs causal fairness|Chỉ ra phân bổ thông tin, luck, moral judgment; seeded negative control. Kết quả bất đối xứng không bị sửa cho đẹp.|
|005|An/Tú, openingcash60; đơn100; vật tư70; deliveryday30, settlementday60; Anadvance50; Tú supplier40+30, customeradvance10day34|Explanation / decision / parallel consequence|Hiểu cash≠revenue≠profit, knowledge delivery/causal clarity; cùng facts, khác mức foreground, không thay outcome.|
|006|Thảo/Liên năm2030: tiền riêng180/320; nợ0/80; Thảo nhận dự án6tuần, Liên từ chối thăng chức phải chuyển tỉnh|Recap / encounter / decisive action / emotional echo|Ending closure/comparative meaning/creative freedom; cùng common preceding narrative và số liệu, khác cách hiện quyết định.|

## Merged và deferred

007 shared shock được probe trong001/004: shock chung nhưng exposure khác, không tuyên bố đủ một isolated symmetry test. 008 path dependency nằm trong001/003; chưa có isolated endpoint-only ablation nên PARTIAL. 009 rhythm nằm trong001, nhưng không có paragraph-count alternation riêng nên PARTIAL. 010 sensitivity riêng bảng nhỏ trong economics proposal: tính thật trên số mô phỏng, không narrative A/B hay market calibration.

## Các oracle

Mechanical: exact scene multiset001; timelines theo stated dates; numeric invariants004/005/006; body unit count; freeze SHA256. Editorial: actual paragraph locators và counterexample, qualitative trade-offs, không tổng điểm/retention. Các dimension còn lại của review brief phải được xét theo own scope, được N/A có lý do. Không chấm micro narrative bằng toàn founder rubric.

## Review isolation

`samples/` chỉ ID opaque; `review-brief.md` chung; `freeze.json` chỉ bytes/counts. `coordinator-mapping.json` và protocol/results không đưa reviewer. Masking có giới hạn vì prose có thể lộ kỹ thuật; không double-blind. Chưa có reviewer execution thì chỉ self-review, G3 không được cấp.

## Bổ sung facts trước khi viết samples

005: khóa ngày trả vật tư: An70 ngày0; Tú40 ngày0,30 ngày30. Cả hai biết trước quỹ gia đình ứng tối đa10 không lãi4 ngày. Tú ứng10 ngày30, trả ngày34 bằng10 khách trả; ngày60 khách trả An50/Tú90. Làm rõ bridge thiếu10, không cho cash âm tự biến mất. Đây không phải sửa sau review.004: cả hai có200 tiền riêng đầu kỳ; shock là khách hoãn nhu cầu, exposure khác.006: số tiền là cash riêng/dư nợ, chưa đủ net worth.
