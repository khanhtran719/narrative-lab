# EXP-001 — frozen common input packet v1.0

Freeze: 2026-11-29; packet này được viết trước hai output. Mục đích: cùng research và cùng thế giới mô phỏng, không phải báo cáo khả thi kinh doanh. Đối tượng: người Việt không chuyên, muốn hiểu vì sao doanh thu không phải lợi nhuận. Phạm vi: một tháng 30 ngày, tiệm nhận giặt+sấy tại khu dân cư hư cấu. Không địa danh/doanh nghiệp thật. Kịch bản lời dẫn 560–650 đơn vị tách bằng whitespace, mục tiêu 4–5 phút chưa được đọc đo. Điểm nhìn chung: ngôi hai, người đọc đóng vai Linh; câu hỏi chung: tiệm đông việc có đủ trả công và giữ dự phòng không? Không storyboard/camera/sound cues.

## Factual boundaries

F1: Loại thiết bị cần phù hợp loại cơ sở/khối lượng/loại đồ; không nhập laundromat tự phục vụ với industrial laundry [LS-01](../../research/sources/exp-001-sources.md).
F2: Hướng dẫn ENERGY STAR nêu vắt phù hợp có thể giảm độ ẩm còn lại và thời gian sấy; không bảo đảm chu kỳ cố định hay khoản tiết kiệm cho tiệm này [LS-02](../../research/sources/exp-001-sources.md).
F3: Vận hành/bảo trì là trách nhiệm cần làm rõ khi mua/thuê thiết bị [LS-03](../../research/sources/exp-001-sources.md).

Các nguồn Mỹ chỉ hỗ trợ định tính; không phải dữ liệu thị trường Việt Nam. Tác giả chỉ được dùng F1–F3 và assumptions dưới đây; không browse hoặc thêm factual claims. Cả hai phải nói rõ ngay đầu: tình huống và toàn bộ số liệu kinh doanh là giả định.

## SIMULATION — thế giới và số liệu, cùng cho A/B

| ID | Assumption | Giá trị/quy tắc |
|---|---|---|
| S1 | Chủ tiệm | Linh, tự vận hành; mục tiêu trả công cho mình và giữ quỹ dự phòng; không nhân viên khác |
| S2 | Đơn vị bán | Một đơn ≤5kg, một chu kỳ giặt và một chu kỳ sấy, không ghép đơn; thanh toán ngay; không công nợ/tồn đơn |
| S3 | Máy/capacity | 2 máy giặt + 2 máy sấy; mở 10h/ngày; chu kỳ giả định giặt 45 phút, sấy 60 phút. Giới hạn thực dụng sau handling là 16 đơn/ngày thường, 8 khi còn 1 máy sấy. Là capacity assumption, chưa phải lịch máy đã đo |
| S4 | Demand | Bình thường 12 đơn/ngày đều 30 ngày. Đơn vượt capacity được từ chối và mất, không dồn sang hôm sau |
| S5 | Giá/biến phí | 60.000đ/đơn; biến phí gộp điện/nước/chất giặt/bao gói 20.000đ/đơn. Không có chi phí biến đổi khác trong mô hình |
| S6 | Fixed cash | 12.000.000đ/tháng: thuê 4m + tiền công chủ 6m + fixed khác 2m. 2m khác đã gộp chi phí thường xuyên cố định còn lại, không bao gồm repair sự cố |
| S7 | Vốn | Máy/lắp đặt 120m đã chi trước ngày 1, không vay; không tính lại capex vào tháng này. Tiền mặt đầu tháng còn 10m sau các khoản trước mở cửa |
| S8 | Accounting | Khấu hao giả định 2m/tháng ngoài fixed cash, không chi tiền lần nữa. Mọi số dư/lãi dưới đây trước thuế, chưa có dữ liệu thuế và chưa tính chi phí cơ hội vốn |
| S9 | Sự cố | Đầu ngày 11 một máy sấy hỏng; ngày 11–14 chỉ nhận 8/12 đơn mỗi ngày. Repair trả ngay 1.2m; máy hoạt động lại đầu ngày 15. Không bồi thường; công suất/demand/biến phí còn lại không đổi |
| S10 | Phương án giá | Chỉ là counterfactual tháng không sự cố: nếu giảm xuống 50.000đ, demand giả định lên 14/ngày, vẫn dưới cap16, biến phí20k, fixed12m. Không cộng nhánh này vào tháng sự cố; không giả định demand tăng là fact |
| S11 | Quyết định chung | Linh không giảm giá trong tháng; sửa máy, giữ giới hạn nhận để không hứa giao quá năng lực. Không mua máy mới/tăng vay/đổi công nghệ giữa tháng |
| S12 | Hư cấu cho phép | Câu nói, đồ vật, cảm xúc, cảnh sinh hoạt nhỏ; không thêm số liệu, causal shock hoặc claim thị trường. Không dùng guarantee thành công |

## Oracle — phép tính kiểm độc lập, không là observed outcome

Đơn vị tiền trong bảng: triệu đồng. Cả A và B cần truyền tải các mốc chính, không nhất thiết đọc toàn bảng.

| Mục | Công thức | Kết quả |
|---|---|---:|
| Baseline số đơn | 12 × 30 | 360 |
| Baseline doanh thu | 360 × .06 | 21.60 |
| Biến phí | 360 × .02 | 7.20 |
| Contribution | 360 × (.06−.02) | 14.40 |
| Cash surplus trước thuế | 14.40−12 | 2.40 |
| Accounting surplus trước thuế | 2.40−2 | .40 |
| Cash break-even | 12/.04 | 300 đơn/tháng = 10/ngày |
| Accounting break-even | (12+2)/.04 | 350 đơn/tháng ≈11.67/ngày |
| Mất đơn trong sự cố | (12−8) × 4 | 16 |
| Tháng sự cố | 360−16 | 344 đơn |
| Revenue / variable | 344 × .06 / 344 × .02 | 20.64 / 6.88 |
| Lost contribution | 16 × .04 | .64 |
| Cash surplus sự cố | 344 × .04−12−1.2 | .56 |
| Accounting surplus sự cố | .56−2 | −1.44 |
| Tiền cuối tháng | 10+.56 | 10.56 |
| Discount counterfactual | 14×30×(.05−.02)−12 | .60 cash; −1.40 accounting |

Cần có trong lời dẫn: nhãn simulation, giá/chi phí/đơn vị; lý do chủ tiệm cân nhắc giảm giá; so sánh 2.4m với .6m trong nhánh không sự cố; thất thoát16 đơn và repair1.2m dẫn cash .56m, accounting −1.44m; motivation và ending thừa nhận chưa kiểm market. Nguồn định tính có thể ghi ở hồ sơ thay vì đọc citation. Không khẳng định F2 cho phép tự giảm thời gian sấy trong simulation.
