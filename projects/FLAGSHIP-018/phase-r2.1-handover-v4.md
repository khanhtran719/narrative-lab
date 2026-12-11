# FLAGSHIP-018 — bàn giao checkpoint R26

Ngày 11/12/2026, Asia/Ho_Chi_Minh. **KEEP_CURRENT_SYSTEM**; một Codex; không YCIEL dispatch. Baseline `486dfa25f1417549079983ff66feb5a1ec91deaf`. Giữ [handover v3](phase-r2.1-handover-v3.md) nguyên lịch sử.

## Kết quả và quyết định dừng

Owner đã [duyệt +12 lượt, tổng 32](evidence/retrieval-budget-approval-01.json). Đã thực hiện R21–R26 rồi kiểm lại đúng mốc. **Checkpoint NOT_MET:** không có origin hữu ích mới và chưa thu hẹp gap trung tâm bằng nội dung mới. Vì vậy dừng thu thập tại R26 theo stop rule đã đề xuất/được duyệt; **còn 6 lượt đã duyệt chưa dùng**, không phải hết ngân sách.

Hai lần tìm nội bộ VnExpress không cho kết quả; Báo Đồng Nai trả bốn lead sau khi đổi tìm tiêu đề sang cả nội dung. Lượt click bài Biên Hòa không điều hướng tới nội dung; đã tính lượt thử, không retry trước đánh giá checkpoint. Chi tiết thao tác, giới hạn và bốn URL trong [research v4](research-v4.md). Không nhận listing hoặc headline làm lời kể nghề; không gom tên trong bài danh sách để tăng count.

|Hạng mục|Thực tế hiện hành|Bước tiếp hợp lệ|
|---|---|---|
|Useful sources|6 tài liệu / 3 trong 8 origin, không tăng|Chỉ nhận thêm khi đã đọc nội dung có giá trị và đối soát xuất xứ.|
|Source feasibility / S1|SOURCE_PARTIALLY_FEASIBLE / PARTIAL|Tư liệu đã có giữ được; discovery hiện tại chưa cải thiện coverage.|
|G1|HOLD|[Assessment v4](evidence/g1-r2.1-v4.json), Q1–Q4 PARTIAL, Q5 UNSUPPORTED.|
|S2 / G2|NOT_RUN / PENDING|Không canonical architecture trước G1 thực chất.|
|G3–G5|PENDING|Chưa draft/review/final hoặc human acceptance commission này.|
|Retrieval|26/32 đã dùng, 6 còn lại|Không R27; không reset hoặc hoàn lượt không hiệu quả.|
|Task reservation|0/1.200 giây|Không dispatch, không coi reservation là wall time.|
|Consistency|Xem [receipt v4](evidence/r2.1-verification-v4.json)|Chỉ kiểm static state/hash/version/links/boundaries; không G1 PASS hoặc review độc lập.|

Khuyến nghị nội dung: **CONTINUE_CURRENT_CONCEPT có điều kiện bằng chứng**, chưa có cơ sở bỏ chủ đề, chọn cốt truyện hoặc giảm thời lượng để né ngưỡng. Trạng thái vận hành: **HOLD_FOR_SOURCE_EVIDENCE / OWNER_DECISION_REQUIRED — checkpoint replan**.

## Đề xuất dùng phần còn lại, không tăng trần

Nếu owner cho tiếp sau checkpoint thất bại, đề xuất bỏ vòng tìm kiếm báo chí chung và dùng tối đa sáu lượt đã có như sau. Đây là đề xuất recovery, **chưa thực hiện**, không thu hồi approval 32 hoặc tự tăng lên mức khác.

1. **Tối đa 2 lượt kiểm lead địa phương:** mở trực tiếp URL L01 đã thấy trong R25 qua cùng browser để tránh click UI không điều hướng; nếu đọc được, chỉ mở một link operator được nêu thực sự phù hợp bàn ghế. Nếu L01 chỉ có giới thiệu mỏng/không có đường dẫn nghiệp vụ, dừng nhánh này; không mở tiếp các bài “top” khác để gom tên.
2. **Tối đa 2 lượt lấy điều kiện dịch vụ:** chọn trang điều kiện cụ thể ở operator địa phương nếu bước trên cung cấp được; fallback là link quy trình đặt dịch vụ hoặc hoàn hủy ViệtPower đã quan sát trong R18/R19. Kiểm đặt tiền, thời hạn, hủy/hoàn và trách nhiệm bàn giao theo scope của chính nhà cung cấp. Nội dung chung về tour/sự kiện không tự áp cho thuê bàn ghế. Cùng O03 không tăng origin.
3. **Tối đa 2 lượt cho khoảng trống quyết định còn lại:** chỉ mở tài liệu có locator cụ thể từ hai bước trên về công kho/xe hoặc thuê bù, hoặc nguồn chính thức cho claim pháp lý thật sự cần. Không có lead cụ thể thì giữ lượt, báo thiếu dữ liệu; không tiêu vào chỉnh từ khóa lặp lại.

Sau tối đa bốn lượt recovery đầu, nếu vẫn không có evidence mới ngoài nội dung bán hàng chung, dừng sớm và đề xuất owner quyết định phương án nguồn thực tế/phạm vi. Dù có tiến bộ, sáu lượt này **không bảo đảm đủ G1**: còn thiếu năm origin và dữ liệu Q3/Q4. Không dùng giá niêm yết để tạo lời/hoàn vốn; không xin phép tăng budget chỉ vì đã dùng hết.

Một bộ dữ liệu thực phù hợp, nếu owner đã có sẵn và muốn bổ sung, sẽ hữu ích hơn thêm bài quảng cáo: quy trình nhận lại/kiểm/sửa và điều khoản thuê có xuất xứ; một đơn bàn ghế đã ẩn thông tin khách với công kho/xe/vệ sinh và tiền nhận/trả; một trường hợp thuê bù/mua thêm/từ chối. Đây là lựa chọn thay thế, không yêu cầu owner phải tìm URL hoặc tự đi phỏng vấn để tác giả tiếp tục. Không liên hệ bất kỳ bên thứ ba nào khi chưa có lệnh riêng.

## Giới hạn và provenance

Stop rule đang áp dụng từ handover v3: “Nếu không đạt, hoặc chỉ thêm quảng cáo cùng loại mà Q3/Q4 không tiến triển, dừng sớm để báo owner”. Sau R26 không có evidence đạt mục tiêu, nên giữ sáu lượt cho quyết định recovery thay vì tự tiêu tiếp. Không viện dẫn lỗi saved permission mới: các trang báo đọc được; nguyên nhân click R26 không điều hướng chưa xác định.

Assessment là SELF_REVIEW. Không thêm nhân vật/ngành được xác minh, lời phỏng vấn, giá giao dịch, legal fact, G1 PASS, S2 hoặc R2.2. Không đổi system/model/profile, Skills/standards/foundation, các script đã duyệt, Phase 13 hoặc audio/audience. Chỉ cập nhật state qua CLI và tạo snapshot mới; không push/publish.
