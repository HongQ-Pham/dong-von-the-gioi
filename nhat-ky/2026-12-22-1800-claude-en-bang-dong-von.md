## 2026-12-22 · Claude · Bảng Dòng vốn ở chế độ tiếng Anh
Đã làm:
- Bảng Dòng vốn trên index (các tab Dòng vốn, Địa phương, Ai đầu tư, Ngành, Vĩ mô) gần như chưa dịch: quét 40 nước được 1.676 câu tiếng Việt. Lần rà ở PR #58 chỉ đọc trang lúc mới mở, không bấm vào từng tab.
- Gói mới `i18n/en-dong-von.json`, dựng từ `tools/i18n/dong-von.tsv` và `tools/i18n/mau_dong_von.py`. Nằm trong PACKS, tải ngay khi vào chế độ EN. Làm gói riêng vì `ui.tsv` và `en.json` đang bị Issue #59 khóa.
- `i18n.js`:
  - Thêm khóa `pat_dau`: mẫu được đặt lên đầu danh sách, để mẫu neo (^…$) chạy trước mẫu chung của en.json. Trước đây mẫu chung đổi chuỗi trước, làm mẫu riêng không khớp.
  - Chuỗi mà sau khi bỏ tên riêng đã biết không còn dấu thì giữ nguyên.
- `tools/i18n/dia-danh.tsv` (trước đây trống): 695 địa danh lấy từ `data/places.json` và `data/local_cn.json`. Tên Việt Nam viết không dấu, tên nước ngoài giữ nguyên.

Đã kiểm tra (Playwright, chế độ EN, máy tự đặt nước và tab):
- 40 nước × 5 tab, cộng cả chiều vốn ra, cộng cả thế giới: 0 câu thiếu.
- Toàn bộ khoảng 250 nước và vùng lãnh thổ: 0 câu thiếu.
- `DVLang.missing` = 0 trên 6 trang. Không có lỗi JS.

Chưa chắc:
- Mô tả dự án AidData giữ nguyên tiếng Anh của nguồn, chỉ dịch phần trạng thái.
- Chưa có bước CI tự quét bảng này, vì cần trình duyệt. Cách quét: chép index.html, chèn `window.__C={setC:c=>{capC=c},draw:()=>capDraw(),cap:v=>setCap(v),opt:()=>opt,ix:()=>Object.keys(IX)}` ngay sau dòng `for(const b of $('fv').children)…`, rồi lặp qua nước × `opt.cv` và đọc `DVLang.missing`.
