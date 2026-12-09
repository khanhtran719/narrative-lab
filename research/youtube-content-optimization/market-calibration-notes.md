# Ghi chú calibration thị trường — C1

**Ngày:** 09/12/2026 · **Nguồn:** đúng 12 timeline/C1 case được preregister; điểm không được chấm lại. Bảng đầy đủ, metadata và từng report locator nằm trong [market-c1-comparison.csv](market-c1-comparison.csv); audit giải thích cách đọc trong [26](scoring-framework/26-existing-scoring-system-audit.md).

## Phạm vi kết quả

- C1 là vector Q/C/O/E/P/I, thang 0–4, trạng thái **EXPERIMENTAL**. Mỗi raw report là một người đọc; không có agreement estimate. Đây không phải retention/CTR score.
- Có 11 vector sáu chiều; CONTENT-25 có E=NE do hồi tưởng hài, không phải điểm 0. Mean sáu chiều chỉ dùng cho 11 case đủ coverage. Mean 5D Q/C/O/P/I trên 12 case là phép mô tả phụ, không là C1 total.
- Preregister split giữ nguyên: development 8 (01/02/04/10/11/14/16/18), holdout 4 (21/24/25/28). Holdout dị thể, nhỏ, không dùng để sửa tiêu chí.
- Public views/age/VPD là snapshot 09/12/2026 ghép theo `video_id`; tuổi ngày và VPD denominator được giữ nguyên. VPD = views tích lũy / ngày lịch từ ngày đăng đến snapshot; không phải fixed-window velocity. Likes/comments và nhiều subscriber displays là UNKNOWN ở một số case.

## Mô tả và đối chiếu

Trong 11 vector đủ coverage, mean sáu chiều 3.42/4 development (n=8) và 3.28/4 holdout (n=3; CONTENT-25 loại khỏi phép tính vì E-NE). Khoảng chung 2.83–3.67. Khi dùng năm chiều chung cho 12 case, mean 3.35 development và 3.15 holdout, khoảng 2.80–3.60. Đây là điểm gộp mô tả trên anchors ordinal có ties, không phải thước đo định chuẩn hay nhóm holdout xác nhận.

Spearman theo thứ hạng giữa mean sáu chiều của n=11 và VPD là khoảng 0.16; với views tích lũy là −0.13. Trên năm chiều chung, n=12, các hệ số lần lượt khoảng −0.21 và −0.40; loại CONTENT-25, n=11, lần lượt 0.00 và −0.23. Không tính p-value/CI. Tuổi video từ 1 đến 3,905 ngày, channel, genre, topic và phân phối khác nhau; sample không hỗ trợ performance claim. CONTENT-25 là outlier rõ về tuổi và cumulative views, nên hệ số views thay đổi khi loại nó.

Doubling lần lượt một chiều (chuẩn hóa tổng trọng số) trong 11 vector đủ coverage làm thứ hạng/association biến động; ρ với VPD nằm khoảng 0.01–0.33 so với 0.16 ở trọng số đều. Không chọn chiều nào hoặc bộ trọng số nào từ kết quả thăm dò này. Không thay đổi C1.

## Đọc thị trường và calibration findings

**Market discrimination / holdout validity: NOT_ESTIMABLE.** Chưa có gold standard chất lượng, listener outcomes, impression/CTR/retention, nhiều scorer độc lập, hoặc cohort đủ cân bằng để xác nhận C1 phân biệt “video tốt” hay hiệu suất. Các con số trên chỉ biểu thị sự phân tán của đánh giá hiện hữu và tương quan mô tả.

Các locator trọng yếu:

- CONTENT-01 Q=3, C=4, O=3, E=4, P=4, I=4: `content-group-1.md:L36-L47`; 31 views/1 ngày, nên chưa thể dùng tuổi ngắn để gọi thành công/thất bại.
- CONTENT-02 Q=4/C=4/O=3/E=4/P=4/I=3: `content-group-1.md:L80-L91`; lời hứa và payoff rõ trong reader interpretation, nhưng con số kinh tế vẫn là SOURCE chưa kiểm.
- CONTENT-04 Q=4/C=4/O=3/E=4/P=3/I=3: `content-group-1.md:L140-L150`; có cashflow/trade-off cụ thể; mật độ và phép tính chưa có oracle độc lập.
- CONTENT-10 Q=3/C=4/O=3/E=4/P=3/I=3: `content-group-1b.md:L89-L100`; E mạnh theo mô tả cơ chế nhưng thu nhập/các claim vẫn chưa kiểm; O cũng nhắc transcript khuyết một đoạn.
- CONTENT-11 vector 4/3/3/3/3/3, `content-group-2.md:L216`; CONTENT-14 3/3/3/3/3/3, `L81`. Trùng điểm không tạo phân biệt mạnh; cả hai là checklist decline, không cùng tuổi/topic hẹp.
- CONTENT-16 vector 4/4/3/4/3/2, `content-group-2.md:L126`; CONTENT-18 3/4/3/4/4/4, `L171`. Nội dung economic-mechanism phong phú không xác minh số liệu ngoài transcript; C1-I/E cần ranh giới rõ.
- CONTENT-21 vector 3/3/2/3/3/3, `content-group-3.md:L33`; CONTENT-24 4/4/4/3/4/2, `L84`. Case 24 có 13 views ở tuổi 148 ngày dù 5D=3.6; premise/format và audience demand chưa kiểm, nên không gọi script dở từ views.
- CONTENT-25 vector 3/2/3/NE/3/3, `content-25-timeline.md:L19-L21`; đây là bằng chứng C1 phải giữ NE cho dimension không phù hợp genre.
- CONTENT-28 vector 4/4/3/4/3/3, `content-group-3.md:L147`; transcript cuối dang dở theo report, nên payoff scope bị giới hạn.

**C1-I inconsistency:** raw reports dùng tiêu điểm không đồng nhất: tự giới hạn trải nghiệm (21), khái quát hóa nhóm người và tình huống giả định (24), cân bằng tiếng nói/claim (28), và trình bày không xác thực sự kiện (01). Đó là identity/representation, scope/accuracy và ethical fairness khác nhau; cần lưu riêng finding/counterevidence thay vì “chuẩn hóa” điểm hồi cứu.

**C1-E inconsistency:** một số counterevidence lấy thiếu sổ liệu/oracle làm hạn chế E, mặc dù C1 chỉ đọc văn bản. Ví dụ 01/02/04/10 mô tả cơ chế cụ thể và đồng thời nói con số chưa được kiểm. Cần tách `mechanism represented in script` khỏi `economic claim verified against source/model`.

**C1-O/listening:** signposting, timeline, mật độ số trên transcript là observable text; khả năng nghe dễ theo là hypothesis khi chưa nghe audio/test listener. Caption lỗi không tự quy cho lời dẫn tác giả.

## Hạn chế provenance

Timeline là transcript-only; không phải 12 lần xem/nghe video đầy đủ. CONTENT-25 timeline có receipt riêng vì report gốc thiếu artifact. Coordinator verification là self-review và ghi các errata; không phải independent re-review toàn bộ corpus. Không có audience data, Studio analytics, comments coding hoặc web/new sources trong audit này. Không suy nhu cầu từ views và không gọi quy trình double-blind.
