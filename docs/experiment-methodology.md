# Experiment methodology

Dùng để biến kỹ thuật ứng viên thành câu hỏi kiểm được. Chuẩn quản trị này do lab đề xuất; hiệu quả narrative của nó chưa được kiểm chứng.

Trước viết: question → giả thuyết có thể sai → đối chứng công bằng → input/rubric đóng băng → kế hoạch đánh giá → output. Mỗi experiment lưu ID, version/date, owner, source pack, prompt đầy đủ, assumptions, model/config biết/không biết, tool access, raw output và revision tách bạch. Không ghi seed/temperature giả hoặc gọi một turn chat là API run có config đo được.

EXP-001 là paired exploratory drafting trên một chủ đề. Hai phương pháp nhận cùng fact packet, phạm vi, target length, yêu cầu fact/fiction và tiêu chuẩn chất lượng. Baseline A là cách viết conventional có năng lực, không yêu cầu bỏ research hay cố tạo lỗi. B thay đổi cách lập causal/state plan; không cấp cho B dữ liệu hay ngân sách output tốt hơn. Tính công bằng thực tế và deviations phải được ghi, không chỉ mục tiêu thiết kế.

Phân biệt ba loại kết quả: (1) kiểm deterministic như arithmetic/độ dài/coverage; (2) editorial judgment với locator/rationale; (3) hiệu quả người đọc, chưa đo nếu không có audience study. n=1 không cho p-value, interval hiệu quả hay claim vượt trội phổ quát. B có thể hòa/thua. Nếu score lệch nhỏ hơn khác biệt giữa raters, không giải thích quá mức.

Rerun: dùng file/version/hash và prompt đã khóa, cùng model snapshot/config nếu có. Không biết exact snapshot/config → chỉ procedural replication; không hứa bit-for-bit. Không dùng output đã sửa làm “raw generation”. Lưu protocol deviations và việc reviewer biết điều kiện. Experiment về sau nên counterbalance thứ tự, nhiều seed/replicates, nhiều genre, rater độc lập, held-out cases và negative results; đó là đề xuất Phase 01, chưa thực hiện.

Kết thúc: đánh giá từng giả thuyết, lỗi, alternative explanations (model/context/author/order/budget/rater), bài học và điều gì cần thêm bằng chứng. Không dùng một demonstration để tự động admit skill. Protocol cụ thể: [EXP-001](../experiments/EXP-001/protocol.md).
