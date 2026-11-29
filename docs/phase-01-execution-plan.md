# Phase 01 — execution plan và acceptance criteria

Ngày 2026-11-29 (Asia/Ho_Chi_Minh). Baseline chính xác: `a0edf29f1c92236b1328b8f0fb0377905d7a29bc`, working tree sạch trước bắt đầu, remote đã cấu hình tới repository người dùng. Phase 00 được người dùng chấp nhận theo master task mới. Không khởi tạo lại, không push/publish mặc định. [Snapshot](phase-01-baseline.json) khóa SHA-256 EXP-001 và rubric cũ.

## Outcome và ranh giới

Deliverable ưu tiên: một flagship tiếng Việt 15–20 phút ước lượng có nghiên cứu ngành, nhân vật, biến chuyển và review/revision thực; playbook chỉ tổng hợp những gì bằng chứng cho phép. Không lấy số tài liệu làm thành công. Chỉ Phase 01; không production agents/skills, runtime/orchestration, frontend/backend hoặc bất kỳ khâu sản xuất phim/âm thanh nào.

## Đánh giá baseline

EXP-001 là cặp 564/588 đơn vị whitespace, cùng70/100 qua reviewer không mù. Packet đã đặt nhân vật, incident, decision và ending, nên không kiểm năng lực tự tạo hành trình; thiếu corpus Việt Nam ngoài một tác giả, rubric narrative, reviewer calibration và narration measurement. Những giới hạn này là đầu vào nghiên cứu, không được sửa experiment cũ để giấu.

Đã đọc global/project AGENTS, charter/scope/methodology/admission, Phase00 report, corpus CASE001, patterns, rubric và toàn bộ EXP001 trước thực nghiệm mới. Tái dùng skill expert-orchestration, research_assistant và ai_engineer. Các trách nhiệm screenwriting/editorial do người điều phối và các lượt tác giả/critic có scope riêng đảm nhiệm; không tạo role mới theo từng chức danh.

## Trình tự và phụ thuộc

| Bước | Đầu ra và gate | Mapping findings | Quy tắc tiếp tục |
|---|---|---|---|
| 01.1 Corpus | Strategy/classification/admission, ưu tiên3–4case mới có văn bản thật, provenance/rights/limitations, có contrasting case | F04,F05 | Thiếu transcript ghi BLOCKED và alternatives; không bịa hoặc hạ admission để đủ quota |
| 01.2 Reverse engineering | CASE001 bổ sung bốn cấp; case mới macro/chapter/paragraph/language với locator, deletion test | F01,F04,F05,F08 | Chỉ phân tích nguồn đã đọc; diễn giải không là ý đồ hoặc audience effect |
| 01.3 Synthesis | Matrix, overlap/evidence map, catalog/counterexamples/priorities | F05 | Giữ lifecycle trung thực; không Validated từ lặp occurrence |
| 01.4 Evaluation | Rubric narrative100 bổ sung,4mẫu calibration,2reviewers độc lập lưu raw, compare rồi freeze | F03,F07,F10 | Freeze trước main generation; không dùng experiment output để chỉnh rubric |
| 01.5 EXP002 |2briefs ×2methods ×2replicates=8scripts; input ngành không plot;2reviewers che mapping | F01,F02,F06,F07,F08 |3nhóm controls: input/budget, fresh context, blind packet; raw/final/config/hash/review đầy đủ |
| 01.6 EXP003 |1topic, basic/deep packets, cùng writing method;1pair độc lập để thăm dò | F06,F07,F08 | Chỉ data richness/context size khác; không plot ở R2; không kết luận hiệu quả phổ quát |
| 01.7 Narration | Guide/checklist/annotated examples/revision recommendations, metrics và estimated duration | F01,F08,F09 | Không tạo audio; không gọi measured nếu chưa đọc đo |
| 01.8 Playbook |7parts từ topic tới editorial, từng lời khuyên có evidence label/limit | F01,F05,F06 | Chờ experiment results; không quy tắc bắt buộc hoặc production framework |
| 01.9 Flagship |Topic mới sau playbook, research/world/character/ledger/architecture/draft/critique/audit/revision/final/dual evaluation | F01,F06,F08 |Chưa dùng topic này phát triển experiment; nhiềurevision không thành controlled benchmark |
| Handover |24mục báo cáo,8câu hỏi bắt buộc,receipt,history,acceptance+gaps | F01–F10 | Không đóng finding bằng file tồn tại; user review sau bàn giao, dừng |

Các phần độc lập (corpus discovery, domain research, draft rubric) có thể song song. Viết và chấm experiment chờ nguồn và freeze; flagship chờ synthesis/experiments/playbook. Mỗi nhóm được review/check evidence/scope/integrity trước commit. Không cần quota11commits; chỉ commit có nội dung nhất quán.

## Thiết kế thực thi dự kiến, khóa trước generation

EXP002 DEV=giặt sấy, TRANSFER=thợ sửa xe máy trở thành chủ tiệm. Brief TRANSFER chưa dùng xây outline/phương pháp, nhưng source packet vẫn được chuẩn bị trước viết; không gọi là formal held-out dataset. Mỗi điều kiện có quyền tự chọn nhân vật, POV, incident, quyết định, ending; cùng factual boundaries và nguồn. A mạnh được brainstorm/outline/check; B dùng world/character/state/decision/consequence rồi architecture. Không cấp B thêm research.

EXP003 dùng giặt sấy, cùng method B cho R1/R2, không reuse output EXP002. R2 thêm quy trình/quan hệ/hiddencost/negativecases, không định sẵn plot. Khác context size là treatment, telemetry unknown không được điền giả. Một cặp ablation chưa phân biệt được treatment với generation noise.

Scripts EXP002/003:2100–2250đơn vị whitespace body (dải hẹp giúp tương đương trong cặp); tốc độ200–240đơn vị/phút là giả định biên tập, cho8.75–11.25phút, không measured. Development note tối đa650đơn vị cho cả hai methods; initialdraft1 +tối đa1self-revision theo cùng checklist trước review, bảo toàn cả hai; không best-of. Flagship3600–4000đơn vị tương ứng15–20phút theo cùng estimator. Sẽ ghi deviation thay vì sửa ngân sách sau nhìn điểm.

Hai reviewer fresh-context nhận IDs ngẫu nhiên và script sạch, không condition/method headers hay notes. Vòng1 narrative chỉ script +rubric; khóa scores trước vòng2 integrity có common research packet; không đọc mapping tới khi cả hai khóa. Coordinator biết mapping nên không double-blind; shared filesystem có giới hạn prompt-enforced isolation, không OS sandbox. Đoán condition có thể xảy ra, phải ghi nhận.

## Acceptance criteria

1. Baseline protected bytes không đổi; không rewrite history hoặc loại lộ đường dẫn cá nhân bằng sửa frozen provenance.
2. Corpus thật, đủ nguồn để findings truy locator; nếu chưa đủ3case mới phải FAIL/BLOCKED corpus target, không gọi toànphase đạt.
3. Rubric hai trục, đủanchors/evidence/examples/limitations; calibration raw của2người chấm, chênh lệch và freeze có ngày/hash; không claim psychometric validation.
4. EXP002/003 có output thực chứ không chỉ protocol; input khôngplot; model/config known/unknown, exact prompts, notes/raw/final/hash, blind mapping và2reviews, integrity audit, negative/inconclusive findings được lưu.
5. Guide tiếng Việt có đoạn cụ thể, số liệu metrics và giới hạn estimator; không cấm từ máy móc, không tạo drama để tăng điểm.
6. Playbook đúng7parts, từng hướng dẫn có nhãn/bằng chứng hoặc assumption, áp dụng thật trong flagship.
7. Flagship sạch đọc liền, đủlength, có dossier/critique/audit/revisionlog/finalevaluation; không confirmed CF mở; minh họa cả điểm mạnh và yếu còn lại; không coi score là publication approval.
8. Finalreport24mục+8mandatoryanswers,findings dispositions theo bằng chứng,verificationreceipt vàcommithistory. Chỉ đánh hoàn thành acceptance được kiểm thực; phần blocked/notrun công khai.

## Dừng và blockers

Khó lấy transcript Việt Nam không cản calibration, nghiên cứu ngành hoặc experiment, nhưng có thể giữ F04/F05 và corpus gate chưa đạt. Thiếu model snapshot/tokens/cost không cản artifact audit; giữ unknown và không claim equal compute. Không thể đo audience hoặc nghe/đọc thật thì chỉ textual narration review. Không mở Phase02 để giải các gap này trong lượt hiện tại.
