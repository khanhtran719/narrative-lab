# Dự thảo nghiệm thu Phase 13 — phạm vi đã điều chỉnh

**DRAFT_AWAITING_OWNER_ACCEPTANCE — chưa phải quyết định đã ký.** Phiên bản dự thảo 1, ngày 10/12/2026, Asia/Ho_Chi_Minh. Lập trên baseline `eadf629d311628863dd9558bd05b9cb5278c2793`, cùng [đối soát G4](g4-reconciliation.md) và [receipt](evidence/g4-reconciliation-verification.json) của lượt bàn giao này. Owner đã chọn ba v2; chưa xác nhận G5 hoặc nghiệm thu Phase 13.

## Phạm vi đề nghị nghiệm thu

Nghiệm thu có giới hạn đối với **Stage A — validation readiness, một AI advisory review đã được giao, ba revision và hồ sơ G4**, theo quyết định owner-only thay thế thu dữ liệu ngoài. Đây là đóng phạm vi công việc hiện tại, không ghi Stage B/C đã thực thi hoặc mission kiểm chứng khán giả đã được trả lời bằng thực nghiệm. Quyết định hệ thống đề xuất: **KEEP_CURRENT_SYSTEM**.

| Phần việc | Kết quả thực có | Giới hạn giữ trong nghiệm thu |
|---|---|---|
|Research closure|Master đã được owner nhận tại `bab083d`, RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS|Không mở lại hoặc nâng mức bằng chứng master|
|Stage A|Bộ hồ sơ đã bàn giao `bfcfb07`; verification hiện hành 13 PASS / 0 FAIL; design freeze 38 artifact|Hai Major readiness đã sửa và self-verification; raw PARTIAL verdict và receipt lần đầu 12 PASS / 1 FAIL còn nguyên; chưa independent re-review sau sửa|
|AI advisory|Đúng một market-listener review tại `f0cc40e`|Judgment AI trên bản tiền nhiệm, không người nghe thật hoặc review v2|
|Biên tập và chọn bản|B002-v2 tại `c498660`; C003-v2/B001-v2 tại `4067e84`; owner chọn cả ba tại `eadf629`|Sáu Minor còn disposition/đánh đổi; không đo lợi ích khán giả|
|G4 hiện hành|Cả ba PASS_IN_SCOPE theo bản đối soát của lượt này|Coordinator SELF_REVIEW, tái sử dụng review tiền nhiệm theo scope; không fresh final reviewer|
|G5 ba script|PENDING xác nhận đọc/chấp nhận từ owner|Có thể quyết định riêng với việc nhận hồ sơ Phase 13|
|Concept/listening ngoài owner|SKIPPED_BY_OWNER; evidence NOT_RUN|Không khôi phục yêu cầu audio, participant hoặc coder; không đổi thành PASS/FAIL thực nghiệm|
|Existing media / Studio|DIRECT_MEDIA_NOT_RUN / ANALYTICS_UNKNOWN|Chưa có cơ sở kết luận hiểu/nhớ, audience fit, CTR hoặc retention tốt hơn|

## Đúng ba phiên bản để nghiệm thu G5

| Bản đọc | SHA-256 |
|---|---|
|[B002-v2 — Hẹn trả vào thứ Sáu](editorial-revisions/B002-v2/script.md)|`a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71`|
|[C003-v2 — Tấm ảnh Vân gửi thay cho một lời nhờ](editorial-revisions/C003-v2/script.md)|`58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742`|
|[B001-v2 — Kiện hàng có hai địa chỉ](editorial-revisions/B001-v2/script.md)|`08c73f63428f46fef1bafcf178b4da8c7c1f3451146a7ffbf49ab94f8c303f53`|

Đánh đổi cần biết trước khi nhận: B002 còn diễn giải lặp C3, đoạn tiền C7 ít chỗ nghỉ hơn; C003 vẫn theo Vân khá lâu trước Mai và thoại L77 dày; B001 vẫn có nhánh máy/môi trường và câu điều kiện lô dài. Những điều này là Minor/giới hạn biên tập đã công khai, không material HOLD trong G4. Claim về chính sách/pháp luật/ngành và packaging khác không được nhận kèm theo script; title T003-1 vẫn HOLD trước khi dùng lại.

## Hai quyết định owner có thể ghi độc lập

**A — G5**, chỉ dùng khi đã thực sự đọc đúng ba bản trong bảng:

> Tôi đã đọc B002-v2, C003-v2 và B001-v2 đúng các hash trong bản nghiệm thu dự thảo v1. Tôi chấp nhận nội dung ba bản cuối này để chốt G5, với các giới hạn và đánh đổi đã nêu trong đối soát G4.

**B — nghiệm thu phạm vi Phase 13**, sau khi xem gói bàn giao và giới hạn:

> Tôi nghiệm thu Phase 13 trong phạm vi Stage A, AI advisory, ba revision và đối soát G4, có giới hạn như bản dự thảo v1. Giữ KEEP_CURRENT_SYSTEM; phần concept/listening ngoài owner đã bỏ, execution NOT_RUN; media NOT_RUN và analytics UNKNOWN. Đóng công việc trong phạm vi này.

Hai đoạn trên là **lời xác nhận đề xuất, chưa phải lời owner đã nói**. Có thể nhận B và để G5 chờ đọc; hoặc chỉ nhận một số script, nêu rõ mã/version. Nếu cần sửa, chỉ ra đoạn cụ thể; revision mới phải được kiểm lại đúng hash trước G5.

Sau phản hồi thực, coordinator lưu nguyên ý owner, ngày, phạm vi và commit/hash được nhận trong bản ghi tiếp nối; không ghi đè quyết định/receipt đã khóa. Nghiệm thu không cấp quyền xuất bản, push, sản xuất media, mở phase mới, thay production, agents/skills hoặc khôi phục thử nghiệm khán giả.
