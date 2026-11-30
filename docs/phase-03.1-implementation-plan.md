# Phase 03.1 — foundation implementation

Ngày 30/11/2026. Ủy quyền: master task Phase 03.1 của người dùng, protected baseline `75394888fd172c10b2e97e7cd0137df7fd62fa4f`. Chỉ foundation; dừng trước **03.2 Editorial & Integrity Engineering** (thứ tự mới thay đề xuất lịch sử). Giữ `main`; không push.

## Quyết định và kế hoạch

1. Kiểm baseline, global configuration và runtime; khôi phục provenance bằng supplement mới.
2. Viết entrypoint, identity, intake, task/state/gate/context contracts; S1–S4 chỉ là implementation contracts.
3. Viết scenario/oracle trước utility Python standard library. JSON tránh dependency YAML; một coordinator là người ghi manifest. Không scheduler, agent runtime hay database mới.
4. Chạy deterministic checks trên file thật trong temporary project; behavioral smoke bằng invocation thật nếu runtime khả dụng. Synthetic review không là independent review thật.
5. Walkthrough partial→resume→gates→version change→G5 pending. Review engineering độc lập có giới hạn nếu khả dụng, sửa lỗi có bằng chứng, xác minh baseline/global, commit và bàn giao.

Giữ toàn bộ 430 baseline files; ngoại lệ duy nhất dự kiến là append đường dẫn entrypoint hiện hành vào `AGENTS.md`. Không migration lịch sử. Raw transcript không cần cho công việc engineering này.

## Invariants và rủi ro

**HIGH trong phạm vi local state**, vì báo sai completion hoặc mất checkpoint có thể làm workflow dùng review cũ. Không tác động production. I1: file thật/phiên bản quyết định freshness. I2: Critical/material HOLD chặn G4; G5 cần nghiệm thu đúng final của human được chỉ định. I3: task complete cần actual output và acceptance có evidence. I4: mỗi artifact một owner; retry không reset budget. I5: cập nhật thất bại giữ state cũ; stale writer không được ghi đè. I6: context theo task và whole-script input cho full critique. I7: baseline/global không bị sửa ngoài ngoại lệ entrypoint.

Giữ workflow hoàn toàn bằng văn bản rẻ hơn nhưng dễ bỏ sót stale hash và retry. Chọn helper chỉ cho phần xác định được bằng máy. Không chọn hệ thống tự dispatch/gate: schema không biết một nguồn có giá trị hay lời phê bình có đúng. `PASS` chỉ là kết quả có điều kiện trên evidence do owner xác nhận; không là chữ ký số, legal sign-off hoặc human authentication.

Manifest cập nhật theo optimistic revision + lock tệp + atomic replace. Artifact bytes không nằm chung transaction: tạo file version mới trước, sau đó cập nhật manifest. File mồ côi sau gián đoạn được giữ để reconcile, không tự xóa. Không hứa phục hồi sau mất đĩa/power loss trên mọi filesystem.

## Mốc kiểm

Scenario matrix: [tests/foundation/README](../tests/foundation/README.md). Các FND-001–024 giữ oracle từ master task, tách deterministic/behavioral/manual/deferred. Test không chạy giữ NOT RUN/BLOCKED. Bằng chứng engineering dùng global `verify-evidence.py`; receipt không chứng minh chất lượng văn chương. Đích bàn giao: [studio](../studio/README.md), không một flagship mới.

## Environment audit trước implementation

HEAD đúng baseline, working tree sạch; 430 tracked paths đã so bytes trước edits. Snapshot scoped 83 global files có sẵn, sẽ so lại cuối phase. Python 3.9.13; Codex CLI 0.167.0. Help có `exec`, `--ephemeral`, read-only sandbox, JSON output và resume. **Help không là execution proof.** Native spawn/delegation không được công bố trong tool discovery hiện hành; không dùng thread API để tạo sidebar task thay subagent.

Reuse coordinator; global research_assistant (TOML Luna/high), code_reviewer (Sol/high) và expert-orchestration khi phù hợp. Theo override tạm của người dùng, invocation generic specialist có thể yêu cầu Astra/ultra/priority; không sửa TOML, không gọi đó là settings của named role. Không có screenplay specialist trực tiếp; không dùng game narrative cho nhiệm vụ này. `skill-creator` được đọc cho thiết kế ranh giới, không tạo wrapper/SKILL.md. `test-driven-development` và engineering-quality áp dụng cho utility. Không install dependency hoặc sửa global config. Runtime capability thực đo được sẽ ghi trong test-results và final report.
