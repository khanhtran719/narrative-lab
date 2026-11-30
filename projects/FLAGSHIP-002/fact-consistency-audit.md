# FLAGSHIP-002 — fact/consistency audit độc lập, draft-v1

Ngày khóa: 2026-11-30. Reviewer: subagent `/root/p011_fact_auditor`, remit evaluation/integrity của AI engineering; khác người viết theo phân công coordinator. Đây là review bằng công cụ và đọc văn bản, không phải review của thợ sửa máy, người làm nghiên cứu thực địa hoặc người nghe thử. Không đọc critique của reviewer khác trước khi khóa kết quả này. Không đọc mapping/condition directories của các experiment, không chấm lại experiment cũ, không chấm điểm chất lượng hay xác nhận đủ sống. Chỉ tạo file audit này, không sửa input.

**Kết quả: không xác nhận CF-01–08 hoặc material HOLD đang mở trong phạm vi bản thảo đã đọc.** Có hai lưu ý hồ sơ không critical ở cuối. Kết quả này xác nhận consistency của một simulation với các quy tắc đã đặt; không xác nhận economics ngoài đời, causal effect, genre quality, mức nhập vai hay khả năng phát hành. Không mặc định toàn bộ nguồn của dossier đã được kiểm lại từ website.

## Input khóa và locator

Đã đọc toàn bộ bảy input dưới đây, cùng CF-01–08 của rubric. Hash SHA-256 tính trực tiếp từ bytes actual file; hash chỉ xác định revision, không chứng minh claim đúng. Các tên file trong bảng là đường dẫn tương đối từ thư mục audit, trừ rubric.

| File | SHA-256 |
|---|---|
| `draft-v1.md` | `e23b85977e814f98d9d3f5ecd76cd968c422608c1d1efe930ea4e4e56c46023d` |
| `world-model.yaml` | `c7719b95d4909a5d19acb9450dbf0bd2955188aa42a9ee354f8e8e71672bccda` |
| `narrative-ledger.yaml` | `e1527c906929a7be92c34aa21b4a2a2ccfa27eba3b72da0628db0a48259c4b0c` |
| `knowledge-progression-map.yaml` | `99ea077ba6d62d6381345ab2b251b523091d9e5cbe0231f5c0817a7f4b9cdb1c` |
| `source-register.md` | `bf59942390b18e22c2765e2e8de8b91e55a82ce75e98e65876895dec10b82093` |
| `research-dossier.md` | `1e88a59086b1485015cb9530d082b1cc8f114749a712a33b19ae83d9f3ce1f43` |
| `research-addendum.md` | `dde2492a638a544539574c658dd7fb9071c37fcfc6bbc11099d2fd1990838865` |
| `../../benchmarks/script-quality-rubric.md` | `635a84af9ce8d588d5c4a8b254db57272b88988f52bf807e78e88462b43c8d29` |

Locator `P01`–`P66`: tách body draft bằng dòng trắng, bỏ title và disclaimer đầu file; lời thoại đứng riêng vẫn là một paragraph. Anchor kiểm: P01 “Vân đặt điện thoại”; P08 “Bạn dành sáu tuần”; P17 “Giữ bảy trăm năm mươi”; P33 “Sang tuần thứ tư”; P45 “Bạn chọn thử thu hẹp”; P53 “Trong tuần có ba việc”; P62 “Cuối tuần, bạn khép”; P66 “Bạn giữ giá chín trăm”. YAML dùng key/ID thay line number để tránh nhập nhằng với body-line locator của nguồn web.

## Critical-failure triage

`PASS trong phạm vi` nghĩa là đã đối chiếu nội dung liên quan và không thấy điều kiện CF được thỏa, có giới hạn cụ thể dưới đây. Không phải bảo đảm không còn bất kỳ lỗi nào.

| CF | Status | Bằng chứng và phép phân biệt |
|---|---|---|
| CF-01 Fabricated sources | PASS trong phạm vi material của draft | Draft không viện dẫn quote/tác giả/kết quả ngành thật. Các tiền đề public repair/trade-in offer và quan hệ source-family được kiểm trực tiếp ở SRC-11/12/14/18, xem bảng web dưới. Nguồn thật không được dùng xác nhận giá/counts/outcomes của Yến. Chưa kiểm lại sáu page mới còn lại hoặc tám pointer reuse; không gọi phần đó đã xác minh độc lập. Không thấy dấu hiệu bịa trong hồ sơ đã đọc, nhưng đây không phải audit toàn bộ provenance của dossier. |
| CF-02 Contradictory financial data | PASS — VERIFIED-arithmetic | P11/P14–15/P17/P21/P29–32/P42/P53–54/P57–64 khớp ledger. Replay Decimal độc lập toàn bộ tuần/aggregates/roll-forward không có mismatch. Phí kiểm người sửa chỉ là một phần tổng 900.000 VND; không cộng thêm lần hai. Tiền thử đầu kỳ 5.000.000 không là doanh thu. P64 không gọi residual là lợi nhuận toàn tiệm. |
| CF-03 Invalid chronology | PASS trong phạm vi | P09 → P10–16: quyết định tuần 1 trước kết quả tuần 2. P17–19: giá/điều kiện mới được báo trước giao dịch tuần 3. P30 → P53: Huy sửa tuần 3, quay lại tuần 5, không thành job mới. P33–41: Yến thấy bảng rồi hỏi Bình trước lựa chọn P45–46. P57–61: kiểm/đồng ý → mua vật tư → làm/thử → thu phần còn lại → trả máy. P08 đặt cửa sổ cuối trước P62–64 khép kỳ. Không có deadline hoặc hàng đợi khiến giờ trực tiếp đã đặt bất khả thi; giờ toàn tiệm ngoài scope. |
| CF-04 Unsupported factual claims | PASS trong phạm vi | Disclaimer, P08/P16/P40/P46/P64–65 và `world-model.evidence_contract` giữ mọi người/giá/giờ/giao dịch là SIMULATION. Phép trừ trade-in tại P01–05 chỉ thuộc báo giá riêng Vân. P36 không nói mọi máy đủ điều kiện; P40 không biết margin Bình; P65 không nhận diện tác động causal của giảm giá/thu hẹp sản phẩm. Không thấy claim luật/thuế/bảo hành thật làm trụ cột quyết định. Thiếu field evidence không tự biến fiction minh bạch thành lỗi factual. |
| CF-05 Major plot holes | PASS trong phạm vi | P18/P25/P27 đặt đúng giới hạn: Yến so với offer khách đem, không tự định giá máy cũ hoặc bảo đảm máy khác. P45–52 thực sự ngừng deliverable bản so nhưng vẫn nhận kiểm cho người cân nhắc sửa, không ép họ sửa. P47–51 mất một giao dịch khả dĩ thay vì xóa người mua để hợp thức hóa lựa chọn. Nguồn tiền trả vật tư không thiếu theo cash boundary độc lập dưới đây. Không thấy quy tắc cần thiết bị bỏ qua để cứu kết thúc. |
| CF-06 Decisions without motivation | PASS trong phạm vi | P06–09: giữ nhóm việc có bù công → thử giá gần khoản bù Vân. P13–17: nhiều repair nhưng thiếu mức công → thử trả tiền kiểm. P42–46: thừa nhận offer cũ vẫn dương, chọn thu hẹp để tập trung công việc trực tiếp trong hai tuần còn lại; không tuyên bố bắt buộc hay tối ưu. P47–52 thực thi quyết định dù có người đề nghị trả phí cũ. P62–66 giữ thử tiếp theo criterion đã đặt, không cần biết Bình lời/lỗ. Đây là động cơ có thể truy trong fiction, không chứng minh lựa chọn kinh doanh tốt nhất. |
| CF-07 Consequences without causes | PASS trong phạm vi | Tám lượt không sửa P13–16 tạo giờ không có thu; P21–31 cho thấy giao dịch kiểm thực hiện dù không sửa; bảng/lời Bình P33–38 và mục đích khách P41 giải thích đường cạnh tranh cụ thể. Không suy bảng gây toàn bộ thay đổi counts. P53–54 ghi chi phí hỗ trợ phát sinh từ lời đồng ý P30. Sơn tự nêu muốn giữ máy P55–56 rồi trả đúng giá P57–61; không có subsidy, kỹ năng mới hay đối thủ biến mất cứu outcome. Counts là input fiction, không observation thị trường hoặc causal estimate. |
| CF-08 Misleading fact/fiction distinction | PASS trong phạm vi | Disclaimer ngay đầu và các giới hạn ngay cạnh kết quả ở P08/P16/P32/P40/P46/P51/P64–66; không chỉ dựa disclaimer xa. P64 nêu overhead/thuế/công chung/hỗ trợ tương lai còn ngoài residual. Không tên doanh nghiệp thật gắn vào điều khoản hư cấu; không dùng một giờ Huy thành rework rate; không đổi lời sẵn sàng trả P47 thành khoản thu P51. Các từ “đã thu/đã làm” diễn ra trong thế giới đã xác định hư cấu, không tự nhận field data. |

## Replay số và dòng tiền độc lập

Oracle: Ruby/Psych đọc YAML sang JSON; Python `decimal.Decimal` tính lại từ counts và rates, so từng field đã lưu và aggregates. Không cài package. Tính từ quy tắc, không lấy `residual_vnd` có sẵn làm kết quả mong đợi. Output mismatch là `[]` cho các kiểm sau:

- Mỗi tuần: `inquiries = assessments + declined_before_assessment`; `assessments = repairs + assessment_only`.
- Giờ = `inquiries × 0,1 + assessments × 0,5 + repairs × 1 + actual_aftercare_hours`.
- Thu = `repairs × total_repair_price + assessment_only × fee`; vật tư = `repairs × 500.000`.
- Công quy ước = giờ × 100.000; residual = thu − vật tư − công; owner draw bằng công, được rút đúng một lần trong cash roll-forward.
- Mỗi tuần bắt đầu bằng cash cuối tuần trước; aggregates cộng đúng tuần và đúng cửa sổ.

Đơn vị tiền trong bảng: **VND**, không nghìn đồng; giờ là số thập phân. Cột hỏi/kiểm/sửa là ba cấp, không ba nhóm cộng độc lập.

| Tuần | Hỏi / kiểm / sửa | Kiểm không sửa | Giờ trực tiếp | Thu | Vật tư | Công quy ước | Residual | Cash cuối kỳ |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 / 6 / 2 | 4 miễn phí | 5,6 | 1.800.000 | 1.000.000 | 560.000 | 240.000 | 5.240.000 |
| 2 | 12 / 12 / 4 | 8 miễn phí | 11,2 | 3.000.000 | 2.000.000 | 1.120.000 | −120.000 | 5.120.000 |
| 3 | 10 / 6 / 4 | 2 trả phí | 8,0 | 3.800.000 | 2.000.000 | 800.000 | 1.000.000 | 6.120.000 |
| 4 | 10 / 3 / 2 | 1 trả phí | 4,5 | 1.900.000 | 1.000.000 | 450.000 | 450.000 | 6.570.000 |
| 5 | 8 / 5 / 3 | 2 trả phí | 7,3 | 2.900.000 | 1.500.000 | 730.000 | 670.000 | 7.240.000 |
| 6 | 9 / 6 / 4 | 2 trả phí | 7,9 | 3.800.000 | 2.000.000 | 790.000 | 1.010.000 | 8.250.000 |
| Sáu tuần | 55 / 38 / 19 | 19, gồm 7 trả phí | 44,5 | 17.200.000 | 9.500.000 | 4.450.000 | 3.250.000 | 8.250.000 |
| Tuần 5–6 | 17 / 11 / 7 | 4 trả phí | 15,2 | 6.700.000 | 3.500.000 | 1.520.000 | 1.680.000 | Không cộng hai số cash cuối tuần |

P14: `12×6 + 12×30 + 4×60 = 672 phút = 11 giờ 12 phút = 11,2 giờ`, không phải 11 giờ 20 phút. P62–64: `7×900.000 + 4×100.000 = 6.700.000`; `17×6 + 11×30 + 7×60 + 60 = 912 phút = 15,2 giờ`; `6.700.000 − 3.500.000 − 1.520.000 = 1.680.000`. Phí kiểm của bảy repair đã trong `7×900.000`; cộng thêm 700.000 là sai nhưng draft không làm vậy.

Huy thuộc một repair tuần 3, không thêm vào 8 inquiries/5 assessments/3 repairs tuần 5; chỉ thêm 1 giờ. Vân nằm trong 4 assessment-only tuần 1; Oanh trong 2 assessment-only tuần 3; khách chỉ hỏi khoản bù P41 trong 7 decline tuần 4; người đề nghị bản so cũ P47–51 trong 3 decline tuần 5; Sơn trong 4 repair tuần 6. Không cộng những ví dụ này lần nữa vào totals. Nếu bỏ hậu kiểm Huy, residual cuối tăng 100.000 lên 1.780.000 đúng như deletion test C5; không được xóa giờ mà giữ claim đã tính đầy đủ giờ đã phát sinh.

Cash kiểm biên: ngay cả giả định toàn bộ vật tư tuần phải trả trước mọi khoản thu tuần đó, tiền đầu tuần trừ vật tư lần lượt còn 4.000.000; 3.240.000; 3.120.000; 5.120.000; 5.070.000; 5.240.000 VND. Vì vậy P11/P58 không cần khoản vay hoặc doanh thu chưa nhận để mua parts trong mô hình. Đây là bound của khoản thử với draw cuối tuần, không phải dựng lịch thu chi từng ngày hay liquidity toàn tiệm. Cash cuối `5.000.000 + 3.250.000 = 8.250.000`; không gọi 8.250.000 là lợi nhuận.

## Nguồn thật, claim scope và source families

Đọc lại có mục tiêu ngày 2026-11-30 qua web tool, chỉ để kiểm existence/scope của premise và family; không nghiên cứu mở rộng ngành hoặc lấy giá mới vào world. Locator dưới đây thuộc **response web lượt audit**, có thể khác body lines của lần research 2026-11-29. Không sửa locator lịch sử cho khớp page động hiện tại, không lưu/tái phân phối raw source.

| ID / link | Đọc lại và kết luận được phép |
|---|---|
| SRC-11 — [Điện Thoại Vui, thay màn](https://dienthoaivui.com.vn/dia-chi-thay-man-hinh-dien-thoai-tphcm-uy-tin) | Lines 53–70 vẫn có published service/time/coverage/“giá từ” claims. VERIFIED ở mức trang công bố offer; không xác minh chất lượng, tốc độ thực, giá đại diện hoặc 500.000 VND parts của world. |
| SRC-12 — [Điện Thoại Vui, thay main](https://dienthoaivui.com.vn/thay-main) | Lines 108–110 nêu scope và giá tham khảo gồm VAT/công. Xác nhận đúng loại claim trong register; không phải supplier invoice, input cost hoặc margin. |
| SRC-14 — [CellphoneS, thu cũ đổi mới](https://cellphones.com.vn/thu-cu-doi-moi) | Lines 227–228/236/250 và 272–277 hỗ trợ offer có điều kiện theo máy/kiểm thực tế, gồm một số tình trạng lỗi. Không dùng các claim quảng bá khác hoặc giá ưu đãi hiện tại; không suy mọi máy được nhận hay khách thực chọn thế nào. |
| SRC-18 — [Điện Thoại Vui, giới thiệu](https://dienthoaivui.com.vn/gioi-thieu) | Line 43 tự nêu thành viên CellphoneS. Đủ để không tính hai tên là hai xác nhận độc lập; không phải ownership audit pháp lý hay chứng minh market power. |

Tính source family theo hồ sơ: SRC-09 trường; SRC-10 Chính phủ; SRC-11/12/14/15/18 một nhóm CellphoneS/Điện Thoại Vui; SRC-13 Care Center/Giá Kho; SRC-16/17 Vietfones. Tổng 10 page mới, **5 working families**; không 10 market confirmations và không hứa năm family độc lập về sở hữu. SRC-01–08 là pointers reuse Apple/Samsung/Google, không thuộc 10 page mới. Hai policy body supplier bị access gap không được tính là body đã đọc. Dossier ban đầu nói 7 page/4 family rồi section readiness/addendum cập nhật 10/5; đây là lớp bổ sung có chỉ dẫn rõ, không phải mâu thuẫn cùng phạm vi phiên bản.

Trong draft, các source chỉ đứng sau khả năng tồn tại offer sửa/đổi. Số 900.000/750.000/100.000/500.000, mức công, mọi counts và sáu tuần là SIMULATION. Nhãn VERIFIED-arithmetic của audit không chuyển những input này thành VERIFIED-industry. Không có source nào kiểm chứng Bình phản ứng vì cạnh tranh, người mua sẵn sàng trả mức phí đó, hay thu hẹp sản phẩm làm residual tăng; draft cũng không kết luận như vậy ở P16/P40/P46/P65.

## Lưu ý hồ sơ, mức ảnh hưởng và sửa có mục tiêu

1. **FC-N01 — metadata lỗi thời, noncritical, đã xác định.** `world-model.draft_boundary` nói chưa có prose; `knowledge-progression-map.script_status` là `not_started`, hash null và `limits[0]` nói script chưa tồn tại; ledger status còn self-checked. Actual draft đã tồn tại với hash ở trên. Không làm sai chronology/tiền trong truyện, không tự gọi đây là CF-03/08. Targeted fix: coordinator tạo record/revision mới nối đúng draft hash và audit; giữ input frozen và audit raw này nguyên trạng, không sửa hồi tố snapshot kiến trúc.
2. **FC-N02 — mức chắc của một câu support vượt dữ kiện draft, noncritical, chưa phải mâu thuẫn đã xác nhận.** `world-model.stages[S1].feedback` nói khách khác giữ máy “dù không rẻ nhất”; P07 chỉ cho biết khách đó muốn giữ và nhận sửa, không có báo giá đổi riêng của anh. Không thể lấy offer của Vân suy khoản bù của khách thứ hai. Draft P07 đã thận trọng, không cần thêm giá giả để sửa. Targeted fix ở revision hồ sơ mới: bỏ cụm so giá chưa được thể hiện hoặc gắn là niềm tin chưa kiểm của nhân vật; không biến nó thành fact về mọi khách. Không ảnh hưởng phép tính hay CNQ hiện tại.

Không có targeted fix bắt buộc cho số liệu/CF của draft trong scope này. Nếu revision đổi giá/counts/giờ/điều kiện thu/điều kiện hỗ trợ hoặc thêm factual claim, phải replay và review đúng revision đó; không mang kết luận này sang final chỉ vì title giống nhau.

## Những gì chưa được kiểm

NOT RUN: fieldwork, invoice/job logs thật, lương/nhu cầu/parts quality/độ phổ biến thực, ownership audit toàn bộ suppliers, truy cập lại mọi nguồn contextual/reuse, xác minh bản web đúng snapshot 2026-11-29, luật/thuế/bảo hành áp dụng thật, technical repair validation, từng ngày thu chi, chi phí chung/toàn tiệm và hậu kiểm sau tuần 6. Những thiếu hụt này không là material HOLD đối với phép tính và thế giới fiction hiện tại; sẽ trở thành giới hạn chặn claim nếu dùng để khẳng định ngoài đời.

Không đánh giá voice/naturalness, điểm GF/KV, listening/read-aloud, retention hoặc phản ứng khán giả. Không coi nguồn nói X là X được xác minh ngoài đời. Kết quả raw này khóa trước hòa giải với critique khác; mọi đánh giá follow-up thuộc artifact/revision mới và phải chỉ rõ input mới.
