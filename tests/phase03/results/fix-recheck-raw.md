Còn **một nhánh chưa được chặn của finding `.git`**. Bốn sửa còn lại xử lý được các lỗi đã mô tả theo đọc tĩnh.

**P2 — Alias vẫn vượt kiểm tra khi chính `.git` là symlink nội bộ.** Tại [foundation.py:39](/Users/trankhanh/MyFolder/narrative-lab/studio/foundation.py:39), `safe_path()` chỉ tìm thành phần `.git` trong đường dẫn đầu vào và đích cuối sau `resolve()`.

Phản ví dụ cụ thể:

```text
.git       -> git-data
metadata   -> .git
git-data/config  (file tồn tại, không rỗng)
```

Đăng ký `metadata/config` sẽ resolve thành `git-data/config`. Cả đường dẫn đầu vào lẫn đích cuối đều không chứa thành phần `.git`, nên `register()` chấp nhận metadata của Git làm artifact. `validate()` cũng chấp nhận vì dùng cùng `safe_path()`. Điều này bỏ lọt ranh giới `.git` của contract dù đích vẫn nằm trong project root.

**Hướng sửa:** kiểm tra thêm đích có nằm trong thư mục mà `.git` resolve tới hay không. Bổ sung regression cho topology trên ở cả registration và validation của state đã lưu. [Test hiện tại](/Users/trankhanh/MyFolder/narrative-lab/tests/phase03/test_closure_hardening.py:75) tạo `.git` là thư mục thật, nên chỉ xác nhận trường hợp đơn giản đã được sửa. Phản ví dụ này được suy ra tĩnh, chưa thực thi; không có bản trước để xác định thời điểm xuất hiện.

Các finding còn lại:

- **Concurrent init:** `initialize()` và `apply()` dùng chung `state_lock()`. Lock bao trùm kiểm tra tồn tại, ghi brief và atomic commit; lỗi lấy lock không xóa lock của tiến trình khác.
- **Task ID dạng số:** `validate_task()` từ chối trước khi thêm task; `validate()` kiểm tra cả dictionary key và `t['id']`, chặn lỗi sau JSON round-trip.
- **Output A2 trở thành canon:** `register()` chặn đăng ký `script` cho mọi output đã khai bởi A2; `validate()` kiểm lại state. Kind ổn định ngăn đổi evidence thành script về sau.
- **Gate report sai kind:** `add_evidence()` và `validate()` đều yêu cầu `evidence`; `gates()` kiểm validation trước khi cấp verdict.

Đã đọc toàn bộ ba nội dung được cung cấp: source hiện tại, contract schema 2 và tests mới. Không thấy regression đáng kể khác trong phạm vi recheck này. Không chạy công cụ/tests, sửa tệp hay delegation; không có helper `test_state`, diff hoặc state dự án thực tế để kiểm thêm. Các SHA là thông tin bạn cung cấp, chưa được tính lại. Không có metadata runtime để xác nhận cấu hình Astra/ultra/priority.