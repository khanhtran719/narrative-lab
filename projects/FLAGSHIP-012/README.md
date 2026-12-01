# FLAGSHIP-012 — Hai đầu cân

**Bản để nghiệm thu:** [final-script.md](final-script.md). Kịch bản tiếng Việt, ngôi hai, tám chương; thân5.861 đơn vị cách trắng, **ước tính23,4–26,6 phút**, chưa có lượt đọc thành tiếng đo thời gian.

Theo chân Thu, người từng đi gom bằng tiền của chủ vựa, gây dựng điểm thu mua xoài nhỏ tại Cao Lãnh trong2023–2024. Câu chuyện tập trung vào giá trị thay đổi giữa hai lần cân: cơ cấu hạng, chất lượng sau vận chuyển, quyền lựa chọn của người trồng/người mua và vốn đang nằm trong công nợ. Xoài, địa phương, thời kỳ và mô hình hộ mua đứt bán lại là lựa chọn tác giả được khai trong brief, không phải thông tin người dùng cung cấp.

## Hồ sơ cần đọc

- [Brief](brief.md) và [thiết kế hành trình](design.md): lời hứa, nhân vật, mô hình, timeline và giới hạn.
- [Nghiên cứu và nguồn](research.md): chín họ nguồn, hoặc tám khi gộp toàn bộ nguồn luật/thuế nhà nước; locators, phản chứng và giả định. Không có fieldwork/phỏng vấn do lab thực hiện.
- [Bản nháp nguyên gốc](draft-v1.md), [phản biện độc lập nguyên văn](editorial-review.json), [một vòng chỉnh sửa](revision-log.md).
- [Ledger gốc](ledger.json), [phân rã phục hồi/công nợ](ledger-detail.json), [kiểm tra integrity](integrity-review.md) và [kết quả replay](integrity-checks.json).
- [Trạng thái studio](project-state.json), [kiểm tra bàn giao](verification.json). Những receipt máy khác để truy vết, không cần đọc trước kịch bản.

## Kết quả và điểm còn chờ

G1–G4 PASS trong phạm vi hồ sơ; **G5 PENDING** để người dùng đọc và nghiệm thu đúng final. Không mặc định chất lượng xuất bản hoặc hiệu quả khán giả. Foundation kiểm state/hash; không thay phán đoán văn chương.

A2 độc lập đọc toàn draft, chỉ ra một Major về cầu nối phục hồi tiền và hai Minor về mốc dự tính lô hàng, lời bình sau cảnh. Final đã xử lý cả ba; tác giả tự hậu kiểm bản sửa theo EDR4. Reviewer chưa đọc final, nên không gọi đây là hai vòng phản biện độc lập.

Điểm sửa quan trọng: tiền cuối năm được nối với các khoản thu cũ và hoạt động tiếp; khoản trễ90 triệu vẫn còn30 triệu trong120 triệu phải thu cuối kỳ. Không thêm vay, vốn hoặc doanh thu để chữa phép tính. Bản cuối vẫn giữ người mua chỉ nhận lượng phù hợp, người làm có lịch riêng và người trồng có quyền chọn vựa khác.

**Giới hạn cần giữ khi đọc:** giá, kg, hao hụt, giao dịch và kết quả tiền là mô phỏng, không dữ liệu đầu tư. Chi thuế/phí không phải bảng tính nghĩa vụ pháp luật; không xác nhận cơ sở thật tuân thủ toàn bộ. Công Thu chưa được định giá. Chưa có người hành nghề hoặc người nghe thẩm định; C7–8 còn cần kiểm độ dễ theo dõi khi nghe. Không suy ai sẽ thích hay hiểu từ một AI review.

Nếu phản hồi, hữu ích nhất là chỉ chương/đoạn khiến bạn mất mạch, không tin lựa chọn của Thu, hoặc thấy lời kể giống bài giải kinh tế. Không cần chấm điểm toàn bản. Mọi chỉnh sửa tiếp theo cần bản mới và hậu kiểm phần bị ảnh hưởng; chưa tự mở commission khác.

## Thực thi và bảo toàn

Dùng lại S1–S4, không sửa architecture/agents/skills/standards.847 file từ baseline `dbb151bcbc1bf2d1b706231b5a0fe7c1ec55c07e` được kiểm hash nguyên vẹn. Không đụng FLAGSHIP-011 đang chờ review. Không push/publish.

Reviewer là fresh ephemeral Codex CLI, vai A2, task `n012-editorial-1`. Lượt1 thất bại trước khởi tạo vì sandbox; lượt2 hoàn tất trong334,643 giây sau runtime escalation, reviewer vẫn được yêu cầu read-only. Cấu hình yêu cầu `gpt-6-astra / ultra / priority`; serving model không có chứng thực độc lập. Không chạy probe cưỡng chế ghi, không gọi lời dặn read-only là bằng chứng sandbox tuyệt đối. Receipt lượt2 có telemetry runtime:104.927 input tokens,32.237 output tokens; cost không được cung cấp. Không suy đây là tổng token/chi phí cả commission. Reservation900/1.800 giây gồm cả lượt thất bại, không hoàn lại và không bằng thời gian thực dùng.

Commit đầu `b866bf1` giữ research/design/ledger/draft. Commit bàn giao tiếp theo lưu revision, critique và receipts; truy lịch sử bằng `git log --oneline -- projects/FLAGSHIP-012`. Không sửa lịch sử.

Final SHA-256: `7547cfa0bba4483eb4e6d7c881bdb697400e0c066ab45e1214307c3ed4f36bab`.

## Kiểm lại tại chỗ

```sh
python3 studio/foundation.py check projects/FLAGSHIP-012
python3 studio/foundation.py resume projects/FLAGSHIP-012
python3 projects/FLAGSHIP-012/verify-ledger.py
```

Các lệnh này không thể cấp nghiệm thu thay bạn hoặc chứng minh thị trường ngoài đời giống mô hình.
