**COMPLETE trong phạm vi nội dung được cung cấp.** Có hai finding xác định bằng phân tích tĩnh; chưa chạy test.

1. **[P2] API có thể trả PASS với số dư `Infinity`.** Tại [studio/integrity.py:73](review-inputs/studio/integrity.py.txt:73), `localcontext()` kế thừa context của bên gọi, nhưng helper chỉ đặt lại `prec`.

   Trigger: ledger hợp lệ có cash và owner_capital ban đầu `20`, một sự kiện `capital` giá trị `1000`; bên gọi đặt `Emax=2` và `traps[Overflow]=False`. Phép cộng trở thành `Infinity`; kiểm tra cash âm không phát hiện, `findings` vẫn rỗng và báo cáo trả **PASS**, thay vì số dư `1020`. Với trap overflow bật, cùng input hợp lệ gây exception. Lỗi này áp dụng cho API được import trong context như trên; CLI với context mặc định không gặp trigger này.

   **Hướng sửa:** dùng Decimal context độc lập với giới hạn mũ và traps được xác định rõ. Thêm regression thay đổi ambient context, đối chiếu kết quả với oracle chuỗi cố định `1020` và yêu cầu mọi giá trị hữu hạn. Tests hiện tại không kiểm tra trường hợp này.

2. **[P2] JSON lồng quá sâu làm CLI vi phạm contract lỗi đầu vào.** Tại [studio/integrity.py:134](review-inputs/studio/integrity.py.txt:134), `json.loads()` có thể ném `RecursionError`, nhưng nhánh xử lý chỉ bắt `OSError`, `UnicodeError`, `ValueError`.

   Trigger trên CPython: JSON gồm các mảng lồng nhau vượt giới hạn recursion, chẳng hạn khoảng 2.000 tầng với cấu hình mặc định. Đây là input ngoài schema cần trả `BLOCKED`/exit 2; thực tế exception thoát ra, process kết thúc exit 1 và không có JSON report. Caller vì thế không nhận được giao thức phân loại lỗi đã cam kết.

   **Hướng sửa:** xử lý `RecursionError` tại biên CLI thành `BLOCKED`, bổ sung test kiểm tra exit code, JSON output và việc giữ nguyên input. Test CLI hiện tại chỉ bao phủ JSON sai cú pháp và duplicate key ở nhánh malformed input.

**HR1:** Không xác nhận lỗi lịch sử còn tồn tại trong các excerpt. [validate_details — G2](../../../studio/foundation.py:413) không dùng genre hiện tại để bắt buộc các field primary trong record lịch sử; field xuất hiện vẫn được kiểm kiểu. [gates — G2](../../../studio/foundation.py:506) yêu cầu chúng khi brief hiện tại là primary, sau kiểm tra freshness.

Tuy nhiên, [test HR1](../../../tests/foundation/test_hardening.py:269) chưa chứng minh riêng yêu cầu readiness này: sau đổi brief, các binding cũ đã stale nên G2 không PASS ngay cả nếu bỏ nhánh yêu cầu field primary. Cần thêm trường hợp G1, architecture và assessment đều current: thiếu field primary phải HOLD; bổ sung đủ mới PASS. Đây là giới hạn oracle, không phải lỗi readiness đã xác nhận.

**HR2:** `finish()` gọi `validate_acceptance()` trước nhánh COMPLETE, phù hợp việc từ chối acceptance malformed trên các đường PARTIAL/BLOCKED/FAILED. Test được cung cấp kiểm tra JSON hỏng; nhận xét này không xác nhận toàn bộ binding hoặc atomic persistence.

Không phát hiện thêm lỗi material trong hai skill và contract được nhúng. Với Decimal context mặc định, giới hạn 10.000 events và amount đã khai cần tối đa 29 chữ số cho các tổng, nằm trong precision 40; thứ tự cùng ngày được contract xác định rõ là thứ tự khai báo. Oracle integer cents độc lập cho các phép tính nó thực sự kiểm tra.

Đây không phải kết quả suite đã chạy hay phê duyệt production. Review toàn foundation trước đó **vẫn chưa hoàn tất**; nhận xét HR1/HR2 không đóng review ấy. Không có bằng chứng runtime để xác nhận override Astra/ultra/priority.