# 2026-12-22 01:55 — Antigravity — Tích hợp thương hiệu Capveyn & logo Capital Vein (Issue #48)

- **Issue:** #48 (Minh & Claude thống nhất tên thương hiệu **Capveyn**, Minh chọn Phương án 1 — Capital Vein).
- **Nhánh:** `antigravity/thuong-hieu-capveyn-logo`.
- **Tệp đã tạo/sửa:**
  - `assets/logo-capveyn-mark.svg` (mới): biểu tượng vector vuông `64×64` cho `favicon` và nhận diện ứng dụng (chữ C kiến trúc mở màu ngà `#f2ede4` trên nền Obsidian `#090b0f` bị cắt xuyên bởi cung kinh tuyến vàng champagne `#d9b061`).
  - `assets/logo-capveyn.svg` (mới): lockup ngang `280×64` kèm chữ `CAPVEYN` kiểu serif biên tập (`Literata`, tracking rộng).
  - `i18n.js`, `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`:
    - Đồng bộ logo inline SVG Capital Vein thích ứng màu tự động (`currentColor` + `var(--gold)`) cho cả chế độ **Obsidian** và **Editorial Ivory**.
    - Cập nhật `favicon` sang `assets/logo-capveyn-mark.svg`, tên thương hiệu `CAPVEYN`, màn hình chờ tải, thẻ `<title>` và `og:title` / `twitter:title` trên cả 4 trang.
- **Kiểm chứng:**
  - Kiểm tra cú pháp XML trên 2 tệp SVG + `node --check` trên `i18n.js` và toàn bộ inline script 4 trang: 0 lỗi.
  - Kiểm thử trình duyệt `1440×900` trên cả 4 trang và tệp SVG: logo `CAPVEYN` sắc nét ở cả chế độ Obsidian và Giấy ngà, 0 lỗi JS.
