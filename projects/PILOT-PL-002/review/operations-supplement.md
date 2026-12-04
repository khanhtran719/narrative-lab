# Đối soát lượt review bổ sung

Ngày 04/12/2026. [Ủy quyền thực tế](retry-exception-authorization.json) cho đúng một lượt thêm, tối đa 450 giây. Đây là ngoại lệ cùng công việc sau khi lineage cũ hết hai lượt; không diễn giải thành nhiệm vụ không liên quan hoặc giới hạn cũ đã được tuân thủ.

[Resumption plan](resumption-plan.json) giữ nguyên đề xuất tại thời điểm chưa có trả lời; các trường awaiting/no-dispatch trong file đó là lịch sử. Quyền thực hiện sau đó nằm ở authorization, kết quả nằm ở receipt và checkpoint-final, không lấy đề xuất cũ làm trạng thái hiện hành.

Task `PL23-S3-EXCEPTION-01` đã start ở revision 32 trước dispatch. [Receipt](execution-supplement.json) ghi execution `01a24023-6740-7fc0-801c-cc1cd79c2937`, exit 0, 239,991 giây, không timeout. Packet bổ sung chỉ đổi ID assignment từ packet gốc; toàn draft giữ verbatim. Reviewer nhận brief, S3, standard và toàn C01–C11, không nhận architecture, author conclusions, source synthesis hay thất bại cũ.

Sau gián đoạn hội thoại, gọi lại unified exec session 50456 trả “Unknown process id”. Không khởi chạy lại. File output và receipt đã tồn tại; coordinator tìm đúng log tạm bằng SHA256 của receipt, kiểm `thread.started`/`turn.completed`, execution ID, usage và stderr hash. Các completed items chỉ là reasoning/agent messages, không có command/tool item. Báo cáo cuối trong log khớp file raw. Không đưa full runtime log vào repository.

Coordinator đọc toàn [raw review](raw-review-supplement.md), đối chiếu F01 với actual C02, phạm vi C01–C11, strengths, 12 chiều và lựa chọn tiếp theo. [Acceptance](task-acceptance-supplement.json) chỉ chấp nhận việc review đã hoàn thành; [G3](g3-assessment.json) chuẩn hóa đúng finding và giữ nguyên raw. Reviewer khác context tác giả; không human review, double-blind hoặc xác nhận serving model. Cấu hình yêu cầu `gpt-6-astra`/`ultra` được giữ nguyên; model thực tế UNAVAILABLE. Read-only được yêu cầu, chưa probe enforcement.

Lịch sử hai lượt HTTP 429 và 900 giây reservation không đổi. Thêm 450 thành **1.350/1.800 giây đã dành trước**; tổng thời gian process ba lượt **302,777 giây**, không dùng thời gian thực để hoàn reservation. Không chạy lần hai của supplemental task dù schema tổng quát có thể cho phép. Không còn task RUNNING sau khi finish hợp lệ.

Giữ [operations log ban đầu](operations-log.md), kể cả lỗi tilde và một dòng trắng cuối packet. Packet bổ sung kế thừa dòng trắng đó; không chỉnh bytes đã gửi để làm sạch Git check. Git check mặc định vẫn báo ngoại lệ định dạng; không gọi check đó PASS. Tự kiểm final ghi riêng ở [S4](../final-integrity.md); không gọi đó là review độc lập lần nữa.

Lần kiểm final đầu, bộ dò trailing whitespace dùng cho prose đánh dấu các dòng chỉ có một dấu cách trong `revision.diff`. Đó là prefix bắt buộc của dòng context rỗng trong unified diff. Giữ [receipt lần đầu](../verification-final-first-check.json), đọc từng dòng bị đánh dấu rồi sửa phạm vi phép kiểm để chỉ chấp nhận đúng marker đó trong file diff; không sửa bytes artifact đã đăng ký. Kết quả kiểm lại nằm ở [verification cuối](../verification-final.json).

Git scoped check lần đầu chỉ tắt `blank-at-eof` cũng báo những marker này. Kiểm cuối tắt riêng `blank-at-eof` và loại đúng path `revision.diff`; diff được kiểm riêng bằng cách sinh lại từ draft/final rồi so toàn bytes, kết quả trùng. Receipt giữ cả default failure, scoped failure đầu và scoped PASS cuối; không bỏ qua whitespace của prose hoặc file khác.
