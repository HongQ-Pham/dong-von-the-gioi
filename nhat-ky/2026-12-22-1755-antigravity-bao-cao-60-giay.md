# 2026-12-22 17:55 — Antigravity — Báo cáo trong 60 giây: Sankey dòng tiền, thác nước lợi nhuận, chuỗi sở hữu động (Issue #59)

- **Issue:** #59 (`[BÀN GIAO]` từ Claude)
- **Nhánh:** `antigravity/bao-cao-60-giay`
- **Tệp đã sửa:**
  - `doanh-nghiep.html`: thêm liên kết `60 giây` trên `#secnav`, nút `▶ Báo cáo trong 60 giây` đầu hồ sơ, khung `#tom-tat-60s` và toàn bộ CSS đồng bộ bảng màu Warm Stone & Editorial (Tối/Sáng), hỗ trợ `prefers-reduced-motion` và màn hình 390px.
  - `dn.js`: dựng chế độ **Báo cáo trong 60 giây** gồm 5 cảnh tự chạy (60s chia đều), thanh tiến độ từng cảnh, nút dừng/chạy, tua Trước/Sau, phím mũi tên và chế độ Xem tĩnh:
    1. **Ba con số**: Doanh thu thuần, Lợi nhuận sau thuế (kèm phần Cổ đông công ty mẹ), Dòng tiền kinh doanh với hiệu ứng đếm số, mũi tên biến động và chấm nguồn bấm được.
    2. **Tiền đến & đi (Sankey SVG + D3)**: Tiền đầu kỳ + các dòng tiền vào → Quỹ tiền hợp nhất → Tiền đi đâu + Tiền cuối kỳ; kèm bảng chi tiết cấu phần (`chi_tiet`) bấm được theo từng dòng (nhãn đặt ngoài thanh để không tràn ở 390px).
    3. **Thác nước lợi nhuận (Waterfall SVG + D3)**: hỗ trợ đầy đủ `Lợi nhuận khác`, `Tài chính, liên doanh liên kết`, bước ngân hàng và cột kết `Lợi nhuận sau thuế`, kèm biên lợi nhuận ròng, cổ đông công ty mẹ và danh sách bậc gọn trên mobile.
    4. **Ai sở hữu**: 3 lớp hiện tuần tự (Tính xuyên cuối cùng → Cổ đông trực tiếp → Công ty con & liên kết).
    5. **Điều cần để ý**: tổng hợp `rui_ro`, `no_vay` (đáo hạn trái phiếu) và `doi_chieu` lệch nguồn.
    - Hồ sơ chưa có `luu_chuyen_tien` / `thac_nuoc` tự động ẩn cảnh tương ứng.
  - `tools/i18n/ui.tsv`, `i18n/en.json`: bổ sung 46 chuỗi song ngữ VI/EN và dựng lại gói `i18n/en.json`.
- **Kiểm tra:**
  - `node --check dn.js`: 0 lỗi.
  - Kiểm tra trình duyệt thực tế trên `?ma=VIC` (đủ 5 cảnh: `372.499` / `43.665` / `156.529`, Sankey `378.433` tỷ + chi tiết Kinh doanh `+415.086` / `−205.695`, Thác nước 7 bậc khép `43.665` tỷ biên `11,7%`), `?ma=FPT` (ẩn mượt còn 3 cảnh), chế độ Sáng/Tối, Xem tĩnh, VI/EN và Mobile `390×844` (0 tràn ngang).
