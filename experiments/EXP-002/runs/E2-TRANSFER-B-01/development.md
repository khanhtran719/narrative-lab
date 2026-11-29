# Development — E2-TRANSFER-B-01

SIMULATION: toàn bộ nhân vật, thoại, sự kiện, tiệm và tiền trong truyện là hư cấu; không dùng phỏng vấn hay dữ liệu thị trường.

World rules: năng lực sửa có giới hạn; nhận triệu chứng chưa phải chẩn đoán; khách đồng ý phạm vi mới tiến hành; kiểm lại trước bàn giao. Dùng M03, M05, M08 với đúng giới hạn packet. Không trình bày thao tác sửa hoặc lịch bảo dưỡng chung.

Initial state/motivation: Lâm là thợ muốn tự quyết giờ làm để chăm con; coi quyền sở hữu tiệm là lối ra. Tài nguyên: khoản tiết kiệm, tay nghề, quan hệ với chủ Tư và thợ Duy. Giới hạn: chưa quen điều phối, không biết trước thời gian tìm lỗi, không thể vừa tiếp khách vừa làm liên tục.

Trigger: Tư đề nghị sang dụng cụ và cho thử điều hành mười ngày trước quyết định. Alternatives: giữ công việc thợ; nhận sang tiệm ngay; thử điều hành nhưng giới hạn lịch nhận. Lâm chọn thử, ban đầu vẫn hứa theo tốc độ làm của chính mình.

Trade-off/consequences: nhận nhiều lịch giúp giữ cảm giác đủ việc nhưng đẩy thời gian bất định sang Duy và khách. Một xe quay lại khiến lời hứa giao xe khác không còn khả thi. Lâm phải công khai điều chưa biết, cho khách quyền rút xe, tự chịu việc thông báo thay vì ép Duy bù bằng tối muộn.

State transitions: muốn thoát lịch người khác → nhận quyền và giữ mọi quyết định → nhận ra mình đang phân phối sự chờ đợi → chịu trách nhiệm cho lời hứa và từ chối sang tiệm lúc này. Không chứng minh không bao giờ làm chủ được.

Architecture/setup-payoff: tờ giấy lịch con và tờ sang tiệm mở hai nhu cầu; câu “được tự quyết” trở lại thành quyết định không ký. Duy xin báo trước giờ về được trả bằng lịch hẹn có khoảng trống; khách có tiếng xe chưa rõ kết thúc bằng hồ sơ còn mở, không có chẩn đoán kỳ diệu.

Fiction ledger:
- F01: mười ngày thử; không chuyển sở hữu, Tư vẫn chịu các khoản vận hành theo thỏa thuận hư cấu.
- F02: tiết kiệm78 triệu; dụng cụ60 triệu; còn18 triệu =78−60, chưa chi.
- F03: thuê6 triệu/tháng, công Duy8 triệu/người/tháng, phần công Lâm7 triệu/tháng; tổng ba khoản21 triệu/tháng, chưa đủ để gọi tổng chi phí/lợi nhuận.
- F04: lịch hẹn, giờ về, tuổi con và số xe từng cảnh là tình huống đặt riêng; không suy năng suất/ngành.

Giới hạn: không tính lãi tháng, retention, thị trường hoặc khả năng chữa lỗi từ tiếng động. Self-check dùng phép đếm thật và đọc đối chiếu packet; editorial review chưa thực hiện.
