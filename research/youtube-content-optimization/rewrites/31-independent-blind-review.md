# 31 — Review toàn văn ẩn điều kiện

**BLOCKED_RUNTIME_GATEWAY — chưa có critic toàn văn hoàn tất.** Protocol được khóa trước khi viết tại [protocol-freeze](protocol-freeze.json). Đây là condition-hidden review, không double-blind. Coordinator biết mapping để chuẩn bị packet; tác giả và critic là các invocation có context mới, cùng họ AI, chưa có người nghe thật.

## Thiết kế thực thi

Mỗi truyện có một tác giả sở hữu cả B và C. A là bản sao nguyên byte của `final-script-v2.md`. Ba lượt viết đã chạy lần lượt. Thiết kế phần review là ba critic mới đọc một bộ toàn văn mỗi lượt; phần này chưa thực hiện thành công. Tuân thủ yêu cầu chỉ một Codex chạy tại một thời điểm; coordinator thu exit trước khi mở lượt kế. Mỗi bộ được xoay thứ tự điều kiện, ID ngẫu nhiên và khóa hash. Không cung cấp mapping, hồ sơ tác giả, forensic, điểm cũ hoặc kết quả thí nghiệm cho critic. Brief, hồ sơ nguồn kế thừa, oracle mô phỏng và một gói packaging chung được cấp như nhau cho ba bản trong một bộ.

Rubric được giữ nguyên: Narrative 10 chiều, Script Quality & Integrity 8 chiều, YouTube 9 chiều và vector C1 Q/C/O/E/P/I. NE giữ nguyên, tổng có coverage riêng, không phân bổ lại trọng số, không cộng các rubric. CF-01–08 được xét trước quyết định. Research depth có thể NE vì packet nguồn kế thừa không thay việc đọc trực tiếp nguồn. Review listening là phán đoán văn bản, chưa là phép thử audio.

Output của critic phải được khóa trước khi coordinator đối chiếu ID với A/B/C. Một critic trên một truyện không tạo inter-rater agreement. Thứ tự được cân bằng giữa ba truyện, nhưng chủ đề và critic khác nhau nên chưa loại ordering bias. Một red-team sau đó kiểm kết luận và evidence; không mặc định đó là người chấm thứ hai cho cả chín bản.

## Kết quả

**0/3 bộ có independent full review hoàn tất; không có điểm hoặc preference Phase10 để sử dụng.**

| Lượt | Trạng thái đã thu | Dữ liệu được dùng |
|---|---|---|
| full-review-1, Astra/high, session61450 | Exit1; gateway429 và turn.failed | Không có output review; loại |
| full-review-1-retry, Astra/high, session89763 | Phiên mất ID; log dừng không có terminal event; kiểm tiến trình xác nhận không còn Codex trước lượt kế | Không có output review; exit code UNKNOWN; loại |
| full-review-1-sol, Sol/high, session15808 | Exit1; gateway failure và turn.failed | Không có output review; loại |
| full-review-2 và full-review-3 | NOT_RUN | Không có |
| Independent final red-team | NOT_RUN; phụ thuộc kết quả ba review | Không có |

[Hồ sơ các lượt lỗi](failed-review-attempts.json) giữ hash event log và trạng thái; không đổi chúng thành review hoàn tất. Tất cả model thực phục vụ UNKNOWN. Việc đổi requested model để khắc phục runtime không thay stimulus, rubric, weights hoặc điều kiện chọn bản. Các lượt Codex chạy tuần tự; không có output chấm nào bị ghi đè.

Khi kết nối/quota hoạt động trở lại: dùng context mới cho set01, hoàn tất và khóa output trước unmask; tiếp đó set02, set03 rồi red-team. Không coi coordinator đọc bản viết là critic độc lập. Không chọn bản viết lại bằng self-check. Nếu lỗi số học/coverage xuất hiện, lưu đính chính riêng; material CF/HOLD chặn khuyến nghị dù tổng cao.

## Những gì phép so này không đo

Không đo CTR, retention, comprehension, thời lượng đọc thực, nhu cầu thị trường hoặc hiệu quả production. Packaging đề xuất riêng của tác giả nằm trong Dossier, không là treatment được critic so với gói chung. C thay nhiều yếu tố cùng lúc, nên ưu tiên C nếu có vẫn không quy nhân quả cho hook hay thứ tự riêng lẻ. Các score không trực tiếp so như uplift với v1 hoặc Phase04 vì khác reviewer, packet và thời điểm.
