# 27 — Khung đánh giá ứng viên cho review thị trường

**Trạng thái:** đề xuất kiến trúc ghi nhận/đánh giá cho review kế tiếp, chưa phải rubric đã kiểm định và chưa áp dụng để chấm lại script. C1 vẫn nguyên trạng EXPERIMENTAL; không đổi tiêu chí, neo, trọng số hoặc điểm hiện có.

## Nguyên tắc

Một con số tổng duy nhất hiện trộn lẫn những câu hỏi khác nhau: thị trường có nhu cầu không, premise phù hợp brief không, văn bản triển khai ra sao, packaging có thể tạo click không, và người xem thực sự làm gì. Khung ứng viên giữ các lớp này riêng, ghi rõ input và oracle, và không điền số khi input thiếu. Kết quả thích hợp là một hồ sơ evidence + vector + trạng thái kiểm tra, không phải thứ hạng “video tốt nhất”.

### Lớp A — context và evidence bên ngoài văn bản

Ghi bốn mục topic demand, trend, evergreen và relevance trong context card. Mỗi mục phải kèm đối tượng/thị trường/ngôn ngữ, ngày, kỳ, định nghĩa, mẫu số, nguồn và giới hạn. Có thể dùng `UNKNOWN`, `NOT_RUN` hoặc `NOT_ESTIMABLE`. Views của một video không thay thế demand; Google Trends index không phải search volume; evergreen không đồng nghĩa tăng trưởng hiện thời. Một đề tài chậm hoặc lặng vẫn có thể phù hợp nếu brief và nhu cầu bền được hỗ trợ.

### Lớp B — promise / packaging

Premise text, opening text, title thật, thumbnail thật và alignment được lưu như artifact riêng. Concept/title test kiểm lựa chọn/kỳ vọng; CTR sau xuất bản cần impressions, traffic source, thời gian và context. Chỉ có script thì không chấm click potential hoặc CTR. “Lời hứa transcript” và “lời hứa title” là hai field riêng, có locator riêng.

### Lớp C — đánh giá văn bản

Giữ nguyên vector C1 gồm Q, C, O, E, P, I theo preregistration, mỗi chiều có mức gốc, locator, evidence, counterevidence, reader và confidence định tính. Không tạo tổng khi coverage khác nhau. Nếu mô tả bằng trung bình equal-weight, chỉ áp dụng trên đúng tập chiều chung và ghi rõ đó là exploratory view, không phải official score. E-NE được để NE khi không áp dụng. C1-I không thể tùy ý gộp accuracy, ethics, fairness và identity; ghi các claim/representation concern cụ thể làm finding calibration.

Các field narrative, emotional opportunity, listening proxy, attention hypothesis, originality và feasibility không được cộng thêm vào C1 hoặc Narrative Quality chỉ vì tên tương tự. Dùng bảng mapping dưới đây để tránh tính hai lần. N-rubric /100, Script Integrity + CF status, YouTube v1 /80 actual coverage và C1 vector báo cáo riêng.

### Lớp D — outcome thực

Listening/comprehension cần protocol người nghe hoặc audio review; click cần concept test hoặc analytics; retention cần Studio retention curves và exposure; audience response cần dữ liệu có phương pháp. Không suy các outcome này từ script, view tổng hoặc comment anecdotal. Nếu thiếu, giữ `NOT_RUN` / `NOT_ESTIMABLE`.

## Phiếu ghi nhận ứng viên

Mỗi hàng được lưu như: `dimension_id`, `status`, `input_artifact`, `scope/market/time`, `locator`, `observation`, `interpretation`, `counterevidence`, `oracle`, `reader`, `confidence`, `known_limitations`. Trạng thái được dùng: `OBSERVED` (có input/locator), `INTERPRETATION` (phán đoán văn bản), `HYPOTHESIS` (cần thử), `VERIFIED` (chỉ khi oracle cụ thể đã kiểm), `UNKNOWN`, `NOT_RUN`, `NOT_ESTIMABLE`, `NE` (không áp dụng theo rubric). Các nhãn này không thay chuẩn provenance của repository.

| ID | Chiều | Input và oracle tối thiểu | Overlap / status note |
|---|---|---|---|
| M01 | Topic demand | Cohort/Studio/search behavior/survey phù hợp population, kỳ, denominator | Context-only. Không suy từ views aggregate. |
| M02 | Trend | Time series cùng term/geo/language/kỳ và phương pháp | Context-only; không đồng nghĩa demand hoặc fit. |
| M03 | Evergreen | Repeat/cohort evidence qua nhiều kỳ hoặc nguồn lịch sử | Context-only; không phạt quiet/slow scripts. |
| M04 | Relevance | Brief/audience job và evidence phù hợp; xác định population | Context-to-brief judgement, ghi riêng premise. |
| M05 | Premise | Brief, câu hỏi trung tâm, phạm vi và payoff được hứa | Giao Q/P; một câu hỏi không được điểm lặp. |
| M06 | Click potential | Title-thumbnail pair artifact + concept test; outcome cần impressions/CTR/traffic | Outside text; không biến “potential” thành CTR. |
| M07 | Opening | Script locator, lời hứa/bridge; listener test nếu claim khả năng theo dõi | Giao Q/O/C; retention ngoài văn bản. |
| M08 | Narrative | Trạng thái, quan hệ lựa chọn–hệ quả, locator và counterexample | Giao C/O/P và N01–N06; cấu trúc tùy genre. |
| M09 | Economics | Transcript/ledger/source, đơn vị-kỳ-mẫu số, phép tính hoặc oracle | E mô tả được cơ chế kể; accuracy tách kiểm chứng. |
| M10 | Emotional opportunity | Hành động/quan hệ/stakes trong text; phản hồi thực cần audience method | Giao C1-I, Narrative N07; không chẩn đoán cảm xúc người xem. |
| M11 | Listening | Script plus read-aloud/audio/listener comprehension protocol | Transcript chỉ proxy; giao O và Narrative N08. |
| M12 | Attention | Script cue hypothesis; actual retention curve, cohort and traffic source | Không thêm điểm “nhịp nhanh”; outcome riêng. |
| M13 | Payoff | Promise locator đối chiếu state/end locator | Giao Q/P và Narrative N09/N10; không bắt kết thành công hoặc ồn ào. |
| M14 | Identity / integrity | Source scope, portrayal, claims, corrections and affected context | Tách integrity veto khỏi C1 quality; không chấm đạo đức con người bằng proxy. |
| M15 | Originality | Dated comparison corpus, search method, comparable genre/premise | Outside script alone; originality không bằng quality. |
| M16 | Feasibility | Runtime assumption, access, rights, participants, resources, schedule | Một phần ước tính từ script; production feasibility cần ngoài text. |

## Quy tắc đọc để giảm sai lệch

1. Chốt case, phiên bản, brief, phạm vi transcript/audio và metadata snapshot trước chấm; không để performance feedback sửa điểm text hồi cứu.
2. Reader giữ nguyên vector gốc, locator và counterevidence. Nếu bất đồng, giữ từng rating, ghi adjudication riêng; không giả agreement từ một scorer hay điểm trung bình.
3. Gate factual/identity/integrity được xét riêng theo rubric hiện hành. Critical failure không bị bù bằng narrative hoặc market score.
4. E chỉ hỏi văn bản có thể hiện cơ chế kinh tế đến mức nào; claims SOURCE chưa thành VERIFIED. Nguồn ngoài/ledger có thể kiểm tính đúng nhưng không hồi tố sửa nhận xét về cách trình bày.
5. Không áp dụng tốc độ, biến cố, cliffhanger hoặc escalation như chuẩn phổ quát. Đo chức năng của đoạn và payoff theo brief. Nhịp yên/quiet/evergreen không tự là nhược điểm; chỉ ghi ma sát cụ thể như lặp, mất định hướng hay không tiến triển với locator.
6. Nếu thiếu coverage, báo vector hoặc NE. Chỉ equal-weight trên tập dimension có coverage giống nhau; ghi công thức, n và exclusions. Không tối ưu weights trên sample này.
7. Cấm diễn giải từ điểm sang views/CTR/retention cho đến khi có validation thiết kế phù hợp. Hiện mọi association chỉ exploratory descriptive; không dùng p-value với n=12 convenience sample.

## Những bước cần trước khi gọi framework là đo lường

- Tạo rater guide và calibration set độc lập theo genre, với hai hoặc nhiều reader fresh/case; đo bất đồng/độ ổn định và báo từng chiều, không che bằng tổng.
- Tiền đăng ký cohort, split theo channel và topic trước khi nhìn outcomes; đủ sample và metadata snapshot đồng thời. Chỉ phát triển rubric trong development, khóa phiên bản rồi đánh giá trên holdout thực.
- Tách criterion: concept/title choice, listener comprehension/attention, và platform analytics trả lời các câu hỏi khác nhau. Với analytics, lấy impressions, traffic source, retention window, upload age, duration, channel/topic history và thay đổi packaging.
- Lặp calibration I/E trên cụ thể case để xác định ranh giới representation vs truth-check, identity vs ethics, mechanism vs factual validity; giữ C1 hiện hành trong khi nghiên cứu, không hồi tố sửa raw points.

**Decision status:** khung này chỉ chuẩn hóa kiến nghị cho research/review tương lai. Không phải admission production, không tạo agent/skill, không viết lại C1 hoặc các v1 scores, không kết luận bất kỳ kịch bản mới nào.
