# Review A2/S3: execution và phạm vi

Hai tasks `PL21-REVIEW-A/B` trên project mới `PL21-REVIEW`, live/parallel-lives/deep. Actor `pl21-cli-review-A/B` dùng cùng existing S3, mỗi lượt có context riêng, không custom role hoặc skill mới. Tác giả là `pl21-author`; `author` trong Foundation là identity mặc định của init, cùng coordinator, không reviewer. Không giả human independence.

[dispatch-start](live/dispatch-start.json) lưu successful registration/start và state snapshot trước process. Hai tasks mỗi360s, tổng reservation720/1800, attempt1; elapsed không được hoàn về budget. Supervisor bên ngoài Foundation kiểm monotonic deadline, kết thúc process group khi vượt360s, giữ output partial. Không runtime modification, retry hoặc đổi genre.

Native collaboration không có trong tool inventory lượt này. Dùng CLI hiện có, fresh `exec --ephemeral --skip-git-repo-check --sandbox read-only --json` trong temporary working directories; prompt qua stdin, last-message file riêng. Không model override hoặc config edit. Cấu hình đọc được là `gpt-6-astra`/`ultra`; model thực chỉ ghi nếu event runtime trả. Sandbox requested không là bằng chứng read ACL/denial. Không dùng nhãn role để giả hệ điều hành cô lập dữ liệu.

Mỗi prompt chứa brief trung tính, facts đúng nhóm, S3/EDR exact snapshots, manifest trung tính và **toàn bốn samples**. A: R63/R14 vàR28/R51; B: R82/R37 vàR46/R95. Không author conclusions, mapping, protocol, research hoặc expected winners. Có thể đoán condition từ prose; không gọi double-blind. Không tool call cần thiết trong reviewer nếu inline đủ; hash supplied không tính thành independent hash verification.

Packet A:36.399bytes/5.542 whitespace units cả instructions. Packet B:37.256bytes/5.696 units. Đây không token counts. Nguyên văn nhận/ra được giữ ở packet/raw review; full event logs và stderr để temporary, chỉ hashes/selected telemetry trong receipts, không commit logs có thể nhạy cảm. [Provenance](live/packet-provenance.json) ghi cách resolve links trong canonical snapshots.

Sau output: coordinator đọc toàn report, đối chiếu range/coverage/locators, giữ disagreements và evidence thiếu; chỉ COMPLETE task khi đáp ứng phạm vi review, không all-text-PASS. Foundation G1–G5 vẫn PENDING vì dossier này không whole-script project. Không dựng G3 giả để import findings: giữ canonical phase-local review records và disposition. Một derivative hậu kiểm bởi tác giả được ghi self-review, không âm thầm mượn review cũ cho hash mới.
