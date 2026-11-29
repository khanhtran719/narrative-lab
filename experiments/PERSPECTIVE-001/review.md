# Review độc lập — matched excerpt

Reviewer: `/root/p011_excerpt_reviewer`, vai trò AI engineer; đánh giá văn bản, không phải phản hồi khán giả. Chỉ đọc manifest và hai đường dẫn blind được chỉ định; chưa đọc mapping, protocol, development notes hoặc các phiên bản khác. Đây không phải double-blind: đại từ và tên nhân vật làm lộ ngôi kể. ID chỉ che provenance.

Hai bản đều mở bằng nhãn hư cấu (L1). Tôi giữ giả định đó khi đọc: giá, giao dịch và lựa chọn là dữ kiện mô phỏng, không phải bằng chứng kinh doanh thực tế. Hash của cả hai đầu vào khớp manifest; chi tiết ở `review.json`.

| Tiêu chí | Lựa chọn | Locator và lý do |
|---|---|---|
| Immersion | X-56D2, ưu thế nhẹ | A = X-56D2 L3, L7, L11; B = X-DB38 L3, L7, L11. “Bạn” đặt người đọc vào chuỗi thao tác lấy hàng, kiểm tra điện thoại, hỏi loại máy. Với lần đọc này, cách xưng hô tạo cảm giác tham dự trực tiếp hơn “An”. Đây là nhận định của reviewer, không phải đo immersion ở người xem. |
| Clarity | TIE | A L5, L9–11; B L5, L9–11. Cùng trình bày doanh thu, phần còn lại trước công/chi phí, vốn nằm trong hàng và điều kiện khoản mua hàng. Đổi chủ thể không làm quyết định hoặc kết quả rõ hơn. |
| Naturalness | TIE | A L5, L7, L9; B L5, L7, L9. Cả hai liền mạch và dễ theo dõi. “Bạn chưa biết” hợp ngôi thứ hai; “An chưa biết” hợp người kể bám nhân vật. Chưa có chỗ gượng riêng đủ mạnh để phân hạng. |
| Perspective / knowledge constraints | TIE | A L5, L7, L11; B L5, L7, L11. Cả hai giới hạn thông tin vào điều nhân vật kiểm tra hoặc chưa biết; không suy đoán ý nghĩ khách hay xác nhận số dư chưa có. Ngôi thứ hai gán trạng thái cho “bạn”, nhưng trong khung hư cấu điều đó không tự tạo vi phạm. |

**Kiểm tra matched — VERIFIED với oracle đối chiếu văn bản.** Mỗi bản có 323 đơn vị theo phép tách khoảng trắng, gồm nhãn đầu. Thay đúng bảy “bạn/Bạn” trong A bằng “An” cho kết quả giống B hoàn toàn. Do đó event, thông tin, quyết định giữ một/gửi hai và outcome chưa nhận tiền/chưa xác nhận số dư đều matched ở L3–11. Đây là kiểm tra tương đương văn bản; không xác nhận hiệu quả quyết định trong đời thực.

**Counterevidence và giới hạn.** B vẫn cho tiếp cận cùng hành động và điều chưa biết của nhân vật, nên ưu thế immersion của A có thể rất nhỏ hoặc đảo chiều với độc giả khác. Cách gọi “bạn” cũng có thể khiến người đọc không đồng thuận với quyết định bị gán cho mình. Hai bản chỉ thay cách gọi chủ thể; không đại diện cho mọi kỹ thuật ngôi hai/ngôi ba. Một cảnh, một lượt review AI và không có dữ liệu khán giả không đủ chứng minh retention, thời gian đọc hay quan hệ nhân quả giữa ngôi kể và hiệu quả. Không có bản thắng tổng thể được suy ra từ bốn lựa chọn này.

Kết quả được khóa trước reveal bằng SHA-256 của hai artifact; hash bàn giao cho coordinator ngoài nội dung file để tránh tự tham chiếu. Reviewer không đọc mapping trước khi coordinator reveal.
