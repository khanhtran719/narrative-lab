# FLAGSHIP-007 — Mùa chưa bán

**[Đọc kịch bản hoàn chỉnh](final-script.md)** — *Kinh tế của một trang trại rau nhỏ*.

Kịch bản ngôi thứ hai, chín chương, theo Minh từ người làm nghề đến người tự chịu chi phí, đầu ra và thời hạn đất thuê tại Đơn Dương, Lâm Đồng, 2023–05/2025. Đây là lựa chọn bối cảnh của tác giả; mọi nhân vật, giao dịch và số tiền là mô phỏng. Không phải câu chuyện về tất cả các loại trang trại.

6.440 đơn vị cách trắng trong lời dẫn; **ước tính26,8–32,2 phút** ở200–240 đơn vị/phút. Chưa có đọc/nghe đo thực. Tựa “Mùa chưa bán” đặt trọng tâm vào khoảng cách giữa trồng được rau và sống được qua nhiều mùa.

## Đã hoàn thành

- Nghiên cứu tám xuất xứ độc lập, thêm một đối chứng khuyến nông có phạm vi hẹp sau audit. [Research](research.md), [register](source-register.md), [bổ sung](capacity-and-timing.md).
- Một tác giả viết toàn [draft](draft-v1.md), sở hữu một vòng sửa chính và bản cuối.
- Fresh AI critic đọc toàn draft; AI auditor giữ năm HOLD thay vì cho qua thiếu bằng chứng. [Review tổng hợp](editorial-review.md), [revision log](revision-log.md).
- Lượt độc lập thứ ba kiểm bản sửa, kết luận năm HOLD đã được xử lý trong phạm vi mô phỏng; không Critical mới. [Raw recheck](review/recheck-raw.md), [final integrity](review/final-integrity.md).
- [Ledger-v2](ledger-v2.json) là bản dùng cho final; ledger.json giữ lịch sử. Số tiền cuối khớp qua hai phép tính độc lập; tiền rút sống không đồng nhất hoàn vốn, tài sản không đồng nhất tiền thanh lý.

**G1–G4 PASS trong phạm vi hồ sơ; G5 PENDING.** Bản cuối chưa được người dùng chấp nhận, chưa được xác nhận đạt chất lượng xuất bản. Các tác phẩm trước cũng giữ nguyên trạng thái nghiệm thu của chúng.

## Điều còn chưa xác minh

Chưa có người trồng rau kiểm giống/lịch vụ/công, chưa khảo sát giá thuê và tiền công, chưa đối chiếu toàn bộ nghĩa vụ pháp lý hoặc thanh khoản từng ngày. Ledger không là dự báo khả thi đầu tư. Nguồn mô tả nghề và cơ chế không xác minh mức lãi của Minh. Hai gợi ý nhỏ về nhãn lô lịch sử và độ rõ của câu chuyển lứa được giữ công khai tại final integrity.

Khi đọc, đáng chú ý nhất là C5 về chờ giá, C6 về tự tìm đầu ra và C9 về những gì còn lại sau hành trình. Review tiếp theo hữu ích là chỗ nào khó nghe, mất mạch hoặc làm nghề không thuyết phục; chưa cần một vòng chấm điểm AI khác.

## Lịch sử và kiểm tra

Baseline `9c2e2e8`; commits `b54f680` nghiên cứu/thiết kế, `aec6a03` giữ draft đầy đủ, `8a2d2c5` sửa và kiểm chứng độc lập. Commit chứa README này là bàn giao; tra `git log --oneline -- projects/FLAGSHIP-007` để lấy đầy đủ. Không push/publish.

[Verification receipt](review/handover-verification.json) kiểm trạng thái, hash, link cục bộ và bảo toàn baseline. Không chạy lại tests runtime vì chỉ sửa nội dung/hồ sơ theo utility hiện có. `revision.diff` giữ khoảng trắng bắt buộc của unified-diff; raw `git diff --check` báo các dòng context đó, kiểm prose/JSON riêng không lỗi.

Telemetry của ba lượt review: input144.940, output64.191 tokens; thời gian subprocess tổng656,648 giây. Đây không phải telemetry toàn quá trình viết; chi phí và serving-model identity không được cung cấp. Reservation1.350/1.800 giây không phải thời gian thực đã dùng. Dừng tại FLAGSHIP-007, chờ người dùng đọc; không mở flagship tiếp theo.
