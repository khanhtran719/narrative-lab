# EXP-HUMAN-001 — v1.1

Revision trước collection sau review F01–F02: coding/dictionary/analysis v1.1 tách lỗi nhắc số khỏi hiểu loại/kỳ và khóa mẫu số theo target. Không có participant hoặc outcomes ở thời điểm sửa. Baseline scripts, allocation và audio specification giữ nguyên; tạo readiness freeze mới, không sửa packet review cũ.

**PROTOCOL_READY; COLLECTION_NOT_OPEN; EXECUTION_NOT_RUN.** H03/H04: B002 có giúp người nghe tự nhớ đúng bản chất và thời điểm 112/120/2 triệu, đồng thời giữ tự nhiên/cảm xúc không? Can thiệp chỉ ở C7, A L103–105 so B L103–107. [Baseline](../validation-baseline.json), [allocation](../allocation-plan.md), [coding](../comprehension-coding-guide.md), [analysis](../listening-analysis-plan.md).

## Thiết kế đã định trước

Between-subject,12 người nhóm B,6/nhánh. Mỗi người chỉ được cung cấp một audio toàn văn, một lần trước primary recall. Không concept 002, excerpt, script, đáp án, caption hoặc nghe bản khác trước đó. Screening và kiểm lại exposure theo [consent](screening-consent.md). Không chạy nhóm cùng nghe/thảo luận. Không dùng một người hai lần như hai first-listen observations. Facilitator không giải thích ý nghĩa các số hoặc mục tiêu sửa B. Coordinator biết mapping; coder không biết điều kiện. Không double-blind.

Đủ 12 allocation hoặc đến ngày kết thúc owner khóa trước phiên đầu thì dừng. Không replacement người bỏ/dừng/trả lời sai; không tăng n theo kết quả. Nếu chỉ thiếu participant/media ở Stage A thì giữ NOT_RUN. Trước collection phải khóa audio manifest đủ hash/duration/fidelity, consent/lưu giữ, lịch kết thúc, người vận hành và coder 2; ghi run-lock có thời điểm trước dữ liệu. Protocol/readiness freeze không tự là collection-lock.

## Audio specification — giao owner

Dùng đúng toàn văn A002/B002 đã hash; không sửa câu/số, cắt cảnh, thêm giảng giải hay ghép excerpt. Đọc title, disclosure, heading và thân bài; chỉ ký hiệu Markdown không đọc thành lời. Cách đọc ký hiệu/chữ số phải thống nhất cả hai bản. Owner kiểm từng phần lời so script và lưu time map C7 cùng các mốc chính.

Cùng người/voice ID và phiên bản, engine/config (nếu dùng TTS), ngôn ngữ, tốc độ mục tiêu, thiết bị/format, cách đọc, âm lượng và playback speed 1 ×. Không nhạc nền cho cả hai. Cùng intro trung tính, disclosure hư cấu, màn hình và tên file chỉ opaque N64/R27. Không gửi transcript. Các đoạn khác C7 không được diễn xuất nhấn mạnh khác có chủ đích. Paragraph pauses là phần trình bày phải thực hiện theo cùng quy tắc; không đọc B chậm riêng ba số. Không padding/cắt để ép duration bằng nhau: B dài hơn 8 đơn vị cách trắng. Target 175 đơn vị/phút là ước tính kế hoạch, không oracle naturalness. Ghi config và nhịp/nghỉ thực tế; owner nghe đối chiếu các đoạn chung và C7 trước khi xác nhận fidelity.

Audio chưa tồn tại. Manifest phải có script hash, audio hash, duration_seconds, voice/config, loudness/gain setting hoặc phép đo nếu có, pause rule, producer, fidelity checker, C7 start/end, ngày và deviations. Chỉ đổi statusAUDIO_READY khi hai bản khớp nội dung và mọi khác biệt ngoài treatment được giải quyết hoặc ghi thành confound chặn comparative verdict. Không bịa loudness đo được. Nếu không thể xác nhận comparability thì chưa mở thử A/B.

## Phiên thực — facilitator đọc đúng thứ tự

1. Xác nhận eligibility/consent, cấp slot kế tiếp. Ghi thiết bị/điều kiện nghe và hash file được mở ở session log riêng. Không lộ lịch allocation.
2. Đọc: “Bạn sẽ nghe một truyện hư cấu. Có thể dừng hoặc bỏ câu hỏi bất cứ lúc nào; không cần cố nhớ tất cả. Sau đó chúng tôi hỏi điều bạn nhận được.” Không nói trước ba số.
3. Phát một audio từ đầu, không tua/nghe lại trước primary. Có thể pause để thoải mái và tiếp tục từ vị trí đó; ghi pause/lỗi. Nếu tự nguyện dừng thì hỏi có muốn trả lời điều đã nghe không; không yêu cầu nghe hết. Log completion, timestamp cuối, technical issue, replay. Phát lại do lỗi hoặc tự tua: deviation, tách khỏi first-pass comparison.
4. **R00 — primary tự do**: “Bạn nhớ những khoản tiền nào trong câu chuyện? Hãy kể mỗi khoản đó là tiền gì và thuộc lúc nào. Điều nào không nhớ thì cứ nói không nhớ.” Không nhắc 112/120/2, không hỏi “còn khoản vốn?”; cho tối đa 3 phút rồi hỏi đúng một lần “Bạn còn muốn bổ sung gì không?”. Có thể kết thúc sớm tự nguyện; ghi elapsed. Không feedback/correct.
5. Khóa nguyên văn R00 cùng thời điểm trước bước 6. R00 không được bổ sung sau cues. Nếu mất R00 hoặc không bảo đảm thứ tự thì primary missing/contaminated, không tái tạo từ câu hỏi sau. Sau khi khóa mới kiểm lại prior exposure, ghi có/không/không chắc; nếu có thì primary không thuộc first-listen.
6. **Secondary cued**, luôn thứ tự C112 → C120 → C002: “Khoản 112 triệu trong truyện là tiền gì, tính vào lúc nào, còn giới hạn gì?”; “Khoản 120 triệu có nguồn gốc gì và liên quan thế nào tới kết quả công trình?”; “Khoản 2 triệu thuộc lúc nào, sau những việc gì? Nó có phải kết quả cuối công trình không?”. Đây là câu hỏi có gợi số, phải ghi riêng; không dùng thay primary. Không cho đáp án giữa các câu.
7. **Secondary mở** S01: “Bạn kể lại vấn đề chính và cách Tâm xử lý được không?”; S02: “Một nhân vật đã chọn gì, có thể chọn khác thế nào?”; S03: “Ai chịu hệ quả của việc đổi lịch tiền, như thế nào?”; S04: “Có đoạn nào khiến bạn có cảm xúc hoặc không? Vì sao?”; S05: “Chỗ nào tự nhiên hoặc giống đang được giảng? Bạn chỉ vị trí/ý giúp được không?”; S06: “Chỗ nào khó theo hoặc muốn nghe lại? Vì sao?”; S07: “Bạn nhận được giá trị gì, hoặc thấy không có giá trị gì?”; S08: “Nếu tự chọn, bạn muốn nghe chuyện như thế này hay giải thích trực tiếp, hoặc không chọn cả hai? Vì sao?” Không gán điểm tổng.
8. Nếu participant muốn nghe lại hoặc nghe bản khác, chỉ sau toàn bộ câu hỏi; ghi POST_MEASURE, không first-listen. Không thêm câu trả lời ấy vào outcome. Nhắc quyền rút bằng mã trước ngày khóa phân tích đã thông báo.

## Failures và deviation

Không consent → không thu; rút → xử lý theo consent, không giữ quote trái ý. Lộ đáp án/sai file/lỗi audio có hệ thống → dừng collection để xử lý, giữ version cũ. Lỗi riêng/nguồn điện mất → TECHNICAL_STOP, primary thiếu nếu không thể hỏi; không biến thành NOT_RECALLED. Người dừng vì chán/khó hiểu vẫn là outcome, giữ recall nếu được đồng ý. Baseline nguyên trạng; vấn đề thực chỉ dẫn tới đề xuất revision mới, không sửa script trong vòng này.
