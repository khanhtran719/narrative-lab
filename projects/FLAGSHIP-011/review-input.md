Bạn là critic biên tập độc lập A2 trong một context mới, không phải tác giả. Task n011-editorial-1, actor n011-independent-critic-1. Đây là generic specialist task dùng S3 hiện hữu, không phải một configured custom role. Đọc toàn bộ actual draft dưới đây theo brief trước khi kết luận. Không đọc development notes, journey map, review cũ hoặc các dự án khác. Không sửa file, không tạo agents, không chạy code, không nghiên cứu mới. Chỉ trả báo cáo tiếng Việt khoảng 1200–1800 từ, không rewrite toàn script. Thời hạn tối đa 450 giây. Không có verdict mong muốn.

Báo cáo cần: identity, hash/version, phạm vi toàn bản hoặc thiếu cụ thể; nhận định own brief; strengths với locator chương/cụm câu; findings có id N011-ED-xx, severity Critical/Major/Minor, confirmed, material_hold, affected=[draft], locator, vấn đề/ảnh hưởng/sửa/tiêu chí kiểm/đối chứng; kết luận và giới hạn. COMPLETE là đọc/review xong, không là tác phẩm được chấp nhận. Không có quota findings. Phân biệt góp ý thẩm mỹ với blocker, không gọi luật/số liệu sai khi chưa có căn cứ. Không suy hiệu quả người nghe hay measured duration.

Sau lần đọc own-brief, nếu cần kiểm số, được đọc duy nhất projects/FLAGSHIP-011/ledger.json hoặc source-register.md và phải khai scope; không dùng công cụ nếu packet đã đủ để làm editorial. Các tài liệu kế tiếp là input trọn vẹn; không phải chỉ tóm tắt. Hash xác định bytes, không thay nghĩa vụ đọc.


===== studio/core-identity.md | FULL | sha256 d2d43562616d320af4002e888cf714dd4c8c12892e3e81ab689adb86d21834dc =====

# Core identity

Narrative Lab mặc định viết **Immersive Business, Career & Life Journey Storytelling**: người có năng lực ban đầu, **ambition, vision, experience gap**, chủ động gây dựng một tương lai khác. Khi đổi vị thế, họ gặp thị trường, con người, thể chế và nguồn lực có giới hạn; tri thức làm thay lựa chọn và hệ quả. Kết cho người nghe cân nhắc được/mất. Không bắt mở doanh nghiệp, tăng quy mô, thành công, thất bại hoặc một trình tự chương.

User có thể override genre/perspective/scope rõ ràng. Ngôi hai là default; không bảo đảm immersion. Bản sắc không phải plot template. Tham vọng có thể nhỏ nhưng cụ thể; không xóa ambition/vision/experience gap khỏi brief chính chỉ vì thiếu dữ liệu thiết kế lúc intake.

MUST ở mọi profile: đúng brief; không bịa nguồn/dữ liệu/reviewer; tách SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED/SIMULATION; nhất quán tiền/thời gian/quyền biết; không sao chép reference; đúng version/phạm vi kiểm. Critical và material HOLD chặn G4. Human acceptance chỉ từ human thực sự đọc đúng final. Nguồn công khai không mặc định được tái phân phối.

Nạp cùng mục tiêu hiện tại, scope và permissions trong task. Chỉ mở module tương ứng của [Writing Standard](../standards/narrative-writing-standard-v1.0.md) khi cần. Không media, xuất bản, thay global settings hoặc tự mở phase tiếp theo.


===== skills/narrative-editorial-review/SKILL.md | FULL | sha256 f118d9bb5022e587cf1ffb1a07343971cef92b2131baee2540f46c74bfba0b21 =====

---
name: narrative-editorial-review
description: Critique a complete Narrative Lab script against its own brief, preserve useful passages, and hand off actionable version-bound findings to the writer. Use for independent draft/final editorial review, not writing or source-only fact checking.
---

# S3 — Independent script critique (experimental, repo-local)

Use [Editorial Standard EDR1–4](../../standards/editorial-standard-v1.0.md) and the selected brief. Load relevant [writing sections](../../standards/narrative-writing-standard-v1.0.md) only when a finding needs them. This packages an existing review procedure; it is not a validated narrative technique or publication approval. No global install or autonomous model dispatch.

## Entry and reading

Require whole actual script, stable artifact ID/version/hash, own brief/perspective/duration, author identity and review execution identity. A fresh actor is required for independent review; author self-review remains useful but cannot grant G3. If text is missing, truncated or only summary, return BLOCKED/PARTIAL and exact missing scope. Do not infer full read from a file hash, tool exit, or summary. Read in bounded chunks until every passage is present, or consume a complete supplied packet; retain read ranges and exact bytes hash. This step applies even when previous scores/reports exist.

First read the script and brief without desired verdict, development log, scores or seed oracle. Source/ledger context may then be opened for specific factual uncertainty. If caller supplies old opinions, disclose contamination; do not pretend blindness. Do not load the historical corpus by default.

When comparative scope is explicitly assigned, first complete the own-brief reading, then use the supplied index and selected actual passages of a relevant prior work. Keep own-brief judgment separate from portfolio concerns. Identify useful similarity, possible loss of individuality and counterevidence where supported; no finding quota. Repeated motifs, decent protagonists, chronology and quiet endings may remain appropriate. Do not force vice, tragedy, non-linearity or a winner for novelty. State which historical excerpts were read; a partial comparison is not a full-corpus review, and similarity is not measured audience boredom.

## Judgment and handoff

Answer whether the actual choices, knowledge, constraints and ending deliver the brief. A workplace drama need not teach business economics; a quiet passage may establish a person, time, contrast or payoff. Protect concrete strengths and counterevidence. Missing optional structures or a guideline SHOULD alone is not a finding. No quota of findings, no forced winner, no total score, no claimed audience response.

Prioritize actionable findings. Each includes stable ID, severity Critical/Major/Minor, confirmed boolean, material_hold boolean, affected artifact IDs, locator tied to version and short supporting text, summary/problem, impact, proposed change, verification criterion and limitation/counterevidence. Use Critical only for a supported material integrity error; a material uncertainty is HOLD, not confirmed falsehood. Merge repeated instances of one mechanism when useful. Keep suggestions distinct from blockers; do not manufacture legal/practitioner expertise.

Output a review with input snapshots, read scope, reviewer/execution identity, strengths to preserve, findings, disposition for revision, and limits. COMPLETE means completed review, **not** all findings resolved. No canon rewriting or own approval. Return bounded PARTIAL if deadline prevents full review; keep completed findings.

## Foundation integration

Coordinator uses [schema 2 contract](../../studio/contracts.md): register raw/normalized report and actual execution receipt as separate permitted evidence, bind exact snapshots, create G3 assessment with full_read, strengths, structured findings, disposition and execution_receipt. In live projects use independent_review, never fixture. Transfer confirmed Critical/material HOLD into canonical findings with origins `{report_id: snapshot}`, disposition and affected scope before G3 can pass into revision. S3 does not claim that this manual import authenticates the actor or verifies findings.

Writer owns one targeted revision, preserves raw review/draft and gives reasons for accept/reject/defer. G4 remains blocked by unresolved material findings; after changed final, old review is historical and recheck scope must be explicit. If independent reviewer unavailable, retain PENDING; do not change author identity to simulate independence. Runtime budgets/retry and write permissions remain foundation/coordinator responsibilities.


===== standards/editorial-standard-v1.0.md | FULL | sha256 28c30efbc9a01643eb83efe8f4f6ca9b1143ba63232237f5839ddd9f59b6b0c6 =====

# Editorial Standard v1.0

Đọc actual script trước verdict. Đây là tiêu chuẩn review nội bộ, không thay các rubric frozen, không thêm tổng điểm và không phải publication approval. Căn cứ E01/E02/E13–E18 tại [evidence map](evidence-to-standard-map.md).

## EDR1 — Độc lập và phiên bản

Critic do reviewer khác tác giả thực hiện: một agent với context độc lập hoặc một người thực sự đọc bản được giao. Tác giả tự đổi vai ở lượt sau vẫn là self-review. Một model khác không tự bảo đảm độc lập; cùng model với context mới cũng không là human review. Tối thiểu nhận brief đã chọn, actual draft với version/hash và điều kiện cần biết; không nhận điểm cũ hoặc kết luận mong muốn trước khi đọc. Sau nhận định văn bản, mở đúng nguồn/ledger để xét claim. Integrity auditor có thể nhận hồ sơ ngay vì oracle cần dữ liệu. Không gọi đây là double-blind.

Ghi file/version đã đọc, phạm vi toàn bản hay đoạn, tài liệu bổ sung, phương pháp, identity lượt review và hạn chế. Reviewer đọc draft không mặc nhiên review final. Nếu coordinator hậu kiểm sau sửa, gọi self-review. Một fresh final review chỉ cần khi thay đổi lớn làm nhận định cũ hết hiệu lực, lỗi quan trọng còn mở hoặc user yêu cầu; không lặp để lấy verdict thuận.

## EDR2 — Xét cả con người và cơ chế

|Cụm kiểm|Câu hỏi trực tiếp trên đoạn văn|
|---|---|
|Lời hứa/thể loại/tò mò|Câu hỏi được mở có tiếp tục kéo hành trình? Đọc theo own brief trước, mục tiêu lab sau nếu khác. Đoạn chưa trả lời có đáng theo dõi bằng văn bản? Không suy retention.|
|Nhân vật/tham vọng/tầm nhìn/experience gap|Có lý do tin mình làm khác, có cái giá riêng, lựa chọn có agency và sai đúng giới hạn? Người phụ có mục tiêu/quyền từ chối? Không thưởng protagonist luôn đúng.|
|Journey/world/belief/causality|Giai đoạn sau phụ thuộc trước ra sao? Thế giới có lịch riêng? Thành công/sai lầm để lại gì? Thay niềm tin được trả bằng trải nghiệm nào?|
|Nghề/kinh tế/thị trường/pháp lý|Chi tiết nào không thể chỉ thay tên ngành? Kiến thức có đổi quyết định, phát triển tiếp và đúng phạm vi nguồn? Nghĩa vụ có áp dụng đúng thời kỳ/mô hình?|
|Narration/immersion/nhịp|Quyền biết có nhất quán, ngôi hai có agency? Câu nào khó nghe, lặp reflection, quá thận trọng, giải thích sau cảnh đủ rõ, chuyển giai đoạn đột ngột?|
|Tiền/phục hồi/kết|Ai thu/chi khi nào; tăng trưởng có causal bridge; vốn/công/thu nhập khác nhau? Kết nhìn toàn hành trình và còn lựa chọn, hay áp bài học?|

Không cần mỗi chiều có finding hoặc điểm. Ghi đoạn tốt cần bảo vệ, counterevidence và đoạn không đủ căn cứ. So sản phẩm khác scope/concept/perspective là editorial comparison, không causal experiment; có thể tie/không so được. Giữ bất đồng nguyên văn và lý do coordinator chọn xử lý; không lấy đa số làm factual truth.

## EDR3 — Finding có thể hành động

Mỗi finding gồm **ID; severity; locator + version; problem; impact; proposed change; verification criterion; disposition**. Đề nghị sửa chức năng trước câu chữ; không viết lại toàn script nếu vài đoạn đủ. Có thể gộp lỗi cùng cơ chế để tác giả không phải xử lý hàng chục nhận xét lặp.

|Mức|Ý nghĩa và xử lý|
|---|---|
|Critical|Nguồn bịa, claim luật/fact sai có ảnh hưởng lớn, tiền/chronology/continuity mâu thuẫn làm sai quyết định, copy hoặc lẫn fact/fiction gây hiểu nhầm trọng yếu. Chặn final integrity tới khi sửa/thu hẹp. Nghi vấn trọng yếu chưa kiểm là HOLD, không gọi confirmed failure.|
|Major|Genre drift, nhân vật không đáng tin, recovery nhảy cóc, knowledge module hóa, scope/nhịp làm mất lời hứa đáng kể. Cần sửa chính hoặc disposition có lý do và giới hạn bàn giao rõ; không che bằng điểm cao.|
|Minor|Câu chữ, nhịp, lặp, rõ chủ thể ở mức cục bộ. Gom một lượt polish; không mở vòng review mới nếu không đổi kết luận.|

Severity theo tác động, không theo ngành: một lỗi chữ ở số tiền có thể Critical. Ví dụ giả định: `MAJ-01 / draft hash / C8 đoạn đầu`: hợp đồng mới xuất hiện nhưng cả năm đột ngột phục hồi; impact là hiểu sai cơ chế; change nối các đợt giao/thu và năng lực; verify lời kể giải thích được các mốc ledger mà không bịa một khách mua hết. Đây là ví dụ thiết kế, chưa là finding mới của 004.

## EDR4 — Sửa và hậu kiểm

Một lead writer quyết định một vòng revision chính dựa trên các lỗi tác động cao. Giữ draft và raw critique, log nhận/sửa/từ chối có lý do. Sau sửa kiểm điểm đã nêu cùng các phụ thuộc bị ảnh hưởng: một kỳ thanh toán đổi phải rà lại tiền/chronology/câu sau; một câu nói đơn giản không đòi chạy lại toàn audit.

Final integrity ghi **PASS trong phạm vi / FAIL / HOLD / NOT RUN**, oracle, version và limits. Không confirmed Critical mở trong phạm vi kiểm. HOLD trọng yếu chặn G4 tới khi có bằng chứng phù hợp hoặc claim/phạm vi được thu hẹp thực sự và kiểm lại; ghi giới hạn không tự giải phóng HOLD. Có thể giao bản partial để review nhưng không gọi final đã đạt gate. Với bản đủ G4 mà chưa có người đọc, human acceptance vẫn PENDING. Major chưa sửa phải nổi rõ để user quyết định, không tự nói đạt xuất bản.

Textual narration review chỉ đánh giá văn bản; time từ whitespace estimator là estimated duration, không số phút đọc thực. Khi có người đọc/nghe, lưu dữ liệu thực được phép dùng: phiên bản, thời lượng, chỗ vấp/mất mạch, người nghe hiểu gì và giới hạn mẫu. Lời hứa sẽ đọc không là dữ liệu. Không gán các phản ứng mong muốn cho khán giả chưa được hỏi.


===== projects/FLAGSHIP-011/brief-v2.json | FULL | sha256 7e7623be396bd75ec53e31f1f6689ce9c94a7656582392033e0bff38862df2ad =====

{
  "topic": {
    "value": "Kinh tế của một doanh nghiệp sale bất động sản tại Việt Nam",
    "origin": "user"
  },
  "audience": {
    "value": "Người nghe phổ thông",
    "origin": "default"
  },
  "objective": {
    "value": "Immersive Business, Career & Life Journey Storytelling",
    "origin": "default"
  },
  "duration_minutes": {
    "value": 25,
    "origin": "user"
  },
  "geography": {
    "value": "TP.HCM, khu Đông theo địa danh trước 01/07/2025",
    "origin": "author-assumption"
  },
  "period": {
    "value": "Học nghề 2018–2023; chuẩn bị 2024; doanh nghiệp 09/2024–06/2025",
    "origin": "author-assumption"
  },
  "perspective": {
    "value": "second-person",
    "origin": "default"
  },
  "genre": "primary",
  "references": [],
  "constraints": [
    "Only projects/FLAGSHIP-011 additions; preserve historical files, architecture, agents, skills and standards.",
    "Independent full draft review; one principal revision; final integrity; G5 pending."
  ],
  "identity_requirements": [
    "ambition",
    "vision",
    "experience_gap"
  ],
  "questions": [],
  "assumptions": [
    "Công ty TNHH môi giới căn hộ thứ cấp đã hoàn thành, không làm chủ đầu tư, không giữ cọc mua nhà. Nhân vật/giao dịch/giá/phí/số liệu đều mô phỏng."
  ],
  "minimum_source_origins": 8
}


===== projects/FLAGSHIP-011/brief.md | FULL | sha256 64811ddebe213d1b9ad41d59f882d4b3783bd5e8c508b1eee8a16aff094034ae =====

# FLAGSHIP-011 — Những căn nhà không thuộc về bạn

Ngày thực hiện: 01/12/2026. Baseline: bc4943c2c70ec3ccf2a137afb2ed0cebed300de3. Yêu cầu người dùng: nghiên cứu và viết tiếng Việt khoảng 25 phút về kinh tế doanh nghiệp sale bất động sản; dùng Narrative Lab hiện có; critique độc lập, revision, integrity; dừng nghiệm thu. Không sửa hệ thống.

## Lựa chọn của tác giả

Ngôi hai; người nghe phổ thông; Immersive Business, Career & Life Journey. Linh, 32 tuổi năm 2024, sáu năm môi giới, có chứng chỉ còn hạn, tự lập công ty TNHH dịch vụ môi giới căn hộ thứ cấp đã hoàn thành ở khu Đông TP.HCM. Thời gian doanh nghiệp 09/2024–06/2025; địa danh theo thời kỳ truyện. Các lựa chọn này là author assumptions, không phải chi tiết user đã chỉ định. Không xây dựng dự án, ôm hàng, nhận cọc mua nhà, kinh doanh sàn giao dịch hoặc làm dịch vụ tài chính. Công ty nhận phí môi giới từ bên bán theo hợp đồng; phần chia cho nhân sự/đối tác là chi phí. Đây là cách hiểu cụ thể của “doanh nghiệp sale”.

Câu hỏi trung tâm: Có thể xây một công ty sống được bằng việc giúp người khác mua bán nhà, khi mình không quyết định được giá, tiền vay hoặc thời điểm họ đổi ý?

Linh muốn đội nhỏ có danh mục căn thật, hiểu người mua đủ sâu và theo giao dịch đến bàn giao; mong tự mua chỗ ở sau nhiều năm dẫn khách xem nhà. Có kỹ năng hỏi, khảo sát và kết nối, nhưng tưởng nắm nhiều căn độc quyền sẽ biến năng lực cá nhân thành dòng tiền đều. Chưa từng trả chi phí cho cả những tháng nhân viên làm đúng mà không có giao dịch. Không biến mọi thất bại thành thiếu đạo đức.

Concept chọn: doanh nghiệp môi giới bên bán, xung đột giữa tốc độ giao dịch, giá kỳ vọng và sức mua; phát triển qua việc học từ người không mua. Đã cân nhắc phân phối sơ cấp (phụ thuộc chủ đầu tư/công nợ dễ lặp tuyến khách lớn cũ) và mua sửa bán (thành đầu tư tài sản, lệch yêu cầu sale). Concept hiện tại cho phép khám phá tính thanh khoản, chi phí tìm khách, chia phí, sàng lọc pháp lý/tài chính, hợp tác đối thủ và động cơ người trả tiền.

Deep profile vì factual legal claims và ledger; coordinator trực tiếp làm S1/S2/S4, một critic A2 fresh context. Tối đa 450 giây/lượt; 1800 giây tổng reservation; không dùng hết ngân sách như mục tiêu. Research bound: tối đa 30 lượt công cụ web, kể cả tìm thay nguồn lỗi; dừng khi cơ chế trung tâm được hỗ trợ. Không fieldwork, không gọi điện người thật.

Thời lượng thiết kế: 5.400–6.200 đơn vị phân cách khoảng trắng, tại 220–250 đơn vị/phút, khoảng 23–28 phút, mục tiêu trung tâm 25. Tốc độ là giả định biên tập, không dữ liệu đọc/nghe đo được.

Mọi nhân vật, tòa nhà, giao dịch, giá, phí, điều khoản, kết quả tài chính là SIMULATION. Luật có scope riêng ở research. Không dùng dữ liệu 2026 như hiểu biết của nhân vật năm 2024. Không sao chép Gold; không tái phân phối raw nguồn. Final sạch, dossier ngoài lời dẫn. G5 chờ user.


===== projects/FLAGSHIP-011/draft-v1.md | FULL | sha256 c9720a3a888a673a0f63d25b81650904bb3677d964d118531462d2310e04ed9c =====

# Những căn nhà không thuộc về bạn

*Một câu chuyện hư cấu về doanh nghiệp môi giới căn hộ tại TP.HCM, từ những năm học nghề đến giữa năm 2025. Nhân vật, giao dịch và số tiền được mô phỏng; đây không phải hồ sơ doanh nghiệp thật hay lời khuyên đầu tư.*

## 1. Chìa khóa của người khác

Người khách đã chọn chỗ đặt bàn ăn. Chị đứng sát cửa sổ, đo khoảng trống bằng hai bước chân rồi hỏi chồng có cần bỏ chiếc tủ cũ không.

Bạn lùi về phía cửa. Sáu năm dẫn người ta xem nhà, bạn biết lúc nào nên thôi nói.

Điện thoại rung. Chủ căn hộ nhắn giá vừa báo sáng nay không còn đúng. Anh muốn thêm hai trăm triệu. Một người quen bảo tòa bên cạnh vừa có căn bán được giá cao hơn.

Bạn gọi lại, hỏi căn nào, tầng mấy, đã ký hay mới đăng. Anh chưa biết. Nhưng anh chưa cần bán nữa.

Trong phòng, hai vợ chồng vẫn đang bàn chuyện chuyển chiếc tủ.

Bạn báo giá mới. Người chồng hỏi lại một lần, rồi lấy điện thoại mở máy tính. Chị vợ thôi đo. Họ cảm ơn bạn đã dành buổi chiều, nói sẽ liên lạc sau. Khi ra thang máy, chị nhìn lại cửa căn hộ, như để kiểm tra mình có bỏ quên gì không.

Bạn tắt đèn, đóng cửa, xoay chìa khóa hai vòng. Căn nhà vẫn ở đây. Công sức của ba buổi dẫn xem cũng đã bỏ ra. Chỉ có giao dịch bạn tưởng sắp hình thành là không còn.

Đầu năm 2024, bạn ba mươi hai tuổi, tên Linh, đang làm cho một công ty môi giới ở khu Đông TP.HCM. Trong túi có chìa khóa của nhiều căn nhà hơn số người bạn thường gặp mỗi tuần. Không chiếc nào mở được một căn thuộc về mình.

Bạn vào nghề năm 2018, sau một thời gian làm dịch vụ khách hàng. Ngày đầu dẫn khách, bạn học thuộc diện tích, hướng cửa và khoảng cách tới trung tâm. Khách hỏi chiều đi làm về có phải vòng xe ở đâu không. Bạn chưa từng đi tuyến ấy vào giờ tan tầm.

Lần khác, bạn đưa khách tới khi người thuê đang ru con ngủ. Chủ nhà đã đồng ý cho xem. Người đang ở thì chưa biết. Bạn đứng ngoài hành lang, nghe cả hai đầu điện thoại đều hỏi tại sao không báo trước.

Dần dần, bạn biết gọi ai trước khi lấy chìa khóa. Biết hỏi khoảng tiền khách có thể dùng ngay, thay vì chỉ hỏi họ muốn nhà giá bao nhiêu. Biết một vệt sơn mới ở góc tường cần được hỏi thêm, chứ không phải tìm cách đứng che nó khi chụp ảnh.

Bạn không trở thành người hiểu mọi thứ. Bạn trở thành người biết việc nào chưa đủ căn cứ để trả lời.

Có những tháng thuận lợi. Bạn đưa mẹ đi ăn bằng tiền một giao dịch vừa xong, thay chiếc xe hay chết máy. Cũng có tháng điện thoại nóng ran mà tài khoản không nhận thêm phí. Về sau, một phần khách đến từ người đã từng mua qua bạn. Bạn thấy năng lực mình đã đủ để chọn cách làm.

Điều khiến bạn muốn ra riêng không chỉ là phần hoa hồng phải chia cho công ty. Bạn muốn làm một đội mà người mua được xem đúng căn đang rao, người bán biết đội đã làm gì, còn nhân viên không phải giấu nhau một số điện thoại để giữ phần công.

Trong hình dung của bạn, nếu gom được một danh mục nhà thật tốt, làm thông tin thật kỹ và theo khách đến cùng, doanh thu sẽ bớt phụ thuộc vào may mắn.

Sau buổi khách bỏ về, bạn bắt đầu nghĩ tới những căn chỉ giao cho một đầu mối bán. Có một thỏa thuận rõ với chủ, chắc hẳn mọi chuyện sẽ khác.

## 2. Một công ty không mua nhà

Tháng tám năm ấy, bạn bàn giao công việc. Danh sách khách của công ty cũ ở lại công ty cũ. Những chủ nhà sau này làm với bạn sẽ phải đồng ý một hợp đồng mới, với một đơn vị mới.

Bạn có bốn trăm tám mươi triệu tích lũy. Ba trăm triệu được dành cho doanh nghiệp. Phần còn lại là tiền sống, để những tháng chưa nhận thu nhập không biến thành lý do phải thúc một người mua nhà quá sức.

Mẹ hỏi mở công ty nhà đất thì ba trăm triệu mua được gì.

“Con không mua nhà. Con trả tiền để làm việc cho người bán nhà.”

Bạn nói câu ấy khá tự tin. Đến lúc tính tiền văn phòng, thiết bị, kế toán, tìm khách và người cùng làm, bạn mới thấy cần giải thích thêm cho chính mình.

Bạn thuê một phòng nhỏ trên tầng hai của căn nhà mặt đường. Không có sa bàn, không có dãy nhân viên mặc cùng màu áo. Ở dưới, cửa hàng điện nước mở từ sáng sớm. Khách tới thường phải gọi để hỏi có đúng địa chỉ không.

Bạn tính bỏ thêm tiền thuê mặt bằng dễ nhìn hơn. Thảo đi xem cùng, đứng thử ở cửa sổ rồi bảo phòng này đủ sáng để khách đọc giấy tờ. Cô không muốn một phần thu nhập của mình bị thay bằng một tấm biển lớn.

Thảo từng làm cùng nhóm với bạn. Cô có chứng chỉ còn hạn, quen kiểm lại thông tin trước khi dẫn khách, và không hứa sẽ theo bạn bằng mọi giá.

“Em cần khoản cố định. Hoa hồng có thì tốt, nhưng tiền phòng em không chờ được đến giao dịch.”

Bạn đồng ý. Cô vẫn được chia phần phí theo công việc đã làm. Khoản cố định mua sự hiện diện và công sức thường xuyên của Thảo, không mua lời cam kết mỗi tháng phải có người ký.

Hai người mất vài buổi để nói rõ những chuyện trước đây thường bỏ qua: khách do ai tìm, ai theo hồ sơ, nếu hợp tác với bên ngoài thì chia thế nào, khi nào khoản phí được ghi nhận, khi nào được thanh toán. Bạn định viết một trang. Cuối cùng, những tình huống cần phân biệt dài hơn bạn nghĩ.

Công ty được thành lập và chuẩn bị điều kiện hoạt động trong tháng chín. Giấy đăng ký doanh nghiệp không thay chứng chỉ hành nghề. Cả bạn và Thảo đều kiểm lại thời hạn của mình; quy chế, nơi làm việc và thông tin gửi cơ quan quản lý được chuẩn bị trước khi nhận việc. Tiền phí sẽ đi vào tài khoản công ty theo hợp đồng.

Bạn thuê người làm kế toán, tách phần thuế khỏi khoản có thể dùng. Tiền mua nhà và tiền cọc giữa khách với chủ nhà không chạy qua tài khoản hai người.

Chi cho việc thiết lập, mua thiết bị và cọc văn phòng hết sáu mươi triệu. Một phần còn là máy móc và tiền cọc có thể nhận lại theo hợp đồng. Một phần đã đổi thành những công việc xong rồi, không bán lại được.

Ngày mở cửa, Thảo mang tới một cây nhỏ. Bạn đặt nó cạnh bàn tiếp khách rồi nhận ra chưa có khách nào hẹn tới đó.

Buổi chiều, hai người đi bộ quanh những tòa nhà mình chọn làm. Bạn kiểm lại đường vào bãi xe; Thảo gọi một chủ căn đã đồng ý gặp. Văn phòng có thể mở bằng một ngày. Danh mục đáng để người khác tìm tới thì chưa.

## 3. Ba mươi triệu đầu tiên

Căn đầu tiên của công ty không đẹp nhất trong danh sách. Đó là căn hai phòng ngủ đã có người ở, chủ chuyển công việc sang nơi khác. Bạn từng dẫn khách ở cùng tòa, biết bãi xe giờ nào đông và chỗ đón xe công nghệ khi trời mưa.

Chủ nhà cho phép chụp ảnh nhưng không muốn ảnh gia đình xuất hiện. Thảo đi một vòng, úp những khung ảnh xuống trước khi bạn chụp. Trong bản đăng, hai người ghi cả phần nội thất ở lại và phần chủ sẽ mang đi.

Khách hỏi có thể chuyển vào ngay không. Bạn biết chủ muốn bán nhanh, nhưng chưa biết ngày họ chuyển hết đồ. Bạn gọi hỏi. Hóa ra họ cần thêm ba tuần vì chỗ ở mới chưa nhận bàn giao.

Bạn đưa lịch ấy cho khách trước khi hẹn lần xem thứ hai. Khách đang thuê, còn một tháng mới hết hạn. Một chỗ tưởng là bất tiện bỗng vừa với lịch của họ.

Khi các điều kiện đã được hai bên thống nhất và công việc theo hợp đồng phí hoàn tất, công ty có doanh thu đầu tiên. Căn hộ bán ba tỷ. Phí dịch vụ thỏa thuận là một phần trăm, tức ba mươi triệu trước thuế. Ba tỷ thuộc giao dịch của hai người khác; ba mươi triệu mới là con số bạn cần nhìn.

Một phần phí trả cho người làm giao dịch. Phần còn lại phải gánh những cuộc gọi không được trả lời, buổi xem không thành, tiền đăng tin và chi phí duy trì văn phòng.

Trong mô hình bạn đã chọn, một giao dịch như vậy còn mười tám triệu sau phần chia trực tiếp. Riêng chi phí nền mỗi tháng đã hai mươi bốn triệu, chưa tính quảng cáo và công của bạn.

Thảo gọi báo chủ nhà đã chuyển phí. Bạn bảo tối ăn mừng. Cô chọn quán bún cạnh văn phòng, vì còn phải quay lại rà lịch bàn giao của khách.

Bạn đã nghĩ ngày có tiền đầu tiên sẽ giống một điểm kết. Thảo hỏi số điện còn lại tính tới ngày nào, bộ điều khiển cửa để đâu, ai nhận chiếc chìa khóa dự phòng. Giao dịch đã có phí vẫn còn những việc cần làm cho đúng.

Tháng mười, công ty hoàn thành hai giao dịch. Tháng mười một được ba. Không phải cả ba đều do quảng cáo. Một khách do người đã mua trước đó giới thiệu; một người được Thảo theo từ lúc còn đang cân nhắc nơi làm việc của vợ.

Bạn biết nhiều hơn về từng tòa. Căn cùng diện tích nhưng tầng, đồ để lại, lịch người ở và tình trạng hồ sơ khiến công việc khác nhau. Bạn thôi gửi cho mọi khách cùng một danh sách dài.

Một buổi tối, người mua căn đầu tiên gửi ảnh bàn ăn đã đặt xong. Bạn nhận ra đó là đúng vị trí mình từng đứng để chụp căn phòng trống.

Bạn lưu ảnh sau khi hỏi họ có đồng ý cho dùng không. Trong lần giới thiệu dịch vụ tiếp theo, bạn kể ít hơn về số năm kinh nghiệm, nói nhiều hơn về phần việc đội sẽ theo tới khi người mua nhận nhà.

Ba tháng có kết quả. Lần đầu, ý tưởng về một đội nhỏ không chỉ nằm trong bản kế hoạch. Bạn bắt đầu muốn có nhiều căn hơn để khách tìm tới không phải ra về tay không.

## 4. Căn nhà chỉ một mình bạn bán

Cô Hòa có một căn rộng hơn loại công ty thường nhận. Cô muốn bán để chuyển gần con gái, nhưng chưa chọn được căn sẽ mua tiếp. Bạn tìm đến qua một người quen trong tòa.

Trên điện thoại của cô có ảnh một căn khác vừa rao. Cô lấy giá đó làm mốc. Bạn chỉ ra căn kia ở tầng khác, sửa nội thất khác, và chưa biết cuối cùng có bán được hay không.

Cô nghe, rồi hỏi: “Nếu cháu cũng đăng thấp như người ta, cô cần cháu làm gì?”

Bạn không muốn mất căn này. Cô cho phép quay, chụp, thu xếp người tới xem; hồ sơ ban đầu cũng sẵn hơn nhiều căn bạn đã gặp. Quan trọng nhất, cô đồng ý chỉ giao công ty bạn làm đầu mối trong ba tháng.

Bạn nhận mức giá mà chính mình biết sẽ khó. Bạn nghĩ thông tin đầy đủ, hình ảnh tốt và việc dẫn đúng khách sẽ bù được khoảng cách ấy. Nếu căn này thành công, những chủ khác trong tòa có thể tìm đến.

Thảo hỏi giới hạn chi quảng cáo cho căn này là bao nhiêu. Bạn trả lời một mức, rồi thêm: “Có khách thật thì mình tính tiếp.”

Những tuần đầu có nhiều cuộc hỏi. Người gọi vì thích căn rộng nhưng ngân sách ở mức căn nhỏ. Người muốn xem để so với nhà đang có. Một môi giới khác hỏi có hợp tác không. Bạn đáp đội đang tự tìm khách, để thêm một thời gian.

Bạn không muốn chia phí của một căn mà công ty đã làm rất nhiều việc.

Đến cuối tuần thứ ba, Thảo hẹn được một đôi vợ chồng. Họ xem kỹ, hỏi hồ sơ, hỏi lịch chuyển. Đề nghị giá thấp hơn mức cô Hòa đang giữ. Cô từ chối ngay. Bạn xin thêm vài ngày, tin còn người khác.

Vài ngày thành hai tuần. Bạn thử cách viết mới, đổi vị trí ảnh, tăng ngân sách đăng tin. Những khoản trước đã trả khiến việc dừng lại có vẻ lãng phí. Bạn không nghĩ mình đang liều; bạn nghĩ mình sắp tìm đúng người.

Tháng mười hai, một chủ khác nghe tin căn trong khu được rao cao liền nâng giá của mình. Danh sách công ty vẫn đầy, nhưng những điều kiện bạn từng báo khách đã thay đổi. Có cuộc hẹn phải gọi lại để giải thích trước khi họ xuất phát.

Bạn nói với Thảo rằng thị trường tốt lên thì việc sẽ dễ hơn. Cô mở những trao đổi trong tuần. Giá người bán muốn cao hơn. Tiền người mua có chưa tăng.

Cô Hòa cũng không ngồi chờ bạn. Cô đi xem nhà gần con, thấy giá cao, rồi càng không muốn hạ căn đang bán. Điều mà bạn coi là một lần thương lượng thực ra dính vào một giao dịch khác bạn không được tham gia.

Tối đó, bạn gọi cho cô, định đề nghị điều chỉnh giá. Cô kể về ban công căn gần nhà con gái và hỏi liệu tháng tới bán được không. Bạn nghe hết, rồi chỉ nói sẽ cố thêm.

Bạn đặt điện thoại xuống. Mức tiền cần để giữ lời “cố thêm” nằm ở tài khoản công ty, không ở căn nhà của cô.

## 5. Người muốn mua chưa chắc mua được

Dung và Phúc đến từ một tin đăng khác. Hai người tìm căn đầu tiên để ở. Dung muốn gần trường của con; Phúc nhận làm ca sớm ở phía bên kia thành phố. Họ đã gom tiền nhiều năm, nhưng vẫn cần vay một phần lớn.

Lần đầu gặp, bạn hỏi tổng ngân sách. Phúc nói một con số rồi thêm rằng ngân hàng đang có gói vay tốt. Bạn nghe phần đầu nhiều hơn phần sau. Con số ấy vừa với vài căn đang giữ.

Bạn dành hai buổi đưa họ đi xem. Dung thích một căn có cửa sổ phòng nhỏ nhìn ra khoảng sân thoáng. Cô mang theo thước dây, đo chỗ đặt giường cho con. Phúc chụp đường xuống bãi xe, hỏi giờ mở cổng phụ.

Bạn bắt đầu tính lịch. Chủ có thể ký vào tuần tới. Thảo đề nghị chờ người phụ trách ngân hàng xem hồ sơ trước. Bạn đồng ý nhưng vẫn nhắn chủ rằng khách lần này khá chắc.

Đến khi hồ sơ được xem kỹ, khoản vay ngân hàng sẵn sàng cấp cho trường hợp của họ thấp hơn Phúc dự tính. Một phần thu nhập anh nói tới không được tính như anh tưởng. Số tiền cần bổ sung lớn hơn khoản hai người còn để dành sau khi mua.

Bạn hỏi có thể nhờ gia đình không. Phúc nói có thể hỏi. Dung nhìn xuống tờ giấy, hỏi nếu vay thêm người nhà thì mỗi tháng trả bao nhiêu nơi.

Bạn đang đứng trước một căn vừa với ngân sách trên lời nói của khách. Người ngồi trước mặt bạn thì phải sống với ngân sách sau khi tất cả khoản trả nợ cùng đến hạn.

Thảo kéo lịch ký về trạng thái chưa xác nhận. Chưa có tiền cọc nào chuyển. Bạn mất một cuộc hẹn tưởng sẽ thành, còn hai vợ chồng có thêm thời gian xem lại khả năng của mình.

Họ vẫn muốn mua. Bạn dẫn họ tới một căn nhỏ hơn, xa nơi Dung mong muốn. Lần này, Phúc xin tới từ sáng sớm. Bạn đi cùng anh một đoạn đường anh sẽ phải đi hằng ngày, qua chỗ xe tải xếp hàng chờ rẽ.

Hôm đó, bạn biết một căn rẻ hơn vài trăm triệu có thể đòi người ở trả phần chênh bằng hàng trăm buổi sáng.

Phúc không mua căn ấy. Dung không trách bạn, nhưng cô cũng không tiếp tục đi xem theo nhịp bạn đề nghị. Họ cần nghỉ một thời gian khỏi việc cuối tuần nào cũng chở con tới một nơi mới.

Hai tuần sau, bạn biết họ đang xem nhà với một người quen ở khu khác. Bạn mở cuộc trò chuyện nhiều lần, định gửi thêm căn. Rồi bạn chỉ hỏi họ có muốn giữ liên lạc khi có lựa chọn đúng khoảng tiền mới không. Dung đồng ý, không hẹn ngày mua.

Trong bảng theo dõi, những người như họ từng nằm cùng cột với khách đã được duyệt tiền và đang chọn ngày ký. Bây giờ bạn tách ra. Số “khách có khả năng chốt” giảm gần một nửa sau một buổi chiều.

Không ai mới từ chối thêm trong chiều ấy. Bạn chỉ vừa thôi tính những điều mình chưa biết là tiền sắp về.

## 6. Một tháng không có chữ ký

Tháng hai năm 2025, công ty không hoàn tất giao dịch nào.

Tết làm một số lịch hẹn dời lại. Một chủ chưa muốn nhận giá thấp hơn kỳ vọng. Một người mua chọn căn ngoài danh mục. Bạn không có cách tách chính xác mỗi lý do làm mất bao nhiêu doanh thu. Bạn chỉ biết những việc đang theo chưa đem lại phí trong tháng này.

Thảo vẫn tới văn phòng, gọi xác nhận căn còn bán, sửa thông tin cũ và đi gặp chủ. Bạn vẫn trả khoản cố định đã thỏa thuận. Cô không thể cầm số lần gọi để trả tiền phòng, cũng như bạn không thể mang danh sách khách tiềm năng trả tiền thuê văn phòng.

Một chiều, bạn đề nghị mỗi ngày Thảo phải có thêm một cuộc dẫn xem. Cô hỏi nếu không có căn phù hợp thì dẫn đi đâu.

“Cứ gặp đã. Biết đâu tới nơi họ lại thích.”

Bạn nhận ra mình vừa nói điều từng khó chịu khi còn làm nhân viên. Nhưng câu ấy đã nói ra, và Thảo đã nghe.

Cô lấy cuộc hẹn sáng hôm sau làm ví dụ. Khách cần nhà không có bậc ở lối vào vì bố đi lại khó. Căn duy nhất vừa giá trong danh sách có đúng chỗ đó không thuận tiện. Bạn biết, nhưng đã định để cô dẫn xem rồi tính tiếp.

Thảo không lớn tiếng. Cô bảo cô vẫn đi nếu bạn yêu cầu, nhưng muốn biết công ty tính buổi ấy là phục vụ khách hay hoàn thành chỉ tiêu.

Bạn bỏ cuộc hẹn. Hôm sau, lịch trống nhìn còn khó chịu hơn trước. Bạn phải để nó trống, không gọi một người khác tới lấp vào cho dễ chịu.

Tiền công ty chưa cạn. Đệm bạn chuẩn bị đủ để không phải vay trả lương. Điều khiến bạn mất ngủ là những tháng đã qua có thể tiếp tục lặp lại trong khi bạn gọi đó là đang xây dựng thương hiệu.

Bạn mở phần chi cho căn cô Hòa. Ảnh đã chụp, tin đã chạy, nhiều chiều đã dành. Phí có thể nhận nếu bán được vẫn đẹp. Nhưng những cuộc trả giá gần nhất không tiến sát mức cô muốn.

Khi hết thời hạn đầu mối độc quyền, bạn không xin gia hạn với điều kiện cũ. Bạn đề nghị hai cách: một mức giá để thử trong khoảng thời gian ngắn, hoặc tạm dừng chi quảng cáo trong khi cô cân nhắc tiếp. Cô chọn dừng.

“Cô tưởng cháu kiên trì hơn.”

Bạn không nói rằng cô phải hiểu chi phí của công ty. Cô đã thuê bạn để giúp bán nhà theo điều kiện hai bên nhận, không phải để bảo đảm doanh nghiệp bạn có lời. Bạn gửi lại bản tổng hợp công việc và xác nhận việc kết thúc thỏa thuận. Khoản công đã bỏ không biến thành một hóa đơn mới ngoài những gì đã ký.

Tuần đó, bạn hẹn ăn cơm với một người bạn lâu không gặp. Giữa bữa, điện thoại sáng lên vì một chủ muốn đổi lịch xem. Bạn nhờ Thảo kiểm tra lịch hôm sau, rồi úp máy xuống. Người bạn hỏi dạo này công việc thế nào. Bạn không nói “cũng ổn” như mọi lần.

“Đang học xem việc nào mình nên nhận.”

Ăn xong, bạn vẫn phải quay về gọi cho chủ. Bữa cơm không sửa được doanh thu tháng hai. Nó chỉ khiến ngày đó có một việc không được đo bằng khả năng tạo ra phí.

## 7. Phần phí phải chia

Quân gọi cho Thảo vào đầu tháng ba. Anh làm ở một doanh nghiệp môi giới khác, có một gia đình muốn xem căn trong danh sách của bạn. Lần trước gặp đề nghị tương tự, bạn muốn tự tìm khách thêm. Lần này, bạn hỏi rõ họ cần gì và ai đang làm phần nào.

Quân không gửi cả bộ hồ sơ cá nhân của khách sang. Anh mô tả khoảng tiền, yêu cầu chính và thời gian dự kiến. Khi cần trao đổi sâu hơn, khách đồng ý tham gia cuộc gọi chung. Hai công ty chốt cách phối hợp và chia phí trước khi dẫn xem, không đợi lúc có tiền mới nhắc tới phần công.

Bạn có căn và quan hệ với chủ. Quân có người mua đã tìm hiểu khá lâu. Anh cũng mang tới những thông tin bạn chưa từng hỏi: người mẹ ở cùng cần tới bệnh viện định kỳ; con gái làm tại nhà nên không chỉ quan tâm diện tích phòng ngủ.

Buổi xem, bạn mở cửa rồi nhường cho Quân hỏi khách. Có lúc anh nói ít hơn cách bạn thường nói. Người con gái đứng nghe tiếng ngoài cửa sổ một lúc lâu. Bạn định kể về tiện ích dưới nhà, nhưng chờ cô hỏi xong chuyện căn bên cạnh đang sửa.

Khách có thiện chí. Đến bước chuẩn bị hồ sơ, bản chụp chủ gửi thiếu một trang so với bộ giấy cần đối chiếu. Chủ bảo phần đó không quan trọng. Bạn chưa đủ căn cứ để đồng ý. Hai bên bổ sung và nhờ người có chức năng xử lý hồ sơ xem phần thuộc trách nhiệm của họ trước khi chốt lịch.

Quân mất thêm một buổi. Bạn mất thêm một cuộc gọi không dễ chịu. Người chủ hỏi sao trước kia xem bản chụp đã thấy đủ, giờ lại cần thêm. Bạn phải nhận rằng mình đã kiểm chưa hết.

Trong thời gian ấy, khách vẫn có thể mua căn khác. Không có thủ tục nào làm họ thuộc về bạn.

Cuối cùng giao dịch hoàn tất. Phần phí công ty giữ lại ít hơn nếu tự tìm được người mua. Bạn nhìn khoản phải trả cho bên Quân, rồi nhìn lịch của mình trong tháng. Căn này đã thôi chiếm một hàng “đang cố” kéo dài.

Những giao dịch sau không đến đều như lịch. Tháng ba có ba, tháng tư có bốn. Một phần là khách công ty đã theo từ cuối năm trước; một phần đến qua quan hệ hợp tác. Bạn không coi bốn giao dịch là mức chắc chắn cho mọi tháng tiếp theo.

Hai người cũng từ chối một vài căn. Có chủ không muốn cung cấp thêm thông tin; có căn giá chủ giữ ngoài khoảng những khách đội đang phục vụ. Bạn giải thích phạm vi mình làm được, thay vì nhận hết rồi im lặng cho qua tuần.

Thảo chọn tập trung một cụm tòa đã quen. Cô xin bạn chịu phần trao đổi với các đối tác để mình có thời gian theo khách. Bạn đồng ý nhưng vẫn đôi lần chen vào cuộc gọi của cô, muốn biết tại sao khách chưa chốt. Có lần cô tắt loa ngoài, nói sẽ báo bạn sau khi nói chuyện xong.

Bạn phải học cách không có mặt ở mọi đoạn giao dịch mà vẫn chịu trách nhiệm về cách công ty làm việc.

Cuối tháng tư, công ty bắt đầu trả công đều cho bạn. Khoản vào tài khoản cá nhân là mười triệu. Không phải số tiền lớn nhất bạn từng kiếm trong nghề, nhưng lần đầu bạn thấy rành mạch: phần nhận để sống là tiền công đã tính cho mình, không phải cứ thấy tài khoản công ty còn tiền thì lấy.

## 8. Điều kiện để một căn nhà được bán

Cô Hòa gọi lại vào tháng năm.

Căn gần con gái cô đã tìm được người mua khác. Sau đó, con gái đổi kế hoạch công việc, chưa cần cô chuyển tới ngay. Cô không còn đuổi theo đúng căn nhà từng làm mốc, nhưng muốn sắp xếp lại tiền và chỗ ở trong năm nay.

Bạn không vội nói lần trước mình đã khuyên đúng. Cô đã đi qua một quãng thời gian mà bảng giá của bạn không kể được.

Lần gặp lại, bạn hỏi nếu bán xong thì cô sẽ ở đâu trong lúc tìm căn tiếp theo. Cô có thể ở cùng con một thời gian, nhưng cần thu xếp đồ. Bạn hỏi khoản nào cần nhận vào thời điểm nào. Hai người nói về lịch trước khi nói về một con số mới.

Cô chấp nhận khoảng giá gần hơn với những đề nghị đội đã nhận. Không phải căn hộ tự nhiên rẻ đi vì cô hiểu bài học. Những lựa chọn của cô đã thay đổi.

Bạn đề nghị nhận lại, lần này được hợp tác với các doanh nghiệp khác theo thỏa thuận. Cô muốn biết như vậy có phải ai cũng được đăng hình và đưa khách tới không. Bạn nói chỉ chia sẻ thông tin trong phạm vi đã thống nhất, lịch xem vẫn phải xác nhận. Cô không muốn hàng xóm ngày nào cũng thấy người lạ đứng ngoài cửa.

Người mua sau đó đến qua một đầu mối hợp tác. Họ thích căn, nhưng muốn nhận nhà sớm hơn cô dự tính. Hai bên đã gần nhau về giá, lại xa nhau về thời gian.

Bạn nghĩ tới việc nhờ cô chuyển nhanh, dùng tiền phí của mình hỗ trợ một phần chi phí dọn đồ. Thảo hỏi cô đã tìm được chỗ cất những thứ không mang theo chưa. Bạn chưa hỏi.

Trong phòng có một chiếc tủ gỗ lớn. Cô muốn gửi về quê, người nhận chỉ thu xếp được xe vào cuối tháng. Bạn từng coi đó là món nội thất không để lại. Với cô, nó quyết định ngày có thể trả căn nhà trống.

Người mua thì sắp hết hạn thuê. Bạn đề nghị hai bên nói trực tiếp về khoảng chênh lịch, rồi để họ tự cân nhắc phương án. Họ thống nhất một lịch bàn giao khác sau khi người mua thu xếp kéo dài chỗ ở hiện tại. Các điều kiện được ghi rõ trước lúc ký, không dựa vào câu “đến lúc đó tính”.

Giao dịch này cho bạn một khoản phí. Nó cũng lấy thêm thời gian và phải chia cho người tìm ra bên mua. Bạn không giữ được phần tiền mình từng hình dung khi lần đầu cầm chìa khóa căn của cô.

Tháng sáu, Dung nhắn rằng vợ chồng cô đã chọn mua ở một khu khác. Người quen giúp họ tìm được căn hợp khoản tiền mới. Cô cảm ơn vì lần trước bạn không thúc chuyển cọc khi khoản vay còn chưa rõ.

Bạn đọc tin nhắn cùng một chút tiếc. Hai buổi dẫn xem và những lần gọi vẫn không có phí. Bạn trả lời chúc gia đình chuyển nhà thuận lợi. Không phải mọi người được phục vụ tử tế đều quay lại tạo doanh thu cho mình.

Trong hai tháng cuối, công ty hoàn thành thêm sáu giao dịch, tính cả căn cô Hòa. Có căn do Thảo theo, có căn làm cùng đối tác. Những căn chưa bán vẫn còn trong danh sách, kèm điều kiện chưa gặp được nhau. Bạn đã bỏ mục tiêu phủ kín tất cả tòa nhà trên bản đồ. Danh mục nhỏ hơn, nhưng bạn biết vì sao mỗi căn đang ở đó.

## 9. Căn nhà bạn sẽ ở

Cuối tháng sáu, bạn đến xem một căn hộ cho chính mình.

Chủ nhà mở cửa. Lần này bạn không đứng né sang bên để người khác bước vào trước. Bạn đi thử từ chỗ để xe lên căn, mở cửa sổ phòng ngủ, hỏi những khoản phải trả mỗi tháng. Rồi bạn nói mình đang tìm chỗ thuê thêm một năm.

Trước khi lập công ty, bạn đã hình dung đến lúc này có thể tiến gần khoản tiền mua nhà hơn. Mười tháng qua, đội hoàn thành hai mươi hai giao dịch. Công ty có khách cũ giới thiệu, có những người hợp tác chịu gọi lại, có một người cùng làm biết giữ chất lượng khi bạn không đứng cạnh.

Những điều ấy là thật trong cuộc sống vừa đi qua của bạn. Chúng chưa thanh toán thay một khoản vay mua nhà.

Từ ngày mở công ty đến giờ, bạn mới nhận tổng cộng ba mươi triệu thu nhập cá nhân. Những tháng đầu sống bằng tiền để riêng. Quỹ đó từ một trăm tám mươi triệu còn sáu mươi triệu, sau khi tính cả khoản công ty đã trả.

Bạn không có một khoản lương hai mươi triệu đều đặn như phương án tiếp tục làm thuê từng có thể mang lại. Bạn cũng không biết nếu ở lại, công việc và thu nhập có giữ nguyên suốt thời gian này không. Điều chắc hơn là những đồng đã dùng để sống không còn nằm trong tài khoản.

Ba trăm triệu góp vào công ty chưa có đồng nào được hoàn lại. Tiền vẫn nằm dưới nhiều dạng: tiền hoạt động, khoản phí chưa thu, thiết bị đã dùng và tiền cọc văn phòng. Sau phần phải trả cùng khoản cần giữ riêng, doanh nghiệp còn hơn hai trăm triệu có thể dùng cho công việc tiếp theo. Đó không phải hai trăm triệu bạn được mang đi đặt cọc nhà.

Nếu gom đủ chi phí thiết lập, những tháng quảng cáo nhiều, phần chia phí, công đã trả và hao mòn thiết bị, quãng vừa rồi vẫn chưa tạo ra phần dư đủ để gọi vốn đầu tư này đã được đền đáp. Còn bảy tháng công của bạn chưa được trả. Số nhà bán được không xóa những dòng ấy.

Bạn bàn với Thảo về những tháng tới. Không tuyển thêm chỉ vì tháng tư từng có bốn giao dịch. Không mua một gói quảng cáo lớn để làm danh mục nhìn rộng hơn. Giữ khoản công nền, phần chia rõ và ngân sách thử cho những căn có điều kiện thực sự phù hợp. Nếu kết quả không đủ nuôi cách làm ấy, hai người sẽ phải xem lại quy mô.

Thảo muốn học thêm phần việc hồ sơ mình còn yếu, nhưng không muốn lịch tối nào cũng dành cho khách. Bạn và cô chia những khung giờ trực, để người còn lại có thể rời điện thoại. Khách có thể chọn đơn vị luôn trả lời ngay. Bạn chấp nhận công ty mình sẽ không giữ được tất cả họ.

Trong căn đang xem, chủ hỏi bạn làm nghề gì. Bạn trả lời môi giới bất động sản.

“Vậy chắc em biết nhiều căn bán tốt lắm. Không mua luôn à?”

Bạn nhìn lại căn phòng. Ánh sáng buổi chiều tới được chỗ đặt bàn. Giá thuê nằm trong phần tiền bạn đã tính, còn công ty chưa cần thêm vốn của bạn ngay lúc này.

“Em thuê trước.”

Bạn đọc hợp đồng, thống nhất ngày nhận nhà rồi ký. Sau đó tự đo khoảng trống cạnh cửa sổ, lần này cho chiếc bàn mình đang dùng.

Ngoài hành lang, một gia đình khác bước ra từ căn bên cạnh. Người chồng hỏi người vợ có thích không. Bạn đi qua họ, xuống lấy xe. Chìa khóa căn bạn vừa thuê sẽ được giao vào đầu tháng sau. Những chiếc chìa khóa còn lại trong túi vẫn cần được đưa về đúng chủ của chúng.
