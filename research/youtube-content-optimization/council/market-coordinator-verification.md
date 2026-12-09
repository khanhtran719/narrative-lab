# Kiểm tra coordinator — market evidence

Ngày09/12/2026. Đây là self-review artifact và đọc lại có mục tiêu, không một reviewer độc lập thứ hai cho toàn30 nguồn. [Receipt máy](market-coordinator-verification.json) đối chiếu SHA/ranges với export local; ranges khớp không chứng minh chất lượng đọc. Raw transcripts không commit.

## Errata dùng thay các trạng thái lỗi

- Report group1 còn câu đầu “chỉ CONTENT01” và các placeholder “chưa đọc” trùng trước02–05. Receipt cuối và các hồ sơ FULL xác nhận01–05;06–10 được reader1b đọc. Không tính placeholder là kết luận hiện hành.
- Report group3 và receipt nói4 timelines/C1, nhưng artifact chỉ có21/24/28. Không chấp nhận tự chứng nhận ấy. Fresh reader25 bổ sung artifact riêng; kết quả riêng có authority cho25.
- Report group1b phần đầu nói07 cắt giữa câu; phần cuối/receipt nói hoàn chỉnh. Coordinator đọc trực tiếp L745–759: câu chờ xe đến bến kết ở25:33, duration25:36 theo watch. **Export cuối trọn câu**; không kết luận có thêm nội dung AV hay không. Timestamp+line cho bố mẹ góp vốn là6:02 trở đi L192+, không L100–155 như một locator trong report; dùng phần cơ chế L183–247.
- Report group1b dùng L521–622 cho ending10: khoảng đó quá rộng. Ending cuộc gọi đúng L617–622,20:30–20:43; định mức18 so17 làL611–614,20:17–20:23. Coordinator đã đọc trực tiếp.
- Report group3b viết ví dụ15 triệu/tháng thành4,5 tỷ/**năm**. **Sai đơn vị trong bản tóm tắt**, không phải phát biểu gốc: SOURCE27 L361–379,11:33–12:11 nói15×12=180 triệu/năm;180×25=4,5 tỷ **vốn mục tiêu lý thuyết**, không thu nhập năm. Coordinator đối chiếu trực tiếp và tính lại. Không đánh giá tính phù hợp quy tắc4% ở đây; đây chỉ là kiểm không bóp méo điều nguồn nói.
- “FULL” nghĩa đã đọc toàn export, không toàn video. Nguồn22 caption đến11:56 trong video13:35;28 đến43:03 trong43:37.

**Đính chính hiện hành RT-03:** mốc11:56 trong câu lịch sử ở trên được thay bằng13:24 (804s) theo bảng case hiện hành. Với duration815s, khoảng từ lúc bắt đầu caption cuối tới cuối video là11s. Xem [đính chính07](../market-research/07-deep-dive-case-studies.md). Không xác minh lại caption/audio gốc trong audit này. Không bịa đoạn thiếu. Nguồn khác có khoảng caption thiếu/nhảy; không suy montage/âm nhạc.

## Kiểm kết luận và giới hạn

C1/I đang bị các reader dùng hơi khác nhau: có người đo sắc thái/giới hạn claim, người khác xem đạo đức nhân vật; E đôi lúc phạt thiếu oracle dù chỉ đánh giá trình bày cơ chế. Không sửa điểm sau biết performance để hòa kết quả. Đưa thành finding calibration, giữ candidate EXPERIMENTAL. Không dùng điểm để gán chất lượng đạo đức tác giả hoặc tính đúng ngành.

Có 209 video và 67 ID kênh từ search/watch. 55 watch snapshots bao phủ 13 ID kênh; toàn bộ 55 hàng khớp channel_id/views khi join bằng video_id. Registry lịch sử ghi 11 WATCH_CANONICAL_ID và 56 PUBLIC_SEARCH_CHANNEL_ENDPOINT; trong 56 có hai ID cũng được watch snapshot bao phủ. Nhãn nguồn của registry không phải số kênh đã được đối chiếu watchpage. 11 subscriber displays là phép đếm khác. Channel collaboration được chuẩn hóa bằng watch ID khi có; search display gốc được giữ. Outperform/underperform chỉ nhãn tương đối năm cặp có confounds. Không có human listener, comment coding, thumbnail/video/audio viewing hay Studio. Benchmark là đủ rộng để sinh thử nghiệm văn bản, chưa đủ xác nhận hiệu quả YouTube.
