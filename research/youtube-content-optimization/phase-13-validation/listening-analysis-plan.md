# Analysis plan — EXP-HUMAN-001 v1.1

**NOT_RUN.** Primary là phân bố bốn category của từng khoản 112/120/2 triệu từ R00 tự do. Phép đo này gộp truy hồi và hiểu; câu hỏi gợi số chỉ đo hiểu khi có gợi ý, không được thay primary. Không tạo tổng điểm hoặc đổi kế hoạch sau khi nhìn kết quả.

## Tập phân tích

Báo từng nhánh: allocated → started → voluntary/technical stop → completed → asked R00 → usable → excluded/withdrawn. Mẫu chính gồm mọi người đủ điều kiện, được cấp bản nghe và có R00 first-pass hợp lệ, **kể cả người tự nguyện dừng**. Báo missing trên toàn bộ người đã allocation. Nhóm hoàn tất chỉ là phân tích bổ sung có thiên lệch chọn mẫu, không dùng thay primary.

Sai file, đã tiếp xúc truyện, replay trước lock hoặc được gợi trước R00: giữ raw và deviation, tách khỏi so sánh lần đầu. Không thay người bỏ/dừng/trả lời sai. Người rút dữ liệu được xử lý theo consent. Chưa có data thì denominators là NOT_RUN, không 0/0 hoặc 0%.

Mỗi khoản có bảng A/B riêng: bốn category, N_coded, N_unresolved, N_valid_R00, missing và excluded. Bốn category cộng đúng **N_coded của khoản đó**; category rate dùng n/N_coded, kèm unresolved/N_valid_R00 và missing/excluded trên all allocated. Theo [dictionary v1.1](templates/data-dictionary.md): N_allocated = N_missing_R00 + N_excluded_R00 + N_valid_R00; với từng khoản, N_valid_R00 = N_coded + N_unresolved. Không ép unresolved thành category hoặc missing; không coi ba khoản là ba người độc lập. Giữ hash raw/coder1/coder2/adjudicated; chỉ mở mapping sau khóa mã hóa.

C112/C120/C002 có bảng secondary riêng và mẫu số riêng. Primary NOT_RECALLED nhưng cued CORRECT là phục hồi sau gợi ý, không chứng minh tự nhớ. S01–S08 giữ câu trả lời về dilemma, lựa chọn/hệ quả, cảm xúc, tự nhiên, khó nghe, giá trị và format riêng. Completion báo completed/started, số dừng tự nguyện/lỗi kỹ thuật và giây trong file; không gọi là retention YouTube.

## Quy tắc quyết định cục bộ

Trong các gate dưới đây, **6 usable** nghĩa N_coded=6 và N_unresolved=0 cho mỗi khoản ở mỗi nhánh, N_valid_R00=6; không chỉ sáu người đã trả lời R00. Numerical slip không tự hạ category khi hiểu đúng target/loại/kỳ theo coding v1.1. Sensitivity không được điền unresolved để đạt gate; bất đồng còn lại giữ INCONCLUSIVE cho intervention dù kịch bản sensitivity thuận lợi.

Đây là tiêu chí thực dụng do coordinator đề xuất cho vòng 12 người, **không statistical power, equivalence test hoặc chuẩn thắng phổ quát**. Áp dụng theo thứ tự:

1. Không xác nhận audio/order/fidelity, sửa protocol sau outcome, thiếu coder2 hoặc thiếu dữ liệu để so sánh: intervention verdict **INCONCLUSIVE**. Vẫn báo lỗi cục bộ có evidence theo bước 2.
2. Ít nhất hai người độc lập trong cùng nhánh mắc cùng nhầm vật chất ở cùng khoản, có raw/coding locator và audio fidelity đã kiểm: đề nghị **TARGETED_REVISION_REQUIRED** cho vị trí/phiên bản đó. Nếu cả hai nhánh gặp lỗi, không chọn B bằng khoản khác tốt hơn. Khi mẫu chưa đủ, tách finding cần sửa khỏi intervention verdict INCONCLUSIVE.
3. **SUPPORTS_LOCAL_INTERVENTION** chỉ khi có đúng 6 usable R00 mỗi nhánh cho cả ba khoản, không deviation/contradiction chưa xử lý; ít nhất một khoản B có CORRECT nhiều hơn A ít nhất hai người, các khoản còn lại B không thấp hơn A; MATERIAL_MISUNDERSTANDING của B không cao hơn A ở bất kỳ khoản nào. Đồng thời B không có nhiều người dừng tự nguyện hơn A và không có ít nhất hai người B độc lập nêu cùng regression về nhịp/giảng/cảm xúc tại C7 mà A không có. Nhận xét phải có locus/lý do, được mã hóa trước mở mapping. Kết luận chỉ hỗ trợ thử tiếp can thiệp cụ thể, không statistical superiority.
4. Khi đủ 6 usable mỗi nhánh và không có tín hiệu cần sửa ở bước 2: **KEEP_ORIGINAL** nếu CORRECT của B không cao hơn A ở cả ba khoản và material misunderstanding của A không cao hơn B. Đây là lựa chọn ít thay đổi trong mẫu, không chứng minh tương đương. Nếu B có lợi ích primary nhưng regression lặp tại C7, đề nghị TARGETED_REVISION_REQUIRED cho B.
5. Mọi kết quả khác — mixed, chênh nhỏ, chỉ cued tốt, thiếu mẫu hoặc thiếu comparability — là **INCONCLUSIVE**. Giữ hệ thống hiện hành, không tăng n sau khi xem kết quả.

Khi B không tốt hơn, báo đúng kết quả; không đổi coding/primary để tìm winner. Không suy demand/CTR/retention hoặc thay đổi hệ thống từ một vòng nhỏ. Revision script cần phạm vi riêng của owner; chín script frozen không sửa trong vòng này.

## Bàn giao sau dữ liệu thực

Giao bảng counts ba khoản × hai nhánh, flow/missing, bảng cued và secondary, negative cases/regressions, raw-to-derived locators, version/hash/deviations, quyết định và điều kiện đổi. Tách lời người nghe khỏi diễn giải analyst. Không chuyển participant IDs hoặc quotes riêng tư sang repository Evaluation. Hiện tại: **INCONCLUSIVE — chưa có data**.
