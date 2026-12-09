# Điểm tiếp tục — review bắt buộc còn thiếu

Ngày 09/12/2026, Asia/Ho_Chi_Minh. Đây là bàn giao có blocker, không đóng commission. Không có Codex đang chạy ở thời điểm ghi hồ sơ. Chỉ chạy **một Codex mỗi lần**; thu terminal/exit và khóa output rồi mới mở lượt tiếp. Không push, publish, production, đổi global config hay mở flagship.

## Đã hoàn tất và cần giữ nguyên

- Phase00–09 đã có các commit và scope/giới hạn trong manifest/checkpoints. C1 vẫn EXPERIMENTAL; combined multi-method NOT_RUN.
- Ba writer đã giao chín bản toàn văn tại `rewrites/script-01..03/`, Dossier, architecture và receipt. A trùng byte với v2. Không cần viết lại.
- Protocol và ba packet đã freeze; kiểm tại [packet verification](rewrites/packet-verification.json). Mapping chỉ coordinator đọc. Reviewer không đọc Dossier, forensic, điểm cũ, experiments, report30 hoặc manifest.
- Report30 đã có trước/sau, benchmark theo chức năng, trade-off, packaging và self-check. Report31 ghi0/3 review hoàn tất. Các kiểm coordinator không thay independent judgment.
-32–35 là đề xuất có điều kiện, chưa triển khai;36/37 và hai template đã xong kế hoạch, chưa có participant/Studio/audio.

## Blocker đã quan sát

[Failed attempts](rewrites/failed-review-attempts.json): Astra session61450 exit1 với429/gateway; retry89763 mất session, log không có terminal event/output, kiểm tiến trình trước lượt kế xác nhận không còn chạy; Sol15808 exit1 với gateway failure. Không có rating/preference toàn văn được lưu. Actual serving model UNKNOWN. Không coi việc relay thất bại là đã review hoặc đã dùng đủ quota; thông báo gateway chỉ nói quota có thể đã dùng.

## Thứ tự còn phải làm khi runtime hoạt động

1. Fresh critic cho set01, dùng [instructions01](rewrites/review-instructions/set-01.txt) và đúng `rewrites/review-packets/set-01/`. Ghi từng rubric thành phần nhỏ sau đọc toàn văn để giảm nguy cơ mất output; chỉ khóa khi đủ. Model requested có thể thay theo runtime và phải ghi thật, không đổi rubric/stimuli. Nếu lần lỗi đã để output dở, giữ riêng và không coi đã khóa.
2. Thu kết quả/exit; kiểm receipt, ranges,99 rating rows, weights/anchors/NE, CF và hash. Khóa review output trước unmask. Tiếp tục [set02](rewrites/review-instructions/set-02.txt) rồi [set03](rewrites/review-instructions/set-03.txt), cùng quy trình. Mỗi bộ một critic; không có inter-rater agreement của Phase10.
3. Tổng hợp297 rows dự kiến vào artifact mới, giữ raw. Chọn bản theo protocol, không bằng tổng điểm cao nhất. Nếu phải sửa, tạo version mới và recheck ảnh hưởng, không sửa bản frozen. Tích hợp report30/31, final reports và acceptance.
4. Fresh [red-team](rewrites/review-instructions/final-red-team.txt) audit synthesis và evidence, ghi phạm vi thực đọc. Red-team không mặc định là critic thứ hai cho cả chín script. Xử lý material findings và giữ raw.
5. Cập nhật observed usage, kiểm lại protected1435 files, link/JSON/CSV/số học/score/range, scope và các trạng thái PARTIAL/NOT_RUN. Commit phần hoàn tất riêng. Sau đó mới bàn giao cuối cho owner review roadmap; không tự G5.

Đề xuất hệ thống và kế hoạch người nghe không cần viết lại từ đầu; chỉ hòa giải insight thực của Phase10/red-team. Mốc tiếp theo không phải xin owner chấp nhận các phần còn thiếu. Không tạo automation, gửi lời mời hoặc truy cập Studio tự động.
