# Phase 00 — verification record

Ngày kiểm tra: 2026-11-29, Asia/Ho_Chi_Minh. Mục đích: phân biệt artifact tồn tại, kiểm tra đã chạy, giới hạn chưa kiểm và acceptance của người dùng. Receipt máy đọc: [verification-receipt.json](verification-receipt.json). Review biên tập riêng: [independent-review.md](independent-review.md).

## Gates theo sub-phase

| Gate | Trạng thái | Bằng chứng thực tế | Phạm vi |
|---|---|---|---|
| 00.1 — Foundation | PASS | Workspace trống ban đầu; Git main khởi tạo; đủ 13 đường dẫn thư mục chính/subtree yêu cầu, AGENTS/README/CHANGELOG | Kiểm filesystem và đọc nội dung; không đánh giá phần mềm vì không có runtime |
| 00.2 — Governance | PASS | Đủ 9 tài liệu; coordinator đọc chéo scope, labels, quyền quyết định, DoD và admission | Self-review; không nói mọi tài liệu có reviewer thứ hai |
| 00.3 — Corpus/templates | PASS | Đủ 6 templates; YAML parse bằng Ruby/Psych; case metadata/map đủ root keys trong template | Parse/contract shape không chứng minh nội dung narrative đúng |
| 00.4 — CASE-001 | PASS có giới hạn | CSV 769 dòng nội dung, Index 1–769 liên tục, hash/bytes; 0 interval sai, 768 cặp cue liền kề chồng lấn; locator audit + independent sample | Đọc toàn file do analyst báo và có dossier; ngoại kiểm/alignment chưa hoàn tất |
| 00.5 — Discovery | PASS | Đủ 6patterns, mỗi mục có ID/name,13 trường còn lại và status/validation; source locators, synthetic counterexamples và experiment proposal | 5 Candidate + 1 Hypothesis; không validated hoặc production skill |
| 00.6 — Rubric | PASS | 8 chiều, tổng trọng số 100, 5 neo/chiều, 8 CF; NE không tự cộng, critical override | Rubric thiết kế nội bộ, chưa hiệu chuẩn rater/audience |
| 00.7 — EXP-001 | PASS cho exploratory execution | Freeze trước hai author invocations; A 564/B 588 units; initial=final bytes;1 draft/condition; two scripts+notes+config+review | Không suy hiệu quả nhân quả/phổ quát hoặc equal compute |
| 00.8 — Expansion | PASS cho shortlist | 12 REF-ID duy nhất, nguồn publisher thật,4 publishers, status/quyền/missing fields | Chưa nhận 12 case vào corpus hoặc xác nhận 12 full transcripts |
| Handover | PASS các kiểm artifact đã chạy | Required files, Markdown local links, YAML, arithmetic, frozen hashes, rubric total và ignore/staging | Lịch sử Git trong final report; final commit có thể xem qua git log |

Receipt cuối ghi 20 checks PASS, 117 cặp locator đầy đủ khớp timestamp–Index, 74 local links hợp lệ và 54 Markdown files. “PASS có giới hạn” không xóa các mục blocked/not-run dưới đây. Sub-phase độc lập được làm song song; pattern chỉ rút sau đọc case, baseline chỉ viết sau freeze packet/rubric/protocol.

## Các checks đã thực thi

- Python3 tiêu chuẩn đọc CSV, kiểm sequential Index, interval/timestamp overlap, SHA-256 và byte count. Không sửa raw.
- Ruby/Psych có sẵn parse toàn bộ 5 YAML. PyYAML không có; không cài thêm package. Kiểm root keys actual metadata/map với template, narrative map có 8 state transitions và 15 chapters.
- Python đối chiếu các locator timestamp đầy đủ + Index range với min(Start)/max(End) của dải CSV; timestamp viết rút gọn hoặc chỉ Index được hỗ trợ qua mẫu và đọc dossier, không claim đã máy kiểm mọi câu kết luận.
- Hai khối Python trong [reproduce.md](../experiments/EXP-001/reproduce.md) được chạy nguyên hướng dẫn: freeze hashes, initial/final identity, độ dài và Decimal arithmetic đều PASS. Tháng sự cố 344 đơn; cash surplus 560k trước thuế; accounting −1.44m; cash cuối 10.56m. Không xác minh các giả định thị trường.
- Reviewer độc lập khác tác giả tính lại số học, chấm8 chiều theo anchor, kiểm 8 CF và sample CASE-001; EXP A/B đều 70/100, không confirmed critical failure trong mô hình. Reviewer biết condition, không phải blind hoặc human review.
- Kiểm 12 reference records và quyền/access ghi tách bạch; coordinator bổ sung publisher đa dạng và sửa metadata REF-09 bằng nguồn PBS. Không tự tải/lưu transcript tham chiếu.
- Python quét Markdown local links; placeholder trong templates được nhận dạng là biểu mẫu, không biến thành hồ sơ case thật. Không gọi link web lỗi403/502/cache miss là fabricated source.
- `git diff --check`/`git diff --cached --check`; `git check-ignore KinhTeQuanPho.Script.csv`; `git ls-files` để bảo đảm raw không tracked. Các commit dùng path cụ thể; không push/publish.

## Lỗi đã phát hiện và xử lý

Locator CASE-001 ban đầu có timestamp đảo hoặc chưa khớp dải Index. Analyst sửa theo CSV; metadata encoding sửa thành UTF-8 không BOM, schema đồng bộ template, map bổ sung state transitions. Act III bao phủ đến 717 và coda từ 718, pacing ghi đúng các dải có cue overlap. Reviewer kiểm lại mẫu; details/disposition trong independent-review. Phiếu EXP ban đầu gọi số dòng như số đoạn, sau đó sửa để A có 7 đoạn/B 8 đoạn. Không thay A/B output hoặc input đã freeze; không sửa rubric sau kết quả.

## BLOCKED / NOT RUN / chưa xác minh

| Mục | Trạng thái | Lý do / hệ quả |
|---|---|---|
| Xác nhận YouTube title/channel/date/runtime/alignment | BLOCKED trong phiên | Fetch cache miss; có user metadata và file, chưa media/page verification |
| Quyền tái phân phối raw CASE-001 | UNRESOLVED | Người dùng cung cấp file chưa tự xác lập license; giữ local/ignored |
| Ngoại kiểm toàn bộ pháp luật, giá, app, thống kê ngành của CASE | NOT COMPLETED | Chỉ kiểm metadata một số nguồn pháp lý; claim-specific queue còn mở, không có authoritative reconciliation toàn bộ |
| Research thị trường giặt sấy Việt Nam | NOT RUN | Thử nghiệm cố ý là simulation với source pack kỹ thuật nhỏ; chưa hóa đơn/khảo sát/đo máy |
| Đọc đo thời lượng 4–5 phút | NOT RUN | Whitespace count chỉ proxy; không tạo audio/production |
| Audience effects/retention, human raters, calibration, nhiều topics/replicates | NOT RUN | Ngoài exploratory n=1 đã thực hiện |
| Exact backend snapshot/config, seed/temperature/compute/cost | UNKNOWN | Runtime không cung cấp telemetry; ghi configured role/model riêng |
| Bit-for-bit regeneration | NOT GUARANTEED | Có input/output audit, không đủ model serving config |
| Kiểm nguồn web toàn bộ link còn hoạt động trong tương lai | NOT GUARANTEED | Access record là quan sát tại ngày rà soát, có failed endpoints rõ |
| Software tests/engineering receipt validator | NOT APPLICABLE | Phase 00 là tài liệu/nghiên cứu, không behavior implementation |
| User acceptance và Phase 01 | PENDING / NOT STARTED | Chờ review, dừng sau Phase 00 |

Không có kiểm tra nào trên đây được coi là acceptance của người dùng hoặc quyền xuất bản nguồn.
