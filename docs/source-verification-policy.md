# Source verification policy

Mục đích: bảo vệ chuỗi claim → evidence và quyền sử dụng. Áp dụng cả corpus lẫn script mới.

## Năm trạng thái riêng biệt

- `discovered`: thấy trong kết quả tìm kiếm; chưa đọc nguồn.
- `accessed`: đã mở nội dung chỉ rõ, có ngày/locator; không đồng nghĩa đọc toàn bộ.
- `transcript_reviewed`: đọc bản transcript có version/hash; alignment audio vẫn có thể chưa kiểm.
- `claim_verified`: claim cụ thể được nguồn thích hợp hoặc phép tính độc lập xác nhận trong phạm vi nêu.
- `rights_cleared`: có căn cứ cho thao tác được phép; không suy từ bốn trạng thái trên.

Không có trạng thái “nguồn đáng tin” chung thay thế kiểm từng claim. Ưu tiên nguồn sơ cấp phù hợp: hồ sơ gốc, dataset, tài liệu kỹ thuật, phỏng vấn gốc; nguồn thứ cấp để đối chiếu và định hướng. Nguồn sơ cấp cũng có phạm vi và động cơ. Hai trang lặp cùng thông cáo không là hai xác nhận độc lập.

## Hồ sơ tối thiểu

Source ID, title/creator/URL, publication date hoặc unknown, accessed date, medium/version, provenance (user supplied/official transcript/ASR/researcher), locator, claim supported, giới hạn, rights basis và allowed operations. Ghi cả failed access. Số liệu cần đơn vị/kỳ/mẫu số/geography; claim nhân quả cần bằng chứng mạnh hơn chronology nối tiếp.

## Quyền và raw

Không commit transcript/CSV/raw khi quyền redistribution chưa rõ. Dùng pointer local, bytes và SHA-256, bản tóm tắt bằng lời researcher, locator và trích dẫn tối thiểu. Chỉ đưa raw vào corpus khi có license/consent cho lưu trữ và tái phân phối cụ thể; ghi nguồn và hạn chế. Không tải nội dung để lách access/paywall. Không coi public transcript là dữ liệu tự do. Bản thân metadata/phân tích không được suy ra là license cho tác phẩm gốc.

Nguồn đổi/xóa: giữ access record, hash nếu được phép giữ file, đánh dấu stale; recheck claim thay vì âm thầm thay URL. Không khẳng định quyền pháp lý chắc chắn từ một chính sách nội bộ; trường hợp nghi ngờ chỉ dùng link/paraphrase và giữ phân phối hạn chế.

## Fact-check

Ledger phải phân biệt: transcript asserts; internally consistent; externally corroborated; contradicted; unresolved. Chỉ ghi verified cho claim có evidence locator và thao tác tái kiểm. Nhất quán số học không xác nhận giá/thị trường. Giả định mô phỏng cần nhãn xuyên suốt trong script, không chỉ footnote khó thấy. Unsupported claim quan trọng được sửa/gỡ/gắn simulation trước bàn giao.
