# Phase 01 — case admission và corpus classification

Mục đích: phân biệt đủ văn bản để phân tích, đủ danh tính nguồn và đủ quyền tái phân phối. Admission không xác nhận mọi factual claim. Ba case mới có canonical source truy tìm được; một case được tiếp nhận có điều kiện ở cấp văn bản người dùng.

|Case|Class phục vụ câu hỏi lab|Canonical/provenance|Text/read status|Rights và disposition|
|---|---|---|---|---|
|001 (baseline)|Primary: economic life simulation ngôi hai|User source/video URL, local CSV hash|Toàn file đọc; chưa media alignment|Local analysis; raw ignored; metadata/audio gaps giữ nguyên|
|002 (new)|Contrasting: explanatory social/economic theory adaptation|Canonical video URL và channel match qua YouTube search; nguồn chuyển thể Predictive History được ghi|950 nội dung cues được đọc, timestamp/hash; chưa audio alignment|Đủ text analysis, không xem adaptation như nguồn độc lập thứ hai; raw không redistribution|
|003 (new)|Primary thematic / contrasting form: economic model explanation, không có protagonist liên tục|User file và channel attribution, narrator tự nhắc kênh; exact video URL/date chưa xác minh|343 cues đọc; model giả định được tính lại có scope|Provisional identity; được phân tích nội dung file, không claim creator alignment đã verified; raw ignored|
|004 (new)|Supporting: reported occupational/economic narrative|This American Life episode513 + official transcript|Publisher body đã đọc; các Acts/line locators; chưa audio alignment|Public access không license tái phân phối; chỉ metadata/critical analysis, không raw|
|005 (new)|Supporting: Vietnamese first-person career essay|Spiderum canonical page; byline Người Trong Muôn Nghề, contributor Andrew/A Flying Andrew|Full article body đọc; H1–H3/P-ID do researcher gán|Không đổi essay thành transcript video; self-report chưa ngoại kiểm; không raw|

Class có thể giao nhau; bảng chọn class trội để không nhân bản sample. Theo nhãn trên, corpus5case gồm2primary-themed (một provisional),2supporting,1contrasting:40/40/20%, khác định hướng60/25/15. Nếu chỉ case có canonical identity, primary chỉ1/4; đây là gap đáng kể. Tỷ lệ không phải quota nên không bổ sung nguồn không truy vết chỉ để đủ60%. Trong4case mới,3canonical và1provisional không thành “4transcripts verified”.

Reason đủ admission có điều kiện: có toàn văn thực đã đọc và provenance/localfilehash, có cách truy locator, một câu hỏi đối chiếu narrative cụ thể và rights restriction. Restriction: không suy identity thiếu, không factual reuse trước fact-check, không đưa raw vào commit. Researcher self-check/YAML và coordinator locator checks là evidence đã có; không gọi tất cả dossiers đã được reviewer thứ hai kiểm toàn bộ.

Bốn cấp reverse engineering có artifact riêng cho từng case. Với văn bản không có chương hoặc paragraph boundaries nguồn (CSV), segmentation được gắn là researcher-defined; không suy ý đồ tác giả. CASE005 chỉ nghiên cứu trải nghiệm nghề và cấu trúc chữ, không triển khai hình ảnh/camera/production dù tác phẩm tham chiếu nói về nghề đó.

Xem [strategy](phase-01-corpus-strategy.md), [search log](../research/sources/phase-01-corpus-search.md), [gaps](../research/synthesis/phase-01-research-gaps.md) và [cross-case matrix](../research/synthesis/cross-case-analysis.md). Cần thêm independent Vietnamese immersive/career simulation với canonical source và transcript đủ; không mặc định thành công bằng số thư mục mới.
