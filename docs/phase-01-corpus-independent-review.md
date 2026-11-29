# Phase 01 — independent corpus evidence spot-check

Ngày: 2026-11-29. Phạm vi giới hạn theo task: CASE-001 supplementary chapter/paragraph/language analysis; CASE-002/003 findings và chapter analysis; CASE-004 findings và ending passages; `research/synthesis/cross-case-analysis.md`, `patterns/phase-01-catalog.md`, `patterns/counterexample-register.md`. Không đọc experiment outputs, experiment reviews, mapping, calibration ratings hoặc các tài liệu ngoài phạm vi. Không phải full audit.

## Phương pháp và mẫu

- Đọc các dossier/synthesis đã nêu; đối chiếu 3 claim CASE-001 trực tiếp với `KinhTeQuanPho.Script.csv` user-supplied trong workspace, chỉ đọc, không sao chép raw vào report.
- Inventory ban đầu dùng bộ lọc `*.csv` và không tìm thấy raw CASE-002/003 vì hai file trong workspace không có suffix `.csv`; lần đọc đầu vì vậy chưa kiểm được raw của chúng. Sau khi coordinator xác nhận tên/path tuyệt đối, đọc được `ChuNghiaTuBanPhaHoaiXaHoiNhuTheNao.Script` và `ViSaoLauBangChuyenDangDanBienMat.Script`; đã bổ sung hai claim mỗi case dưới đây. Ghi chú ban đầu được giữ để phản ánh đúng thứ tự công việc, không coi hash là bằng chứng nội dung/alignment.
- Tính lại số học CASE-003 bằng các assumptions/value đã nêu trong dossier, không phải raw CSV. Kết quả kiểm tra arithmetic có điều kiện, không xác minh transcription, assumptions hay realism.
- Mở trang transcript chính thức This American Life để kiểm tra ending CASE-004 tại locator publisher; đây là kiểm tra văn bản công khai, không audio alignment hay business fact-check.

## Mẫu claim và kết quả

| Case / sample ID | Locator | Kiểm tra độc lập | Kết quả và giới hạn |
|---|---|---|---|
| CASE-001 / F-002 | 00:02:49.532–00:03:40.612; Index 78–100 | Đọc raw CSV: cửa hàng được quan sát trong 5 buổi, khoảng 06:00–09:00; ghi khoảng 70 khách ăn tại chỗ và thêm khoảng 20 bát mang đi mỗi buổi. | Dossier khớp các chi tiết SOURCE chính. Diễn giải rằng mẫu nhỏ không chứng minh nguyên nhân cũng được giới hạn đúng: cách đếm không tách được vị trí khỏi chất lượng nước dùng hoặc yếu tố khác. Đây là đối chiếu text với file, không xác minh sự kiện thật hay alignment audio. |
| CASE-001 / C03 | 00:12:32.859–00:12:55.019; Index 350–359 | Đọc raw CSV và cộng: 2.300 + 15.000 + 4.000 + 1.000 + 1.500 + 3.000 = 26.800đ; so với giá bán 40.000đ còn 13.200đ trước các khoản khác. | Nguồn làm tròn cost thành khoảng 27.000đ và phần còn khoảng 13.000đ; arithmetic trong `claims.md` là đúng dưới các đầu vào đã kể. Đây không phải net profit hay xác nhận định lượng/giá đầu vào. |
| CASE-001 / F-003, C08 | 00:27:02.989–00:27:50.509; Index 740–761 | Đọc raw CSV: văn bản gọi 105 triệu là thu nhập của hai người sau 13 tháng; so với 143 triệu lương giao hàng; ghi mẹ chưa được trả lương trong giai đoạn đó và bắt đầu nhận 6 triệu/tháng từ tháng 10. | Claim ledger không biến đây thành lợi nhuận/net earnings đã kiểm toán và ghi rõ thiếu cash-flow/định nghĩa vốn. So sánh được transcript nói, không phải đánh giá độc lập rằng hai lựa chọn có cùng giờ, thuế, rủi ro hoặc cơ sở kế toán. |
| CASE-002 / S-002-A | Index 103–127; 00:03:03.239–00:03:47.280 | Raw CSV cho thấy số 2,5% được nêu, nhưng số tăng trưởng kế tiếp bị khuyết trong câu; đoạn ví dụ sau có một cụm số/đơn vị bị lỗi nhận dạng văn bản. | CASE-002 findings đánh dấu comparison/gap ở Index 103–118 và dặn không phục dựng số bị mất. Đối chiếu khớp; giá trị thiếu không thể được suy ra từ raw này. Đây là transcript-text check, không audio-alignment hoặc fact-check học thuyết. |
| CASE-002 / S-002-B | Index 863–943; 00:25:30.720–00:27:55.200 | Raw liệt kê năm dự báo, nêu các horizon 5–10/10–20 năm, sau đó người kể nói thấy một số diễn biến gần đây phù hợp; kết đoạn lại nhắc mô hình có thể sai. | Findings/chapter analysis tóm đúng sự có mặt của dự báo và caveat; nhận định thiếu tiêu chí bác bỏ/calibration cũng phù hợp với phần văn bản đã đọc. Không kiểm dự báo đúng hay sai trong thực tế; đây không phải evidence audience chấp nhận. |
| CASE-003 / S-003-A | Index 131–180; 00:04:05.694–00:05:52.294 | Raw xác nhận đây là nhà hàng giả định, có 80 ghế, 30 ngày (22 ngày thường/8 cuối tuần), 2.510 lượt khách, ticket 299.000đ, chi trực tiếp 43%, fixed 390m; đoạn sensitivity giảm 15 khách/ngày thường. Các output của dossier khớp phép tính replay ở mục sau. | Dossier giữ nhãn SIMULATION/illustrative, không phải doanh thu chuỗi thật; arithmetic khớp. Raw không xác nhận assumptions có realistic hay đại diện vận hành nhà hàng. |
| CASE-003 / S-003-B | Index 239–263; 00:07:40.295–00:08:24.697 | Raw nêu số 748 xuống khoảng 602 cho “nhóm nhà hàng lẩu, nướng trong khảo sát”, đồng thời nói không riêng lẩu băng chuyền; không nêu tên dataset/report trong đoạn này. | CASE-003 findings/limitations giới hạn đúng population được phát biểu và để nguồn/định nghĩa unresolved. Không thể độc lập kiểm dữ liệu thị trường chỉ từ CSV đã đọc. |

## CASE-003 — phép tính lại từ assumptions trong dossier

Các assumptions dưới đây trước tiên được đọc ở `analysis.md`, sau đó đối chiếu trực tiếp với raw Index 131–180: 2.510 khách/tháng; vé 299.000đ; variable cost 43% gross; fixed cost 390 triệu; weekday shock giảm 15 lượt/ngày trong 22 ngày. Raw xác nhận transcript có các con số/giả định này; nó không xác nhận tính đúng thực tế của giả định.

- Gross: 2.510 × 299.000 = 750.490.000đ.
- Variable cost: 0,43 × 750,49 triệu = 322,7107 triệu; contribution còn 427,7793 triệu.
- Trừ fixed 390 triệu còn 37,7793 triệu, làm tròn 37,8 triệu.
- Shock: 15 × 22 = 330 lượt; gross giảm 98,67 triệu. 57% contribution margin làm contribution giảm 56,2419 triệu; 37,7793 − 56,2419 = −18,4626 triệu, làm tròn −18,5 triệu.
- Shortcut payback: 3.000 / 38 = 78,95 tháng, tương đương khoảng 6,58 năm. Dossier đã ghi rõ đây không phải payback thực tế và nêu các mục loại trừ.

Các phép tính khớp và được replay độc lập từ các đầu vào trong raw. Chúng chỉ xác nhận arithmetic của mô hình nếu các đầu vào, kỳ 22 ngày, ticket average, cost share và cách áp contribution margin đều đúng; không kiểm khả thi vận hành, realism hoặc dữ liệu thị trường. CASE-003 status “VERIFIED arithmetic only under stated SIMULATION inputs” mô tả đúng phạm vi phép kiểm này.

## CASE-004 — ending đối chiếu nguồn publisher

**VERIFIED trong phạm vi văn bản trang:** transcript chính thức hiện tại của This American Life, episode #513 “129 Cars”, ending ở lines 1737–1738 ghi rằng sau khi đối chiếu máy tính chính thức của Chrysler, một giao dịch không nên được tính vào October; tổng là 129 chứ không phải 130, và Bob T là người bán giao dịch cuối giúp đạt quota. [Transcript chính thức, lines 1737–1738](https://www.thisamericanlife.org/513/transcript)

**Finding M-01 — severity medium; locator lúc review:** CASE-004 `findings.md` line 9, `analysis.md` lines 14/17, `chapter-analysis.md` lines 15/19 và `narrative-map.yaml` causal edge ending. Tại thời điểm spot-check, các file gọi giao dịch bị loại là “outside the month/out-of-period”. Trang nguồn chỉ nói giao dịch không nên được tính vào October; không nêu lý do hay xác định đó là giao dịch ngoài kỳ. Ending cũng nói Bob’s final sale hợp lệ được tính và đưa dealer tới đúng 129; source kiểm tra đồng ý phần đó. Đề xuất sửa lúc review: nói “một giao dịch bị loại khỏi tally tháng 10 khi Chrysler đối soát; transcript không nêu lý do”, giữ riêng Bob’s final sale vẫn được tính. **Coordinator disposition bên dưới ghi nhận đề xuất này đã được chấp nhận và cập nhật các file CASE-004;** report giữ finding ban đầu để bảo toàn lịch sử review.

Đây là kiểm tra trang transcript do publisher cung cấp, không xác minh hồ sơ Chrysler hay audio. Publisher cảnh báo transcript có thể có lỗi và khuyến nghị nghe audio trước khi trích dẫn; audio không được kiểm tra trong spot-check này.

## Pattern overlap, evidence labels và audience claims

- **Finding M-02 — severity low; locator:** `patterns/phase-01-catalog.md`, PAT002 evidence map. CASE-001 Index 78–100 là lấy mẫu quan sát; CASE-003 Index 131–180 là sensitivity analysis trên mô hình giả định; CASE-005 H1/¶P03–P12 là career self-report về học qua thực hành. Đây là ba loại “learning” khác nhau, không cùng một cơ chế hypothesis-driven discovery hay cùng oracle. Catalog đã cảnh báo “không gọi mọi giải thích là kiểm chứng” và giữ PAT002 ở Candidate, nhưng việc đưa CASE-005 vào evidence map có thể làm nhãn trông rộng hơn luận điểm. **Correction proposal:** chuyển CASE-005 thành adjacent/counterexample (“progression qua practice, không có hypothesis test được nêu”) hoặc ghi rõ sự khác nhau ngay trong evidence map; không cần tạo pattern mới.
- PAT005 ghép unpaid/family labor, model/payback caveat, character/family cost và health/workload. Catalog hiện đã viết rõ các dạng này “không đồng cơ chế hoàn toàn” và tránh cố biến cost thành twist. Đây là umbrella inquiry có caveat, chưa thấy bị tuyên bố như một cơ chế đã xác nhận. Giữ trạng thái Hypothesis và không kiểm như một treatment đơn nhất là hợp lý.
- PAT006 phân biệt opportunity-cost ending với ending của CASE-002/003/004/005 và nói chưa có bằng chứng loại nào tốt hơn; cross-case cũng nói corpus chưa có audience study. Không phát hiện claim audience effect/retention đã VERIFIED trong các tài liệu được yêu cầu. HYPOTHESIS về việc người xem có thể hiểu economics hơn ở CASE-003 được gắn nhãn và nêu nhu cầu A/B evaluation; cần giữ nguyên trạng thái untested.
- Cross-case analysis tự nhận là INTERPRETATION; các mô tả “cảm xúc” hoặc “tò mò” ở dossier được trình bày như textual reading, không phải audience measurement. Không thấy dossier nào trong scope tuyên bố retention đã đo.

## Giới hạn và disposition

Đã kiểm raw 3 claim CASE-001, 2 claim CASE-002 và 2 claim CASE-003; ban đầu inventory không nhận diện hai raw file vì chúng không có `.csv` suffix, sau đó đọc bằng các absolute paths coordinator cung cấp. 1 ending CASE-004 được đối chiếu trực tiếp với publisher. CASE-003 có 4 phép tính replay từ assumptions, nay được đối chiếu thêm với các output trong raw text; arithmetic đúng dưới assumptions được nêu. Spot-check không kiểm đầy đủ source accuracy, transcript fidelity, factual/legal/market claims hoặc audience effect. Rights của các CSV CASE-001–003 vẫn unknown như metadata ghi; report không lưu raw excerpts. CASE-004 transcript công khai không đồng nghĩa có quyền tái phân phối.

Disposition: không issue về ba claim CASE-001, hai claim CASE-002 và hai claim CASE-003 trong mẫu văn bản. Các claim theory/forecast/market ngoài text chưa fact-check. Một correction medium về lý do giao dịch CASE-004 bị loại đã được coordinator chấp nhận/cập nhật; một refinement low PAT002 cũng đã được chấp nhận theo phần disposition dưới đây. Đây không phải proof rằng phần dossier ngoài mẫu không có lỗi.

## Coordinator disposition sau review

M-01 accepted: đã bỏ lý do “outside-period” chưa có bằng chứng khỏi CASE-004; giữ Bob final valid sale và ghi lý do loại giao dịch không được transcript nêu. Đồng thời hạ năm reporting2013 thành inference từ episode gốc. M-02 accepted: PAT002 ghi CASE-005 là adjacent/counterexample về practice, không phải hypothesis test. Đây là sửa của coordinator sau independent review, không sửa raw report findings ở trên.
