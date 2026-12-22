# 2026-12-22 13:34 — Antigravity — Logo Mê Cung Đơn Sắc (The Capital Labyrinth) & Hệ màu Xanh Lá Đậm Capveyn (Issue #56)

- **Issue:** #56 (PR #57).
- **Nhánh:** `antigravity/capveyn-quant-blue-theme`.
- **Tệp đã sửa:** `assets/logo-capveyn-mark.svg`, `assets/logo-capveyn.svg`, `i18n.js`, `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`.
- **Quyết định thiết kế của Minh:**
  - Tránh sắc xanh dương nhạt (màu giảm sàn trên thị trường chứng khoán Việt Nam) khỏi hệ nhận diện thương hiệu.
  - Chọn **Logo Mẫu 01 (`The Capital Labyrinth`)** — mê cung hình tròn có cầu nối dòng vốn, **đơn sắc đen/trắng** chuẩn phong cách tối giản của Jane Street (`stroke="currentColor"` tự động chuyển đen tuyền `#0b1612` trên nền sáng và trắng tinh khiết `#f2f6f4` trên nền tối).
  - Thiết kế lại toàn bộ màu sắc website theo hệ **Capveyn Sovereign Emerald (Xanh Lá Cây Đậm)**:
    - **Chế độ Đêm (*Obsidian Pine*):** nền `#070c0a`, bề mặt `#0d1613`, nổi `#13211c`, chữ `#f2f6f4`, điểm nhấn xanh rừng đậm / ngọc sâu (`#0f6e4f` · `#1fb580`), tăng `#22c58b`, giảm `#f06a5b`.
    - **Chế độ Sáng (*Crisp Paper & British Racing Green*):** nền `#f5f8f6`, thẻ `#ffffff`, chữ & logo đen tuyền `#0b1612`, màu nhấn **xanh lá cây đậm `#0f6b4b`**.
- **Kiểm chứng:**
  - Kiểm tra XML 2 tệp SVG + `node --check` trên `i18n.js` và toàn bộ inline script 4 trang: 0 lỗi.
  - Kiểm thử trình duyệt Desktop (`1440×900`) trên cả 4 trang (Tối & Sáng): logo `The Capital Labyrinth` sắc nét, chuyển chế độ Tối ↔ Sáng đồng bộ chuẩn xác, 0 lỗi JS.
