# Cách cấp đầu vào cho review tiếp theo

Ghi trước khi chạy bộ 02/03; chưa có kết quả của hai bộ này. Để giảm số lần đọc qua công cụ khi kết nối không ổn định, cấp toàn bộ 13 file được phép trong prompt, theo thứ tự brief → ba script theo thứ tự đã khóa → hồ sơ nguồn/oracle/gói chung → rubric/skills. Mỗi đoạn tối đa 40 dòng, có đường dẫn, dòng gốc và SHA-256 của file. Nội dung từng dòng giữ nguyên; số dòng và delimiter chỉ phục vụ locator. Không cấp mapping, hồ sơ tác giả, điểm cũ hoặc review bộ khác.

Đây là thay đổi cách giao đầu vào, không đổi stimulus, thang, trọng số, thứ tự ba phiên bản hay tiêu chí chọn. Reviewer vẫn phải đọc toàn bộ và khai đúng cách đọc trong receipt; việc dữ liệu được cấp không chứng minh nhận thức. Không mặc định cách giao này tương đương về tác động nhận thức với đọc bằng công cụ. Mỗi bộ chỉ có một critic nên không dùng chúng để ước lượng agreement.

Model requested: gpt-6.2-astra/high; actual UNKNOWN. Chỉ một Codex mỗi lần, thu exit và khóa output trước lượt tiếp. Bộ 01 dùng đọc qua công cụ; phần điểm dở của lượt Sol được giữ riêng, không dùng. Bản ghi này không cho phép đổi protocol hoặc chọn kết quả sau khi thấy điểm.
