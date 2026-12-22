# 2026-12-22 14:58 — Antigravity — Capveyn Warm Stone & Editorial (Phương án 3), Logo Trắng/Đen, Favicon & Slogan (Issue #65)

- **Issue:** #65
- **Nhánh:** `antigravity/warm-stone-editorial`
- **Tệp đã sửa / tạo mới:**
  - `assets/logo-capveyn-mark.svg`, `assets/logo-capveyn.svg`
  - `favicon.ico`, `assets/favicon-32.png`, `assets/favicon-180.png`
  - `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`
  - `i18n.js`
- **Thay đổi chính:**
  - Áp dụng toàn bộ bảng màu **Phương án 3 — Đá Ấm & Biên Tập (Financial Times / The Economist)**:
    - Nền tối: `--bg:#121110`, `--panel:#1b1917`, `--raise:#24211e`, `--ink:#f5f2eb`, nhấn hổ phách `--gold/--acc:#d97742`.
    - Nền sáng: `--bg:#f6f1e7`, `--panel:#fffdf9`, `--raise:#ede5d6`, `--ink:#181615`, nhấn đỏ gạch di sản `--gold/--acc:#9f3a1e`.
  - Sửa triệt để lỗi logo bị tím (do `a:visited` trên `.brand`), khóa cứng **Trắng `#ffffff`** trên nền tối và **Đen `#09090b`** trên nền sáng trên cả 4 trang.
  - Thay thế hoàn toàn `favicon.ico` (quả cầu vàng cũ) bằng **Logo Mê cung Capveyn** đa kích cỡ (`16/32/48px` `.ico`, `32px` & `180px` `.png`, `.svg?v=3`) để tab Google Chrome cập nhật ngay.
  - Đổi slogan song ngữ: **`Đọc vị dòng vốn toàn cầu`** (VI) / **`Decode Global Capital`** (EN), đồng bộ tiêu đề tab động khi chuyển ngôn ngữ.
- **Kiểm tra:**
  - Kiểm tra XML/JS (`node --check`) trên 2 SVG, `i18n.js` và 4 file HTML: 0 lỗi, 0 màu xanh lá `#022d19` sót lại.
  - Kiểm tra trình duyệt thực tế (`1440×900` & `390×844`) trên cả 4 trang ở chế độ Tối & Sáng: logo trắng/đen chuẩn (không tím), favicon HTTP 200, 0 tràn ngang, đã sửa thêm `#lang-btn` không xuống dòng trên desktop.
