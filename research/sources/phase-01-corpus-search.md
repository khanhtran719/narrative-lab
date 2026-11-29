# Phase 01 — nhật ký tìm và khóa nguồn corpus

**Ngày:** 2026-11-29 (Asia/Ho_Chi_Minh). **Mục đích:** tìm tối đa bốn case, ưu tiên tiếng Việt về kinh tế/nghề nghiệp và một format đối chứng. Đây là search pass khám phá có giới hạn, không phải review có hệ thống.

## Tiêu chí và truy vấn

Điều kiện chính: toàn văn có thể đọc, nguồn/provenance đủ để nhận diện loại tác phẩm, phù hợp phân tích narrative nhiều cấp; không lấy search snippet hoặc bản chép bên thứ ba làm toàn văn gốc. Truy vấn đã dùng gồm `Vietnamese podcast transcript nghề nghiệp`, `Vietnamese documentary transcript full text working life occupation storytelling`, `Vietnamese immersive second person storytelling transcript nghề nghiệp YouTube`, `site:spiderum.com "Người Trong Muôn Nghề" podcast transcript`, title chính xác của hai file người dùng cung cấp, và title/kênh user-provided của video CASE-003. Kết quả và quyết định:

| Nguồn/kết quả | Access thực tế | Quyết định |
|---|---|---|
| SBS “Cơm áo gạo tiền”, Vietcetera Have A Sip, 5W1H | Trang/tìm kiếm cho metadata và giới thiệu; chưa đọc full transcript gốc | Không nhận |
| CultureTalk “Making Documentaries” PDF | Transcript tiếng Việt ngắn, toàn văn truy cập; phỏng vấn về làm phim, thiếu độ dài/cấu trúc cho case nhiều cấp | Không nhận; lưu làm ứng viên đối chứng sau |
| Podscan, PodcastTranscript.ai | Một số snippet/transcript thứ cấp; alignment và quyền chưa xác lập | Không nhận |
| Easy Peasy Vietnamesy | Catalog cho thấy transcript bài học ngắn; bài mở thuộc định dạng giáo dục ngôn ngữ | Không nhận |
| Tieng Viet Oi EP30 “Văn hoá làm việc ở Việt Nam” | Sitemap liệt kê transcript, mở bài gốc thất bại do cache miss | Chỉ `discovered`, không admit |
| CASE-002 title exact | YouTube search trả title, channel Mèo Giải Thích, ngày 2026-05-06; description ghi video được chuyển thể từ Predictive History “Secret History #2: How Societies Collapse” | Metadata/title/channel khớp; nguồn gốc luận điểm là adaptation, không gán nội dung nguyên gốc cho Mèo. Không lấy mô tả làm fact-check |
| CASE-003 title + user-supplied kênh Ếch Biết Tuốt | Không tìm thấy kết quả khớp video cụ thể trong lượt query; nội dung CSV tự xưng kênh Ếch Biết Tuốt, nhưng channel URL không phải video URL | Nhận nội dung như user-provided transcript; giữ video/creator alignment `provisional / unknown` |
| Spiderum/Người Trong Muôn Nghề | Trang publisher host toàn văn “Tôi làm gì đằng sau ống kính?”, ngày 2022-08-25; phần mở xác định Andrew Bay Bổng/A Flying Andrew | Nhận CASE-005, bài viết chứ không phải transcript |
| This American Life | Trang transcript chính thức mở toàn văn 1,783 dòng; trang nêu rerun ngày 2025-11-28 và transcript caveat; body nêu reporting tháng10; năm2013 suy từ thời điểm episode gốc | Nhận CASE-004, chưa đối chiếu audio |

## Hồ sơ nguồn được nhận

### SRC-P01 — CASE-002, user-provided CSV; external metadata match

- File: `ChuNghiaTuBanPhaHoaiXaHoiNhuTheNao.Script` (đã có trong workspace do người dùng cung cấp; không copy sang dossier).
- SHA-256 đã tính cục bộ: `2f4fa2238ad6090fac2aefd9fb57e4db65b56bb8bf000c3abd5b3b07a07b3c93`.
- File size/rows: 82,772 bytes; 951 dòng CSV gồm header + 950 bản ghi. Header `Index,Start,End,Text`; thời gian đến khoảng 00:28:10.200, các đoạn chữ chồng lấn.
- Metadata external: [video YouTube](https://www.youtube.com/watch?v=pCRvPHqaI_o); title “Chủ nghĩa tư bản phá hoại xã hội như thế nào?”, channel Mèo Giải Thích, ngày xuất bản hiển thị 2026-05-06. Description video chỉ dẫn tác phẩm gốc “Secret History #2: How Societies Collapse” của Predictive History.
- Provenance/status: input người dùng cung cấp, full CSV read cục bộ; external YouTube search result title/channel/date match, video audio không đối chiếu với CSV. Bản CSV origin/capture process chưa biết; accuracy chưa xác minh.
- Rights: quyền cho phép đọc trong task được suy từ việc người dùng cung cấp; quyền redistributing raw/transcript, publish, model training hoặc derivative use chưa rõ. Không đưa raw vào commit/publish.
- Locator: CSV Index + Start/End. Các Index là dòng chồng lấn, không phải đoạn lời độc lập.

### SRC-P02 — CASE-003, user-provided CSV; channel identity provisional

- File: `ViSaoLauBangChuyenDangDanBienMat.Script` (người dùng cung cấp; không copy sang dossier).
- SHA-256 đã tính cục bộ: `5f515f3600278cf9d3239ede25f52097cf71defef3603364d2c7122fd7ca98f0`.
- File size/rows: 29,188 bytes; 344 dòng CSV gồm header + 343 bản ghi. Header `Index,Start,End,Text`; khoảng 00:00:00.200–00:10:53.098, các đoạn chữ chồng lấn.
- Metadata: title lấy từ tên file/nội dung; user cho biết theo thứ tự hai channel URL ứng với hai case, nên candidate channel là [Ếch Biết Tuốt](https://www.youtube.com/@%E1%BA%BEchBietTuot-g4n). Search exact title/kênh chưa trả video URL khớp.
- Provenance/status: input user-provided; full CSV read cục bộ. Title/channel creator/video/date alignment chưa independently verified; không tự điền publisher/date/duration. CSV origin/capture process unknown; chưa đối chiếu video audio.
- Rights: quyền đọc trong task từ user provision; redistribution/other reuse unknown. Không commit raw.
- Locator: Index + Start/End; dòng timestamp overlap.

### SRC-P03 — CASE-004, official transcript

- [Official transcript](https://www.thisamericanlife.org/513/transcript), episode #513 “129 Cars”.
- Trang hiện ghi 2025-11-28; ngay trong transcript người dẫn nói đây là rerun, body nêu reporting tháng10; năm2013 là suy luận từ thời điểm episode gốc. Không gọi ngày rerun là ngày phát gốc.
- Transcript page metadata/title/prologue/Acts/end credits truy cập 2026-11-29; full transcript body đã đọc. Nhà sản xuất được trang ghi: Robyn Semien và Ira Glass, cùng Alex Blumberg, Ben Calhoun, Sarah Koenig, Miki Meek, Jonathan Menjivar, Brian Reed, Alissa Shipp, Nancy Updike; senior producer Julie Snyder.
- Trang cảnh báo văn bản được tạo bằng speech recognition kết hợp human transcriber, có thể lỗi và yêu cầu kiểm audio trước khi trích dẫn. Audio không được đối chiếu trong dossier.
- Rights: public access observed; reuse/distribution license chưa xác lập. Không lưu transcript.
- Locator: transcript heading/Act + line IDs của web page. Các lời nói được paraphrase trong dossier.

### SRC-P04 — CASE-005, publisher-hosted article

- [Trang bài](https://spiderum.com/bai-dang/Toi-lam-gi-dang-sau-ong-kinh-CRaSMbiy2inw), “Tôi làm gì đằng sau ống kính?”
- Trang ghi 2022-08-25, page author Người Trong Muôn Nghề; phần giới thiệu nêu người viết Andrew Bay Bổng (A Flying Andrew) và nói bài trích từ sách Người Trong Muôn Nghề: Ngành Sáng tạo & Nghệ thuật có gì?
- Toàn bộ bài HTML đã đọc 2026-11-29; không đối chiếu bản in. Tác phẩm là bài hồi thuật nghề ngôi thứ nhất, không phải script/transcript.
- Rights: public access observed; redistribution/license chưa xác lập. Không lưu bài/toàn văn.
- Locator: heading + paragraph IDs do researcher gán theo thứ tự đọc.

## Metadata/claims không xác minh

- CASE-002: theories attributed to Piketty/Turchin/Spengler, historical examples, rates, causal links and predictions are claims inside an adaptation, not facts verified by the adaptation note. The source video description establishes attribution/adaptation relation only.
- CASE-003: all market counts, report references, chain history, costs, margins and business examples remain SOURCE claims or SIMULATION as labeled; not externally verified here. Arithmetic of the explicitly stated hypothetical model is checked in dossier.
- CASE-004: actual recordings/reporting context are described by publisher transcript; dealership-level claim/fact accuracy is not independently re-investigated. Text not audio-verified.
- CASE-005: first-person career, revenue and market statements remain author's account; not independently verified.

## Search gaps

Nguồn tiếng Việt độc lập với Spiderum và transcript podcast/phóng sự dài từ publisher không được xác nhận trong lượt này. CASE-003 exact video URL chưa khớp; nên xác minh trước khi dùng như tác phẩm đã định danh hoàn toàn. Tỷ lệ four-case result không phải representative sample; không suy retention hoặc efficacy.
