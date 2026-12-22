## 2026-12-22 · Claude · CI quét chế độ tiếng Anh (Shift Left)
Vì sao: lỗi ở chế độ tiếng Anh tới nay đều do người phát hiện sau khi đã gộp. Lần gần nhất, commit 4d9e18f trong dn.js đổi định dạng số làm hồ sơ nào cũng sót 10–20 chuỗi; PR #89 sửa lỗi này.
Làm:
- `tools/i18n/quet_en.js` (Playwright): mở index, danh mục, phuong-phap và mọi hồ sơ ở ?lang=en, đọc `DVLang.missing`, bắt lỗi JS.
- `tools/i18n/quet_en_bo_qua.txt`: danh sách ngoại lệ, hiện để trống.
- `.github/workflows/kiem-tra-en.yml`: chạy cho mọi PR sửa *.js, *.html, i18n/, tools/i18n/, data/dn/.
Thử trên máy:
- Trên main hiện tại: 60/63 trang báo lỗi. Đúng là lỗi PR #89 sửa.
- Ghép thêm PR #89: 0/63 trang lỗi.
- Thời gian khoảng 2 phút, chạy 4 trang song song.
Giới hạn: các bảng phải bấm mới mở (Lịch sử, Tin tức, Dòng vốn) chưa được quét; bang-gia không quét vì giá trực tiếp.
