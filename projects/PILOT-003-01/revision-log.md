# Một vòng targeted revision

Owner: `author` (coordinator), giữ toàn draft và final. Draft hash `0c9262fc9938cfe56e5339f2bb1f838096b8a8b1c814c8c9058dd3592491a258` đã freeze trước review; [draft](draft-v1.md), [ledger gốc](ledger.json) và raw reports giữ nguyên. Final là artifact riêng; [ledger-v2](ledger-v2.json) kế thừa ledger gốc bằng provenance, không ghi đè snapshot dùng review.

|ID / phạm vi|Thay đổi thực tế / recheck|
|---|---|
|PIL-ED-01 — C4/C7/C8|Một ca phí 0,09 triệu, vật tư 0,02 và gần hai giờ gồm đi mua/thử lại; là phần nhỏ đã nằm trong tổng P2, không cộng thêm thu/chi. C7 thử thiết bị trước mua, dùng quỹ tích lũy cuối P4=25,3. C8 tiền cuối P5=18,3, giảm7 do tiền thu còn sau chi thường xuyên14 không bù draw17 + equipment4. Nói rõ quỹ sống còn17, không nhập tiền đó vào tiệm.|
|PIL-ED-02 — C2/C6|Bỏ câu khái quát về người phải quay lại và lời bình “màn sửa chữa kỳ diệu”. Cảnh/hệ quả vẫn còn.|
|PIL-IN-01 — C5/ledger|Ba món thử riêng tháng3: mua0,45 + vật tư0,15, bán0,9; thêm input SIMULATION minh bạch. Lô40 món tháng4–9 vẫn mua6 + vật tư1, bán5, mất2 trước công. Không chỉnh khoản khác để giữ cuối kỳ18: cuối mới18,3 và prose nói “hơn mười tám”.|
|PIL-IN-02 — C4/C8|Bỏ “cuối tháng ba không còn phải lấy thêm” và “rút đều hơn”. So tổng draw P2=16 với P1=12; không suy lịch chi cá nhân từng tháng. Khẳng định P1 rút4 mỗi tháng là sự kiện hư cấu được khai rõ, không suy từ phép cộng quý.|
|Self-review clarity — C6/C7|Làm rõ cô giáo có một đơn mới cuối tháng8, nhận lại trong tuần; không gợi đồ nằm ở tiệm từ tháng5. Ghi thử chỗ mới cuối tháng11 và lần sửa trước của Dung ở nơi khác, rồi nhận quần cuối năm.|

11 vùng khác nhau theo diff dòng giữa draft/final; giữ tám chương, premise, người phụ, mất khách, lỗ lô hàng, kết chưa quyết chỗ thuê/lớp học. Không viết lại thành một plot khác. Python `str.split()` trên toàn file: draft6297, final6499; tăng202 đơn vị. `wc -w` ban đầu trả6536 cho draft vì cách đếm khác; không lấy số ấy làm cùng metric. Dải cố định200–240 đơn vị/phút ⇒ final27,08–32,50 phút, gồm tiêu đề/framing; không đo đọc/nghe.

Tác giả đọc lại toàn final, so diff, kiểm quyền biết và timeline, đối chiếu các khoản mới bằng [native checks](review/ledger-recheck.json) và [final integrity](review/final-integrity.md). Đây là self-recheck, không phải raw critic đã chấp nhận final. Không thêm vòng chỉnh để lấy điểm cao. Độc lập đã phát hiện đúng gap mà phép cộng không thấy; vẫn cần human review về lời dẫn và trải nghiệm nghề.
