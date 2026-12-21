# 2026-12-21 15:07 — Antigravity — Trang chủ dòng vốn toàn màn hình, điều hướng 6 mục và ô tìm kiếm kiểu Google (Issue #23)

- **Issue**: #23 (Nhịp 2, nối tiếp PR #22 của Claude)
- **Nhánh**: `antigravity/trang-chu-dong-von`
- **Tệp đã sửa**: `index.html`, `bang-gia.html`, `doanh-nghiep.html`

## Đã làm

1. **Trang chủ địa cầu mở vào là dòng vốn toàn màn hình (`index.html`)**:
   - Lần đầu vào trang (chưa có `diacau.opt` trong `localStorage`), tự động bật `opt.cap = true`, `opt.tq = false`, `opt.live = false`, khung camera mặc định nhìn về châu Á – Việt Nam (`lon: 96, lat: 21, d: 2.7`) với các đường dòng vốn FDI chảy rực rỡ toàn màn hình.
   - Thu gọn sẵn bảng số liệu `#flow` và ẩn dải chỉ số `#ks` để địa cầu chiếm trọn khung hình; giữ lại nút nổi góc dưới trái **`Hiện bảng số liệu`** (kèm nhãn ngữ cảnh `Việt Nam · FDI`), menu **`Phân tích ▾`** (`Tổng quan vĩ mô`, `Thị trường hằng ngày`, `Kinh tế thế giới`, `Mô hình rủi ro` — không xóa tính năng cũ) và nút **`Toàn màn hình`** dùng Fullscreen API (phím tắt `F`).
   - Nếu người dùng chủ động tắt lớp dòng vốn (nút `Tắt lớp dòng vốn trên địa cầu` trong `#flow` hoặc phím `Esc`) hoặc lưu chế độ khác, lựa chọn được giữ nguyên trong `localStorage` cho lần tải sau.
   - Cập nhật `shTo()` để địa cầu căn giữa hoàn toàn theo khung hình mới khi không mở ngăn phụ.

2. **Thanh điều hướng 6 mục cố định, thống nhất thứ tự ở cả 3 trang (`index.html`, `bang-gia.html`, `doanh-nghiep.html`)**:
   - Đúng thứ tự có biểu tượng và chữ rõ ràng: **Dòng vốn · Bảng giá · Doanh nghiệp · Lịch sử · Tin tức · Cài đặt**, tô sáng mục đang đứng bằng vạch vàng và nền nổi.
   - Trên màn hình `1440 px`: thanh kính mờ cố định phía trên (`54 px`).
   - Trên màn hình `390 px`: thanh cố định phía dưới cùng với lưới 6 cột tỷ lệ (`1fr .98fr 1.32fr .92fr .86fr .92fr`) giúp hiển thị trọn vẹn cả 6 nhãn (kể cả `Doanh nghiệp`) mà không cắt chữ hay tràn ngang.

3. **Ô tìm kiếm kiểu Google dùng chung `tim-kiem.js` trên cả 3 trang**:
   - Thanh bo tròn (`border-radius: 999px`) nổi ở giữa phía trên, có kính lúp bên trái, nút xóa `×` và gợi ý phím `/` bên phải.
   - Kết nối `TimKiem.tai()`, `TimKiem.tim(cau, {gioi_han: 8})`, `TimKiem.goi_y()` khi ô còn trống, nhóm kết quả thả xuống theo `nhom` (`Trang và tính năng`, `Doanh nghiệp`, `Công ty liên quan`, `Người trong hồ sơ`, `Mã giá`, `Quốc gia`, `Thành phố`) và điều khiển bàn phím `↑`, `↓`, `Enter`, `/`, `Esc`.
   - Trên `index.html`: hỗ trợ `TimKiem.mo(kq, {dia, lenh})` cùng định tuyến URL hash `#dia=lon,lat,zoom` và `#lenh=dong-von|lich-su|tin-tuc|mo-hinh|thi-truong|kinh-te|tong-quan|cai-dat` (khi mở từ trang khác và sự kiện `hashchange`), đồng thời giữ khả năng tìm tọa độ và địa danh tự nhiên.
   - Trên `bang-gia.html`: kết hợp `TimKiem` với tìm mã cổ phiếu trực tiếp từ VPS / danh mục `D` & `NV` (chọn mã giá ngay tại chỗ không tải lại trang, giữ nguyên toàn bộ cơ chế giá trực tiếp và nguồn dự phòng `song.js` / TradingView / số 30 phút).
   - Trên `doanh-nghiep.html`: giữ nguyên `dn.js` không sửa tệp ngoài khóa; chuyển bộ lọc nút trong sơ đồ `#fq` xuống ngay tiêu đề mục `Bản đồ quan hệ` và dùng capture-phase `/` cho ô tìm kiếm toàn trang `#gq`.

## Đã kiểm

- `node --check` trên toàn bộ khối `<script>` nội tuyến của `index.html`, `bang-gia.html`, `doanh-nghiep.html` cùng `tim-kiem.js`, `song.js`, `dn.js`: **đạt (0 lỗi)**.
- Kiểm tra trình duyệt thực trên `1440×900` và `390×844` cho cả 3 trang qua máy chủ cục bộ:
  - **0 lỗi JavaScript Console** trên cả 3 trang ở cả hai kích thước màn hình.
  - `index.html` phiên sạch mở vào có ngay `body.capital` không có `flow-open`, nút `Hiện bảng số liệu` đóng/mở `#flow` trơn tru, tắt dòng vốn qua `#cap-off` và tải lại vẫn giữ trạng thái tắt, tìm kiếm rỗng hiện `TimKiem.goi_y()`, gõ `"vin"` hiện theo nhóm, gõ `"ha noi"` + `Enter` bay tới Hà Nội và mở `#info`, `#lenh=lich-su` và `#dia=105.854,21.028,7` hoạt động đúng.
  - `bang-gia.html` nguồn giá trực tiếp (`VPS`, `CNBC`, `Binance`) và bảng tình trạng nguồn `#ngu` hoạt động tốt không bị cắt; tìm `"fpt"` hiện đủ nhóm `Mã giá`, `Doanh nghiệp`, `Công ty liên quan`; mobile `390×844` không tràn ngang, 6 nhãn thanh đáy hiển thị đầy đủ.
  - `doanh-nghiep.html` sơ đồ D3 (140 nút/đường) và bộ lọc cục bộ `#fq` giữ nguyên, tìm kiếm toàn trang `#gq` hiện đúng nhóm theo `tim-kiem.js`; mobile `390×844` không tràn ngang.
  - *Lưu ý môi trường sandbox*: trong trình duyệt headless dùng phần mềm WebGL (không có GPU phần cứng và chặn `page.evaluate`), không thể đo trực tiếp con số FPS bằng `requestAnimationFrame`; `bang-gia.html` và `doanh-nghiep.html` tải và phản hồi dưới `1–2 giây`. Đề xuất Minh kiểm tra thêm cảm giác xoay địa cầu thực tế trên máy có GPU sau khi gộp PR.

## Việc tiếp theo

- Minh duyệt và gộp PR của Issue #23.
- Sau khi gộp, kiểm tra trực tiếp trên trang thật `https://hongq-pham.github.io/dong-von-the-gioi/` trên máy tính và điện thoại.
