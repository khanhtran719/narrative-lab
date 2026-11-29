# Phase 01 — nhận xét narration từ văn bản thực

Phạm vi: 10 bản main experiment đã khóa, không sửa bản nào theo điểm. [Metrics](phase-01-narration-metrics.json) và hai raw narrative reviews tại mỗi EXP là đầu vào. Đây là textual editorial review, chưa đọc đo hoặc có người nghe. Reviewer không phải human audience; nhãn “cảm giác AI” chỉ mô tả dấu hiệu công thức trong văn bản, không xác định nguồn gốc tác giả.

## Những gì đã quan sát

- Mỗi final 2.109–2.167 whitespace units; estimated 8,79–10,84 phút theo giả định 200–240 units/phút. Mười initial đều thiếu dải2100–2250, mỗi bản dùng một self-revision để đạt. Không suy final tuân độ dài đồng nghĩa first-pass writing tốt hoặc compute bằng nhau.
- Mean câu theo heuristic khoảng11,84–14,69 units; max29–42. Quy tắc split bỏ sót một số ranh giới quanh dấu ngoặc kép. Không có ngưỡng “câu tốt”; câu ngắn vẫn có thể lặp kết luận. Cần đọc actualparagraph trước sửa.
- Regex không thấy chữ số Arab trong10bản: nhiều tiền/giờ được viết bằng chữ. **Không** diễn giải digit_groups=0 là không có số hoặc ít gánh nhận thức. Muốn đo số liệu phải annotate cả số viết bằng chữ; chưa có full semantic count.
- S-9F8D P6/P10/P14 vừa cung cấp motivation vừa giải nghĩa quan hệ khá đầy. Reviewer2 phân loại E nhiều hơn reviewer1 (31,12% vs8,72% toàn bản), trong khi cả hai N08=75. Đây là bất đồng đo lường thực, không tự xác định bên nào đúng; đặc biệt backstory và reflection có thể là E/M/S theo chức năng người đọc nhận ra.
- S-EE28 P37/P41/P44 dùng sổ, tiền dự phòng và phân quyền để làm rõ trách nhiệm, nhưng nhiều câu diễn giải nối tiếp làm lời dẫn gần ngôn ngữ quản trị. Cả hai reviewer giữ N08=75; không cần xóa kiến thức, cần chọn điều người nghe cần ngay lúc ấy.
- S-3A66 P67 dừng trước tin nhắn của khách nhưng đã đổi cách cùng người nhà xếp lịch. Reviewer1 coi lực chốt còn nhẹ; reviewer2 đọc ending hoàn tất lời hứa và cho trần. Không sửa thành thành công kinh doanh chỉ để rater đồng thuận.

## Annotation và revision recommendations

Các câu sau là đề nghị **Editorial convention** cho một bản tương lai, chưa thực thi trên main experiments; không đưa bản gợi ý vào dataset đã chấm.

1. **S-9F8D P10:** câu “Chị chưa nhận ra mình đã dùng sự thong thả của một người…” giải nghĩa điều lịch máy và lời hẹn sẽ cho thấy. Có thể giữ “Chị Vân lấy chiều. Hạnh chuyển phiếu ấy xuống dưới phiếu của Minh.” rồi cho hậu quả/thoại kế tiếp gánh phần nghĩa. Chỉ sửa nếu việc chuyển phiếu vẫn đúng chronology; không xóa motivation ởP6/P14 cùng lúc.
2. **S-EE28 P41:** câu “Cô không thể vừa được tính như một thợ đang sửa xe, vừa mặc nhiên rảnh để điều hành” diễn đạt đúng xung đột nhưng khá hoàn chỉnh như luận đề. Có thể thay bằng yêu cầu có người nghe: “Nếu em gọi khách, ai làm chiếc xe đang ở bàn em?” Sau đó chủ phải trả lời hoặc né cụ thể. Gợi ý đổi thoại cần kiểm tính cách và quyền hạn, không giả là evidence nghề.
3. **S-9F8D P20:** số điện thoại dưới lời hẹn viết bằng tay là detail có chức năng: buộc Hạnh đối diện lời hứa của mình. Giữ chi tiết này thay vì thêm câu chốt “chị đã học cách chịu trách nhiệm”. Đây là đọc biên tập có locator, chưa isolate effect.
4. **Ending:** giữ vật có công dụng trước khi quay lại (phiếu/sổ/ghế), kiểm nó đổi nghĩa qua hành động hay chỉ được nhắc. Không bắt mọi bản kết bằng đồ vật hoặc một câu phủ định ngắn; main sample đã khá đồng dạng ở sổ và ranh giới gia đình.

## Checklist áp dụng cho flagship

Đọc draft liền mạch; khoanh chỗ narrator nói lại điều hành động đã đủ cho biết; kiểm lời thoại có nhu cầu riêng; cho reflection mới thay đổi lựa chọn thay vì chỉ đóng chương; truy timeline từng lời hẹn; chỉ giữ số làm đổi một lựa chọn/giới hạn. Ghi sửa có locator trước/sau trong revision log. Final cần nhận xét độc lập riêng; không tự cho pass từ các metrics này.

Giới hạn: hai modelreviewers có bias/cấu hình khác nhau, anchors rời rạc, không kiểm prosody/phát âm/độ dễ nhớ hoặc retention. Sổ và lời hẹn lặp giữa các authors có thể phản ánh common packet/model habits; fresh context không tạo đa dạng độc lập hoàn toàn. Không có bằng chứng cụm từ cụ thể bị cấm hay một nhịp câu hoạt động với mọi thể loại.
