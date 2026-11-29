# Scope and boundaries

Dùng để từ chối scope creep và phân loại đầu ra trước khi làm.

## Trong phạm vi

Research chuyên ngành; story development; world building; character development; narrative simulation; story architecture; scriptwriting; editorial review; fact checking; script benchmarking. Mỗi hoạt động phải phục vụ câu hỏi nghiên cứu hoặc script cụ thể. Phase 00 chỉ có CASE-001, baseline giặt sấy và kế hoạch mở rộng.

## Ngoài phạm vi

Storyboard, image/video generation, camera direction, animation, sound design, film production. Không frontend/backend không cần thiết; Phase 00 không có nhu cầu cho cả hai. Không database/vector search/orchestrator/API service, scrape hàng loạt, fine-tune hoặc publish kịch bản nguồn. Không tự triển khai Phase 01.

## Ranh giới nội dung

`SOURCE`: nguồn phát biểu. `INTERPRETATION`: diễn giải văn bản. `HYPOTHESIS`: cơ chế hoặc hiệu quả chưa kiểm chứng. `VERIFIED`: kết luận với phép kiểm và phạm vi nêu rõ. `SIMULATION`: thế giới/nhân vật/số liệu đặt ra. Không suy hiệu quả giữ chân người xem, ý định tác giả hoặc phản ứng thực tế từ transcript. Không suy hình ảnh/dựng phim từ cue trong file.

Mô phỏng kinh tế không phải nghiên cứu thị trường hay tư vấn đầu tư. Cùng một con số có thể nhất quán trong thế giới hư cấu nhưng chưa đúng thực tế. Dữ liệu lịch sử cần thời điểm/sự kiện/địa danh; đời sống và tâm lý cần tránh quy luật quyết định luận từ một nhân vật.

## Quyền và truy cập

File được người dùng cung cấp là đầu vào được phép đọc cho yêu cầu này; không suy ra quyền tái phân phối toàn văn, train model hoặc công bố. Không mở rộng sang tài liệu/tài khoản ngoài task. Nguồn công khai không mặc định public domain. Chi tiết [source policy](source-verification-policy.md) và [ethics](research-ethics.md).

## Extension được ủy quyền — Phase 01

Master task mới cho phép Phase 01: corpus refinement, reverse engineering bốn cấp, cross-case patterns, dual evaluation/calibration, EXP-002/003, narration review, playbook thử nghiệm và FLAGSHIP-001. Xem [execution plan](phase-01-execution-plan.md). Quy định “không tự triển khai Phase 01” ở phần Phase 00 chỉ chặn hành động khi chưa được giao; hiện đã có yêu cầu rõ. Vẫn cấm production agents/skills, runtime orchestration, frontend/backend và mọi khâu hình ảnh/âm thanh/sản xuất phim. Dừng sau Phase 01.
