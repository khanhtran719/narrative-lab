# Phase 02.1–02.2 — Business Journey Pilot

30/11/2026, Asia/Ho_Chi_Minh. Hoàn thành duy nhất **[FLAGSHIP-003 — Tiệm bánh mì của Hạnh](../projects/FLAGSHIP-003/final-script.md)** để người dùng đọc và quyết định hướng tiếp. Đây là pilot đã biên tập, không tự chứng nhận chất lượng xuất bản, audience impact hoặc production framework.

## Sản phẩm và trải nghiệm được thiết kế

Kịch bản ngôi hai đi qua khoảng18tháng: người phụ quầy tích lũy kỹ năng/vốn, mở tiệm nhỏ, nhận đơn nhóm, phát hiện chất lượng lúc ăn khác lúc giao, gặp kỳ thu tiền không phù hợp, mất đơn lớn rồi tìm lại cách vận hành bằng khách lẻ và nhóm nhỏ. Việc mua vỏ/nhân là lựa chọn năng lực và vốn; câu chuyện không giả Hạnh là thợ làm mọi công đoạn.

Khác FLAGSHIP-002 ở quy mô đời người và sự tích lũy trước cam kết: tiền vốn từng dành cho chỗ ở; kỹ năng bán lẻ không đủ cho đơn nhóm; quyết định giữ quỹ sinh hoạt khiến bỏ lỡ căn phòng riêng; điều kiện của Mai làm thay cách dùng nhân công. Đây là **diễn giải editorial về actual text**, không comparative experiment hoặc kết luận đã đạt trải nghiệm ngang reference.

Final: **5.119 đơn vị cách trắng phần lời dẫn,59paragraph; 5.165đơn vị toàn file**. Ước tính **21,33–25,60phút**, giữ giả định200–240đơn vị/phút từ brief; chưa đo đọc/nghe thật. SHA-256: `8b6000734bdfb170d7b927062850fb90880829798349904d452460805b7133fa`. File sạch, chỉ title, ghi chú hư cấu ngắn và lời dẫn; không mã nghiên cứu, bảng tính hoặc citations xen trong truyện.

## Gold alignment và research

Đọc trực tiếp đủ769dòng transcript gốc `KinhTeQuanPho.Script.csv`; hash `d7a05ce7dc87a988eb825f741068bf7796051803c5d797270999089ad6c9e4af`. **GOLD-REFERENCE-001** là CASE-001 do người dùng chọn làm định hướng trải nghiệm, không chứng nhận factual claims. [Guide duy nhất](../frameworks/business-journey-writing-guide-v0.1.md) nối character/business/knowledge/adversity ở từng giai đoạn với CSV Index và timestamp; experimental, không copy tên bậc, lời văn hoặc tuyến sang quán–mẹ góp vốn–mùa vụ của reference.

[Research](../projects/FLAGSHIP-003/research.md) dùng5nguồn đã mở có phạm vi rõ: VTOS về năng lực nghề, WHO về nguyên tắc an toàn, một nhà đào tạo, một nhà cung cấp và một bài báo tường thuật tiệm cụ thể. Loại claim tỷ lệ thành công thiếu phương pháp và cách bảo quản không phù hợp từ nguồn báo; một trang SBS không mở được nên không dùng làm bằng chứng. Không dùng giá quảng cáo hay số liệu2020 làm giá thị trường hiện tại.

Nguồn hỗ trợ nền nghề và sự tồn tại một số cách tổ chức/cung ứng. **Mọi nhân vật, lời thoại, điều khoản, giá, lượng bán, giờ làm và kết quả là SIMULATION.** Phép tính đúng không xác minh kinh tế ngành. Không fieldwork, phỏng vấn, hóa đơn, khảo sát khách hoặc thử thực phẩm thật. Tháng2–7không có ledger đầy đủ; không tuyên bố hoàn vốn hay đối soát toàn số dư tiền cá nhân.

## Biên tập và kết quả kiểm tra

[Review nguyên văn](../projects/FLAGSHIP-003/editorial-review.md) gồm hai lượt AI độc lập với tác giả: critique whole draft+reference, rồi fresh check whole final+ledger sau sửa. Hai lượt được yêu cầu `gpt-6.1-sol/high` qua CLI ephemeral; serving snapshot không xác nhận. Đây là generic specialist assignment, không tạo production agent/skill hoặc chat sidebar mới. Reviewer không phải người thật; không double-blind, không điểm tổng mới.

Critique đầu chỉ ra personal stakes mỏng, hồi phục thuận, Mai dễ đồng ý và câu meta về “nợ xấu”. [Revision log](../projects/FLAGSHIP-003/revision-log.md) ghi thay đổi từng đoạn: bếp chung/cơ hội thuê phòng quay lại; Mai đòi đủ buổi; thử chuyến40ổ còn dư; có khách không quay lại; sửa diễn đạt chậm thu; cắt lời giải nghĩa và cameo cuối. Draft5.036đơn vị được giữ nguyên, final5.119; tăng chủ yếu bằng lựa chọn/hậu quả, không kéo exposition để đạt budget.

Reviewer cuối không thấy must-fix/HOLD trong phạm vi đã đọc; vẫn thấy giằng co nội tâm mỏng hơn vận hành, nhịp nhiều đoạn đều, F55thiên tổng hợp tiền và F59hơi giải thích. Giữ các giới hạn ấy cho lần người dùng đọc, không thêm một vòng polish tùy chọn để cố có verdict thuận lợi.

|Kiểm tra|Bằng chứng / kết quả|
|---|---|
|Protected baseline|**379/379file** ở `2bd28ac510ddeb384e2b6cfed97aa469c848dd12` giữ SHA-256 nguyênbytes; không sửa/rerun experiment, rubric, research hay flagship cũ.|
|Transcript/quyền|769Index liên tục; raw không tracked và được ignore. Không commit runtime logs chứa transcript.|
|Tiền và lượng|**18/18đẳng thức** khớp inputs ledger; final reviewer replay riêng các số material. Không double-count thuê, không bad debt bịa, không cộng đơn120suất bị từ chối vào doanh thu.|
|Version review|Draft hash đúng input critic; final hash đúng input recheck. Raw draft review giữ nguyên prefix; raw final recheck giữ nguyên suffix sau separator.|
|Độ dài / lời dẫn|59paragraph,5119bodyunits; nằm trong target20–30phút theo estimator. Chỉ textual narration review; human/listening data **NOT RUN**.|
|Tài liệu|YAML đọc được; local Markdown links của artifact mới được kiểm không đứt; `git diff --check` không lỗi khoảng trắng. Không sửa các broken links lịch sử đã frozen.|
|Ranh giới|Không rubric/catalog/experiment/production agent/skill mới, không frontend/backend/media, không FLAGSHIP-004, không push.|

## Hồ sơ và Git

[Brief](../projects/FLAGSHIP-003/brief.md), [research + fact review](../projects/FLAGSHIP-003/research.md), [journey map](../projects/FLAGSHIP-003/journey-map.md), [outline](../projects/FLAGSHIP-003/story-outline.md), [ledger](../projects/FLAGSHIP-003/ledger.yaml), [draft](../projects/FLAGSHIP-003/draft-v1.md), [review](../projects/FLAGSHIP-003/editorial-review.md), [revision log](../projects/FLAGSHIP-003/revision-log.md), [final](../projects/FLAGSHIP-003/final-script.md). Tài liệu dùng đường dẫn tương đối, tái dùng Playbookv0.2và năng lực hiện có. Chỉ thêm ledger cần cho kiểm tiền; không dựng hệ thống quản trị mới.

Commit cục bộ trên nhánh `main` hiện hữu: `f1a6fec` research/guide/design; `42f8ce0` bảo toàn draft; `253a50b` revision và critique; commit bàn giao tiếp theo chứa report và raw final recheck. Yêu cầu tạo nhánh mới đã bị từ chối nên không tạo nhánh; quyền stage/commit được cấp riêng. Không rewrite history hoặc push. Commit cuối không tự ghi hash của chính nó trong file; xem `git log 2bd28ac..HEAD`.

**Dừng sau FLAGSHIP-003.** Việc tiếp theo thuộc người dùng: đọc/nghe actual final, nhận xét nơi mất mạch, chỗ tin/chưa tin và cảm giác về Hạnh. Chưa có feedback hay số đo thời lượng thật; lời đồng ý đọc bản trước không được coi là human validation. Không tự viết pilot khác hoặc chuẩn hóa guide.
