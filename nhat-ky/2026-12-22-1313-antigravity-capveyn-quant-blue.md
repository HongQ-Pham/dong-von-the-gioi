# 2026-12-22 13:13 — Antigravity — Đồng bộ logo The Signal Grid (Jane Street Blue) & hệ màu Capveyn Quant Blue (Issue #56)

- **Issue:** #56 (Minh chốt Mẫu 02 — The Signal Grid màu Jane Street Blue và yêu cầu đồng bộ toàn bộ hệ màu website theo bảng màu này).
- **Nhánh:** `antigravity/capveyn-quant-blue-theme`.
- **Tệp đã sửa:** `assets/logo-capveyn-mark.svg`, `assets/logo-capveyn.svg`, `i18n.js`, `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`.
- **Thay đổi chính:**
  - **Logo vector mới (`The Signal Grid` — Jane Street Blue):** 3 thanh hình học vuông sắc cạnh + mũi dòng vốn `V` ở lõi, cập nhật đồng bộ làm `favicon`, lockup thương hiệu `Capveyn` (font sans-serif hiện đại), màn hình chờ tải và thanh điều hướng trên cả 4 trang.
  - **Hệ màu Capveyn Quant Blue (2 chế độ đồng bộ):**
    - **Chế độ Đêm (*Midnight Quant*):** nền `#070b12`, bề mặt `#0d1420`, nổi `#131d2e`, chữ trắng băng `#f1f5f9`, màu nhấn `#38bdf8`, tăng `#2dd4bf`, giảm `#f87171`.
    - **Chế độ Sáng (*Swiss Paper*):** nền `#f6f8fc`, thẻ trắng `#ffffff`, chữ xanh navy `#0b1f3a`, màu nhấn `#1d5fd1`, tăng `#0d7a5a`, giảm `#c4322b`.
  - Cập nhật nhãn nút chuyển chế độ trong `i18n.js` thành `☀ Sáng` / `☾ Tối` (`☀ Light` / `☾ Dark`) và `<meta name="theme-color">` tương ứng (`#070b12` / `#f6f8fc`).
- **Kiểm chứng:**
  - Kiểm tra XML 2 tệp SVG + `node --check` trên `i18n.js` và toàn bộ inline script 4 trang: 0 lỗi.
  - Kiểm thử trình duyệt Desktop (`1440×900`) trên cả 4 trang & Mobile (`390×844`): logo `The Signal Grid` + `Capveyn` sắc nét, chuyển chế độ Tối ↔ Sáng đồng bộ chuẩn xác, 0 tràn ngang, 0 lỗi JS.
