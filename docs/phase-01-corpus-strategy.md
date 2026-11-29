# Phase 01 — chiến lược mở rộng corpus

**Phạm vi:** tiếp nhận bốn văn bản mới để reverse-engineer cấu trúc, nhân vật/hệ thống, đoạn quan trọng và lựa chọn ngôn ngữ. Đây là mẫu khám phá có chủ đích, không phải mẫu đại diện hay khung kể chuyện đã được chứng minh.

## Câu hỏi nghiên cứu

Các văn bản kinh tế/đời sống nghề nghiệp tổ chức kiến thức thành câu hỏi, lựa chọn và hệ quả ra sao? Cụ thể, chúng dùng thế nào các ví dụ, mô hình/số liệu, chuỗi nhân quả, nhân vật, xung đột lợi ích, nhịp chương và ngôn ngữ để khiến một vấn đề hệ thống có thể theo dõi? Các claim nào chỉ là lời nguồn, claim nào có thể kiểm tra độc lập, và đâu là giới hạn của hình thức đó?

## Quy tắc nhận case

1. Ưu tiên văn bản toàn phần có provenance truy vết được. File người dùng cung cấp là nguồn văn bản để phân tích theo task, nhưng không tự xác lập publisher, danh tính, quyền tái phân phối hay độ chính xác bản chép.
2. Ghi đúng loại tác phẩm và nguồn: video giải thích chuyển thể, video phân tích mô hình kinh doanh, radio documentary transcript, hoặc bài viết ngôi thứ nhất không được đổi nhãn thành transcript/script khác.
3. Đọc toàn văn trước phân tích. CSV có timestamp/Index thì giữ locator cả Index và thời gian; phân biệt các dòng chồng lấn, không cộng thời lượng chồng lấn thành duration.
4. Tách `SOURCE`, `INTERPRETATION`, `HYPOTHESIS`, `VERIFIED`, `SIMULATION`. Nguồn nói X không xác minh X; con số simulation không phải dữ liệu thị trường.
5. Mọi finding quan trọng phải truy về case/source ID và locator cụ thể; ghi counterevidence, phạm vi và hạn chế.
6. Không suy ý định người làm, retention, phản ứng khán giả, hình ảnh/dựng/camera/âm thanh từ transcript. Với CASE-004 transcript radio, cũng không phân tích âm thanh chỉ từ phần chữ.
7. Không chuẩn hóa pattern/skill từ bốn case; chưa có kết luận hiệu quả phổ quát.

## Mẫu và logic chọn

| Case | Tác phẩm/hình thức | Giá trị so sánh | Ranh giới |
|---|---|---|---|
| CASE-002 | “Chủ nghĩa tư bản phá hoại xã hội như thế nào?” — video giải thích kinh tế/chính trị tiếng Việt; người dùng cung cấp CSV timestamp | Ba học thuyết, ví dụ tương tự, tổng hợp thành mô hình và dự báo | Nguồn video được metadata tìm kiếm khớp Mèo Giải Thích; mô tả nói chuyển thể từ Predictive History. Không coi là tác giả/luận điểm nguyên gốc; claim cần fact-check riêng |
| CASE-003 | “Vì sao lẩu băng chuyền đang dần biến mất?” — video phân tích mô hình kinh doanh tiếng Việt; người dùng cung cấp CSV timestamp | Giải thích proposition bằng hành trình dịch vụ, friction, unit economics giả định, sensitivity và kết luận có điều kiện | Người dùng cho mapping kênh Ếch Biết Tuốt theo thứ tự; exact video URL/creator alignment chưa được xác nhận độc lập. Transcript và số liệu không được coi là VERIFIED |
| CASE-004 | “129 Cars,” This American Life 513 — radio documentary; transcript chính thức | Quan sát nhiều nhân vật, incentive cliff, vận hành hỗn độn và mốc quota; đối chứng với hai video giải thích | Bản transcript hiện trên trang là rerun 2025, phần lời nêu reporting tháng10; năm2013 suy từ episode gốc, chưa xác nhận riêng; transcript có thể lỗi và chưa đối chiếu audio |
| CASE-005 | “Tôi làm gì đằng sau ống kính?” — hồi thuật nghề video producer, bài viết ngôi thứ nhất | So sánh cách kể hành trình nghề với giải thích hệ thống và documentary | Một bài trong series Người Trong Muôn Nghề trên Spiderum; tự thuật/market claim chưa xác minh; bài viết không phải transcript |

## Tìm kiếm, quyền và cổng sau

Trong lượt tìm 2026-11-29, các trang SBS/Vietcetera/5W1H chỉ mở được metadata/giới thiệu; một transcript CultureTalk ngắn không đủ độ sâu; aggregator transcript không đủ provenance. Vì vậy dùng hai file người dùng cung cấp, thêm một transcript podcast gốc và một bài nghề nghiệp có full text; không nới chuẩn để nhận case thứ năm. Ghi chi tiết truy vấn và access state tại [search log](../research/sources/phase-01-corpus-search.md).

Hai CSV là đầu vào người dùng cung cấp và đã được đọc cục bộ; quyền phân phối lại raw chưa được xác lập. Không đưa chúng vào commit/publish. Transcript This American Life và bài Spiderum được đọc trên publisher page; public access không tự động cấp quyền tái phân phối. Repo chỉ chứa metadata tối thiểu, phân tích và paraphrase nguyên gốc. Không lưu toàn văn nguồn.

Trước tổng hợp rộng hơn cần thêm creators/publishers Việt Nam độc lập, format khác và case phản ví dụ; xác minh identity/source alignment của CASE-003; đối chiếu CSV/video nếu được phép; fact-check các claim kinh tế/lịch sử trọng yếu bằng nguồn phù hợp. Mẫu hiện tại phù hợp cho phát hiện câu hỏi và cơ chế có thể kiểm tra, không đủ để khái quát về “AI scriptwriting” hay toàn ngành.
