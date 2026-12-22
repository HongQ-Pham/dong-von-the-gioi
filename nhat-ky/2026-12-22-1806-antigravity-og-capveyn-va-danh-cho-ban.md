# 2026-12-22 18:06 — Antigravity — Ảnh chia sẻ Capveyn VI/EN & Giao diện "Dành cho bạn" (Issue #68, #76)

- **Issue:** #68, #76 (`[BÀN GIAO]` từ Claude)
- **Nhánh:** `antigravity/og-capveyn-va-danh-cho-ban`
- **Tệp đã sửa / tạo mới:**
  - `assets/og-dong-von.png` (1200×630 VI): thiết kế mới theo thương hiệu **Capveyn**, **Logo Mê cung đơn sắc trắng**, bảng màu **Warm Stone & Editorial (`#121110` / `#d97742` / `#f5f2eb`)**, địa cầu 3D wireframe với cung dòng vốn và slogan **"Bên trong mọi dòng vốn"**.
  - `assets/og-capveyn-en.png` (1200×630 EN): bản tiếng Anh đồng bộ với slogan **"Inside every flow"** cho LinkedIn & khách quốc tế.
  - `index.html`: cập nhật `og:image?v=2`, `twitter:image?v=2`, và bổ sung CSS cho `.st-goi-y` ("Dành cho bạn…") ở cả chế độ Tối & Sáng (`html[data-theme=ivory]`).
  - `bang-gia.html`: cập nhật `og:image?v=2`, `twitter:image?v=2` và `og:image:alt`.
  - `phuong-phap.html`: cập nhật `og:image?v=2`, `twitter:image?v=2`, `og:image:alt` và bổ sung CSS cho `#so-thich` (`[data-st-tom]`, `[data-st-xoa]`, `[data-st-tat]`) ở cả chế độ Tối & Sáng.
- **Kiểm tra:**
  - Kiểm tra trình duyệt thực tế (`1440×900` & `390×844`) trên `phuong-phap.html#so-thich`, `index.html`, và 2 ảnh OG (HTTP 200, 1200×630): hiển thị sắc nét cả Tối/Sáng & VI/EN, 0 tràn ngang, 0 lỗi JS.
