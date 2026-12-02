# FLAGSHIP-013 — Phần việc phía sau bức tường

**[Đọc kịch bản cuối](final-script.md).** Kinh tế của một chủ thầu cải tạo, hoàn thiện văn phòng nhỏ tại TP.HCM: hành trình của Quân trong2022–2024, từ người xử lý hiện trường tới người đứng tên nhận cả gói và chịu những phần việc còn lại sau bàn giao.

Tiếng Việt, ngôi hai, tám chương. Thân bài5.635 đơn vị tách bằng khoảng trắng; **ước tính22,5–25,6phút** ở250–220đơn vị/phút. Chưa đọc thành tiếng đo thời lượng. Ngành, mô hình, địa phương và thời kỳ là lựa chọn của tác giả trong phạm vi commission; mọi nhân vật, công trình và số tiền là mô phỏng.

## Hồ sơ đọc khi cần

- [Brief](brief.md) và [thiết kế hiện hành](design-v2.md): câu hỏi trung tâm, hành trình, lựa chọn và phạm vi.
- [Research và source register](research.md): tám xuất xứ độc lập được dùng có giới hạn; bổ sung kiểm nguồn cho revision tại [integrity review](integrity-review.md). Tổng16/18 retrieval batches, tính cả lỗi/retry.
- [Ledger](ledger.json): chín gói, mốc thu/chi2022–2024, công nợ, tiền chủ và tài sản. [Replay](arithmetic-replay.json) có phép kiểm; không báo giá, không báo cáo thuế/lợi nhuận kế toán.
- [Draft đã khóa](draft-v1.md), [phản biện độc lập dễ đọc](editorial-review.md), [raw reviewer](editorial-review.json) và [log sửa](revision-log.md).
- [Integrity bản cuối](integrity-review.md), [metrics/hash](final-metrics.json) và [verification receipt](verification.json).

## Đã làm và còn chờ

G1 nghiên cứu, G2 thiết kế, G3 phản biện độc lập, G4 integrity: **PASS trong phạm vi hồ sơ**. G5: **PENDING — chờ người dùng nghiệm thu đúng bản cuối**. Đây không phải tuyên bố đạt xuất bản hoặc phương pháp đã validated.

Reviewer A2 đọc toàn draft bằng phiên Codex riêng; hai findingMinor được sửa trong một vòng chính. Hậu kiểm final do tác giả thực hiện, không giả final independent review. Ngoài hai góp ý đó, tác giả làm rõ chi phí gói lớn, hồi tưởng mặt ốp, kỳ rút sinh hoạt và việc giữ giá gói cuối. Không sửa ledger để tạo kết quả thuận lợi.

Giới hạn đáng biết: thiếu phỏng vấn/practitioner review nhà thầu nhỏ; chưa kiểm giá và dữ liệu thị trường thực. Nguồn luật chỉ cho phạm vi xác nhận khối lượng/nghiệm thu/bảo hành trong thời kỳ truyện; không có full tax/licensing/fire compliance sign-off. Đọc/nghe của người dùng chưa được ghi nhận. Tiền, hợp đồng và tình huống được mô phỏng rõ; không dùng để khuyến nghị đầu tư.

873filebaseline giữ nguyên; không đổi kiến trúc,agents,skills hoặcstandards, không push. Những hồ sơ bất biến đã đăng ký giữ nguyên bytes; hai phiên bản thiết kế chỉ khác sửa lỗi ghi giá trị phương án bị loại trước khi viết.

## Khi nghiệm thu

Ưu tiên nhận xét trực tiếp trên bản cuối: đoạn nào khó nghe/mất mạch; có hiểu phần nhà thầu kiếm được khác phần tiền cầm trong tay không; hành trình của Quân có đáng theo dõi không; chi tiết nghề nào cần người làm nghề sửa lại. Nếu có lượt đọc thật, ghi thời lượng và phiên bản; không suy phản ứng từ lời hứa sẽ đọc.

SHA-256 final: `f84e996b25266dc10a9ad694825724893d362ca859f00cec7a908181c93b1820`.

## Thực thi và Git

Baseline `53e7cf98af78efb650a8b768ea14cac738580591`. Commit `e52aae7` giữ nghiên cứu, thiết kế và draft. Commit bàn giao tiếp theo chỉ thêm review/revision/final/evidence trong thư mục này; xem `git log --oneline -- projects/FLAGSHIP-013` để lấy ID thực tế mà không tự nhét hash của commit vào chính nó.

Lượt reviewer1 lỗi khởi tạo do sandbox; lượt2 hoàn thành367,308giây. Reservation900/1800giây, gồm lượt lỗi, không hoàn lại. Cấu hình yêu cầu`gpt-6-astra / ultra / priority`; model thực tế không được attested riêng. Runtime trả input104331/output31157token cho lượt2; semantics tổng usage chưa đối chiếu, không dùng suy chi phí hoặc token toàn tác phẩm. Hồ sơ gốc ở [execution receipt](review-execution-2.json); không có giá tiền được runtime cung cấp.

Tái kiểm từ repository root:

```sh
python3 projects/FLAGSHIP-013/verify-ledger.py
python3 studio/foundation.py check projects/FLAGSHIP-013
python3 studio/foundation.py resume projects/FLAGSHIP-013
```

Dừng ở commission này; không mở dự án hoặc thay hệ thống.
