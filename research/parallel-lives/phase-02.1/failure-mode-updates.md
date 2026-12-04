# External proposals PL-F31–36: registry bổ sung Phase 02.1

Không sửa [registry lịch sử](../phase-01/parallel-lives-failure-modes.md). Tìm `PL-F3[1-6]` và `PL-F27` trong research/parallel-lives, docs, studio trước đăng ký: ngoài kế hoạch/audit mới, chưa có F31–36; F27 đã tồn tại. Đây là nguồn disposition mới cho proposals trong Master, không hồi tố trạng thái cũ.

|ID|Phân loại và evidence locator|Phạm vi/đối chứng|Disposition ở checkpoint nghiên cứu|
|---|---|---|---|
|PL-F31 Literary Corpus Gap|OBSERVED coverage gap: [reference corpus Phase01](../phase-01/reference-corpus.md), [close readings Phase01](../phase-01/supplement/narrative-close-readings.md); bản mới [L01–08](literary-source-register.md).|Bảy actual-text selections bổ sung literary lens; năm modern novel excerpts không là whole-novel evidence. Hai tác phẩm Việt xưa, chưa có contemporary dialogue oracle.|ADDRESSED FOR EXCERPT RESEARCH; full-length pacing và tiếng Việt hiện đại còn gap.|
|PL-F32 Narrative Voice Transfer|INTERPRETATION: [AU02](vietnamese-prose-audit.md), Q21/Q70 P02–05; [CR02/03](literary-close-reading.md).|Mẫu có khác biệt hành vi thật; chưa đủ kết luận tất cả nhân vật giống nhau. Ngôi hai tự nó không là lỗi.|OPEN HYPOTHESIS; kiểm EXP002, không thay default genre khác.|
|PL-F33 Emotional Interiority Gap|INTERPRETATION: AU01/AU05, Q55P05/Q82-r1P05–06; CR05/07.|FLAGSHIP017 đoạn261–275 có sáng tạo chưa trọn và niềm vui; phản chứng cho “không có nội tâm”.|OPEN HYPOTHESIS; kiểm EXP001/004.|
|PL-F34 Managerial Growth Convergence|ALIAS/SCOPE EXTENSION của PL-F27, AU03; Q08/Q55/Q70 endings và FLAGSHIP015–017 đoạn được audit.|Giới hạn trách nhiệm đôi khi đúng truyện; không bắt nhân vật ích kỷ/bi kịch để đổi mới.|Không thêm canonical defect thứ hai. Theo dõi F27 qua experiments và pilot.|
|PL-F35 Long-form Validation Gap|OBSERVED absence: [pilot plan](../phase-01/pilot-validation-plan.md), chưa có full Parallel Lives pilot trong scope này.|Micro prose và review AI không chứng minh theo dõi 30 phút, arc hai đời hoặc phản hồi người nghe.|OPEN; Phase02.2 chưa được phép triển khai.|
|PL-F36 Review Resource Pressure|VERIFIED telemetry ở [receipt Phase01](../phase-01/review-execution/live/execution-receipt.json):412.205s/450s, một task; counters có scope runtime riêng.|Wall time gần limit là evidence; counters không có monetary cost và không suy khả năng tiết kiệm chắc chắn.|CONTROL PLANNED:2 complete-pair tasks ×360s,720/1800 reservation; đối chiếu actual sau chạy.|

Kết quả và trạng thái sau review sẽ được append riêng, giữ checkpoint này để thấy điều đã biết trước thử. Không lấy bốn micro experiments đóng PL-F35 hoặc production admission.

## Disposition sau bốn experiments và hai review

- **PL-F31:** đã bổ sung corpus8/actual-text7, close readings có locator và phản chứng. Gap excerpt-level được xử lý; full-length và tiếng Việt đương đại chưa có, không ghi RESOLVED toàn literary capability.
- **PL-F32:** LE01/EXP002 có distinct attention và chuyển tiêu điểm đủ rõ theo rawA; hai idiolect và TypeA/TypeD chưa validated. MICRO-SUPPORTED, LONG-FORM OPEN.
- **PL-F33:** LE02/03/EXP001/004 có mâu thuẫn hiện qua action/subtext; A vẫn có nội tâm tốt. MICRO-SUPPORTED, không quality gain định lượng.
- **PL-F34→PL-F27:** reviewer không thấy managerial convergence trong từng cặp; coordinator ghi toàn bộ còn nhẹ/hợp tác/vừa sức. KEEP OPEN RISK, không duplicate.
- **PL-F35:** OPEN/NOT TESTED. Không pilot hoặc human listening trong02.1.
- **PL-F36:**2/2tasks hoàn tất, longest283,073/360s; aggregate560,604s/720reservation. Input counter thấp hơn đợt cũ nhưng output/tổng thời gian/reservation tăng, scope khác. CONTROL WORKED IN THESE RUNS; không claim tiết kiệm cost hay solved mãi mãi.

Bốn findings mới của reviewer có namespace PL21-REVIEW-A/B, tách khỏi proposals F31–36; [findings](review/findings.json) giữ origins và [disposition](review/disposition.md) xử lý4Minor trên derivatives. Không đổi historical registry hoặc gates.
