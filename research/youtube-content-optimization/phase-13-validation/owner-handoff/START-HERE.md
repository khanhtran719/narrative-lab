# Bắt đầu tại đây — YTCO Phase 13

**Stage A: READY_FOR_OWNER_VALIDATION.** Hồ sơ đã bàn giao; execution vẫn NOT_RUN. Readiness sau sửa F01–F02 do coordinator xác nhận, không thay thế quyết định owner hoặc outcome người nghe.

Stage A chuẩn bị một vòng kiểm chứng nhỏ cho ba truyện hiện có. **Chưa mở thu dữ liệu.** Master research đã chốt tại bab083d với RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS; việc đó không xác nhận người xem thích bản B/C hoặc phê duyệt production.

## Việc owner cần làm tiếp

1. Đọc [acceptance](../acceptance-report.md) và [review độc lập](../independent-review.md) để biết phần đã chuẩn bị, giới hạn và quyết định còn thuộc owner.
2. Ưu tiên **EXP-HUMAN-001:12 người,6 nghe A002 và 6 nghe B002**. Đây là mẫu formative theo nguồn lực, không có statistical power xác lập. Nếu chỉ đủ 12 người, để concept test chờ. Nếu đủ 18, sáu người khác có thể thử sáu concept card.
3. Cung cấp hoặc ủy quyền riêng các input trong [required inputs](required-inputs.md): hai audio toàn văn cùng delivery, người tham gia đủ điều kiện/consent, facilitator/coders, nơi lưu và ngày kết thúc. Không cần gửi tài khoản/mật khẩu. Agent chưa tuyển người hay tạo media.
4. Khi input đủ, coordinator ghi **collection lock trước phiên đầu**, hash audio/protocol, hạn dừng và lịch allocation; chỉ lúc ấy mới bắt đầu Stage B. Đọc [protocol 002](../protocols/EXP-HUMAN-001.md). Participant chỉ nhận [participant guide](participant-guide.md), audio được cấp và câu hỏi; không nhận repo/oracle/mapping.
5. Đưa dữ liệu thực đã loại thông tin nhận dạng về đúng template/phiên bản. Stage C phân tích từng stream có input phù hợp theo kế hoạch khóa trước đó; không sửa primary sau khi thấy kết quả. Kết quả giữ A hoặc INCONCLUSIVE đều hợp lệ.

Nếu muốn tận dụng video đã xuất bản, dùng [Studio export guide](studio-export-guide.md) độc lập với thử nghe. Chưa có media/analytics thì giữ UNKNOWN; không cần xuất bản video mới. Video tham chiếu là case homestay, không mặc định cùng ba script đang thử.

## Gói dùng đúng vai trò

Dùng [collection lock template](../templates/collection-lock-template.json) và [session log](../templates/session-log-template.csv) khi có dữ liệu thật. TEMPLATE_NOT_LOCKED không phải phiên đã mở; cần ngày kết thúc, người giữ dữ liệu, consent, audio fidelity và hash trước participant đầu tiên.

- **Coordinator:** [validation plan](../validation-plan.md), [allocation](../allocation-plan.md), [audio manifest](../listening-stimulus-manifest.json), [concept mapping](../stimuli/concept-mapping.json), [screening/consent](../protocols/screening-consent.md).
- **Facilitator:** protocol, phiếu theo dõi, đúng audio/card; không xem trước đáp án trong lúc phỏng vấn và không đọc condition cho participant.
- **Coder:** [coding guide](../comprehension-coding-guide.md), raw R00 khử nhận dạng và template; chưa xem mapping/A/B hoặc secondary trước khóa primary coding.
- **Analyst:** [listening analysis](../listening-analysis-plan.md), [concept analysis](../concept-analysis-plan.md), [data dictionary](../templates/data-dictionary.md). Raw/coder 1/coder 2/hòa giải giữ riêng, không đổi raw để hợp kết quả.
- **Repository Evaluation tương lai:** [evidence contract](../external-evaluation-handoff.md), chỉ artifact/hash/evidence tổng hợp không nhận dạng. Không cần API hay cài toolkit.

Các nhận xét AI, lựa chọn concept, hiểu sau gợi, nhớ tự do, hành vi trong buổi thử và analytics YouTube là các loại bằng chứng khác nhau. Không chuyển READY thành EXECUTION_COMPLETED. Owner acceptance Phase 13 vẫn PENDING; không tự cấp G5 hoặc sửa hệ thống.
