# Validation plan — v1.0, Stage A

Mục tiêu: chuẩn bị quyết định biên tập cho ba truyện hiện có; không chứng minh quy mô thị trường hoặc nâng cấp toolkit. Tái sử dụng [36](../real-world-validation/36-real-world-validation-plan.md), [37](../real-world-validation/37-youtube-analytics-feedback-loop.md), segmentation [04](../audience-research/04-audience-segmentation.md). [Commission 13](sources/phase-13-commission.md) là phạm vi được ủy quyền mới. Hiện **execution NOT_RUN**.

## Vòng nhỏ khả thi

Đề xuất mặc định **12 người cho EXP-HUMAN-001, 6 người/nhánh**; tổng ngân sách formative 12–18 không là power calculation. NhómB trong segmentation là trọng tâm: đã trải nghiệm lịch thu/trả hoặc cân nhắc tự làm. Cho phép cả người chưa thích storytelling; ghi mức kinh nghiệm/chấp nhận định dạng, không tuyển riêng fan hoặc người thân. Không chọn theo thu nhập, tuổi chính xác, giới hoặc chẩn đoán. Gói này giới hạn người tự xác nhận từ 18 tuổi, nghe hiểu tiếng Việt và tự nguyện; đây là lựa chọn vận hành, không suy đại diện quốc gia.

Nếu owner có 18 người, ưu tiên 12 người cho listening và tối đa 6 người **khác** cho concept. Nếu chỉ 12 người thì concept giữ NOT_RUN. Không chia 4 người/truyện hoặc cố chạy hết H01–H07. Owner có thể chọn một thiết kế khác trước collection bằng revision và freeze mới; không đổi n sau xem outcome. Không chi phí/recruitment/media được thực hiện ở Stage A.

## Luồng và vai trò

Owner chịu tài nguyên, consent, quyền xử lý và cung cấp người/media/Studio. Coordinator khóa protocol, che mapping và cấp allocation kế tiếp; facilitator hỏi nguyên văn và giữ raw; hai coder chưa biết A/B phân loại; analyst chỉ mở mapping sau khóa mã hóa. Coder 2 kiểm tất cả 36 ô primary (12 × 3) vì mẫu nhỏ, không thêm council AI. Nếu chưa có coder 2, báo giới hạn và kết luận INCONCLUSIVE; không giả độc lập. Một người có thể kiêm coordinator/facilitator nhưng phải công bố biết condition; không được gọi double-blind.

Bước thực hiện: [screening/consent](protocols/screening-consent.md) → [allocation](allocation-plan.md) → một audio đầy đủ → recall mở → khóa primary → câu hỏi cued/secondary → coding mù → khóa → phân tích. Concept dùng cohort riêng; không đưa người đã xem card 002 vào first-listen 002. Không gửi toàn bộ repo cho participant hoặc coder.

## Khóa trước dữ liệu

Stage A khóa các file thiết kế bằng `evidence/readiness-freeze.json` sau review/reconciliation. Trước Stage B, owner ghi run ID, ngày kết thúc cố định,12 allocation, nhóm điều phối/coder, consent và chính sách lưu; audio phải có hash/thời lượng/kiểm fidelity. Ghi `COLLECTION_LOCKED` chỉ khi đủ input, không tự chuyển từ protocol ready. Sửa sau khóa: giữ v 1, lập amendment nêu lý do/thời điểm trước hay sau outcome; nếu thay treatment/coding chính thì vòng mới, không gộp.

Stop: đạt 12 allocation hoặc tới ngày kết thúc đã khóa, không thay người rút/dừng bằng người khác để tìm tín hiệu; thông tin tuyển không đủ thì kết thúc INCONCLUSIVE. Tạm dừng ngay nếu file sai, consent/PII có vấn đề, lộ đáp án hoặc lỗi playback có hệ thống; giữ deviation. Dừng không thích/không hiểu là evidence, không lý do loại người. Không bắt nghe hết để được ghi nhận.

## Evidence và quyền quyết định

[Registry](hypothesis-registry.csv) tách primary/secondary và falsification. Primary H04 là hiểu loại/kỳ **được tự hồi tưởng**, trộn retrieval với comprehension; kiểm hiểu khi nhắc số là secondary, không thay thế. H05 chỉ có counterevidence text về 003; chưa có protocol nghe 003 đối chứng, giữ DEFERRED. H06/H07 có câu hỏi formative, chưa đủ để chuẩn hóa format. Không cộng outcome thành tổng điểm, không tính% tiến độ tổng. Quyết định biên tập thuộc owner, outcome chưa có thì synthesis chỉ NOT_RUN.
