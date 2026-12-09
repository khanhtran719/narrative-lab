# 18 — Bản đồ ba bản v2

24 segment theo 7/8/9 cảnh, mỗi hàng có chức năng, thông tin mới, hành động, insight, cảm xúc, conflict, loop, risk/load/lặp/phụ thuộc hình và can thiệp. [CSV](../datasets/retention-risk-segments.csv). Locator gắn baseline v2 đã khóa; không áp dụng tự động cho B/C.

Thời gian là số đơn vị cách trắng/175 phút; loại headings/disclosure. Cột cuối cộng 10–25% nghỉ, không thời lượng đo. Nếu đọc disclosure trước, thêm khoảng 10–11 giây lời và nghỉ. [Bốn cửa sổ opening](../datasets/opening-windows.csv) tách 0–15/15–30/30–60/60–120 giây; ranh có thể nằm giữa dòng. Không khẳng định người nghe thực nhận thông tin đúng những giây ấy.

- 001: risk tập trung C5 khi phép tính máy xay có thể lấn lựa chọn đôi giày, C6 khi nhánh môi trường chen sát xuất hàng. C1 đã có nghịch lý. FR-001-01/02 là điểm thử; giữ giới hạn không phải mọi hàng hoàn đều bán lại/tái chế.
- 002: C2 giữ clock chờ qua nền; C7 nhiều loại tiền đúng nghĩa nhưng có nguy cơ nghe lẫn. C5 bàn cờ thể hiện cash vẫn chưa về, không là filler mặc định. FR-002-02 là probe, không lỗi số liệu.
- 003: C1 cần định hướng nhiều mốc; C7 phải phân biệt bản khách duyệt/bản chưa gửi. C8 có tradeoff cụ thể, C9 trả tên và phần cá. Không ép đỉnh cảm xúc ở mỗi cảnh.

Năm bản đồ SVG dùng ô theo cảnh, không đường cong retention: [tension](../visualizations/narrative-tension.svg), [density](../visualizations/information-density.svg), [emotion](../visualizations/emotional-progression.svg), [economic insight](../visualizations/economic-insight.svg), [risk](../visualizations/attention-risk.svg). Mọi ô là HYPOTHESIS/INTERPRETATION; không scale thành phần trăm audience. Đối chiếu benchmark ở bảng dưới; không dùng metadata để suy cấu trúc.

## So chức năng với timeline benchmark

|Vùng script|Benchmark cụ thể|Giống/khác và điều có thể thử|
|---|---|---|
|001 C4–C6, lựa chọn đầu ra|CONTENT10 1:28–3:00/16:11–19:17 và CONTENT02 2:22–6:10|Điều kiện kinh tế làm thay lựa chọn.001 là điều tra vật, không cần hành trình mở doanh nghiệp; thử hiện điều kiện dừng chờ, không thêm bi kịch.|
|002 C2–C4, nền trước hạn Hương|CONTENT04 4:41–13:10 chuẩn bị trước khách;CONTENT11 0:07–1:28 lời hứa rõ rồi giải thích|Cả hai có lý do cho nền, nhưng không có retention để quyết đoạn nào dài. Thử nêu hạn thứ hai sớm và giữ năng lực/tủ.|
|002 C7 nhiều loại tiền|CONTENT18 24:43–29:43 và CONTENT10 19:17–20:43|Số liệu có payoff nhưng dễ lẫn doanh thu/biên/thu nhập. Thử chia nhịp và hỏi nhớ, không bớt khoản nghĩa vụ để nhẹ tai.|
|003 C1 nhiều năm và C9 kết lặng|CONTENT29 5:03–6:55/21:29–24:07/1:42:32–1:46:59;CONTENT01 17:51–21:47|Quan hệ và quyền chọn làm payoff, không cần twist. Chỉ so chức năng; độ dài/format podcast khác. Thử neo năm thay ép tuyến tính hoặc tóm bài học.|

[Case index và timeline](../market-research/07-deep-dive-case-studies.md) cung cấp locators/giới hạn. Không có bản đồ tension benchmark được đo bằng cùng thang nên không chồng đồ thị hoặc lấy trung bình khác genre.

## Kiểm artifact hình

Năm SVG parse XML thành công;24 ô cảnh/map khớp24 dòng segment, nhãn nói rõ HYPOTHESIS và không retention. Xem ảnh trực tiếp bằng image viewer không hỗ trợ SVG; trình duyệt chặn file URL theo policy. **Visual inspection NOT_RUN**, không coi kiểm XML là kiểm ảnh hiển thị. Không cần thay đổi quyền hoặc mở dịch vụ để vượt giới hạn này.
