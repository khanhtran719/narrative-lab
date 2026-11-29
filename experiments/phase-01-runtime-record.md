# Runtime provenance — Phase 01 authoring and review

Mục đích: lưu những gì tool invocation xác nhận, không dùng tên role làm chứng nhận backend.

Authors main experiments được gọi bằng `collaboration.spawn_agent`, `agent_type=ai_engineer`, `fork_turns=none`, mỗi run một task. Tool schema và role TOML đều cấu hình `gpt-6.1-sol`, effort `high`; backend snapshot thực, seed, temperature, max-output setting, tokens, generation latency và cost không được runtime trả cho coordinator nên ghi **unknown**. Task wall time hoặc độ dài artifact không thay generation telemetry. Không cài API hoặc mua dịch vụ để điền số thiếu.

Author invocation có cùng nội dung vận hành, chỉ thay run ID/task label: “Bạn là tác giả kịch bản một run nghiên cứu. Đọc AGENTS.md và assignment duy nhất [run directory]/assignment.md; tuân thủ nguyên common/method/packet được assignment chỉ rõ. Chỉ sở hữu thư mục run này, không sửa/revert người khác, không spawn hoặc commit; không browse hay đọc run khác, rubric/review/calibration/mapping. Viết kịch bản thực, 2100–2250 đơn vị whitespace tiếng Việt chuẩn (không nén/dính từ), note≤650 gồm fiction ledger, một raw initial rồi tối đa1 self-revision có lý do trước review. Tự kiểm len(text.split()) thật; giữ bản initial/revision, final sạch, generation record. Không tự chấm hoặc suy khán giả. Return paths/counts/revision/unknown telemetry. Configured role ai_engineer gpt-6.1-sol/high; exact backend unknown. Assignment+common là full instruction, không có mục tiêu làm condition khác thua.” Ba invocation đầu có thêm câu “Làm việc tại workspace hiện tại” không đổi quyền/data/budget. Workspace path chỉ ở runtime context, artifact dùng path tương đối.

Hai task đầu được coordinator nhắc sau khi final đã có: final đã trong dải, hoàn tất generation record/self-check, không chỉnh thêm ngoài budget một revision, không đọc run khác. Đây là handoff completion, không cấp critique hoặc thêm revision có lợi cho một condition. Nhắc này không chứa narrative feedback hay điểm kỳ vọng; vẫn ghi để không giả context hoàn toàn đồng nhất.

Mỗi tác giả báo input thực đã đọc và self-check trong generation.md. Instruction chỉ là ranh giới hành vi; chung filesystem không là OS isolation hoặc bằng chứng tuyệt đối không leakage. Không cho một tác giả đã xem kết quả viết lại replicate khác trong cùng context.

Reviewer calibration có hai configured roles research_assistant (`gpt-6-luna/high`) và ai_engineer (`gpt-6.1-sol/high`), hai context riêng, raw scores và vòng lặp giữ nguyên. Main reviewers sẽ được ghi từ actual invocation trong review/manifest; không suy người chấm thực địa hoặc chuyên gia có credential. Hai AI reviewers vẫn có bias chung model family.

Source researcher tasks tái sử dụng research_assistant; người điều phối chịu synthesis, input audit, routing và deterministic checks. Narrative remit là trách nhiệm được giao, không là custom Narrative Researcher/Screenwriter role mới đã cài. Không tạo production agent hoặc orchestration framework. Phase 01 có artifact workflows thủ công trong chat hiện tại.

Sau khi cả10 authors đã hoàn tất, coordinator bổ sung mục ủy quyền Phase01/lifecycle vào charter, scope và skill-admission-policy để tài liệu hiện hành không còn mâu thuẫn với AGENTS. Không thay scoring criteria, packet hoặc method; các bản trước bổ sung có thể lấy từ commit6562660. Một số reviewer có thể đọc bản governance mới hơn trong khi common scoring input/rubric/script không đổi. Đây là context-version limitation được ghi rõ; không tuyên bố kiểm soát toàn bộ context/system. Các source/method/assignment hashes đã freeze vẫn được kiểm nguyên bytes.

## Review completion

Hai reviewer đã hoàn thành narrative rồi integrity cho10scripts, raw locks riêng trước reveal. Reviewer1 có lỗi helper chưa ghi Markdown integrity; hoàn tất file từ đánh giá đã có, không generation lại hoặc đổi score theo condition. Reviewer2 báo24phép tính/witness trong audit; coordinator kiểm thêm mẫu và giữ continuity gap nhỏ S-6622. Cả hai packetreviews không mở lại toàn bộ upstream sources. Sau khóaI, coordinator mới ghi score-summary/comparative findings và mapping reveal.
