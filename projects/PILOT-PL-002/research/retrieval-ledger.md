# Retrieval ledger — PILOT-PL-002

Ngày truy cập 04/12/2026 (Asia/Saigon). Bound đã ghi ở intake trước retrieval:8 search batches/24queries/14retrieval bundles; thất bại vẫn tính, mỗi lead thất bại tối đa2lượt. Search không là đọc nguồn. Chỉ lưu truy vấn/pointer/phạm vi, không full source.

|Batch|Truy vấn (nguyên văn)|Kết quả|
|---|---|---|
|B01|`site.vinpearl.com tuyển dụng nhân viên lễ tân khách sạn bàn giao ca`; `site.samsung.com vn nhân viên sản xuất ca đào tạo kỹ năng`; `site.benhvienmat.vn phẫu thuật đục thủy tinh thể tái khám người nhà`|web__run HTTP404 route_not_found từ lượt trước; không có nguồn. Tính3queries và thận trọng thêm1retrieval failure.|
|B02|`site.hoteljob.vn tuyển dụng lễ tân bàn giao ca khách sạn`; `site.samsung.com vn công nhân nhà máy ca đào tạo nhân viên`; `site.vinmec.com phẫu thuật đục thủy tinh thể người nhà tái khám`|Connector search_service; leads Samsung/Vinmec/khách sạn.|
|B03|`site.careers.marriott.com Vietnam guest experience expert shift`; `site.careers.accor.com vietnam receptionist shift handover`; `site.ilo.org Viet Nam electronics workers care unpaid women report`; `site.nhs.uk cataract surgery someone take home`|Leads Marriott/Accor/ILO/NEI; không đếm NHS vì chưa mở nội dung.|
|B04|`site.jobs.smartrecruiters.com/AccorHotel "Receptionist" "Vietnam" "handover"`; `site.helpage.org Vietnam older people home care volunteer preferences`; `site.careers.jabil.com Vietnam quality inspector training`|Leads HelpAge/Jabil/Metropole.|
|B05|`site.vn.canon tuyển dụng công nhân sản xuất kiểm tra chất lượng đào tạo`; `site.brother.com.vn tuyển dụng công nhân kiểm tra chất lượng`; `site.panasonic.com vn tuyển dụng công nhân kiểm tra chất lượng`|Lead Canon thay Jabil không truy cập được.|

|Retrieval|Các trang/phần đã thử|Disposition|
|---|---|---|
|R00|Failed route B01|Thận trọng tính1bundle,0nguồn.|
|R01|Samsung S01, ILO S02, Vinmec S03 mục1–4, NEI S04 phần ngày mổ/sau mổ|Bốn nguồn có nội dung, Vinmec cần đọc tiếp.|
|R02|Marriott S05; Metropole S06; Jabil jobs /95275931648; HelpAge S07|Ba nguồn thực; Jabil tool inaccessible, attempt1.|
|R03|Jabil careers jobJ2452384; Vinmec S03 mục5–6; NEI S04 mụcWho needs|Jabil page-not-found,attempt2,dừng family lead; hai nguồn cũ mở thêm đúng scope, không tăng origins.|
|R04|Canon IJP ASSY và PQA S08|Hai trang đọc nội dung nhiệm vụ/yêu cầu, một origin.|

Chốt:5/8search batches,16/24queries;5/14retrieval bundles gồmR00. Tám origin hữu ích, chín trang thành công (hai Canon), thêm các viewport nguồn cũ. Không tính snippet Jabil, NHS, báo đăng lại, abstract ILO khác hay trang chưa đọc. Không HTTP tải trực tiếp hoặc bypassTLS. B01 không có wall-clock receipt nên chỉ ghi failure đã quan sát, không bịa thời gian. Nguồn web là snapshot lúc đọc; locator ưu tiên heading/đoạn, line do công cụ cung cấp có thể đổi.
