# FLAGSHIP-002 — final development addendum

Ngày2026-11-30. Nối actual final với canon frozen và extension được gate, giữ lịch sử. **Authoring handoff đã khóa; independent recheck actual final đang chờ, không tự cấp quality acceptance.**

## Revision và bằng chứng trước prose

[Final-script](final-script.md) SHA-256 **`142be52bd53d89aa618ab9e542a94e4c5868ed0b1c7fb2960058a58d64fe6eff`**. Cùng author từ [draft-v1](draft-v1.md) `e23b85977e814f98d9d3f5ecd76cd968c422608c1d1efe930ea4e4e56c46023d`, qua [short](revision-v1-short.md) `596e12829499848cbf5c18e9418b457cc92b76c3ccbfee092207fd4678be070a`. Xem [revision log](revision-log.md) cho before/after/cái giá.

[Generation record](generation-record.md) ghi giao việc, hai report lưu trước usage-limit error được coordinator khôi phục, duration gap sau cut và quyết định mở kiến trúc. Không giả successful final turn/human review. [Editorial review](editorial-review.md) và [fact audit](fact-consistency-audit.md) vẫn gắn draftv1; final không tự nhận kết quả đó vì cùng tên dự án.

Model hiện hành là14inputs ở [original freeze](input-freeze.json) **cộng** phần override tại [architecture addendumv0.2](architecture-addendum-v0.2.md)/[ledger v0.2](narrative-ledger-v0.2.yaml). [Revision freeze](revision-input-freeze.json) khóa năm artifacts bổ sung trước prose. [Genre gatev0.2](genre-architecture-review-v0.2.md) là PASS để viết; [root arithmetic check](architecture-v0.2-arithmetic-check.json) ghi129derivedcells. Không biến hai kết quả đó thành final-text review do author tự làm.

## Nối actual final vào C1–C7 và knowledge map

F01–F72 là body split block dòng trắng, bỏ title/disclaimer; thoại đứng riêng tính một block. C1–C7 là chức năng từ [architecture](story-architecture.md)/[knowledge map](knowledge-progression-map.yaml), không headings mới trên script.

| Function | Actual locator / units | Knowledge và việc được thực hiện |
|---|---|---|
| C1/S1 | F01–09 /498 | Offer riêng Vân1,4−0,8=0,6triệu so sửa0,9; người khác muốn giữ nhưng chưa có quoteđổi riêng. Đặt giá/công và criterion trước outcome. |
| C2/S2 | F10–17 /533 | Việc làm xong; bốnrepair cùng12kiểm dùng11,2giờ, thiếu120.000 theo công tự chọn; đổi cấu trúc thu. |
| C3/S3 | F18–32 /526 | Kiểm/bản so được mua; Oanh trả100.000 nhưng không sửa. Huy là một repair đã xong, nối hậu kiểm sau. Fee nằm trong tổng900.000. |
| C4/S4 | F33–44 /542 | Bình chào công khai/gộp phần so vốn đã có;450.000 vẫn dương; Yến có alternatives rồi dừng deliverable. Không claim bảng gây mọi thay đổi counts. |
| C5/S5 +A2-1/2 | F45–56 /696 | Bỏ việc còn người muốn mua; hai repairKđã nhận dẫn chọn→trả→nhận→dùng lô4; còn haiK. Huy một giờ giữ ngắn, không pivot. |
| C6/S6 +A2-3/4 | F57–65 /441 | MixW6 chỉ dùng mộtK, ba việc cần mãkhác; Sơn chọn, nhận máy hoàn tất đúng giá. Còn mộtK, chưa đặt lô tiếp;0,5giờ đối chiếu được tính. |
| C7/S6close +K2-D | F66–72 /369 | Thu6,7triệu−consumed3,2triệu−công1,62triệu=1,88triệu; cashdelta1,48triệu+tồncost400.000. Giữ offer thử tiếp, không tối ưu/đủ sống. |

C5/C6 chứa ứng dụng/payoff cùng discovery đầu vào được gate; không gán Huy một pivot mới. Các insights cũ khoản bù/công nonrepair/đối thủ thích nghi vẫn tạo decisions, không bị thay bằng bài toán kho độc lập.

## Metadata lịch sử và hai lưu ý auditv1

**FC-N01:** `world-model.draft_boundary`, knowledge-map `script_status:not_started`/hashnull/`limits[0]` và ledgerstatus nói trạng thái lúc khóa architecture. Nay prose tồn tại với hashes trên; record/addendum mới nối đúng revision. Không sửa hồi tố input để giả kiến trúc đã biết kết quả.

**FC-N02:** `world-model.stages[S1].feedback` nói khách khác giữ máy “dù không rẻ nhất”. V1P07/finalF07 chỉ thể hiện anh muốn giữ máy, nghe giá và nhận sửa. **Không có báo giá đổi riêng của anh; không đủ support cho so thứ hạng giá.** Khi diễn giải actual script, bỏ cụm so giá đó; không lấy offer Vân áp sang anh hoặc thêm giá hư cấu để chữa. FinalF07 không khẳng định anh chọn phương án đắt hơn.

## Quantitative canon hiện hành

V0.1 vật tư500.000/repair, inventoryzero, giờ15,2 và ending1,68triệu là model của draftv1/short, **không phải ending actual final**. V0.2 minh bạch thay W5–6: mua4kitK×400.000; dùng2W5+1W6; một kitcuối theo giávốn400.000. Repair khác500.000 như cũ. Thêm0,5giờ nhận/đối chiếu mỗiW5/W6; không thay counts/receipts/fee/giờ sửa/Huy.

| Cửa sổ / đơn vịVND | Tiền thu | Tiền mua vật tư | Vật tư đã dùng | Giờ/công quy ước | Residual | Cash tăng / tồncuối |
|---|---:|---:|---:|---|---:|---|
| W5 |2.900.000|2.100.000|1.300.000|7,8h/780.000|820.000|20.000 /800.000|
| W6 |3.800.000|1.500.000|1.900.000|8,4h/840.000|1.060.000|1.460.000 /400.000|
| W5–6 |6.700.000|3.600.000|3.200.000|16,2h/1.620.000|1.880.000|1.480.000 /400.000|

F68 chuyển1.620.000 ra riêng trả công trước khi F69 nêu cashdelta1.480.000; không lấy imputed labor trừ khỏi cash khi chưa rút. Reconciliation `1.480.000+400.000=1.880.000`, stock theo cost không cash hoặc resale guarantee. Sáu tuần model cashcuối8.050.000+tồn400.000, residual3.450.000 từ vốn thử5triệu; final không đọc toàn ledger sáu tuần. Chi phí thuê/điện/thuế/công chung/tương lai omitted, không zero; không full-shopprofit hoặc fieldfeasibility.

## Source/fiction và POV

Disclaimer final41units nêu rõ người/cửa hàng/mã/giá/thời gian/điều kiệnmua/giao dịch hư cấu. SRC16–17 trong [research addendum](research-addendum.md) chỉ existence B2B/parts/quotechannel, cùng family, không giá400.000, lô4, groupingK, MOQ, compatibility, credit/return hoặc quality thật. SRC11/12/14 chỉ published repair/trade-in alternatives, không xác minh nhu cầu/giá/margin trongworld. Không browse, liên hệ hoặc thêm sourcequote thật ở revision.

Thông tin tới Yến qua offer Vân tự đưa, báo đã đổi, lời/bảng Bình, nhu cầu và thanh toán của khách, yêu cầu đặt hàng/offer trả lời/hàng thực nhận. Hai jobKđã được đồng ý trước mua; Yến chưa biết mixW6 khi quyếtW5. Sơn nằm trong ba jobmãkhácW6, không khách/job mới ngoài counts. Không thêm nội tâm Bình, supplierpractice chung, kỹ năng bất ngờ hoặc causalestimate từ tuần khác mix.

## Count, self-check đã chạy và giới hạn

Final title7 + disclaimer41 + body**3.605** = whole**3.653**units;72bodyblocks. Whitespace split giữ quy tắc cũ. Cùng200–240units/phút: body khoảng**15,02–18,03phút**, whole**15,22–18,27phút**; chưa human timing. Đạt band3.600–3.900/whole≤4.000 ở count; count/estimator không xác nhận quality/naturalness/retention hoặc độ dài nghe thực.

Đã đọc toàn final. Ruby/Psych đọc ledger; Decimal replay các anchors thực dùng: W2giờ/−120.000; lô4×400.000=1.600.000 so hai lẻ1.000.000; consumedW5=1.300.000/W6=1.900.000; cashparts3.600.000; receipts6.700.000; giờ16,2; công1.620.000; residual1.880.000 và cashdelta1.480.000. Kiểm23hashentries của original/review/revisionlocks nguyên, toàn local link targets của ba authorfiles tồn tại. Một assertion đầu dùng Decimal từ float JSON nên sai biểu diễn; đã sửa oracle qua string và chạy lại xong, không sửa model để làm check pass.

Tự đọc chronology/identity: Huy từW3→1hW5 không newjob; Sơn thuộc bốnrepairW6; kit flow4→2→1, không biết trước mix; transferlô chỉ diễn ra ở F54 sau xác nhậnF53. Câu tự bảo vệP51 và reflectionSơnP60 không được đưa lại. Đây là self-check hẹp, không independent final audit hoặc full manifest check286baseline thay coordinator.

**NOT RUN cho actual final:** independent final/comparative recheck, human reading/listening, field/technical validation, customer comprehension/retention, toàn-shop P&L hoặc causalvalidation. Backend/seed/temperature/tokens/cost/latency vẫnunknown theo generationrecord. Không commit/spawn hoặc sửa frozenfiles. Handoff hash mới để reviewer đọc actual; không tự áp raw auditv1 hoặc gatearchitecture thành finalpass.
