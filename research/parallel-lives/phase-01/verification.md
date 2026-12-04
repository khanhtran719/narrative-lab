# Kiểm chứng bàn giao Phase 01

## Kiểm chứng đợt hoàn thiện A/C/R

[Receipt mới](completion/verification.json) kiểm intake bfac1af, bảo toàn frozen/review/historical receipts, source provenance, counters, JSON và links. Không chạy lại runtime tests vì không đổi code. Global-config drift lịch sử vẫn UNKNOWN; không sửa expected hash cũ. Mọi kết quả và số đếm bên dưới thuộc các lần kiểm trước.


**Kiểm hiện hành sau review 04/12/2026:** [final receipt](review-execution/final-verification.json), [revision check](review-execution/revision-check.json) và [engineering evidence](review-execution/engineering-verification.json). Hai receipt đời trước được giữ nguyên, không reset expected baseline.

Phạm vi mới gồm đúng hai ngoại lệ protected files: `studio/foundation.py` và append `studio/contracts.md`, cùng test mới. Hash 16 frozen samples, raw reviewer output và toàn packet giữ nguyên. Foundation state hợp lệ; review task COMPLETE, G1–G5 PENDING. Runtime test receipts có 65/17/8 tests PASS, focused run 3 nằm trong 65; validator check trên hashes hiện hành PASS. Đây là kiểm cơ học/test có oracle, không independent code review hay production admission.

Bốn derivatives được đọc lại và đối chiếu toàn văn: chỉ tiêu đề/P01/P03 đổi, common P01–P04 vẫn giống nhau, tiền/nợ và endings giữ nguyên. Reviewer gốc chưa re-review derivatives. Local-link check loại các bản instruction bất biến trong packet (relative links ở đó thuộc vị trí gốc); không sửa chúng để làm link check xanh. JSON parse và local paths không kiểm external URL uptime hoặc semantic truth.

Global AGENTS khớp; config khác original manifest nhưng khớp continuation intake, nguyên nhân chưa biết. Master PARTIAL ở A/C/R; human acceptance PENDING. Các kết luận “không runtime change”, “editorial BLOCKED” bên dưới chỉ thuộc lịch sử trước gỡ chặn.

## Các lần kiểm lịch sử — giữ nguyên nội dung

Bản kiểm ban đầu bên dưới được giữ như lịch sử. Continuation dùng [receipt mới](supplement/verification.json): đọc lại hash baseline, frozen packet, global fingerprints, JSON và local links sau cập nhật A/B/C/M/R. Receipt mới không thay `verification-data.json` hoặc baseline manifest cũ. Kiểm mới là self-verification cơ học/provenance, không independent editorial review.

Ngày04/12/2026. Kiểm tra prose/artifacts theo phạm vi, không software runtime testing. Actor: coordinator/tác giả; không independent QA/editorial reviewer. [Dữ liệu thực](verification-data.json) ghi hashes/counts/check outputs. Snapshot nội dung và status được kiểm trước commit đóng gói; commit cuối nhận biết từ Git log, không tự nhúng hash tương lai.

## Baseline repository và ngoại lệ cấu hình toàn cục

PASS:1.020 protected tracked files khớp SHA256 đầu nhiệm vụ; diff so baseline chỉ chứa file mới trong hai allowlisted destinations. S1–S4, standards, foundation, historical scripts/states/receipts và AGENTS repository không đổi.

PASS: global AGENTS fingerprint khớp. **FAIL đối với kiểm tra global config equality:** fingerprint hiện khác snapshot đầu. Chỉ có hash ban đầu, không có raw backup nên không xác định trường nào đổi hoặc ai/tiến trình nào đổi. Task không chủ động ghi global config; đây không là bằng chứng đủ để quy nguyên nhân ra ngoài. Không đọc/lưu nội dung config vào report, không restore, không reset baseline manifest. Lần kiểm đầu dừng ở assertion global equality; lần bàn giao giữ đúng exception này thay vì đổi expected hash để PASS.

## Frozen samples và experimental controls

PASS cơ học:16 files khớp SHA256/bytes/paragraph counts trong freeze; body376–585 whitespace units, tổng7.411. Oracle: parse Pxx bodies rồi split() và SHA256.001: exact multiset bảy paragraph bodies khớp giữaQ17/Q42/Q63.006: bốn đoạn đầu byte-identical; title/ID khác theo thiết kế.

Self-check nội dung:004 giữ initial200,loss120/gain80,end80/280,nợ0;005 cùng opening60/order100/material70,dates0/30/34/60,bridge10;006 giữ cash180/320,debt0/80 và hai quyết định. Oracle nội dung là các đoạn actual samples chỉ tại [results](experiment-results.md), không tuyên parser tự hiểu ngữ nghĩa tiếng Việt.002 đổi ontology/relations,003 đổi micro-action và length: confounds đã khai, không xác nhận perfect isolation.

## Phép tính mô phỏng

PASS arithmetic:005 An cash40/40/40/90, Tú20/0/0/90 ở ngày0/30/34/60; Tú cần10 financing ngày30 và trả ngày34.100−70=30 trước chi phí khác;90 chứa vốn60.004:200−120=80;200+80=280.006:cash trừ stated debt180/240, không tổng net worth.010 S0–S4 công thức và cash-gap khớp; S2/S3 bridge15 vượt cap10 nên endpoint chỉ conditional. S5 đổi cọc làm An thiếu10 từ ngày0 tới34, không thể bắc bằng quỹ4ngày; Tú kết90 và đệm40.

Chưa kiểm market realism, giá/thuế/lãi thật, legal compliance hoặc mọi nghĩa vụ bị loại khỏi toy model. Lỗi thời điểm phí S4 trong draft proposal đã sửa trước bàn giao thành trả cuối ngày60 sau thu khách; samples không bị đổi sau freeze.

## Sources, locators và phạm vi kết luận

R01–R12/P01–P18 có URL, nguồn/ngày hoặc unknown, access level, locator, limitations, independence groups và research-question mapping. Market JSON giữ25 records với admission/unknowns; không phải25 full-viewings. Internal notes link actual historical passages. Kiểm ở đây là audit provenance/access labels và tính nhất quán nội bộ; không reread tất cả nguồn ngoài hoặc kiểm mọi external URL còn hoạt động. Không claim source nói X tức X verified. Deep15-dimension tables giữ U, không lấp bằng trí nhớ.

Không lưu transcript ngoài, toàn phim/sách, raw request hoặc config content trong các file mới. Source metadata/paraphrase ngắn phục vụ research. Scan phạm vi/paths và đọc diff là kiểm nội dung theo scope, không formal security audit.

## Liên kết, JSON, coverage và Git

[verification-data.json](verification-data.json) ghi kết quả cuối của JSON parse, relative local links/anchors, allowlist paths, source/sample/counts,18 workstream statuses và Git whitespace check. Local links được resolve từ đúng file; external link uptime không nằm trong PASS này. Các path trong checkpoint/freeze/mapping là tương đối. Coverage map giữ source of truth thay file trùng.

Không chạy full Narrative Lab acceptance, runtime tests hoặc automated semantic tests cho prose: không có runtime changes. Không có S3/G3 independent PASS, không G4/G5 mới, không human acceptance. Tổng kết: **repository/artifact mechanical checks PASS trong scope; global config equality FAIL/unknown cause; editorial validation BLOCKED; empirical audience/long-form claims NOT RUN.**

## Lỗi hồ sơ đã sửa trước bàn giao

Link check đầu phát hiện21 liên kết nội bộ đi lên thừa một cấp; chỉ sửa các tài liệu mới trong R&D rồi kiểm lại. Bộ đếm market ban đầu đọc nhầm key `items`; schema thực là `records`, đã sửa phép kiểm, không thay corpus để đạt số lượng. Không sửa frozen samples hoặc các file baseline.
