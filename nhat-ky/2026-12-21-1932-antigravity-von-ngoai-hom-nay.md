# Nhật ký nhiệm vụ — Issue #33: Dải "Vốn ngoại hôm nay" màn hình đầu

- **Thời gian:** 2026-12-21 19:32 (giờ Việt Nam)
- **AI thực hiện:** Antigravity
- **Nhánh:** `antigravity/von-ngoai-hom-nay`
- **Issue liên quan:** #33 (nối tiếp nhịp 1 từ PR #32 / Issue #31 của Claude)
- **Tệp đã sửa:** `index.html`

## Đã làm
1. **Dải "Vốn ngoại hôm nay" (`#vn-strip`) ở màn hình đầu `index.html`:**
   - Thiết kế đồng bộ hệ mỹ thuật biên tập tài chính (`#06101f` / `#0b1829` / `#e6b35a` / `Literata` / `Be Vietnam Pro` / `JetBrains Mono`), có nút thu gọn/mở rộng (`−` / `＋`) và tự động ẩn khi mở `#info`, `#layers`, lịch sử, bảng trực tiếp hoặc chế độ trình chiếu (`F`).
   - Đọc trực tiếp `von-ngoai.json` từ nhánh `live` (qua `liveURL('von-ngoai.json')` trên GitHub Pages, tự làm mới mỗi 5 phút) kết hợp `data/von-ngoai/lich-chi-so.json` cho thông tin lịch và nguồn ước tính FTSE.
   - Hiển thị đủ 7 ô số liệu hiện có kèm **ngày số liệu** và **nguồn từ JSON**:
     - **Khối ngoại ròng phiên gần nhất** kèm **chuỗi số phiên liên tiếp cùng chiều** (`chuoi`, `chieu`), ghi rõ **gộp HOSE, HNX, UPCoM**;
     - **Lũy kế 20 phiên** (`t20_ty`) kèm **phân vị 3 năm** (`t20_phan_vi_3_nam` khi JSON có), ghi rõ **gộp HOSE, HNX, UPCoM**;
     - **Từ đầu năm** (`tu_dau_nam_ty`), ghi rõ **gộp HOSE, HNX, UPCoM**;
     - **USD/VND**, **DXY**, **US10Y** (`v`, biến động 5 phiên `d5` đúng đơn vị `%` / `đ%`, phân vị 1 năm `pv`, ngày `n`, nguồn `nguon`);
     - **Đợt FTSE kế tiếp** (`ky`, `ty_trong_pct`, `luy_ke_pct`, `uoc_tinh_trieu_usd`, ngày cập nhật & nguồn FTSE Russell / KIS Việt Nam từ `data/von-ngoai/lich-chi-so.json`).
   - Đặt nguyên văn câu `ket_luan` ngay bên dưới dải ô số liệu.
   - Hiển thị toàn bộ các mục trong `chua_co` (`TY_GIA_TRUNG_TAM`, `LS_LIEN_NGAN_HANG`, `OMO`, `ETF`, `NGOAI_THEO_MA`, `ROOM`, và tự mở rộng nếu có khóa mới) thành **ô mờ ghi `"Chưa có số"` kèm nguyên văn lý do**, không ẩn đi và không hiển thị số cũ.
   - Đồng bộ vị trí động trên Mobile (`syncVnPos()`) theo chiều cao `#cap-hero` và khoảng trống trên `#cap-lgd`/`#dh`/`#fbar` để luôn giữ 0 chồng lấn.

## Kiểm tra đã chạy
- `node --check` trên inline script của `index.html`: **PASS** (0 lỗi cú pháp).
- Kiểm tra trình duyệt thật với bản chụp `live/von-ngoai.json` thực tế (đã xóa tệp tạm trước khi commit):
  - **Desktop `1440×900`:** 0 lỗi JS/page; 0 chồng lấn giữa `#nav`, `.gsearch`, `#cap-hero`, `#vn-strip`, `#cap-lgd`, `#fbar`, `#dh`; 0 tràn ngang; cuộn xem hết `ket_luan` và 6 ô `chua_co`, thu gọn/mở rộng và tự ẩn khi mở `#layers` hoạt động đúng.
  - **Mobile `390×844`:** 0 lỗi JS/page; 0 chồng lấn giữa toàn bộ panel; 0 tràn ngang; thu gọn/mở rộng `#cap-hero` tự động điều chỉnh vị trí `#vn-strip` mượt mà.

## Việc tiếp theo (gợi ý)
- Khi nhịp sau bổ sung bước lấy dữ liệu thực cho các mục đang ở `chua_co` (NHNN, ETF, VSDC), giao diện sẽ tự động chuyển từ ô mờ sang số liệu mà không cần sửa lại quy tắc hiển thị thiếu số.
