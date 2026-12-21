# 2026-12-21 18:51 (UTC+7) — antigravity — Nâng tầm mỹ thuật & ấn tượng 3 giây đầu (Issue #30)

- **Nhánh:** `antigravity/nang-tam-my-thuat-an-tuong`
- **Issue:** #30
- **Tệp đã sửa / thêm:**
  - `assets/og-dong-von.png` (tạo mới — ảnh bìa chia sẻ 1200×630)
  - `index.html`
  - `doanh-nghiep.html`
  - `bang-gia.html`
  - `phuong-phap.html`

## Thay đổi đã thực hiện

### Nhóm 1 — Ấn tượng 3 giây đầu & Chuyển động
1. **Thẻ tiêu đề biên tập nổi (`#cap-hero`) trên `index.html`:**
   - Hiển thị ngay khi mở trang ở góc trên trái (không đè lên ô tìm kiếm giữa màn hình): tiêu đề serif `Literata` (tên nước), con số chủ đạo (`269,5 tỷ USD`), câu nhận định tự động nguyên văn từ `data/ket-luan.json`, công tắc chiều `Vào` / `Ra`, 6 nút chuyển nhanh loại dòng vốn (`FDI · Cổ phiếu · Trái phiếu · Ngân hàng · Chính phủ · Kiều hối`), nút thu gọn `−` / `＋` và nút `Xem bảng số liệu & nguồn →`.
   - Tự động ẩn khi mở ngăn kéo (`#flow`, `#mod`, `#live`, `#layers`, `#info`) và vẫn hiện gọn trong Chế độ trình chiếu.
2. **Đạo diễn mở màn & chuyển động mượt (`index.html`):**
   - Nâng cấp `#load` thành màn hình mở màn thương hiệu (monogram địa cầu vàng champagne, tiêu đề serif, thanh sáng mờ, tự làm mờ `loadDone()`), kết hợp camera lướt nhẹ vào Việt Nam khi mở phiên mới (tôn trọng `prefers-reduced-motion`).
   - Chuyển các ngăn kéo `#flow`, `#mod`, `#live`, `#layers` sang hiệu ứng trượt mượt (`transform + opacity`) và cập nhật `paneEl()` theo lớp trạng thái để camera tự dịch tâm mượt mà.

### Nhóm 2 — Thống nhất ngôn ngữ thiết kế "Financial Editorial" & Mỹ thuật 4 trang
3. **Thống nhất Design System trên cả 4 trang (`index.html`, `doanh-nghiep.html`, `bang-gia.html`, `phuong-phap.html`):**
   - Đồng nhất nền xanh đêm sâu `#06101f` (radial studio vignette), sắc nhấn vàng champagne duy nhất `#e6b35a`, màu lên/xuống `#4cd4a9` / `#f2876e`, và bộ 3 font đồng nhất: `Literata` (biên tập & tiêu đề) · `Be Vietnam Pro` (giao diện) · `JetBrains Mono` (số liệu).
   - Cân lại tỷ lệ 5 cột thanh đáy di động `390px` (`.94fr 1.38fr .92fr .88fr .88fr`) trên cả 4 trang để nhãn `Doanh nghiệp` hiển thị trọn vẹn không bị cắt dấu `...`.
4. **Mỹ thuật địa cầu & nhãn bản đồ (`index.html`):**
   - Nền WebGL trong suốt hòa vào gradient xanh đêm sâu, làm dịu ánh loá `#flare`.
   - Tinh chỉnh nhãn quốc gia `.lb.co` kiểu cartography thanh mảnh (in hoa giãn chữ, không bóng đen dày), tô vàng nhãn nước đang chọn (`.lb.co.sel`), thêm vòng sáng định vị êm (`#target-ring`) tại quốc gia đang chọn.
5. **Tối ưu đầu trang & đồ thị (`doanh-nghiep.html`):**
   - Gộp ô tìm kiếm `.gsearch` và mục lục `.secnav` thành 1 hàng ngang gọn (`53px`) trên màn hình lớn, rút gọn khoảng trống phần đầu hồ sơ giúp **Bản đồ quan hệ sở hữu** xuất hiện ngay trong khung nhìn đầu tiên, và thêm quầng sáng vàng nhẹ cho nút đang chọn.
6. **Dải nhịp đập thị trường (*Market Pulse Strip*, `#pulse`) trên `bang-gia.html`:**
   - 5 thẻ KPI trực tiếp ngay đầu trang (`VN-Index`, `USD / VND`, `Vàng thế giới`, `Dầu Brent`, `Mỹ 10 năm`) kèm mini-sparkline SVG thật (nạp từ `market.json` và `Song.nen(..., '1M')`), bấm từng thẻ mở thẳng biểu đồ chi tiết bên phải; di động cuộn ngang mượt không tràn khung.

### Nhóm 3 — Bản sắc chia sẻ & Chế độ trình chiếu
7. **Ảnh bìa chia sẻ `assets/og-dong-von.png` (1200×630):**
   - Thiết kế ảnh bìa phong cách tạp chí tài chính và gắn đủ thẻ `og:image`, `twitter:card="summary_large_image"` trên cả 4 trang.
8. **Chế độ trình chiếu sạch khi Toàn màn hình (`F` / `#fsbtn`) trên `index.html`:**
   - Ẩn mượt thanh điều hướng & ô tìm kiếm (`body.fs-present`), đẩy `#cap-hero` gọn lên góc trên trái (`y=18px`), hiện nút `Thoát trình chiếu (Esc)` góc trên phải; hoạt động ổn định cả khi trình duyệt cho phép Fullscreen gốc lẫn khi chạy trong khung nhúng.

## Kết quả kiểm tra

- **Cú pháp JS (`node --check`):** Toàn bộ `<script>` của `index.html`, `doanh-nghiep.html`, `bang-gia.html`, `phuong-phap.html` đều đạt (`ALL NODE --CHECK PASSED`).
- **Trình duyệt thực tế (Desktop `1440×900` & Mobile `390×844` — 0 lỗi Console trên cả 4 trang):**
  - `index.html` (1440×900): `#cap-hero` (`x=18..374`) cách `.gsearch` (`x=450..990`) đúng `76px`; đổi loại `FDI ↔ Ngân hàng` cập nhật đúng số liệu + nhận định + chú giải; thu gọn/mở rộng, mở/đóng `#flow`, bật/tắt Chế độ trình chiếu (`fs-present`, `#fs-exit`, `#cap-hero` về `y=18`) hoạt động trơn tru.
  - `doanh-nghiep.html` (1440×900): `<header class="top">` gọn `53px` trên 1 hàng duy nhất, `#ban-do` bắt đầu từ `y=421px` ngay trong khung nhìn đầu.
  - `bang-gia.html` (1440×900): cả 5 thẻ `#pulse` hiển thị đầy đủ giá thật (`VN-Index 1.643,33`, `USD/VND 26.045`, `Vàng 3.643,22`, `Dầu Brent 87,80`, `Mỹ 10 năm 4,979%`) và sparkline SVG hợp lệ (0 lỗi Console sau khi sửa cú pháp đường vẽ dự phòng).
  - `phuong-phap.html` (1440×900 & 390×844): đồng bộ bảng màu `#06101f` + `Literata`, bảng cuộn ngang gọn không tràn khung.
  - Mobile `390×844`: 0 tràn ngang trên cả 4 trang; `#cap-hero`, `#cap-lgd`, `#fbar`, `#nav` trên `index.html` xếp tầng cân đối, chữ `Doanh nghiệp` hiển thị đầy đủ không cắt chữ.
