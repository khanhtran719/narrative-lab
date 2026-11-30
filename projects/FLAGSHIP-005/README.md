# FLAGSHIP-005 — Chỗ trống trên chuyền

**[Đọc kịch bản hoàn chỉnh](final-script.md).** Tiếng Việt, ngôi thứ hai,10 chương: hành trình của Liên từ thợ kỹ thuật đến người điều hành một xưởng may gia công nhỏ ở vùng ven Hải Phòng,2022–2024. Trọng tâm là năng lực cả chuyền, chất lượng, lịch đơn hàng và cái giá của giữ công suất.

Phần lời dẫn có **6.327 đơn vị tách bằng khoảng trắng**, không tính tiêu đề/nhãn hư cấu: **26,36–31,64 phút** ở200–240 đơn vị/phút. Đây là ước tính, chưa có đọc thành tiếng đo thời gian. Bản cuối ưu tiên đủ hành trình, không thêm đoạn chỉ để đạt6.500 đơn vị dự kiến.

## Hồ sơ đọc kèm

- [Research](research.md) và [nguồn](source-register.md): tám xuất xứ nghề/thị trường, cùng một nguồn luật chỉ dùng với phạm vi hạn chế. Không phỏng vấn thực địa, không biến phóng sự thành bảng giá chuẩn.
- [Thiết kế hành trình](journey-design.md), [ledger cuối](ledger-final.json):30 tháng, cầu nối tiền tháng6/2023; toàn bộ số tiền/đơn hàng là mô phỏng. [Ledger draft](ledger.json) được giữ.
- [Review biên tập độc lập](review/critic-raw.md), [audit độc lập](review/audit-raw.md), [revision log](revision-log.md), [hậu kiểm final](review/final-integrity.md). Một vòng revision chính; final do tác giả hậu kiểm, không tự gọi review final độc lập.
- [Bản thảo gốc](draft-v1.md) giữ nguyên để đối chiếu; [diff](review/revision.diff) cho thấy thay đổi.

## Kết quả và giới hạn

G1–G4 **PASS trong phạm vi nội bộ đã ghi**, G5 **PENDING**. Người dùng chưa nghiệm thu bản này; việc giao FLAGSHIP-005 không chấp nhận thay pilot trước. Không còn confirmed Critical/material HOLD trong phạm vi final đã kiểm. Điều đó không chứng minh kịch bản hay, có hiệu quả khán giả, đạt xuất bản hoặc mô hình kinh doanh khả thi.

Critic giữ các đoạn thử việc có trả phí, Thu thương lượng thu nhập và kết mở; đề nghị thêm mốc chi để hiểu số dư tiền và bỏ lời bình dư. Auditor phát hiện mốc tăng tiền công chủ chưa khớp, diễn đạt nguồn mua thiết bị quá mạnh và một ghi chú lẫn hàng/tiền. Final sửa các điểm này, không thay số để tạo kết quả thuận. Xem log để giữ cả phản chứng và giới hạn.

Chưa kiểm thanh khoản từng ngày của29 tháng ngoài6/2023; không có người làm xưởng đọc toàn bản, không có listener data. Thuế/phí và chi sử dụng lao động trong ledger là giả định chi tiền, không tính nghĩa vụ pháp luật; không xác định lợi nhuận kế toán/kinh tế, giá thanh lý hoặc thời gian hoàn vốn. Đọc thêm source-policy limits và đính chính retrieval trong revision log.

Hai reviewer chạy context mới qua Codex CLI, yêu cầu `gpt-6-astra / ultra / priority`; không có chứng thực riêng model serving. Process critic186,583 giây, auditor247,15 giây; đây là elapsed riêng từng lượt, có chạy chồng nhau. Runtime báo lần lượt input/output tokens40.453/17.953 và49.582/25.125; không có telemetry chi phí, không tính hóa đơn hoặc toàn token phiên tác giả từ các số này. Giữ receipts thật trong `review/`.

**Sai lệch contract:** packet đưa full brief văn bản nhưng không đưa nguyên file JSON đã khai required. Vì vậy hai task giữ PARTIAL rồi CANCELLED; các lượt đọc actual script đã hoàn tất vẫn được dùng với phạm vi đó, không gọi dispatch hoàn hảo. Tác giả đối chiếu hai brief không có khác biệt nội dung vật chất. Không dựng receipt acceptance để đổi trạng thái task thành COMPLETE.

## Git và bảo toàn

Baseline `954bfa44ba97ff6d4977db0270e44b306e4df41a`.

1. `abcd626` — research, nguồn, kiến trúc và mô hình tiền.
2. `b3add24` — freeze actual draft trước review.
3. `ba137f4` — raw reviews, targeted revision, final và hậu kiểm.
4. Commit bàn giao README kế tiếp được xác định bằng `git log`, không tự ghi hash chưa tồn tại.

Chỉ thay entrypoint ủy quyền trong AGENTS và thêm project này. Không sửa flagship/experiment/rubric lịch sử, không push, không mở phase hoặc flagship kế tiếp.

Sau khi đọc, phản hồi hữu ích nhất là những chỗ mất mạch, khó nghe, chưa tin vào quyết định của Liên hoặc chưa hiểu kinh tế xưởng. Việc chấp nhận/sửa bản cuối thuộc người dùng; chưa có dữ liệu này thì vẫn giữ G5 PENDING.
