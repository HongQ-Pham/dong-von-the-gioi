# Nhật ký nhiệm vụ — Issue #43: Bảng màu Đen đá núi lửa & Chế độ Giấy ngà biên tập

- **Thời gian:** 2026-12-22 00:03 (giờ Việt Nam)
- **AI thực hiện:** Antigravity
- **Nhánh:** `antigravity/bang-mau-obsidian-ivory`
- **Issue liên quan:** #43
- **Tệp đã sửa:** `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`

## Đã làm
1. **Chuyển toàn bộ 4 trang sang nền mặc định Đen đá núi lửa (*Obsidian Private Wealth*):**
   - Nền chính `#090b0f` (than đá núi lửa ấm, thay cho xanh dương `#06101f` dễ trùng phong cách dashboard crypto), bề mặt thẻ `#11151d` / `#181d27`, viền mảnh tông đá ngà `rgba(235,225,206,.12)`, chữ trắng ngà `#f2ede4` giảm chói mắt, vàng đồng cổ `#d9b061`, xanh ngọc `#43cf9f` và đỏ san hô `#ee7c68`.
   - Đồng bộ `meta[name=theme-color]`, dấu ấn SVG thương hiệu, nền WebGL clear color (`0x090b0f`) và thẻ xuất ảnh PNG 16:9 (`vnExportPng`) trên `index.html`.
   - Trên nền trung tính ấm này, đại dương xanh của Quả địa cầu 3D cùng các cung dòng vốn phát sáng trở thành điểm màu lạnh nổi bật nhất ở trung tâm màn hình.
2. **Bổ sung Chế độ Giấy ngà biên tập (*Editorial Ivory* — ban ngày) trên `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`:**
   - Nền giấy ngà ấm `#f6f1e7` (lấy cảm hứng ấn phẩm tài chính *Financial Times* / *The Economist*), thẻ trắng bông `#fffdf8`, chữ mực than `#171b24`, điểm nhấn đỏ rượu vang `#9b2c3b` đạt độ tương phản cao, xanh rừng `#0f7b5b` và đỏ son `#b8372c`.
   - Thêm nút chuyển nhanh `#theme-btn` (`☀ Giấy ngà` / `☾ Đá núi lửa`) trên thanh điều hướng Desktop và mục `#theme-m` trong menu `Thêm` cho Mobile (giữ nguyên thanh 5 mục dưới cùng).
   - Đồng bộ trạng thái qua `localStorage` (`dv_theme`) kèm script chống nhấp nháy (anti-FOUC) trong `<head>`, tự cập nhật màu biểu đồ LightweightCharts trên `bang-gia.html` và màu chữ/viền sơ đồ sở hữu SVG trên `doanh-nghiep.html`.

## Kiểm tra đã chạy
- `node --check` trên toàn bộ inline `<script>` của cả 4 trang (`index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html`): **PASS**.
- Kiểm tra trình duyệt thật ở **Desktop `1440×900`** và **Mobile `390×844`**:
  - `index.html`: hiển thị mặc định Đen đá núi lửa `#090b0f` / `#f2ede4`, 0 lỗi JS, 0 tràn ngang.
  - `doanh-nghiep.html` → `bang-gia.html` → `phuong-phap.html`: bật `☀ Giấy ngà` giữ nguyên trạng thái `data-theme="ivory"` xuyên trang không nhấp nháy, tắt quay lại Đen đá núi lửa chuẩn xác, **0 lỗi JS**, **0 tràn ngang**.
  - Mobile `390×844` (`doanh-nghiep.html`): mở menu `Thêm` → bấm `☀ Chế độ Giấy ngà` chuyển mượt sang giao diện giấy ngà biên tập, đã rà soát ảnh chụp thực tế (0 lỗi JS, 0 tràn ngang).
