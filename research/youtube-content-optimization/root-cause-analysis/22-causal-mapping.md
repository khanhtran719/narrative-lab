# 22 — Causal mapping và các giải thích cạnh tranh

Mũi tên liền dưới đây là quan hệ dữ liệu/quy trình quan sát được; nét đứt là giả thuyết cần kiểm, không chứng minh nhân quả thị trường.

```mermaid
flowchart LR
  V["Score v1; script hiện tại v2"] --> U["Không thể dùng score cũ làm score hiện tại"]
  M["Demand/cạnh tranh NE"] --> K["Chưa đo nhu cầu và khác biệt"]
  Q["Query lẫn hướng dẫn, nhạc, fantasy"] --> N["Trends không sạch intent"]
  N -.-> P["Promise có thể gọi sai người"]
  P -.-> C["Khả năng được chọn"]
  T["Phép lựa chọn/định hướng trên text"] -.-> L["Hiểu và muốn nghe tiếp"]
  A["Voice, dựng, traffic, maturity UNKNOWN"] -.-> C
  A -.-> L
  C -.-> Y["Outcome YouTube chưa đo"]
  L -.-> Y
```

Đường text cụ thể:
- 001: giá bán lẻ cao nhưng không lộ ngưỡng công đáng chờ → giả thuyết khó giải thích quyết định giày → thử thêm điều kiện dừng chờ; counter: đã có2người hỏi và hạn lô.
- 002: đồng hồ hiện tại → hai chương nền → áp lực Hương hiện rõ muộn → giả thuyết trì hoãn lời hứa; counter: nền giải thích năng lực/tủ/rủi ro.
- 003: nhiều bước thời gian sớm → giả thuyết tốn định hướng; counter: có neo năm và vật nối. Thử thêm nhắc năm khác với ép tuyến tính.

Dữ liệu phân biệt giả thuyết: người nghe không hiểu vì thiếu một vai/số/mốc, hay hiểu nhưng không muốn theo, hay muốn theo nhưng title hứa chuyện khác. Outcome khác nhau cần can thiệp khác nhau. Không dùng review “hay hơn” thay phân biệt này.
