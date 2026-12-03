# A3 — review độc lập trên draft

Actor: `n017-independent-integrity-1`. Execution: `01a23d01-e782-7cf1-bb85-61b4440e9fa4`. Full draft SHA256 `b0477b72d4a3e426926fda50de15fa65ddaa871571e6b2ea71061bea4a4b4020`.

Context AI riêng, tác giả không phải reviewer. Cấu hình yêu cầu gpt-6-astra/ultra/priority theo ưu tiên người dùng; serving model chưa được attested. Runtime 229.942 giây, hạn450 giây. Không human/practitioner validation.

Audit COMPLETE. PASS trong phạm vi số học mô phỏng và tính nhất quán giữa draft, ledger, chronology và research summaries; có một finding Minor về nhãn tổng hợp. Không phát hiện Critical hoặc claim trọng yếu thiếu căn cứ cần material HOLD trong phạm vi đã đọc. Thuế thực tế và tuân thủ/an toàn thực tế vẫn NOT RUN; kết luận không xác nhận các nội dung đó. Không cấp nghiệm thu văn chương, xuất bản hoặc G5.

## Phạm vi đọc/kiểm

- A3; actor n017-independent-integrity-1; tác giả author. Audit độc lập theo phân công, dùng S4 với tư cách generic specialist; không dùng custom global role, không sửa tệp, truy cập mạng hoặc gọi agent khác.
- Đã đọc toàn bộ nội dung inline: studio/core-identity.md; standards/editorial-standard-v1.0.md; skills/narrative-integrity-audit/SKILL.md; brief.md; draft-v1.md; ledger.json; research.md. Phiên bản draft: SHA256 b0477b72d4a3e426926fda50de15fa65ddaa871571e6b2ea71061bea4a4b4020; ledger: 0f27849e203e05240800e77f832165c6c20e1bbc37e3f936bbe3ea2a9548d558; research: e81e9543b8d8722d065ac7741a05b0db34afa0011e43989e4a78ed899bad8f01. Hash là nhãn được cung cấp, chưa băm đối chiếu tệp gốc.
- Oracle số học: Python Decimal chạy thành công trên dữ liệu inline chép từ 12 kỳ, tính lại từng dòng thay vì tin summary. Đơn vị tiền dưới đây: triệu VND; sản lượng: bánh nguyên; thời gian: phút. Đã kiểm nối kỳ tiền, ứng trước và tồn kho; tất cả khớp.
- PASS vốn ban đầu: 380=300+80; chuẩn bị=28+100+60+16+6=210; vốn tiệm=210+6 tồn kho+84 tiền vận hành=300. Khớp draft §1–2.
- PASS 2024-01: bánh 70×0.55=38.5; doanh thu 38.5+19.5=58; thực thu 58+3−0=61; tồn kho 6+23−23=6; tiền cuối kỳ 84+61−23−14−17−7−4−6=74.
- PASS 2024-02: bánh 80×0.55=44; doanh thu 44+17=61; thực thu 61+2−3=60; tồn kho 6+23−24=5; tiền cuối kỳ 74+60−23−14−17−7−4−6=63.
- PASS 2024-03: bánh 95×0.56=53.2; doanh thu 53.2+16.8=70; thực thu 70+4−2=72; tồn kho 5+28−27=6; tiền cuối kỳ 63+72−28−14−17−7−4−6=59.
- PASS 2024-04: bánh 105×0.58=60.9; doanh thu 60.9+17.1=78; thực thu 78+5−4=79; tồn kho 6+31−30=7; tiền cuối kỳ 59+79−31−14−17−7−4−6=59.
- PASS 2024-05: bánh 112×0.60=67.2; doanh thu 67.2+17.8=85; thực thu 85+5−5=85; tồn kho 7+31−32=6; tiền cuối kỳ 59+85−31−14−17−7−4−6=65.
- PASS 2024-06: bánh 92×0.60=55.2; doanh thu 55.2+18.8=74; thực thu 74+3−5=72; tồn kho 6+31−30=7; tiền cuối kỳ 65+72−31−14−17−7−4−6=58.
- PASS 2024-07: bánh 90×0.60=54; doanh thu 54+18=72; thực thu 72+4−3=73; tồn kho 7+27−28=6; tiền cuối kỳ 58+73−27−14−19−7−4−6=54.
- PASS 2024-08: bánh 100×0.60=60; doanh thu 60+19=79; thực thu 79+4−4=79; tồn kho 6+30−30=6; tiền cuối kỳ 54+79−30−14−19−7−4−6=53.
- PASS 2024-09: bánh 112×0.62=69.44; doanh thu 69.44+18.56=88; thực thu 88+6−4=90; tồn kho 6+34−33=7; tiền cuối kỳ 53+90−34−14−19−7−4−6=59.
- PASS 2024-10: bánh 140×0.65=91; doanh thu 91+15=106; thực thu 106+8−6=108; tồn kho 7+40−39=8; tiền cuối kỳ 59+108−40−14−23−9−4−6=71.
- PASS 2024-11: bánh 132×0.65=85.8; doanh thu 85.8+16.2=102; thực thu 102+7−8=101; tồn kho 8+36−37=7; tiền cuối kỳ 71+101−36−14−23−9−4−6=80.
- PASS 2024-12: bánh 148×0.65=96.2; doanh thu 96.2+17.8=114; thực thu 114+8−7=115; tồn kho 7+42−41=8; tiền cuối kỳ 80+115−42−14−23−9−4−6=97.
- PASS tổng năm: 1.276 bánh nguyên; doanh thu bánh nguyên 775.44 + bánh lẻ 211.56 = 987; thực thu 995=987+(8−0) ứng trước. Mua hàng 376; tiêu hao 374; tồn cuối 6+376−374=8. Hao hụt 30 là tập con của 374, không cộng thêm lần nữa. Tiền thuê 168 + ngân sách người làm 228 + chi khác 90 = 486.
- PASS đối chiếu kết §8: 84+995−376−486−48−72=97; 97−8 ứng trước=89 trước phần thiếu dự trữ thuế nếu có; 89−84=5. Dòng tiền trước rút chủ, sau chuyển dự trữ là 85; sau loại tăng ứng trước là 77=85−8; 77−72=5. Tên trường ghi 77 cần làm rõ theo A3-01.
- PASS phân loại tiền chủ: 6×12=72 rút sinh hoạt, không chứng minh hoàn vốn. Sinh hoạt giả định 8×12=96; dự trữ cá nhân cuối năm 80−(96−72)=56. Dự trữ thuế 4×12=48 là tiền tách riêng, không phải thuế đã nộp hoặc nghĩa vụ được xác định. Tiền doanh nghiệp cuối năm gồm 97 vận hành+48 tách riêng=145, chưa loại nghĩa vụ.
- PASS diễn biến tháng: quý I doanh thu 189, thực thu 193; 84+193−74 mua hàng−114 chi vận hành−12 dự trữ−18 rút chủ=59. Số dư cuối tháng thấp nhất là tháng 8: 53, hoặc 49 sau loại 4 ứng trước. Draft §3 và §5 phù hợp ở độ phân giải cuối tháng.
- PASS có giới hạn về công suất, draft §1/§4 và ledger.capacity_scenario: 5+3=8 bánh; 3×100=300 phút hoàn thiện riêng; 5×35=175 phút mẫu quen; tổng 475 phút công. Duyên cần 300+80 tư vấn=380 phút so với 300 phút đã dành, thiếu 80 phút. Công của Hân không tự thay được phần tư vấn/kỹ năng riêng. Draft giải quyết bằng đổi hẹn có đồng thuận và từ chối đơn mới; không khẳng định cả tám chiếc vẫn giao trước 17 giờ hoặc rút ngắn làm nguội.
- PASS chronology: §1 mở ở tháng 4/2024 rồi hồi tưởng cuối 2023; §2 mở cửa tháng 1/2024; §3 đi qua Tết và hết tháng 3; §4 trở lại sự kiện tháng 4 rồi sang tháng 5; các phần sau tiến tới tháng 12. Chị Ngà đặt cho mẹ ở bếp cũ cuối 2023, tháng 4 đặt cho người thân khác, tháng 12/2024 trở lại sinh nhật mẹ: không có mâu thuẫn chu kỳ năm.
- PASS phạm vi mô phỏng về thuê/tài sản: 24−12=12 tháng thuê còn lại; tiền thuê danh nghĩa tương ứng 12×14=168, không tự coi toàn bộ là công nợ hiện tại. Cọc 28, thiết bị 100, sửa mặt bằng 60, dụng cụ 16 là giá chi ban đầu; tồn kho cuối năm 8. Draft §8 không bảo đảm thu hồi cọc hoặc thanh lý theo giá mua.
- PASS đối chiếu với bản tóm tắt nghiên cứu, không phải xác minh nguồn gốc: S07 phù hợp câu cốt cần nguội trước phủ kem (§1); S08/S09 phù hợp việc xét bảo quản/vận chuyển và từ chối đơn ngoài trời chưa có quy trình phù hợp (§6–8). Draft không đưa hạn dùng/nhiệt độ chung, không coi làm lạnh lại là khôi phục an toàn, không tuyên bố đủ toàn bộ thủ tục. S02/S03 hậu 2024 không xuất hiện như kiến thức nhân vật có trước.
- NOT RUN: mở và xác thực nguyên văn S01–S09, lịch sử hiệu lực pháp luật và điều kiện áp dụng; kiểm toàn bộ tuân thủ, đủ thuế/lương; kiểm nghiệm an toàn công thức, dây chuyền lạnh và năng suất thực. Hồ sơ cung cấp là source summaries; các tuyên bố retrieval của tác giả chưa được auditor kiểm độc lập.

## Điểm mạnh cần giữ

- Bản thảo giữ đúng ranh giới giữa doanh thu đã giao, thực thu, tiền ứng và tiền chủ lấy về; kết 89 triệu không bị gọi là lợi nhuận sạch hoặc hoàn vốn.
- Cảnh công suất cho thấy nút thắt nằm ở công riêng, tư vấn và lịch giao; sự nhường giờ của khách được thừa nhận là chi phí của khách.
- Claim an toàn được giữ hẹp: nhân vật từ chối điều kiện chưa bảo đảm, không đưa công thức bảo quản chung hoặc suy đầy đủ tuân thủ từ giấy tờ.
- Nguồn hậu kỳ, dữ liệu mô phỏng và các phần chưa khảo sát được phân biệt; không suy doanh số thật hoặc retention từ câu chuyện.

## A3-01 — Minor; material HOLD=False

ledger.json, SHA256 0f27849e203e05240800e77f832165c6c20e1bbc37e3f936bbe3ea2a9548d558, summary.cash_generation_after_fiscal_reservation_before_draws

Tên trường ghi 77 chưa thể hiện rằng đã loại phần tăng tiền ứng trước. Dòng tiền thực trước rút chủ, sau chuyển dự trữ là 995−376−486−48=85; 77 là 85−8 tăng ứng trước.

Tác động: Có thể khiến người dùng ledger nhầm dòng tiền thực với dòng tiền đã điều chỉnh nghĩa vụ khách hàng. Không làm sai số dư 97, số dư sau loại ứng 89 hoặc kết luận trong draft.

Đề nghị: Giữ 77 và đổi tên hoặc bổ sung định nghĩa rõ là sau loại biến động ứng trước; nếu trường muốn biểu thị dòng tiền thực thì dùng 85 và trình bày riêng điều chỉnh −8. Disposition: mở, chưa sửa trong audit.

Kiểm lại: Sau làm rõ, phải đối chiếu đồng thời được 85−72=13=97−84 và 77−72=5=89−84; không đổi các giao dịch tháng.

Giới hạn/phản chứng: Đây là thiếu rõ nghĩa của trường tổng hợp, không phải lỗi phép tính hoặc claim trọng yếu sai trong manuscript.

## Giới hạn

- VERIFIED ở đây chỉ là phép tính với oracle Python Decimal và đối chiếu văn bản được giao; không xác minh các giao dịch hư cấu thành sự kiện thật.
- Ledger tháng không chứng minh thanh khoản từng ngày. Câu thấp nhất tháng 8 chỉ được kiểm theo số dư cuối tháng; chưa xác định đáy tiền trong ngày.
- Công suất cảnh tháng 4 nhất quán về số học nhưng chưa có lịch từng đơn để kiểm mọi giờ giao, thời gian chờ lạnh hoặc tổng giờ lao động. Kết quả giao sau đổi hẹn vẫn là sự kiện SIMULATION.
- 48 triệu dự trữ chưa được xác minh đủ; 89 triệu có thể giảm vì thiếu dự trữ thuế. Chưa tính lợi nhuận kế toán/kinh tế, khấu hao, giá công chủ hoặc giá thanh lý.
- Giá trị đơn chưa giao 16 triệu phù hợp với 8 triệu ứng nếu nhóm đơn cuối năm có tỷ lệ ứng tổng hợp 50%; chữ 'typical' trong policy không tự chứng minh tỷ lệ ấy cho từng đơn.
- Không kiểm độc lập nguyên văn nguồn hoặc provenance ngoài các tóm tắt inline; không suy từ đó đã xác minh pháp luật năm 2024 hay đầy đủ tuân thủ.

Raw JSON và execution receipt được giữ nguyên. Final do author sửa và hậu kiểm; không mặc định reviewer đã đọc final.
