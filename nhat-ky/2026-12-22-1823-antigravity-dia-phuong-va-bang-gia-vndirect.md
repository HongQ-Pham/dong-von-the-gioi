# 2026-12-22 18:23 — Antigravity — Mặc định Dòng vốn · Địa phương & Bảng giá kiểu VNDirect DBOARD (Issue #85)

- **Issue:** #85 (và bàn giao Shift Left dữ liệu `song.js` sang Claude ở **Issue #86**)
- **Nhánh:** `antigravity/dia-phuong-mac-dinh-va-bang-gia-vndirect`
- **Tệp đã sửa:**
  - `index.html`: đặt mặc định chế độ **Dòng vốn · Địa phương** (`opt.cap = true`, `opt.cv = 'd'`, kèm migration `cvDef = 2` một lần cho khách quay lại), tự động hướng mượt về Việt Nam (`flyTo(107.2, 16.4, 1.42)`), cập nhật nhãn `#flow-ctx` (`Việt Nam · Địa phương`); khách vẫn tắt hoặc đổi chế độ bất kỳ lúc nào trong bảng Dòng vốn.
  - `bang-gia.html`: nâng cấp bố cục **VNDirect DBOARD** toàn màn hình trên bảng màu Warm Stone & Editorial (Tối/Sáng) và 5 màu chuẩn sàn VN:
    - Dải 4 thẻ chỉ số trên cùng (`VN-INDEX`, `VN30`, `HNX-INDEX`, `UPCOM`) với biểu đồ intraday SVG, đường tham chiếu vàng đứt nét, KLGD/GTGD, độ rộng thị trường (`▲ / ■ / ▼`), kèm bảng mini chỉ số thế giới bên phải (`S&P 500`, `Nasdaq`, `Vàng`, `Bitcoin`).
    - Bảng cổ phiếu VN 2 tầng tiêu đề (`tab = 'v'`, mặc định `VN30`): `Mã` (ghim trái đục nền), `TC`, `Trần`, `Sàn`, `Tổng KL`, `Bên mua` (3 bước giá + KL tô màu theo giá), `Khớp lệnh` nổi bật (`Giá`, `KL`, nút đổi `◀ % / +/- ▶`), `Bên bán` (3 bước giá + KL), `Giá` (`Cao`, `TB`, `Thấp`), `ĐTNN` (`Mua`, `Bán` — sẵn sàng đọc `kv`, `avg`, `fB`, `fS` khi Claude bổ sung ở Issue #86).
    - Bấm bất kỳ mã hoặc chỉ số nào mở ngăn biểu đồ chi tiết trượt bên phải; bấm `✕` hoặc `Esc` để đóng.
- **Kiểm tra:**
  - `node --check` trên toàn bộ script của `index.html` và `bang-gia.html`: 0 lỗi.
  - Kiểm tra trình duyệt thực tế (`1440×900` & `390×844`) ở Tối/Sáng & VI/EN: trang chủ bật sẵn `Việt Nam · Địa phương` và tắt/bật lại mượt; bảng giá hiển thị đủ 4 thẻ chỉ số + bảng 2 tầng VNDirect, nút `◀ % / +/- ▶` đổi mượt, mở/đóng ngăn biểu đồ mượt, 0 tràn ngang trên mobile.
