# FLAGSHIP-002 — targeted revision và prose extension log

Ngày 2026-11-30. Cùng author phát triển một đường revision, không sinh nhiều bản để chọn theo điểm. Giao việc tại [generation record](generation-record.md); raw [editorial review](editorial-review.md) R1/R2/R3 và [fact audit](fact-consistency-audit.md) giữ nguyên. **Actual final đã khóa để independent recheck; author chưa cấp quality gate hoặc human validation.**

## Các bản và quyết định theo thứ tự

| Bản | SHA-256 | Counts và vai trò |
|---|---|---|
| [draft-v1](draft-v1.md) | `e23b85977e814f98d9d3f5ecd76cd968c422608c1d1efe930ea4e4e56c46023d` | Body3.613/whole3.655; input của hai raw reviews. |
| [revision-v1-short](revision-v1-short.md) | `596e12829499848cbf5c18e9418b457cc92b76c3ccbfee092207fd4678be070a` | Body2.834/whole2.876 sau cắt779units. Đã báo duration gap, không coi đạt15–20phút. Giữ nguyên bytes trước mở kiến trúc. |
| [final-script](final-script.md) | `142be52bd53d89aa618ab9e542a94e4c5868ed0b1c7fb2960058a58d64fe6eff` | Body3.605/whole3.653; prose theo canon hợp nhấtv0.2, chờ recheck actual. |

Coordinator không chấp nhận gọi bản short hoàn thành target. Sau đó giao [architecture addendumv0.2](architecture-addendum-v0.2.md)/[ledger mới](narrative-ledger-v0.2.yaml), giữ14inputs cũ. Root replay129derivedcells; reviewer khác author cấp [bounded genre gate](genre-architecture-review-v0.2.md) trước khi giao prose mới. Gate đó chấp nhận thiết kế để viết, không xác nhận final. Phần thêm là một giao dịch cung ứng và phản hồi mix, không đưa lại reflection hoặc thủ tục đã cắt.

## Locator và R1/R2/R3

`P01–P66` là bodyv1; `S01–S61` là bodyshort; `F01–F72` là actual final. Chia block dòng trắng, bỏ hai block title/disclaimer; thoại đứng riêng tính một block. Câu trong bảng là anchor của prose hư cấu, không quote nguồn ngành.

| Finding / trước | Sau trên actual final | Lý do và cái giá |
|---|---|---|
| R1; P07 “Bạn không cần chứng minh ai chọn khôn hơn”. | F07 chỉ giữ hai lựa chọn và người nhận sửa. | Bỏ lời dạy cách nhìn khách; không thêm claim giữ máy dù đắt hơn khi chưa có báo giá đổi riêng. |
| R1; P24/P28/P29 giải nghĩa sau Oanh về bảo đảm máy/không khoanh ô/không hẹn quay lại. | F24/F28/F29 giữ kiểm, chờ Oanh tự thử/chọn, thu100.000 và trả máy; giới hạn máy bên đổi còn ở F27. | Để hành động mang agency. Mất một số câu nhắc trực tiếp nhưng không mất giao dịch kiểm đã mua rồi không sửa. |
| R1; P31–32 tổng kết sửa nhanh, mua dụng cụ và nhắc lại điều vừa biết. | F31–32 giữ counts, giờ trao đổi của người dừng sớm, residual1triệu và việc giữ offer. | Giảm giải nghĩa sau beat; không thay kinh tế tuần3. |
| R1; P39–46 nhiều câu chưa biết/không buộc/chưa tối ưu. | F39–44 giữ phản ứng Bình,450.000 dương, alternatives giữ/bán miễn phí và hành động bỏ deliverable. Counterargument còn ở F71. | Giới hạn đặt ở nơi quyết định hoặc khép kỳ; không đưa thêm margin nội bộ Bình. |
| R1; P51 “không hỏi anh quay lại…quyết định…trông đúng hơn”. | F49 khách cất máy, đi sang, lượt dừng không có khoản thu; vẫn có lời muốn trả100.000. | Bỏ câu nói với reviewer. Cái giá của dừng sản phẩm vẫn là việc có người muốn mua. |
| R1; P53–54 cộng giờ Huy hai lần. | S51 gộp; nay F56 giữ Huy từ tuần3→tuần5,1giờ/không vật tư/thu mới, không job mới. | Continuity/cost ngắn, không pivot hoặc crisis. |
| R2; P57–61 lặp kiểm–tổng–vật tư–thử–thu và reflection “Một câu anh đồng ý sửa…”. | S54–56 gọn; nay F61–63 giữ phí100.000, tổng900.000, Sơn chọn làm, việc hoàn tất và800.000 còn lại; thêm việc dùng mã khácK có chức năng. | Không giảng lại credit fee. Thao tác chỉ còn đủ cho lựa chọn thành dịch vụ; không xóa toàn bộ payoff. |
| R3; P62–66 khép nhiều bước và chứng minh credit fee lần nữa. | S57–61 đã nén; F66–72 khép theo modelmới: thu6,7triệu, vật tư đã dùng3,2triệu, công1,62triệu, residual1,88triệu; cash/stock tách rõ và một counterargument. | Không coi số1,68triệu cũ là sai cần sửa. Model được mở công khai; phần khép mới cần thêm cash/tồn nhưng không đọc bảng sáu tuần. |

Disclaimer không bị xóa; nay nêu thêm mã linh kiện/điều kiện mua hư cấu. Early criterionF08 làm rõ người chọn giá đã chào, vật tư **đã dùng**, công có phần đặt/nhận linh kiện. Bình đã có hai khoản từ trước ở F33/F35. Offer tuần4 vẫn dươngF41. Oanh và người muốn mua bản so vẫn được tự chọn; Sơn không có ưu đãi cứu ending.

## Prose extension theo model mới

| Beat đã gate | Actual final | Dependency và cái giá |
|---|---|---|
| A2-1, K2-A | F51–53: hai việcK đã đồng ý; hỏi giá hai bộ rồi xác nhận lô4cùng mã. | Mua hai theo việc1triệu so lô1,6triệu; phải thêm600.000 và giữ hai bộ chưa có việc. Không biết trước mixW6. |
| A2-2, K2-B | F54–55: nhận/đối chiếu rồi trả1,6triệu, dùng haiK; việc khác mua500.000; còn haiK. | Giao dịch thật trongworld, không chỉ cân nhắc. Nửa giờ nhận/đối chiếu được tính; không giả supplierpractice thật. |
| A2-3, K2-C | F57–58/F62/F64: W6 chỉ mộtK trong bốnrepair; Sơn cũng mãkhác; phải mua ba bộ khác tổng1,5triệu. | Nhiều việc không tự tiêu đúng mã tồn. Nửa giờ đối chiếu thêm vào công; không ép khách chọn theo hàng có. |
| A2-4, K2-D | F65/F67–69: chưa đặt lôKtiếp, một bộ cost400.000; vật tư đã dùng khác tiền mua. | Giá lô tiết kiệm thật cho ba bộ đã dùng nhưng còn vốn trong kit. Cash tăng1,48triệu sau chuyển công1,62triệu ra riêng;400.000không là cash/resale guarantee. |

Không thêm người/việc ngoài counts, kỹ năng, cú sốc, credit/returns hoặc fieldquote. Các changes định lượng được gate ởv0.2, không sửa14inputs hoặc raw auditv1. Việc nhập lô hỗ trợ câu hỏi phần bù công của offer giữ giá; cạnh tranh Bình và agency vẫn dẫn phần trước, không thay bằng concept tồn kho khác.

## Count, kiểm và trạng thái

Final: title7 + disclaimer41 + body**3.605** = whole**3.653**whitespace units;72body blocks. Tăng771bodyunits từshort bằng vòng được mở; không có quota phải thêm đúng880units của budget. So cùng estimator200–240units/phút: body khoảng**15,02–18,03phút**, whole**15,22–18,27phút**. Đạt planning band3.600–3.900/whole≤4.000 ở phép count; chưa đo đọc/nghe hoặc chứng minh không lặp bằng count. Duration gap của short được xử lý ở mức thiết kế/estimator, chưa human timing.

Đã đọc toàn actual final, kiểm money/hour anchors bằng Decimal với ledgerv0.2, chronology và POV;23hashentries trong ba lock files còn nguyên. Xem [development addendum](final-development-addendum.md) cho mapping/canon/limits. Không tự chấm Narrative/Integrity/GF-KV hoặc gọi raw auditv1 là final pass. Independent recheck/comparative và human/field evidence chưa thực hiện cho hash final này. Không commit/spawn hoặc sửa file ngoài ownership.
