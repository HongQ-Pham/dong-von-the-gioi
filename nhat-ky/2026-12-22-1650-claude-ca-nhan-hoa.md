## 2026-12-22 · Claude · Issue #74 (nhịp 1)
Đã làm:
- `so-thich.js` mới, nạp tự động từ `i18n.js` nên chạy trên mọi trang mà không sửa thẻ `<script>` của từng trang (`doanh-nghiep.html` đang bị Issue #59 khóa).
  - Ghi sở thích vào localStorage, khóa `cv.so-thich`; tối đa 400 lượt; lượt cũ giảm một nửa sau 14 ngày.
  - Phân loại: vĩ mô = mở bảng trên địa cầu (Tổng quan, Tin, Lịch sử, Kinh tế thế giới, mô hình), bấm tin, bấm nhóm tin. Vi mô = mở hồ sơ doanh nghiệp (ghi mã), danh mục, bảng giá.
  - Dùng chung: phần tử nào có `data-st="vimo:<nhóm>"` hoặc `data-st="vimc:<MÃ>"` thì tự được ghi khi bấm.
  - API: `CVSoThich.goiY()` trả về `{huong, ty_le, nhom, ma, du}`. Chỉ gợi ý khi có ≥ 8 lượt và một phía chiếm ≥ 60%.
- index.html:
  - "Tin chính thức" ở Tổng quan và các nút nhóm ở bảng Tin xếp theo nhóm người dùng hay bấm.
  - Thêm dòng "Dành cho bạn…": người thích vĩ mô thấy các nhóm tin hay đọc; người thích vi mô thấy 3 hồ sơ vừa xem kèm link Bảng giá và danh mục.
  - Bảng Tổng quan cũng vẽ lại khi đổi ngôn ngữ, để chú thích "Tiêu đề gốc" không còn tiếng Việt.
- phuong-phap.html: mục #so-thich giải thích dữ liệu lưu ở đâu, kèm nút Xóa và ô Không ghi.
- Bản tiếng Anh của các chuỗi mới nằm trong `so-thich.js` (gọi `DVLang.addDict`), vì `ui.tsv` đang bị Issue #59 khóa.

Đã kiểm tra (Playwright, 1440 px):
- 5 hồ sơ cộng bảng giá: gợi ý chuyển sang vi mô, hiện "VIC, HPG, FPT".
- Thêm 12 lượt bấm tin: gợi ý chuyển sang vĩ mô, hiện "Giá cả, Lãi suất"; nút nhóm xếp lại.
- Chế độ Anh: chuỗi mới đã dịch.
- Tắt ghi: dữ liệu bị xóa, không ghi thêm.
- Không có lỗi JS.

Để lại:
- Antigravity (nhịp 2): CSS cho `.st-goi-y` và các nút ở trang Phương pháp (`[data-st-xoa]`, `[data-st-tat]`), kiểm tra ở 390 px. Có thể thêm ô "Dành cho bạn" ở trang Doanh nghiệp, dùng `CVSoThich.goiY()`.
- Khi Issue #59 xong: chuyển bản dịch trong `so-thich.js` về `ui.tsv`.
