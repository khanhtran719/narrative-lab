# Khuyến nghị quyết định

**PROVISIONAL — full rewrite review bị chặn bởi runtime, independent red-team chưa chạy.** Hướng hiện tại là CONDITIONAL GO cho một pilot có giới hạn, không phê duyệt triển khai hệ thống.

1. Giữ đúng artifact/version/hash và coverage ở mọi quyết định dùng score. Không chuyển điểm v 1 sang v 2, không đổi UNKNOWN thành 0. Đây là việc bảo đảm quyết định đọc đúng evidence.
2. Ưu tiên kiểm người nghe đối với đoạn tiền 002 và định hướng năm 003; giữ các chủ đề hiện hành để thử promise trước khi đổi chiến lược topic. Đo hiểu khác với thích, chọn xem khác với nghe hết.
3. Giữ rubric cũ, dùng C1 như vector thử nghiệm. Không đổi trọng số để tạo winner; không dùng views thô của convenience sample làm gold standard.
4. Chỉ cân nhắc P01–P04 nhỏ trong S1–S4 sau owner review; S4 giữ trách nhiệm hiện có. Không thêm agent hoặc orchestration framework từ một đoạn thành công.
5. Giữ A làm working control của cả ba truyện. Đã giao B/C nhưng chưa chọn bản thay thế vì 0/3 full review hoàn tất. Self-check số học/chronology đã có; ưu thế whole-script và identity vẫn cần critic mới. Đây là giữ trạng thái hiện hành, không tuyên bố A hay hơn.

Trade-off: cách giải thích rõ hơn có thể làm nhịp nặng, cấu trúc khác có thể mất callback hoặc dồn nhiều số; thêm gate có thể tăng context/call/retry mà chưa cải thiện outcome. Đổi lại, giữ nguyên mọi thứ cũng để lại lỗi version/coverage và khoảng trống market evidence. Đề xuất chọn phạm vi nhỏ, có oracle bác bỏ và rollback về bản trước.

**NO-GO hiện tại:** thay rubric production bằng tổng C1, tuyên bố nâng retention/CTR, đổi toàn pipeline sang packaging-first, quy lỗi cho một model, xuất bản hoặc sản xuất hàng loạt dựa trên AI score. **GO trong phạm vi study:** hoàn tất artifact/review và bàn giao dữ liệu/giới hạn. **PENDING OWNER:** lựa chọn version, roadmap và bất kỳ hành động vòng sau.

[Synthesis25](experiments/25-experiment-synthesis.md), [validation29](scoring-framework/29-rubric-validation-report.md), [roadmap35](system-improvement/35-implementation-roadmap.md), [humanplan36](real-world-validation/36-real-world-validation-plan.md).


Commission chưa đủ điều kiện bàn giao cuối. Cần khôi phục runtime để hoàn tất ba review và red-team; [resume handoff](resume-handoff.md) giữ packet, tiêu chí và thứ tự cần tiếp tục. Owner review roadmap không thay phần nghiên cứu còn thiếu.
