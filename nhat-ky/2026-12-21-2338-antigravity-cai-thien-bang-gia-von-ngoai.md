# Nhật ký nhiệm vụ — Issue #36 & nâng cấp Bảng giá + Vốn ngoại hôm nay

- **Thời gian:** 2026-12-21 23:38 (giờ Việt Nam)
- **AI thực hiện:** Antigravity
- **Nhánh:** `antigravity/cai-thien-bang-gia-von-ngoai`
- **Issue liên quan:** #36 (đóng khi gộp PR), tạo bàn giao #41 cho Claude (nhịp 3 dữ liệu NHNN/ETF/VSDC)
- **Tệp đã sửa:** `bang-gia.html`, `index.html`

## Đã làm
1. **Sửa triệt để lỗi nhãn tỷ giá (Issue #36):**
   - `bang-gia.html`: đổi nhãn phụ của `c:VND=` / `VND=X` trong `PULSE` từ `"Liên ngân hàng"` → `"Thị trường"` và trong danh mục `D` từ `"liên ngân hàng"` → `"giá thị trường"`.
   - `index.html`: đổi nhãn `VND=X` từ `"USD/VND, liên ngân hàng"` → `"USD/VND, giá thị trường"` cho nhất quán toàn trang.
2. **Nâng cấp danh mục theo dõi trên `bang-gia.html`:**
   - Hiển thị số lượng mã đang ghim ngay trên tab `Theo dõi (N)` và tự động cập nhật khi bấm sao.
   - Thêm nút ghim nhanh `#pin-sel` (`★ Đang theo dõi` / `☆ Theo dõi`) trong khung chi tiết `<aside>` (có chừa khoảng cho nút đóng `#x` trên mobile).
3. **Nâng cấp dải "Vốn ngoại hôm nay" (`#vn-strip`) trên `index.html`:**
   - **Biểu đồ cột mini 20 phiên mua/bán ròng** ngay trong ô spotlight (đọc từ `LF.VNM` trong `live/flows.json`, có khóa kiểm tra khớp ngày phiên với `von-ngoai.json` để tuyệt đối không hiển thị cột cũ lệch ngày).
   - **Ngăn mở rộng 4 đợt FTSE (`09/2026 → 09/2027`) & trạng thái MSCI (4 rào cản + link bài công bố gốc)** ngay trong ô `Đợt FTSE kế tiếp`, đọc từ `data/von-ngoai/lich-chi-so.json`.
   - **Lưu trạng thái thu gọn/mở rộng** (`localStorage`) cho cả `#cap-hero` (`heroMin`) và `#vn-strip` (`vnMin`).
   - **Bản tin sáng 1 chạm:** nút **Sao chép** (chép tóm tắt kèm đủ ngày, nguồn, phạm vi `"gộp HOSE, HNX, UPCoM"`, câu `ket_luan` và danh mục `chua_co`) và nút **PNG** (vẽ thẻ tóm tắt 16:9 `1200×675` chuẩn biên tập trên `<canvas>` và tải `von-ngoai-hom-nay-<phien>.png`).
4. **Phối hợp với Claude:**
   - Mở **Issue #41** (`claude`, `ban-giao`) cho nhịp 3 bổ sung nguồn tự động NHNN (`TY_GIA_TRUNG_TAM`, `LS_LIEN_NGAN_HANG`, `OMO`), ETF ngoại (`ETF`) và room ngoại VSDC (`ROOM`) sau khi PR #39 gộp.
   - Giữ **Issue #40** (nút tải CSV tĩnh, link cố định, Cloudflare Web Analytics) chờ PR #39 gộp theo đúng ghi chú của Claude.

## Kiểm tra đã chạy
- `node --check` trên inline script của cả `bang-gia.html` và `index.html`: **PASS** (0 lỗi cú pháp).
- Kiểm tra trình duyệt thật ở **Desktop `1440×900`** và **Mobile `390×844`**:
  - `bang-gia.html`: nhãn `USD/VND` hiển thị `"Thị trường"` / `"giá thị trường"` (0 chỗ còn `"Liên ngân hàng"`), tab `Theo dõi (5)` ↔ `(4)` và `#pin-sel` hoạt động mượt, 0 chồng lấn giữa `#pin-sel` và `#x` trên mobile, 0 lỗi JS.
  - `index.html`: biểu đồ mini hiển thị đúng (và đã thêm khóa khớp ngày phiên sau khi rà ảnh chụp), mở rộng đủ 4 đợt FTSE + 4 rào cản MSCI, nút **Sao chép** chuyển `"Đã chép ✓"`, nút **PNG** xuất tệp `von-ngoai-hom-nay-2026-12-21.png` (625 KB) với 0 lỗi JS; **0 chồng lấn** và **0 tràn ngang** ở cả `1440×900` và `390×844`.
