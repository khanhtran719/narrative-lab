# Đời Thừa — YouTube, nhu cầu khán giả và kịch bản

Study YTCO-2026-12, intake 09/12/2026 Asia/Ho_Chi_Minh. [Yêu cầu](sources/user-commission.md) · [Tiến độ](research-manifest.md) · [Baseline](baseline/01-baseline-assessment.md).

Corpus là YT-EXP-001–003 v2 hiện hành; điểm v1 chỉ là lịch sử. Research → controlled textual experiments → rewrites → đề xuất → owner decision. Không triển khai production, xuất bản hoặc mở vòng sáng tác khác. Mọi artifact lịch sử được bảo toàn.

Nhãn: VERIFIED FACT = kiểm một phát biểu hẹp với oracle nêu rõ; OBSERVED PATTERN = mô tả mẫu; SUPPORTED HYPOTHESIS = cơ chế có hỗ trợ, chưa xác nhận nhân quả; UNVERIFIED HYPOTHESIS = cần kiểm; EXPERIMENTAL RESULT = kết quả lượt chạy thật với phạm vi. Tương ứng SOURCE/INTERPRETATION/HYPOTHESIS/VERIFIED trong repo; hư cấu luôn thêm SIMULATION. Xác nhận nguồn nói X không chứng minh X đúng ngoài phạm vi nguồn.


## Lối đọc hồ sơ

Bắt đầu từ [tóm tắt cho owner](executive-summary.md), [khuyến nghị quyết định](final-recommendation.md) và [acceptance theo phạm vi](acceptance-report.md). [Báo cáo tổng hợp](final-research-report.md) trả lời 20 câu hỏi bắt buộc. Phạm vi hoàn tất và các PARTIAL/NOT_RUN được ghi trong acceptance; chưa có human acceptance hoặc quyền triển khai.

| Phần | Hồ sơ chính |
|---|---|
| Corpus và thị trường | [Baseline](baseline/01-baseline-assessment.md), [30 ca đọc sâu](market-research/07-deep-dive-case-studies.md), [trend](trend-research/09-trend-compatibility-research.md) |
| Chẩn đoán và đối chứng | [Forensic tổng hợp](script-audits/16-cross-script-weakness-analysis.md), [thí nghiệm](experiments/25-experiment-synthesis.md), [validity rubric](scoring-framework/29-rubric-validation-report.md) |
| Ba bộ viết lại | [So sánh và khuyến nghị](rewrites/30-rewrite-comparison-report.md), [review ẩn điều kiện](rewrites/31-independent-blind-review.md) |
| Bản 001 | [A](rewrites/script-01/A-original.md) · [B](rewrites/script-01/B-targeted.md) · [C](rewrites/script-01/C-structural.md) · [Dossier](rewrites/script-01/Dossier.md) |
| Bản 002 | [A](rewrites/script-02/A-original.md) · [B](rewrites/script-02/B-targeted.md) · [C](rewrites/script-02/C-structural.md) · [Dossier](rewrites/script-02/Dossier.md) |
| Bản 003 | [A](rewrites/script-03/A-original.md) · [B](rewrites/script-03/B-targeted.md) · [C](rewrites/script-03/C-structural.md) · [Dossier](rewrites/script-03/Dossier.md) |
| Đề xuất vòng sau | [Roadmap](system-improvement/35-implementation-roadmap.md), [thử người nghe](real-world-validation/36-real-world-validation-plan.md), [sau xuất bản](real-world-validation/37-youtube-analytics-feedback-loop.md) |

[Index đầy đủ](report-index.csv) có **38 báo cáo đánh số 00–37**, không tính bản raw của báo cáo 26. [Checkpoints](phase-checkpoints.md) và [manifest](research-manifest.md) ghi phạm vi thực hiện, PARTIAL và NOT_RUN. Raw transcript bên thứ ba không được tái phân phối trong hồ sơ.

## Bàn giao hiện hành

Phần nghiên cứu khả thi và final audit đã hoàn tất. Đọc [tóm tắt](executive-summary.md), [audit độc lập](council/final-red-team/audit.md), [đối soát sáu finding](council/final-red-team-disposition.md) và [kiểm cuối](final-verification.json). CONDITIONAL GO là khuyến nghị để owner xem roadmap, không phải G5 hoặc quyền triển khai.

`local-handoff-verification.json` và `rewrites/phase10-verification.json` là receipt lịch sử trước khi đủ ba review, nên vẫn ghi0. Trạng thái hiện hành lấy từ `rewrites/phase10-review-completion.json` (3 review/297 dòng) và `final-verification.json`; không đọc receipt cũ như trạng thái hiện tại.


## Bổ sung ngày 10/12/2026 sau ủy quyền làm phần còn lại

Bản bàn giao mới: [kết quả và acceptance bổ sung](supplement-01/completion-report.md). Đã kiểm trực quan năm maps, mở rộng subscriber coverage lên 66/67, bổ sung nguồn khán giả/trend và hoàn tất thử nghiệm kết hợp với kết quả **NO_COMBINED_SIGNAL**. Bốn nhóm evidence còn PARTIAL được chỉ rõ; C1 vẫn EXPERIMENTAL. Nội dung phía trên là checkpoint lịch sử, không bị sửa hồi tố; [verification bổ sung](supplement-01/verification.json) là receipt của lượt mới. Human acceptance và quyền triển khai vẫn PENDING.


## Supplement 02 — đối sánh và đối chiếu commission (10/12/2026)

[Bàn giao Supplement 02](supplement-02/completion-report.md): chọn11 watchpages từ79 tiêu đề,2 cặp đủ bộ lọc; bổ sung3 nguồn theo vấn đề và review độc lập phạm vi. [Đối chiếu clause](supplement-02/clause-reconciliation.md) tách yêu cầu nghiên cứu khỏi outcome/owner acceptance. Không cập nhật phần trăm bằng đổi nhãn; evidence audience/demand/performance cònPARTIAL.


## Quyết định owner — chốt master research, 10/12/2026

**`RESEARCH_HANDOVER_ACCEPTABLE_WITH_LIMITATIONS` tại `bab083d`.** Owner đã chấp nhận bàn giao master research với các giới hạn đã công bố. [Quyết định chính thức](owner-decision.md) thay thế trạng thái chờ owner đối với bàn giao nghiên cứu; phê duyệt roadmap/triển khai vẫn là quyết định riêng. Đóng master research, không tự mở bổ sung tiếp theo.
