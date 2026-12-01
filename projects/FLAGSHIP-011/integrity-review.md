# S4 — Kiểm tra phạm vi bản candidate

Ngày01/12/2026. Auditor `author` — **self-review**, cùng tác giả. Đọc toàn draft và toàn301dòng candidate đầu; kiểm diff và câu đổi cục bộ của [candidate v2](candidate-script-v2.md). Phiên bản/hash chính xác cùng ledger nằm tại [verification.json](verification.json). Không có final hoặc independent critique để giả định đã đạt.

**Kết quả: PASS trong phạm vi phép tính và các claim được liệt kê; readiness tổng vẫn PENDING tại G3/G4.** Chưa thấy confirmed Critical trong phạm vi đã kiểm. Điều này không cấp G4, không xác nhận đầy đủ tuân thủ doanh nghiệp hoặc chất lượng xuất bản.

## Claim, oracle và kết quả

Locators dùng chương và dòng trong candidate v2,301dòng. Toàn bộ nhân vật/giao dịch/giá/tỷ lệ phí/kết quả là SIMULATION; nguồn giải thích cơ chế không xác nhận đầu vào của mô hình.

|Phạm vi/locator|Oracle và đối chiếu|Kết quả/giới hạn|
|---|---|---|
|Mô hình, C2 dòng41–67|Brief/research: công ty môi giới bên bán căn đã hoàn thành, không mua căn để bán lại; tiền cọc mua nhà không vào công ty. C3 tách giá nhà3tỷ với phí30triệu.|PASS — mô hình thống nhất. Không suy đây là mọi doanh nghiệp “sale”.|
|Phí C3 dòng83–91; C7 dòng223|30triệu phí chưaVAT, chia12, còn18 trước chi phí nền24. Ledger tất cả phí bình quân30 và chia40% là giả định đơn giản, không mặt bằng thị trường. Đã bỏ so sánh co-broke chắc chắn giảm phần công ty giữ so với mọi giao dịch tự tìm.|PASS trong mô phỏng. Điều kiện hưởng phí do hợp đồng hư cấu; công theo bàn giao vẫn tiếp tục sau thời điểm phí đủ điều kiện thu.|
|Vốn/setup C2 dòng43,67|480=300góp+180cá nhân; setup60=22chi hết+24thiết bị+14cọc. Còn240tiền hoạt động sau setup.|PASS arithmetic; cọc/thiết bị không bị tính hết thành chi phí rồi tính lần nữa.|
|Tháng0phí C6 dòng171–191|02/2025: mở210, không phí, chi nền24+marketing6, đóng180. Kiểm cả tình huống mọi khoản chi tháng đến trước tiền thu; không kỳ nào âm, mức thấp nhất112 ở04/2025.|PASS trong các dòng tiền đã khai; không claim “suýt phá sản” hay cần vay. VAT được giả định tách riêng, không kiểm lịch thuế thực.|
|Phục hồi C7 dòng209–237, C8 dòng267|Khách do đối tác mang đến; lịch, giấy tờ và phân việc được xử lý; vẫn có ca không khớp; khách từ kỳ trước cùng tham gia.03/04/05/06 lần lượt3/4/3/3giao dịch. Không một khách cứu toàn doanh nghiệp.|PASS về causal support trong fiction; xác suất chuyển đổi/thị trường không được xác minh.|
|Công nợ và tiền cuối C9 dòng283|630thu trên660phí đã hưởng; còn30phải thu.264chi phí chia, đã trả252, còn12. Tiền hoạt động234; trừ12 và khoản giữ6 còn216. Câu “hơn200triệu tiền hoạt động” không cộng thêm phải thu/tài sản.|PASS arithmetic.6là khoản mô phỏng để giữ cho điều chỉnh, không phải số thuế đã kiểm.|
|Công/vốn/đời sống C9 dòng279–285|Ba tháng04–06 net10/tháng=30; company cost12/tháng=36. Quỹ sống180+30−150=60. Không hoàn vốn/dividends. Bảy tháng trước chọn không nhận công, không ghi thành nợ lương.|PASS — không trộn thu nhập chủ với hoàn vốn. Chênh chi phí lương/net chỉ là allocation, không xác nhận tỷ lệ nghĩa vụ lao động.|
|Reality check C9 dòng281–285|Kết quả mô hình sau chi setup và hao mòn là−18trước khoản giữ6; không đủ cơ sở gọi lợi nhuận kinh tế. So làm thuê20/tháng là phương án giả định, không offer/lương thị trường.|PASS — không claim đủ hoàn vốn, không lấy cash còn lại làm lãi.|
|Chronology/quyền biết C1,C4–C9|2018học nghề→2024ra riêng→09/2024mở→cuối11độc quyền ba tháng→01/2025khách vay→cuối02ngừng→03–04hợp tác→05nhận lại→06kết. Cô Hòa bán sau khi hoàn cảnh riêng đổi; Dung mua nơi khác, không bị kéo về để thưởng nhân vật.|PASS; không dùng báo cáo tổng kết tương lai như điều nhân vật đã biết. Sửa “hai buổi” ởC8 thành “những buổi” để không bỏ qua lần xem bổ sung C5.|
|Ngân hàng C5 dòng143–155|S07 chỉ hỗ trợ cơ chế xem hồ sơ nguồn trả; quyết định trường hợp Dung–Phúc là mô phỏng, không nêu ngân hàng/rate/ratio/procedure. Không lấy offer hiện hành áp ngược2024.|PASS với claim đã thu hẹp; không phải thẩm định một khoản vay thật.|
|Thông tin/hồ sơ C3 dòng77–99; C7 dòng211–219|Xin phép dùng ảnh; khách tham gia trao đổi; thiếu trang thì bổ sung và để bên có chức năng xem phần việc của họ. Không nói chỉ cần một bộ giấy là mọi căn đủ điều kiện bán.|PASS với giới hạn hành vi hư cấu; không xác nhận toàn compliance dữ liệu, công chứng hoặc quyền sở hữu.|
|Nhịp/lời kể/kết|Đọc toàn candidate, kiểm các số tập trung ởC3/C9. Ngôi hai giữ thông tin qua việc làm/hỏi/nghe. Thuê nhà là quyết định của nhân vật, không lời khuyên đầu tư.|Textual self-review ONLY. C9 còn mật độ số cần người đọc thật phản hồi; chưa measured narration hoặc audience validation.|

## Pháp lý đã đọc lại trực tiếp

Nguồn chính thức, truy cập01/12/2026; áp cho doanh nghiệp dịch vụ môi giới Việt Nam09/2024–06/2025, không áp điều kiện sàn hay chủ đầu tư. C2 dòng63 là đoạn dùng claim này.

- [Luật29/2023/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/01/luat29.pdf), Điều61–65, trang54–56; Điều46(4),48(2),trang48: điều kiện doanh nghiệp khác chứng chỉ từng người; thông tin doanh nghiệp gửi trước hoạt động; phí theo thỏa thuận và tài khoản nhận tiền. Đã đọc đúng đoạn, không xác nhận toàn luật/thuế/lao động.
- [Luật43/2024/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2024/9/43-2024-qh15.pdf), Điều3,trang2: mốc hiệu lực Luật KDBĐS sửa thành01/08/2024. Đây là căn cứ thay ngày01/01/2025 trong bài giải thích cũ.
- [NĐ96/2024/NĐ-CP](https://xaydungchinhsach.chinhphu.vn/toan-van-nghi-dinh-96-2024-nd-cp-quy-dinh-chi-tiet-mot-so-dieu-cua-luat-kinh-doanh-bat-dong-san-119240827180542829.htm), Điều18,38(1),40(1): cơ sở/trụ sở và thiết bị; chứng chỉ cũ còn hạn; hiệu lực01/08/2024. Không suy công ty trong fiction đã có một cuộc kiểm tra pháp lý thực. Không nêu thủ tục/phạt/thuế suất ngoài phạm vi.

Kết quả **PASS cho các claim hẹp đã dùng**, không phải legal sign-off. Toàn bộ nghĩa vụ một doanh nghiệp có thật, từng căn nhà, hợp đồng thuê và thuế chi tiết: **NOT RUN**. Không có lời hứa “đã xác minh toàn bộ compliance” trong script để che khoảng thiếu này bằng disclaimer.

## Phép tính có thể chạy lại

Chạy `python3 projects/FLAGSHIP-011/verify-ledger.py` từ repo; so output với [receipt](verification.json). Đây là checker riêng cho schema native, chỉ in JSON, không đổi state/framework. Không dùng `studio/integrity.py` sai schema hoặc bỏ giao dịch để ép vào helper.

Ba cách đối chiếu trong triệu đồng: tổng tháng; phương trình cash240+630−252−240−108−36=234; phương trình tài sản mô phỏng234+30+16+14−12−6=276, bằng300−18−6. Thu nhập cá nhân không bị trừ khỏi tài sản công ty lần nữa sau khi chi36 đã ghi.

Chỉ số thời lượng là số đơn vị cách trắng chia220–250/phút theo brief; không gọi đó là “từ tiếng Việt” hay kết quả nghe đo được. Phạm vi nguồn khác giữ ở [register](source-register.md), không tự mở rộng reading claim của các nguồn chỉ đọc summary. Không fieldwork, practitioner review, rà sao chép toàn corpus hoặc đo khán giả.

## Chặn bàn giao final

[S3](editorial-review.md) chưa thực hiện được; không tồn tại independent verdict để reconcile. Audit này được lưu như bằng chứng công việc đã làm, **không nhập G4 PASS**. G5 chưa được yêu cầu hoặc xác nhận cho candidate này. Khi có reviewer thật và final mới, phải kiểm lại các phần thay đổi cùng dependencies và gắn hash mới.
