# Bảo trì Narrative Lab

Mục tiêu: sửa đúng nơi khi có lỗi hoặc phản hồi thật. Tài liệu này hướng dẫn công việc tương lai, không ủy quyền sửa baseline trong lần nghiệm thu. [Overview](system-overview.md), [contract](../studio/contracts.md) và [limitations](known-limitations.md) là các điểm tra cứu; không cần đọc toàn lịch sử mỗi lần.

## Triage theo triệu chứng

|Triệu chứng|Kiểm trước|Evidence cần giữ / hướng can thiệp nhỏ nhất|
|---|---|---|
|Nguồn thiếu, sai kỳ hoặc đếm đăng lại|S1, Research R1–R5, questions/register/packet|Claim + locator + xuất xứ + applicability. Sửa research packet/scope trước khi sửa S1; không thêm nguồn cho đủ số.|
|Truyện lệch thể loại, thiếu con người, giống bài giảng|S2, Writing N1–N6, concept/profile/journey và actual script|Own brief, đoạn cụ thể, causal bridge, đoạn mạnh cần giữ. Targeted revision; không rewrite skill vì một sở thích.|
|Review chung chung hoặc overflag|S3, Editorial EDR1–4, actual FULL packet/execution|Reviewer có nhận đủ bản không; own/comparative scope; findings có locator và counterevidence không. Không giả outcome độc lập.|
|Sai tiền/niên đại/claim luật|S4, ledger/source/assumptions, integrity contract|Đơn vị/kỳ/timing/source oracle, exact version; dùng native verifier nếu schema khác. Không thêm khoản vay giả để cứu tổng.|
|Task treo, stale receipt, budget/ownership conflict|foundation, state, task/attempt/context/receipts|Actual process outcome + files/hash + resume. Reconcile qua API; không sửa JSON trực tiếp.|
|Chất lượng vẫn hội tụ|Own script + nearest actual comparison, portfolio index|Xét quyền/vị thế, động cơ/quyết định/engine/ending; không đổi tên/nghề để báo đa dạng.|

Ưu tiên sửa execution guidance hoặc artifact liên quan trước. Chỉ đổi standard khi actual evidence cho thấy quy tắc sai/thiếu; chỉ thêm role nếu trách nhiệm chưa được owner hiện có xử lý. Không biến taste thành mechanical gate. Giữ tác phẩm đã chấp nhận, bản review cũ và receipts nguyên vẹn.

## Recovery vận hành

1. Dừng launch phụ thuộc khi add/start thất bại. Chạy `check` và `resume` trên project, đối chiếu process có còn chạy không. `resume` không dừng process.
2. Với RUNNING gián đoạn: xác định task/attempt, output đã viết, hash, timeout/exit thật. `finish` PARTIAL/BLOCKED/FAILED theo thực tế trước retry hoặc retire; không giả COMPLETE từ exit0.
3. Input stale: giữ snapshot cũ, tạo version/path mới đúng owner, chọn impact có lý do; lập task current/replacement nếu còn điều kiện. Không khai thay tiền là typo.
4. Retry/replacement: tối đa hai attempts cùng lineage; reservation không hoàn. Retire giải phóng quyền ghi, không xóa attempts. Mọi mutation dùng `studio.foundation.apply` hoặc CLI `apply ... --revision N` theo contract; artifacts tự thân vẫn cần versioned file writes.
5. Hết budget: trả phần đã có + gaps. Nếu A0 tiếp quản, ghi tác giả/handoff thật và scope; không lập task mới để lách reservation. Với audit độc lập hết ngân sách, A0 không đóng giả độc lập.
6. Lock tồn dư: kiểm PID/process, outcome, state và temp trước operator recovery. Không xóa `.foundation.lock` khi chưa chắc không còn writer. State corruption/schema lạ giữ bytes, fail closed; không sửa bằng đoán. Schema1 không có migration tự động.

`check`/`resume` có thể dùng thông qua [user guide](user-guide.md). Ở API, `apply` chỉ có register/add_task/start/finish/retire/evidence/finding/transition, không phải arbitrary field editor. Với một repair ngoài API chưa được hỗ trợ, giữ bản hỏng và xin phạm vi sửa riêng; không lặng lẽ nới contract.

## Verification khi có thay đổi tương lai

|Thay đổi|Checks phù hợp|
|---|---|
|Tài liệu tĩnh|Link/heading/command reality; diff scope; không tạo unit tests giả cho prose.|
|Foundation behavior|Failure reproducer + oracle theo contract; `python3 -m unittest discover -s tests/foundation -p 'test_*.py' -v` và closure tests. Áp risk-based engineering evidence khi thực sự sửa logic.|
|Integrity helper|`python3 -m unittest discover -s tests/editorial -p 'test_*.py' -v`; native project verifier nếu bị ảnh hưởng.|
|Integration/ownership/evidence|`python3 -m unittest discover -s tests/phase03 -p 'test_*.py' -v`; synthetic walkthrough ở thư mục mới.|
|S1–S4 instruction|Official skill validator nếu môi trường có dependency; bounded forward output với phản chứng, khác với static metadata check. Không chạy lại experiments cũ chỉ để tăng coverage.|
|Sửa final/research/ledger|Snapshot mới, invalidation đúng impact, scoped semantic recheck và G4 evidence mới; không reuse G5 cũ.|

Không chạy helper có tác dụng ghi receipt lịch sử mà chưa đọc source. Ví dụ `tests/phase03/verify_handover.py` ghi output trong hồ sơ cũ; không dùng làm current acceptance. `validations/phase-04/verify-completion.py` có thể chạy read-only **không `--out`**, nhưng kết quả còn phụ thuộc scope/baseline được khai trong helper.

Official skill validator đang BLOCKED vì thiếu PyYAML trong Python hiện tại. Không global install chỉ để báo PASS. Dùng môi trường được cho phép khi maintainer quyết định; giữ kết quả trước đó là BLOCKED, tạo receipt mới sau khi chạy thật. Ruby safe YAML parse không thay official validation.

## Portfolio, privacy và compatibility

Index04.1 là snapshot frozen. Khi có tác phẩm mới được nghiệm thu, đề xuất index phiên bản mới hoặc supplement có project/version/hash, brief/journey, selected locators và G5 provenance; giữ index cũ. Trước khi chưa cập nhật, coordinator dùng danh sách actual projects và follow-up04 để chọn so sánh. Không similarity service hoặc retrieval infrastructure.

Raw CSV Gold chỉ ở local, quyền tái phân phối chưa rõ. Trước commit kiểm file list và nội dung: không raw transcript, credentials, dump model/tool hoặc đường dẫn cá nhân không cần thiết. Không xóa evidence nhạy cảm lịch sử bằng rewriting history trong maintenance thường lệ; nếu phát hiện secret thật, xử lý incident theo phạm vi riêng, không in giá trị.

Nghiệm thu này giữ 801 files baseline nguyên byte; không sửa 4 broken links lịch sử. Điểm đến đúng là [script rubric](../benchmarks/script-quality-rubric.md) và [calibration protocol](../benchmarks/calibration/protocol.md). Root/standards READMEs lỗi thời: dùng studio và overview mới; cập nhật entrypoint sau phải là thay đổi nhỏ được review, không rewrite reports.

Bản chuẩn nội bộ/skills vẫn experimental. Không đổi thành stable/production chỉ vì đủ tài liệu. Xem lại readiness khi có source/semantic failure lớn, false acceptance, thay model/runtime, nhiều timeout, hoặc workflow không thể tiếp tục hợp lệ. Stop đúng blocker; các hạn chế văn phong có thể xử lý trong commission sau.
