# CASE-003 — kiến trúc tổng thể

## Cơ sở và nhãn

Đọc toàn bộ 343 hàng dữ liệu CSV do người dùng cung cấp; metadata/hash ở `metadata.yaml`. Index/time rows chồng lấn; không coi là các câu độc lập và không kiểm CSV với audio. User cung cấp mapping theo thứ tự hai channel; search exact title + channel không tìm được video URL khớp, vì vậy creator/source alignment vẫn provisional. Các con số ngoài mô hình giả định đều `SOURCE` chưa xác minh. Tính toán trong mô hình minh họa được kiểm bằng phép nhân/cộng, nhưng việc kiểm số học không xác nhận giả định kinh doanh.

## Macro

- **Câu hỏi trung tâm:** Lẩu băng chuyền đã hết thời hay khách hàng, cách phục vụ và economics của mô hình đã thay đổi? Câu hỏi phụ: vì sao mô hình vốn hấp dẫn lại khó duy trì lợi nhuận?
- **Tiền đề:** sức hút ban đầu từ novelty và tự chọn món không đảm bảo khả năng sinh lời lâu dài khi trải nghiệm, cạnh tranh, chi phí, nguyên liệu và nhịp quay bàn không khớp.
- **Điểm nhìn:** narrator giải thích trực tiếp, ngôi thứ hai “anh em/bạn”; dùng mô hình kinh doanh và khách hàng giả định. Không có nhân vật có arc hoặc nhân chứng phỏng vấn.
- **Hook:** mở bằng ký ức về thức ăn chạy qua bàn, đối lập với các format lẩu hiện tại, rồi đặt hai câu hỏi phân biệt “hết thời” và “cách chọn thay đổi”. Ngay sau đó chỉnh lại: không biến mất hoàn toàn, mất sức hút novelty.
- **Cấu trúc chương:** (1) premise/caveat chống overclaim; (2) trải nghiệm và economics cơ bản; (3) friction của chọn món/tụ họp; (4) chất lượng/giá và phép tính nhà hàng; (5) vận hành, waste, labor, bàn quay; (6) dữ liệu thị trường được giới hạn đúng phạm vi; (7) cách thích nghi; (8) đầu tư/hoàn vốn, kết luận điều kiện.
- **Act structure:** Không drama ba hồi. Có thể chia: tạo câu hỏi và premise (00:00–00:55); phát triển bài toán qua trải nghiệm, mô hình, cost sensitivity (00:55–08:04); áp dụng/khuyến nghị và đáp câu hỏi (08:04–10:53). Ranh giới phân tích.
- **Kiến trúc xung đột:** convenience/self-service va với mong muốn ăn nhóm và kiểm soát món; fixed buffet va với khác biệt khẩu vị/lượng ăn; cost/food safety va với reducing labor/waste; novelty va với expectation về quality/value; doanh thu gross va với margin/working capital.
- **Tiến triển cảm xúc — INTERPRETATION:** hoài niệm/hiếu kỳ → hiểu lợi thế → gặp friction → cảm giác rủi ro tăng khi phép tính margin nhạy với khách ngày thường → tăng cảm giác phức hợp qua operations/waste → kết luận bớt tuyệt đối và hướng thích nghi. Không có phép đo phản ứng người xem.
- **Ending:** trả lời hai nghĩa khác nhau của “hết thời”: còn khách/lợi ích niche, nhưng novelty đơn độc không còn đủ; điều quyết định là value, service, cost and repeat behavior. Chốt bằng câu hỏi lựa chọn của người nghe.

## Nhân vật, quyết định và mô phỏng

Không có protagonist. Vai trò “chủ nhà hàng” và “khách” là generalized/illustrative, không phải nhân vật quan sát.

| State / rule | Nội dung trong văn bản | Nhãn và giới hạn |
|---|---|---|
| Khởi điểm thị trường | Mô hình gây tò mò nhờ đĩa thức ăn di chuyển, chọn món tại chỗ | SOURCE claim tổng quát; không có survey |
| Resource | Hệ thống chuyền, quầy/bếp, mặt bằng, thực phẩm, nhân sự, lượt bàn | Mô tả cơ chế vận hành; không có cost breakdown thực của chuỗi |
| Consumer decision | Chọn theo món/chất lượng/giá/nhóm đi ăn thay vì chỉ novelty | SOURCE explanation, không đo lường hành vi |
| Business decision | Buffet cố định, lượng món chuẩn bị, labor, turn rate, thay đổi menu/format | Trade-off được diễn giải; các lựa chọn adaptation là đề xuất |
| SIMULATION | 80 ghế, 30 ngày, 2,510 lượt khách, ticket 299k, cost ratio/fixed costs | Minh họa nội bộ; không đại diện doanh nghiệp thật |
| Consequence | Mô hình minh họa còn khoảng 38m trước các mục loại trừ; giảm 15 weekday customers/ngày khiến net âm khoảng 18m | Số học khớp với giả định, không phải forecast/realistic estimate |
| Constraints | Spoilage/safety, staffing, rent, turnover, customer mix, startup capital/lease | Cơ chế hợp lý để nghiên cứu thêm; cần ngành/địa điểm/đơn vị cụ thể |
| World rule | Mô hình phục vụ chỉ hữu ích nếu value/quality/throughput phù hợp với target customer và cost structure | SYNTHESIS/INTERPRETATION, không phải luật tuyệt đối |

## Kiểm tra phép tính mô hình (arithmetic only)

- Lượt khách: `22 × 65 + 8 × 135 = 2,510` lượt.
- Gross revenue: `2,510 × 299,000 = 750,490,000 VND`, làm tròn ~750 triệu.
- Variable costs: `43% × 750.49m = 322.71m`; còn ~427.78m cho fixed costs.
- Fixed costs liệt kê: `115 + 135 + 45 + 25 + 70 = 390m`; còn ~37.78m, làm tròn 38m. 5% gross margin gần đúng.
- Weekday demand shock: `15 × 22 = 330` lượt ít hơn; `330 × 299k = 98.67m` gross. Với 57% contribution margin, contribution giảm ~56.24m; 37.78m thành ~−18.46m, phù hợp “âm khoảng 18m”.
- Payback shortcut: `3,000m / 38m ≈ 78.9 tháng ≈ 6.6 năm`; transcript tự cảnh báo chưa tính thuế, khấu hao, sửa chữa, chi phí vốn, doanh thu biến động và điều kiện thuê. Đây không phải payback thực tế.

## Chỗ logic/diễn đạt cần kiểm

Title tạo impression “biến mất”; thân bài sửa thành không biến mất và phân biệt suy giảm novelty/relative appeal. Khi lập narrative map, giữ hai câu trả lời song song thay vì ghi một conclusion tuyệt đối. Số liệu cửa hàng 748→602 được giới hạn là sample chuỗi lẩu/nướng chứ không riêng conveyor; giới hạn này là điểm tốt cần giữ. Dữ liệu nguồn/báo cáo không được nêu locator/source name trong CSV trích đoạn, nên chưa xác thực.
