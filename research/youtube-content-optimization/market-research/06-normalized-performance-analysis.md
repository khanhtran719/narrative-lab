# 06 — So sánh hiệu suất công khai có giới hạn

**OBSERVED PATTERN:** số views tích lũy khác nhau trong cùng kênh dù độ dài và tuổi tương đối gần. Đây chưa là causal effect của kịch bản. Snapshot 09/12/2026; tuổi = ngày thu thập ICT − ngày xuất bản ICT. Proxy VPD = public views / số ngày lịch đã qua, không phải tốc độ views ở một cửa sổ 24h. Video cùng ngày không tính. Chi tiết: [55 watch snapshots](../datasets/public-watch-observations.json), [pairs CSV](../datasets/matched-performance-pairs.csv).

|Pair|Nhóm tương đối thấp / cao (video ID)|Views thấp / cao|Tuổi ngày|Duration giây|Tỷ số VPD cao/thấp|
|---|---|---:|---:|---:|---:|
|PAIR-01|ge90hRJDGzw / IsT1Wy0em20|67,084 / 123,016|25 / 23|1455 / 1536|1.993|
|PAIR-02|lnfxFwjj3Es / llS__O_o8z4|36,687 / 127,674|19 / 21|1426 / 1275|3.149|
|PAIR-03|UVMJtG8cmmE / lnfxFwjj3Es|10,588 / 36,687|16 / 19|1246 / 1426|2.918|
|PAIR-04|D0rfVhItnXM / 3fOQMwBfH8E|291,246 / 376,864|398 / 489|681 / 693|1.053|
|PAIR-05|BZf5GHsADtY / oZuz9AHe9JA|828,868 / 854,011|759 / 773|2158 / 1792|1.012|

PAIR01–03 cùng Chuyện Lợi, nguồn06–10/04; PAIR04 cùng Company Man; PAIR05 cùng Modern MBA. Cặp chọn sau retrieval để tăng tính tương đồng, không preregistered causal test. Nội dung đều kinh tế nhưng **không topic-matched hoàn toàn**: nhà thầu/xe khách, ngoại tệ/xổ số, môi giới/ngoại tệ, thương hiệu khác nhau, barber/kem. Pair04 tuổi398/489 ngày khá lệch; pair05 duration2158/1792 giây khác20%. Hai nguồn trong pair không độc lập với các pair khác (ngoại tệ dùng hai lần). Không tính p-value từ năm cặp.

Trong subset cùng Chuyện Lợi gồm cà phê, nhà thầu, xe khách, xổ số, ngoại tệ (5 video, tuổi19–27 ngày, duration1275–1536s), median VPD = **4,570.11 views/ngày lịch**. Đây là median **subset được chọn**, không median toàn kênh. Không xếp hạng9 video bằng một ngưỡng được chọn sau nhìn kết quả. Views/subscriber chưa có đủ count đồng thời; engagement proxies thiếu likes/comments; giữ NOT_RUN.

Nhóm lower/higher trong bảng là câu trả lời thăm dò cho outperform/underperform có đối chiếu, không verdict chất lượng: traffic source, impressions, thumbnail, distribution, nhu cầu từng chủ đề và lịch đăng còn confound. Để đạt matched groups mạnh hơn cần cohort có cửa sổ tuổi chung, cùng topic, đủ videos trong mỗi kênh, metadata đồng thời và Studio. Kênh mới Đời Thừa không tham gia xếp hạng thấp/cao với kênh lớn.

Counterevidence: CONTENT10 có cơ chế chia phí, agency và payoff cụ thể (1:28–3:00;14:21–20:43) dù VPD thấp trong mẫu. CONTENT24 13 views không được gọi là script yếu từ số này; đọc của nhóm3 cho Q/C/O/P cao nhưng I thấp hơn vì khái quát hóa. Một observation tương phản không xác nhận rubric tốt/xấu; nó chặn tuyên bố điểm text bảo đảm views.
