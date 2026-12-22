# 2026-12-22 12:53 — Antigravity — Danh mục doanh nghiệp toàn HOSE, độ phủ hồ sơ & sửa tràn ngang 390px (Issue #53, #51)

- **Issue:** #53 (bàn giao từ Claude) và #51 (tràn ngang 390px trên `doanh-nghiep.html`).
- **Nhánh:** `antigravity/danh-muc-doanh-nghiep-hose`.
- **Tệp đã sửa:** `doanh-nghiep.html`, `dn.js`, `i18n.js` (không đụng `data/dn/*.json` hay `tools/dn/*`).
- **Thay đổi chính:**
  - **Trang danh mục toàn HOSE** (`doanh-nghiep.html` khi không có `?ma=`): hiển thị bảng đầy đủ 101 doanh nghiệp từ `data/dn/danh-sach.json` gồm mã, tên (kèm nhãn `Tên tạm` nếu `ten_tam: true`), ngành, rổ (`VN30` / `Top 100`), trạng thái (`Đầy đủ` / `Đang thu thập`), bộ lọc theo trạng thái, rổ, ngành và ô tìm nhanh; hỗ trợ cả **Obsidian / Giấy ngà** và **VI / EN**.
  - **Thanh độ phủ sống (`Đã có X/Y hồ sơ`):** lấy từ `data/chat-luong-dn.json` (`do_phu.co_ho_so` / `do_phu.tong`) nếu có, tự lùi về đếm trực tiếp từ `danh-sach.json`; thay câu cố định trong `dn.js` và gắn link `← Danh mục toàn HOSE` trên đầu mỗi hồ sơ.
  - **Độ mới số liệu sở hữu:** đọc `data/chat-luong-dn.json` (`ho_so.<MÃ>.so_huu_moi_nhat`, `tai_chinh_moi_nhat`), hiển thị `"Số liệu sở hữu tại dd/mm/yyyy"` trên đầu hồ sơ và tô màu cảnh báo nếu cũ hơn 1 năm.
  - **Sửa tràn ngang 390px (Issue #51):** đặt `html, body { overflow-x: clip; max-width: 100% }`, `#gnav { width: 100%; max-width: 100vw; overflow: hidden }` và `#gnav .nav-items { flex: 1 1 0; min-width: 0 }` ở khổ `<= 760px`, đồng thời cho chip nguồn trong `.kpi` tự xuống dòng gọn ở 390px.
- **Kiểm chứng:**
  - `node --check` trên `dn.js`, `i18n.js` và inline script của `doanh-nghiep.html`: 0 lỗi.
  - Kiểm thử trình duyệt Desktop (`1440×900`): danh mục 30/101 hồ sơ (30%), lọc `Đầy đủ` (30), `Đang thu thập` (71), tìm `HDB`, chuyển `VI ↔ EN` đều chuẩn xác.
  - Kiểm thử trình duyệt Mobile (`390×844`) trên trang danh mục và 5 hồ sơ `HDB`, `TCB`, `VCB`, `ACB`, `HPG`: 0 tràn ngang, 0 lỗi JS.
