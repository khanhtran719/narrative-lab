# FLAGSHIP-017 — Một chiếc bánh cho đúng ngày

**[Đọc kịch bản cuối](final-script.md).** Kinh tế của một tiệm bánh ngọt nhỏ ở Tân Bình, TP.HCM. Tiếng Việt, ngôi thứ hai, tám chương; chuẩn bị cuối 2023 và vận hành trong năm 2024.

Duyên có bảy năm làm bánh và muốn mở một tiệm nơi người có ngân sách vừa phải vẫn đặt được chiếc bánh mang ý nghĩa riêng. Câu chuyện đi từ chiếc tủ còn đầy cuối ngày đến những đơn dồn vào một giờ nhận, công trang trí khó tính giá và lựa chọn giữ điều gì khi không thể nhận hết. Hân và khách của tiệm có mục tiêu, ngân sách và quyền chọn riêng.

**Ước tính 24–27,2 phút**, theo giả định 220–250 đơn vị tách khoảng trắng/phút đã đặt trong brief; thân bài 5.989 đơn vị. Chưa có lượt đọc đo thời gian hoặc đánh giá người nghe. Giá, vốn, giao dịch, nhân vật và biến cố là mô phỏng; đây không phải hồ sơ lợi nhuận hay hướng dẫn đầu tư của một tiệm thật.

## Hồ sơ đi kèm

- [Brief](brief.md), [nghiên cứu và chín xuất xứ nguồn](research.md), [thiết kế câu chuyện](story-design.md).
- [Draft giữ nguyên](draft-v1.md), [phản biện editorial độc lập](editorial-review.md), [audit độc lập trên draft](integrity-draft-review.md), [log sửa](revision-log.md).
- [Ledger gốc](ledger.json) **đọc cùng [supplement](ledger-supplement.json)**. Supplement làm rõ 85 triệu dòng tiền thực và 77 triệu sau loại tăng ứng trước; không sửa số giao dịch cũ. Đơn xe buýt thêm chi tiết thuộc doanh thu sẵn có.
- [Kiểm integrity bản cuối](final-integrity.md), [receipt phép tính/hash/độ dài](final-verification.json), [trạng thái bàn giao](handover-verification.json).

## Đã làm và chưa xác nhận

Đã hoàn tất research, architecture, toàn draft, hai context AI phản biện độc lập, một vòng chỉnh sửa chính và author self-review trên toàn final. Ba đề nghị Minor về lời viết và một Minor về định nghĩa ledger đã được xử lý. Raw reviews và execution receipts được giữ; **hai reviewer đọc draft, không phải final đã sửa**. Không phát hiện lỗi critical còn mở trong phạm vi đã kiểm.

Đã replay 123 phép kiểm ledger và thực hiện 30 kiểm bổ sung; bảo toàn 987 tệp baseline. Các kiểm cơ học không chứng minh câu chuyện hay hoặc mô hình kinh doanh có lãi. Research dùng lời kể operator, tài liệu nghề/nhà cung cấp, hướng dẫn an toàn và một họ văn bản chính thức; không có fieldwork, khảo sát giá đại diện, practitioner validation, kiểm tuân thủ/thuế đầy đủ hay chứng nhận quy trình an toàn. Sổ tháng không chứng minh thanh khoản từng ngày.

G1–G4 PASS trong phạm vi hồ sơ. **G5 PENDING — chờ người dùng nghiệm thu** final SHA256 `619c825e06b3abf20b4ec8384df58c047b55ecfea1154654e1101a87d2984957`. Không tự coi hoàn tất nội bộ là chất lượng xuất bản. Điểm nên nghe thử: hai phương án giá ở chương 6, phần tiền cuối năm ở chương 8 và nhịp chuyển từ công việc sang đời sống.

## Tái kiểm và Git

Chạy từ repo root, không cần cài thêm:

```sh
python3 projects/FLAGSHIP-017/verify-final.py
python3 studio/foundation.py check projects/FLAGSHIP-017
python3 studio/foundation.py resume projects/FLAGSHIP-017
```

Verifier chỉ đọc hồ sơ và in JSON; phép kiểm gốc được replay trong thư mục tạm. Research dừng ở 9/24 retrieval batches. Hai review task COMPLETE, tổng thời gian thực thi ghi nhận 473,035 giây, reservation 900/1.800 giây; không có telemetry chi phí/token tổng đáng tin để báo. Cấu hình reviewer yêu cầu `gpt-6-astra/ultra/priority`, serving model chưa có attestation độc lập.

Các commit cục bộ: `13ab3c9` research; `eaa0bdc` thiết kế/ledger; `de7c230` draft; `742a461` hai review; `4bc14f1` final/revision/integrity. Commit bàn giao sau đó có message `docs: hand over flagship 017 pastry script for human review`; xem `git log --oneline -- projects/FLAGSHIP-017`. Chỉ đổi thư mục dự án này, không thay kiến trúc/agents/skills/standards; chưa push hoặc xuất bản. Dừng tại đây để người dùng đọc và quyết định.
