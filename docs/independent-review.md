# Rà soát độc lập — EXP-001 và CASE-001

Người rà soát: reviewer độc lập được giao việc. Ngày rà soát: 2026-11-29. Đây là rà soát artifact, không phải đánh giá mù EXP-001.

## EXP-001

Xem [evaluation](../experiments/EXP-001/evaluation.md) để biết điểm rubric tám chiều, locator theo đoạn, cổng lỗi nghiêm trọng, phép tính độc lập, kết luận H1/H2, yếu tố gây nhiễu và khuyến nghị.

Tóm tắt: hai kịch bản đã rà soát không có lỗi nghiêm trọng được xác nhận và cùng đạt 70,00/100 theo rubric v0.1. Cặp đơn này không ủng hộ H1 (nhân quả và chân thực/nhất quán cùng 75); H2 được duy trì (viết và cấu trúc cùng 75). Đây là hòa điểm theo rubric, không chứng minh hai phương pháp tương đương hay có tác động lên khán giả. Kịch bản không bị chỉnh sửa; khuyến nghị giữ nguyên snapshot A/B đã khóa.

## CASE-001: phạm vi và bằng chứng đã lấy mẫu

Đã đọc `research/corpus/CASE-001/{analysis.md,claims.md,metadata.yaml,narrative-map.yaml,provenance.md}` và `patterns/CASE-001-candidates.md`. Đối chiếu một số locator trực tiếp với `KinhTeQuanPho.Script.csv` do người dùng cung cấp, lưu tại máy; chỉ đọc, không sao chép raw. Đây là **kiểm tra mẫu**, không phải rà soát toàn bộ từng dòng, claim, mục trong narrative map hay pattern candidate.

Các đoạn nguồn đã lấy mẫu gồm phần mở và quy tắc xương/số bát (Index 1–27), chẩn đoán quán suy giảm (40–64), điều tra lượng khách (80–100), vốn gia đình (109–116), callback công thức (205–210), giá vốn/điểm hòa vốn (350–367), kết quả tháng/callback (409–428), giá và lượng bán (609–624), cùng bối cảnh vốn và kết thúc (731–769). CSV có 769 dòng nội dung; SHA-256 là `d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af`, khớp hash trong metadata. Nhìn chung, nội dung ở các locator đã lấy mẫu phù hợp với hàng được trích dẫn và Start/End tại Index tương ứng.

### Finding vật chất và trạng thái

- **Lỗi locator C08 (coordinator đã báo trong lúc review; reviewer xác nhận trực tiếp ở revision ban đầu):** claims table khi đó ghi `00:27:41–00:27:24` cho Index 731–746, khoảng thời gian bị đảo ngược. Index 731 bắt đầu 00:26:42.229 và Index 746 kết thúc 00:27:22.269; các dòng này có bối cảnh vốn ban đầu 265 triệu/143 triệu lương cơ hội. Đây là lỗi truy vết, không phải bằng chứng phép tính nền sai. Revision cuối đã sửa thành `00:26:42.229–00:27:22.269`; reviewer kiểm lại với CSV và xác nhận đúng.
- **Phạm vi locator C09 (coordinator đã báo trong lúc review; reviewer xác nhận trực tiếp ở revision ban đầu):** Index 731–769 kéo dài từ 00:26:42.229 đến 00:28:11.709, nhưng range cũ chỉ bao phủ phần kết về sau và bỏ ngữ cảnh vốn ban đầu có trong claim. Revision cuối đã sửa thành `00:26:42.229–00:28:11.709`; reviewer kiểm lại với CSV và xác nhận đúng.
- Các ví dụ khác trong mẫu được hỗ trợ tại hàng được dẫn: 1kg/ước tính 10 bát (21–27); lượng xương giảm và lời mời sang quán (40–64); quan sát đếm khách năm buổi (80–100); vốn 90 + 175 triệu (109–116); callback 8kg (420–428); và lượng bán nêu là 140 xuống 115/ngày sau đổi giá (609–624). Chúng chỉ xác nhận các quan sát đã lấy mẫu.

### Báo cáo bổ sung từ coordinator

Các vấn đề sau được coordinator báo, không phải phát hiện độc lập của reviewer trong lượt lấy mẫu này. Reviewer đã kiểm lại ở revision cuối:

- Metadata cũ ghi encoding có BOM nhưng byte thực tế không có BOM. Bản hiện tại ghi UTF-8 without BOM, khớp kiểm tra byte.
- Analysis cũ mô tả Act III dừng ở Index 678, bỏ khoảng 679–717 trước coda Index 718; câu pacing cộng dải thành “4 + 24 + 2” chưa khớp. Bản hiện tại phủ Index 429–717 cho Act III, Index 718–769 cho coda, và ghi phần mô phỏng chính khoảng 22 phút; các Index đầu/cuối được lấy mẫu khớp timestamp CSV. Mốc mô tả vẫn là phân bố subtitle, không phải runtime media.

Reviewer đã kiểm tra lại các phần được nêu trong revision cuối với metadata và CSV. Không quy phát hiện ban đầu của coordinator thành phát hiện độc lập.

### Được nguồn nói vs. đã xác minh; phạm vi và quyền

- Nhìn chung dossier xem nội dung transcript là điều nguồn nói, tách `INTERPRETATION`/`HYPOTHESIS` của analyst và ghi phép tính là kiểm tra nội bộ. Phép tính không xác nhận đầu vào đúng ngoài đời.
- Metadata và provenance công khai đúng giới hạn: chưa xác minh độc lập trang YouTube, tác giả/kênh, ngày phát hành, thời lượng hay độ khớp transcript với video; nguồn gốc và quyền tái phân phối transcript chưa rõ. Người dùng cung cấp nguồn và file được giữ cục bộ. Điều này không phải quyền tái xuất bản hay phân phối lại.
- Ghi chú số học có điều kiện và các mục fact-check còn mở về luật, giá thị trường, báo cáo ngành, thuế là ranh giới bằng chứng phù hợp. Không có đoạn nguồn nào trong mẫu xác lập các claim bên ngoài đó là sự thật.
- Pattern candidate được ghi là candidate/giả thuyết, có phản ví dụ và trạng thái tác động khán giả thấp/chưa đo. Mẫu này không rà mọi hàng được dẫn trong sáu pattern, nên không tuyên bố tất cả locator đã được xác thực.

### Nhãn bằng chứng

Dùng các nhãn chuẩn trong scope: `SOURCE`, `INTERPRETATION`, `HYPOTHESIS`, `VERIFIED`, `SIMULATION`. Provenance của revision cuối ghi rõ `OBS-SOURCE` là alias của `SOURCE`; nhãn này nghĩa là “nguồn nói như vậy”, không phải mệnh đề đã được xác minh độc lập. `VERIFIED-ARITHMETIC` là alias hẹp của `VERIFIED` cho phép tính từ đầu vào đã nêu; `EXTERNAL-VERIFIED` được xác định là subtype có phạm vi của `VERIFIED` khi nguồn sơ cấp độc lập hỗ trợ đúng mệnh đề. Các trường hợp cần nêu oracle và phạm vi. Giá trị hư cấu của case được phân loại dưới `SIMULATION`.

## Trạng thái đóng review

Các lỗi locator C08/C09 và các vấn đề metadata/coverage được coordinator báo đã được sửa; reviewer đã kiểm tra lại các Index biên mẫu với CSV và không thấy lệch. Analyst báo đã đối chiếu 117 cặp locator, không mismatch; đây là xác nhận của analyst, không phải lượt rà toàn bộ độc lập của reviewer. Bộ nhãn hiện đã ánh xạ các alias/subtype về năm nhãn chuẩn. Không sao chép CSV vào tài liệu review và không commit.
