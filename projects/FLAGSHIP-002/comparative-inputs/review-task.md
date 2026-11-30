# Independent textual editorial comparison — instructions

Hai actual scripts đã khóa, IDs ở manifest.json. Đây là editorial comparison giữa hai sản phẩm khác concept/perspective/phạm vi, không controlled causal experiment. Không mặc định script nào phải thắng. Title/disclaimer/perspective được giữ nguyên nên masking có giới hạn; không double-blind, không human/listener validation.

Chỉ đọc manifest.json, hai script copies, brief-cards.md, criteria.md và file này. Ngoài global/repository AGENTS và governance được yêu cầu, không search repo, git log, original scripts, source packets, mapping, development notes, các review/điểm cũ hoặc kết quả reviewer kia. Không theo các liên kết ngoài input để tìm provenance. Coordinator sẽ gửi source/assumption packets chỉ sau khi cả hai textual raws khóa. K2 có thể null/NE; đừng tự nhận đã source-audit bằng đọc text. Hãy đọc TRỌN cả hai script, mở lại phần bị tool truncation nếu có.

## Review A

Viết CNQ bạn nhận ra, genre và2–4 takeaways có thể rút từ mỗi text; không gọi đó là learning outcome đã đo. Chấm hai lượt tách: actual own brief của từng script; common Economic brief cho cả hai. Mỗi profile G1–G5 vàK1–K7 theo criteria0/1/2/3/nullNE, không cộng tổng. Mỗi dimension có locator và lý do/phản chứng hoặc vì sao chưa lên mức kế. Brief không yêu cầu/dữ liệu thiếu thì nêu NE, không ép0/3. Không phạt occupational fiction theo một educational promise nó không hứa trong own-brief pass.

## Review B

12 preference dimensions theo thứ tự:

1. Opening hook.
2. Narrative immersion.
3. Character credibility.
4. Domain knowledge.
5. Economic knowledge.
6. Curiosity.
7. Story progression.
8. Causal coherence.
9. Genre fidelity theo common brief; own brief báo riêng.
10. Narration naturalness.
11. Emotional value.
12. Ending impact.

Mỗi dimension: chọn actual neutral ID, TIE hoặc INSUFFICIENT; locator cho CẢ HAI phía và lý do. Không ép overall winner, không tổng số thắng thành quality score. Những chiều thẩm mỹ được có tradeoff; second-person không tự được điểm immersion. Không trao đổi với reviewer khác trước raw lock.

## Review C và provenance

Kiểm giọng lời dẫn: số/mẫu số khó nghe, cấu trúc công thức, reflection lặp, giải thích dài, chuyển đoạn, thoại, POV, độ dài/nội dung. Nêu một đoạn information-through-action làm phản chứng nếu cho là nặng giảng. P01 là block đầu SAU title/disclaimer, split theo dòng trắng; thoại riêng là một P. Count/estimator200–240units/phút là textual estimate, không đọc đo. Khán giả thực/field evidence NOT RUN.

## Raw deliverables

Ownership theo coordinator: một Markdown và một JSON của chính reviewer; không sửa inputs hoặc bất kỳ file khác, không commit/spawn/install. Không đọc mapping hoặc outputs reviewer kia. JSON shape:

```
{
  "reviewer": "task ID; configured role/model known, no invented backend/seed/temperature",
  "inputs": [{"script_id":"Q-...","sha256":"..."}],
  "read_order": ["Q-...","Q-..."],
  "masking": "what was actually seen/withheld; no claim of OS isolation",
  "script_interpretations": [{"script_id":"...","cnq":"...","genre":"...","takeaways":[]}],
  "own_brief_profiles": [{"script_id":"...","G":[0,0,0,0,0],"K":[null,0,0,0,0,0,0],"evidence":[{"dimension":"G1","locator":"P..","reason":"...","counterevidence_or_next_anchor":"..."}]}],
  "common_economic_profiles": ["same shape; one profile per script"],
  "pairwise": [{"dimension":"Opening hook","choice":"Q-... or TIE or INSUFFICIENT","locator_a":"Q-ID P..","locator_b":"Q-ID P..","reason":"..."}],
  "narration_findings": [{"script_id":"...","locator":"...","observation":"...","counterevidence":"..."}],
  "limitations": []
}
```

Mỗi profile có12evidence entries, dimension IDs G1–G5/K1–K7; JSON example values chỉ minh họa shape, không default scores. Có hai own và hai common profiles, tức48dimensional judgments/reviewer. Markdown có thể gọn, chỉ cần đủ CNQ/ưu-nhược/phản chứng/limits; JSON giữ đầy đủ cells/preferences/evidence. Report hash input và self-check counts/schema thật; không tự nhận statistical reliability hoặc causal improvement. Sau handoff không sửa raw; source integrity addendum thuộc file mới ở bước sau.
