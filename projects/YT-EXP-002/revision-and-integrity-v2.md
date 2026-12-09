# YT-EXP-002 — Revision 02 và hậu kiểm

Tác giả/hậu kiểm: coordinator hiện tại; tự kiểm, không review độc lập. [Bản v2](final-script-v2.md), [bản trước giữ nguyên](final-script.md), hash tại [manifest](../../docs/youtube-content-experiment-round-01-revision-02-verification.json). Lượt sửa được người dùng yêu cầu trước khi họ nhờ người chấm.

## Thiết kế sửa và dispositions

Giữ business case một công trình, từ thứ Năm tới thứ Sáu rồi hệ quả về sau. Năng lực của Tâm, quyền từ chối của Hương, phần mái chưa chốt và tiền thật trước thông báo trả công đều giữ. Không đổi số trong [financial simulation](financial-simulation.md).

|Finding|Disposition|Thay đổi và kiểm phụ thuộc|
|---|---|---|
|R01-002-01 Major|ACCEPTED_CHANGED|C2 giới thiệu tủ bếp Duyên đặt ngoài gói Tâm; C5 Tâm đề nghị 80 theo khoản cần trả, Duyên gọi xin giữ lượt rồi chấp nhận dời; C6 dấu tủ và việc kê tạm cho thấy chi phí còn lại. Kiểm C2→C5→C6, nguồn tiền và khoản trừ 300 không lẫn mái. Không gọi thương lượng này là đã thuyết phục người nghe.|
|R01-002-02 Minor|ACCEPTED_CHANGED_SELECTIVELY|Đổi một số đoạn giải nghĩa C2/C4/C6/C8 thành việc tìm phiếu, hỏi giờ, chấp nhận dời tủ và chưa gửi giá khi thiếu người. Giữ giải thích C3 và phân vốn/chênh ở C7 vì cần hiểu cơ chế. Cảnh cờ C5 bổ sung đời sống Tâm ngoài công trình theo master task, giữ điện thoại chưa có tiền.|
|R01-002-03 Minor có điều kiện|ACCEPTED_CHANGED; LISTENING_NOT_RUN|C5 bỏ chuỗi đọc 80+28=108, 64+42=106; giữ khoản đề nghị 80 và đệm 2, các nghĩa vụ đã giới thiệu trước. Đối chiếu ledger không đổi; chưa chứng minh độ nghe tốt hơn.|

[Opening](openings-v2.md) chọn lại đoạn đầu đang hoạt động tốt; [packaging](packaging-v2.md) phản ánh tủ ngoài gói và chuyện lệch lịch. Không phát minh một khủng hoảng khác để nhân vật phải vay hoặc để chủ nhà thành phản diện.

## Giả định và integrity

SIMULATION bổ sung: tủ bếp do chủ nhà đặt riêng; khoản dành cho lịch sản xuất có thể chuyển trước cho Tâm nhưng làm mất lượt; lịch mới chưa có ngày tuyệt đối; Tâm có thói quen chơi cờ. Các chi tiết không phải giá/quy định thị trường. Chỉ khoản 80 chuyển cho Tâm vào ledger của công trình; không cộng chi phí tủ của Duyên vào chi phí Tâm.

|Phạm vi v2|Oracle|Kết quả|
|---|---|---|
|C1/C2/C5/C6 trước hạn|Ledger cũ + lời kể: 120+600−692=28; 28+80−64−42=2 triệu; thiếu 78 nếu trả cả hai hạn mà không có 80|PASS số học và thời điểm trong mô phỏng. Chữ ký/hứa chuyển không được dùng làm tiền khả dụng.|
|C5 nguồn/động cơ|C2 có tủ ngoài gói; C5 xin giữ lượt không được; khoản 80 trừ đúng 300 đã ký, còn 220 về thứ Hai|PASS nhất quán cảnh; không khẳng định đây là quy tắc thanh toán hoặc cơ chế ngân hàng thật.|
|C3/C7 phạm vi|Lỗi thoát nước do đội sửa; mái phải chốt riêng; máng bị tính đúp được gạch trước ký|PASS; không diễn giải thành kết luận pháp lý hoặc hướng dẫn kỹ thuật.|
|C7 kết quả cuối|Thu 1.222; chi 1.110; chênh 112 trước thuế/công chủ; vốn 120; tiền cuối 232. Giữ toàn event ledger cũ|PASS phép cộng. Khoảng gộp sau thứ Hai không chứng minh thanh khoản từng ngày.|
|C8 hồi đáp|Tâm kiểm lịch thu/chi/người thật trước báo giá; Lợi vẫn có quyền bận|PASS nhân quả theo văn bản; không chứng minh đổi phương pháp chắc chắn thành công.|
|Title/concept/mô tả|Đối chiếu actual v2; không gọi công trình tiền tỷ là số tiền trong tài khoản|PASS về khớp lời hứa.|

Nguồn tái dùng [B01–B07](research.md) theo phạm vi đã ghi. Không thêm luật/thuế/tỷ lệ bảo hành hoặc nguồn thị trường mới. Nguồn ngoài đời/practitioner không được tái xác minh trong lượt này. Không thấy confirmed Critical mới trong phạm vi hậu kiểm. Không tạo G3/G4 mới; gate của phiên bản cũ không tự bao phủ v2. Human scoring và G5 v2 PENDING.
