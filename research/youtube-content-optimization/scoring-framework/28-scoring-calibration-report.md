# 28 — Calibration: điểm nào nhất quán, điểm nào còn phụ thuộc cách đọc

Ngày 09/12/2026. C1 vẫn **EXPERIMENTAL**. Đây là calibration mô tả sau khi khóa kết quả, không sửa neo hay trọng số. [Preregistration](../sources/calibration-preregistration.md), [hai bộ điểm khóa](../experiments/ratings-lock.json), [phép tính](snippet-calibration.json).

## Hai reviewer trên cùng 24 biến thể

Hai actor mới, không viết stimulus, nhận 9 set với thứ tự khác nhau và condition ẩn. Mỗi người đọc toàn bộ 384 dòng packet, không đọc mapping/điểm cũ/kết quả nhau. Hai lượt này chạy song song trước khi người dùng đổi chính sách; các lượt sau chạy tuần tự. Không gọi double-blind: hình thức can thiệp có thể đoán; cùng họ AI có thể chung thiên lệch. C1 chấm cơ hội trên chữ, không đo người nghe.

|Trục|Cặp điểm đủ dữ liệu|Trùng đúng|Chênh ≤1|MAE (bậc)|Quadratic weighted kappa|
|---|---:|---:|---:|---:|---:|
|Q|11|72.73%|100.00%|0.273|0.233|
|C|24|70.83%|100.00%|0.292|0.641|
|O|24|75.00%|100.00%|0.250|0.486|
|E|22|63.64%|100.00%|0.364|0.607|
|P|9|88.89%|100.00%|0.111|0.000|
|I|24|83.33%|100.00%|0.167|-0.067|

Có 114 cặp điểm số cùng coverage trên tổng 144 ô có thể chấm. Trùng đúng85/114=74,56%; toàn bộ114 cặp chênh không quá1 bậc. Đây là phép gộp mô tả, **không 114 quan sát độc lập**: các trục, đoạn trích lặp và biến thể cùng truyện liên quan nhau. Không tính khoảng tin cậy/p-value từ giả định độc lập không có.

Công thức: MAE=Σ|r1−r2|/n; exact=Σ1(r1=r2)/n; kappa có trọng số bậc hai=1−D_observed/D_expected, với D là trung bình (r1−r2)² và expected từ hai phân phối biên. Nếu expected=0 thì NE. NE bị loại riêng theo trục, không điền0.

P có8/9 cặp trùng nhưng kappa0; I có20/24 trùng nhưng kappa−0,067. Phân phối tập trung ở mức4 và khác biệt nhỏ làm agreement thô cao mà không chứng minh khả năng phân biệt ổn định. Không dùng các con số này để tuyên bố rubric đã reliable. Q/P còn có bất đồng **chấm được hay NE**, không chỉ bất đồng mức điểm.

## Consistency và sensitivity

Một control nguyên văn lặp ở S001/V16114 và S006/V57288. Reviewer1 cho cùng vector; reviewer2 giữ cùng năm chiều nhưng đổi P từ NE sang3 khi mục tiêu/context thay đổi. Đây là dấu hiệu phạm vi payoff cần được làm rõ trong hướng dẫn sau này, không phải lý do sửa raw rating. Hai set khác context và không có washout: không gọi đây là kiểm định test–retest.

Độ nhạy dùng trung bình bằng nhau chỉ trên các trục cùng được chấm cho **mọi biến thể và cả hai reviewer trong từng set**. Sau đó bỏ từng trục hoặc tăng gấp đôi từng trục, giữ các trục khác1. Không so tổng giữa các set khác coverage; không dùng trung bình thay preference hoặc veto. [Toàn bộ top sets](snippet-calibration.json).

Trong18 tổ hợp set×reviewer,14 có ít nhất một scheme làm đổi tập đồng hạng đầu;4 không đổi. Đổi tập có thể chỉ là mở/đóng một hòa điểm, không nhất thiết đảo winner. Các scheme đo cấu trúc khác khi bỏ hẳn một chiều, nên đây không tự là bằng chứng mọi trọng số vô nghĩa. Ví dụ EXP008: bỏ O làm lợi thế tổng biến mất, đúng với việc bản sửa chỉ tăng khả năng định hướng; E/I không tăng. Kết quả chính vẫn là vector và tiêu chí khóa trước, không chọn weights giúp bản sửa thắng.

Preference duy nhất trùng nhau ở2/9 set (004 và008);8/9 set có giao nhau trong tập lựa chọn, gồm cả tie. Không đổi overlap thành đồng thuận thắng. EXP004 giữ agency nguyên bản; EXP008 là can thiệp duy nhất đủ promising theo tiêu chí chính. Đây là discriminative ability hẹp của các stimulus này, chưa là khả năng xếp hạng tác phẩm hoặc dự đoán performance.

## Benchmark và holdout thị trường

Phần thị trường sử dụng12 case đã preregister, trong đó development và holdout tách theo kênh. Phép đối chiếu/locator giữ tại [market-calibration-notes](../market-calibration-notes.md) và [market-c1-comparison](../market-c1-comparison.csv); xem quyết định phạm vi tại báo cáo29. Không nhập điểm thị trường vào agreement114 ô vì mỗi case thị trường chỉ có một người chấm. Không đổi nội dung/neo C1 dựa trên holdout.

## Việc chưa được thiết lập

Không có test–retest đúng thiết kế, panel người nghe, criterion validity hay predictive validity về CTR/retention. Full rewrite review ở Phase10 là một phép so văn bản khác, không hồi tố thay điểm24 đoạn này. Một model/actor khác hoặc nghe thật có thể đổi preference; kết luận cần giữ mức tương ứng.
