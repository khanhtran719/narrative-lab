# Hai Ngã Rẽ — Phase 02.1

Literary Corpus, Narrative Voice & Prose Calibration. Đã hoàn thành thực thi Creative R&D trên baseline 581edfa, nhánh codex/parallel-lives-phase-02-1, và chờ người dùng duyệt. Đọc [báo cáo bàn giao](../../../docs/parallel-lives-phase-02.1-report.md) trước, rồi mở tài liệu theo câu hỏi cần thiết.

## Đường đọc ngắn

- Kết luận và bước tiếp theo: [khuyến nghị](final-recommendation.md), [addendum ba pilot](pilot-literary-validation-addendum.md).
- Phương pháp thử nghiệm: [Literary Expression Method v0.1](literary-expression-method-v0.1.md), [phần bổ sung cho v0.2](method-v0.2-literary-extension.md), [bản đồ bằng chứng](evidence-to-technique-map.md).
- Văn bản và kết quả: [bốn thí nghiệm](experiments/results.md), [hash tám bản gốc](experiments/freeze.json), [review độc lập](review/independent-literary-review.md), [đối soát findings](review/disposition.md), [manifest sáu bản sửa](experiments/revision-manifest.json).
- Nguồn: [corpus](literary-corpus.md), [quyền truy cập và locator](literary-source-register.md), [close reading](literary-close-reading.md), [hậu kiểm truy cập](source-access-check.md), [retrieval ledger](retrieval-ledger.json).
- Nghiên cứu diễn đạt: [giọng kể](parallel-lives-narrative-voice.md), [nội tâm](character-interiority-and-emotional-depth.md), [audit tiếng Việt](vietnamese-prose-audit.md), [hướng dẫn hiệu chỉnh](prose-calibration-guide.md), [thời gian và ký ức](time-memory-and-literary-juxtaposition.md).
- Phạm vi và kiểm tra: [kế hoạch](research-plan.md), [trạng thái](research-state.json), [finding updates](failure-mode-updates.md), [verification cuối](verification.json), [hậu kiểm định dạng diff](verification-postcommit.json), [lần kiểm tra đầu có lỗi](verification-initial-failure.json), [manifest nền](baseline-manifest.json).

## Tám bản gốc để đối chiếu

| Thí nghiệm | A — cách viết hiện có | B — cách viết hiệu chỉnh | Giới hạn |
|---|---|---|---|
| 001 — Nội tâm | [R14](experiments/samples/R14.md) | [R63](experiments/samples/R63.md) | Một cuộc gặp, chưa phải hai cuộc đời dài. |
| 002 — Giọng nhìn | [R28](experiments/samples/R28.md) | [R51](experiments/samples/R51.md) | Khác biệt chú ý rõ hơn; khẩu khí riêng chưa đủ bằng chứng. |
| 003 — Tám năm | [R37](experiments/samples/R37.md) | [R82](experiments/samples/R82.md) | Khoảng 600 đơn vị phân tách bằng khoảng trắng, chưa phải pilot 30 phút. |
| 004 — Tiếng Việt và kinh tế | [R46](experiments/samples/R46.md) | [R95](experiments/samples/R95.md) | Dòng tiền giả định, chưa xác minh ngành hoặc giá thực. |

Mapping được công khai khi bàn giao, sau khi reviewer khóa kết quả. Các bản gốc giữ nguyên cả lỗi nhỏ đã phát hiện để bảo toàn phép so sánh.

Bản đọc sau sửa: [R14-r1](experiments/revisions/R14-r1.md), [R63-r1](experiments/revisions/R63-r1.md), [R28-r1](experiments/revisions/R28-r1.md), [R51-r1](experiments/revisions/R51-r1.md), [R37-r1](experiments/revisions/R37-r1.md), [R95-r1](experiments/revisions/R95-r1.md). R82 và R46 không có bản sửa. Đọc [disposition](review/disposition.md) để biết lý do; sáu bản mới chỉ được tác giả tự kiểm, chưa có review độc lập trên hash mới hoặc human acceptance.

## Tái lập kiểm tra

Chạy từ repository root:

    python3 research/parallel-lives/phase-02.1/verification-reproduce.py

Lệnh ghi biên bản mới vào verification.json, giữ nguyên baseline và runtime. Kết quả PASS chỉ áp dụng cho những phép kiểm cơ học được liệt kê, không phải chất lượng văn chương hoặc G5. Biên bản lỗi ban đầu được lưu riêng.

Dừng tại bàn giao này. Human acceptance PENDING, PL-F35 OPEN, Phase 02.2 NOT_AUTHORIZED. Các gates và trạng thái production lịch sử giữ nguyên.
