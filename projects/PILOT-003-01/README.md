# Đường may còn chừa lại

Đọc [kịch bản cuối](final-script.md) — 8 chương, ước tính27–32,5 phút; tiếng Việt, ngôi hai. Đây là pilot tích hợp Phase03, không FLAGSHIP-005 và không sản phẩm đã nghiệm thu xuất bản.

Lan đã may bảy năm trong xưởng, muốn tự quyết định cả món đồ và có nơi thử trang phục tử tế. Học sửa đồ đưa cô đến nghề mới; thử bán đồ tự chỉnh buộc cô học rằng tay nghề không tự tạo người mua.

- [Brief](brief.md), [research](research.md), [nguồn và giới hạn](source-register.md).
- [Journey](journey-design.md), [draft giữ nguyên](draft-v1.md), [review độc lập](editorial-review.md), [revision](revision-log.md).
- [Ledger cuối](ledger-v2.json), [ledger lịch sử](ledger.json), [hậu kiểm final](review/final-integrity.md).
- [Bàn giao toàn Phase03](../../docs/phase-03-final-report.md).

Tất cả nhân vật, giao dịch, giá và kết quả kinh doanh là mô phỏng. Nguồn hỗ trợ cơ chế nghề trong phạm vi được đọc, không xác minh mức sinh lời. Chưa có người làm nghề hoặc người nghe kiểm bản cuối.

G1–G4 PASS trong phạm vi đã ghi; **G5 PENDING**. Raw independent reports chỉ đọc draft; tác giả thực hiện final recheck. Người dùng đọc đúng final rồi quyết định. Không có dữ liệu human acceptance từ lời “sẽ đọc”.

Chạy từ repository root:

```sh
python3 studio/foundation.py check projects/PILOT-003-01
python3 studio/foundation.py resume projects/PILOT-003-01
python3 projects/PILOT-003-01/verify-ledger.py
```

State báo reservation còn1350s nhưng **không** phản ánh hai lượt external đầu chạy ngoài task. Xem [reconciliation](review/dispatch-reconciliation.md) trước mọi dispatch mới; completion hiện tại dừng ở người dùng, không tiêu tiếp số còn lại đó.
