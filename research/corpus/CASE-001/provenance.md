# Provenance và cách trích dẫn

## Nguồn đầu vào

- Title, channel và URL được người dùng ghi: **Kinh Tế của Quán Phở**, **Chuyện Lợi**, <https://www.youtube.com/watch?v=E98nMOJu9ww>.
- Bản transcript được người dùng cung cấp dưới dạng `KinhTeQuanPho.Script.csv` tại thư mục gốc workspace. Phân tích được neo vào `Index` và `Start`/`End` trong file này.
- Dấu vân tay của bản đã đọc: SHA-256 `d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af`; 65,216 bytes; 769 bản ghi nội dung và một hàng tiêu đề; cột `Index,Start,End,Text`.
- Các khoảng timestamp giữa dòng kề nhau chồng lấn, như định dạng phụ đề phân đoạn. Thời điểm cuối của transcript là khoảng `00:28:11.709`; không cộng `End - Start` của mọi dòng để suy ra duration.

## Giới hạn truy cập và quyền

Ngày 29-11-2026 (giờ Việt Nam), công cụ truy cập web không mở được URL YouTube (lỗi cache miss). Vì thế chưa xác minh độc lập được video khớp transcript, tên kênh, ngày đăng, thời lượng, caption chính thức hay ngữ cảnh xuất bản. Người dùng nói đây là transcript file họ cung cấp; không có tuyên bố rõ về quyền tái phân phối. Bản CSV được giữ ở gốc workspace làm đầu vào cục bộ, không chép vào thư mục corpus hoặc commit. Các tài liệu này chỉ paraphrase và trích dẫn vị trí để nghiên cứu; việc người dùng cung cấp file không tự nó xác lập quyền xuất bản lại.

## Quy ước bằng chứng

- **SOURCE**: nội dung transcript nói hoặc con số hiện trong transcript. `OBS-SOURCE` dùng trong bản phân tích là alias của `SOURCE`. Mỗi claim quan trọng có timecode và Index.
- **INTERPRETATION**: cách đọc về cấu trúc, chức năng hoặc hiệu ứng có thể có của lựa chọn văn bản; đây là nhận định phân tích.
- **HYPOTHESIS**: cơ chế có thể đem thử nghiệm; chưa được coi là hiệu quả đã chứng minh.
- **VERIFIED**: kết luận có phép kiểm/oracle và phạm vi nêu rõ. `VERIFIED-ARITHMETIC` dùng trong ledger là alias hẹp cho kiểm tra số học từ đầu vào transcript; nhãn này không xác nhận đầu vào có thật.
- **EXTERNAL-VERIFIED**: subtype có phạm vi của `VERIFIED` cho ngoại kiểm; chỉ dùng nếu có nguồn sơ cấp độc lập hỗ trợ đúng mệnh đề. Không dùng nhãn này cho các thông tin chưa fact-check.

Khi tìm trong CSV, ưu tiên Index vì câu được chia nhỏ và timestamp chồng lấn. Timecode ghi dạng khoảng đọc dễ định vị; Index là chỉ dấu chính xác để mở hàng tương ứng.
