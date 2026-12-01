# Dùng Narrative Lab

Hướng dẫn ngày 01/12/2026, dựa trên baseline `d74f63e`. Narrative Lab tạo kịch bản và hồ sơ hỗ trợ dưới sự điều phối của Codex và nghiệm thu của bạn. Không cần dán lại lịch sử phát triển hoặc một master prompt dài. Xem [giới hạn](known-limitations.md) và [kết luận nghiệm thu](final-system-acceptance.md).

## Bắt đầu nhanh

1. Mở workspace `/Users/trankhanh/MyFolder/narrative-lab` trong Codex. Giữ nguồn có quyền sử dụng và xác định điều bạn muốn người nghe hiểu/trải nghiệm. Chưa có nguồn riêng vẫn có thể bắt đầu nghiên cứu bằng công cụ truy cập hiện có.
2. Nêu yêu cầu và chỉ coordinator dùng [studio/README.md](../studio/README.md). Đây là entrypoint hiện hành; root README còn mô tả giai đoạn cũ.
3. Coordinator kiểm Git, đọc guidance liên quan, chọn ID/thư mục project mới và ghi topic, audience, thể loại, thời lượng, nơi/thời kỳ, assumptions/profile. Không `init` đè một project đã có.
4. Khi bàn giao, mở `projects/<project-id>/final-script.md` trước. Các file nghiên cứu/review/ledger nằm cạnh đó hoặc trong thư mục review theo project. File tên final vẫn cần kiểm trạng thái bàn giao; tên không tự chứng minh G4/G5.

Ví dụ yêu cầu đủ dùng:

> Dùng Narrative Lab tại studio/README.md để viết kịch bản tiếng Việt khoảng 30 phút về kinh tế của một tiệm sửa xe máy độc lập tại Việt Nam, ngôi hai, cho người nghe phổ thông. Ưu tiên quá trình học nghề và những lựa chọn kinh doanh có cái giá cụ thể. Hãy chọn và công khai địa phương/thời kỳ/mô hình phù hợp nguồn; tách dữ kiện với mô phỏng. Bàn giao kịch bản sạch, hồ sơ nguồn, review và revision; dừng để tôi đọc, chưa xuất bản.

Đây là ví dụ, không tự khởi tạo commission mới. Bạn có thể ngắn hơn: “Viết khoảng 30 phút về kinh tế của một tiệm sửa xe máy.” Những quyết định tác động mục tiêu/quyền/luật sẽ được làm rõ; giá trị default không được trình bày như bạn đã chọn.

## Loại yêu cầu

|Yêu cầu|Bằng chứng đã quan sát / giới hạn|
|---|---|
|Gây dựng công việc/doanh nghiệp|003 V2, 004, 005–007; vẫn có khuôn lặp và cần research riêng cho ngành mới.|
|Career không khởi nghiệp|009: kỹ sư tới người điều hành nhà máy, không sở hữu; một case, chưa khái quát mọi nghề.|
|Tiếp quản/cùng sở hữu|008: quyền điều hành và lợi ích đồng sở hữu; không mặc định đúng luật cho mọi gia đình.|
|Mở rộng cơ sở hiện hữu|010: khách chuyển điểm, tồn và phân quyền; đã có coordinator takeover, chưa autonomous.|
|Nghiên cứu và đề xuất concept|S1 tạo question/source/gap packet, S2 chọn concept; không phải dự báo lợi nhuận hoặc tư vấn đầu tư.|
|Sửa một bản đã có / drama riêng|Nêu đúng version, brief và điểm muốn sửa. Giữ lịch sử; own-brief review, không ép mọi truyện thành founder journey.|

## Chọn profile

Coordinator đề xuất theo rủi ro và phạm vi, không chỉ số phút. Đây là các profile hiện có; tên “production profile” không có nghĩa đã production-admitted.

|Profile|Khi phù hợp|Reservation delegated execution / tối đa một attempt|
|---|---|---|
|Lite|Phạm vi hẹp, ít claim mới; vẫn writer và critic độc lập|600 giây / 180 giây|
|Standard|Journey nhiều giai đoạn, researcher khi hữu ích, một revision chính|1.200 / 300 giây|
|Deep|Tiền, luật hoặc dependencies có rủi ro cần audit thêm|1.800 / 450 giây|

Reservation không phải thời gian hoàn thành kịch bản, token quota hay giá dịch vụ. Tối đa hai attempts xuyên retry/replacement; failure không hoàn ngân sách. Runtime không tự giết process: coordinator phải đặt timeout và reconcile cả execution chạy ngoài state nếu có. A0 có thể giữ toàn sáng tác, chỉ delegate phần nghiên cứu/critique/audit hữu ích.

Flagship 25–35 phút vẫn cần ít nhất **8 xuất xứ độc lập có giá trị** theo chuẩn hiện hành, kể cả Lite. Đủ số nguồn chưa đủ G1 nếu thiếu cơ chế trung tâm. Không đủ nguồn thì giữ GAP hoặc thống nhất thu hẹp brief, không bù bằng nguồn yếu. Research depth phụ thuộc câu chuyện, không số trang dossier.

Output dự kiến: brief; research/source register; design/outline; draft; editorial review; revision log; final; ledger/audit khi cần; state/evidence. Có thể gộp hồ sơ phục vụ cùng mục đích, không bắt bạn đọc toàn execution log.

## Theo dõi và tiếp tục

Bạn có thể nói: “Tiếp tục project FLAGSHIP-009 từ state hiện tại, giữ bản cũ; báo phần còn thiếu.” Coordinator phải kiểm actual files và readiness, không dựa chỉ checkpoint hoặc ký ức chat. Với project đã dừng G5, “tiếp tục” chưa chỉ rõ sửa gì hoặc chấp nhận bản nào.

Các lệnh thật, chạy từ repo root; người dùng thông thường không cần tự chạy:

```sh
python3 studio/foundation.py check projects/FLAGSHIP-009
python3 studio/foundation.py resume projects/FLAGSHIP-009
```

`check` kiểm state/hash/gates; exit 0 không nói nội dung đã hoàn tất. `resume` chỉ đọc và gợi ý bước hợp lệ, không tự gọi agent. Nếu muốn thử intake trong thư mục **mới**, coordinator có thể dùng:

```sh
python3 studio/foundation.py init /private/tmp/narrative-user-intake-demo --project DEMO --topic 'Kinh tế tiệm sửa xe máy' --duration 30 --profile standard
```

Lệnh từ chối khi destination đã có brief/state. Nó chỉ tạo intake; không nghiên cứu hoặc viết script. CLI hiện không có flags địa phương/thời kỳ; coordinator lưu brief phiên bản mới qua `register`/`apply`, không bịa flags. Không tự chỉnh `project-state.json` để đổi nhãn PASS; schema2 mutation theo [contract](../studio/contracts.md).

## Lifecycle và tình huống cần bạn tham gia

|Trạng thái|Ý nghĩa / hành động|
|---|---|
|PENDING|Chưa đủ prerequisite hoặc chờ bước tiếp. G5 PENDING sau bàn giao nội bộ là bình thường: bạn đọc và phản hồi.|
|RUNNING|Một attempt đã reserve/start; chưa có outcome được reconcile. Không khởi chạy trùng.|
|PARTIAL|Đã có phần hữu ích, còn gap. Giữ output; tiếp tục đúng phần thiếu khi điều kiện cho phép.|
|BLOCKED|Có điều kiện ngăn tiếp tục; coordinator nêu chính xác scope, dữ liệu/quyền/budget cần thiết. Không suy mọi block đều làm hỏng toàn project.|
|FAILED|Attempt thất bại; chưa được tính là deliverable. Giữ receipt, kiểm side effect; retry chỉ khi còn budget/attempts.|
|COMPLETE|Task được chấp nhận trong scope, không đồng nghĩa kịch bản hay hoặc G5 đã PASS.|
|CANCELLED|Task đã retire, giữ lịch sử và reservation đã dùng; không reset ngân sách.|

G1 = research sẵn sàng; G2 = architecture đáp ứng brief; G3 = independent critique đã có, findings được reconcile để revision; G4 = exact final và affected dependencies qua integrity trong scope; G5 = human acceptance trên đúng final. Gate HOLD do material finding phải xử lý/thu hẹp claim và kiểm lại; ghi disclaimer không đủ.

Thông thường một vòng targeted revision chính sau critique. Thêm vòng chỉ khi còn lỗi vật chất hoặc bạn có yêu cầu; không lặp chấm điểm để đạt PASS. Với source inaccessible, tiếp tục việc độc lập và nêu gap. Với reviewer unavailable, giữ G3 PENDING; self-review không thay độc lập.

## Đọc, phản hồi và nghiệm thu

Đọc theo nhu cầu: final → research/source liên quan → ledger nếu số liệu khó hiểu → editorial findings → revision log → scoped integrity → state khi cần. Chỉ ra chương/câu thay vì yêu cầu “hay hơn” chung chung. Phản hồi hữu ích: đoạn nào muốn nghe tiếp; chỗ nào giống bài giảng; lựa chọn nào thiếu động cơ; số nào không theo kịp; kết đã trả lời promise chưa.

Nếu đọc thành tiếng/nghe, ghi thời lượng thật, đoạn vấp/mất mạch và bản đã dùng. Ước tính bằng đơn vị cách trắng không phải measured listening. Một phản hồi thật cũng không đại diện mọi khán giả.

Để chấp nhận, xác nhận **project + version hoặc hash + phạm vi chấp nhận**. Ví dụ: “Tôi chấp nhận bản final của project X, SHA256 …, về nội dung để kết thúc commission; chưa cho phép xuất bản.” Coordinator đối chiếu exact file, ghi provenance của lời chấp nhận và dùng gate API; không yêu cầu bạn tự tạo JSON. Nếu sửa final sau đó, receipt cũ không phủ bản mới. Nghiệm thu hệ thống lần này không tự cấp G5 cho bất kỳ tác phẩm nào.

## Khi gặp lỗi

Giữ files/receipts hiện có và yêu cầu coordinator chạy check/resume. Không xóa state, khởi tạo đè, tăng budget hoặc đổi identity để bỏ qua lỗi. Khi không thể tái lập đầy đủ runtime cũ, tiếp tục từ artifact đã xác minh với scope được khai, không tuyên bố đã phục hồi memory model. Việc sửa implementation cần yêu cầu bảo trì riêng theo [maintenance guide](maintenance-guide.md).
