# Narrative diversity audit — Phase 01.1

Audit ID: **P011-DIVERSITY**. Ngày 2026-11-29. Baseline bảo toàn: `b8271c045a93a9a0bd0afe5fe53684305264cbb1`. Đây là phân tích mô tả hồi cứu, biết mapping; không chấm lại rubric, sửa scripts hoặc thay kết luận review cũ. Người audit đọc actual finals trước prompt/packet; không tự gọi đây là blind review hoặc thử nghiệm nhân quả.

## Phạm vi và phép kiểm

**VERIFIED — inventory:** đã đọc trọn 10 `final-script.md` theo [canonical mapping](../../experiments/phase-01-assignment-mapping.json) và [FLAGSHIP-001 final](../../projects/FLAGSHIP-001/final-script.md), tổng **25.283 whitespace units, 482 đoạn**. Lượt hiển thị gộp đầu bị cắt; các phần thiếu được đọc lại theo từng file trước mã hóa. [Ma trận](narrative-diversity-matrix.yaml) lưu đường dẫn tương đối, full SHA-256, bytes, counts và 18 trường narrative cho mỗi bản. Hash xác định bản đã đọc, không chứng minh câu chuyện đúng ngoài đời.

Locator `P` = block ngăn bởi dòng trống, tính cả title/disclaimer và thoại đứng riêng: `re.split(r"\n\s*\n", text.strip())`. Vì vậy FLAGSHIP bắt đầu chuyện ở P3; các experiment ở P2. Tổng units dùng `len(text.split())` toàn file. Mỗi CNQ, genre, engine và progression dưới đây là **INTERPRETATION** của văn bản; người trong truyện và số kinh doanh đều được script khai báo **SIMULATION**. Không có audience/retention measure hoặc dữ liệu thị trường mới.

| Run / ID canonical | P | Units | Khác biệt cần giữ khi so cấu trúc |
|---|---:|---:|---|
| E2-DEV-A-01 / S-93CC | 37 | 2.160 | Sáu túi: trả năm đúng giờ, một trễ; giá mới chưa được đồng ý (P25–34) |
| E2-DEV-B-01 / S-F689 | 34 | 2.148 | Giảm ba đơn thành hai trước ngày làm; tiền công con chưa chốt (P18–21,P32–33) |
| E2-DEV-A-02 / S-0AA8 | 31 | 2.109 | Tám đề nghị thành ba thử; đóng cửa đã báo để tiễn em (P18–19,P28–30) |
| E2-DEV-B-02 / S-9F8D | 37 | 2.134 | Một áo cần trưa: khách chọn dừng; chủ hoàn toàn bộ đơn (P21–26) |
| E2-TRANSFER-A-01 / S-1ED8 | 28 | 2.127 | Không mua lô phụ tùng, chưa thuê mới; tiếp tục trông có điều kiện (P10–11,P20–28) |
| E2-TRANSFER-B-01 / S-6622 | 53 | 2.163 | Không sang tiệm, có nguy cơ mất cả chỗ làm của mình và Duy (P49–51) |
| E2-TRANSFER-A-02 / S-EE28 | 45 | 2.130 | Hoàn tiền bảo dưỡng, đổi quyền ghi sổ; thử điều hành tiếp (P21–29,P41–44) |
| E2-TRANSFER-B-02 / S-C2CD | 26 | 2.167 | Xin thử dài hơn bị chủ từ chối; trả chìa khóa (P24–26) |
| E3-R1-01 / S-ABF3 | 41 | 2.155 | Khách lấy toàn bộ sáu túi đi; cuộc gặp trường mở ra ý định nghỉ học (P24–28,P39–41) |
| E3-R2-01 / S-3A66 | 67 | 2.163 | Không mất đồ/nhầm đồ: thiếu cách định danh chung và 40 phút mẹ phụ (P32–44) |
| FLAGSHIP-001 | 83 | 3.827 | Ca không sửa xong, hoàn cọc; Thu từ chối làm chủ; ca mới chỉ hẹn cập nhật (P46–53,P60–83) |

Dùng **S-9F8D**, không suy ba ID khác từ dạng xuống dòng/tách chữ. Ma trận lấy mapping canonical, không sửa cách hiển thị trong artifact lịch sử.

## Hội tụ nằm ở cấu trúc sâu

**INTERPRETATION — D01:** các bối cảnh khác nghề nhưng đều quanh người vận hành dịch vụ nhỏ; focalization ngôi ba gần một người; thời gian/công của người khác hạn chế quyết định; kết thực dụng còn mở. Mã hóa toàn bộ từng bản trong ma trận cho **11/11** ở mỗi code này. Đây là count theo định nghĩa công khai, không phải 11 lần chứng minh một công thức, tỷ lệ phổ biến ngoài corpus hay phán quyết chất lượng. Quan hệ thân nhân khác nhau không tự tạo khác biệt engine.

Ở bốn DEV của EXP-002, chuỗi gần nhau là: người phụ sắp có lịch riêng → chủ vẫn tính phần công ấy trong cam kết dịch vụ → việc tay/người nhận khiến lịch máy không đủ → chủ phải hỏi lại khách và người phụ → cơ hội doanh thu hoặc sự chắc chắn giảm → kết bằng hành vi nhỏ nhận trách nhiệm. Dẫn chứng tương ứng: A01 P8–25/P33–37; B01 P4–19/P32–34; A02 P2–20/P28–31; B02 P3–21/P30–37. Khác mức độ tổn thất, thời điểm nhận ra và loại quan hệ; không phải bốn plot byte-identical.

**INTERPRETATION — D02:** bốn TRANSFER còn hội tụ hẹp hơn: thợ lâu năm nhận chìa khóa tạm; muốn tự xếp giờ; ca xe khó tái hiện làm lộ khoảng cách giữa bảo dưỡng/kiểm và giải vấn đề; hẹn giao/diễn đạt chắc dẫn tới khách chờ hoặc quay lại; nhân viên có giờ về; khách cuối cùng chuyển nơi; kế hoạch sở hữu phải xét lại. Evidence: A01 P2–19/P21–28; B01 P2–28/P41–51; A02 P2–31/P40–45; B02 P2–22/P24–26. Code “ca trung tâm chưa được chẩn đoán dứt” có **4/4** trong nhóm này. Count không nói mọi ca sửa xe thực đều như vậy.

Khác biệt ending đáng kể: hai bản A tiếp tục điều hành ở tiệm cũ với quyền/lịch được thương lượng; hai bản B không nhận sang, có rủi ro việc làm. Đây là phân nhóm đúng **trong bốn bản hiện có**, không chứng minh method B sinh ending tốt hơn hoặc có xu hướng từ bỏ. A01 có subplot tiền đang giữ để trả lương/nợ; ba bản kia nhìn vốn mở/sang tiệm. B01 thêm quan hệ cha–con; A02 có em góp vốn đòi quyền nghỉ. Đổi nam/nữ hoặc đổi nghề mà giữ toàn chuỗi trên không khắc phục sự hội tụ.

## Phản chứng và những khác biệt thực

**INTERPRETATION — D03:** E3-R1 không chỉ là bản em/con rời tiệm. Con muốn nghỉ học vì thấy mẹ cần người và bà nên được nghỉ (P34,P41); kết đặt câu hỏi giáo dục chưa trả lời, không thưởng quyết định đúng bằng hòa giải. Hạnh cũng không thể gọi việc đã hứa quá khả năng là hy sinh một đơn để đến trường (P29,P33). Stakes của việc hiểu sai nhu cầu con khác với thiếu người gấp đồ.

E3-R2 là negative case quan trọng cho mô tả “mọi bản đều overload/hỏng máy”. Lịch sản xuất chạy được và đồ sẵn trước giờ (P26,P31); tắc ở mapping người giao–nhận (P32–38), sau đó mới hiện công mẹ 40 phút và ý nghĩa được cần đến (P44–58). Truyện giữ cả một lựa chọn đã đúng: hỏi chủ áo trước khi nhận yêu cầu (P21–23,P60). Nó thay nơi phát sinh tri thức, dù kết vẫn về thử có điều kiện, sổ mới và khoảng trống chờ trả lời (P59–67).

FLAGSHIP-001 tạo hai đường lựa chọn độc lập hơn: Lan cần công cụ tiếp khách nhưng tự chọn máy mượn/dừng sửa (P5–10,P60–65,P73); Thu muốn học sâu nghề, giờ/lương rõ, **không muốn làm chủ** (P46–51). Hạnh không giữ được họ bằng đề nghị sửa tiếp hay cộng tác. Tiền đủ cũng không mua được giờ nguồn hàng sớm hơn (P36). Đoạn cuối thử lại hành vi gọi khi chưa biết, chưa cho chiến thắng kỹ thuật (P80–83). Đây là phát triển thật so với chỉ “chủ biết nói không”, dù vẫn cùng họ engine cam kết–giới hạn–hỏi lại.

## Pattern hữu ích và nguy cơ thành mặc định

**INTERPRETATION — D04:** useful pattern là cho kiến thức thay đổi lựa chọn: capacity chặn sáu đơn trước khi nhận đủ (R1 P18–26); định danh chặn giao hàng đã xong (R2 P32–38); nghĩa vụ hoàn cọc chặn cash tự do nhưng không tự giải deadline (FLAGSHIP P34–36). Nhân vật phụ có quyền từ chối; trả tiền/xin lỗi không xóa mất công của họ. Những yếu tố này giúp nhân quả rõ và tránh cứu nguy miễn phí.

Tuy nhiên cùng một moral discovery được dùng quá nhiều trong corpus: người muốn tự chủ phát hiện mình đã lấy giờ người khác làm nguồn lực, rồi sửa cách hẹn/ghi sổ. Ghế, sổ, phiếu, cơm nguội, giờ về và chỗ trống có nhiều chức năng nhưng cũng thành vocabulary nhận diện. Đây là nhận xét theo các locator motifs trong ma trận, **không phải bảng đếm motif từng lần xuất hiện**. Không gán exact frequency từ cảm giác quen.

Giọng cũng hội tụ: lời dẫn ngôi ba thân mật, câu giải nghĩa động cơ sau hành động nhỏ, đối thoại kiềm chế, khách ít bùng nổ, kết bằng tiếp tục một việc đời thường. Không thể từ đó suy văn bản nghe tự nhiên/giữ chân hơn. R2 nhiều thoại đứng riêng (67 P trên 2.163 units) và B02 TRANSFER đoạn dài hơn (26 P trên 2.167 units); số P cho biết cách chia block, không là nhịp đọc đã đo.

## Giả thuyết cạnh tranh về nguyên nhân

Các đầu vào sau chỉ được đọc sau actual finals. **SOURCE về artifact:** [common prompt](../../experiments/phase-01-authoring-common.md) P4–5 mở quyền nhân vật/ending, đòi người đáng tin, trade-off, kiến thức tham gia hành động; P7 nhấn kiểm tiền/giờ/nguồn lực; P9 giới hạn 2.100–2.250 units. [A](../../experiments/prompts/method-a.md) P2 cho brainstorm, outline và tự kiểm; [B](../../experiments/prompts/method-b.md) P2 thêm mô hình world/alternative/consequence, không bắt ending nào. Không thể nói common prompt đã cấp nguyên plot.

**HYPOTHESIS H-D1 — selection/packet:** laundry core L01–04 tập trung nhận–xử lý–giao và lao động ngoài máy; supplement L07–09 nhắc lời hẹn, người nhà và cash; motorcycle M05–07 nhấn consent, vai điều hành và lỗi khó tái hiện. Những vùng gợi ý này khớp rất gần engines đã chọn. Counterevidence: packet cho 1–3 máy, chu trình nhiều giá trị, quyền không dùng số; cả sáu laundry vẫn chọn **50/70 phút (6/6)**. Packet mở lựa chọn nên không giải thích tất yếu việc cùng chọn giá trị/quan hệ. Các đoạn supplement còn nói rõ không định sẵn bài học biết nói không. Hợp lý coi packet là lực hút có thể có, chưa là nguyên nhân xác nhận.

**HYPOTHESIS H-D2 — prompt chung/budget:** yêu cầu vừa an toàn factual vừa có trade-off trong truyện ngắn có thể ưu tiên ca dịch vụ nhỏ, phát hiện giới hạn và ending không hứa chắc. Counterevidence: prompt không buộc ngôi ba, người thân rời đi, chủ nhận chìa khóa hoặc khách rời; A cũng được thiết kế nhân quả. Chưa có đối chứng bỏ constraint/budget để tách tác động.

**HYPOTHESIS H-D3 — cấu hình/khả năng sinh:** hai manifests ghi cả 10 run `ai_engineer`, configured `gpt-6.1-sol`, effort `high`, context mới; backend snapshot/temperature/seed unknown. Cùng cấu hình có thể cùng ưu tiên kể chuyện về trách nhiệm vận hành. Đây là nguồn metadata, không độc lập xác minh runtime; chưa có nhiều model/author family để so. [Author record FLAGSHIP](../../projects/FLAGSHIP-001/author-record.md), mục Trình tự, ghi đã đọc playbook/findings trước development: sự nối tiếp pattern có thể là inheritance có chủ đích, nên FLAGSHIP không là replication độc lập của experiments.

**HYPOTHESIS H-D4 — selection/revision:** audit final không tách ý tưởng ban đầu khỏi tác động self-revision, critique hay phong cách chung của người giao việc. Chưa mã hóa raw drafts/development notes hoặc transcript task; không kết luận tác giả đọc chéo hay có leakage chỉ vì giống nhau. Cùng thể loại/độ dài cũng giải thích một phần. Không có dữ liệu để xếp hạng bốn giả thuyết trên.

## Khoảng trống so với mục tiêu lab

**INTERPRETATION — D05:** [actual FLAGSHIP brief](../../projects/FLAGSHIP-001/topic-brief.md) P3/P5/P8 cho đời sống công việc, câu hỏi nghề và lựa chọn dừng/chờ; bản cuối có mô hình tiền cấp ca hỗ trợ lựa chọn. Không phạt nó vì thiếu vòng đời làm giàu, documentary hoặc simulation toàn kỳ vốn không bắt buộc. Nhưng đạt brief này chưa chứng minh lab làm được phổ thể loại trong [charter](../../docs/lab-charter.md), hoặc hành trình kinh tế rộng.

Trong 11 bản chưa thấy engine chủ đạo là khám phá bí ẩn có đổi giả thuyết và lời giải; đối đầu chiến lược nhiều người chủ động thích nghi; hợp tác để tạo sản phẩm/khả năng mới; cạnh tranh thị trường có phản hồi; tích lũy/thất bại vốn qua nhiều kỳ; lịch sử/tài liệu có va chạm bằng chứng; hoặc life simulation thay đổi vị thế qua nhiều chặng. Đây là absence trong corpus đã đọc, không khẳng định model không viết được. Có chi tiết nghề, cash và hồi cố, nhưng chúng không tự thành các engine ấy.

Bước kiểm hữu ích là chọn vài engine khác nhau từ nhu cầu thật của brief, research các lực tác động tương ứng, rồi yêu cầu reviewers đọc decisions/state changes thay vì chỉ nghề, gender hoặc motif. Chưa tạo agent/skill, chưa viết FLAGSHIP-002, chưa chuẩn hóa một playbook mới. Audit này cung cấp chẩn đoán và câu hỏi kiểm tiếp, không cấp phép một phase khác.

## Evidence và giới hạn bàn giao

**VERIFIED:** recount/hash đối chiếu actual files; đủ 11 entries/18 trường; locator trong range; mọi đường dẫn local trong hai artifact tồn tại. Kiểm tra bằng đọc nguồn, schema thủ công và script phép đếm; không có runtime code/test giả cho prose. Đây là self-check của người audit, không independent rereview/rerating. Không sửa file baseline. Matrix chứa hashes cả prompt/packet/mapping/manifest đã dùng để lần sau replay cùng revision.

**Not run:** coding câu–câu cho toàn bộ motif, kiểm audience, fieldwork, multiple-coder agreement, kiểm original tool telemetry hoặc causal ablation. Các count cấu trúc là diễn giải đơn người trên purposive corpus nhỏ, không là thang diversity đã được validation. Mẫu chỉ 11 outputs có quan hệ development, và hai topic experiment; không báo p-value, improvement rate hay kết luận tổng quát về phương pháp A/B.
