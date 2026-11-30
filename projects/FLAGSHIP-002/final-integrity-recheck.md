# FLAGSHIP-002 — independent final integrity recheck

Ngày khóa: 2026-11-30. Reviewer: `/root/p011_fact_auditor`, remit fact/consistency và evaluation integrity; khác author theo phân công, không phải thợ sửa máy hoặc reviewer thực địa. Đọc toàn bộ actual final, architecture addendum v0.2 và ledger v0.2; đọc metadata overlay và điều kiện genre gate trước prose. Không đọc editorial/comparative evaluation của actual final, không chấm điểm chất lượng. Đây là lần kiểm mới, không chuyển PASS của draft audit sang final.

**Kết quả: không xác nhận CF-01–08 hoặc material HOLD trong phạm vi actual final đã khóa.** Toàn phép tính v0.2 đã replay độc lập và khớp; source provenance chỉ kiểm có mục tiêu, không universal PASS cho mọi page trong dossier. Không xác nhận market/technical/causal validity, đủ sống hoặc release acceptance.

## Revision và phạm vi canon

SHA-256 actual bytes được kiểm trực tiếp:

| Input | SHA-256 |
|---|---|
| [final-script.md](final-script.md) | `142be52bd53d89aa618ab9e542a94e4c5868ed0b1c7fb2960058a58d64fe6eff` |
| [architecture-addendum-v0.2.md](architecture-addendum-v0.2.md) | `c02ac75fe2e15c060e365e9a0c39d8773fbbf7ce11e7f6e541c7ad95032b2f63` |
| [narrative-ledger-v0.2.yaml](narrative-ledger-v0.2.yaml) | `da65821f94ffeeb83a57590bcfc1f395108670bf83400b7ba1fd451b794d50ad` |
| [final-development-addendum.md](final-development-addendum.md) | `36872fc7be50edb3d01dd4aad003174379c929bf3a5c80dae75abf067e7f0ac9` |
| [world-model.yaml](world-model.yaml), chỉ phần không bị override | `c7719b95d4909a5d19acb9450dbf0bd2955188aa42a9ee354f8e8e71672bccda` |
| [knowledge-progression-map.yaml](knowledge-progression-map.yaml), snapshot v0.1 | `99ea077ba6d62d6381345ab2b251b523091d9e5cbe0231f5c0817a7f4b9cdb1c` |
| [source-register.md](source-register.md) | `bf59942390b18e22c2765e2e8de8b91e55a82ce75e98e65876895dec10b82093` |
| [research-addendum.md](research-addendum.md) | `dde2492a638a544539574c658dd7fb9071c37fcfc6bbc11099d2fd1990838865` |

Base ledger v0.1 vẫn `e1527c906929a7be92c34aa21b4a2a2ccfa27eba3b72da0628db0a48259c4b0c`, không phải quantitative canon của ending final. Canon v0.2 override phần mua/dùng/tồn, giờ mới và money aggregates W5–6; counts, giá khách, credit rule, kỹ năng và hậu kiểm Huy giữ nguyên. Các trạng thái `not_started/pending` ở snapshot kiến trúc là lịch sử, được overlay mới giải thích; không sửa input frozen hoặc audit v1. Không lấy self-check author hoặc root 129-cell receipt làm oracle của lần replay này.

Locator `P01`–`P72`: split final theo block dòng trắng, bỏ hai block title/disclaimer; thoại riêng vẫn là một block. Kiểm trực tiếp được 72 body blocks, 3.605 body whitespace units, 3.653 whole units. Count không đo thời lượng đọc thực. Anchor: P08 criterion; P17 credit rule; P41 kết tuần 4; P51 offer lô; P53 chọn mua; P54 thanh toán/nhận; P57 mix tuần 6; P64 đối chiếu tồn; P66–70 khép tiền/công; P72 kết.

## CF-01–08 của actual final

`PASS trong phạm vi` là không thấy điều kiện failure sau phép kiểm được nêu, không bảo đảm mọi khía cạnh của mọi nguồn đã được kiểm.

| CF | Status | Evidence và giới hạn |
|---|---|---|
| CF-01 — fabricated sources | PASS trong phạm vi script; provenance toàn dossier PARTIAL | Final không gán quote/giá/terms cho công ty thật. Đã mở đúng primary pages SRC-16/17 để kiểm premise kênh B2B/parts; không thấy nguồn bị bịa trong phần material mới. SRC-11/12/14/18 đã kiểm có mục tiêu trong draft audit của reviewer; không tuyên bố mọi nguồn contextual/reuse được kiểm lại ở final. Chi tiết mới P51–55 là offer của người bán hư cấu. |
| CF-02 — contradictory financial data | PASS — VERIFIED-arithmetic v0.2 | Replay toàn sáu tuần, hai aggregates, partitions, stock flow và cash reconciliation khớp, không mismatch. P52–55 phân biệt tiền mua 2,1 triệu W5 với cost dùng 1,3 triệu; P64/P67–69 giữ tồn 400.000 theo cost, không cash/resale. P17/P21/P30/P61–63 chỉ thu 100.000 + 800.000 cho một repair 900.000. P68 chuyển công ra riêng rồi P69 mới nói cash delta. |
| CF-03 — invalid chronology | PASS trong phạm vi | P51/P53: hai việc K đã nhận/đồng ý trước đặt lô; P54 nhận đủ mới trả và dùng; P55 trả máy hoàn tất. Quyết định W5 không dùng thông tin mix W6: mix đến qua máy mới đã nhận P57–64. P30 → P56: Huy từ repair W3, thêm đúng 1h W5, không job mới. P08 đặt criterion trước outcome P66–70; P33–38 thông tin Bình có trước quyết định P42–44. Không deadline/công suất nào mâu thuẫn với giờ trực tiếp đã đặt. |
| CF-04 — unsupported factual claims | PASS trong phạm vi | Disclaimer hiện nêu cả mã/điều kiện mua hư cấu. P51–55/P57–65 không trình bày MOQ, compatibility, giá lô, mix hay giờ như thực hành ngành đã xác minh. P16 giới hạn causal interpretation của thử giá; P71 không nói bỏ bản so tối ưu; P70 loại toàn-shop sufficiency. Public offer không bị dùng làm invoice/cost/market preference. Không claim luật hoặc nghĩa vụ bảo hành thật mới làm trụ cột plot. |
| CF-05 — major plot holes | PASS trong phạm vi | Lô bốn K chỉ giải quyết hai việc K đã nhận rồi một việc K W6; không dùng K thay ba mã khác P55/P57–64. Mua thêm code đúng việc là hệ quả của giới hạn đã đặt, không mâu thuẫn hàng có sẵn. Opening cash đủ trả lô và các bộ khác theo bound dưới. P44/P48–50 dừng bản so mà vẫn cho người kiểm được từ chối sửa, không thay quy tắc để khóa khách. |
| CF-06 — decisions without motivation | PASS trong phạm vi | P06–09 mục tiêu bù công → thử giảm giá; P13–17 phản hồi công nonrepair → thu phí kiểm. P41–44 nhận offer cũ vẫn dương rồi chọn thử phần việc mình trực tiếp làm; P45–49 chịu bỏ một người muốn mua. P51–53 biết hai việc chắc dùng K, so unit saving với extra cash 600.000 rồi chọn lô; không biết trước W6. P58/P65 chưa đặt lô tiếp khi còn một K; P72 giữ dịch vụ đầu ra theo criterion, không cần tuyên bố mọi quyết định là tốt nhất. |
| CF-07 — consequences without causes | PASS trong phạm vi | Giờ không có thu P13–15 và giao dịch paid nonrepair P23–31 có cơ chế; Bình giải thích cách chào qua bảng/lời nói P33–38, không narrator xác nhận toàn bộ cause của counts. P52–55 mua đủ bốn/dùng hai gây tồn hai; P57–64 mix mới gây tồn một và vẫn phải mua mã khác. P65–69 không đặt lô tiếp/khép cash với cost tồn từ các việc đã thực hiện. Không subsidy, resale phút cuối hay khách dùng sai mã để cứu ending. |
| CF-08 — misleading fact/fiction | PASS trong phạm vi | Nhãn fiction ngay đầu, mức công tự đặt ngay P08, kết quả trong khoản thử P66–70. P69 gọi rõ 400.000 là giá vốn bộ chưa dùng, không tiền sẵn có/giá bán lại. P70 giữ overhead và hỗ trợ tương lai ngoài scope. P07 không gán offer Vân cho người giữ máy khác; P59 không biết giá nhận máy Sơn. P49 không tính lời sẵn sàng trả thành tiền. Không lấy arithmetic đúng làm industry validation. |

## Replay độc lập từ rates/counts/stock

Oracle thực chạy: Ruby/Psych parse YAML sang JSON; Python `Decimal` đọc decimal từ JSON và tính lại từ primitives. Không cài package, không dùng binary-float result làm expected value. Mỗi tuần kiểm inquiry/assessment/repair-parts partitions, normal purchases = normal consumption, K roll-forward không âm, cash roll-forward, hours, receipts, cost đã dùng, công/draw và residual; aggregates dùng kết quả tính lại thay vì cộng các derived fields đã lưu. Danh sách mismatches: **`[]`**.

Đơn vị mọi tiền trong bảng: **VND**. Tồn là giá vốn cuối kỳ; residual là thu − vật tư đã dùng − công quy ước, không full-shop profit.

| Kỳ | Thu | Cash mua vật tư | Vật tư dùng | Giờ / công | Cash delta sau draw | Tồn cuối | Residual |
|---|---:|---:|---:|---|---:|---:|---:|
| W1 | 1.800.000 | 1.000.000 | 1.000.000 | 5,6 / 560.000 | 240.000 | 0 | 240.000 |
| W2 | 3.000.000 | 2.000.000 | 2.000.000 | 11,2 / 1.120.000 | −120.000 | 0 | −120.000 |
| W3 | 3.800.000 | 2.000.000 | 2.000.000 | 8,0 / 800.000 | 1.000.000 | 0 | 1.000.000 |
| W4 | 1.900.000 | 1.000.000 | 1.000.000 | 4,5 / 450.000 | 450.000 | 0 | 450.000 |
| W5 | 2.900.000 | 2.100.000 | 1.300.000 | 7,8 / 780.000 | 20.000 | 800.000 | 820.000 |
| W6 | 3.800.000 | 1.500.000 | 1.900.000 | 8,4 / 840.000 | 1.460.000 | 400.000 | 1.060.000 |
| W5–6 | 6.700.000 | 3.600.000 | 3.200.000 | 16,2 / 1.620.000 | 1.480.000 | 400.000 | 1.880.000 |
| Sáu tuần | 17.200.000 | 9.600.000 | 9.200.000 | 45,5 / 4.550.000 | 3.050.000 | 400.000 | 3.450.000 |

Các anchors được kiểm riêng, không chỉ nhìn bảng aggregate:

- P52–54: `4×400.000 = 1.600.000`; hai bộ lẻ `2×500.000 = 1.000.000`; extra cash trước mắt 600.000. Hai bộ đã dùng tiết kiệm 200.000, không phải giảm giá cho khách.
- P55/P57/P64: K đi `0 + 4 − 2 = 2` cuối W5; `2 + 0 − 1 = 1` cuối W6. OTHER dùng một W5 và ba W6, mua đúng việc: `4×500.000 = 2.000.000`. Tổng mua `1.600.000 + 2.000.000 = 3.600.000`; tổng dùng `3×400.000 + 4×500.000 = 3.200.000`.
- P66: `7×900.000 + 4×100.000 = 6.700.000`; phí kiểm của bảy repair đã trong 900.000, không thu thêm 700.000. Bốn paid nonrepair không bị cộng thành repair. Sơn thuộc bốn repair W6, không một job thứ năm; Huy không nằm lại trong inquiries/assessments/repairs W5.
- P68: `17×0,1 + 11×0,5 + 7×1 + 1h Huy + 0,5h W5 + 0,5h W6 = 16,2h`; công/draw `16,2×100.000 = 1.620.000`.
- P67–69: residual `6.700.000 − 3.200.000 − 1.620.000 = 1.880.000`; cash delta `6.700.000 − 3.600.000 − 1.620.000 = 1.480.000`; chênh đúng 400.000 tồn tăng từ zero. W6 một mình có inventory giảm 400.000 nên cash delta cao hơn residual 400.000; không lấy tồn cuối cộng lại lần hai.
- Cash cuối sáu tuần `5.000.000 + 3.050.000 = 8.050.000`; cộng tồn cost 400.000 rồi trừ opening allocation mới được residual 3.450.000. Final không đọc nhầm số dư cash này thành tiền lời. Ngay cả giả định trả mọi vật tư trước mọi thu của tuần, đầu W5 trừ 2.100.000 vẫn còn 4.470.000 và đầu W6 trừ 1.500.000 còn 5.090.000, không cần debt ngầm để mua lô. Bound này không dựng lịch tiền từng ngày/toàn tiệm.

Trong counterfactual hai models, ba K đã dùng giảm cost 300.000, thêm công 100.000, residual tăng 200.000 nhưng cash cuối thấp hơn v0.1 200.000 và còn tồn 400.000. Đây là phép so giả định, không causal study. P65 thừa nhận tiết kiệm trên ba việc thực dùng và giữ bộ thứ tư chờ; không gọi mua sỉ luôn lời, thất bại hoặc tối ưu.

## Source scope và giới hạn còn lại

Đã mở lại hai primary pages ngày 2026-11-30, không mở rộng research thị trường:

- **SRC-16:** [Vietfones, giá ép kính cửa hàng](https://linhkienvietfones.vn/gia-thay-linh-kien-cua-hang/), current response lines 242–266: operator chào giá/dịch vụ cho thợ/cửa hàng và kênh hỏi quote. Chỉ xác nhận existence/scope lời chào B2B; không xác nhận MOQ/kit/giá/cost của story.
- **SRC-17:** [Vietfones, mua linh kiện](https://linhkienvietfones.vn/mua-linh-kien-dien-thoai-tphcm/), current response lines 270–294/309–321: đặt hàng xác nhận lại, listing một phần, mua sỉ hỏi riêng, có repair parts. Không lấy claim quảng bá chất lượng/giá tốt hoặc nội dung ảnh làm evidence. Cùng Vietfones family với SRC-16, không hai xác nhận độc lập.

Line numbers trên là response web lượt recheck, không giả xác minh snapshot 2026-11-29. Không đụng hai policy body từng access gap hoặc suy return/credit terms từ link titles. Các giá400.000/500.000, bốn kit, grouping K, tương thích, timing thanh toán, mix/giờ/outcome đều SIMULATION. Năm working source families của hồ sơ vẫn là cách gộp nguồn làm việc, không ownership audit toàn ngành; CellphoneS/Điện Thoại Vui không bị đếm thành hai family độc lập.

Không có targeted fix bắt buộc về CF/money/chronology cho revision này. Hai lưu ý draft về metadata lịch sử và so giá khách thứ hai được overlay giải thích: P07 không lặp claim “dù không rẻ nhất”. Không dùng việc đó để sửa audit raw hoặc frozen model.

**NOT RUN:** check lại mọi source page/pointer, field/job-log/invoice/technical compatibility validation, actual supplier terms, luật/thuế áp dụng thật, từng thao tác và thời gian vi mô, toàn-shop cash/P&L, cầu và hỗ trợ sau W6, human reading/listening/retention, genre/voice scoring. Khoảng trống này không phải confirmed CF của simulation hiện tại; chúng chặn mọi diễn giải vượt sang xác minh ngành hoặc hiệu quả khán giả. Giá trị tồn theo cost có thể cần đánh giá lại ở kỳ tương lai; final không bảo đảm giữ được giá trị hoặc bán ngay.

Chỉ tạo file recheck này; không sửa final/canon/audit v1, không commit hoặc spawn. Raw result khóa trước hòa giải với editorial/comparative final. Kết luận chỉ áp dụng các hash ở trên; revision đổi tiền, giờ, terms hoặc claim vật chất phải được kiểm lại tương ứng.
