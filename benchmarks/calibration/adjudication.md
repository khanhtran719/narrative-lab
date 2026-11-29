# CAL-001 — adjudication, bất đồng và final freeze

Ngày2026-11-29. Hai reviewer khác tác giả và khác context: research_assistant configured gpt-6-luna/high và ai_engineer configured gpt-6.1-sol/high. Exact backend/config và human-rater evidence không có. Raw vòng1 và vòng2 được giữ, không sửa để đồng thuận. Round2 là chấm lặp của cùng hai reviewer, không tăng sample/rater count.

## Điểm gốc và chênh lệch

|Mẫu|R1 vòng1|R2 vòng1|R1 vòng2|R2 vòng2|
|---|---:|---:|---:|---:|
|C17|68.75|90|68.75|92.5|
|C42|25.0|20|25.0|20|
|C63|56.25|95|56.25|95|
|C88|66.25|95|66.25|95|

Bảng từng mẫu×chiều và absolute anchor differences nằm trong [comparison.json](comparison.json);40cells mỗi vòng. Exact agreement vòng1 và2 đều8/40. Không dùng tỷ lệ này như reliability đã kiểm định; sự lệch vẫn lớn, không kết luận calibration “thành công” theo nghĩa hai rater đã cùng một thang mức tuyệt đối. Cả hai cùng phân biệt mẫu thiên giải thích C42 với các mẫu có cảnh, nhưng khác cách đọc payoff, emotional evidence và mức tối đa ở các mẫu khác.

## Ambiguity và disposition

|Vấn đề quan sát được|Xử lý trước freeze|Trạng thái còn lại|
|---|---|---|
|Có lúc rationale N08 viện đến việc chưa có phản hồi/kết quả trong plot|Thêm rule: chỉ dùng điều đó nếu chỉ ra tác động tới diễn đạt/nhịp/thông tin, không thay criterion ngôn ngữ bằng plot completeness|Hai reviewer đã chấm lại, điểm gần như giữ nguyên; judgment vẫn khác|
|Ending/callback chưa trả nguyên nhân được xem như thiếu payoff dù văn bản công khai chưa biết|Làm rõ đánh lời hứa thực sự, open ending có thể hoàn chỉnh nhưng phải có hệ quả và setup|Không đặt C17/C88 phải có một điểm đúng; giữ hai cách đọc có rationale|
|Protagonist sai/học nhầm dễ bị đồng nhất với credibility/progression thấp|Làm rõ đánh tính chuẩn bị/động cơ và progression của tác phẩm, không bắt nhân vật đúng hoặc phát triển tích cực|Bất đồng C63 còn lớn; không lấy trung bình để xóa|
|Stakes nhỏ, im lặng hoặc vật thể cá nhân được thưởng/phạt khác nhau|Làm rõ cần evidence giá trị/quan hệ ở locator cụ thể; không cần drama lớn cũng không tự cho điểm từ một vật thể|N07 vẫn phụ thuộc interpretation; chưa đủ dữ liệu hiệu chuẩn|
|Biên0/25 của explanatory POV và cảm xúc ở C42 chưa kín|Ghi residual ambiguity; không chỉnh thêm sau khi thấy kết quả chính, không ép mọi giáo dục thành truyện|F10 còn hạn chế; cân nhắc revision ở phase sau nếu có mẫu rộng hơn|

Chi tiết before/after: [candidate gốc](rubric-candidate-v0.1.md) so với mục làm rõ được thêm ở cuối rubric. Trọng số và năm neo giữ nguyên. Round2 không cho hai reviewer đọc điểm/rationale của nhau. Không đề nghị tăng hoặc giảm điểm. Sau hai vòng, dừng tinh chỉnh để tránh tối ưu thang cho bốn mẫu này.

## Freeze và cách dùng thận trọng

Rubric Narrative Quality v0.1 được khóa sau adjudication này, trước main generation; hash/time ở [final-freeze.json](final-freeze.json). Snapshot trước đổi metadata nằm ở rubric-calibration-revision1.md. Thay đổi cuối chỉ là header/status từ candidate sang frozen, không đổi tiêu chí sau vòng2. Original Script Quality v0.1 và EXP001 nguyên bytes.

Các experiment giữ điểm từng reviewer, raw anchors, ranges và direction trong từng reviewer. Chỉ gọi supported khi rule preregistered được cả hai reviewer đáp ứng; không dùng một average để che bất đồng. Kết quả tuyệt đối cần đọc cùng rationale và phạm vi. Calibration vận hành đã chạy; **độ tin cậy/validity chưa được chứng minh và bất đồng chưa được giải quyết hoàn toàn**. Không có measured narration hoặc audience study.
