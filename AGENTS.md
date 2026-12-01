# Narrative Lab — working agreement

Áp dụng cho toàn repository. Đọc [charter](docs/lab-charter.md), [scope](docs/scope-and-boundaries.md) và [methodology](docs/research-methodology.md) trước thay đổi nghiên cứu. Hướng dẫn global và quyền của người dùng vẫn áp dụng.

- Phase 00 đã được người dùng chấp nhận ở baseline `a0edf29f1c92236b1328b8f0fb0377905d7a29bc`. Yêu cầu hiện tại ủy quyền Phase 01; làm theo [execution plan Phase 01](docs/phase-01-execution-plan.md), dừng sau bàn giao Phase 01, không mở Phase 02.
- Giữ nguyên `experiments/EXP-001/` và `benchmarks/script-quality-rubric.md`; không chấm lại hay thay kết quả cũ để có điểm cao hơn. Dùng rubric narrative bổ sung, hai tổng điểm riêng.
- Artifact Phase 01 dùng đường dẫn tương đối. Mapping experiment chỉ coordinator đọc trước khi reviewer khóa kết quả; reviewer không được đọc development notes hoặc condition directories. Không gọi đây là double-blind.
- Phase 01 ưu tiên kịch bản thực, nghiên cứu ngành, đối chiếu nhiều tác giả và review tiếng Việt. Không tạo production agents/skills hoặc orchestration framework.
- Đầu ra: kịch bản và hồ sơ nghiên cứu. Không storyboard, hình ảnh, video, camera, animation, âm thanh, film production, frontend/backend.
- Research trước implementation. Tái sử dụng chuyên gia/skill có sẵn; không tạo agent, skill hoặc framework chỉ từ tên gọi hay một case thành công.
- Tách `SOURCE` (nguồn nói), `INTERPRETATION` (nhận định), `HYPOTHESIS` (giả thuyết), `VERIFIED` (đã kiểm tra với oracle cụ thể), `SIMULATION` (hư cấu/giả định). Nguồn nói X không xác minh X đúng.
- Mọi finding quan trọng có case/source ID và locator (timestamp + CSV Index, trang hoặc đoạn); ghi counterevidence, phạm vi và hạn chế.
- Không bịa nguồn, timestamp, dữ liệu, model/config, lượt chạy hay phản hồi khán giả. Không suy retention từ văn bản.
- Không tái phân phối transcript khi quyền chưa rõ. Raw người dùng cung cấp chỉ đọc cục bộ; `.gitignore` không thay thế kiểm tra quyền trước commit/publish.
- Với số liệu, ghi đơn vị, kỳ, mẫu số, giả định, công thức; phân biệt dòng tiền, lợi nhuận và vốn ban đầu.
- Áp dụng [rubric](benchmarks/script-quality-rubric.md); critical failure chặn chấp nhận dù tổng điểm cao.
- Giữ phạm vi sửa của từng người/agent riêng; không ghi đè công việc khác. Không tạo thêm chuỗi quản lý. Review độc lập phải thật sự khác người sinh output.
- Mỗi sub-phase kiểm tra gate theo execution plan của phase hiện hành; [plan Phase 00](docs/execution-plan.md) là lịch sử. Commit nhỏ và có chủ đề; không stage raw nguồn hoặc secrets. Không push/publish mặc định.
- Không có code runtime trong Phase 00. Tài liệu kiểm tra bằng đọc chéo, link/schema, phép tính và replay thủ công; không tạo test giả cho prose.

## Current authorization — Phase 03.1

The user has authorized Foundation & Orchestration Engineering on baseline `75394888fd172c10b2e97e7cd0137df7fd62fa4f`. Earlier phase stop rules above are historical, not a revocation of this authorization. For current intake/routing/state work, begin at [studio/README.md](studio/README.md) and load only task-relevant context. Preserve all baseline artifacts except this scoped entrypoint append. No full S1–S4, production agents/skills, new flagship or global configuration changes. Stop after Phase 03.1 handover; Phase 03.2 Editorial & Integrity Engineering requires the user’s next decision.


## Current authorization — Phase 03.2

The user subsequently authorized “Hoàn thành phase 03.2 luôn đi”. Phase 03.2 implements **S3 Editorial & S4 Integrity Engineering** on `026da1b1d7df1d8535fa00192732b2760ad024fb`; the 03.1 stop above is historical. Use the two experimental repository-local skills linked from [studio](studio/README.md). No production admission, global install/config changes, S1/S2 implementation, new flagship or automatic Phase 03.3. Preserve baseline artifacts; this scoped entrypoint append and studio navigation updates are the only historical document exceptions. Stop after 03.2 verification and handover.

## Current authorization — complete Phase 03

The user authorized completing all remaining Phase 03 and reviewing it together. On baseline `d6d6ca636342ec71f3997b2fa7202ae25d2ed7a0`, implement experimental repo-local S1/S2, integrate existing S3/S4/foundation, and complete one end-to-end pilot per [completion plan](docs/phase-03-completion-plan.md). Earlier phase stops are historical. Preserve baseline artifacts except scoped entrypoint/navigation additions and evidenced runtime fixes as new commits. No production admission/global install/push/media/services or automatic Phase 04. Internal G1–G4 are not user approval requests; G5 requires actual human acceptance of the final version.

## Current writing commission — FLAGSHIP-005

The user commissioned an approximately 30-minute script about a small garment subcontract workshop in Vietnam and authorized continuation on baseline `954bfa4`. Use existing S1–S4 and standards within `projects/FLAGSHIP-005/`; this is writing, not Phase 04 engineering. Preserve all historical artifacts, including the pending human acceptance of PILOT-003-01. Locality, period and production model selected by the writer are disclosed assumptions, not user-supplied facts. Stop after this script and supporting evidence for human review; no push or next flagship.

## Current writing commission — FLAGSHIP-006

The user commissioned an approximately 30-minute Vietnamese script about the economics of a transport business and authorized continuation. Use existing S1–S4 in `projects/FLAGSHIP-006/` on baseline `4f96427`; this is writing, not Phase 04 engineering. The author selects the disclosed fictional model/place/period. Preserve all previous artifacts and their pending human acceptance. Stop after this script and supporting evidence for human review; no push, publication or next flagship.

## Current writing commission — FLAGSHIP-007

The user commissioned an approximately 30-minute Vietnamese script about farm economics on baseline `9c2e2e8`. Use existing S1–S4 within `projects/FLAGSHIP-007/`. Farm type, place, period and characters are disclosed author decisions. Preserve historical artifacts and pending human acceptance of earlier commissions. This is writing, not Phase 04 engineering. Stop at this script's human-review handover; no publication, push or next flagship.

## Current authorization — complete Phase 04

After the04.1 audit handover at `4693cd0`, the user authorized completing the remaining Phase04 together. Follow [completion plan](docs/phase-04-completion-plan.md): bounded experimental S1/S2/S3/context improvements, research and writing validation on008–010, then comparative handover. Earlier stop rules are historical. Preserve all prior scripts, standards, experiments, receipts and audit04.1; only scoped entrypoint/navigation/skill edits in the plan are authorized. No production admission, global configuration, services/media, push or Phase05. G5 remains actual human acceptance, not permission to keep doing authorized internal work.
