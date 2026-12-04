# Comparative economics — proposal, chưa là standard

I COMPLETE ở cấp proposal và arithmetic simulation; chưa market calibration. Không có lời khuyên đầu tư hoặc tỷ suất đời thực. Kiểm đúng phép tính chỉ xác nhận consistency với giả định. Giá/luật/thuế thật cần S1/S4 kiểm theo locality/period của pilot tương lai.

## Định nghĩa và phạm vi

Ledger chỉ cần khi financial claims material. Personal/career phải phân gross/net income, kỳ trả, chi phí sống, tiết kiệm, nợ gốc/lãi, tài sản/liquidity, bảo hiểm/phúc lợi, người phụ thuộc; ghi giờ làm, học phí, thất nghiệp và thời gian chuyển nghề. Optionality không là net worth. Business phân vốn ban đầu, revenue, cash receipts, OPEX, working capital, receivables, nợ, lương chủ, distributions, reinvestment và exit value. Tài sản công ty không tự là tiền riêng.

Cùng đơn vị/kỳ/định nghĩa; ghi household size nếu khác. Không cộng vốn chủ lần nữa khi đã tính tài sản trừ nợ; valuation/unrealized gain không là tiền tiêu được. Real value năm gốc = nominal × CPI năm gốc / CPI năm hiện tại, dùng index cùng nguồn/phạm vi; chưa nhập CPI giả. Cộng tiết kiệm khác cộng lương. Cơ hội bỏ qua không là khoản thu chắc chắn. Không quy tình yêu/tự do/chăm sóc thành tiền để xếp hạng.

## EXP-PL-005 — hồ sơ số chung

SIMULATION, triệu đồng, một đơn trong60 ngày; chưa thuế/phí/lương/chi phí khác. Đây là tiền dành cho đơn, không toàn tài sản gia đình. An/Tú cùng60 đầu kỳ, giá100, vật tư70, giao ngày30, quyết toán ngày60. An nhận50 ngày0 rồi50 ngày60; Tú nhận10 ngày34 rồi90 ngày60. An trả vật tư70 ngày0; Tú trả40 ngày0 và30 ngày30. Cả hai biết trước quỹ gia đình có thể ứng tối đa10 không lãi4 ngày; chỉ Tú dùng. Quỹ là giả định tác giả, không sản phẩm tín dụng thực.

|Ngày|An: dòng tiền → cuối ngày|Tú: dòng tiền → cuối ngày|Nghĩa vụ|
|---|---|---|---|
|0|60+50−70 =40|60−40 =20|Tú còn trả30 vật tư; An còn phải giao đơn|
|30|40|20+10 ứng−30 =0|Tú nợ10; cả hai giao xong nhưng chưa thu hết|
|34|40|0+10 khách−10 trả quỹ =0|Tú nợ0, phải thu90|
|60|40+50 =90|0+90 =90|Surplus30 trước mọi chi phí khác|

Tú thiếu10 ngày30 trước financing; không được kể tự trả30 từ20. An có40 đệm.90 cuối kỳ chứa60 ban đầu;100 không là thu nhập,30 không là lợi nhuận ròng. Không suy An giỏi hơn: điều khoản cọc và execution có thể khác trong case thật.

## EXP-PL-010 — sensitivity nhỏ

Giữ giá100/vốn60. c = vật tư, f = chi phí chung trả trước quyết toán, d = phí tài trợ riêng Tú. An cuối =160−c−f; Tú cuối =160−c−f−d. Nếu f trả trước ngày30, thiếu vốn Tú =max(0,c+f−60). Quỹ10 chỉ đủ khi c+f≤70. Vượt ngưỡng cần quyết định khác, không tiếp tục như cũ.

|Scenario|c|f|d|An cuối|Tú cuối theo công thức|Bridge cần|Khả thi theo điều kiện khóa|
|---|---:|---:|---:|---:|---:|---:|---|
|S0 base|70|0|0|90|90|10|Đủ đúng10|
|S1 vật tư thấp|65|0|0|95|95|5|Đủ|
|S2 vật tư cao|75|0|0|85|85|15|Không đủ;85 của Tú chỉ có điều kiện, chưa đạt được|
|S3 chi phí chung|70|5|0|85|85|15|Không đủ; không lén cấp vốn|
|S4 phí bridge|70|0|1|90|89|10 trước phí|Giả phí trả cuối ngày60 sau tiền khách; khác base|

S5 đổi lịch nhận cọc của hai bên, giữ lịch vật tư: An phải trả70 ngày0 từ60, chỉ nhận10 ngày34; quỹ4 ngày không đủ bắc tới34. Tú60+50−40=70 ngày0,−30=40 ngày30,+50=90 ngày60. Exposure đảo, An không thực hiện được lịch cũ nếu chưa thương lượng lại. Lợi thế thanh khoản đi theo hợp đồng, không theo phẩm chất/tên người.

Không có winner về tiền cuối trong base. S4 tạo chênh1 có điều kiện; S2/S3/S5 làm lộ feasibility chứ không chỉ endpoint. Khoảng65–75/f5 là stress inputs minh bạch, chưa có nguồn để gọi phạm vi thị trường hợp lý.010 COMPLETE cho arithmetic probe, PARTIAL cho realistic sensitivity.

## Đưa số vào chuyện

Kể số khi nó đổi hành động:20 còn lại đối diện30 đến hạn; người phải hỏi ứng; ngày giao khác ngày thu. Note hậu trường giữ toàn lịch; lời dẫn giải thích phần nếu bỏ sẽ hiểu sai. Một câu exposition có thể tốt hơn ép nhân vật nói như kế toán. S4 hiện có là capability có thể tái dùng; chưa chạy production receipt cho probes R&D.

Khi viết full pilot, phải đưa lại các chi phí material: lương, hao hụt, thuế, chi phí vốn, household withdrawals, rủi ro không thu được. Không mang surplus30 thành lời hứa kinh doanh. Range/alternative scenario cần khi assumption có thể đổi kết luận; không bắt Monte Carlo.
