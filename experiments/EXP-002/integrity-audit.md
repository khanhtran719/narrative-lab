# EXP-002 — coordinator integrity audit và disposition

Phạm vi: đọc các raw reviews, kiểm tổng điểm/hash/coding bằng Python, đối chiếu mẫu timeline và số học với script. Đây là coordinator review, không phải reviewer độc lập thứ ba. Hai reviewer riêng có ratings gốc trong `evaluations/`; giữ nguyên chúng dù coordinator có nhận định khác. Packet không là khảo sát thị trường; upstream sources không được hai reviewer mở lại toàn bộ ở vòng này.

## Kiểm trực tiếp bổ sung

| Script / locator | Oracle hoặc phép đối chiếu | Kết quả và giới hạn |
|---|---|---|
| S-6622 P30–P31 | 78−60=18 triệu; thuê6 + Duy8 + công Lâm7=21 triệu/tháng | Arithmetic khớp. 18triệu dự phòng không tự là runway đầy đủ; script nói chưa gồm các khoản khác và chưa phải phép tính lãi. Không xác minh giá thực |
| S-6622 P28/P30/P37/P41–P43 | P28 đồng ý giữ xe đến chiều hôm sau; sau tối ngày5, cảnh tiếp theo là sáng/chiều ngày6 | Thiếu một câu ghi gia hạn giữa hai mốc. P41 nói khách đã mượn xe đến hết tuần và trao đổi giờ báo tin tiếp, nhưng không lấp rõ lời hẹn cũ. Đây là **minor continuity gap còn lại**, chưa đủ kết luận chronology bất khả hoặc major plot hole: khách có thể đổi kế hoạch, nhưng văn bản nên nói rõ. Không gọi lịch đã được kiểm kín hoàn toàn; giữ bản đã khóa, không thêm revision |
| S-9F8D P7/P17/P33/P37 | Một máy sấy70phút; mẻ Minh đã ra10:40, Vân còn chờ và sau đó đang chạy11:30 | Có lịch khả thi nếu Vân bắt đầu sau10:40 và trước11:30; túi sạch P37 có thể là bao bì chờ nhận đồ. P34 “túi cuối” không nêu chủ tạo ambiguity. Chưa chứng minh đồ Vân đã hoàn tất trước sấy hoặc máy chồng lịch; không gán CF chỉ từ cách đọc bất lợi |
| Các script còn lại | Reviewer2 dựng witness công suất/lịch và phép tính ở từng mục; reviewer1 có kiểm theo packet | Dùng kết quả trong phạm vi họ báo, không giả coordinator replay toàn bộ lịch với xử lý/handling đã đo. Một witness khả thi không chứng minh đây là lịch đã diễn ra hoặc năng suất thật |

## CF disposition

Không có confirmed critical failure được hai vòng review và spot-check này xác nhận. Các ambiguity trên không bị điểm tổng che giấu; không có material HOLD buộc chặn comparative scoring. “PASS” chỉ có nghĩa chưa thấy lỗi critical trong scope kiểm, không chứng minh factual completeness, nghề ngoài đời hoặc chất lượng xuất bản. Nếu có evidence mới cho thấy điều kiện cần của plot bất khả, phải mở issue và hạ trạng thái, không sửa raw review quá khứ.

Các sự kiện/giá/nhân vật đều được công khai là hư cấu trong script. Nguồn vận hành có scope khách sạn/nhà sản xuất/thương hiệu; không chuyển giả định vốn, tiền công, thời gian mẻ thành dữ liệu đại diện Việt Nam. Timeline rút gọn và nhãn fiction không miễn nghĩa vụ logic nội bộ. Hash và tổng điểm được tái kiểm ở verification receipt cuối phase.
