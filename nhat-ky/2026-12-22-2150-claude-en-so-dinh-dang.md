## 2026-12-22 · Claude · Bản tiếng Anh của hồ sơ sau bản cập nhật định dạng số (Issue #62, #72)
Vì sao: commit 4d9e18f (Issue #62, #72) đổi `dn.js` để định dạng số và kỳ kiểu Anh (`fmtNote`, `fmtKy`) TRƯỚC khi chuỗi tới bộ dịch. Ví dụ "+3,5%; 5.000 tỷ" thành "+3.5%; 5,000 tỷ". Từ điển giữ khóa tiếng Việt gốc, nên không khớp nữa. Kết quả: hồ sơ nào cũng sót 10 đến 20 ghi chú tiếng Việt ở chế độ Anh (FPT, VIC, 10 hồ sơ của PR #84...). Báo cáo 60 giây (Issue #59) cũng thêm vài nhãn chưa có bản dịch.

Đã sửa (chỉ ở phía bộ dịch, không sửa `dn.js`):
- `i18n.js`:
  - Lập thêm chỉ mục theo dạng đã định dạng (`dnForm`, chép đúng các phép thay của `fmtKy` + `fmtNumStr`), nên khóa gốc vẫn khớp.
  - Tách được "X (Y (Z))".
  - Mẫu `pat_dau` dịch xong cả câu thì dừng, để mẫu chung không đổi dấu số thêm lần nữa.
  - `$=1` giữ nguyên nhóm số đã đổi sẵn.
- `ui.tsv`: thêm nút và nhãn của Báo cáo 60 giây.
- `mau.py`: thêm mẫu cho câu "... for <tên> in the latest disclosed period." và "<nhãn> by quarter".
- `mau_dong_von.py`: thêm mẫu cho "Cổ đông công ty mẹ: N tỷ đồng", "Tiền cuối kỳ: N tỷ đồng" và "<mảng>, 9T/2026".

Kiểm tra:
- Playwright chế độ EN trên 70 hồ sơ (gồm cả nhánh PR #84) và trên index, danh mục, phuong-phap: 0 chuỗi sót.
- So sánh 9.444 chuỗi dữ liệu với bản trên main: chỉ 2 chuỗi đổi, cả hai đều tốt hơn ("9T/2026" thành "9M/2026"); không chuỗi nào tệ đi.

Còn lại:
- bang-gia.html còn 9 tên công ty tiếng Việt. Lỗi này có từ trước trên main và chưa sửa ở đây.
- Nếu Antigravity đổi `fmtKy` hay `fmtNumStr` trong `dn.js`, phải đổi `dnForm` trong `i18n.js` theo. Hai bên đã có ghi chú.
