# FLAGSHIP-001 — author record, draft v1 khóa trước critique

Ngày thực hiện: 2026-11-29. Remit được giao: author/narrative simulation trong vai ai_engineer đang có; đây không phải bằng chứng credentials nghề sửa máy hoặc một tác giả con người. Chỉ ghi bảy file phát triển được giao; không sửa research, README, experiments, rubric, editorial review hoặc final. Không subdelegate, commit, push hay publish.

## Trình tự thực sự

1. Đọc AGENTS, charter/scope/methodology, execution plan Phase01; đọc playbook0.1, narration guide và findings; đọc topic brief, research dossier và source register. Không đọc experiment scripts hoặc condition directories để lấy plot/giọng. Nghiên cứu đã có trước development; không thực hiện thêm web research hoặc fieldwork trong author run.
2. Dựng [world model](world-model.yaml), rồi [character bible](character-bible.md). Chọn ngôi ba giới hạn ở Hạnh, tiệm hư cấu Việt Nam, một ca chưa sửa và cộng sự chuyển việc. Tự chọn plot/outcome; không lấy lộ trình bậc hay tăng trưởng tháng làm khung.
3. Dựng [decision/state ledger](narrative-ledger.yaml) với state trước–sau, lựa chọn thay thế, thời gian, thông tin và cash/liability; rồi [architecture](story-architecture.md), [outline](chapter-outline.md).
4. Viết [draft v1](draft-v1.md). Bản prose đầu ghi vào file có2742 whitespace units, dưới brief. Trước critique, mở rộng các tác vụ/quan hệ cần nền: nhu cầu Lan, intake/consent hư cấu, lịch sử Hạnh tự hẹn quá sớm, khả năng tự quyết của Lan, việc mới của Thu, kiểm lại không đạt và cuộc gọi báo trễ. Check kế tiếp3574, rồi3646units. Tự chỉnh thêm phí chuyển trả và câu giá phương án chưa đặt để tránh một lời hứa chưa có nguồn lực; bản khóa cuối3649units. Đây là author-stage expansion/self-edit tuần tự, không chọn best-of và không phải targeted revision sau critic. Không bảo tồn mọi trạng thái trung gian thành output độc lập; Git chưa commit các file này ở thời điểm khóa.
5. Tự đọc chronology và tiền; chạy count/hash, phép tính và YAML parse. Coordinator có góp ý hẹp trong development:900k ngoài phần thuê/phí vẫn chứa800k nghĩa vụ hoàn cọc, phải đổi nhãn. Đã sửa cả world/ledger và prose; không gọi khoản này là tiền tự do. Đây là góp ý phối hợp, không independent editorial review của toàn script.

## Nguồn được dùng thực sự và nhãn

SRC-01 lines22–24 / CLM-01 và SRC-07 lines152–161 / CLM-02 trong [dossier](research-dossier.md) gợi câu hỏi kiểm tra–ước tính và ai chấp thuận khi điều kiện đổi. Chúng mô tả AASP/Google, không chứng minh cách làm tiệm nhỏ Việt Nam. Author đọc qua dossier/register đã được coordinator kiểm trước, không tự mở lại trang hãng trong run này. Không có câu manufacturer-policy fact trực tiếp trong draft; không cần model/OS/mode hiện hành cho plot.

Mọi người, lời thoại, triệu chứng/kiểm tra cụ thể, linh kiện không đạt, supplier terms, thời gian, giá, tiền thuê còn lại và công buổi đều **SIMULATION**. Disclaimer tự nhiên đầu script nói rõ hư cấu và phạm vi nguồn. Quy trình hư cấu không được gọi là field-verified. Không có interview, hồi ức nghề thật, dữ liệu giá, policy warranty, hướng dẫn sửa pin, bypass, mật khẩu thật hoặc khẳng định mất dữ liệu/chống nước. Không trích transcript/nguyên văn nguồn vào prose.

## Kết quả kiểm tra tự thực hiện

| Check/oracle | Kết quả và giới hạn |
|---|---|
| Python `len(text.split())`, toàn file UTF-8 bao gồm title/disclaimer | **3649units PASS** dải3600–4000. Có79 block ngăn bởi dòng trống, gồm title; đây không phải đoạn ngôn ngữ học hoặc annotation E/M/S. |
| SHA-256 bytes draft | `bc8e938f3405f8526d4672fa085ac342ef14f3ab91f832a7dd0d9da51f34a13f` |
| Estimator của lab, N/240 tới N/200 | **15,20–18,25phút ước lượng**. Không đọc đo, không audio hoặc audience testing. |
| Python cash witness | `2500000 + 800000 - 1100000 - 50000 - 250000 - 800000 - 1000000 = 100000` đồng sáng thứHai sau trả thuê. **PASS** phép tính, không xác nhận giá thực. |
| Python spread/alternative/liability | `1600000-1100000-50000=450000` trước công/overhead nếu sửa thành công; alternative `1250000+50000=1300000`; `900000-800000=100000` sau bảo vệ cọc. **PASS**. Không thu800k balance, không gọi khoản claim1100k là cash. |
| Ruby/Psych safe_load hai YAML | **PASS**, cả hai parse thành Hash. Không schema validator hoặc mô phỏng runtime. |
| Manual replay chronology | **Đã đọc:** Lan cần09:00thứBảy; nguồn khác chỉ trưa; Thu về11:30thứSáu và không trở lại cứu ca; gọi Lan trưa, hoàn máy/cọc18:00; tiền thuê đến hạn thứHai vẫn được giữ và trả; claim supplier chưa đóng. Đây là author self-check, cần reviewer khác đối chiếu actual prose. |
| Scope/agency self-read | Lan không bị ép chờ/trả thêm/mua máy ở tiệm; Thu được trả và từ chối làm chủ; Hạnh phát hiện phần chưa đạt, hoàn cọc nhưng không sửa được ca. Chưa coi đây là pass rubric. |

Phí250k trả cho cả buổi Thu, không phân bổ toàn bộ vào ca Lan để báo lãi/lỗ. Một triệu là phần thuê còn đến hạn, không giá thuê cả tháng. Không có full profitability model, vốn lịch sử hoặc kết luận feasibility. Alternative có đủ tiền cũng không đạt giờ Lan cần; refund1100k về sớm có thể giúp vốn nhưng không đảo được mốc ấy. Supplier từ chối hoặc chậm hoàn có thể làm tình thế xấu hơn; ending chưa xác nhận refund. Các khoản ăn uống cá nhân không đưa vào cash ledger tiệm; script chưa phát sinh khoản thu/chi tiệm khác.

## Cấu hình và giới hạn bàn giao

Known: một author agent được coordinator giao nhiệm vụ, cùng workspace; generated prose tiếngViệt, development tools đọc/ghi file và kiểm số/parse. Exact model snapshot, seed, temperature, internal token budget, token usage, latency từng bước và cost **unknown trong author context**; không suy equal compute với experiments hoặc human authors. Không gọi self-check là independent review, không tự chấm rubric, không suy retention hay phản hồi người nghe.

Điểm cần critic/fact reviewer xem trực tiếp: density tiền ở nửa cuối; một số reflection còn nói rõ điều hành động có thể đã đủ; tiệm/hội thoại chỉ là occupational fiction thiếu trải nghiệm fieldwork; logic kỹ thuật của kiểm/thử/trả nguyên trạng chưa được thợ xác nhận. Kết đóng việc khách và cộng sự nhưng cố ý để refund/khả năng sống được của tiệm chưa biết. Cần critique độc lập, integrity audit và targeted revision riêng; chưa có final/publication acceptance.

**Khóa author draft tại hash trên để giao critique. Không sửa draft sau khi critic bắt đầu.** Những sửa tiếp theo thuộc artifact final/revision log do owner giai đoạn ấy thực hiện, giữ nguyên draft-v1 để đối chiếu.
