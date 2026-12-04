# Hai Ngã Rẽ — kế hoạch Phase 01

## Điểm dừng hiện hành — hoàn thiện A/C/R

Đợt tiếp tục được ủy quyền tại bfac1af đã hoàn thành; xem [handover](completion/handover.md), [resources](completion/resources.md) và [state](research-state.json).18 workstreams COMPLETE ở phạm vi R&D; human acceptance PENDING. Không mở Phase02. Kế hoạch và checkpoints phía dưới giữ lịch sử, không reset budgets.


## Checkpoint sau thực thi review

[Review receipt](review-execution/live/execution-receipt.json) ghi một attempt thật 412,205 giây, reservation 450/1.800 giây giữ nguyên; không retry. [State hiện hành](research-state.json): 15 COMPLETE, 3 PARTIAL, 0 BLOCKED. Kế hoạch và counter cũ dưới đây là lịch sử; tổng token/retrieval/chi phí cũ không phục dựng từ lượt mới. Minimal runtime fix có receipt riêng; không tự mở Phase 02.

## Nội dung trước cập nhật — bảo toàn để đối chiếu

Ngày 04/12/2026, Asia/Saigon. Baseline thực đọc: `d913019202fe7ad9ac887febc03453e55d531f2d`, branch ban đầu `main`, clean. Branch thực hiện `codex/parallel-lives-phase-01`. Đây là Creative R&D được yêu cầu riêng, không phải Phase 05 engineering hoặc một flagship mới.

## Câu hỏi và quyết định ban đầu

Một tác phẩm hai tuyến phải tạo thêm ý nghĩa từ sự đối chiếu và đồng thời giữ được agency của từng tuyến. Không kiểm định “lựa chọn nào tốt nhất”. Research trước writing; một coordinator sở hữu toàn bộ mẫu, không chia người viết theo tuyến.

1. A–D: khảo sát purposive market VN/EN, phân loại tác phẩm theo cơ chế thật, tìm nghiên cứu về quyết định và tích lũy. Mục tiêu 25–40 market items/12–20 works, nhưng không lấp quota bằng nguồn bề mặt. Access level, thiếu metadata và nguồn phụ thuộc phải hiện rõ.
2. E–J: xây đề xuất family, pacing, character, causal/world, economics, fairness/ending. Không tạo canonical standard hay active skill.
3. K–L: 24 concept; shortlist; viết đầy đủ EXP-PL-001–006. 007/008/009 hợp nhất khi kiểm được cùng thiết kế; 010 là sensitivity nhỏ, không xây engine.
4. M–O: freeze actual samples/hash; review độc lập nếu runtime có interface được hỗ trợ, nếu không ghi blocker. Self-review không giả reviewer. Tổng hợp evidence map theo mức nghiên cứu, diễn giải, giả thuyết, thử nghiệm đơn tác giả.
5. P–R: đối chiếu actual routing/contracts; ba briefs khác engine, trạng thái workstream và handover. Chỉ commit file mới trong allowlist, không push.

## Kiểm soát nguồn và tài nguyên

Chỉ lưu metadata, paraphrase ngắn và locator; không lưu transcript/film/script bên ngoài. `SOURCE` không có nghĩa nội dung nguồn đúng. `VERIFIED` phải kèm oracle. Tất cả nhân vật/số tiền trong mẫu là `SIMULATION`.

Dùng nguồn gốc chính thức/academic ưu tiên; abstract, synopsis, excerpt, interview tách khỏi xem/đọc toàn tác phẩm. Search snippets chỉ là leads hoặc evidence metadata giới hạn, không chứng cứ pacing/ending toàn phim. Không có access thì thu hẹp conclusion.

Bound retrieval: tối đa 20 nhóm truy vấn mới mỗi nhóm ≤4 queries sau intake, thêm open có mục tiêu; tối đa một lần fallback cho lỗi service. Không chạy lại nguồn thất bại vô hạn. Dừng khi các cơ chế trọng yếu có coverage hoặc gap cụ thể. Các tool retrieval trước interruption đã có nhưng chưa đủ counter telemetry, không giả đếm đầy đủ. Không dự báo tiền/token.

Review budget dự kiến: một reviewer, một lượt bounded ≤450s; chỉ launch nếu interface và registration/start đủ. Hiện inventory tools không expose `spawn_agent`/collaboration, không tạo chat mới thay thế. Nếu blocked trước dispatch, usage delegated không phát sinh; không bịa execution ID/reservation. Trạng thái research này là checkpoint được master task yêu cầu, không thay thế foundation/gates.

## Kiểm tra trước bàn giao

Đọc đối chiếu source locators; kiểm phép tính mô phỏng; kiểm controlled facts và các confounds; hash frozen samples; relative links/JSON; so byte tất cả tracked baseline + global fingerprints; `git diff --check`; không chạy runtime acceptance vì không đổi runtime. Chỉ cơ học có oracle mới PASS, phán đoán văn bản là self-review. G5/human acceptance không tự đóng.

## Internal intake đã đọc

Global/repo AGENTS; studio README/core/intake/skill contracts; standards Writing N1–N6, Research R1–R5, Editorial EDR1–4; S1–S4; charter/scope/methodology; Final System Acceptance và Known Limitations; Skill Admission Policy; portfolio04.1 comparative audit và independent blocker, diversity audit. Đọc đoạn actual 004/007/009/010/012/014/015/017, read-scope chi tiết tại internal-reference-notes.md. Đây không phải full portfolio reread.

## Continuation được ủy quyền

Lệnh “Triển khai luôn các phần còn lại đi” cho phép tiếp tục Phase01 từ640cddb. Đã bổ sung actual text readings/comment coding/psychology và thực hiện preflight review, không chờ người dùng cho phép lại routine research. Dừng broad retrieval sau khi đã có nguồn trọng yếu và gaps cụ thể; telemetry tổng không đủ nên không tuyên mức20nhóm được xác nhận PASS, cũng không reset bộ đếm.

Các file supplement ghi evidence và trạng thái từng phần; không mở Phase02/full pilot. EXP007–009 là candidate/merged theo master §17, không biến thành bắt buộc10 independent experiments. Independent review có blocker thực của registration; không bypass. R giữ PARTIAL vì thiếu telemetry lịch sử và original config snapshot, không thể khôi phục bằng số suy đoán.
