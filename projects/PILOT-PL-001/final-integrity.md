# S4 trên bản cuối Người nhận ca khó

**PASS trong phạm vi kiểm dưới đây**, do tác giả/coordinator tự hậu kiểm; không phải independent final review, practitioner sign-off hay human acceptance. Bản cuối và mọi input được khóa trong [G4 assessment](g4-assessment.json) cùng Foundation state. [Review độc lập](review/raw-review.md) chỉ bao phủ draft v1; [revision log](revision-log.md) nêu phần thay đổi.

## Recheck các thay đổi

F02 / C03: Tú nhận chức **sau khi Hưng từ chối**; không một giai đoạn làm quản lý ngầm ở nhánhB. Đối chiếu C01 và các vai Tú/Hưng ở C05/C07/C09/C11: PASS-text.

F01 / C06: khác biệt hai bản ghi chưa đủ làm bằng chứng lỗi khi thiếu điều kiện đối chiếu. Thuận đề nghị lưu thêm điều kiện; Hưng hỏi/học, không biết sẵn cách của Thuận. C05 đã có việc phân biệt điều kiện máy; C06 không xóa năng lực ban đầu mà đặt sự thiếu chú ý/lỗ hổng cụ thể. PASS-text và scoped occupational mechanism; không xác nhận một loại lỗi cụ thể.

F01 / C07: hiện tượng trong **ca hư cấu đã xử lý** khác giữa hai hoàn cảnh, khiến Hưng đổi lịch kiểm. Nó chưa là nguyên nhân hay tên bộ phận. Lượt demo là **xe khác** còn triệu chứng chập chờn, không chiếc xe đã sửa xong bị cố làm hỏng để biểu diễn. Cặp thoại sửa theo mới; câu hỏi người nghe, trang Quân muốn giữ, liên hệ C09 và phần thử không thành còn nhất quán. PASS-text. Không có thao tác can thiệp/đấu nối/test gây nguy hiểm.

Source boundary cho hai bổ sung: S03 “Poor interior temperature control” đoạn về đọc trong môi trường hoạt động/không lấy reading làm sẵn đúng (L32), khó tái hiện (L42–46), xem xét lại phép đo (L55–57); S06 phần cần kiểm thêm thay vì kết luận từ mã. Các chi tiết nóng/nguội của chiếc xe là **A07 SIMULATION**, không chép ca Pico và không dùng header2015 mâu thuẫn để gán một case2020 cho nhân vật2018. Oracle nghề chỉ hỗ trợ sự thận trọng với dữ liệu/điều kiện, không xác minh triệu chứng đó của một xe thực. Không chỉ ra nguyên nhân cơ khí hoặc quy luật “nóng thì hỏng bộ phậnX”, nên không có claim mới phụ thuộc một thông số chưa được nghiên cứu.

Gợi ý C09: bỏ một câu giải lại, nhưng hồ sơ/đầu mối/phí/giờ/quyền chủ và lời từ chối vẫn còn nguyên. PASS-causality.

## Audit toàn phạm vi current final

|Nhóm|Oracle và locator|Kết quả|
|---|---|---|
|Claims CL01–CL11|[Ledger draft](claim-and-chronology.md), [research S01–S08](research.md), finalC01–C11; các delta trên|PASS-in-scope: nguyên tắc có nguồn hoặc tình huống simulation; không biến nguồn quốc tế thành lương/luật lịch sử Việt Nam.|
|Ontology/quyền biết|Replay A:C01→02→04→06→08→10; B:C01→03→05→07→09→11|PASS-text: không chuyển ký ức; narrator neo tuyến bằng lời; finalF02 làm rõ thứ tự chức vụ.|
|Chronology/năng lực|Mốc10/2016→12/2019; Quân vào2017; Tú điA2018, vẫn quản lýB; Thuận/Lộc chỉA|PASS-text trong độ chính xác được kể. “Gần ba năm” ởC11 là làm tròn khoảng hơn2năm từ2017, không tuyên3năm tròn. Không đo chính xác thời gian học nghề.|
|Agency/causality|C02 lời hẹn; C04 giao quyền; C06 không giữ được Tú; C08 tuyển/học trước tăng lịch; C07→09 network; C09→11 thỏa thuận|PASS-text: kết quả có điều kiện; có refusal; không thu nhận ca ngoài chỉ nhờ nổi tiếng hoặc lấy tài nguyên không xin chủ.|
|Tiền/số|C01 phụ cấp; C03 công không thu; C08 chi người/đồ riêng; C09 phí kiểm; [duration](final-duration.json)|PASS về phân biệt khái niệm; phép tính dòng tiền N/A vì không số tiền/tổng lợi nhuận trong truyện. Không xác nhận affordability/thuế/lương.|
|Duration|Đếm độc lập body markers/heading exclusion + phép chia195,180,210|VERIFIED-arithmetic với actual bytes; chỉ estimated reading, measured listening NOT RUN.|
|Nguồn/quyền|Source register, retrieval failures, danh sách file commit|PASS-scope: tám origins có nội dung thực; không tính failed leads; không commit raw external fulltext, thông tin phỏng vấn hoặc phản hồi giả.|
|Scope/version|Foundation snapshots, baseline manifest, draft/raw-review hashes, revision-diff.json|Kiểm cơ học được lưu riêng; không sửa runtime/active skills/global/historical scripts.|
|Đọc/nghe thực tế|Không có participant/recording|NOT RUN; chưa audience validation, retention hoặc G5.|
|Thẩm định nghề/pháp lý ngoài đời|Không practitioner, không legal claims cụ thể|NOT RUN / outside scope; không gọi complete compliance hoặc trường hợp điển hình mọi gara.|

## Critical-failure triage theo rubric cũ

Áp [Script Quality & Integrity](../../benchmarks/script-quality-rubric.md) CF01–CF08; không tạo tổng điểm, không nhập điểm narrative vào integrity.

- CF01 nguồn bịa: không phát hiện trong nguồn/locator/failed-log đã rà; raw review có actual execution riêng. Hash chỉ kiểm file, không chứng minh nguồn đúng.
- CF02 số tiền mâu thuẫn: N/A số học tài chính; không có amounts hoặc profit model. Duration được tính riêng, không là số tiền.
- CF03 chronology: PASS trong replay đã nêu; không dùng ngày công bố nguồn như ký ức nhân vật.
- CF04 claim thực tế unsupported: không material HOLD trong scope còn giữ; danh hiệu/giấy phép/lương/market success không được khẳng định.
- CF05 plot hole: không thấy vi phạm điều kiện chính; giới hạn thời gian/người/quyền chủ còn giữ.
- CF06 quyết định không động cơ: C01 muốn công nhận; các subsequent choices nối với hệ quả đã có; không forced winner.
- CF07 hệ quả không nguyên nhân: C08→10 có chủ/người/thời gian; C07→09→11 có quan hệ, các ca trung gian và thỏa thuận; không cứu bằng khách/vốn đột ngột.
- CF08 lẫn fact/fiction: framing rõ; hồ sơ tách SOURCE/INTERPRETATION/HYPOTHESIS/SIMULATION/VERIFIED-with-oracle; truyện không nói dựa trên người thật.

Không finding Critical/material HOLD mở. Hai Minor có disposition resolved-by-author-recheck, không giả reviewer đã kiểm final. Chưa chấm thang narrative100 hoặc integrity100; hai thang giữ riêng và NE nếu cần phiên đánh giá có chấm sau này.

## Điều pilot này cho biết và chưa cho biết

Một fresh reviewer đã đọc whole draft và chỉ ra các điểm/giới hạn cụ thể. Điều đó là evidence cho một lần thực thi long-form, không chứng minh phương pháp gây cải thiện hay mọi người nghe phân biệt được tuyến. Khẩu khí hai Hưng còn gần; đời riêng Linh chưa có arc đầy đủ; nhịp nhiều cảnh cùng mẫu câu hỏi→đổi cách làm. Các quan sát này được giữ ở handover, không đổi thành lỗi đã được sửa hết.

PL-F35 trong lịch sử giữ OPEN; không hồi tố micro evidence thành verified pacing30phút. G4 nội bộ không đóng G5 hoặc chấp nhận các script/phase trước.
