# 2026-12-22 14:28 — Antigravity — Logo Mê cung đơn sắc & Hệ màu Xanh lá đậm #022d19 toàn trang (Issue #63)

- **Issue:** #63 (tách sạch từ `main` `905c330`, không đụng các tệp dữ liệu/i18n/OCR của Claude ở Issue #9 & PR #60).
- **Nhánh:** `antigravity/logo-me-cung-xanh-la-dam`.
- **Tệp đã sửa:** `assets/logo-capveyn-mark.svg`, `assets/logo-capveyn.svg`, `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`.
- **Thay đổi chính:**
  - **Logo Mê cung đơn sắc (`The Capital Labyrinth`):**
    - `assets/logo-capveyn-mark.svg`: mê cung trắng tinh khiết `#ffffff` trên nền tròn bo góc `#022d19` (đúng sắc xanh ảnh mẫu của Minh) làm `favicon`.
    - `assets/logo-capveyn.svg`: bản lockup ngang đen tuyền `#0b0f0d` trên nền trắng `#ffffff`.
    - Inline SVG trên cả 4 trang dùng `stroke="currentColor"`: tự động hiển thị **Trắng trên nền tối** và **Đen trên nền trắng** theo lựa chọn chế độ của người dùng.
  - **Hệ màu Xanh lá đậm `#022d19` đồng bộ toàn bộ 4 trang** (loại bỏ hoàn toàn sắc xanh dương nhạt):
    - **Chế độ Tối (*Heritage Deep Forest*):** nền `#021f11`, bề mặt & thanh điều hướng `#022d19`, nổi `#063b22`, chữ & logo trắng `#f4f8f6`, điểm nhấn `#2ec282`.
    - **Chế độ Sáng (*Crisp White & `#022d19`*):** nền `#f6f9f7`, bề mặt `#ffffff`, chữ & logo đen tuyền `#0b0f0d`, màu nhấn `#022d19`.
    - Bổ sung nút chuyển **☀ Sáng / ☾ Tối** (`#theme-btn`) lên cả trang chủ `index.html`, đồng bộ `localStorage.dv_theme` xuyên suốt cả 4 trang.
- **Kiểm chứng:**
  - Kiểm tra XML 2 tệp SVG & `node --check` trên toàn bộ inline script 4 trang: 0 lỗi.
  - Kiểm thử trình duyệt Desktop (`1440×900`) và Mobile (`390×844`) trên cả 4 trang: logo Mê cung đơn sắc tự đổi Trắng ↔ Đen chuẩn xác, chuyển chế độ Tối ↔ Sáng đồng bộ cả 4 trang, 0 tràn ngang, 0 lỗi JS.
