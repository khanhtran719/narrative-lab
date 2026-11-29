# Phase 01 — tái kiểm tra artifact và tái thực hiện

Mục đích: phân biệt replay dữ liệu đã lưu với generation mới. Chạy từ repository root; không cài dependency, không truy raw corpus để audit experiments. Python3 tiêu chuẩn đọc JSON/hash/độ dài; Ruby/Psych có sẵn parse YAML. Không có runtime service hoặc API harness.

## 1. Artifact audit

1. Đọc `docs/phase-01-baseline.json`, tính SHA-256 từng protected file và so với `a0edf29`: EXP001 và rubric cũ phải nguyên bytes. Hướng dẫn lịch sử không bị thay để giấu đường dẫn cá nhân.
2. Với mỗi experiment, đọc input-freeze.json và tính lại hash packet/protocol/common/method/assignment/rubrics; freeze timestamp phải trước author invocation được lưu trong manifest. Hash chứng minh version, không chứng minh source đúng.
3. Đọc run manifest, actual count khác planned count nếu có. Mỗi run cần development, raw-initial, final, generation record; nếu có self-revision phải có raw-revision và lý do. Final phải bằng bytes raw cuối tương ứng. Không tính revision hoặc hai lượt chấm thành replicate.
4. Đếm toàn finalfile bằng `len(text.split())`: target2100–2250; note≤650. Chỉ là whitespace units, không linguistic words. Estimated minutes `[N/240,N/200]`, không measured duration. Script lệch dải còn giữ trong dataset, không âm thầm bỏ.
5. Sau reveal, từ assignment mapping đối chiếu clean blindcopy với finalfile bytes/hash. Narrative reviewers không nhận mapping trong vòng chấm. Hãy audit cả thư mục giao reviewer và recorded exposure, không chỉ tin tên “blind”.
6. Mỗi review narrative đủ10anchors/points hoặc NE; mỗi integrity đủ8, CF/HOLD tách khỏi tổng. Tính lại điểm bằng weights×anchor/100. Một reviewer score không là oracle tuyệt đối, calibration còn bất đồng.
7. Coding E/M/S theo non-empty paragraph blocks (tách dòng trống) cần đúng số đoạn; units mỗi block cộng thành toàn script. Tính E units/total và M share riêng. Không ước lượng phần trăm bằng ấn tượng rồi gọi measurement. Khi coding thiếu/khác nhau báo uncertainty, H3/D3 có thể inconclusive.
8. Kiểm money/time/resource claim vật chất từ text và ledger/packet. Tách mô phỏng, nguồn nêu, arithmetic đúng và fact ngoài đời; không suy trường hợp này đúng cho mọi tiệm.
9. Áp rules H1–H5 hoặc D1–D5 đã khóa, giữ results mỗi reviewer/brief/replicate. Không dùng trung bình gộp hai rubric thành “điểm chất lượng tổng hợp”; không p-value hoặc claim hiệu quả audience.

## 2. Generation mới

Chọn run mới, không ghi đè RUN hiện có. Dùng đúng packet/protocol/prompts/rubric snapshot, một context mới mỗi author, cùng role/model/config đã biết. Assignment paths là tương đối; thay workspace root ở runtime, không sửa frozen prompt cũ. Tác giả chỉ đọc đúng packet và method; không đọc output trước, comparative findings hay reviewer comments. Giữ cùng budget và tối đa một self-revision, không best-of.

Ghi role/model configured và exact serving snapshot nếu runtime lộ; seed/temperature/tokens/latency/cost unknown khi không được trả. Hai subagent cùng configured model không chứng minh backend giống, compute bằng nhau hoặc model-family bias độc lập. Context isolation ở mức instruction/shared filesystem, không là sandbox chặn đọc file.

Khóa final hash, tạo neutral IDs bằng một phép hoán vị thực được lưu. Reviewer mới khác tác giả chấm narrative trước, khóa raw, sau đó integrity với packet đúng điều kiện trung tính; reveal sau hai vòng. Coordinator biết mapping nên không double-blind. Khả năng reviewer suy phương pháp từ text hoặc packet vẫn là limitation.

Không thể đảm bảo generation mới giống byte-for-byte vì thiếu full serving config/seed và model có thể đổi. Có thể tái kiểm đầy đủ các artifact đã commit và tái thực hiện phương pháp có ghi deviations.

## 3. Flagship

Flagship phát triển sau experiments/playbook, có targeted revisions và topic mới; không đưa vào controlled benchmark hoặc gọi là holdout evidence. Giữ draft-v1, critique, audit, revision-log, finalfile/hash và dual evaluation. Tái kiểm từng sửa với mục đích biên tập, không chọn bản có điểm cao rồi giả nó là generation nguyên thủy.

## 4. Verification receipt và snapshots

`docs/phase-01-verification-receipt.json` ghi output của lần artifact check cuối, kèm Gitparent trước commit bàn giao. Các checks dùng Pythonstdlib và Ruby/Psych đã có; không giả là test runtime hoặc sourcefactualvalidation. Có thể replay từng algorithm ở mục1 từ manifest/rawJSON: hashes dùng SHA-256, lengths dùng `len(text.split())`, score dùng tổng `anchor×weight/100`, coding ghép index của paragraph_units với paragraph_codes.

Riêng candidate-freeze tham chiếu đường dẫn rubric tại thời điểm cũ: hash `benchmarks/narrative-quality-rubric.md` của stagecandidate phải so với snapshot `benchmarks/calibration/rubric-candidate-v0.1.md`, **không** rubricfinal đã sửa sau calibration. Final-freeze và input-freeze main so với rubriccurrent. Hai snapshot giữ bốn relative links theo thư mục nguồn, được giải thích ở benchmarks/calibration/README.md; không sửa bytes frozen để làm links đẹp. Receipt ghi rõ ngoại lệ và phạm vi, không đánh mọi links hoặc checks thành pass mơ hồ.
