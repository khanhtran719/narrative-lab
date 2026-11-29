# EXP-001 — Protocol thử nghiệm thăm dò

Ngày thiết kế: 2026-11-29 (Asia/Ho_Chi_Minh). Chủ đề: **Kinh tế của một tiệm giặt sấy**. Phiên bản protocol: 0.1.

Mục đích: thực hiện một cặp bản thảo có điều kiện đầu vào tương đương, tìm lỗi và khác biệt biên tập đáng nghiên cứu tiếp. Đây là **n=1 chủ đề, một cặp A/B**, không phải thử nghiệm đủ sức chứng minh phương pháp nào tốt hơn một cách phổ quát. Protocol này mô tả thiết kế; trạng thái thực thi và kết quả phải lấy từ manifest/evaluation.

## Câu hỏi và giả thuyết định trước

Với cùng research packet, brief và ngân sách đầu ra, việc yêu cầu mô hình lập trạng thái, quyết định và hệ quả trước khi viết có tạo bản thảo được reviewer đánh giá có nhân quả/nhất quán rõ hơn không?

- H1: B có mức neo Narrative causality và Realism and consistency cao hơn A, không thêm critical failure. Chênh một mức neo ở ít nhất một trong hai chiều là tín hiệu biên tập để khảo sát tiếp; không phải mức ý nghĩa thống kê.
- H2: B duy trì Writing quality và Story structure and pacing bằng hoặc cao hơn A. Nếu thấp hơn, ghi trade-off thay vì gọi kết quả thành công không điều kiện.
- H0 vận hành: không xuất hiện khác biệt theo tiêu chí trên, hoặc khác biệt không diễn giải được do lỗi/điều kiện không tương đương.
- Khả năng phản chứng: B có thể làm lời dẫn nặng giải thích, giảm nhịp kể hoặc tạo cảm giác máy móc; A có thể đạt nhân quả tốt mà không có bước mô phỏng riêng. Không loại các kết quả này.

Đây là giả thuyết về cặp bản thảo cụ thể. Không đặt giả thuyết về retention hay tác động hành vi vì chưa thu dữ liệu khán giả.

## Đầu vào và phạm vi phải khóa

Các tệp của một run: [input-packet.md](input-packet.md), [prompts.md](prompts.md), [run-manifest.yaml](run-manifest.yaml), [version-a.md](version-a.md), [version-b.md](version-b.md), [evaluation.md](evaluation.md). Dùng [rubric v0.1](../../benchmarks/script-quality-rubric.md) cho cả hai.

Trước khi tạo A/B, lưu hash packet, prompts, protocol và rubric; ghi thời điểm khóa trong manifest. Không gọi đây là preregistration công khai. Nếu nội dung đã được tạo trước thời điểm khóa thì ghi đó là thiết kế hồi cứu và hạ mức diễn giải; không dựng lại lịch sử.

Packet cần có:

- Brief: cùng đối tượng người nghe, cùng tiệm giả định, kỳ kinh doanh, điểm nhìn, câu hỏi trung tâm và phạm vi.
- Nguồn thật được kiểm tra, cùng snapshot/ngày truy cập và claim ID. Chỉ dùng nội dung có quyền phù hợp; không mặc định quyền tái phân phối transcript.
- Các giả định mô phỏng có ID, đơn vị, kỳ, công suất, giá/chi phí và sự kiện; không đặt chúng thành dữ kiện thị trường Việt Nam. Phải đủ để tính lại các kết quả quan trọng.
- Ledger chuẩn và oracle số học độc lập với câu văn A/B: doanh thu, biến phí, định phí, công suất, điểm hòa vốn theo định nghĩa đã chọn, dòng tiền/đầu tư nếu sử dụng. Giá trị chưa có không được tự bổ sung khác nhau giữa hai bản.
- Các giới hạn: khoản không mô hình hóa, điều chưa xác minh và điều cấm suy rộng. Nguồn chung có thể hỗ trợ kiến thức cơ chế nhưng không tự xác nhận giá thuê, giá giặt hay nhu cầu địa phương.

Chỉ so sánh khi packet đủ để viết có trách nhiệm. Nếu thiếu số liệu thực địa, có thể chạy như **fictional economic simulation**, nói rõ điều đó ở cả hai bản; không diễn giải Research depth như bằng chứng đã khảo sát ngành.

## Hai điều kiện soạn thảo

| Thành phần | A — Conventional AI Scriptwriting | B — Research-first Narrative Simulation |
|---|---|---|
| Brief và dữ liệu | Toàn bộ packet chung | Toàn bộ packet chung |
| Chỉ dẫn chung | Viết tốt nhất có thể, đúng dữ liệu, có nhân vật/mục tiêu/đánh đổi/hook/kết thúc, không bịa | Y hệt |
| Chỉ dẫn phương pháp | Lập bố cục thông thường rồi viết; được kiểm tra logic và số học | Lập bảng trạng thái → quyết định → ràng buộc → hệ quả, kiểm tra chuyển trạng thái, rồi viết |
| Tiêu chuẩn chất lượng | Toàn bộ rubric, không cắt bớt tiêu chí | Toàn bộ rubric |
| Ngân sách đầu ra | Bằng B | Bằng A |
| Dữ liệu được tự thêm | Không thêm factual claims hoặc con số mới ngoài packet | Y hệt |

A phải là một baseline có năng lực, không bị yêu cầu viết chung chung hay thiếu nghiên cứu. Hai điều kiện khác nhau ở chỉ dẫn phát triển bản thảo, không ở quyền truy cập nguồn hoặc mức quan tâm đến chất lượng. Chi tiết tâm lý/đời thường được thêm chỉ khi brief cho phép và phải là hư cấu, không thay đổi cơ chế kinh tế đã khóa.

Mục tiêu độ dài: **560–650 đơn vị phân tách bằng khoảng trắng** trong phần lời kể/thoại của mỗi bản; loại tiêu đề, nhãn phương pháp và ghi chú reviewer khỏi phép đếm. Đây là proxy dung lượng để nhắm thời lượng **4–5 phút**; tiếng Việt không đồng nhất đơn vị này với từ ngôn ngữ học. Chưa đọc thành tiếng thì chưa xác minh thời lượng. Ghi cùng công cụ/quy tắc đếm cho A/B; nếu lệch dải, sửa giới hạn độ dài theo cùng một quy trình và lưu phiên bản trước sửa. Không chỉnh riêng B sau khi đã xem điểm A.

Sổ phát triển phương pháp nếu lưu phải tách khỏi script và ghi rõ nó có được model tạo hay được coordinator dựng lại. Không coi một rationale viết sau khi có kịch bản là bằng chứng về quá trình nội bộ của model.

## Quy trình thực thi và bảo toàn dấu vết

1. Kiểm tra packet, nguồn, quyền và oracle số học. Khóa các input cùng hash; lưu prompt chính xác, không chỉ mô tả ý định.
2. Ưu tiên hai lượt sinh độc lập cùng model/config, không để lượt sau thấy output lượt trước. Nếu runtime chỉ cho cùng một session hoặc model khác nhau, vẫn lưu cặp bản thảo nhưng ghi rõ contamination/order/model confound; không gọi phép so sánh đã được kiểm soát.
3. Ghi model identifier được runtime xác nhận, công cụ gọi, context thực sự cung cấp, thứ tự chạy, thông số generation được biết. `unknown` cho seed/temperature/system prompt/chi phí không được lộ; không lấy giá trị mặc định tưởng tượng. Role label không thay thế model ID.
4. Lưu output gốc cùng hash. Kiểm tra độ dài và tính hoàn chỉnh; chỉ chạy lại khi vi phạm điều kiện đã định, lưu lý do và tất cả phiên bản. Không chọn bản tốt nhất của B so với lần đầu A.
5. Reviewer áp cùng rubric và critical-failure checklist cho cả hai. Ưu tiên nhãn X/Y ẩn điều kiện nếu reviewer chưa thấy mapping. Nếu reviewer là người soạn hoặc đã biết phương pháp, ghi **unblinded self-review**. Một subagent không biết mapping nhưng vẫn đoán được phương pháp không bảo đảm mù hoàn toàn; ghi giới hạn.
6. Đối chiếu claims/ledger bằng packet trước khi diễn giải điểm. Lỗi critical giữ nguyên trong kết quả gốc, dù sửa sau đó.
7. Lưu điểm theo chiều, bằng chứng đoạn văn, lỗi, giới hạn và kết luận trong evaluation. Giữ cả kết quả gốc và hậu biên tập nếu có; không trộn chúng.

Điều kiện tối thiểu để gọi là **đã thực hiện cặp bản thảo + editorial review**: có input khóa, prompt chính xác, hai output thực, manifest trung thực, kiểm tra số học và review có dẫn chứng. Điều này không đồng nghĩa có một thí nghiệm nhân quả đáng tin hoặc một benchmark đã chuẩn hóa.

## Đánh giá và tiêu chí diễn giải

| Nội dung so sánh | Bằng chứng cần lưu | Giới hạn diễn giải |
|---|---|---|
| Tính chân thực | Đoạn hành vi/quy tắc, claim/assumption ID, biến còn thiếu | Plausibility trong mô hình khác với xác thực thị trường |
| Tính nhân quả | Quyết định, động cơ, phương án không chọn, hệ quả và chuyển trạng thái | Reviewer đánh giá chuỗi kể, chưa đo tác động nhận thức |
| Chiều sâu nghiên cứu | Claim → nguồn → cách dùng; phản chứng/khoảng trống | Cùng packet không cho phép gọi B đã nghiên cứu rộng hơn chỉ vì kể rõ hơn |
| Cấu trúc và lời dẫn | Câu hỏi trung tâm, chuyển đoạn, đoạn lặp, nhịp câu, kết thúc | Chưa có đọc thử thì không xác nhận nhịp/thời lượng thực tế |
| Tò mò | Lời hứa mở đầu, câu hỏi tiếp diễn, payoff | Editorial proxy, không có retention data |
| Nhất quán và lỗi | Ledger, chronology, knowledge state, critical-failure log | Số học đúng không xác minh giả định đầu vào |

Tổng điểm chỉ báo cáo khi đủ tám chiều. Nêu cả chênh từng chiều và critical status; không để điểm tổng giấu lỗi. Không dùng p-value, phần trăm cải thiện khả năng viết hoặc tuyên bố “B thắng” phổ quát từ một cặp. Một kết quả thuận H1 nhưng trái H2 phải được gọi là trade-off. Nếu nguồn chưa đủ, đánh giá phần research là giới hạn hoặc NE theo rubric, không bịa xác minh.

## Confounds và giới hạn bắt buộc báo cáo

- Một chủ đề, một cặp, một lần sinh mỗi điều kiện: không đo được biến thiên của model, tác giả hay thể loại.
- Người soạn/reviewer có thể ưa phương pháp B; biết mapping hoặc xem output trước ảnh hưởng nhận xét.
- Context kế thừa, thứ tự sinh, model khác nhau hoặc sửa prompt sau kết quả làm mất khả năng quy khác biệt cho phương pháp.
- B thêm một bước phát triển nên có thể dùng nhiều công sức/compute hơn; cùng ngân sách output không đồng nghĩa compute bằng nhau. Không có telemetry thì không khẳng định chi phí/độ trễ tương đương.
- Research packet nhỏ và mô phỏng kinh tế tối giản giới hạn tính chân thực; thiếu lao động, thuế, khấu hao hoặc công suất phải được nêu nếu chưa mô hình hóa.
- Rubric v0.1 do lab đề xuất; chưa có hiệu chuẩn người chấm, reliability hoặc kiểm định với khán giả.
- Nếu dùng cùng chủ đề để vừa phát triển vừa đánh giá phương pháp, đây là development evidence; không coi là held-out benchmark.

## Tái kiểm tra và chạy lại

**Tái kiểm tra artifact**: người khác dùng đúng input/output đã lưu để tính lại số học, đếm dung lượng, truy claims và chấm rubric. Đây là mục tiêu kiểm chứng thực tế của Phase 00.

**Chạy lại generation**: dùng đúng packet/prompts/config đã biết trong phiên mới. Model có thể không còn cùng phiên bản và các thông số có thể không được lộ; không bảo đảm output giống bit-for-bit. Những trường `unknown` là giới hạn tái lập phải giữ nguyên, không suy đoán để điền.

Đề nghị sau Phase 00, chưa triển khai tự động: nhiều chủ đề và thể loại có holdout, nhiều lần sinh cùng cấu hình, phân bổ thứ tự, reviewer độc lập/mù phù hợp, hiệu chuẩn rubric và thử đọc với khán giả có đồng thuận. Chỉ thiết kế agents/skills sau khi có bằng chứng nhiệm vụ lặp lại và lợi ích vượt chi phí; EXP-001 đơn lẻ không đủ admission.
