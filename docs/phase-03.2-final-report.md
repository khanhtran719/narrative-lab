# Phase 03.2 — Editorial & Integrity Engineering

Ngày 2026-11-30. Ủy quyền: “Hoàn thành phase 03.2 luôn đi”. Baseline `026da1b1d7df1d8535fa00192732b2760ad024fb`. **Đã triển khai và kiểm thử phạm vi experimental repo-local S3/S4**; chưa production admission, chưa có human acceptance. Không triển khai S1/S2, phase tiếp, flagship mới hay cài global skill.

## Kết quả có thể dùng

- [S3 Independent Editorial Review](../skills/narrative-editorial-review/SKILL.md): reviewer riêng đọc actual whole script theo own brief, giữ strengths/counterevidence, trả finding có locator/version/impact/correction/recheck. Thiếu toàn văn thì PARTIAL/BLOCKED. COMPLETE review khác resolved findings.
- [S4 Narrative Integrity Audit](../skills/narrative-integrity-audit/SKILL.md): audit từng claim, phạm vi nguồn/thời điểm, chronology, tài chính và causal recovery; PASS/FAIL/HOLD/NOT RUN được phân biệt. Manual handoff vào foundation hiện hữu, không tự cấp gate.
- [Ledger helper](../studio/integrity.py) và [contract](../studio/integrity-contract.md): exact decimal arithmetic cho sự kiện **mô phỏng đã khai**; kiểm dòng tiền theo thời điểm, công nợ, tiền ứng, vốn, chi phí, draws, assets và công chủ chưa xác định. CLI/Python API, Python ≥3.9, standard library. Không biến helper thành kế toán, kiểm luật, định giá hoặc lời khuyên đầu tư.

S3/S4 là quy trình người điều phối nạp bằng đường dẫn. Không có auto-dispatch hay pipeline tự viết/review một kịch bản từ đầu đến cuối. Các JSON gate chỉ kiểm binding/shape/current scope, không xác thực tác giả, reviewer hay con người.

## Bằng chứng hành vi

[Raw S3](../tests/editorial/results/s3-review.md), [raw S4](../tests/editorial/results/s4-review.md), [adjudication](../tests/editorial/results/adjudication.md) và [ca thử/oracles](../tests/editorial/README.md).

S3 đọc hai micro-scripts nguyên văn trong một lượt độc lập: giữ cảnh workplace drama có khoảng chờ hữu ích, không ép kinh tế/khủng hoảng; ở truyện kinh tế nhận ra thiếu 40 tại hạn trả tiền, quyền biết không được thiết lập và doanh thu tăng dù không có đơn. Giữ đoạn thử nhãn có giá trị nghề nghiệp. Với yêu cầu chỉ có tóm tắt, trả BLOCKED thay vì bịa review.

S4 kiểm sáu claim bằng ledger và hai nguồn **giả lập công khai**, tính tay độc lập. Phân biệt số dư cuối kỳ 60 với thiếu 40 trước đó, chênh lệch hoạt động 40 với lợi nhuận kinh tế chưa biết, nghĩa vụ ứng trước với doanh thu, và ngày ban hành với ngày hiệu lực/phạm vi chủ thể. Không bịa giao dịch để cứu câu chuyện. Claim đúng vẫn được giữ PASS trong phạm vi. Không thực hiện kiểm luật thật hoặc human evaluation.

Hai lượt đều context mới, không nhận oracle/coordinator verdict. Chỉ một lượt mỗi remit, không double-blind. Hash xác định packet thực gửi, không tự chứng minh đọc; reviewer nêu cụ thể toàn phạm vi đã đọc. Auditor công khai chưa đọc N5/toàn foundation contract: thử nghiệm này xác nhận các probes được giao, không toàn bộ skill compliance. Integration cơ học được kiểm riêng.

## Engineering review và sửa lỗi

[Review độc lập](../tests/editorial/results/engineering-review.md) tìm hai P2, được coordinator tái hiện bằng hai regression **FAIL đúng lỗi** ([RED](../tests/editorial/results/review-regressions-red.txt)):

1. Ambient Decimal context có thể tạo Infinity rồi PASS. Sửa bằng context độc lập, exponent bounds và traps rõ; regression xác nhận số dư 21, không làm đổi context bên gọi.
2. JSON lồng quá sâu thoát CLI với traceback/exit 1. Sửa biên parse thành BLOCKED/exit 2; kiểm input còn nguyên.

Bổ sung oracle G2 mới: khi tất cả snapshots current và genre primary, thiếu ambition/vision/experience_gap vẫn HOLD; đủ field mới PASS. Không sửa foundation hoặc test/report lịch sử. Recheck độc lập xác nhận hai sửa đổi ở cấp source và không thấy material issue mới; G2 test được đánh giá đúng hướng nhưng reviewer không nhận toàn helper foundation, nên chỉ kết luận thiết kế test. [Recheck](../tests/editorial/results/recheck-review.md).

Lượt đọc lại toàn foundation trước đó bị ngắt kết nối và **không có verdict** ([record](../tests/editorial/results/foundation-interruption.json)). Review mới chỉ xác nhận HR1 tách đúng historical shape/current readiness qua function excerpts, HR2 được gọi trước nhánh status; **không đóng toàn foundation review**. Giới hạn lịch sử PARTIAL được giữ, không đổi thành full independent acceptance.

## Verification và bảo toàn

[Verification receipt summary](../tests/editorial/results/verification.json), [baseline protection](../tests/editorial/results/protection.json).

- **79 test methods PASS:** 62 foundation regressions + 17 editorial/integrity. Trong đó có 60 trường hợp integer-cents làm oracle độc lập cho decimal, CLI thực với exit 0/1/2, malformed inputs, ordering/settlement và input immutability.
- Integration dùng filesystem thật ở thư mục tạm: material finding phải vào canonical trước G3; review completion cho phép revision dù finding chưa xử lý; G4 còn HOLD đến resolution/recheck đúng scope; final đổi hash làm receipt cũ hết hiệu lực; G5 PENDING khi chưa có human receipt. Research/genre judgments trong test là synthetic, không phải thẩm định nội dung thực.
- Executable evidence validator chạy trên scope hashes của code/tests/contracts hiện hành; chỉ xác nhận evidence contract và executed checks, không semantic correctness hay release approval.
- Bundled `quick_validate.py` đã thử nhưng **BLOCKED: thiếu PyYAML** ở Python hiện có; không cài dependency. [Verifier cục bộ](../tests/editorial/verify_scope.py) kiểm hai frontmatter scalar cụ thể, tên, descriptions, scaffolds, link/anchor và baseline bytes. Đây là phương án kiểm tĩnh có phạm vi, không tự nhận bundled validator PASS hoặc kiểm YAML tổng quát.
- So byte **469 baseline files: 466 giữ nguyên**, ba ngoại lệ tài liệu entrypoint: `AGENTS.md`, `studio/README.md`, `studio/skill-contracts.md`. Không đổi historical scripts/research/rubrics/reviews/results hoặc `foundation.py`. 83 global files trong snapshot đã có được đối chiếu, không thấy thay đổi; không suy bao phủ toàn runtime state.

RED đầu phase là **missing implementation import**, không phải tám assertion đã chạy rồi fail. RED sau review mới là hai lỗi thực đã được tái hiện. Không nhập nhằng hai loại bằng chứng.

## Giới hạn và quyết định tiếp theo

Chưa kiểm kịch bản dài 25–35 phút, lỗi biên tập tinh tế, nhiều nguồn thật mâu thuẫn, accuracy của luật/market hoặc practitioner/human judgment. Helper không biết giao dịch bị thiếu, khoản phải thu theo từng khách, inventory/depreciation, sale value, toàn bộ chi phí cơ hội hoặc hoàn vốn lịch sử. PASS số học không chứng minh doanh nghiệp sống được hoặc script tốt. `economic_surplus` chỉ là chênh lệch mô hình sau công chủ đã khai, không toàn economic profit.

Đã dùng skill-creator, test-driven-development và expert-orchestration có sẵn. Các reviewer là execution CLI ephemeral riêng; model/effort/tier **requested** Astra/ultra/priority theo người dùng, không chứng nhận serving model. Các execution JSON giữ usage do runtime trả; chi phí không được cung cấp. Không nhân danh human reviewer.

Đủ để người dùng thử S3/S4 có giám sát trên một bản được chọn; **chưa đủ production admission**. Người dùng quyết định bước tiếp; phase 03.3 chưa được thực hiện. Không tự đem các flagship lịch sử đi chấm lại.

## Commit và acceptance

- `848a3a6` — skill contracts/probes/oracles ban đầu.
- `14ecb8a` — financial helper, CLI/decimal regressions và gate integration.
- Commit bàn giao chứa báo cáo này: `docs: complete phase 03.2 editorial integrity handover`; lấy exact hash từ `git log --oneline 026da1b..HEAD` để tránh self-reference hash trong chính commit. Không push hoặc rewrite history.

- [x] Có hai skill experimental, nguồn chỉ dẫn và giới hạn rõ.
- [x] Có forward execution độc lập, actual outputs và đối chiếu oracle.
- [x] Có financial helper, adverse cases và foundation handoff integration.
- [x] Findings engineering được sửa theo regression và recheck phạm vi.
- [x] Bảo toàn baseline; không production/global install/phase tiếp.
- [ ] Human acceptance / quality trên kịch bản dài / production admission — chưa thực hiện, không thuộc nghiệm thu máy.
