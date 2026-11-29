# CASE-001 — Sentence, language và narration, Phase 01

Đọc toàn bộ file CSV 769 cues; SHA-256 không đổi. Các thống kê là phép chia heuristic, không phải kết luận về cách nói thực. [Metrics](language-metrics.json): 6309 đơn vị khoảng trắng sau bỏ cue; 497 segment câu; median 12, mean 12.69, max 36 đơn vị/segment. Dấu số thập phân/tên chương/ASR có thể làm sai tách câu. Không có measured duration hoặc audio review.

| Lớp | Quan sát văn bản có locator | Cơ chế có thể có / failure condition |
|---|---|---|
| Độ dài/nhịp câu | Index 19–20 đối chiếu hai câu về không biết nấu/biết cân; Index 350–367 dồn phép tính; Index 409–428 chuyển số sang gọi điện | Câu ngắn làm đổi trạng thái rõ; nếu mọi câu ngắn cùng một nhịp, văn bản sẽ thành danh sách; câu ngắn tự nó không tạo pacing |
| Động từ | Index 119–145 kiểm/nắn giá/đòi trả nợ; Index 198–210 nếm/ghi/ăn/giữ | Hành động nối thông tin với choice; tránh thay bằng “quyết tâm/phấn đấu” nếu không thêm động tác |
| Tính từ/cụ thể | Index 122–129: đường hàn, tiếng máy, tuyết, ghế gãy; không chỉ nói quán xuống cấp | Detail làm thay giá và nghĩa vụ; đừng thêm màu sắc/brand nếu không giới hạn hành động |
| Trừu tượng | Index 538–589 có nhiều ngưỡng/thuế/cách tính; cụm tự thuật nghiệp vụ ít đối thoại | Exposition có chức năng nhưng có thể thu gọn quanh lựa chọn cách kê khai; không cần dramatize pháp luật bằng conflict giả |
| Temporal/spatial markers | Index 2/17: giờ đêm/tuyến; Index 83–96: năm buổi 06–09h/đối diện/ngõ; Index 453–477: nhịp ca | Tọa độ làm người kể có vị trí và deadline; nhiều mốc giờ dồn có thể quá tải khi nghe |
| Numerical detail | Index 350–367: unit economics; Index 490–504: tổng tháng; Index 731–746: công/vốn | Số chỉ nên nổi ở decision/constraint/payoff; precision không thay nguồn và các định nghĩa còn thiếu |
| Thoại | Index 62–64: mời sang nhượng; Index 105–107: ai nấu; Index 627–631: khách hỏi người thái | Người nói muốn điều riêng chứ không giảng nội dung cho khán giả; hạn chế: transcript không xác nhận thoại nguyên văn |
| Tiết chế | Index 198–210: mẹ ăn không nói; Index 609–624: ông cụ đọc bảng/không quay lại; Index 740–769: kết ở công mẹ | Cảm xúc có thể suy từ hành vi; không khẳng định ý định hoặc khán giả đã cảm thấy gì |
| Repetition/transition | Index 21–30/205–210/420–428/752–769: metric trở lại; Index 535–537 thiếu giấy đi trước Index 641–659 kiểm tra | Callback đổi ngữ cảnh khác với nhắc lại bài học; nếu mỗi chương kết bằng “bạn hiểu rằng” thì dễ thành nhịp công thức |
| Tiếng Việt nói | Index 350–367: thuật ngữ được chuyển sang mỗi bát/còn lại; cùng lúc có điểm ASR “sương/xương”, “cơn/tuần” | Cần biên tập để dễ đọc nhưng không sửa raw hoặc gán mọi lỗi ASR cho tác giả; narration text chỉ là proxy |

## Tám thao tác vi mô cần học có điều kiện

1. **Mở:** thao tác nghề + lỗ hổng tri thức (Index 1–27), không dùng danh ngôn về khởi nghiệp. Hypothesis này có thể không phù hợp với bài giải thích không có nhân vật.
2. **Giới thiệu kiến thức:** quy tắc cân/bát ở Index 21–25 và cost ở Index 350–367 xuất hiện khi cần đánh giá quán/giá; thông tin có nhu cầu cụ thể.
3. **Biến kiến thức thành hành động:** Index 80–100: đi đếm; Index 399–403: giữ định lượng và đổ phần thừa. Cần chỉ ra giới hạn phép đo, không biến action thành proof.
4. **Câu hỏi mở:** Index 62–64: lời mời bán đặt ra khả năng bước vào; Index 535–537: thiếu giấy đặt việc sẽ quay lại. Không cần nhắc “hãy xem hết”.
5. **Nối đoạn:** Index 119–145: kiểm đồ dẫn sang đàm giá; Index 145–173: tách lease dẫn đến cạn cash. Transition phát sinh từ constraint khác, thay vì chỉ dùng nhãn chương.
6. **Kết chương:** Index 379: tiền còn 4 m dẫn đến khai trương; Index 428: metric 8 cân để lại câu hỏi về sống sót; Index 717: tháng hè dẫn đến tổng năm.
7. **Gợi lại:** công cụ sổ/phiếu đổi vai; comparator phải được đặt trước. Không coi mọi đồ vật đều cần trở thành motif.
8. **Kết:** Index 731–769 nhìn metric qua lương/cơ hội/công mẹ/vốn; chưa kiểm được toàn dòng tiền nên kỹ thuật kết tốt không bù được claim thiếu căn cứ.

Các nhận định trên là case-derived candidates và editorial interpretations; chưa universal rule hoặc kết quả audience study. Dùng cùng narrative question nhưng không sao chép thang 15 “Bậc”, metric xương hay nhịp câu định danh vào mọi nghề.
