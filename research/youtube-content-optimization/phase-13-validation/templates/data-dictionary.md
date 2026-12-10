# Data dictionary và missing data — v1.1

`session-log-template.csv` ghi thiết bị, hash audio thực phát, pause/replay, thời gian R00 và thời điểm cue đầu tiên; `pause_events_ref`/`replay_events_ref` trỏ log riêng. `r00_elapsed_seconds` là thời gian trả lời, khác `stop_timestamp_seconds` trong audio. `collection-lock-template.json` phải đủ lịch, consent, người vận hành/coders và hashes trước khi đổi trạng thái thành COLLECTION_LOCKED. Không có participant nào trong hai template này.

CSV UTF-8/RFC4180. Template chỉ có header, **không phải 0 người phản hồi**. Khi chưa thu: dataset NOT_RUN. Tạo file collection ngoài Git, giữ bản gốc riêng/bản phái sinh riêng, SHA-256 sau mỗi lock; không ghi đè raw. Trích dẫn phải khử tên/đơn vị cụ thể trước chia sẻ. Không xuất participant IDs, câu trả lời cá nhân hoặc mapping liên hệ sang repo Evaluation.

## Khóa, phạm vi và loại dữ liệu

- `participant_id`: mã ngẫu nhiên không chứa tên; unique trong vòng. `session_id`: phiên thực; một người một first-listen 002. `experiment_id`: EXP-HUMAN-001 hoặc CONCEPT-001. `protocol_version`:1.1 cho EXP-HUMAN-001;1.0 cho CONCEPT-001, hoặc revision đã khóa. `raw_ref`: relative path trong kho thu riêng, không URL nhận dạng; `raw_sha256`:64 hex của file raw chốt. `raw_row_locator`: số dòng/response ID; phải truy ngược được.
- `slot_id`:01–12 theo allocation; `opaque_audio_id`:N64/R27. Không có tên A/B trong file cho coder. `assigned_at_utc` và các timestamp dùng ISO8601 UTC; report ghi Asia/Ho_Chi_Minh để đọc. Không dùng giờ máy làm ngày phiên nếu chưa thu.
- Các screening YES/NO/UNKNOWN theo câu trả lời; `consent_notes` là YES/NO cho ghi chép, không ghi tên. `consent_recording`, `consent_anonymous_quote` độc lập. `experience_group`:A/B/C/MULTI/NONE; `experience_level`:NONE/SOME/REGULAR/UNKNOWN. `eligibility`:ELIGIBLE/INELIGIBLE/UNCERTAIN. `consent_receipt_ref`:pointer kho riêng; không lưu chữ ký.
- `question_id`:R00 primary tự do; C112/C120/C002 secondary cued; S01–S08 secondary. `stage`:PRIMARY_FREE / SECONDARY_CUED / SECONDARY_OPEN. `response_text`:nguyên ý người nói, không sửa thành đáp án. Nếu facilitator chỉ ghi tóm lược, đánh dấu deviation thay vì gọi verbatim.
- `response_status`:ANSWERED / EXPLICIT_NO_RECALL / SKIPPED / NOT_ASKED / TECHNICAL_MISSING / WITHDRAWN. Ô chưa thu không tạo row. ANSWERED phải có text; EXPLICIT_NO_RECALL ghi đúng lời “không nhớ”. SKIPPED khác NOT_RECALLED. Không suy blank=0/NO/không nhớ.
- `primary_locked_at_utc`:thời điểm khóa raw R00 trước bất kỳ C/S; không là giờ nhập liệu sau. Bản export có thể nộp muộn nhưng cần chứng cứ ordering theo session log. Không sửa R00 sau cues.
- `completion_state`:COMPLETED / VOLUNTARY_STOP / TECHNICAL_STOP / NOT_STARTED / WITHDRAWN. `stop_timestamp_seconds`:giây trong file từ 0, tách wall-clock; nếu không có ghi blank và deviation. `replay_count`:số lần replay quan sát được, UNKNOWN nếu không biết; không tự điền 0. `technical_issue`:NONE hoặc mô tả cụ thể/UNKNOWN. `prior_exposure_recheck`:YES/NO/UNKNOWN. `deviation_ids`:các ID phân tách bằng dấu|; không có thì NONE.
- `category`:bốn nhãn trong coding guide hoặc blank khi thiếu/không thể mã hóa. `target_amount_million_vnd`:112/120/2. `confidence`:HIGH/MEDIUM/LOW về cách mã hóa, không về trí nhớ thật. `resolution_status`:INDEPENDENT / AGREED / ADJUDICATED / UNRESOLVED. Hai coder lưu 2 bản, bản hòa giải mới không xóa bất đồng.
- `outcome_state` và `withdrawal_state` trong allocation:theo completion_state; withdrawal NONE/REQUESTED/REMOVED. Slot đã allocation không tái cấp; người rút được loại response theo consent nhưng giữ tổng count không định danh nếu được phép.

## Mẫu số và thiếu dữ liệu

Luôn báo flow screened/eligible/allocated/started/stopped/completed/asked R00/withdrawn, từng nhánh khi mở mapping. Với primary, phân hoạch người đã allocation theo thứ tự ưu tiên: (1) rút hoặc không có R00 ANSWERED/EXPLICIT_NO_RECALL đầy đủ → `N_missing_R00`, ghi reason; (2) có R00 nhưng exposure/file/replay/order không đủ điều kiện hoặc UNKNOWN → `N_excluded_R00`, ghi reason; (3) còn lại → `N_valid_R00`. Nếu một người vừa thiếu câu trả lời vừa có deviation, vẫn giữ cả hai thông tin nhưng chỉ đếm ở nhánh missing theo thứ tự trên. Người dừng tự nguyện có R00 hợp lệ vẫn thuộc valid.

`N_allocated = N_missing_R00 + N_excluded_R00 + N_valid_R00`. WITHDRAWN là một reason trong missing, không đếm thêm lần nữa vào tổng. Nếu consent không cho giữ ngay cả count không nhận dạng, báo không thể đối soát đầy đủ và INCONCLUSIVE; không tự khôi phục dữ liệu đã rút.

Với từng khoản `t = 112 / 120 / 2`, phân loại trong **cùng tập R00 hợp lệ**:

- `N_coded_t`: số người đã chốt đúng một trong bốn category.
- `N_unresolved_t`: số người có R00 hợp lệ nhưng category của khoản đó chưa thể xác định/phân xử; để category blank, resolution_status UNRESOLVED.
- `N_valid_R00 = N_coded_t + N_unresolved_t`.
- `CORRECT_t + PARTIALLY_CORRECT_t + MATERIAL_MISUNDERSTANDING_t + NOT_RECALLED_t = N_coded_t`.

Tỷ lệ category là `n_category / N_coded_t`, luôn kèm count `N_valid_R00`, `N_unresolved_t / N_valid_R00`, missing/all allocated và excluded/all allocated. Mẫu số bằng0 thì NOT_ESTIMABLE, không0%. R00 đã được hỏi trọn nhưng không nhắc khoản đó → NOT_RECALLED; câu hỏi bị bỏ/không hỏi/mất raw/rút → missing, không NOT_RECALLED. UNRESOLVED không là missing response hoặc category thứ năm.

“Usable” trong gate A/B nghĩa chính xác là `N_coded_t`. SUPPORTS_LOCAL_INTERVENTION hoặc KEEP_ORIGINAL cần `N_valid_R00=6`, `N_coded_t=6`, `N_unresolved_t=0` cho mọi khoản ở cả hai nhánh, cùng các điều kiện khác của analysis plan. Sensitivity được trình bày nhưng **không được gán một category cho unresolved để vượt gate**. Nhóm hoàn tất chỉ là sensitivity có selection bias; không dùng thay tập chính.

Ví dụ kiểm quy tắc, **SIMULATION, không participant data**: một nhánh có6 R00 hợp lệ; khoản112 có CORRECT3/PARTIAL1/MATERIAL1/NOT_RECALLED0 và unresolved1. Khi đó N_coded112=5, bốn category cộng5, tỷ lệ CORRECT=3/5; unresolved=1/6. Hai khoản khác có thể N_coded=6 nhưng nhánh vẫn không đạt gate đủ6 cho cảba. Không báo3/6 như tỷ lệ đã mã hóa hoặc biến unresolved thành NOT_RECALLED.

Không impute hoặc thay người vì bỏ/nghe không hết/trả lời sai. Exposure trước hoặc sai audio giữ trong nhóm mô tả và flow; missingness không chứng minh treatment kém/tốt. Cued C112/C120/C002 áp dụng các đẳng thức tương tự **riêng từng câu hỏi và nhóm exposure**, với số được hỏi/trả lời/đủ điều kiện của câu đó; không dùng N_valid_R00 làm mẫu số cued. Không cộng tỷ lệ từ cohort khác nhau. `numerical_note` ghi lỗi nhắc số riêng; không là điểm phạt hoặc category mới.

Concept: `choice`=một card ID hoặc NONE; blank kèm status khi missing. Một participant có 6 row PROMPT và 1 row CHOICE; lựa chọn chỉ ởrow CHOICE. `display_order` ghi chuỗi ID thực; `prior_story_exposure` có story IDs+YES/NO/UNKNOWN. `format_preference`:STORY/DIRECT/EITHER/NEITHER/UNSURE, chỉ self-report; `time_willingness`:YES/NO/DEPENDS/UNSURE. `expectation_alignment` là mã analyst MATCH/PARTIAL/MISMATCH/UNCLEAR với raw locator, không người tham gia tự chấm. Không coding human fit bằng AI scores.

Analytics: xem [Studio guide](../owner-handoff/studio-export-guide.md) cho đơn vị/cửa sổ/mẫu số. `availability`=PROVIDED/MISSING/SUPPRESSED/NOT_AVAILABLE/UNKNOWN; missing value để blank, không 0. `window_start/end` dùng ISO8601 với offset; `window_type`=INTERVAL/CUMULATIVE; `traffic_scope`, `cohort_scope`, `denominator_note` giữ đúng export, không tự suy. Templates là cấu trúc evidence dùng một vòng, không scoring framework hay API.
