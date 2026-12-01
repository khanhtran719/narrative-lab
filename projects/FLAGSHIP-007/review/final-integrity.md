# Final integrity — phạm vi bàn giao

01/12/2026. Coordinator/tác giả `author`: **self-review** bản cuối, không giả làm critic độc lập. Đọc toàn bộ chín chương final và diff, đối chiếu ledger/capacity. [Hậu kiểm độc lập](recheck-raw.md) do execution `01a22f48-01a4-7df1-ac89-3329ca8f289c`, actor `f007-recheck`, đã đọc full packet và trả PASS trong năm finding IN01–05. [Receipt](recheck-execution.json) giữ input/output hashes và thời gian thực146,974 giây. Model requested không phải model serving đã xác nhận.

Bản kiểm: [final-script.md](../final-script.md), SHA256 `78f7670472988b55d05fcd3f6526e2f49cb980e4672975827551587163e5d984`; [ledger-v2.json](../ledger-v2.json), SHA256 `225e954033b90cf9cd4e74364130e09ee2a48f660efc0ce80a3df958761b7599`. Artifact key `ledger-final`, version1, là file ledger-v2; không phải thêm một ledger khác. [Capacity](../capacity-and-timing.md) là phần bổ sung hiện hành. Draft/ledger gốc giữ vấn đề lịch sử; resolution nghĩa đã sửa hoặc thu hẹp trong các successor này, không nghĩa dữ liệu cũ bỗng đúng.

## Kết quả và oracle

- **PASS trong phạm vi:** phép cộng chín kỳ, phải thu/phải trả, vốn, chi tiền, khoản rút sống, tài sản, tiền thuê chưa sử dụng. Oracle: [Decimal replay](final-arithmetic.json) của tác giả và phép tính độc lập trong recheck. Cash99; AR12; AP3; WIP8; thiết bị/site net65; trả trước10,5; tài sản thuần mô phỏng191,5; phần dư trước công chủ41,5. Không phải giá trị thanh lý, hoàn vốn đã nhận hay lợi nhuận kinh tế.
- **PASS trong phạm vi:** diện tích các ô; LOT-2406 là4.000 thực trồng gồm đất mới/cũ, khác4.000 thuê thêm. Tính đủ khoản tương lai khi cân nhắc không thu; các khoản lô là subset, không cộng hai lần vào quý. Các con số mới là giả định, không báo giá.
- **PASS trong phạm vi:** sửa chronology cho hai lứa trên đất mở rộng, rau bán trực tiếp từ B riêng, Huyền tháng10/2024 và ba ô giao1–3/2025. Bỏ tổng tấn cả năm thiếu oracle và claim tiền đều. Không còn khẳng định doanh thu là kết quả một production forecast đã xác minh.
- **PASS biên tập cục bộ do tác giả tự kiểm:** ED01–04 đã sửa đúng locator. Strengths của critic được giữ; không thay main engine, nhân vật hoặc kết. Đã đọc lại câu mới trong cảnh, không chỉ kiểm có chuỗi từ.
- **NOT RUN:** xác nhận người làm nghề về giống/lịch cây và tải công; bảng công/giá địa phương; daily liquidity; nghĩa vụ pháp lý toàn diện; measured narration; phản ứng khán giả. Recheck không tự đọc lại nguồn gốc; việc đọc S01–S09 thuộc hồ sơ nghiên cứu tác giả. Không dùng PASS số học thay các kiểm này.

## Hai gợi ý không chặn bàn giao

Recheck chỉ ra hai nhãn `peak_LOT2405` và `no_harvest_decision.plot` còn giữ mã cũ. `harvest_decision.legacy_id` đã chỉ rõ mapping sang LOT-2406; diễn giải hiện hành dùng thu cuối tháng6. Giữ nguyên bytes để audit tái lập, không đổi silently. Đây là nợ đặt tên nhỏ, không một lô khác hay khoản tiền mới.

C6 “được trồng sau lô vừa mất” có thể được đọc thành sau ngày mất. Ý định và lịch B là xuống cây muộn hơn lô đó, đã có cây trước khi LOT-2406 kết thúc, thu đầu tháng7. Câu còn lại nói rõ “mới tới tuổi thu” và “không phải phần rau đã bỏ lại”. Giữ nguyên câu bản đã được recheck; ghi nhận gợi ý rõ nghĩa khi người dùng đọc, không tuyên bố một vụ trồng và thu trong vài ngày. Hai điểm này không được auditor phân loại material HOLD.

**Disposition:** IN01–05 resolved trong successor và phạm vi trên; các hiện tượng ngoài phạm vi vẫn chưa kiểm chứng. ED01–04 resolved bằng sửa thực. G4 là chấp nhận nội bộ có giới hạn; **G5 vẫn PENDING**, chờ người dùng đọc đúng phiên bản. Không tuyên bố tác phẩm đạt xuất bản hoặc mô hình trang trại khả thi ngoài đời.
