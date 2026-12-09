# SUP-EXP-01 — Phép thử kết hợp 2×2 trên cảnh C7 truyện002

## Câu hỏi và tính chất

Đây là thử nghiệm văn bản bổ sung sau khi biết kết quả001–010, theo yêu cầu hoàn thành phần còn lại. Không sửa giao thức cũ: chỉ008 đã qua gate promising cũ; thao tác B dưới đây chưa qua gate đó. Phép thử này hỏi tổ hợp hai thao tác có giữ/đem lại lợi ích đọc trong cùng cảnh hay không, không mặc định lợi ích. Một cảnh, một tác giả coordinator, hai critic mới độc lập với tác giả chạy tuần tự. Không đo nghe, khán giả, CTR hoặc retention. Không nhập kết quả vào297 hàng full-script.

## Bốn ô và oracle

00 = nguyên văn `../../experiments/EXP-010/set-1-original.md`. 10 = nguyên văn `set-1-integration.md` cùng thư mục. A là tách loại tiền cuối cảnh. B là đưa phát hiện máng chung bị tính trùng lên làm neo của đoạn đầu rồi nối hành động gạch/ký riêng phần tăng, giữ trình tự thực. 01 chỉ đổi đoạn đầu của00. 11 ghép nguyên đoạn đầu01 vào10, không câu nối độc quyền. Đoạn Lợi và mọi đoạn không thuộc hai thao tác giữ nguyên.

Oracle từ v2/ledger: thứ Sáu28+80−64−42=2triệu sau nhận80 và trả công64/Hương42; thứ Hai nhận220 còn lại, không300mới; quyết toán1222−1110=112triệu trước thuế/công quản lý, vốn120 nằm trong232cashcuối. Máng chung đã nằm trong phạm vi cũ, chỉ phần tăng được ký riêng; sửa chỗ thoát là chi phí đội. Lợi đã nhận việc, không tự thuộc đội Tâm. Hương là chủ cửa hàng vật liệu, không tên phát sinh mới của treatment.

Trước chấm: bốn ô trong±10% số đơn vị cách trắng của00; giữ tất cả facts/quyền/người;00/10 byte-exact nguồn. Diff00→01 bằng10→11 ở đoạn đầu;00→10 bằng01→11 ở phần tiền. Không đạt thì dừng trước review và ghi thiếu.

## Đầu vào critic và outcomes khóa trước

Chỉ cung cấp packet với context/oracle trung tính, C1 gốc và bốn mã vô nghĩa. Không cho biết condition, hypothesis direction, tên tác giả, điểm/lựa chọn cũ hoặc mapping. Hai packet cùng chữ, khác thứ tự. Không gọi double-blind: cơ chế sửa có thể đoán. Mỗi critic đọc đủ4ô, chấm Q/C/O/E/P/I0–4 hoặcNE, locator/counterevidence; trả lời riêng cho từng ô (i)112/120/2 là gì, ở thời điểm nào; (ii)vì sao gạch máng và ký riêng phần tăng. Cho xếp hạng có hòa/không chọn về định hướng tiền (O), quan hệ nhân quả (C), và preference toàn cảnh. Không loại kết quả bất lợi.

O đối chiếu10−00 và11−01; C đối chiếu01−00 và11−10, báo từng người. So11 với00 và mỗi ô đơn, giữ vector/NE. Không cộng bậc ordinal thành effect size; không suy tương tác thống kê, hiệu suất thị trường hoặc ưu thế toàn văn. C trước đây có hiệu ứng trần4, được khai báo trước.

## Quyết định và dừng

Chỉ ghi SIGNAL_COMBINED_LOCAL nếu cả hai critic ưu tiên11 hơn01 về O và hơn10 về C (hòa không đạt),11không giảm O/C so00 hoặc ô đơn tương ứng ở bất kỳ người nào, có tăng≥1 bậc ở ít nhất một tương phản chính của11 ở ít nhất một người; hai ô đơn cho hướng phù hợp hoặc hòa so00 trên trục đích. E/I giảm trong tương phản tương ứng hoặc material integrity HOLD/FAIL/sai tiền/sai thời điểm/mất agency là veto. NE tại so chính⇒INCONCLUSIVE. Không đáp ứng đủ nhưng không veto⇒NO_COMBINED_SIGNAL; vẫn báo mọi lợi ích hẹp/hòa/trade-off.

Dừng sau4stimuli và2review hợp lệ đã khóa, dù kết quả âm. Không sửa–chấm để tìm winner. Hoàn tất trial khác với đủ bằng chứng tổ hợp có lợi. Giao thức và hash khóa trước viết01; stimuli/hash khóa trước review. Coordinator chỉ mở mapping để tổng hợp sau khi thu exit và khóa từng output. Lượt lỗi giữ riêng, không nhập partial ratings. G5/production vẫn chưa được chấp nhận.
