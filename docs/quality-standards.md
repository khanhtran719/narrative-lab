# Quality standards

Dùng như gate editorial và nghiên cứu. Điểm theo [rubric](../benchmarks/script-quality-rubric.md) là chẩn đoán, không thay điều kiện tối thiểu.

| Gate | Điều kiện | Bằng chứng |
|---|---|---|
| Q0 — Intake | File/source origin, quyền, missing fields minh bạch | Metadata + provenance |
| Q1 — Grounding | Claim quan trọng có nguồn/locator hoặc nhãn SIMULATION; raw không phát tán | Claim ledger + ignore/staging check |
| Q2 — Coherence | Số học, chronology, state và motivation nhất quán trong scope | Bảng tính độc lập + narrative map |
| Q3 — Narrative | Đáp ứng brief, có conflict/causal chain/ending; cân nhắc diễn giải khác | Analysis + rubric rationale |
| Q4 — Editorial | Reviewer chỉ đúng đoạn, lỗi có severity, sửa có disposition | Review + revision record |
| Q5 — Handover | Inputs/prompts/config/outputs/limits truy vết, liên kết hợp lệ | Manifest + verification + report |

Critical failures: nguồn bịa; dữ liệu tài chính mâu thuẫn; chronology sai; factual claim quan trọng thiếu hỗ trợ; plot hole lớn; quyết định không motivation; hệ quả thiếu nguyên nhân; nhập nhằng fact/fiction. Open critical failure → FAIL gate, dù điểm cao. Thiếu evidence để đánh giá → BLOCKED/NOT ASSESSED, không tự pass hoặc gán zero như đã chứng minh kém. Đánh giá quality và compliance brief ghi riêng.

## Editorial workflow

Đọc một lần như người đọc → lần hai trace cause/state/motivation → đối soát số liệu/claims → line edit (câu, từ, density, chuyển chương) → tìm counterinterpretation/chi tiết thừa → kiểm kết thúc có trả câu hỏi và giới hạn → chốt. Ghi nhận vấn đề ở cả A và B; không sửa A thành yếu để B thắng. Review độc lập khác self-review; blindness chỉ được claim nếu reviewer thực sự không biết điều kiện.

Thời lượng dùng độ dài như proxy cho đến khi có đọc thử; curiosity dùng nhận định văn bản cho đến khi có người đọc/audience data. Không gọi retention, cảm xúc đo được hoặc chất lượng phổ quát từ một lượt chấm AI.

Bàn giao Phase 00 đạt khi checklist trong báo cáo đã đối chiếu và phần chưa đạt được công khai. Kịch bản baseline có thể còn điểm biên tập chưa tối ưu; đó là dữ liệu để học, không nhất thiết là production script.
