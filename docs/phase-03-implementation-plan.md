# Phase 03 — kế hoạch triển khai, chưa thực hiện

Ngày 30/11/2026. Đề xuất sau [Phase 02.5](phase-02.5-final-report.md), để người dùng quyết định phạm vi thử nghiệm sau khi đọc Standard và Blueprint. Chưa tạo FLAGSHIP-005, production agents hoặc skills. Điểm vào: [standards](../standards/README.md).

## Điều kiện bắt đầu

Người dùng chấp nhận hoặc sửa tiêu chuẩn nội bộ, mapping đề xuất F62–F68 và hướng kiến trúc. Không cần giả rằng mọi finding đã được giải quyết. F21–F28 giữ UNMAPPED đến khi có định nghĩa gốc. Chọn một nhiệm vụ pilot, quyền nguồn và phạm vi human review khi Phase 03 được giao; chưa tự chọn hoặc viết pilot trong Phase 02.5.

Phân biệt công cụ vận hành thử nghiệm với nhãn `Validated-in-scope` theo [admission policy](skill-admission-policy.md). Khi bằng chứng chưa đạt điều kiện admission, chỉ thử có giới hạn trong ủy quyền mới; không đổi nhãn để lách policy. Tái sử dụng coordinator và global specialists trước khi cân nhắc một role critic riêng.

## Các bước và quan hệ phụ thuộc

Các smoke tests dưới đây đều **PROPOSED / NOT RUN**. Dùng fixture mới có quyền hoặc bản sao cục bộ; không sửa frozen artifacts. A0–A3 và S1–S4 là ID trong [agent proposal](../architecture/agent-catalog-proposal.md) và [skill proposal](../architecture/skill-catalog-proposal.md), chưa phải cấu hình thực thi.

| Bước | Phạm vi, năng lực và phụ thuộc | Deliverable và smoke test đề xuất | Acceptance và human review |
|---|---|---|---|
| 03.1 Foundation and orchestration | A0, tái sử dụng expert-orchestration; sau khi người dùng mở Phase 03. | Gói nhiệm vụ ngắn: ownership, version, quyền, output, hạn mức tổng thời gian/lượt truy xuất và stop. Thử stale hash, quyền ghi của reviewer, ngắt nhiệm vụ và chạm hạn mức; retry tính trong cùng hạn mức, kết quả thiếu phải trả PARTIAL kèm synthesis/gaps. | Đúng quyền thực và không báo hoàn tất sai. Người dùng quyết phạm vi pilot; không thêm approval cho từng thao tác thường lệ. |
| 03.2 Research capabilities | A1 từ global research_assistant, S1 thử nghiệm; sau 03.1. | Research packet có nguồn, cơ chế và giới hạn. Thử nguồn đăng lại, abstract-only, luật sai kỳ, claim thiếu nguồn. | G1 đủ trong brief; không bù quota bằng nguồn yếu. Hỏi người dùng nếu cần đổi địa phương hoặc mục tiêu; practitioner review theo gap. |
| 03.3 Character and world development | A0 với phần thiết kế của S2; sau khi research đủ cơ chế. | Design ngắn về năng lực, tham vọng, đời sống, quyền biết và thế giới. Thử nhân vật làm việc chưa học, hoặc người phụ không có quyền từ chối. | Sai lầm có lý do, không ép biến cố cho đủ checklist. User review concept khi cần lựa chọn ảnh hưởng mục tiêu. |
| 03.4 Journey and story architecture | A0/S2, S4 khi có số liệu quyết định; sau 03.3. | Outline nhân quả, state, ước tính thời lượng, ledger đủ dùng. Thử bỏ payoff, trộn mô hình doanh thu; đồng thời giữ một cảnh yên có chức năng. | G2 đạt brief, có progression và phạm vi hợp lý. Gate nội bộ; không xin phép lại nếu không đổi mục tiêu. |
| 03.5 Scriptwriting | Một lead writer A0/S2; sau G2. | Draft liền giọng của nhiệm vụ đã được giao. Kiểm đúng perspective, phạm vi và state; không chia chương cho nhiều tác giả. | Tự rà không gọi independent review. Người dùng có thể điều chỉnh hướng; chưa cấp trạng thái xuất bản. |
| 03.6 Editorial and integrity review | A2 độc lập/S3; A3/S4 có điều kiện; nhận cùng draft đã freeze. Có thể chuẩn bị contract sớm bằng fixture. | Raw critique và audit đúng phạm vi. Thử profit/cash, luật sai thời kỳ, version cũ, desired verdict, phục hồi thiếu cầu nối; có passage tốt để kiểm overflag. | Đọc actual script, nhận ra lỗi vật chất và ghi phần chưa kiểm. Role critic riêng chỉ tạo khi assignment lặp có ích; practitioner cho claim vượt remit. |
| 03.7 Integration and smoke tests | A0 tích hợp; reviewer giữ ownership riêng; sau 03.1–03.6. | Một revision chính, kiểm phần phụ thuộc và version. Thử draft review không tự phủ final, raw/baseline không đổi, tool thất bại không thành PASS. | G4 chỉ đạt khi không còn Critical hoặc HOLD trọng yếu: phải giải quyết hoặc thu hẹp claim rồi kiểm lại. Chỉ ghi giới hạn không đủ. Bản partial được bàn giao với G4 HOLD; không review vô hạn. |
| 03.8 End-to-end validation | Cùng nhóm nhỏ, S1–S4 chọn lọc; sau G4. | Script, dossier, review và giới hạn; ghi hướng dẫn dùng/bỏ, revision và telemetry thực có. Không suy một output chứng minh hiệu quả phổ quát. | G5 do người dùng đọc actual final. Practitioner/listener chỉ ghi khi có dữ liệu thật. Người dùng quyết giữ, sửa hoặc thu hẹp; không tự mở dự án tiếp. |

## Thứ tự triển khai tối thiểu

Trước đóng gói toàn bộ, thử contract S3/S4 trên vài lỗi có expected outcome rõ và một đoạn tốt cần giữ. Đây là kiểm hành vi công cụ, không validation chất lượng văn chương. Sau đó hoàn thiện S1/S2 cho nhiệm vụ đầu đã được giao; dùng skill-creator khi thực sự viết skill. Không cần cài đủ bốn gói nếu hợp nhất vẫn giữ rõ trách nhiệm.

Nếu mọi concept cùng một plot, xem lại N1/N4 trước khi thêm agent. Nếu đủ nguồn mà người làm nghề không tin, cần bằng chứng hoặc giảm phạm vi claim. Nếu context lớn mà thiếu synthesis, sửa scope/hạn mức/stop trước khi đổi model hoặc xây retrieval. Nếu critic bỏ sót lỗi trọng yếu, kiểm oracle, context và sự độc lập trước khi tăng số reviewer.

Không xây frontend/backend, orchestrator service, vector store, media pipeline hoặc benchmark lớn. Giữ commit nhỏ và artifact phiên bản mới. Quyền ghi, push và liên hệ bên ngoài theo ủy quyền thực. Hoàn tất Phase 03 được đề xuất nghĩa là workflow chạy được trong phạm vi, smoke có bằng chứng và phản chứng, output được người dùng review, failure behavior và giới hạn rõ. Chưa đồng nghĩa production readiness hoặc hiệu quả khán giả đã được xác nhận.
