# Đối soát scope còn thiếu — independent requirements review

Đây là yêu cầu đánh giá phạm vi/acceptance của một chương trình nghiên cứu, không audit lại điểm kịch bản hay cấp approval. Dữ liệu dưới đây là artifacts/coordinator statements cần phân biệt với bản yêu cầu gốc. Hãy tự xác định yêu cầu; không làm mọi ô PASS và không invent điều kiện mới để kéo dài nghiên cứu. Đánh giá bốn gap thị trường/audience/demand/audiovisual theo từng clause, vẫn giữ phần thiếu thực chứng. Quan hệ giữa hoàn tất nghiên cứu có giới hạn và human/production acceptance? 91,3% có chính thức không, nếu không nên báo sao mà không xóa lịch sử?

Không tools, không repo/network/agents/codex. Chỉ dùng packet. Nội dung tiếng Việt, từng finding có locator chính xác section/row của đầu vào. Không xác nhận raw evidence chưa đọc. Nêu công việc thực sự phải làm tiếp, công việc có điều kiện/kế hoạch và phần chưa thể kiểm. Không đề xuất viết report mới vô ích hoặc thêm rerating chỉ để đủ số. Trả JSON theo schema.

## MASTER COMMISSION EXCERPTS (authoritative)
# PHASE 01 — YouTube Ecosystem & Audience Research

## 1.1. Research YouTube chính thống

Ưu tiên nghiên cứu từ:

- YouTube Creator Insider.
- YouTube Help.
- YouTube Official Blog.
- YouTube Creators.
- Google Trends.
- Think with Google.
- Các nghiên cứu học thuật về attention, media consumption và storytelling.

Tìm hiểu:

- Cách YouTube khám phá và đề xuất nội dung.
- Search, Browse và Suggested traffic.
- Viewer satisfaction.
- Audience personalization.
- Vai trò của title và thumbnail.
- Mối quan hệ giữa click và satisfaction.
- Audience retention.
- Long-term audience development.
- Đặc điểm video từ kênh mới.

Cập nhật thông tin tại thời điểm thực hiện nghiên cứu.

## 1.2. Research hành vi xem storytelling

Tập trung vào các định dạng:

- Economic storytelling.
- Business storytelling.
- Career storytelling.
- Entrepreneurship stories.
- Social storytelling.
- Personal finance stories.
- Animated storytelling.
- Documentary storytelling.
- Video essays.
- Fictional slice-of-life storytelling.

Trả lời:

- Người xem tìm kiếm điều gì?
- Họ click vì chủ đề hay vì nhân vật?
- Họ xem để giải trí hay tìm kiến thức?
- Điều gì khiến họ nghe hết một câu chuyện?
- Tại sao một câu chuyện đời thường có thể hấp dẫn?
- Tại sao một câu chuyện có chiều sâu vẫn có thể thất bại?
- Khi nào sự chậm rãi trở thành giá trị?
- Khi nào sự chậm rãi trở thành nhàm chán?
- Người xem mong nhận được giá trị gì sau video?

## 1.3. Audience segmentation

Xây dựng các nhóm khán giả tiềm năng cho Đời Thừa.

Không chỉ phân loại bằng tuổi và giới tính.

Cần phân loại theo:

- Nhu cầu xem.
- Hoàn cảnh sống.
- Vấn đề kinh tế đang quan tâm.
- Mức độ hiểu biết kinh doanh.
- Động cơ cảm xúc.
- Thời điểm xem.
- Kỳ vọng nội dung.
- Mức độ quan tâm đến storytelling.

Đối với từng nhóm, xác định Jobs To Be Done của họ khi xem một video.

Deliverables:

- `02-youtube-ecosystem-research.md`
- `03-audience-behavior-research.md`
- `04-audience-segmentation.md`

---



# PHASE 02 — Global & Vietnamese Market Benchmark

## 2.1. Xây dựng benchmark dataset

Mục tiêu nghiên cứu tối thiểu:

- 30 kênh YouTube liên quan.
- 120 video.
- 30 video được phân tích chuyên sâu về nội dung.
- 12 video được phân tích timeline và cấu trúc kể chuyện.

Bao gồm:

- Thị trường Việt Nam.
- Thị trường quốc tế.
- Kênh lớn.
- Kênh vừa.
- Kênh nhỏ.
- Kênh mới nhưng có video vượt trội.
- Kênh có nội dung tương tự nhưng hiệu quả thấp.

Không chỉ lựa chọn các video thành công.

Nếu giới hạn truy cập hoặc thời gian khiến không đủ mẫu, báo cáo chính xác độ phủ và không tự tạo dữ liệu để đạt chỉ tiêu.

## 2.2. Nhóm benchmark

### Group A — Economic Storytelling

Nội dung kinh tế được truyền tải bằng câu chuyện.

### Group B — Business Success & Failure

Những câu chuyện kinh doanh thành công hoặc thất bại.

### Group C — Animated Narrative

Kể chuyện bằng hình thức hoạt hình.

### Group D — Video Essay

Nội dung phân tích có kết hợp storytelling.

### Group E — Human & Social Stories

Câu chuyện đời sống, nghề nghiệp, áp lực xã hội và các lựa chọn cá nhân.

### Group F — Direct Vietnamese Competitors

Các kênh tiếng Việt có khả năng cạnh tranh trực tiếp hoặc gián tiếp với Đời Thừa.

Bao gồm việc nghiên cứu KinhTeQuanPho nếu có thể truy cập và xác minh đúng kênh.

## 2.3. Dataset schema

Thu thập các trường có thể xác minh:

- Channel name.
- Channel URL.
- Video title.
- Video URL.
- Published date.
- Data collection date.
- Duration.
- Public views.
- Public likes.
- Public comments count.
- Subscriber count tại thời điểm thu thập.
- Video age.
- Topic category.
- Content format.
- Thumbnail characteristics.
- Title structure.
- Storytelling structure.
- Opening strategy.
- Central conflict.
- Economic problem.
- Character objective.
- Turning points.
- Emotional progression.
- Payoff.
- Ending type.
- Audience response.
- Data availability.
- Evidence confidence.

Chỉ phân tích transcript nếu có nguồn truy cập hợp lệ.

## 2.4. Performance normalization

Không so sánh trực tiếp video của kênh hàng triệu subscriber với một kênh mới bằng lượt xem tuyệt đối.

Nghiên cứu các phương pháp:

- Views per day, kèm giới hạn của chỉ số.
- Relative performance within the same channel.
- Views relative to channel median.
- Matched publication-age comparisons.
- Similar-duration comparisons.
- Topic-matched comparisons.
- Engagement proxies.

Xây dựng một nhóm video outperform và một nhóm video underperform tương đồng về chủ đề, thời lượng, độ tuổi video và quy mô kênh trong khả năng dữ liệu cho phép.

Ghi rõ yếu tố gây nhiễu và giới hạn của từng phép so sánh.

Deliverables:

- `05-market-landscape.md`
- `benchmark-channels.csv`
- `benchmark-videos.csv`
- `06-normalized-performance-analysis.md`
- `07-deep-dive-case-studies.md`
- `08-underperforming-content-analysis.md`

---



# PHASE 03 — Trend Compatibility Deep Research

Đây là một trong hai trọng tâm chính của nhiệm vụ.

## 3.1. Định nghĩa lại Trend Compatibility

Kiểm tra xem khái niệm xu hướng hiện tại của NarrativeLab có đang bị hiểu quá đơn giản hay không.

Phân tích riêng:

### Short-term Trend Fit

Mức độ liên quan đến các sự kiện, chủ đề và mối quan tâm đang tăng lên trong ngắn hạn.

### Evergreen Demand

Nhu cầu có khả năng tồn tại trong nhiều tháng hoặc nhiều năm.

### Cultural Relevance

Mức độ phù hợp với bối cảnh kinh tế và xã hội của khán giả.

### Personal Relevance

Mức độ liên hệ trực tiếp với cuộc sống của người xem.

### Discussion Potential

Khả năng tạo ra thảo luận có ý nghĩa.

### Discoverability

Khả năng được người xem tìm thấy hoặc nhận diện là nội dung họ quan tâm.

### Novelty

Mức độ mới mẻ của góc nhìn, tình huống hoặc bài toán.

### Audience–Topic Fit

Mức độ phù hợp giữa chủ đề và nhóm khán giả mục tiêu.

Không mặc định chủ đề evergreen có điểm thấp hơn chủ đề đang viral.

## 3.2. Research nhu cầu kinh tế – đời sống

Nghiên cứu những nhóm chủ đề như:

- Nghỉ việc để kinh doanh.
- Mở quán cà phê.
- Mở homestay.
- Kinh doanh bằng vốn vay.
- Mua nhà và gánh nợ.
- Kinh doanh gia đình.
- Cạnh tranh giá.
- Khủng hoảng nghề nghiệp.
- Thất nghiệp.
- Về quê khởi nghiệp.
- Đầu tư sai thời điểm.
- Chi phí cơ hội.
- Kinh doanh có doanh thu nhưng thiếu dòng tiền.
- Những sai lầm khi mở rộng kinh doanh.
- Sự khác biệt giữa có thu nhập và tích lũy được tài sản.

Đây là các nhóm giả thuyết nghiên cứu, không phải danh sách chủ đề được xác nhận đang thịnh hành.

Tìm thêm các nhóm chủ đề mới từ dữ liệu thực tế.

## 3.3. Phân tích ba kịch bản hiện tại

Đối với mỗi kịch bản, trả lời:

- Chủ đề có nhu cầu thực tế hay không?
- Ai quan tâm đến chủ đề này?
- Người xem nhận ra sự liên quan với bản thân bằng cách nào?
- Chủ đề có vấn đề hay cách định vị có vấn đề?
- Câu chuyện đang tiếp cận đúng khía cạnh hấp dẫn nhất chưa?
- Có chủ đề kinh tế tiềm ẩn nào chưa được khai thác?
- Kịch bản có đang kể chuyện về quá khứ trong khi bỏ qua nỗi lo hiện tại của người xem?
- Có thể thay đổi góc nhìn mà không thay đổi toàn bộ câu chuyện không?

## 3.4. Topic Angle Experiment

Đối với mỗi kịch bản, tạo ít nhất 5 góc tiếp cận:

1. Human story angle.
2. Economic dilemma angle.
3. Business failure/success angle.
4. Personal decision angle.
5. Social reality angle.

So sánh bằng bằng chứng thị trường và các tiêu chí nhất quán.

Không viết lại toàn bộ kịch bản ở bước này.

Deliverables:

- `09-trend-compatibility-research.md`
- `10-evergreen-demand-analysis.md`
- `11-topic-opportunity-map.md`
- `12-topic-angle-experiments.md`
- `trend-evidence-dataset.csv`

---



# PHASE 12 — YouTube Real-world Validation Plan

Xây dựng phương pháp kiểm chứng sau khi sản phẩm được phát hành.

Đề xuất cách thu thập và phân tích:

- Impressions.
- Impression CTR.
- Traffic sources.
- Audience retention.
- First 30-second retention.
- Average View Duration.
- Average Percentage Viewed.
- Returning viewers.
- Subscribers gained.
- Audience comments.
- Viewer satisfaction proxies.

Phân tích theo từng nguồn traffic nếu dữ liệu có sẵn.

Xây dựng quy trình:

- Pre-publication assessment.
- 24-hour observation.
- 7-day review.
- 28-day review.
- Long-term evergreen evaluation.

Đây là các mốc quan sát đề xuất, không phải yêu cầu video phải thành công tại một mốc cố định.

Không đưa ra kết luận mạnh nếu lượng impressions hoặc người xem còn quá thấp.

Nếu có thể, thu thập phản hồi từ nhóm người xem mục tiêu trước khi sản xuất toàn bộ video.

Thử nghiệm:

- Concept testing.
- Title testing.
- Thumbnail testing.
- Opening audio testing.
- Full-script listening testing.
- Audience interview.
- Post-view recall.

Đánh giá khả năng sử dụng dữ liệu thực tế để cải thiện NarrativeLab theo vòng lặp.

Deliverables:

- `36-real-world-validation-plan.md`
- `37-youtube-analytics-feedback-loop.md`
- `viewer-feedback-template.md`
- `post-publication-review-template.md`

---



# 15. Acceptance Criteria

Nghiên cứu chỉ được xem là hoàn thành khi:

- Ba kịch bản gốc đã được xác định và đóng băng baseline.
- Có benchmark thị trường với nguồn kiểm chứng được.
- Có cả mẫu nội dung hiệu quả cao và hiệu quả thấp.
- Có phân tích chuyên sâu từng kịch bản.
- Có vị trí cụ thể của các điểm yếu.
- Có phân tích nguyên nhân gốc rễ.
- Có thử nghiệm cải thiện có đối chứng.
- Có đánh giá độc lập.
- Có phân tích trước và sau cải thiện.
- Có audit hệ thống chấm điểm.
- Có đánh giá trade-off.
- Có phương án nâng cấp Agents, Skills và Workflow.
- Có kế hoạch kiểm chứng với người xem thực tế.
- Không có dữ liệu hoặc nguồn tham khảo bị bịa đặt.
- Không đánh đổi bản sắc của Đời Thừa chỉ để tăng điểm YouTube.

Các tiêu chí chưa đạt phải được báo cáo là PARTIAL hoặc BLOCKED.

Không được tự đánh dấu PASS nếu thiếu bằng chứng.

---

# 16. Execution & Context Management

Thực hiện nghiên cứu theo từng phase.

Không đưa toàn bộ tài liệu và transcript vào một context duy nhất.

Sử dụng:

- Persistent research artifacts.
- Phase summaries.
- Source registries.
- Evidence IDs.
- Research manifests.
- Checkpoint files.
- Incremental context loading.
- Agent handoff documents.

Mỗi phase phải có:

- Objectives.
- Inputs.
- Research methodology.
- Outputs.
- Findings.
- Evidence.
- Limitations.
- Next-phase handoff.

Cập nhật tiến độ vào `research-manifest.md`.

Mỗi phase hoàn thành phải được commit riêng, với commit message mô tả chính xác kết quả.

Không sửa hoặc ghi đè các kịch bản gốc.

Không tự ý triển khai thay đổi vào production Agents và Skills.

Nếu không thể truy cập một nguồn, công cụ hoặc dữ liệu, phải ghi nhận blocker, điều chỉnh phạm vi và tiếp tục các phần khả thi.

---

# 17. Final Decision Gate

Kết thúc nghiên cứu bằng một trong các quyết định:

### GO

Có đủ bằng chứng để triển khai nâng cấp NarrativeLab.

### CONDITIONAL GO

Có thể nâng cấp một số thành phần, nhưng vẫn cần thêm thử nghiệm đối với những giả thuyết quan trọng.

### NO-GO

Chưa đủ bằng chứng để thay đổi hệ thống hoặc giải pháp đề xuất chưa cho thấy cải thiện đáng kể.

Quyết định phải được hỗ trợ bằng kết quả nghiên cứu.

Không tự động chuyển sang giai đoạn triển khai.

Chờ Project Owner review báo cáo và phê duyệt roadmap nâng cấp.

---



## CURRENT SUPPLEMENT HANDOVER (coordinator interpretation)
# Bàn giao bổ sung master research task — 10/12/2026

**Đã xử lý hết phần có thể thực hiện trong phiên này; chưa thể gọi master task đạt 100% thực chứng.** Bổ sung đã đóng kiểm trực quan, phép thử kết hợp và audit phương pháp rubric. Độ phủ quy mô kênh tăng từ 11 lên 66/67. Bốn nhóm còn PARTIAL có gap cụ thể và nguồn bằng chứng cần thêm, không được lấp bằng đánh giá AI.

Khuyến nghị phiên bản vẫn là **B001 / B002 / C003, CONDITIONAL GO để owner xem xét**. B002 hòa A trên mọi vector/điểm full-script; C003 có Q=3 so A/B=4. Sáu finding Minor trên bản chọn vẫn được giữ theo bàn giao trước, chưa sửa. Đề xuất title 003 vẫn *Chừa chỗ cho một cái tên*; T003-1 vẫn HOLD. Phép thử mới không thay thế review toàn văn hoặc đồng nghĩa người dùng đã chấp nhận bản cuối.

## Kết quả bảy phần được ủy quyền làm tiếp

| Nhóm | Đã hoàn tất thêm | Trạng thái bằng chứng |
|---|---|---|
| S01 — Maps | Xem đủ năm PNG từ SVG, đối chiếu 120 ô với dữ liệu, không clipping trong viewport đã kiểm | **COMPLETE trong phạm vi hiển thị**, vẫn là attention hypotheses; [review](visual-inspection/review.md) |
| S02 — Quy mô/matching | 56 about pages khớp canonical ID; 55 subscriber displays mới. Coverage 66/67: 30 nhỏ, 19 vừa, 17 lớn. Replay đúng 11 cặp; hai cặp gần ngành theo title | **PARTIAL về matched performance**, không same-intent causal cohort; [báo cáo](market-supplement.md) |
| S03 — Khán giả Việt | Đánh giá sáu tài liệu của DataReportal, Decision Lab, Q&Me; có survey n=200 tại Hà Nội/TP.HCM và counterevidence thế hệ | **PARTIAL về hành vi đúng audience/story**; không đại diện toàn quốc, không participant study cho ba truyện; [báo cáo](audience-evidence.md) |
| S04 — Demand/trend | Replay 262 tuần, bỏ tuần cuối chưa đủ, so hai cửa sổ 52 tuần, kiểm sparsity/intent và chuẩn bị query packet | **PARTIAL về cầu đúng intent**; connector lỗi, Google browser bị từ chối, không bypass. Chưa xác nhận truyện đang trend; [báo cáo](demand-trend-evidence.md) |
| S05 — Audiovisual | Kiểm capability và lập trạng thái đủ 30 case, giữ nguyên 12 timelines chữ | **PARTIAL: 0/30 first-hand nghe/xem**; không audio observation qua tool hiện có; [giới hạn](audiovisual-limit.md) |
| S06 — Tổ hợp | Bốn stimulus khóa trước chấm, hai critic fresh chạy tuần tự, 48 ratings tách riêng | **COMPLETE experiment; NO_COMBINED_SIGNAL.** Cả hai chọn A về tiền; đưa kết luận lên trước không giúp C theo tiêu chí khóa; [report](combined-trial/report.md) |
| S07 — Rubric | Audit độc lập tính lại agreement, sensitivity và heldout split; không rerate để tìm điểm tốt | **COMPLETE descriptive audit; C1 EXPERIMENTAL**, NO-GO thay rubric cũ. Criterion/predictive validity và same-person test–retest vẫn NOT_ESTIMABLE/NOT_RUN; [audit](method-audit/audit.md) |

S07 được đóng ở phạm vi audit vì commission cho phép giữ framework EXPERIMENTAL khi chưa đủ bằng chứng tốt hơn; không đánh đồng việc chốt audit với xác nhận validity. S06 mới là thử nghiệm thăm dò bổ sung theo ủy quyền mới; EXP-010 cũ vẫn giữ nguyên gate và kết quả, không hồi tố thành multi-method đã chạy.

## Điều kết quả mới làm thay đổi

Bằng chứng đã đủ xác nhận mẫu benchmark có kênh lớn/vừa/nhỏ và nhiều ngày join gần thời điểm nghiên cứu; thiếu quy mô diện rộng không còn là lý do chính. Vẫn không biết cohort matched cùng ý định và exposure. Hai cặp gần chủ đề cho tỷ số VPD 2,423 và 1,209, chỉ là quan sát trong từng cặp.

Survey Việt Nam giúp phân biệt platform usage với audience fit, chứ không xác nhận audience fit. 62,1 triệu ad reach, 92% trong mẫu đô thị n=200 và các tỷ lệ Decision Lab có mẫu số/cách đo khác nhau; không gộp để dựng thị trường mục tiêu.

Thử nghiệm mới cung cấp một **kết quả âm hữu ích**: tổ hợp các thao tác có vẻ hợp lý không mặc nhiên tốt hơn từng thao tác. R2 giảm C một bậc ở B và A+B; R1 giữ C=4 nhưng preference cũng nghiêng về trình tự cũ. Do đó không bổ sung thao tác B vào ba script hoặc roadmap như một cơ chế đã thành công.

Những điều không đổi: chưa có CTR, impressions, AVD/APV, retention, traffic source, returning viewers, outcome nghe hoặc preference người thật. Không đổi rubric để nâng điểm, không suy thị trường từ text. Bản sắc/financial integrity và các trade-off toàn văn vẫn cần owner đánh giá.

## Tiến độ theo cùng quy ước đã báo

[23 nhóm acceptance](acceptance-status.csv), loại owner decision khỏi mẫu số: **19 nhóm hoàn tất trong phạm vi được nêu, bốn nhóm PARTIAL**. Nếu tiếp tục quy ước minh họa COMPLETE=1 và PARTIAL=0,5, tiến độ là `(19 + 4×0,5)/23 = 91,3%`, so với 84,8% trước bổ sung. Đây là **ước lượng quản lý**, không trọng số chính thức của master task, không phần trăm chất lượng hay xác suất thành công. Chỉ tính nhóm hoàn tất trong phạm vi thì là 19/23; không che bốn gap bằng con số làm tròn.

## Bốn gap và evidence đủ để đổi trạng thái

1. **Matching:** cần cohort cùng intent/cửa sổ tuổi và đủ video mỗi kênh; không dùng hai cặp title-coherent để suy causal effect. Một subscriber display còn thiếu không chặn các phân tích đã làm.
2. **Audience:** cần dữ liệu trực tiếp từ nhóm mục tiêu cho lời hứa, tình huống sống và cách hiểu truyện; kế hoạch 36/37 đã có. Survey nền tảng chỉ đủ làm bối cảnh.
3. **Demand:** cần nguồn query/intent có thể truy cập, xuất cùng cửa sổ/geo/surface và lưu related queries. Không xin vòng prompt mới để giả lập search volume; không vượt origin approval đã bị từ chối.
4. **Audiovisual:** cần reviewer có khả năng nghe/xem nguồn trực tiếp, ghi version, khoảng đã quan sát và locator. Còn 30/30 case thiếu evidence này; caption không thay được.

Human/Studio validation là bước thực thi riêng theo kế hoạch đã bàn giao, không được tạo từ lời “tiếp tục”. Không tự mở production, flagship, global config, dịch vụ, push hoặc xuất bản. Owner decision vẫn PENDING; không biến kết quả nghiên cứu thành G5.

## Hồ sơ và kiểm chứng

Bổ sung nằm riêng `supplement-01/`, không đổi stimuli/rating/rubric/script lịch sử. Ba file entrypoint chỉ được thêm navigation mới: README, manifest, acceptance. [Verification](verification.json) kiểm hash baseline, prefix các append, hashes review và protocol, số hàng/schema, liên kết, nguồn và phép tính; phạm vi pass được ghi từng oracle. [Usage](usage-supplement.json) tách ba invocation bổ sung khỏi 31 log lịch sử, không tự cộng thành billing hoặc toàn bộ công nghiên cứu.

Audit phương pháp và hai critic là independent executions thực; kiểm nguồn, calculation và bản tổng hợp bổ sung do coordinator tự kiểm, **không gọi đây là một final red-team audit mới**. Final red-team trước bổ sung được giữ nguyên cùng sáu disposition đã xử lý. Mọi phần chưa kiểm được đã được liệt kê ở trên.


## CURRENT ACCEPTANCE CSV (management groups, not user-approved weights)
group_id,requirement_group,status_in_stated_scope,illustrative_weight,evidence,caveat
01,Đúng corpus/baseline/version,COMPLETE,1,../baseline/01-baseline-assessment.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
02,Nguồn metadata/transcript truy nguyên,COMPLETE,1,sources/provenance-check.json,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
03,Ít nhất 30 kênh/120 video,COMPLETE,1,../datasets/benchmark-videos.csv,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
04,30 deep dives/12 timelines audiovisual,PARTIAL,0.5,audiovisual-limit.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
05,Quy mô và matched performance,PARTIAL,0.5,market-supplement.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
06,Hành vi/khán giả Việt,PARTIAL,0.5,audience-evidence.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
07,Trend/angles và demand đúng intent,PARTIAL,0.5,demand-trend-evidence.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
08,Forensic text từng script,COMPLETE,1,../script-audits/16-cross-script-weakness-analysis.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
09,Attention maps data/visual,COMPLETE,1,visual-inspection/review.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
10,Title/thumbnail concept alignment,COMPLETE,1,../datasets/content-promise-alignment.csv,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
11,Root causes bounded synthesis,COMPLETE,1,../final-research-report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
12,Experiments có control và tổ hợp bổ sung,COMPLETE,1,combined-trial/report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
13,Independent condition-hidden text review,COMPLETE,1,combined-trial/reviews/R2-lock.json,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
14,Rubric descriptive audit; candidate EXPERIMENTAL,COMPLETE,1,method-audit/audit.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
15,Ba bộ A/B/C toàn văn,COMPLETE,1,../rewrites/30-rewrite-comparison-report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
16,Financial/chronology và independent full review,COMPLETE,1,../rewrites/31-independent-blind-review.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
17,Trade-off và bản sắc bounded text review,COMPLETE,1,../rewrites/30-rewrite-comparison-report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
18,System/cost proposal chưa triển khai,COMPLETE,1,../system-improvement/35-implementation-roadmap.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
19,Human/real-world validation plan chưa thực thi,COMPLETE,1,../real-world-validation/36-real-world-validation-plan.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
20,Analytics unknown được bảo toàn,COMPLETE,1,completion-report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
21,Bảo toàn artifact lịch sử,COMPLETE,1,verification.json,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
22,20 câu hỏi và final reports,COMPLETE,1,../final-research-report.md,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.
23,Giữ ranh giới không implementation/publish,COMPLETE,1,verification.json,Management convention only. COMPLETE in stated scope does not establish human/predictive outcomes; owner decision excluded.


## NEW AUTHORIZED BOUNDED PLAN
# Bổ sung 02 — đối sánh thị trường và nhu cầu theo chủ đề

Ủy quyền: người dùng yêu cầu “Tiếp tục đi” sau bàn giao 36afe79. Không production, publication, participant recruitment, media creation, global changes hoặc tự nhận G5. Một Codex invocation tại một thời điểm. Không thay dữ liệu/điểm/quy tắc đã khóa; không mở lại full-script ratings.

## Câu hỏi và stop rule

1. Mẫu thị trường còn thiếu có thể được cải thiện bằng lấy danh mục upload công khai thay vì tìm video đã thành công? Thu trang Videos hiện hành của ba channel ID có sẵn: Chuyện Lợi, Company Man, TheOdd1sOut. Lưu đầy đủ danh mục trang đầu có thể truy cập; không gọi là toàn bộ upload history. Mã hóa topic/intent từ tiêu đề trước tính view ratios. Chọn tối đa 12 video mỗi kênh đúng strata định trước theo thứ tự trang, không chọn theo views. Đọc watch metadata các video chọn ở cùng ngày; nếu không có đủ cặp thì báo thiếu, không nới bộ lọc để tạo winner.
2. Strata: Chuyện Lợi — kinh tế quán ăn/uống bán lẻ; Company Man — decline/failure chuỗi nhà hàng/ăn uống, không chỉ chung business; TheOdd1sOut — công việc phục vụ thức ăn/khách hàng, không toàn bộ hoạt hình đời sống. Thu trên tối đa 36 watchpages; nếu catalog đầu không có 2 video phù hợp thì dừng kênh đó, không đổi channel theo outcome. Mô tả cùng intent chỉ theo title là provisional; đối chiếu nội dung khi có caption hợp pháp đã lưu. Không nói causal effect.
3. Matching chính giữ nguyên: cùng channel, cùng ngày snapshot, tuổi ít nhất 7 ngày, chênh tuổi ≤30 ngày, age ratio ≤1,25, duration ratio ≤1,20. Mọi cặp đủ tiêu chí giữ lại; ratio VPD chỉ tính sau selection/topic classification. Không buộc phải có chênh lệch lớn.
4. Nhu cầu: tìm public primary/industry research sát ba vấn đề (hàng hoàn/công thu hồi; lệch thu–chi doanh nghiệp nhỏ; lựa chọn nghề/thời gian/chăm sóc). Tái dùng nguồn có sẵn trước, đọc công khai có phương pháp nếu truy cập được. Tối đa sáu tài liệu/kênh nguồn liên quan. Không dùng tính phổ biến một vấn đề kinh tế để suy nhu cầu nghe truyện; không lách Google browser origin denial hoặc form/paywall.
5. Đối soát scope: phân biệt acceptance của chương trình nghiên cứu với outcome sau sản xuất. Commission yêu cầu kế hoạch kiểm chứng và nói “nếu có thể” với người xem thật; không tự tạo điều kiện phải chứng minh causal effect/retention rồi kéo dài nghiên cứu vô hạn. Giữ các khoảng thiếu thực chứng là PARTIAL/BLOCKED riêng, không nâng điểm hoặc đổi lịch sử phần trăm.

## Bảo toàn và bàn giao

Bảo vệ tất cả file study ở 36afe79. Chỉ append navigation vào ba entrypoint khi chốt. Sources có URL, UTC retrieval, SHA và locator; raw ngoài Git. Không chấm lại vì một câu được viết hay hơn. Bàn giao rõ evidence thêm, kết luận thay đổi/không đổi, phạm vi còn bị chặn và owner decision riêng.
