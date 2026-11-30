# FLAGSHIP-002 — architecture addendum v0.2

Ngày 2026-11-30. **Đề xuất mở kiến trúc theo giao việc coordinator; chờ independent genre gate và replay trước prose.** Chưa sửa hoặc chèn vòng mới vào `final-script.md`. Mọi yếu tố ngành/người/giá/terms/đơn hàng/outcome dưới đây là **SIMULATION**.

## Vấn đề, quyết định và phạm vi giữ

Targeted cut R1/R2/R3 để lại bản kể body2.834units, estimate11,81–14,17phút ở200–240units/phút. Bản đó được giữ nguyên tại [revision-v1-short](revision-v1-short.md), SHA-256 `596e12829499848cbf5c18e9418b457cc92b76c3ccbfee092207fd4678be070a`. Coordinator yêu cầu tiếp tục đáp ứng15–20phút; không chấp nhận gọi bản ngắn hoàn thành, không đổi estimator hoặc chèn reflection để đủ count. Đây là gap của một lần thực thi sau cắt, không chứng minh architecture không thể kể dài hơn bằng cách khác.

Coordinator giao thêm một vòng cung ứng–tồn kho có giao dịch và hệ quả, phục vụ câu hỏi giá trị/công của conceptB. Giữ **CNQ, Business Competition chính, sáu tuần, ngôi hai giới hạn ở Yến, động cơ/agency, hai tuần cuối làm criterion**. Bảng mới của Bình vẫn là thay cách chào/gộp thông tin đã có, tuần4 vẫn dư450.000; dừng bản so không được kể thành lựa chọn tối ưu. Giữ các cuts R1/R2/R3, không đưa lại phần giải nghĩa tự bảo vệ hoặc thủ tục Sơn.

Author chọn đúng cấu hình nhỏ coordinator gợi ý: bốn kitK, dùng2+1, cộng0,5giờ mỗi tuần. Lý do là đủ một giao dịch và một kỳ phản hồi mix, replay được mà không mở thêm debt/credit/returns hoặc nghề mới. Đây là lựa chọn mô phỏng được giao, không phát hiện từ dữ liệu nhà cung cấp.

Vòng mới liên quan cạnh tranh vì sau phản ứng Bình, Yến muốn kiểm một cách giữ phần bù công mà **không cần hạ giá khách trả**: thay lựa chọn mua đầu vào của nhóm sửa mình tiếp tục cung cấp. Nó tạo mặt khác của cùng quyết định kinh doanh, không thay CNQ thành bí ẩn mất tiền hoặc hành trình mở rộng kho. Khách vẫn quyết định sửa/đổi/không làm; mã máy họ mang đến không đổi theo thứ Yến đã nhập.

## Những input bị override — không sửa hồi tố

Architecture v0.1 và14inputs ở [input-freeze](input-freeze.json) giữ nguyên. Chỉ addendum này cùng [ledger v0.2](narrative-ledger-v0.2.yaml) bổ sung/override các vùng sau cho lần prose kế:

| Vùng v0.1 | Canon v0.2 | Giữ nguyên |
|---|---|---|
| `world.service_rules.repair.parts_consumables_per_job_vnd=500000` cho mọi repair; inventory mua đúng việc/dùng hết. | Tuần1–4 như cũ. Tuần5 mua một lô4kit cùng mãK,400.000/kit gồm linh kiện và vật tư trực tiếp; dùng2W5 và1W6. Những repair còn lại mua đúng việc500.000/kit; không tồn nhóm khác. | Giá khách900.000, tuần2 là750.000; phí100.000 nằm trong900.000; repair counts và thời gian sửa/kiểm cũ. |
| Ledger không có tồn cuối kỳ, parts cash=parts consumed. | Có tồn2kitK cuốiW5 và1kitK cuốiW6, định giá theo cost400.000/kit. Cash mua parts và consumed cost tách nhau. | Không credit, debt, receivable, subsidy, resale hoặc refund mới. |
| W5/W6 giờ trực tiếp7,3/7,9; không có giờ nhận/đối chiếu tồn. | Thêm0,5giờW5 nhận/đối chiếu lô và0,5giờW6 đối chiếu mã/việc/kit còn lại: giờ7,8/8,4. | Huy vẫn chỉ1giờW5, không thêm job/vật tư; công tự chọn100.000VND/giờ. |
| Final window vật tư3,5triệu, giờ15,2, công1,52triệu, residual1,68triệu. | Consumed cost3,2triệu, giờ16,2, công1,62triệu, residual1,88triệu. Cash tăng1,48triệu và tồn tăng0,4triệu trong hai tuần cuối. | Thu6,7triệu từ7repair và4paid nonrepair; không full-shop profit/đủ sống. |
| Sáu tuần cuối cash8,25triệu, không tồn. | Cash8,05triệu và tồn0,4triệu; residual trước overhead/tương lai3,45triệu. | Opening allocation5triệu; thu17,2triệu; toàn counts cũ. Không cần đọc số sáu tuần trong prose nếu không phục vụ lựa chọn. |

`world-model`, ledger và knowledge map v0.1 không được đọc như current quantitative canon ở các vùng này; chúng vẫn là snapshot đúng của lần trước. [Raw audit v1](fact-consistency-audit.md) không xác minh v0.2. Các snapshot `not_started` là lịch sử như FC-N01, không lý do sửa input khóa. FC-N02 vẫn áp: khách khác tuần1 chưa có báo giá đổi riêng, không được nói anh giữ dù đắt hơn.

## World assumptions nhỏ, đủ để replay

K là **mã kit của nhà bán hư cấu** cho một nhóm máy được đặt ra trong truyện, không taxonomy chất lượng hoặc claim tương thích ngoài đời. Kit gồm phần màn cùng vật tư trực tiếp đi với việc ấy. Những kit khác cần cho ba việc W6 không thay được bằng K; chỉ nói đúng mã trong world, không giải thích thao tác sửa. Không nêu brand/model thật hoặc tiêu chuẩn kỹ thuật chưa kiểm.

Nhà bán hư cấu chào lô tối thiểu4kitK,400.000/kit; mua lẻ đúng việc trước đó là500.000. Trả đủ1,6triệu khi nhận lô W5; không giả credit/return terms của supplier thật. Hàng được Yến nhận và đối chiếu đủ số/mã trong0,5giờ mới tính; chi phí này vào nhóm thử. Chưa có điều khoản bán lại, đổi tiền hoặc coi hàng tồn là cash.

Trước mua lô, **hai trong ba repair đã được đồng ý ở W5** thuộc nhómK. Tách đúng những việc cũ này, không thêm inquiry/assessment/repair hoặc bắt khách hứa trước khi biết kết quả kiểm. Việc thứ ba cần mã khác, mua500.000. SangW6, chỉ một trong bốn repair thuộcK; ba việc khác cần kit đúng mã, tổng cash1,5triệu. Một kitK còn cuối kỳ không bị gán hỏng, mất giá hoặc bán được: nó vẫn là vật tư trị giá cost400.000 chưa tiêu dùng, chưa biết khi nào dùng tiếp.

## Beats mới và phụ thuộc

| Beat / thời điểm | Điều Yến biết trước | Hành động, đường POV và giao dịch | State/tri thức sau và quyết định |
|---|---|---|---|
| A2-1 / sau phản ứng Bình, trước mua W5 | Giá900.000 còn có người chọn; phí/bản so không còn khác biệt với mọi mục đích. Nguồn parts trước mua đúng việc500.000. | Sau khi hai việcK đã nhận, Yến nhận offer lô từ người bán hư cấu qua trao đổi trực tiếp/tin nhắn. Đối chiếu mã hai máy với kit được chào, so tiền mua hai kit lẻ1triệu với lô4kit1,6triệu. | Lô giảm100.000/kit nhưng phải chi thêm600.000 ngay so với chỉ mua đủ hai việc, còn hai kit chưa có việc đã nhận. Yến chọn mua; chưa có kết luận “mua sỉ luôn lời”. |
| A2-2 / W5 nhận và dùng | Có hai việcK đồng ý và một việc khác; biết số tiền phải trả, chưa có hàng trong tay. | Trả1,6triệu, nhận/đối chiếu4kitK trong0,5giờ. Dùng hai cho hai repair đã nhận; việc còn lại mua riêng500.000. Trả các máy đã làm, giá khách không đổi. | Tiền trả partsW5 là2,1triệu, vật tư đã dùng1,3triệu, còn2kitK cost800.000. Lựa chọn đã thành thanh toán, hàng và công việc hoàn tất; không chỉ lời cân nhắc. |
| A2-3 / W6 trước/đan với Sơn | Còn2kitK, không phải hai việc sửa tự động. | Đối chiếu các việc thực sự được chọn/nhận trong tuần: một dùngK, ba cần mã khác. Mua đúng ba kit khác500.000/kit; dùng mộtK, dành0,5giờ cho đối chiếu mã/việc/tồn. Không chào sửa sai mã hoặc gợi khách đổi máy theo hàng mình còn. | Sốrepair tăng3→4 nhưng K chỉ dùng thêm1. Cuối kỳ còn1kitK. Giá trị hàng không tự trở thành tiền, và lượng job không đại diện nhu cầu từng mã. |
| A2-4 / cuốiW6, nối khép kỳ | Nhìn thấy kitK còn và cash chi mua; đã có receipts/giờ của hai tuần cuối. | Khép tiền thu, consumed cost, công gồm giờ mới, đồng thời chỉ rõ phần cash còn nằm trong kit chưa dùng. Giữ offer khách nhưng không đặt lôK tiếp khi chưa có việc phù hợp. | Cùng tiêu chuẩn phần bù công, nay trả bằng1,88triệu residual, gồm1,48triệu tăng cash và0,4triệu tồn. Chưa biết cầu tiếp/overhead/tương lai; không nói discount thất bại hoặc đổi chiến lược thắng Bình. |

Supplier chỉ cần chức năng người bán/offer; không cần biography hoặc conflict phụ. Yến không biết danh sách khách tuần6 khi quyết muaW5. Counts cuối nằm ở author model; narrator không được cho nhân vật dùng trước. Thông tin về mã phải vào qua máy đã nhận/đơn đã xác nhận và hàng thực nhận, không một “chuyên gia” xuất hiện giải đáp.

## Knowledge map bổ sung

| ID / nối map frozen | Knowledge-before → after | Application / consequence | Source hoặc assumption |
|---|---|---|---|
| K2-A / C4→C5 | Biết đầu ra900.000 và cost mua theo việc; chưa so discount với lượng phải mua → biết unit cost thấp hơn cần cash lớn hơn trước khi có đủ job. | Mua lô có hai việc đã nhận nhưng trả cho bốn; tiền và hàng đổi thật. | SIMULATION A2-1/2; SRC-17 chỉ cho kênh parts/đặt sỉ, không giá/lô/terms. |
| K2-B / C5 | Đã chi2,1triệu parts trong tuần → tách1,3triệu dùng và0,8triệu còn; không trừ toàn bộ2,1triệu như consumed cost. | Ghi tồn thay vì gọi cash ra là expense hết; cộng0,5giờ nhận hàng vào công. | SIMULATION ledgerW5; VERIFIED-arithmetic chỉ sau replay theo những giả định đó. |
| K2-C / C6 | Hai kit còn có thể phục vụ việcK; chưa biết mix tuần tới → bốnrepair mới chỉ dùng mộtK. | Mua ba kit khác để làm đúng việc đã nhận; còn mộtK nên không đặt lô tiếp. | SIMULATION compatibility group/mix/time; không claim phổ biến nghề hoặc tồn có thể đổi ngay ra tiền. |
| K2-D / C7 | Đã biết receipts và hours; chưa khép cash/inventory cùng kỳ → residual không bằng cash tăng khi vật tư còn chưa dùng. | Cùng1,88triệu gồm cashdelta1,48triệu và tồn0,4triệu; không gọi đủ sống/lãi toàn tiệm. | SIMULATION model; phép kiểm ledger mới không field-validation. |

Các discoveries cũ về khoản bù, công ca không sửa và phản ứng đối thủ vẫn làm phát sinh choices. Không biến toàn truyện thành lesson tồn kho. Criterion từ đầu vẫn trả được vì đo phần thu sau vật tư **đã dùng** và công phát sinh; khi sửa prose cần làm rõ từ “đã dùng” ở điểm đặt scope, không thay criterion sau outcome để che cash.

## Function và deletion tests

- Bỏ **giao dịch mua lô** thì không có dòng cash1,6triệu, vật tư tồn hoặc lựa chọn nhận rủi ro mix; vòng này chỉ là một đoạn nói giá sỉ. Cần đủ chọn→trả→nhận→dùng, không bắt đủ từng thao tác sửa.
- Bỏ **hai jobK đã nhận trước mua** thì quyết định nhập giống cược cầu không có căn cứ. Chúng là hai việc cũ trong countsW5; không tạo khách mới để chứng minh.
- Bỏ **mixW6 khác mã** thì bộ còn lại có thể chỉ là kết quả trừ bốn trừ ba, chưa thấy lý do “nhiều việc” không tự tiêu tồn. Ba kit khác được mua và dùng là consequence nghề thực trong world.
- Bỏ **0,5giờ mỗi tuần** mà giữ hoạt động nhận/đối chiếu sẽ làm dư đẹp bằng lao động biến mất. Nó chỉ cần xuất hiện khi có việc, không đọc định mức chuẩn của ngành.
- Bỏ **phép khép cash với tồn** thì ending1,88triệu dễ bị nghe thành toàn tiền có thể rút. Cần nói phần400.000 còn là một kit, không thêm lecture kế toán.
- Bỏ riêng Huy vẫn không đảo strategy; giữ ngắn vì continuity/cost1giờ đã có, không làm pivot thứ tư. Cắt R1/R2/R3 giữ nguyên hướng, không khôi phục câu thừa để tăng budget.

## Source boundary và phản chứng

[Register](source-register.md)/[addendum](research-addendum.md): SRC-16 body242–266 chỉ một provider tự chào dịch vụB2B cho thợ/cửa hàng và hỏi quote. SRC-17 body270–294/309–321 nói parts đúng nghề, đơn xác nhận lại, listing chỉ một phần, người mua sỉ hỏi riêng. Hai trang cùng Vietfones family, không hai xác nhận độc lập. Chỉ hỗ trợ **existence loại kênh/offer**, không xác minh wholesale price, MOQ, credit, return, lead time, stock, compatibility hoặc quality.

Mọi giá400.000/500.000, lô4, groupingK, time blocks, số job dùng từng mã, điều kiện nhận/trả tiền và outcome là **SIMULATION của người bán hư cấu**. Không dùng tên thật cho terms hoặc thêm nguồn/quotes/phỏng vấn. Không browse, nhập giá thật hoặc fieldwork ở extension này.

Lô này thực sự giảm consumed cost300.000 trên ba kit đã dùng; thêm công100.000 nên realized residual tăng200.000 so model cũ. Tuy nhiên finalcash thấp hơn200.000 và có kitcost400.000. Không gọi việc mua là sai để có bài học “biết giới hạn”; không gọi nó tối ưu vì chưa biết dùng kit còn lại hoặc alternative khác. Nếu mix phù hợp hơn/khác, giá hoặc công đổi, kết quả có thể đổi. Không vẽ failure hoặc bán hết tồn phút cuối để thưởng nhân vật.

## Budget và cách dùng dung lượng

Base thực đã cắt: C1–C7 lần lượt480/533/526/542/325/170/258units, tổng2.834. Đây là anchor, không định mức phải giữ từng câu. Budget prose mới đề xuất:

| Chặng | Units dự kiến | Chức năng thêm/giữ |
|---|---:|---|
| C1 | 480 | Hook/criterion/agency, chỉnh rõ consumed materials trong scope khi cần, không mở inventory lecture sớm. |
| C2 | 530 | Giá thử và giờ ca không sửa, giữ feedback. |
| C3 | 525 | Oanh mua công kiểm, credit rule và nền phản ứng Bình. |
| C4 | 540 | Response/alternatives và chọn sản phẩm; dẫn tới việc giữ giá và kiểm đầu vào. |
| C5 | 725 | Cũ325, thêm khoảng400 cho hai việcK→offer lô→quyết định→thanh toán/nhận/dùng; Huy gộp ngắn. |
| C6 | 470 | Cũ170, thêm khoảng300 cho mixW6 và việc mua mã khác; Sơn vẫn payoff ngắn, không thủ tục lặp. |
| C7 | 440 | Cũ258, thêm khoảng180 cho consumed/cash/tồn và quyết định không đặt lô tiếp; một phép khép, không bảng sáu tuần. |
| **Body** | **3.710** | Trong planning3.600–3.900; từng đoạn mới phải trả một dependency/action/consequence. |

Title/disclaimer đang42units; whole dự kiến3.752≤4.000. Cùng200–240units/phút, body khoảng15,46–18,55phút, whole15,63–18,76phút. Đây là budget, chưa có prose hoặc human timing cho v0.2. Không coi đạt bảng này là đạt thực tế: nếu action mới vẫn bị tóm lược hoặc phần viết chỉ lặp phép tính, báo lại thay vì nhét số units.

## Gate và điểm dừng

Author đã tự replay [ledger v0.2](narrative-ledger-v0.2.yaml) và giữ phạm vi/hashes khi bàn giao pack. **Independent genre gate: PENDING. Independent money replay: PENDING. Prose extension: NOT STARTED.** Các hồ sơ `revision-log.md`/`final-development-addendum.md` hiện gắn bản short, chưa cập nhật như thể final v0.2 đã có.

**Self-check đã thực hiện:** Ruby/Psych parse YAML mới, Decimal tính từ rates/counts từng tuần và hai cửa sổ; kiểm partitions, mua/dùng/tồn, giờ/công, cash roll-forward và reconciliation. Khớp cash cuối8.050.000, tồn400.000; cửa sổ cuối residual1.880.000 = cash tăng1.480.000 + tồn tăng400.000. Giữ nguyên counts/receipts/giờ cũ ngoài0,5giờ mới mỗi tuần,14inputhashes và4review-lockhashes; bản short và provisional final chưa đổi bytes. Budget3710/whole3752 và local link targets khớp. Lượt script kiểm đầu lỗi cú pháp trước thực thi; lượt đã sửa chạy xong các assertions. Đây là self-check số/provenance, không genre pass hoặc xác minh kinh tế ngoài đời.

Chỉ sau coordinator cho đi tiếp từ gate mới viết actual final trên canon hợp nhất. Lượt review đó cần kiểm vòng đầu vào có phục vụ Business Competition/CNQ, có giao dịch thật, knowledge làm đổi việc, không nhiều thủ tục hoặc một lesson tồn kho tách rời. Không tự cấp quality pass hoặc thay acceptance của người dùng.
