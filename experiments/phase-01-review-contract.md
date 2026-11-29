# Phase 01 — giao thức dữ liệu cho reviewer, trước reveal

Mục đích: bảo toàn việc che condition ở hai vòng, không là orchestration framework. Reviewers dùng context mới khác authors; coordinator biết mapping, không double-blind. Random IDs được sinh bằng OS entropy và hoán vị trước generation; bản sao review giữ nguyên bytes final, không đổi nội dung để che phong cách. Mọi lần lộ condition hoặc đọc file ngoài phạm vi phải ghi exposure, không giả blind thành công tuyệt đối.

## Vòng N — narrative

Reviewer chỉ đọc rubric narrative đã freeze, brief trung lập, các script ở thư mục `blind/` được giao và manifest trung lập có ID/hash/paragraph units. Không đọc runs/, assignment mapping, method prompt, notes, source research dossiers, scoring của reviewer khác hoặc comparative findings. ID không biểu thị chất lượng. Chấm10anchors/points/rationale locators, strengths/weaknesses và E/M/S cho mỗi đoạn (heading nếu tách đoạn riêng phải đánh dấu và tính units). E=chủ yếu giải thích không có action/discovery/decision đang đổi state cụ thể, S=story-dominant, M=mixed/uncertain. Một câu thoại giảng giải vẫn có thể là E. Tỷ trọng E cao chỉ đánh theo brief, không phạt tự động mọi giáo dục.

Lưu JSON và Markdown gốc trước nhận packet hoặc condition-guess. JSON tối thiểu: `{reviewer, scripts:[{script_id, narrative_anchors:[10 values], narrative_total, paragraph_codes:["S","M",...], evidence:[{dimension, locator, rationale}], critical_concerns:[]}], limitations}`. `NE` là null, không tự cho tổng100. Nội dung hư cấu không được gọi sai factual chỉ vì chưa packet; integrity ở vòng này là chưa đánh giá.

## Vòng I — integrity

Sau khi raw vòng N đã tồn tại và hash được khóa, coordinator cấp packet trung lập tương ứng mỗi script, rubric cũ và cùng bảng độ dài/paragraph. Không development notes hoặc mapping. Reviewer chấm8anchors/points riêng, CF01–08 và claim/chronology/money/capacity audit có locator. Check từng claim thế giới thật với đúng packet tác giả được cấp, không phạt thiếu một nguồn chưa được biết. Tình huống fiction phải hợp logic nhưng không phải nguồn giả. Tên packet/chiều dài có thể khiến suy treatment; ghi exposure không sửa score N.

JSON tối thiểu: `{reviewer, scripts:[{script_id, integrity_anchors:[8 values], integrity_total, cf_status:"PASS|HOLD|FAIL", critical_findings:[{cf_id,locator,claim,evidence,status}], unsupported_material_count, contradictions_count}], limitations}`. Không bịa lỗi cho đủ; nếu không có ghi không thấy trong scope. Mean score không xóa CF/HOLD. Ghi simulated facts khác observed market data.

## Khóa và reveal

Giữ mọi raw review. Khóa cả hai vòng của cả hai reviewer rồi mới reveal mapping ở comparative findings; không sửa script đối chứng theo điểm. Nếu reviewer tự đoán thì ghi sau khóa narrative và tách khỏi điểm, không tiết lộ đáp án giữa hai vòng. Coordinator tính lại sums, coding denominators, hash và arithmetic riêng; đây là integrity audit của coordinator, không thay independent review.
