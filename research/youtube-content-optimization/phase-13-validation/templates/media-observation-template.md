# Media observation — mẫu chưa điền, v1.0

Trạng thái: NOT_RUN_DIRECT_MEDIA. Template không phải finding. Video gIJc8EReOm0; phạm vi kế thừa CAPTION_ONLY. Khi owner cung cấp/quyền cho nghe xem trực tiếp, observer ghi rõ ai thực hiện, loại truy cập và giới hạn khả năng; không nói đã nghe từ caption.

## Identification và coverage phải điền trước nhận xét

- Video/build version, media reference và SHA-256 nếu file; với stream ghi URL, ngày truy cập, duration, packaging snapshot và giới hạn không có filehash.
- Script reference/hash hoặc UNKNOWN; không suy scriptB/C trùng bản phát hành.
- Observer ID; ngày/giờ/timezone; DIRECT_AUDIO / DIRECT_VIDEO / DIRECT_AV / CAPTION_ONLY; phương tiện nghe/xem; những khoảng đã thực quan sát và những khoảng không xem được.
- Caption source/version/hash nếu dùng; audio–caption time offset đã xác minh hay UNKNOWN. Tách timestamp giây trongmedia với CSVIndex caption; không tạo timestamp từ ước lượng đọc.

## Hàng quan sát — chỉ tạo sau khi có evidence

| Observation ID | Layer | Start–end timestamp | Caption Index / script locator nếu có | Quan sát trực tiếp | Diễn giải/giả thuyết | Phản chứng/cách giải thích khác | Scope/confidence | Next check |
|---|---|---|---|---|---|---|---|---|

Layer dùng đúng phạm vi video này: opening; voice-over; narrative continuity; economic explanation; visual–narration alignment; listening difficulty; ending. Không điền tất cả bằng phỏng đoán để đủcoverage. Ví dụ phân biệt: nhịp ngắt nghe được làobservation; “khán giả bỏ đi vìngắt” làhypothesis cần evidencekhác. Caption-only chỉ nói chữ/chronology, không xác nhận giọng/nhạc/dựng/hình.

Kết luận phải nêu coverage thực và dữ liệu thiếu; đây là template cho mộtvideo, không bộ chấm điểm video hay framework sản phẩm. Nếu chưa thể nghe/xem trực tiếp thì không dùng nhận xét AV vào analysis.
