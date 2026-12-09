# 26 — Kiểm toán độc lập hệ thống chấm điểm hiện có

**Ngày:** 09/12/2026 · **Phạm vi:** nội dung kịch bản và năng lực phân biệt mô tả của C1 trong 12 case timeline đã đăng ký trước. **Trạng thái:** audit research, không sửa rubric, điểm, dữ liệu thô hoặc stimulus.

## Kết luận

Hệ thống hiện tại hữu ích như một bộ câu hỏi biên tập và hồ sơ bằng chứng, nhưng chưa có bằng chứng đủ để gọi là thang đo có reliability/validity hay công cụ dự báo hiệu suất YouTube. Có ba hệ thống riêng cần giữ đúng phạm vi:

1. **Script Quality & Integrity v0.1** đo chất lượng bản thảo và critical failures theo tám chiều; nó không đo trực tiếp cảm xúc/hành vi người xem. Các finding về dữ kiện có thể kích hoạt FAIL/HOLD theo CF-01…08.
2. **Narrative Quality v0.1** là thang 10 chiều /100, được đóng băng sau calibration giới hạn; chính tài liệu ghi rõ bất đồng còn đáng kể và chưa chứng minh reliability/validity. Đây là đánh giá văn bản theo brief, không phải audience outcome.
3. **YouTube scorecard v1** có chín chiều, trọng số cộng 100. Với YT-EXP-001–003 bản `final-script.md`, Demand 15 và Competition 5 là NE; do đó `55/80`, `66.25/80`, `50/80` là điểm trên **80 trọng số được đánh giá**, không phải điểm /100 và không được quy đổi bằng cách chia cho 100. Đây là điểm **v1**, không phải v2; v2 được báo riêng tại Phase 04: Narrative 75/90/90 và YouTube 58.75/67.50/61.25 trên 80 trọng số được chấm (20 NE). Đây là lượt reviewer và phiên bản khác, không phải mức tăng hiệu quả đã đo. Không được dùng điểm này làm chuẩn hiệu suất.

C1 là candidate EXPERIMENTAL khác: sáu điểm Q/C/O/E/P/I trên thang neo 0–4. Preregistration không cho phép tổng hợp có trọng số khi thiếu coverage, và `E=NE` ở CONTENT-25 là lựa chọn đúng cho case hồi tưởng hài. Receipt/raw reader reports cho 12 case chỉ có một đánh giá C1 mỗi case, không có inter-rater agreement. C1 có variation mô tả hẹp; khả năng phân biệt chất lượng hoặc hiệu suất thị trường là **NOT_ESTIMABLE** từ mẫu này.

## Kiểm tra coverage, join và phép mô tả

Twelve case IDs được chọn trước là CONTENT-01, -02, -04, -10, -11, -14, -16, -18, -21, -24, -25, -28. Điểm được trích từ đúng timeline/C1 trong report reader; CONTENT-25 dùng file bổ sung riêng. Metadata snapshot công khai được ghép bằng `video_id` từ `benchmark-videos.csv` và `content-case-index.csv`; ngày snapshot 09/12/2026. `UNKNOWN` được giữ nguyên, không điền bằng 0 hay suy ra từ dữ liệu khác. CSV đi kèm lưu nguyên public views, tuổi ngày và mẫu số VPD.

| Phép mô tả | Coverage / kết quả | Cách đọc và giới hạn |
|---|---|---|
| Vector C1 nguyên bản | 12 case; 11 vector đủ 6 chiều, CONTENT-25 có E=NE | Không có tổng /24 hay điểm /100 cho cả 12. E=NE vì không áp dụng hồi tưởng hài; không phải thiếu chất lượng. |
| Trung bình sáu chiều bằng nhau | Chỉ 11 case cùng coverage; khoảng 2.83–3.67/4. Mean development 3.42 (n=8), holdout 3.28 (n=3) | Chỉ là phép mô tả exploratory được prereg cho coverage bằng nhau. Chênh lệch không chứng minh phát triển/holdout, vì nhóm holdout chỉ còn ba case khi bỏ E-NE và khác genre/channel/tuổi. |
| Trung bình năm chiều chung Q/C/O/P/I | 12/12; khoảng 2.80–3.60/4. Mean development 3.35 (n=8), holdout 3.15 (n=4) | Đây là lát cắt chung để mô tả, không phải “C1 total” hay sửa vector. Bỏ E làm mất chiều cơ chế kinh tế. |
| Quan hệ thứ hạng với public VPD | 6 chiều, n=11: Spearman ρ≈0.16. Năm chiều chung, n=12: ρ≈−0.21; bỏ CONTENT-25: n=11, ρ≈0.00. | Thăm dò mô tả, không p-value/CI, không causal. Các mẫu có khác biệt rất lớn về channel, genre và tuổi. VPD là views tích lũy / ngày tuổi lịch đến snapshot, không phải tốc độ views ở cửa sổ cố định. |
| Quan hệ thứ hạng với views tích lũy | 6 chiều, n=11: ρ≈−0.13. Năm chiều chung, n=12: ρ≈−0.40; bỏ CONTENT-25: n=11, ρ≈−0.23. | Views thô trộn tuổi, phân phối và quy mô kênh; CONTENT-25 đăng năm 2016 có 98,547,267 views ở snapshot, làm khác biệt quy mô/tuổi đặc biệt lớn. Không diễn giải các hệ số này như predictive performance. |

Ngay trong các case C1 cao, hiệu suất quan sát không cùng một mức: CONTENT-01 có 5D=3.6 nhưng mới 31 views, tuổi 1 ngày; CONTENT-24 có 5D=3.6 với 13 views, tuổi 148 ngày; CONTENT-25 có 5D=2.8 và 98.5 triệu views, tuổi 3,905 ngày. Ngược lại, CONTENT-18 đạt 3.6 với 854,011 views và tuổi 773 ngày. Đây là phản ví dụ chống suy luận đơn điệu “điểm cao → nhiều views”, không phải bằng chứng C1 vô dụng hoặc script không ảnh hưởng. Metadata quan sát không có impressions, traffic source, title-change history, paid distribution hay Studio analytics.

**Development/holdout:** prereg split theo channel: Đời Thừa, Chuyện Lợi, Company Man và Modern MBA là development; các channel khác là holdout. Trong 12 case, development n=8 và holdout n=4. Không tái dùng holdout để sửa tiêu chí. Đây là convenience sample chứ không phải holdout thống kê độc lập: coordinator đã biết metadata, forensic đọc một số nội dung khác trong dự án, các case có genre và thời gian xuất bản rất khác. Raw reports ghi nhận phân tách chấm với performance, nhưng audit này không tái chạy quy trình reader hoặc xác minh điều kiện đó độc lập. Coordinator có metadata; không gọi quy trình này double-blind.

**Độ nhạy trọng số:** theo prereg, thử doubling từng chiều riêng lẻ trên 11 vector sáu chiều đủ coverage (chuẩn hóa lại tổng trọng số); không chọn bộ có tương quan thuận nhất làm “bản tốt”. Spearman với VPD dao động xấp xỉ 0.01–0.33 giữa sáu perturbation, so với khoảng 0.16 bằng trọng số đều; các hoán vị case cũng đổi. Mẫu nhỏ, nhiều ties và confounding khiến đây chỉ là fragility check, không phải tối ưu trọng số. Không thay neo/trọng số C1.

## Audit 16 chiều được yêu cầu

“Ngoài văn bản” nghĩa là cần input khác transcript/kịch bản. Một dấu hiệu trên chữ chỉ có thể là proxy hoặc giả thuyết, không xác nhận outcome.

| Chiều | Input quan sát được phù hợp | Overlap / ranh giới cần giữ | Phạm vi đo |
|---|---|---|---|
| Topic demand | Search/Studio/query data, cohort và audience được xác định, thời điểm/ngôn ngữ/thị trường | Tách khỏi trend và từ khóa; view của một video không đo nhu cầu chưa đáp ứng | Ngoài văn bản; hiện không có audience data. |
| Trend | Chuỗi thời gian cùng định nghĩa term, khu vực, kỳ và mẫu số | Tăng tìm kiếm không tự là demand cho đúng premise; Google Trends index không phải search volume tuyệt đối | Ngoài văn bản; chỉ research evidence. |
| Evergreen | Thời gian duy trì nhu cầu qua cohort, recency sensitivity, nội dung cạnh tranh | Tuổi thọ chủ đề khác tốc độ hiện tại; evergreen/quiet không phải điểm trừ hoặc yêu cầu đổi thành trend | Ngoài văn bản và thường cần theo dõi dài hạn. |
| Relevance | Brief, nhóm người xem mục tiêu, nhu cầu/tình huống, bằng chứng liên quan | Không nhập vào độ phổ biến; premise có thể liên quan nhưng ít demand quan sát được | Quan hệ giữa research và brief; không thể suy từ script một mình. |
| Premise | Câu hỏi trung tâm, phạm vi, mâu thuẫn/lời hứa; brief và script | Gần Q (C1), N05 và N10; ghi nhận một lần, tránh cộng cùng dấu hiệu vào nhiều điểm | Văn bản + brief; phán đoán cấu trúc. |
| Click potential | Title/thumbnail thật, pairing, concept test; sau xuất bản cần impressions/CTR và traffic source | Không phải script quality; chỉ title text hoặc câu mở không chứng minh click/CTR. Packaging v1 là potential, không outcome | Cần artifact packaging/experiment hoặc analytics; transcript-only NOT_ESTIMABLE. |
| Opening | Đoạn mở script theo locator, lời hứa và bridge vào nội dung | Q/C1, N05/curiosity và rubric YouTube “Opening” có vùng chồng; tách rõ promise, setup, bridge thay vì đếm hook nhiều lần | Văn bản-only có thể audit; retention 30 giây cần analytics. |
| Narrative | Tiến trình trạng thái, lựa chọn–hệ quả, POV, cấu trúc | Giao với N01–N06, C, O, P; không đòi drama hay escalation nhanh. Nội dung giải thích/danh sách có thể tiến triển qua hiểu biết | Văn bản; phán đoán, cần locator và counterevidence. |
| Economics | Cơ chế được kể, ledger/số liệu/source, phép tính và giả định | C1-E đo cách cơ chế hiện diện, không xác minh đúng ngành; tách SOURCE khỏi VERIFIED. Không yêu cầu mọi genre có economics | Cơ chế trên text có thể audit; độ đúng cần oracle/sổ liệu/source ngoài. |
| Emotional | Hành vi, giá trị, quan hệ, stakes và sự đổi nghĩa | N07, C và I có thể cùng thấy một câu nhưng khác câu hỏi; không suy cảm xúc khán giả hoặc ép bi kịch | Cơ hội cảm xúc được văn bản tạo ra; audience response ngoài phạm vi. |
| Listening | Nghe một lượt/read-aloud, đánh dấu số/thuật ngữ, lỗi hiểu và vị trí cần nhìn lại | O/N08 liên quan; câu ngắn, tốc độ nhanh hay số ít không tự tốt hơn. Transcript không đo giọng, âm thanh hay comprehension thực | Text proxy; nghe kiểm định cần người nghe/audio. |
| Attention | Câu hỏi, thay đổi hiểu biết, lựa chọn, cue định hướng theo thời gian | Chồng với opening/Q, narrative/C và pacing; không biến thành tần suất cliffhanger hay giả retention | Script có thể đưa ra giả thuyết; attention/retention là outcome ngoài text. |
| Payoff | Lời hứa mở đầu, bằng chứng/diễn biến và trạng thái kết; locator đầu/cuối | P (C1), N09/N10, Q; một payoff không cần thành công/closure tuyệt đối nếu giới hạn được nêu | Văn bản; không chứng minh satisfaction/remembering. |
| Identity | Claim scope, cách gán agency/trách nhiệm, tiếng nói/quan điểm, nguồn và certainty | C1-I chưa được diễn giải nhất quán (ethics, accuracy, balance, identity); không phải verdict đạo đức về nhân vật/tác giả. Guardrail có thể khác điểm chất lượng | Text + nguồn/context; factual và ethics review cần chuyên môn riêng. |
| Originality | Corpus cạnh tranh có định nghĩa, query/ngày, phạm vi thể loại và so sánh premise/cách triển khai | Novelty không đồng nghĩa tốt hoặc khác biệt cảm nhận; phụ thuộc corpus, chồng với premise/identity | Ngoài một script; cần corpus/source search, hiện không đủ để đo chắc. |
| Feasibility | Độ dài, quyền sử dụng, khả năng lấy nguồn/nhân vật, nguồn lực sản xuất, thời hạn | “Adaptability” v1 không chứng minh khả thi; script words chỉ ước tính thời lượng nếu nêu tốc độ/giả định | Một phần từ text; sản xuất, rights, access và lịch cần thông tin ngoài. |

## Sai khác diễn giải trong C1 cần giữ làm calibration finding

- **I — identity/non-distortion:** đọc C1 không dùng cùng một tiêu chuẩn. CONTENT-21 dựa vào tự giới hạn trải nghiệm cá nhân; CONTENT-24 xem cả khái quát hóa về cư dân nông thôn và tình huống không gắn nhãn; CONTENT-28 xem sự hiện diện tiếng nói doanh nghiệp/người lao động và giới hạn phạm vi transcript; CONTENT-01 ghi nhận cách kể không xác thực sự kiện. Các thứ này liên quan nhưng không đồng nhất: scope của claim, representation, evidence balance và tính xác thực cần được ghi riêng trước khi kết luận. C1-I hiện không phải audit tính thật hoặc verdict đạo đức.
- **E — economics:** một số phản chứng coi thiếu oracle/đối soát là hạn chế điểm cơ chế, dù C1 được chấm trên văn bản. Trong CONTENT-01/02/04/10, số tiền/phép tính là lời SOURCE chưa kiểm; mô tả cơ chế có thể cụ thể trong khi sự thật bên ngoài vẫn UNKNOWN. Chấm representation của economics và kiểm chứng economics phải tách cột.
- **O — orientation/listening:** timeline, signpost và mật độ số có thể mô tả từ transcript; “nghe dễ” chỉ là hypothesis nếu chưa có audio/listener test. Auto-caption error cũng không mặc định là lỗi lời dẫn gốc.
- **Q/P — promise và payoff:** có report lấy câu hỏi transcript, có chỗ bám title/metadata. `content-case-index` xác nhận title riêng nhưng C1 Q vẫn cần nói input cụ thể. Không gộp lời hứa quảng cáo với lời hứa văn bản; title alignment cần artifact title thật.

Các phản chứng trong từng raw C1 report được giữ lại trong CSV dưới dạng locator gốc, không thay điểm để “chuẩn hóa” khác biệt. Coordinator verification còn ghi rõ lỗi timeline thiếu CONTENT-25 đã được bù bằng file riêng; sửa lỗi đơn vị ở report CONTENT-27 không thuộc 12 case, không tái diễn giải tại đây. Coordinator review là self-review, không phải reviewer độc lập thứ hai. Không gọi nghiên cứu này là double-blind.

## Đánh giá cuối và giới hạn

- **Market discriminative ability / criterion validity:** NOT_ESTIMABLE. Có thể xếp mô tả case theo vector, nhưng không có gold standard chất lượng, listener test, CTR/impressions/retention hoặc nhiều fresh raters để kiểm định phân biệt dự báo.
- **Holdout performance:** NOT_ESTIMABLE. Bốn case holdout dị thể, không đủ cohort và không được dùng để sửa rubric; mean mô tả chỉ báo coverage, không là benchmark.
- **Demand/trend/evergreen/relevance/novelty/feasibility:** NOT_ESTIMABLE nếu thiếu input tương ứng; văn bản không lấp chỗ trống.
- **Suy luận về tốc độ:** nội dung chậm, lặng hoặc evergreen không tự “fail attention”. Đánh giá xem đoạn có đổi state/understanding, có chức năng, và payoff đúng với lời hứa/brief; chưa có dữ liệu người nghe để kết luận retention thấp/cao. Thị trường ghi nhận nhịp chậm có chức năng trong case study, nhưng đó vẫn là diễn giải trên transcript.

Evidence gap then chốt để đổi kết luận: nhiều reviewer mới chấm độc lập cùng packet ở cả development lẫn holdout; adjudication giữ raw score; title/thumbnail concept test và listener comprehension test; nếu đánh giá performance thì cần Studio impressions/CTR/retention cùng traffic source, ngày/tuổi, channel và topic cohort đủ đồng đều. Những kiểm tra đó chưa có trong audit này.

## Provenance đọc

Đọc đúng: `benchmarks/narrative-quality-rubric.md`; `benchmarks/script-quality-rubric.md`; `docs/youtube-content-experiment-round-01-plan.md`; `research/youtube-content-optimization/sources/calibration-preregistration.md`; market reports `05-market-landscape.md`, `06-normalized-performance-analysis.md`, `07-deep-dive-case-studies.md`, `08-underperforming-content-analysis.md`; `council/market-coordinator-verification.md` và JSON receipt; `datasets/benchmark-videos.csv`, `datasets/content-case-index.csv`, `datasets/matched-performance-pairs.csv`; raw reader C1/timeline sections cho 01/02/04/10/11/14/16/18/21/24/28 và `market-research/content-25-timeline.md`. CSV receipt ghi từng locator/metadata row.

Không đọc nội dung của `experiments/` hoặc `rewrites/`, không đọc raw transcript exports; không mở web hoặc thêm nguồn mới; không sửa source/report/rubric/score. Tính toán chỉ dùng Python standard library, không lưu script. Requested runtime `gpt-6-luna/high`; runtime identity/effort thực tế: **UNKNOWN**. Audience data không có.

## Đính chính của coordinator sau bàn giao

Bản [raw audit](26-existing-scoring-system-audit.raw.md) được giữ nguyên. Researcher chưa nạp Phase 04 nên ghi nhầm tổng v2 là UNKNOWN. Coordinator đối chiếu [báo cáo 16](../script-audits/16-cross-script-weakness-analysis.md) và [receipt phép tính](../council/forensic-coordinator-verification.json) rồi sửa đúng câu về v2; không sửa raw score hay kết quả thị trường. Đây là đính chính có nguồn của coordinator, không phải kết quả reviewer tự cập nhật. Numeric Trend v2 vẫn UNKNOWN.
