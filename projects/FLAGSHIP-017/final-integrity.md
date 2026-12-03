# Kiểm integrity trên bản cuối — author self-review

Ngày 04/12/2026. Actor `author`, execution `n017-coordinator-final-integrity-1`. Đã đọc toàn bộ actual final, tám chương (lần đọc theo các dải dòng 1–170 và 171–hết), sau vòng sửa chính. Final SHA256 `619c825e06b3abf20b4ec8384df58c047b55ecfea1154654e1101a87d2984957`. Đã đọc lại các đoạn thay đổi sau khi đổi chuyển đoạn “Trong tháng ấy”. Đây không phải independent review mới hoặc đánh giá người nghe.

## Kết luận trong phạm vi

**PASS cho nhất quán nội bộ được kiểm**, với các giới hạn dưới đây. Không còn confirmed Critical hoặc material HOLD được phát hiện trong phạm vi bản thảo, số học mô phỏng và các claim nghề hẹp giữ lại. Không dùng kết luận này thay cho tuân thủ cơ sở thực, chất lượng xuất bản hoặc G5. Hai phản biện độc lập trên draft được giữ nguyên ở [A2](editorial-review.md) và [A3](integrity-draft-review.md).

|Claim / locator final|Oracle và kết quả hậu kiểm|Giới hạn|
|---|---|---|
|§1–2: vốn 380, phần cho tiệm 300; chuẩn bị 210, quỹ vận hành 84 triệu|Ledger gốc: 380=300+80; 210=28+100+60+16+6; 300=210+6 tồn đầu+84. Không sửa các giá trị.|SIMULATION; chi chuẩn bị có cọc và tài sản, không gọi toàn bộ là chi phí kỳ. Không xác minh giá thị trường.|
|§3: bánh 550 nghìn với nguyên liệu/hộp khoảng 180 nghìn; nhận trước không thành thu nhập ngay|Đây là ví dụ mô phỏng có điều kiện trong lời kể, không bảng giá/nguyên liệu của operator. Không cộng biên 370 nghìn thành lãi ròng. Ledger tách earned revenue, receipts và ứng trước theo đơn chưa giao.|Không suy tỷ suất lợi nhuận ngành; không có BOM thực hoặc định mức nghề đo được.|
|§4: tám bánh, giới hạn công riêng và đổi giờ có đồng thuận|3×100=300 phút phần riêng; 5×35=175 phút mẫu quen; 80 phút tư vấn thêm làm vượt khung 300 phút của Duyên. Lò trống không thay công người. Final còn ghi khách khác phải đổi lịch, không nói cả tám chiếc cùng giao trước 17h.|Số phút và kết quả giao là mô phỏng; không xác nhận lịch phút từng đơn hoặc năng suất một bếp thật.|
|§5: “Cuối tháng tám… mọi lần chốt tháng trước đó”|Đối chiếu mười hai mốc: tháng tám 53 triệu thấp nhất cuối tháng, trước đó thấp nhất tháng bảy 54. Thay claim không giới hạn bằng độ phân giải phù hợp.|Chưa mô hình dòng tiền trong ngày; không claim không bao giờ thiếu tiền.|
|§6: xe dựng nổi 780 nghìn hoặc vẽ 620 nghìn|Supplement: cùng cỡ/cốt/nhân, công hoàn thiện dự trù gần120/45 phút; chênh75 phút. Khách chọn bản vẽ. Một đơn 0,62 triệu +111 đơn còn lại tổng68,82 =112 bánh/69,44 triệu tháng chín; không thêm doanh thu hoặc chi phí ngoài ledger.|Không suy chênh160 nghìn là lợi nhuận, bảng giá thị trường hoặc chi phí mỗi giờ chuẩn. Đây là dự trù hoàn thiện, không tổng thời gian nướng/nguội/tư vấn.|
|§5 và §7: brownie Hân phụ trách|Đã đọc setup/callback: sản phẩm cùng tên, cải thiện cạnh khay và chia phần; phân quyền có quá trình. Brownie và phần thử là tập con retail/consumption sẵn có.|Mô tả món hư cấu, không công thức kỹ thuật hay bảo đảm shelf life.|
|§8: gần một tỷ doanh thu, 72 triệu rút sống, 89 triệu quỹ sau loại ứng|Doanh thu987; thực thu995; mua376; chi vận hành486; dự trữ48; rút72; quỹ97 gồm ứng8 nên còn89. 84+995−376−486−48−72=97. Quỹ cá nhân80−(96−72)=56, consistent với phải bù thêm và chưa ra ở riêng.|48 là tiền tách riêng, không thuế đã nộp/được xác định đủ. 89 không là lãi sạch. Mọi số là mô phỏng.|
|Supplement A3-01: giá trị77 trong trường ledger cũ|85=995−376−486−48 là dòng tiền thực trước rút; 77=85−8 sau loại tăng ứng. 85−72=13=97−84; 77−72=5=89−84. Định nghĩa mới bổ sung, không ghi đè ledger và receipt cũ.|Không thay bằng lợi nhuận kế toán/kinh tế. Đọc ledger kèm supplement để tránh nhầm trường cũ.|
|§8: vốn chưa thu hồi, tài sản/cọc không bằng giá bán, còn năm thuê|Không có phân phối vốn trong ledger. Tiền chủ dùng sống không chứng minh hoàn vốn. 24−12=12 tháng hợp đồng; không coi cả tiền thuê tương lai là nợ hiện tại. Nhóm đơn chưa giao16 triệu nhận ứng8 có giả định tổng hợp50% explicit trong supplement.|Không tính giá thanh lý, khả năng thu cọc, công chủ hoặc chi phí cơ hội thành một mức lợi nhuận.|
|§1–8: trình tự và quyền biết|Mở tháng4/2024 → hồi tưởng học nghề/cuối2023 → mở tiệm tháng1/2024 → tháng3 → quay lại tháng4 → hè → tháng9/10 → tháng11 → cuối2024. Sinh nhật mẹ Ngà ở cuối2023 và cuối2024; tháng4 là người thân khác. Nguồn hậu2024 chỉ phục vụ tác giả.|Lịch, người và giao dịch hư cấu; không giả trải nghiệm có thật.|
|§1/2/3/7/8: nguội trước phủ kem, vệ sinh/bảo quản, từ chối bánh ngoài trời|Đối chiếu dossier S07–S09 đã đọc trong research: các claim giữ nguyên, không thêm ngưỡng nhiệt, hạn dùng, miễn giấy phép, mức thuế hoặc lời bảo đảm tuân thủ. Đơn ngoài trời bị từ chối vì điều kiện chưa có quy trình phù hợp; xe lớn không giải quyết nơi trưng bày.|Lượt final không tái mở nguồn; không kiểm nguyên văn độc lập lần hai, không kiểm toàn bộ pháp lý hoặc an toàn của cơ sở. Không phát sinh factual claim mới cần retrieval.|

## Nhân quả và lời dẫn

Đã đọc toàn final theo brief: bánh tồn dẫn tới tăng đơn riêng; tăng đơn riêng phơi lộ giới hạn công tư vấn/trang trí; mất đơn sau báo giá và mất lớp học vẫn còn; khách mua theo ngân sách, Hân phát triển một món độc lập và lịch nhận theo công suất tạo cơ sở phục hồi. Không quy mọi ngày vắng cho mưa. Tháng thuận có tăng chi người làm/giao, không chỉ tăng tiền thu.

Bổ sung cảnh xe buýt không biến khách thành người chỉ giúp tác giả giảng giá: khách giữ số tuyến và ô cửa có ý nghĩa, bỏ mô hình. Cuối truyện vẫn đối chiếu tham vọng cá nhân với chiếc bánh được ăn, đồng thời giữ vốn và nghĩa vụ chưa kết thúc. Cảnh giá có nhiều thông tin hơn draft; cần người nghe kiểm liệu hai giá/hai mức công có quá dày khi đọc thật. Các đoạn tài chính cuối vẫn thiên về giải thích; đây là giới hạn editorial còn lại, không che lỗi số học.

Độ dài thân bài **5,989 đơn vị tách khoảng trắng**, không phải số từ vựng tiếng Việt. Theo giả định đặt trước220–250 đơn vị/phút: **24.0–27.2 phút**; chưa đo đọc thành tiếng. Không đổi tốc độ để làm tròn25 phút. Không có measured listener data, retention hoặc xác nhận hiệu quả cảm xúc.

## Kiểm tái thực hiện và dependency

[Verifier](verify-final.py) chạy lại phép tính gốc trong thư mục tạm để không ghi đè receipt lịch sử; kiểm cầu nối supplement, snapshot đã đăng ký, hash draft/ledger, manifest987 tệp baseline và local markdown file links. [Kết quả](final-verification.json) lưu hash final và inputs, độ dài, lượng sửa, PASS/FAIL riêng. Kiểm này không tự xác nhận chất lượng văn học hoặc nguồn ngoài web.

Dependency được đọc/đối chiếu: brief, research, story-design, ledger gốc, supplement, draft, raw A2/A3, revision-log. Hai task độc lập đã COMPLETE, không cần chạy lại vì tất cả findings Minor đã được xử lý có mục tiêu và không phát sinh lỗi trọng yếu mới. Final chỉ được chốt sau receipt số học và bảo toàn thực sự PASS; G5 phải chờ người dùng trên đúng hash final.
