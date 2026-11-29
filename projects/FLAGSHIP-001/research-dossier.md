# FLAGSHIP-001 — research dossier (desk research, v0.1)

## Câu hỏi và trạng thái

Research question: **Nguồn sơ cấp có thể giúp dựng một hồ sơ nghề đáng tin về những lựa chọn quanh intake, diagnosis, customer communication/consent, parts/warranty và device data ở tiệm sửa điện thoại nhỏ Việt Nam đến đâu; còn điều gì bắt buộc phải hỏi người làm nghề/khách hàng?**

Evidence run: desk research ngày 2026-11-29, 8 trang chính thức Apple, Samsung và Google. Không có phỏng vấn, quan sát cửa hàng, bảng giá, hồ sơ đơn sửa, dữ liệu POS, hóa đơn phụ tùng, hoặc kiểm tra thiết bị. Ba hãng khác nhau là ba nguồn gốc chính sách, nhưng trang của cùng một hãng không phải các phép đo độc lập; các hãng mô tả quy trình của chính họ và có lợi ích thương mại. Xem [source register](source-register.md).

Đây là corpus khởi đầu, chưa phải factual dossier của một tiệm Việt Nam và chưa chọn plot, protagonist, outcome hoặc ending.

## Kết luận hỗ trợ được

- Các hãng công khai quy trình riêng để bắt đầu repair request, kiểm tra/ước tính, xác nhận sửa, chuẩn bị dữ liệu và quản lý trạng thái/parts; khả năng sử dụng và phạm vi thay đổi theo hãng, model, version, khu vực và loại provider. `SOURCE`: SRC-01–08; claim IDs CLM-01–11.
- Có căn cứ để nghiên cứu **trade-off về thông tin và đồng ý**: estimates có thể ban đầu chỉ là ước tính; Google nói nếu inspection phát hiện chi phí cao hơn thì provider thông báo và chỉ bắt đầu sau khi khách chấp thuận khoản mới (SRC-07, lines 152–161). Apple VN nêu ước tính sau inspection và giá AASP do provider tự đặt (SRC-01, lines 22–24). Đây là các workflow hãng, không là nghĩa vụ hoặc quy tắc mọi tiệm.
- Có căn cứ để hỏi về **dữ liệu và khả năng chẩn đoán**: Samsung mô tả Maintenance Mode và vẫn khuyến nghị backup vì dữ liệu có thể bị xóa/khôi phục gốc trong một số trường hợp; Google mô tả Repair Mode có eligibility, còn factory reset xóa data (SRC-04, lines 51–61; SRC-08, lines 31–48; SRC-07, lines 108–128). Điều này không chứng minh mọi ca cần xóa dữ liệu hoặc mọi technician cần truy cập máy mở khóa.
- Có căn cứ để hỏi về **parts/status/after-service**: Apple iPhone Parts and Service History có labels và calibration states theo model (SRC-02, lines 26–59); Samsung nói authorized repair centers dùng genuine parts và điểm cụ thể cần xác nhận service availability (SRC-03, lines 40–52). Không khái quát thành mọi part thay thế đều phải được hãng xác thực.
- Có căn cứ về **parts/warranty trade-off** trong chính sách hãng: SRC-05 liệt kê một số điều kiện từ chối bảo hành Samsung; SRC-02 phân biệt Apple/AASP với Independent Repair Provider và nói provider độc lập có thể có repair warranty riêng. Phạm vi cần đọc từng policy, từng sản phẩm/kỳ; không nói sửa ngoài hãng tự động triệt mọi quyền bảo hành.

## Claim ledger

| Claim ID | SOURCE claim (đối tượng phát ngôn) | Evidence/locator | Trạng thái và giới hạn cho script |
|---|---|---|---|
| CLM-01 | Apple VN: AASP đưa estimate sau khi inspect, provider tự đặt service fees. | SRC-01, lines 22–24 | `SOURCE`; không phải price data cho tiệm độc lập hoặc mọi brand. |
| CLM-02 | Google Pixel workflow: sửa chữa chỉ bắt đầu sau khi provider thông báo phần chi phí tăng và khách approve. | SRC-07, lines 152–161 | `SOURCE`; workflow authorized Google, scope theo quốc gia/model; không áp cho cửa hàng Việt Nam. |
| CLM-03 | Apple iPhone Parts and Service History có các trạng thái Genuine, Unknown, Unverified, Used; phần hiển thị tùy mẫu/phiên bản. | SRC-02, lines 26–53 | `SOURCE`; không phải trạng thái chung cho Android hoặc mọi parts market. |
| CLM-04 | Apple nêu một số parts cần calibration/Repair Assistant để hoàn tất; chưa hoàn tất có thể ảnh hưởng chức năng cụ thể. | SRC-02, lines 56–60 | `SOURCE`; không suy quy trình với mọi loại repair. Trước script cần chốt model/iOS và kiểm lại trang. |
| CLM-05 | Apple nói Independent Repair Provider có thể tiếp cận parts/tools/training/guides/diagnostics chính hãng; repair của họ không được Apple warranty/AppleCare bảo hành nhưng provider có thể có bảo hành riêng. | SRC-02, lines 91–111 | `SOURCE`; là chương trình Apple, không xác nhận mọi tiệm đủ điều kiện hoặc có quyền truy cập. |
| CLM-06 | Samsung VN mô tả trung tâm ủy quyền được đào tạo/dùng linh kiện hãng; khuyên liên hệ trước vì khả năng sửa khác theo địa điểm; service page dẫn người dùng đến Maintenance Mode. | SRC-03, lines 40–52 | `SOURCE`; chỉ authorized network. Không phải benchmark cho ngành. |
| CLM-07 | Samsung Maintenance Mode và Google Repair Mode tạo một môi trường/chế độ giới hạn dữ liệu theo điều kiện thiết bị; hãng vẫn khuyên sao lưu/đưa factory reset làm phương án trong tình huống không tương thích. | SRC-04, lines 51–76; SRC-07, lines 108–128; SRC-08, lines 31–48 | `SOURCE`; mỗi mode hãng/model riêng, không đảm bảo data safety tuyệt đối; không hướng dẫn kỹ thuật trong script. |
| CLM-08 | Samsung warranty VN: một số trường hợp ngoài coverage gồm hư hỏng vật lý/nước và service/repair do cá nhân/tổ chức không được ủy quyền, theo đánh giá/điều khoản policy. | SRC-05, lines 561–594 | `SOURCE`; không paraphrase thành “mọi sửa ngoài hãng làm mất toàn bộ bảo hành”. Không diễn giải luật người tiêu dùng. |
| CLM-09 | Samsung care app: một số estimate chỉ áp cho một số sự cố và actual price có thể khác theo model/khu vực; service availability/tracking thay đổi theo quốc gia. | SRC-06, lines 101–123 | `SOURCE`; chức năng platform không phải giá thị trường. |
| CLM-10 | Samsung self-diagnostic có thể kiểm tra một số components (speaker, battery, touch, camera, sensors), cho kết quả/hướng dẫn bước tiếp; bài viết nói chạy trước khi book có thể tiết kiệm thời gian tại service center. | SRC-06, lines 122–130 | `SOURCE` về tool hãng; không chứng minh mức chính xác hay thay thế kỹ thuật viên inspection. |
| CLM-11 | Google Pixel repair instructions hiện chỉ áp dụng danh sách vùng; Vietnam không nằm trong danh sách mail-in/walk-in hiển thị, trang hướng người ở vùng khác liên hệ Google support. | SRC-07, lines 27–36, 38–93 | `SOURCE` về official Google channel ở lần truy cập; không kết luận không có sửa Pixel tại Việt Nam hoặc không có repair partner độc lập. |
| CLM-12 | Các tài liệu hãng không cho dữ liệu thực của một tiệm độc lập ở Việt Nam về giá, wages, margins, daily volume, turnaround, inventory, repeat faults hoặc customer trust. | Scope review SRC-01–08 | `VERIFIED` về giới hạn corpus đã thu thập; không phải claim rằng không tồn tại dữ liệu ở nguồn khác. |

## Bản đồ công việc — phần có nguồn và phần cần hỏi

| Giai đoạn / quan hệ | Evidence hiện có | Câu hỏi cần fieldwork, chưa phải fact |
|---|---|---|
| Khách mô tả triệu chứng, model, phụ kiện/lịch sử sửa | Google workflow thu issue categories/details và optional description; Samsung app dẫn từ symptom search đến diagnostics/help (SRC-06; SRC-07). | Tiệm nhỏ hỏi gì đầu tiên? Khách đến trực tiếp hay nhắn? Ai xác nhận model/IMEI và bằng cách nào? Có tình huống khách không nhớ/ngại cung cấp? |
| Kiểm tra/triage và estimate | Apple AASP inspect rồi estimate; Samsung phone self-diagnostic và một số estimate; Google provider inspects, nêu cost/time (SRC-01, SRC-06, SRC-07). | Tiệm dùng kiểm tra nào; phí diagnostic có hay không; khi chưa tái hiện lỗi, họ mô tả uncertainty ra sao; có báo giá range hay một giá; khách đồng ý gì trước khi mở máy? |
| Giao tiếp, consent, đổi giá | Google yêu cầu báo và nhận approval trước khi sửa nếu chi phí tăng; page khuyên hỏi parts availability, appointment, time, diagnosis cost (SRC-07). | Có phiếu đồng ý, chat, gọi điện hay xác nhận miệng? Ai có quyền thay đổi scope? Khách từ chối sau khi đã kiểm máy thì hai bên xử lý phí/thiết bị thế nào? Không có field evidence hiện tại. |
| Dữ liệu/riêng tư | Samsung Maintenance Mode và Pixel Repair Mode/reset có hướng dẫn hãng; Apple service page nói repair options/privacy, nhưng chưa quan sát quy trình cụ thể của shop nhỏ. | Khách có backup? Máy bật được không? Mode phù hợp model/version? Nếu khách không muốn mở khóa, việc nào còn kiểm được? Tiệm xin consent truy cập/backup thế nào? Không hỏi PIN/thu credentials trong script. |
| Parts và thời gian chờ | Apple parts status/calibration, Samsung authorized parts/location, Google partner check parts availability (SRC-02, SRC-03, SRC-07). | Tiệm mua parts từ ai, hàng có/không, part new/used/refurbished, thời gian giao, đổi trả/credit và risk dead stock ra sao? Không có supplier quotes hoặc inventory records. |
| Warranty/aftercare | Các hãng có terms/repair guarantee riêng; Google repair provider được khuyên nói về warranty của part/service; Samsung policy giới hạn một số cases (SRC-01, SRC-02, SRC-05, SRC-07). | Tiệm độc lập ghi warranty bao lâu/cho hạng mục gì? Khác gì warranty thiết bị hãng? Có return visit/rework không? Cần xem phiếu thật đã ẩn dữ liệu hoặc interview consent. |
| Bàn giao và close | Samsung/Google có status tracking ở chương trình cụ thể; Apple status qua Apple/AASP (SRC-01, SRC-06, SRC-07). | Tiệm kiểm cùng khách ra sao; có báo parts changed/limitations; khách nhận lại phụ kiện, SIM, dữ liệu; khi lỗi quay lại thì ai nhận đầu tiên? Chưa quan sát. |

## Ràng buộc, thất bại và counterpossibilities

Các mục sau là **questions / candidate situations**, không phải số liệu hay sự kiện đã xảy ra ở tiệm Việt Nam:

- Triệu chứng chỉ xuất hiện lúc nóng/lúc có mạng hoặc không lặp lại khi tiếp nhận; lúc đó estimate có thể là giả thuyết chứ chưa phải diagnosis. Cần hỏi kỹ thuật viên và đối chiếu job record.
- Máy không khởi động/không đủ điều kiện bật privacy mode; khách chưa backup hoặc không đồng ý reset; kỹ thuật viên có thể phải dừng một số tests thay vì vượt quyền truy cập. Cần nguồn interview/consent thực tế.
- Parts không sẵn; ước tính thời gian/giá thay đổi; khách chấp nhận chờ, rút máy, lấy máy chưa sửa hoặc chọn phương án khác. Đây là khả năng cần kiểm, không có frequency data.
- Máy có nhiều lỗi/phụ kiện hỏng nhưng khách chỉ chọn xử lý một vấn đề; estimate và consent phải giữ đúng scope đã đồng ý. Cần intake records/interviews.
- Repair thành công một chức năng nhưng không giải quyết symptom khác, hoặc lỗi tái diễn; cần feedback/return records trước khi dùng làm case.
- Parts status/repair calibration hoặc warranty policy của một hãng có thể bất lợi cho sửa chữa độc lập; counterpossibility là có những hạng mục không bị hạn chế, provider có warranty riêng, hoặc không cần part liên kết hãng. Cần parts/model-specific verification, không dùng villain narrative.
- Hãng có thể quảng bá authorized service là lựa chọn tốt hơn; đây là claim marketing của hãng. Không coi đó là kiểm định so sánh chất lượng toàn ngành.

Không nghiên cứu/đề xuất hướng sửa pin; không khẳng định repair luôn xóa dữ liệu hoặc mọi máy mất kín nước/chống bụi sau mở. Claim vật lý đó cần model-specific source/qualified tech verification nếu sau này material.

## Gaps cần lấp trước script facts

1. Ít nhất 2–3 interview độc lập với người làm ở shop nhỏ khác nhau, có consent; hỏi người sửa, người định giá/nhập hàng, chủ tiệm nếu có thể. Không gọi convenience interviews là đại diện.
2. Một vài job sheet/estimate/warranty return đã xóa thông tin nhận diện và có permission; xác nhận tên bước thực tế, giờ chờ, phần nào estimate/consent.
3. Nguồn parts: invoice/quote theo hãng-model, part type, ngày, bảo hành supplier/đổi trả. Không dùng giá bán lẻ online thay wholesale cost.
4. Price/time/workload có date/location/sample; phân biệt gross service revenue, parts cost, gross margin, labor compensation, net operating income và owner capital.
5. Kiểm điều kiện/current software với model cụ thể trước khi viết dữ kiện về repair modes, calibration hoặc parts status.
6. Nếu dùng terms bảo hành, review policy hiện hành theo đúng model/khu vực/provider và có người phù hợp kiểm; dossier không phải tư vấn luật.

## Ngân hàng `SIMULATION` nếu author cần economics

Không điền một ledger hay nhân vật vào đây. Nếu script cần phép tính, author có thể tự chọn inputs/sensitivity ở một sheet/script annex, và label rõ mọi giá trị là giả định:

| Biến | Đơn vị/kỳ | Câu hỏi model cần quyết định |
|---|---|---|
| Ngày mở cửa, giờ mở cửa | ngày/tháng; giờ/ngày | Ca nào có người trực? Giờ chủ có được trả công trong model không? |
| Intake và mix job | số job/tháng theo hạng mục | Cần tách diagnosis-only, jobs được chấp thuận, jobs chưa sửa/return; không preset tỷ lệ. |
| Service price/labor | VND/job; phút hoặc giờ/job | Ai đặt mức; trước/sau thuế/phí; có tính rework và diagnosis time không? |
| Parts cost/inventory | VND/part; units on hand; days in stock | Tách new/used/refurbished và supplier terms; vốn tồn kho không đồng nhất expense và cash flow. |
| Fixed cost | VND/tháng | Thuê, điện, mạng, công cụ, phần mềm, vận chuyển; chỉ thêm mục có căn cứ hoặc là giả định gắn nhãn. |
| Labor capacity | giờ hữu ích/ngày và giờ bảo hành lại | Không giả định toàn bộ thời gian mở cửa là billable. |
| Return/rework/warranty reserve | job/tháng hoặc % jobs, VND/repair | Cho author tự đặt range; không gán xác suất thực từ manufacturer manuals. |
| Cash/inventory capital | VND đầu kỳ và VND kỳ cuối | Phân biệt vốn ban đầu, dòng tiền, operating profit và tiền bị kẹt trong parts. |

Tính theo công thức và đưa assumptions vào script khi material. Chạy ít nhất một downside/base/upside do author tự chọn, không ép một kết cục: job mix, parts delay, utilization, callback và unpaid owner labor có thể đổi economics khác nhau. Không dựng số liệu Việt Nam giả dưới dạng `SOURCE`.

## Claim verification matrix trước sử dụng

| Claim family | Evidence hiện có | Trạng thái | Việc cần làm trước khi gọi VERIFIED trong script |
|---|---|---|---|
| AASP price estimate, parts/location variability | SRC-01 | `SOURCE`, manufacturer-specific | Check lại trang/coverage tại ngày draft; chỉ nói về AASP/Apple. |
| iPhone parts history/calibration | SRC-02 | `SOURCE`, model/OS-specific | Check model/part/iOS cụ thể; tránh phổ quát hóa. |
| Samsung mode/warranty and official service-center practice | SRC-03–06 | `SOURCE`, manufacturer/authorized channel | Recheck current pages and current policy effective date; không quy định hành vi mọi shop. |
| Google Repair Mode/data reset and official service workflow | SRC-07/08 | `SOURCE`, eligible Pixel/location | Check model/Android version/current region. Nêu rõ Vietnam không nằm trong official option list ở lần truy cập hiện tại nếu claim đó còn material; không nói không có dịch vụ nào khác. |
| Tiệm nhỏ Việt Nam về giá, lãi, hours, returns, parts sources, customer consent | Chưa có | `unresolved` | Interview/records/quotes có consent; sample/location/date/method. |
| Một nhân vật lựa chọn một repair path | Chưa có | `not yet authored` | Chỉ quyết định sau khi brief có nguồn/consent hoặc đánh `SIMULATION`; không chọn trước ở research. |

## Synthesis và điều có thể đổi kết luận

Desk research tạo một khung tác vụ có thể dùng để đặt câu hỏi: complaint → inspect/estimate → approval → parts/service decision → data protection/calibration → handoff/aftercare. Đây là **INTERPRETATION** tổng hợp workflow hãng, không khẳng định mọi tiệm theo trình tự đó. Tiệm nhỏ có thể bỏ một số bước, dùng nhà cung cấp thứ ba, sửa hạng mục không cần repair-mode, hoặc không nhận case cần truy cập dữ liệu.

Evidence gaps có thể đổi hướng chủ đề: nếu interview cho thấy phần quyết định chính là parts credit/return chứ không phải data consent, shift central question sang inventory/cash; nếu tiệm thường từ chối jobs không rõ diagnosis, focus vào scope/communication; nếu không có bằng chứng đáng tin về economics, tránh gọi script là “business profitability story” và giữ nó là occupational process story. Không suy audience retention, market prevalence hay repair success từ tám trang hãng.

## Coordinator readiness review trước author

Sau khi ba file đã được ghi, research_assistant gặp usage limit trước handoff cuối; coordinator đọc hồ sơ và mở lại SRC-01 (ước tính AASP sau inspection, fees tự đặt), SRC-04 (scope Galaxy/OneUI5, backup warning), SRC-07 (scope region, costs approval và preparation), SRC-02 (independent provider và warranty riêng), SRC-05 (policy hiệu lực20-11-2026). Năm nhóm claim chính khớp nội dung trang trong scope. Không giả đây là review độc lập toàn8trang hoặc đã có fieldwork.

Quyết định dùng một **fiction occupational story** với economics hư cấu công khai, không chân dung đại diện ngành hoặc feasibility/investment story. Thiếu interview/records không bị che: author được sáng tác đời sống/giá/tác vụ cụ thể và kiểm consistency, không gọi chúng là observations thật. Những câu policy/model-specific không cần cho plot nên được lược; nếu material thì giữ scope và check riêng. Không bắt buộc thực hiện downside/base/upside table nếu script không đưa full profitability model; chỉ audit sensitivity của phép tính thực sự ảnh hưởng lựa chọn. Đây là điều chỉnh biên tập trong phạm vi flagship, không thay frozen research của experiments.
