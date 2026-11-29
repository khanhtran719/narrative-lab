# Generation B — disposition

- Condition: B — Research-first Narrative Simulation.
- Role/remit: ai_engineer; role label không thay model identifier.
- Runtime model identifier: unknown trong context tác giả; không suy từ role/config. Coordinator có thể bổ sung bằng chứng invocation riêng.
- Temperature, seed, token usage, cost, complete system prompt: unknown.
- Input đọc: prompts.md, toàn bộ input-packet.md, protocol.md, benchmarks/script-quality-rubric.md; cùng các tài liệu governance bắt buộc của project.
- Không đọc output, development note hoặc evaluation của điều kiện A; không browse; không sinh thêm draft để lựa chọn.
- Development note: model-authored public planning artifact, 157 đơn vị whitespace; không phải bản ghi suy nghĩ nội bộ.
- Initial: raw/version-b-initial.md; 588 đơn vị theo Python `len(text.split())`.
- Final: version-b.md; 588 đơn vị theo cùng phép đếm.
- Disposition: initial nằm trong 560–650; final là bản sao byte-identical. Không sửa độ dài/format; không có bản length-N.
- SHA-256 initial và final: `14179ca778dced20af130c8e9d80ecb8c6f66f3238472e95f78eac7858927872`.
- Giới hạn: không tự chấm rubric; chưa đọc thành tiếng hoặc xác minh thời lượng 4–5 phút; số kinh doanh là mô phỏng, không xác minh thị trường. Metadata không chứng minh kiểm soát toàn bộ context/system/config hay compute tương đương với điều kiện khác.
- Không commit.
