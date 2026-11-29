# Phase 01.1 — correction scope và execution plan

Được ủy quyền bởi master task “Narrative Quality & Genre Correction”. Đây là extension mới sau Phase01, không tự mở Phase02. Quy định dừng Phase01 trong AGENTS là lịch sử; giữ nguyên file đó và toàn bộ286files baseline tại b8271c0. [Baseline manifest](phase-01.1-baseline.json) ghi hash từng file trước thay đổi. Mọi deliverable thuộc correction là artifact/version mới; không sửa dữ liệu cũ để so sánh có lợi.

## Đích và thứ tự phụ thuộc

1. Đọc actual10finals EXP002/003 cùng finalFLAGSHIP001, hồ sơ cũ và CASE001. Hoàn thành diversity audit/matrix với cấu trúc sâu, voice, knowledge progression và phản chứng. G1: đủ11actual scripts, locator/hash, không lấy điểm cao làm genre fit.
2. Từ audit, soạn candidate story engines, supplement Genre Fidelity/Knowledge Value, template knowledge progression và genre-aware development v0.1. G2: nhiều engine thật khác nhau, mỗi hướng dẫn có trạng thái bằng chứng, không template plot cứng. Protocol comparative được lưu trước draft/review.
3. Bổ sung research ngành sửa điện thoại có mục tiêu, reuse dossier001. Ưu tiên ecosystem/economics/supplier/rework/capacity/market choice; số mô phỏng tách khỏi nguồn. Corpus search tối đa hai case, bounded queries; không bắt đủ hai. G3: claim-source-scope traceable; không gọi giá chain/retail là giá đại diện tiệm độc lập.
4. Matched excerpt P2/P3 cùng tình huống/events/knowledge và length; IDs trung tính, chấm immersion/clarity/naturalness/POV constraints. Đại từ làm perspective dễ thấy, không hứa blind perspective. Đây là thăm dò biên tập, chưa audience study.
5. FLAGSHIP002: ba concept khác CNQ/engine/time span/knowledge/ending, comparison và selection trước architecture. Economic & Occupational chính, Immersive Life Simulation phụ, second-person bắt buộc cho thử này. Story scope đủ15–20phút; outline có deletion test và knowledge map, kiểm genre trước draft.
6. Draft → independent critique và fact/consistency audit → targeted revision → final sạch → độc lập final/comparative evaluation. Giữ mọi revision/hash, không dùng score làm mục tiêu. G4/G5: knowledge làm đổi events/decisions, đủ progression và không còn confirmedCF/materialHOLD mở trong scope kiểm.
7. Hai comparative reviewers khác author, context riêng, không nhận method/history/điểm cũ. ReviewA theo brief riêng rồi common Economic target; ReviewB12preferences có locator, cho tie/insufficient; ReviewC textual narration. Khóa raw trước reveal, giữ disagreement. G6: so sánh sản phẩm, không causal experiment.
8. Playbookv0.2 sau quan sát; report20mục/10câu hỏi, findings dispositions, receipt, protected hashes, links/YAML/JSON/money/time/duration/Git. G7: phần human/field/measurement thiếu giữOPEN/PARTIAL. Dừng correction để người dùng review.

## Controls và kiến trúc tối thiểu

Markdown/YAML/JSON/Git được tái sử dụng; chỉ có hồ sơ nghiên cứu/kịch bản/phép tính cục bộ, không runtime, frontend/backend, production roles/skills hoặc media. Existing specialist roles được giao remit giới hạn, không giả thành human experts. Ownership từng agent riêng; coordinator kiểm các kết luận vật chất và giữ một bản bàn giao nhất quán.

Thời lượng là estimated theo giả định200–240 whitespaceunits/phút. Mục tiêu phần kể3600–3900units, toànfile≤4000 khi khả thi; count riêng title/disclaimer/body, không padding nếu thiếu scope. Không human read-aloud/listening data trừ khi có người thực đọc; không tạo audio. Model/backend/seed/temperature/tokens/cost/latency chỉ ghi khi runtime có, còn lạiunknown; wall time không thay telemetry.

Supplement mới không sửa hai rubricfrozen, không tính lại điểm cũ hoặc cộng ba hệ đánh giá. GF/KV dùng profile theo brief, source confidence và blockers riêng. FLAGSHIP001 được đọc/chấm bổ sung trong artifact mới, không thay87,5/90 hoặc review lịch sử.

## Giới hạn và dừng optional work

F08 và reliabilityF10 cần human/listener hoặc tập/rater lớn hơn, không đóng từ textual review. Field researchF06/F18 không thể được giả bằng desk sources. Optional transfer test dự kiến **NOT RUN** để tập trung actual flagship/correction và không mở thêm generation khi chưa cần cho scope tối thiểu; báo lại disposition cuối. Không gửi liên hệ/phỏng vấn, push hoặc publish. Không thay baseline ngay cả khi phát hiện lỗi trình bày cũ; ghi errata trong artifact mới.

## Git groups và handoff

Commit theo scope/findings; diversity; engines/evaluation; research; concepts/architecture; draft/critique; targeted final; comparative; playbook; verification/handover. Có thể hợp nhất nhóm nhỏ liên quan, không tạo commit rỗng. Mỗi gate kiểm evidence trước bước phụ thuộc; quality judgment khác publication/user acceptance.
