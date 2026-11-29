# Calibration snapshots và đường dẫn

`rubric-candidate-v0.1.md` và `rubric-calibration-revision1.md` giữ nguyên bytes rubric tại thời điểm chấm. Các relative links bên trong hai bản chụp vẫn tính từ thư mục nguồn `benchmarks/`, không phải thư mục lưu snapshot. Do đó bốn link trong hai snapshots không mở đúng khi click tại chỗ:

- `script-quality-rubric.md` trỏ tới [rubric integrity](../script-quality-rubric.md).
- `calibration/protocol.md` trỏ tới [protocol calibration](protocol.md).

Không sửa snapshot sau chấm để làm đẹp link; đây là ngoại lệ được ghi nhận trong verification. Rubric hiện hành ở [narrative-quality-rubric.md](../narrative-quality-rubric.md), freeze và hash ở [final-freeze.json](final-freeze.json). `samples.md` giữ một dòng trống ở EOF đã freeze; formatting warning này không làm thay nội dung chấm. Không dùng ngoại lệ này cho links sai trong tài liệu mới.
