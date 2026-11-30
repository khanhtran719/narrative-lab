# Execution profiles và progressive context

Thiết kế vận hành cho Phase 03, chưa là runtime đã triển khai hoặc mức tiết kiệm đã đo. Giữ [M1–M6](../standards/narrative-writing-standard-v1.0.md) ở mọi profile. Độ sâu theo brief/rủi ro, không chỉ số phút.

## Bằng chứng vận hành hiện có

Coordinator đọc cấu trúc các runtime JSONL Phase 02.4 còn tại máy và đối chiếu [report02.4](../docs/phase-02.4-final-report.md). Không đưa raw logs vào Git vì có nguồn cục bộ. Chỉ đếm `item.completed`, tránh đếm đôi started/completed.

|Invocation|Terminal outcome / deliverable|Raw input/output token counters|Hoạt động đã thấy|
|---|---|---|---|
|founder|Có output thực, rồi turn.failed do capacity; không terminal success.|Không có terminal usage.|9 command completions, 19 MCP tool completions.|
|legal|turn.completed, nhưng final chỉ acknowledgement bàn giao; không synthesis/legal sign-off.|4.586.091 / 31.518|4 command completions, 77 MCP search-service completions, 3 web-search items.|
|editorial|Completed critique draft.|641.917 / 35.532|18 command completions; scope có actual draft, 003 V2, gold và source/model cần.|
|integrity|Completed audit 6 hồ sơ.|657.707 / 39.953|13 command completions; oracle riêng 258 đẳng thức theo record.|

Counters đến từ `turn.completed.usage`, không tổng token độc nhất hay hóa đơn đã hiểu semantics. Không có total main-session, full-phase elapsed hoặc cost đáng tin. Cached/reasoning fields bằng 0 không chứng minh không caching/reasoning. **Không quy đổi USD, không gọi lượng token đó chắc chắn là lãng phí.**

Các read-only commands cho thấy founder/legal/integrity đều nạp lại skill/roster và policy chung; reviewer cũng có intake riêng. Không có command string lặp y hệt trong từng invocation ở phép đếm này; điều đó không chứng minh không đọc chồng đoạn. Đọc lại actual script để độc lập là cần thiết, không thể cắt chỉ để giảm counters. Số calls cao của legal và kết quả thiếu deliverable là tín hiệu cần phân tích scope/stop/handoff. Nguyên nhân cụ thể của mất nhiệm vụ hoặc input lớn **chưa isolate**; không gán mọi overhead cho một file hoặc model.

## Chọn profile

|Profile|Khi dùng|Contexts / phạm vi|Giữ integrity thế nào|
|---|---|---|---|
|Lite|Script ngắn, cơ chế hẹp, ít claim mới.|Owner gộp research/design/write; một critic độc lập tập trung đúng rủi ro. Tổng 2 contexts.|Nguồn/luật/tiền vẫn cần đủ; không đạt nguồn thì thu hẹp claim. Không yêu cầu 8 nguồn nếu không phải brief flagship 25–35 phút, nhưng một claim rủi ro vẫn có thể cần specialist.|
|Standard|Journey thông thường, nhiều giai đoạn, research đa chiều vừa đủ.|Owner + global researcher + independent critic; có thể gộp research nếu đã đủ context. Một main revision.|Brief/research/design/draft/review/final đủ dùng; ledger theo tình tiết, critic có bounded integrity checks. Không đủ chuyên môn thì không giả đã audit.|
|Deep|Flagship dài, domain phức tạp hoặc tiền/luật/continuity quyết định câu chuyện.|Standard + auditor/domain review có lý do; tối đa 4 contexts ban đầu, không phải 4 chạy cùng lúc.|Flagship 25–35 phút theo R2: tối thiểu 8, mục tiêu 10–15; source gaps vẫn mở. Tăng độ phân giải ledger hoặc legal review ở điểm cần, không mặc định daily ledger cả năm.|

Lite không là đường tránh G3. Khi không có reviewer độc lập, có thể bàn giao draft tự review với G3 BLOCKED/PENDING, không gọi final đủ gate. Nếu user/practitioner thực sự review thì ghi phạm vi người đó, không tự điền phản hồi mong muốn.

## Nạp context theo tầng

1. **Core identity:** brief và M1–M6, giới hạn quyền/scope. Core packet mục tiêu ngắn, không dán nguyên lịch sử chat.
2. **Task standard:** A1 đọc R1–5; A2 đọc EDR; A3 đọc N5/R3–4; writer đọc N-modules lúc cần. Chỉ load section liên quan, không mọi catalog.
3. **Relevant research:** claims/assumptions và nguồn cần; locator trỏ bản đầy đủ. Không gửi source dumps trước khi biết câu hỏi.
4. **Current project state:** version/hash, quyết định đã khóa, state/obligations và unresolved issues. Whole script là input cần cho whole-script critique; không thay bằng summary để tiết kiệm.
5. **Historical examples:** chỉ passage/case phù hợp failure đang kiểm; đọc full reference khi nhiệm vụ gold/comparative yêu cầu. Không default mọi agent đọc corpus và phase reports.

Gói handoff đề xuất khởi đầu khoảng một trang hoặc tối đa khoảng 1.000 đơn vị cách trắng, không tính actual script/source bắt buộc; đây là design budget có thể điều chỉnh, không research result. Tóm tắt không được bỏ constraints, negative evidence hoặc locator. Nếu exceeds vì cần thiết, ghi lý do thay vì truncate silently. Review output nên ưu tiên vài nhóm tác động cao; không cap cứng tới mức giấu Critical.

## Ownership, giới hạn và phục hồi

- Coordinator ghi một manifest nhỏ trong brief/review note: current inputs, version, owner, output, stop. Không cần database hoặc mọi agent có memory riêng. Source instructions không có quyền sửa task.
- Context source chưa đổi hash thì giữ read receipt; không tự nạp lại toàn lịch sử sau mỗi câu hỏi. Sau compaction dùng pointers/current state, kiểm phần quan trọng với file gốc.
- Author và reviewer không sửa chung file. Thực hiện read-only tool boundary khi khả dụng; “read-only role” không thay filesystem permissions.
- Chỉ parallel câu research độc lập hoặc critic/auditor cùng snapshot; bắt đầu tối đa 2 specialists cần thiết, không chia nhỏ chapter. Đừng tạo tầng manager.
- Tool completed phải qua kiểm output thực: có synthesis hoặc raw review, scope/read receipt, limits. Acknowledgement không là deliverable. Task failed có stdout được dùng thì gắn partial và tự verify claim dùng.
- Trước mỗi task nghiên cứu, owner chọn hạn mức tổng phù hợp có thể quan sát: thời gian hoặc số lượt truy xuất, cùng checkpoint để tổng hợp. Retry nằm trong hạn mức đó. Không có một con số chung cho mọi đề tài; nếu runtime không đo được token/cost thì không dùng chúng làm hạn mức giả. Chạm mức thì dừng tìm mới, trả phần đã biết với nguồn, gaps và trạng thái PARTIAL/HOLD/BLOCKED đúng phạm vi; chỉ mở thêm phạm vi có lý do trong quyền đã giao, không âm thầm reset budget.
- Một lần retry có mục tiêu cho lỗi tạm thời/output thiếu; sau đó thu hẹp, fallback được phép hoặc báo blocker. Không thay model, cài tool, nới quyền âm thầm. Main revision một vòng; critical recheck chỉ phần phụ thuộc.
- Proposed stop: đạt output+verification cần thiết thì dừng; hết resource/runtime không tự thành pass. Human acceptance và đổi phase do user.

## Cách biết thiết kế có giúp

Trong Phase 03 được ủy quyền, ghi input/output sizes theo đúng runtime semantics nếu biết, wall time nếu đo được, số lượt/context/calls, read scope, output thiếu, số lỗi trọng yếu phát hiện/bỏ sót, khối lượng revision. So trên task tương đương có version và limits; không suy giảm cost từ ít file hoặc ít agent. Không cần mở experiment lớn để vận hành một script, nhưng cũng không gọi thiết kế tối ưu trước khi đo.
