# Ba lời mở · YT-EXP-001

## Hỏi

Bạn trả một đôi giày đặt trên mạng. Tới lúc điện thoại báo tiền đã về, thử đoán xem đôi giày đang ở đâu. Có thể nó đã về đúng cửa hàng. Có thể lúc ấy nó còn nằm trên một giá chờ, với một người vừa lật từng chiếc lên để nhìn mặt đế. Ở cạnh nó còn có một cái hộp chưa từng qua tay khách. Cả hai được gọi là hàng hoàn. Chỉ một trong hai từng có tiền của người mua để trả lại. Từ hai cái hộp đó, ta thử lần theo hành trình của hàng, rồi xem ai phải trả cho từng lần bàn tay khác nhấc nó lên.

## Xung đột

“Đôi này đưa lại lên kệ được chưa chị?” Vinh hỏi qua điện thoại. Anh vừa lật mặt đế cho shop xem. Một vệt xám nhỏ. Đằng sau anh, chỗ để hàng bán tiếp còn trống. Bên bán đang chờ mở thêm số lượng cho mẫu ấy. Hạ, người đã trả đôi giày, vừa nhận lại tiền nên không cần biết hai người đang nói gì. Nhưng ở đơn sau, sẽ có một người khác tin vào chữ “mới” ở trang bán. Kho phải quyết định cái gì có thể hứa với người ấy, và cửa hàng phải tính xem quyết định đó sẽ tốn bao nhiêu.

## Khám phá · chọn

Dùng toàn C1 trong [draft khóa](draft-v1.md#c1--hai-chiếc-hộp). Mở với hoàn tiền và một kiện bị đẩy khỏi kệ, rồi biến “hàng hoàn” thành hai trường hợp nghe được ngay. Bản hỏi rõ lời hứa nhưng mang dấu lời dẫn giải thích. Bản xung đột có người mua kế tiếp và lợi ích đang kéo ngược nhau, đổi lại cần thêm thông tin vì sao hai kiện so được. Rủi ro của bản chọn là danh tính hai kiện lẫn nhau; nhắc lại là kiện COD và đôi của Hạ ở đầu C2–C3.

Với 175 tiếng tách khoảng trắng/phút, bố cục ước tính (chưa đọc với người): 0–15s báo tiền và kệ; 15–30s đặt hộp thứ hai; 30–60s payoff phân biệt chưa thu COD và có khoản đã trả; 1–3 phút thêm chuyến gom và đối soát phí; 3–5 phút dấu đế làm khóa tồn kho. Các phần sau thêm quyền đổi kệ, phép so sửa/bán linh kiện, đường xử lý, người mua mới. Dọn câu dài và giữ cặp nhãn ở những lần đổi góc nhìn.
