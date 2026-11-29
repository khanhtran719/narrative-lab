# Phase 01 — portability và historical path exposure

Mục đích: xử lý F09 mà không làm sai provenance hoặc rewrite lịch sử. Audit baseline a0edf29 bằng `git grep -l /Users/ a0edf29 -- '*.md' '*.yaml'`. Các giá trị cũ bao gồm tên người dùng hệ thống, home directory và đường dẫn workspace tuyệt đối. Không nhắc lại nguyên chuỗi riêng tư trong artifact mới.

| Artifact lịch sử | Disposition |
|---|---|
| `experiments/EXP-001/prompts.md` | Giữ nguyên bytes vì là frozen prompt/provenance/config record; có thể dùng relative path khi chạy lại ở RUN mới |
| `experiments/EXP-001/review-prompt.md` | Giữ nguyên bytes vì là frozen prompt/provenance/config record; có thể dùng relative path khi chạy lại ở RUN mới |
| `experiments/EXP-001/run-manifest.yaml` | Giữ nguyên bytes vì là frozen prompt/provenance/config record; có thể dùng relative path khi chạy lại ở RUN mới |

Artifact Phase 01 dùng đường dẫn repository-relative trong file. Runtime tool invocation có thể cần working directory tuyệt đối nhưng record tái thực hiện dùng tham số workspace; không sửa frozen record để che sự khác nhau đó. `git history` cũ vẫn chứa các đường dẫn; không xóa/rebase/filter history khi chưa có yêu cầu riêng. Kiểm tra cuối quét artifact mới theo baseline diff, không coi việc giữ lịch sử là lỗi chưa sửa của run mới.
