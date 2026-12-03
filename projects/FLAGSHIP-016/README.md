# FLAGSHIP-016 — Quán của những người quay lại

**[Đọc bản cuối](final-script.md)** — kịch bản tiếng Việt ngôi hai về kinh tế một quán cà phê nhỏ ở Đà Lạt. 8 chương; 5,874 đơn vị ngăn cách khoảng trắng, ước tính **23,5–26,7 phút** với giả định220–250đơn vị/phút. Đây là ước lượng, chưa đo đọc thành tiếng.

Linh có tay nghề và muốn mở một quán người ta quay lại. Khi làm chủ, cô phải đối diện việc khách không nhất thiết muốn ly cà phê người pha thích nhất, máy mới chưa giải quyết hết hàng chờ, và mua hạt rẻ hơn có thể làm tiền bị giữ lại lâu hơn. Câu chuyện đi qua giai đoạn chuẩn bị2023 và năm vận hành2024; mọi nhân vật/giao dịch/số tiền cụ thể là hư cấu.

## Hồ sơ đọc và kiểm

- [Brief](brief.md) và [thiết kế câu chuyện](story-design.md): lựa chọn mô hình, tham vọng, journey, nguồn sự kiện và kiểm scope.
- [Nghiên cứu, sổ nguồn và giới hạn](research.md):9họ nguồn hữu ích độc lập,11/24batch retrieval; có nguồn địa phương/người vận hành, nghề, thị trường và luật có phạm vi. Không fieldwork hoặc bộ số liệu đại diện thị trường.
- [Ledger gốc](ledger.json), [bổ sung lô hạt/cầu nối tiền](ledger-supplement.json):12mốc tháng; original ledger giữ nguyên. [Receipt kiểm số](ledger-verification.json).
- [Draft v1](draft-v1.md), [critique độc lập](editorial-review.md), [audit độc lập trên draft](integrity-draft-review.md), [log sửa](revision-log.md), [hậu kiểm final](integrity-audit.md).
- [Verification](verification.json), [assessment cuối](g4-final-assessment.json) và [state](project-state.json) bind đúng phiên bản.

## Trạng thái bàn giao

G1–G4 **PASS trong phạm vi hồ sơ**; **G5 PENDING** — chờ người dùng đọc bản cuối và nghiệm thu. Final SHA256: `17330bffd8353ee3ff8fb34bbab61f2e1832f2ad7a1427d985555a2e05c2853f`. Không tự coi đây là chất lượng xuất bản.

Hai lượt review là hai context AI độc lập khác tác giả, thực sự đọc toàn draft; final do chính tác giả hậu kiểm sau một vòng sửa. A2 đưa2finding Minor; A3 đưa1material HOLD về việc gọi số dư là tiền khả dụng khi thuế chưa xác định. Final đã làm rõ lô hạt, cầu nối dòng tiền và thu hẹp kết luận tiền mặt. Không sửa verdict cũ hoặc số liệu để làm kết quả thuận lợi.

166phép kiểm số học trên mô hình khớp; baseline954file tại `d32a45ff019d6674c2b40b809614854832fb3bfb` giữ nguyên. Chỉ thêm/chỉnh nội dung thuộc commission này. Không thay architecture, agents, skills, standards; không push/publish.

Phần còn chưa xác lập: thời lượng đọc thực, mức nhập vai/người nghe hiểu gì, practitioner validation, giá thị trường, đầy đủ nghĩa vụ pháp lý/thuế, giá thanh lý và hiệu quả đầu tư. Khoản dự trữ thuế không phải thuế đã nộp hay đủ thuế. Đây là giới hạn kết luận, không một blocker bị giấu dưới điểm số.

## Dùng lại workflow hiện có

S1 cho9họ nguồn và các câu hỏi trực tiếp làm đổi lựa chọn. S2 giữ một tác giả, chọn3hướng ngắn rồi một engine rõ, thiết kế trước draft. S3 có critic context mới; S4 có auditor độc lập và oracle số native. Không áp mọi lens thành subplot. Không thêm drama gia đình, wholesale, lớp học trả phí hoặc tự rang để đủ checklist. Lỗi tái xuất hiện: cần rõ hơn cơ chế tồn kho và con số có thể dùng, đã sửa trong C5/C8; six unchanged chapters được giữ để tránh rewrite tràn lan.

Thời gian runtime được ghi thực: A2 272.014giây; A3 347.991giây. Reservation900/1800giây, tối đa450giây/task, không phải tổng thời gian làm việc của tác giả. Cấu hình yêu cầu `gpt-6-astra`/`ultra`/`priority`; serving model không được xác nhận độc lập. Raw token usage runtime nằm trong execution receipts; chưa có chi phí xác thực, không ước hóa đơn hoặc gọi số ấy là token toàn dự án.

## Replay nội bộ

Chạy từ repo root, không cần cài gói:

```sh
python3 projects/FLAGSHIP-016/verify-ledger.py
python3 studio/foundation.py check projects/FLAGSHIP-016
python3 studio/foundation.py resume projects/FLAGSHIP-016
```

Checker chỉ chứng minh số học mô phỏng trong phạm vi khai; check/resume xác nhận trạng thái và freshness, không tự nghiệm thu nghệ thuật. Chưa có phép thử người nghe. Với review của bạn, hữu ích nhất là chỉ ra chỗ mất mạch số tiền, chỗ giọng kể còn giống giải thích, hoặc đoạn khiến Linh chưa đáng quan tâm.

## Commits nội dung

```text
86d043f project: complete cafe revision and resolve conditional cash claim
d10515a review: preserve independent cafe critique and cash-claim hold
3ae0764 project: preserve complete flagship 016 initial script
7801042 project: design cafe customer journey and financial model
c858162 research: establish Dalat cafe commission and scoped evidence
```

Commit bàn giao chứa README và receipt kiểm trạng thái cuối được tạo sau danh sách trên; lấy lịch sử đầy đủ bằng `git log --oneline -- projects/FLAGSHIP-016`. Dừng ở FLAGSHIP-016, không mở commission khác.
