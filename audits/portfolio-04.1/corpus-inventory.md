# Portfolio 04.1 — corpus và phạm vi

Ngày chốt audit: 01/12/2026. Baseline `a415b83281457e4efbaa35e8a5bc5cd9f05cedaa`, branch `main`. Đây là audit văn bản, không đánh giá người nghe hay tái kiểm luật/thị trường của từng ngành.

## Đơn vị so sánh

Chín phiên bản nội bộ thuộc **tám tác phẩm**. 003 V1/V2 là một cặp revision phụ thuộc, dùng để xét thay đổi trong tác phẩm, không tăng số quan sát độc lập. Gold là reference ngoài lab, không là một output của phương pháp. Mẫu do dự án cung cấp, không đại diện mọi thể loại.

|ID / tác phẩm|Actual script, số dòng|Phạm vi so sánh hợp lệ|
|---|---|---|
|001 — Máy chưa sửa|[final](../../projects/FLAGSHIP-001/final-script.md), 165|Occupational/workplace drama, ngôi ba, vài ngày; brief 15–20 phút. Không phạt vì không kể toàn quá trình lập nghiệp.|
|002 — Bên này sửa, bên kia đổi|[final](../../projects/FLAGSHIP-002/final-script.md), 147|Economic discovery, ngôi hai, thử dịch vụ sáu tuần tại quầy đã mở; brief 15–20 phút.|
|003 V1 — Tiệm bánh mì của Hạnh|[final](../../projects/FLAGSHIP-003/final-script.md), 121|Học nghề đến quầy riêng; bản pilot business journey 20–30 phút.|
|003 V2 — Những buổi sáng tự mình chọn|[final](../../projects/FLAGSHIP-003-V2/final-script.md), 175|Cùng Hạnh/cùng tác phẩm, 2023–2024; mở rộng world/financial/personal consequences, mục tiêu 25–35 phút.|
|004 — Ngày khách không gọi nữa|[final](../../projects/FLAGSHIP-004/final-script.md), 305|Nghề phần mềm 2018–2024, công ty 2023–2024; mục tiêu 25–35 phút.|
|PILOT-003-01 — Đường may còn chừa lại|[final](../../projects/PILOT-003-01/final-script.md), 373|Công nhân→thợ sửa trang phục, 2022–2024; mục tiêu 25–35 phút.|
|005 — Chỗ trống trên chuyền|[final](../../projects/FLAGSHIP-005/final-script.md), 437|Xưởng may gia công Hải Phòng 2022–2024, 30 tháng kinh doanh; commission khoảng 30 phút.|
|006 — Chuyến về|[final](../../projects/FLAGSHIP-006/final-script.md), 365|Điều phối→doanh nghiệp vận tải miền Bắc, 2022–2023; commission khoảng 30 phút.|
|007 — Mùa chưa bán|[final](../../projects/FLAGSHIP-007/final-script.md), 439|Làm vườn→thuê đất trồng rau Đơn Dương, 01/2023–05/2025; commission khoảng 30 phút.|
|GOLD-REFERENCE-001 — Kinh Tế của Quán Phở|`KinhTeQuanPho.Script.csv`, 769 records + header|Chuyện Lợi, [nguồn do user cung cấp](https://www.youtube.com/watch?v=E98nMOJu9ww); đọc CSV cục bộ. Locator = CSV Index + timestamp, không dùng số dòng prose.|

Mốc phút trên là mục tiêu/metadata của brief, **không measured listening**. 001/002 topic-brief ban đầu còn chứa alternatives; đánh giá dựa trên lựa chọn đã hiện thực trong actual script, không coi topic-brief chưa chọn là lời hứa cuối.

## Reading và provenance

Coordinator đã đọc toàn bộ chín actual finals và toàn bộ 769 records Gold qua các lượt đọc nối tiếp. Phiên trước hoàn tất 001,002,003 V1, Gold và phần lớn các bản còn lại; lượt tiếp tục đọc trực tiếp các khoảng còn thiếu: 003 V2 L75–149; 004 L21–279; pilot L21–323; 005 L47–171/L323–387; 006 L47–163/L253–327; 007 L47–193/L297–397. Các excerpt bổ sung được đọc lại để đối chiếu locators. Đây là khai báo phạm vi đọc của coordinator, không phải receipt độc lập; hash không chứng minh hành vi đọc.

[Manifest](execution/corpus-manifest.json) khóa bytes/hash/line count của từng bản. `narrative-fingerprints.json` là diễn giải có locator, không thay actual scripts. Trong các tài liệu audit, `005 Lx–y` luôn là dòng một-based của final ở manifest; `S2 Lx` là dòng SKILL.md tương ứng. Locator range không được hiểu là toàn đoạn đều chứng minh mọi suy luận.

Chuẩn bị đã đọc global/repo AGENTS; charter/scope/methodology; studio/core identity/contracts; Writing/Research/Editorial Standards v1.0, workflow, failure modes/evidence map, actual S2/S3; Phase 03 report/supplement và handovers 005–007. Các entrypoint dừng phase cũ là lịch sử; task Phase 04.1 chỉ cho audit/proposal.

Ba analyst A1 có add/start trước dispatch nhưng đều timeout 450s, không trả deliverable. Giữ receipt và trạng thái FAILED trong `execution/`; **không tính họ như ba người đã review đủ corpus**. Coordinator tự đọc bù. Lượt red-team sau khi freeze đã reserve 450s nhưng CLI lỗi khởi tạo trước khi có AI execution/output; đã reconcile FAILED. Tổng reservation 1800/1800s, không reset hoặc retry. [Hồ sơ review](independent-review.md) phân biệt blocker với lượt tự kiểm cuối của coordinator. `brief.json` là metadata mặc định của foundation, không phải brief viết truyện hay claim qua G1–G5.

## Quyền và giới hạn

Gold chỉ có quyền đọc cục bộ theo yêu cầu. Không commit raw CSV, bản chép hay log runtime chứa transcript. Chỉ paraphrase phân tích cùng locator/hash. Không xác nhận các factual claims trong Gold. Scripts nội bộ đều là fiction/simulation; phép so narrative không biến số liệu hư cấu thành dữ liệu ngành. G5 của những commission cũ giữ nguyên pending; audit này không nghiệm thu thay người dùng.

Không dùng điểm external 8.7/8.9/9.1 như benchmark hoặc premise phải chứng minh. F91–F98 là câu hỏi điều tra. Không có audience study, practitioner interview hoặc causal ablation mới.
