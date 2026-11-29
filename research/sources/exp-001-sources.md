# EXP-001 — source register

Mục đích: nguồn kỹ thuật chung cho cả hai tác giả; không là khảo sát thị trường Việt Nam. Truy cập bằng web tool ngày 2026-11-29 (Asia/Ho_Chi_Minh). Chỉ paraphrase giới hạn, không tải/lưu toàn văn.

| ID | Nguồn sơ cấp và locator | Thông tin được hỗ trợ | Giới hạn/quyền |
|---|---|---|---|
| LS-01 | [EPA, WaterSense at Work, 3.5 Laundry Equipment, May 2023](https://www.epa.gov/system/files/documents/2023-06/ws-commercial-watersense-at-work_Section_3.5_Laundry_Equipment.pdf), printed p.1 (PDF p.3), Overview | Thiết bị phụ thuộc loại cơ sở, khối lượng và loại đồ; phân biệt self-service, on-premises và industrial laundry | Tài liệu Mỹ, không chứng minh giá/cầu/chi phí Việt Nam; accessed overview, không claim review toàn bộ 22 trang; không lưu PDF |
| LS-02 | [ENERGY STAR, Clothes Washers](https://www.energystar.gov/products/clothes_washers), Saving Tips → Activate the high spin speed option | Vắt phù hợp có thể giảm độ ẩm còn lại và thời gian sấy | Hướng dẫn washer, không định lượng chu kỳ/mức tiết kiệm của máy trong mô phỏng; không extrapolate tỷ lệ Mỹ; publication date không thấy; không lưu trang |
| LS-03 | [ENERGY STAR, Commercial Clothes Washers](https://www.energystar.gov/products/commercial_clothes_washers), Buying Guidance | Nhà phân phối có thể bán/cho thuê, vận hành và bảo trì có trách nhiệm cụ thể | Bối cảnh Mỹ; không suy capex/lease/payback địa phương; publication date không thấy; accessed section, không lưu trang |

## Claim mapping

F1 (phân loại mô hình tiệm) ← LS-01; F2 (wash-dry là chuỗi và độ ẩm ảnh hưởng thời gian sấy) ← LS-02, chỉ phần độ ẩm/thời gian từ nguồn, chuỗi mô phỏng do packet định nghĩa; F3 (cần tính trách nhiệm vận hành/bảo trì) ← LS-03. Không có nguồn nào hỗ trợ mức 60.000đ, 12 đơn/ngày hoặc xác suất hỏng máy. Tất cả các số đó là SIMULATION. Không dùng các tỷ lệ tiết kiệm trên trang cho bài này.

## Search log và dừng

Queries: `site.energystar.gov commercial clothes washers water energy use laundromat`; `site.energy.gov laundromat dryers moisture sensor washer spin drying`. Mở ba URL trong bảng; không sử dụng snippets như xác minh toàn văn. Nguồn commercial page được mở để đọc buying guidance; EPA chỉ đọc overview liên quan. Dừng vì đủ xác lập vài ràng buộc kỹ thuật cho thí nghiệm có số liệu giả định; chưa đủ viết documentary thị trường hoặc lời khuyên đầu tư. Không có phỏng vấn chủ tiệm, hóa đơn, đo chu kỳ, giá điện/nước/thuê thực tế hoặc chứng cứ nhu cầu.
