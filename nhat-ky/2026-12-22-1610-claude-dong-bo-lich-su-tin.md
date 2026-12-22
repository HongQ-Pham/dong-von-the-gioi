## 2026-12-22 · Claude · Đồng bộ ngôn ngữ phần Lịch sử và Tin tức
Đã làm:
- Lịch sử (index.html, bảng `modH`): ở chế độ tiếng Anh gần như chưa dịch gì. PR #58 trước đây chỉ kiểm tra trang chính, không mở bảng này.
  - Dịch 137 sự kiện trong `data/nam.json` vào tệp mới `tools/i18n/du-lieu.tsv` (gói `i18n/en-du-lieu.json`, tải khi cần).
  - Thêm khoảng 95 câu giao diện vào `ui.tsv` và khoảng 40 mẫu câu có số vào `mau.py`: dân số, điện/người, IMF cho vay, "năm trước", "▲ điểm", giá hàng hóa, kỳ số liệu.
  - Thêm mẫu "Nước: sự kiện" cho trường hợp sự kiện có dấu hai chấm.
  - `i18n.js`: tên riêng nước ngoài có dấu (Côte d'Ivoire…) được giữ nguyên, không bị coi là tiếng Việt.
- Tin tức (`nRow`):
  - Chế độ tiếng Việt chỉ hiện tên tiếng Việt. Tin chưa có mẫu thì hiện "Thông cáo về <nhóm>". Tiêu đề gốc tiếng Anh chuyển vào chú thích khi rê chuột.
  - Chế độ tiếng Anh hiện tiêu đề gốc. Tin có tiêu đề gốc tiếng Việt (Cục Thống kê) thì hiện "Release on <group>".
  - Đổi ngôn ngữ thì bảng Tin tức và bảng Lịch sử tự vẽ lại; trước đây chữ của ngôn ngữ cũ còn sót lại.
- Thay tên cũ "Dòng vốn thế giới" còn sót ở ô tìm kiếm (3 trang), ảnh chia sẻ vốn ngoại và tiêu đề tab khi đổi ngôn ngữ bằng Capveyn.
- Chặn tái phát: `dung.py --chat` báo lỗi khi `data/nam.json` có sự kiện chưa có bản tiếng Anh. CI `kiem-tra-dn.yml` chạy thêm khi `data/nam.json` hoặc `scripts/sukien.txt` đổi.

Đã kiểm tra (Playwright, 1440 px):
- Lịch sử ở chế độ tiếng Anh, quét đủ 147 năm (1880–2026) và 30 nước × 10 năm: còn 0 câu chưa dịch, chỉ còn tên riêng.
- Tin tức: chế độ Việt còn 0 tiêu đề tiếng Anh. Chuyển Việt → Anh còn 0 chữ Việt. Chuyển Anh → Việt còn 0 chữ Anh.
- Chế độ tiếng Anh: `DVLang.missing` = 0 ở index, bang-gia, doanh-nghiep (danh mục, VIC, FPT), phuong-phap.
- Không có lỗi JS.

Chưa chắc:
- Bản dịch các mẫu câu tự động (VD "previous year 3.5%") là dịch theo khuôn, chưa có người bản ngữ đọc lại.
- Lịch sử có dòng "▲ 231.193.276 điểm" ở một nước: có thể là lỗi chọn đơn vị trong `cmp()`, chưa sửa.
