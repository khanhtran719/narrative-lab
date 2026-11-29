# Phase 01 — execution plan và acceptance criteria

Ngày 2026-11-29 (Asia/Ho_Chi_Minh). Baseline chính xác: `a0edf29f1c92236b1328b8f0fb0377905d7a29bc`, working tree sạch trước bắt đầu, remote đã cấu hình tới repository người dùng. Phase 00 được người dùng chấp nhận theo master task mới. Không khởi tạo lại, không push/publish mặc định. [Snapshot](phase-01-baseline.json) khóa SHA-256 EXP-001 và rubric cũ.

## Outcome và ranh giới

Deliverable ưu tiên: một flagship tiếng Việt 15–20 phút ước lượng có nghiên cứu ngành, nhân vật, biến chuyển và review/revision thực; playbook chỉ tổng hợp những gì bằng chứng cho phép. Không lấy số tài liệu làm thành công. Chỉ Phase 01; không production agents/skills, runtime/orchestration, frontend/backend hoặc bất kỳ khâu sản xuất phim/âm thanh nào.

## Đánh giá baseline

EXP-001 là cặp 564/588 đơn vị khoảng trắng, cùng 70/100 qua reviewer không mù. Packet đã đặt nhân vật, incident, decision và ending, nên không kiểm năng lực tự tạo hành trình; thiếu corpus Việt Nam ngoài một tác giả, rubric narrative, reviewer calibration và narration measurement. Những giới hạn này là đầu vào nghiên cứu, không được sửa experiment cũ để giấu.

Đã đọc global/project AGENTS, charter/scope/methodology/admission, Phase 00 report, corpus CASE001, patterns, rubric và toàn bộ EXP001 trước thực nghiệm mới. Tái dùng skill expert-orchestration, research_assistant và ai_engineer. Các trách nhiệm screenwriting/editorial do người điều phối và các lượt tác giả/critic có scope riêng đảm nhiệm; không tạo role mới theo từng chức danh.

## Trình tự và phụ thuộc

| Bước | Đầu ra và gate | Mapping findings | Quy tắc tiếp tục |
|---|---|---|---|
| 01.1 Corpus | Strategy/classification/admission, ưu tiên 3–4 case mới có văn bản thật, provenance/rights/limitations, có contrasting case | F04,F05 | Thiếu transcript ghi BLOCKED và alternatives; không bịa hoặc hạ admission để đủ quota |
| 01.2 Reverse engineering | CASE001 bổ sung bốn cấp; case mới macro/chapter/paragraph/language với locator, deletion test | F01,F04,F05,F08 | Chỉ phân tích nguồn đã đọc; diễn giải không là ý đồ hoặc audience effect |
| 01.3 Synthesis | Matrix, overlap/evidence map, catalog/counterexamples/priorities | F05 | Giữ lifecycle trung thực; không Validated từ lặp occurrence |
| 01.4 Evaluation | Bổ sung rubric narrative 100 điểm, 4 mẫu calibration; 2 reviewers độc lập lưu raw, so sánh rồi freeze | F03,F07,F10 | Freeze trước main generation; không dùng experiment output để chỉnh rubric |
| 01.5 EXP002 | 2 briefs × 2 methods × 2 replicates = 8 scripts; input ngành không có plot; 2 reviewers không biết mapping | F01,F02,F06,F07,F08 | 3 nhóm controls: input/budget, fresh context, blind packet; lưu đầy đủ raw/final/config/hash/review |
| 01.6 EXP003 | 1 topic, basic/deep packets, cùng writing method; 1 pair độc lập để thăm dò | F06,F07,F08 | Chỉ khác data richness/context size; không có plot ở R2; không kết luận hiệu quả phổ quát |
| 01.7 Narration | Guide/checklist/annotated examples/revision recommendations, metrics và estimated duration | F01,F08,F09 | Không tạo audio; không gọi measured nếu chưa đọc đo |
| 01.8 Playbook |7 parts từ topic tới editorial, từng lời khuyên có evidence label/limit | F01,F05,F06 | Chờ experiment results; không quy tắc bắt buộc hoặc production framework |
| 01.9 Flagship | Topic mới sau playbook; research/world/character/ledger/architecture/draft/critique/audit/revision/final/dual evaluation | F01,F06,F08 | Chưa dùng topic này để phát triển experiment; nhiều revision không biến thành controlled benchmark |
| Handover | 24 mục báo cáo, 8 câu hỏi bắt buộc, receipt, history, acceptance + gaps | F01–F10 | Không đóng finding chỉ vì file tồn tại; user review sau bàn giao, rồi dừng |

Các phần độc lập (corpus discovery, domain research, draft rubric) có thể chạy song song. Việc viết và chấm experiment chờ hoàn tất nguồn và freeze; flagship chờ synthesis/experiments/playbook. Mỗi nhóm được review/check evidence/scope/integrity trước commit. Không cần quota 11 commits; chỉ commit khi nội dung nhất quán.

## Thiết kế thực thi dự kiến, khóa trước generation

EXP002 DEV = giặt sấy, TRANSFER = thợ sửa xe máy trở thành chủ tiệm. Brief TRANSFER chưa được dùng để xây outline/phương pháp, nhưng source packet vẫn chuẩn bị trước khi viết; không gọi đây là formal held-out dataset. Mỗi điều kiện được tự chọn nhân vật, POV, incident, quyết định và ending; factual boundaries và nguồn được giữ giống nhau. A được brainstorm/outline/check; B dùng world/character/state/decision/consequence rồi architecture. Không cấp B thêm research.

EXP003 dùng chủ đề giặt sấy và cùng method B cho R1/R2; không reuse output EXP002. R2 bổ sung quy trình, quan hệ, hidden cost và negative cases, nhưng không định sẵn plot. Khác biệt về context size là treatment; telemetry chưa biết thì không được tự điền. Một cặp ablation chưa phân biệt được ảnh hưởng của treatment với generation noise.

Scripts EXP002/003: 2100–2250 đơn vị whitespace trong phần thân (dải hẹp để tăng tính tương đương trong từng cặp); tốc độ 200–240 đơn vị/phút là giả định biên tập, tương ứng 8.75–11.25 phút, không phải số đo thực tế. Development note tối đa 650 đơn vị cho cả hai methods; mỗi bản có 1 initial draft và tối đa 1 self-revision theo cùng checklist trước review, lưu cả hai bản; không chọn best-of. Flagship 3600–4000 đơn vị, tương ứng 15–20 phút theo cùng estimator. Ghi deviation thay vì sửa ngân sách sau khi xem điểm.

Hai reviewer fresh-context nhận IDs ngẫu nhiên và script đã làm sạch, không có condition/method headers hoặc notes. Ở vòng 1, họ chỉ chấm narrative trên script và rubric; khóa scores trước vòng 2 về integrity với common research packet. Không mở mapping cho đến khi cả hai reviewer khóa điểm. Coordinator biết mapping nên quy trình không double-blind; shared filesystem giới hạn khả năng cách ly bằng prompt, không phải OS sandbox. Reviewer có thể đoán condition; cần ghi nhận việc này.

## Acceptance criteria

1. Baseline protected bytes không đổi; không rewrite history hoặc loại lộ đường dẫn cá nhân bằng sửa frozen provenance.
2. Có corpus thật và đủ nguồn để truy findings về locator; nếu chưa đủ 3 case mới, corpus target phải được đánh FAIL/BLOCKED, không được coi cả phase là đạt.
3. Rubric hai trục có đủ anchors/evidence/examples/limitations; lưu raw calibration của 2 người chấm, chênh lệch và freeze kèm ngày/hash; không claim psychometric validation.
4. EXP002/003 có output thực, không chỉ protocol; input không có plot; lưu model/config known/unknown, exact prompts, notes/raw/final/hash, blind mapping, 2 reviews, integrity audit và negative/inconclusive findings.
5. Guide tiếng Việt có đoạn cụ thể, số liệu metrics và giới hạn estimator; không cấm từ máy móc, không tạo drama để tăng điểm.
6. Playbook có đúng 7 parts; từng hướng dẫn có nhãn/bằng chứng hoặc assumption và được áp dụng trong flagship.
7. Flagship đọc liền mạch và đủ length; có dossier/critique/audit/revision log/final evaluation; không còn confirmed CF mở; thể hiện cả điểm mạnh lẫn điểm yếu còn lại; không coi score là publication approval.
8. Final report có 24 mục và 8 mandatory answers, findings dispositions dựa trên bằng chứng, verification receipt và commit history. Chỉ đánh dấu hoàn thành khi acceptance được kiểm chứng; công khai phần blocked/not run.

## Dừng và blockers

Khó lấy transcript Việt Nam không cản calibration, nghiên cứu ngành hoặc experiment, nhưng có thể giữ F04/F05 và corpus gate chưa đạt. Thiếu model snapshot/tokens/cost không cản artifact audit; giữ unknown và không claim equal compute. Không thể đo audience hoặc nghe/đọc thật thì chỉ textual narration review. Không mở Phase02 để giải các gap này trong lượt hiện tại.
