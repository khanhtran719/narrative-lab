# Hoàn thiện Phase 03

Baseline: `d6d6ca636342ec71f3997b2fa7202ae25d2ed7a0`. User: “triển khai tiếp đi cho xong cả phase 3 rồi review luôn 1 lúc”. Phạm vi mới thay các điểm dừng 03.1/03.2, không mở Phase 04. Thứ tự hiện hành: 03.3 Research/S1, 03.4 Writing/S2; tích hợp và pilot thuộc lần bàn giao này. Kế hoạch 03.2 và proposal 02.5 giữ nguyên làm lịch sử.

## Công việc và điểm dừng

1. Rà foundation hiện hành độc lập, source đầy đủ, một lượt tối đa 480 giây; chỉ recheck khi có lỗi cụ thể. Không xây orchestrator mới.
2. Đóng gói S1/S2 experimental từ standards hiện có. Hai forward tests độc lập với oracle coordinator giữ riêng, tối đa 360 giây/lượt; chỉ một phục hồi có mục tiêu nếu execution lỗi.
3. Pilot mới `projects/PILOT-003-01/`, chủ đề chọn sau kiểm nguồn. Research tối đa 24 lượt truy xuất hữu ích, cộng tối đa 8 lượt khắc phục gap cụ thể; đủ cơ chế trung tâm thì dừng. ≥8 source origins cho brief khoảng 30 phút. Không lấy snippets thành toàn văn.
4. Một writer sở hữu design/draft/revision; research → G1 → design → G2 → full draft → independent S3/G3 → S4 → một targeted revision → G4. Foundation giữ state/receipts thật; G5 PENDING chờ user đọc.
5. Kiểm regression hiện có, protection/link checks, hành vi S1/S2 và live state. Bàn giao script và tổng review Phase 03; không production admission, global install, publish/push hoặc dự án kế tiếp.

## Invariants và bằng chứng

Không đổi baseline artifacts, trừ append/navigation ở AGENTS và studio entrypoints. Không gọi independent nếu author tự đổi vai; không gọi actual nghe nếu chỉ đọc văn bản. Nguồn/giả định/số học tách riêng. Cơ chế tiền kiểm độ phân giải cần cho plot. Source origin count không chứng minh chất lượng. Test fixture không là dữ liệu thị trường. Prompt/hash/config ghi theo execution thật; requested model khác serving identity.

Risk MEDIUM cho procedural S1/S2: false coverage, sai quyền biết, ép plot; forward fixtures kiểm phản chứng và refusal. Risk HIGH nếu sửa foundation/integrity: lập scenario/oracle riêng trước fix, RED/GREEN và shared evidence validator. Không tạo tests kiểm câu chữ skill. Không thay runtime nếu không có lỗi được chứng minh.

## Giới hạn kết thúc

Hoàn thành thực thi và đủ G4 khác với nghiệm thu human G5. Toàn Phase 03 được review kỹ thuật/biên tập trong phạm vi thực thi; mức production hoặc hiệu quả khán giả chưa được xác nhận từ một pilot. Raw independent outputs giữ nguyên, adjudication riêng.
