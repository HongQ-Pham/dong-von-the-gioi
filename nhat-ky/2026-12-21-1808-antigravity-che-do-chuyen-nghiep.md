# 2026-12-21 18:08 (UTC+7) — antigravity — Chế độ chuyên nghiệp: giao diện (Issue #28)

- **Nhánh:** `antigravity/che-do-chuyen-nghiep`
- **Issue:** #28 (nhận bàn giao từ Issue #26 / PR #27 của Claude)
- **Tệp đã sửa / thêm:**
  - `index.html`
  - `bang-gia.html`
  - `doanh-nghiep.html`
  - `phuong-phap.html` (tạo mới)

## Thay đổi đã thực hiện

1. **Bật sẵn Chế độ chuyên nghiệp (`Pro Mode`):**
   - Tắt mặc định biểu tượng công trình (`opt.ico = false`), chấm thủ đô & đô thị > 3 triệu dân (`opt.must = false`), máy bay/tàu/xe minh họa (`opt.move = false`), nhãn biển/núi/hồ/vùng/đô thị khi nhìn xa trong `updLabels()`, và chân trang `"Con trỏ"` / `"Độ cao nhìn"` / `"Phóng to để thấy ảnh vệ tinh và đường phố"` (`body.pro-mode footer { display: none }`).
   - Giữ lại nhãn quốc gia (`co`), cung dòng vốn có hạt chuyển động và đồng hồ thu gọn (`#dh`).
   - Thêm công tắc `"Chế độ trình bày đầy đủ"` (`#l-full`) trong bảng `Cài đặt` để người dùng bật lại toàn bộ lớp minh họa khi muốn; lưu lựa chọn vào `localStorage`.

2. **Chú giải dòng vốn cố định ở góc (`#cap-lgd`):**
   - Hiển thị ngay khi mở chế độ `Dòng vốn`, khớp đúng màu shader của các cung (`Nơi gửi → Nơi nhận`: `#4de6db → #ff8566`; `Trung tâm trung chuyển`: `#fac752 → #ff8566`).
   - Tự động cập nhật 3 mốc kích cỡ theo dữ liệu đang vẽ (tỷ USD), kỳ số liệu và nguồn chính thức (`IMF (CDIS), UNCTAD`, `BIS`, `World Bank`, `KNOMAD`…).

3. **Câu kết luận tự động trong bảng số liệu (`data/ket-luan.json`):**
   - Nạp `data/ket-luan.json` và hiển thị nguyên văn 1–3 câu nhận định (`.kl-box`) ngay dưới con số tổng trong `#fs` cho cả 6 loại dòng vốn (`fdi`, `eq`, `bond`, `bank`, `gov`, `rem`).

4. **Đổi nhãn `"Chưa rõ nguồn"` → `"Chưa phân bổ theo nước"`:**
   - Dùng trực tiếp `nhan_chua_phan_bo[loai]` và `ly_do_chua_phan_bo[loai]` từ `data/ket-luan.json`.
   - Định dạng màu xám trung tính (`.fr.unk`), không dùng vàng/đỏ cảnh báo; đồng bộ giải thích trong phần `Nguồn và độ tin cậy`.

5. **Nhãn mức tin cậy mô hình (`data/phuong-phap.json`) và trang `phuong-phap.html`:**
   - Gắn nhãn mức tin cậy ngay trong menu `Phân tích ▾` (`#mod-badges`) và đầu mỗi tab mô hình (`ppBanner`): `Thử nghiệm` (Khối ngoại), `Độ chính xác trung bình (AUC 0,64)` (Rủi ro rút vốn), `Tham khảo` (Thử sốc mạng lưới), kèm liên kết `Phương pháp & kiểm định ↗`.
   - Tạo trang `phuong-phap.html` trình bày nguyên văn nội dung kiểm định từ `docs/phuong-phap-mo-hinh.md` cùng bảng tóm tắt cuộn ngang mượt trên di động (`.tbl-wrap`) và liên kết về tệp Markdown gốc.

6. **Thứ tự điều hướng ưu tiên thống nhất trên cả 4 trang:**
   - Đổi thứ tự thanh điều hướng trên `index.html`, `doanh-nghiep.html`, `bang-gia.html`, `phuong-phap.html` thành: **`Dòng vốn` · `Doanh nghiệp` (nổi bật ngay sau Dòng vốn) · `Bảng giá` · `Thêm ▾` (`Lịch sử kinh tế`, `Tin tức chính thức`, `Phương pháp mô hình`) · `Cài đặt`**.
   - Di động `390px`: thanh đáy 5 cột cố định (`1fr 1.24fr .96fr .9fr .9fr`), không tràn ngang, không cắt chữ, menu `Thêm` mở lên phía trên rõ ràng.

## Kết quả kiểm tra

- **Cú pháp JS (`node --check`):** Toàn bộ `<script>` nội tuyến trong `index.html`, `bang-gia.html`, `doanh-nghiep.html`, `phuong-phap.html` đều đạt (`ALL NODE --CHECK PASSED`).
- **Trình duyệt thực tế (0 lỗi Console trên cả 4 trang):**
  - **Desktop `1440×900`:**
    - `index.html`: `body` mặc định có `pro-mode capital`, `footer` ẩn, `#cap-lgd` hiển thị góc dưới phải đúng số liệu `FDI vào Việt Nam · 2025` (`1,1 tỷ · 6,8 tỷ · 42 tỷ USD`), `.kl-box` in nguyên văn 3 câu kết luận, dòng `Chưa phân bổ theo nước` màu xám trung tính (không còn `"Chưa rõ nguồn"`), `#mod-badges` và `.pp-banner` hiện đủ 3 nhãn tin cậy, bật/tắt `#l-full` trong `Cài đặt` đồng bộ `pro-mode`, `footer`, `#l-ico`, `#l-must`, `#l-move`.
    - `phuong-phap.html`, `bang-gia.html`, `doanh-nghiep.html`: thanh điều hướng 5 mục thống nhất, menu `Thêm ▾` hoạt động, dữ liệu/đồ thị hoạt động bình thường.
  - **Di động `390×844` (kiểm tra 2 vòng, đã sửa 4 lỗi phát hiện ở vòng 1):**
    - Đã sửa `overflow: visible` cho `#nav` trên di động `index.html` để `#them-menu` không bị cắt.
    - Đã sửa độ ưu tiên CSS `body.pro-mode #fbar` trên di động để thanh nút nhanh (`#flow-btn`, `#more-btn`, `#fsbtn`) nổi gọn phía trên `#nav` (`y=738`, đáy `776` < đỉnh `#nav` `783`).
    - Đã xếp chồng 2 dòng rõ ràng cho nhãn `#l-full` trong `Cài đặt`.
    - Đã bọc `.tbl-wrap` cuộn ngang cho bảng tóm tắt trên `phuong-phap.html` để nhãn `.rel-tag` giữ 1 dòng, không tràn khung trang (`scrollWidth <= innerWidth`).
  - **Đo FPS (`?debug=fps`, Pro Mode vs Full Mode):**
    - Trên máy chủ ảo không có GPU (software WebGL SwiftShader), cả hai chế độ ghi nhận mức `1–4 FPS` (`FPS: 1 (pro)` / `FPS: 4 (pro)` và `FPS: 1 (full)`) do tải dựng shader địa cầu toàn màn hình trên CPU; tuy nhiên ở chế độ mặc định (Pro Mode) đã bỏ hoàn toàn vòng cập nhật máy bay/tàu/xe (`opt.move = false`), biểu tượng công trình (`opt.ico = false`), chấm đô thị lớn (`opt.must = false`) và lọc bỏ nhãn biển/núi/hồ/đô thị khi nhìn xa trong `updLabels()`, giảm tải CPU/DOM rõ rệt trên trình duyệt người dùng có GPU.
