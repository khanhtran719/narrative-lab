Có **5 finding cần sửa**. Tôi đã đọc toàn bộ bốn file nhúng: `studio/contracts.md`, `studio/foundation.py`, `tests/foundation/test_state.py` và `tests/foundation/test_hardening.py`. Đây là review mới trên nội dung được cung cấp; không kế thừa kết luận trước. Các reproducer dưới đây được suy ra bằng đọc mã, **chưa chạy**.

Các locator hàm bên dưới thuộc `studio/foundation.py`.

1. **[P1] Hai lệnh `init` đồng thời có thể ghi đè project và reset accounting**

   **Locator:** `initialize()` — kiểm tra `.exists()`, ghi `brief.json`, gọi `atomic_write()`; đối chiếu lock trong `apply()`.

   **Reproducer:** A và B cùng khởi tạo một root. A vượt qua kiểm tra chưa có state/brief rồi tạm dừng. B hoàn thành khởi tạo. Khi A tiếp tục, nó ghi đè brief và thay state của B bằng state mới có revision 0, tasks rỗng và reservation 0. Nếu B đã thực hiện `start` trong khoảng đó, reservation và attempt đã ghi cũng bị mất.

   Đây là nguy cơ mất state với các lệnh hợp lệ từ coordinator đáng tin cậy, không cần sửa repository trái phép. Một lịch xen kẽ khác còn có thể để brief và state thuộc hai lần khởi tạo khác nhau.

   **Hướng sửa:** `initialize` phải lấy cùng lock với `apply` trước khi kiểm tra tồn tại, rồi giữ lock xuyên suốt khởi tạo.

   **Đối chứng:** kiểm tra hiện tại ngăn overwrite tuần tự; lock và revision bảo vệ các lần `apply`. `test_init_does_not_overwrite` và `test_two_concurrent_writers_cannot_both_commit` chỉ bao phủ hai trường hợp đó, không bao phủ concurrent init.

2. **[P2] Task ID dạng số được commit nhưng làm state không đọc hợp lệ ở lần tiếp theo**

   **Locator:** `validate_task()`, `add_task()`, vòng kiểm tra task trong `validate()`, `atomic_write()`.

   **Reproducer:** gửi action `add_task` với task hợp lệ nhưng `id: 1`. `validate_task` chỉ kiểm tra ID truthy. Trong bộ nhớ, task nằm tại `s['tasks'][1]`, nên `t['id'] == tid` vẫn đúng và validation trước commit thành công.

   JSON serialization biến key thành `"1"`, trong khi giá trị `task.id` vẫn là số `1`. Lần `load` tiếp theo, `validate` gặp `1 != "1"` và báo `invalid task state`. Các action tiếp theo bị chặn bởi kiểm tra existing state; CLI không có action sửa ID.

   **Hướng sửa:** bắt buộc task ID là chuỗi không rỗng trước khi thêm vào mapping, đồng thời kiểm tra invariant đó trong `validate`. Nếu muốn hỗ trợ ID số, phải chuẩn hóa nhất quán trước khi lưu.

   **Đối chứng:** các test dùng ID chuỗi như `T1`, nên không gặp lỗi round-trip này. Đây không chỉ là thông báo lỗi chưa tốt: action được chấp nhận đã tạo state không thể tiếp tục qua CLI.

3. **[P2] A2 có thể tạo canonical script khi output chưa được đăng ký lúc dispatch**

   **Locator:** nhánh A2 trong `validate_task()`; `register()`; kiểm tra ownership task trong `validate()`; `finish()`.

   **Reproducer:** tạo A2 với actor `critic`, permissions `read-only`, input draft FROZEN và FULL context hợp lệ; đặt `writes`/`outputs` là `['final']` khi artifact `final` chưa tồn tại. `add_task` và `start` đều chấp nhận vì kiểm tra cấm script chỉ xét kind của artifact đã đăng ký.

   Sau đó coordinator đăng ký `final` với `kind='script'`, owner `critic`, status FROZEN. Validation chỉ thấy owner khớp reservation; nó không kiểm lại giới hạn vai A2. Với acceptance receipt hợp lệ, `finish` cũng có thể ghi COMPLETE.

   Như vậy helper chấp nhận output canonical từ task reviewer, trái dispatch contract. Không cần reviewer tự vượt quyền filesystem: coordinator lưu stdout nhầm vào output này cũng đủ.

   **Hướng sửa:** ràng buộc kind của output trước dispatch hoặc kiểm tra reservation A2 khi đăng ký artifact mới; duy trì invariant cấm script trong state validation.

   **Đối chứng:** script đã tồn tại lúc `validate_task` chạy được chặn đúng. Lỗ hổng nằm ở output mới, chưa có kind để kiểm.

4. **[P2] Gate có thể PASS với `report` trỏ vào artifact không phải evidence**

   **Locator:** `add_evidence()`, phần evidence trong `validate()`, `valid_evidence()`.

   **Reproducer:** với brief/research và G1 details hợp lệ, thêm record `kind='assessment'`, `result='PASS'`, nhưng đặt `report='brief'`. `add_evidence` chỉ yêu cầu report fresh và chụp snapshot của brief. Các bước validation/readiness sau đó không kiểm `report.kind`, nên G1 có thể PASS dù không có output evidence artifact theo contract.

   Cùng thiếu sót áp dụng cho report của các gate khác: snapshot đúng xác nhận file được trỏ tới, nhưng không bảo đảm đó là artifact báo cáo đã khai.

   **Hướng sửa:** bắt buộc artifact tại `report` có kind `evidence`, cả khi thêm record và khi kiểm state. Đây là kiểm tra loại artifact, không phải yêu cầu utility đánh giá nội dung hay authenticate reviewer.

   **Đối chứng:** acceptance receipt, execution receipt G3 và resolution evidence đã có kiểm tra kind. Các kiểm tra đó không áp dụng cho trường `report` chung.

5. **[P2] Symlink nội bộ có thể đưa `.git` vào artifact registry**

   **Locator:** `safe_path()` — kiểm tra `p.parts` trước `.resolve()`; `register()`.

   **Reproducer:** trong project có symlink `metadata -> .git`. Đăng ký đường dẫn `metadata/config` khi `.git/config` tồn tại và không rỗng. Đường dẫn đầu vào không chứa component `.git`; sau resolve, file vẫn nằm trong project root, nên cả hai kiểm tra hiện tại đều cho qua. `register` chỉ chặn thêm tên `project-state.json` và `.foundation.lock`.

   Điều này vi phạm quy tắc artifact không được thuộc `.git`. Một thay đổi metadata Git hợp lệ sau đó có thể gây hash mismatch và chặn toàn bộ state, vì file metadata đã bị đăng ký như artifact bất biến.

   **Hướng sửa:** ngoài kiểm tra đường dẫn đầu vào, kiểm tra cả các component của đường dẫn đã resolve tương đối với root để loại `.git`.

   **Đối chứng:** đường dẫn trực tiếp `.git/config` và symlink thoát root được chặn đúng, như test hiện có. Finding này chỉ xét alias nội bộ và thực thi boundary đã ghi trong contract, không bổ sung yêu cầu chống repository writer độc hại.

Tôi cũng đã đối chiếu accounting xuyên replacement, acceptance binding theo task/attempt, lưu output từng attempt, supersession và reconciliation material findings lịch sử; không có thêm finding đủ căn cứ trong các luồng đó.

**Giới hạn:** không dùng công cụ, chạy test, ghi file, browsing hay delegation; không xác minh lại SHA256 hoặc nội dung checkout. Không có diff để xác định lỗi nào mới được đưa vào. Chưa kiểm chứng reproducer bằng thực thi hoặc crash recovery thực tế. Không có bằng chứng runtime xác nhận override Astra/ultra/priority.