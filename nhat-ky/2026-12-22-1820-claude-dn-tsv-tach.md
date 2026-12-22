## 2026-12-22 · Claude · Chặn xung đột ở các PR hồ sơ (Shift Left)
Vì sao: mọi PR hồ sơ đều thêm dòng vào cuối `tools/i18n/dn.tsv` và dựng lại `i18n/dn/_chung.json` (một dòng duy nhất). Vì vậy hai PR hồ sơ bất kỳ đều xung đột; PR #80 là một ví dụ.

Đã làm:
- Tách `tools/i18n/dn.tsv`: chuỗi chỉ dùng ở một hồ sơ chuyển sang `tools/i18n/dn/<tệp>.tsv` (60 tệp). `dn.tsv` chỉ giữ chuỗi dùng ở nhiều hồ sơ hoặc trong danh-sach.json (395 dòng).
- `trich_dn.py`: báo chuỗi thiếu kèm tệp cần ghi. Chuỗi của một công ty trong danh-sach.json cũng về tệp riêng của công ty đó.
- `dung.py`:
  - Tra từ điển trong mọi tệp, để hồ sơ mới dùng lại được chuỗi đã dịch ở hồ sơ khác.
  - Gói đầu ra ghi mỗi chuỗi một dòng, xếp theo khóa, để git tự gộp được.
  - `_chung.json` chỉ lấy từ `dn.tsv`, nên thêm hồ sơ mới không làm đổi tệp này.
- `tach_dn.py` (mới): chạy được nhiều lần liền, dùng khi gộp nhánh cũ còn thêm dòng vào `dn.tsv`.
- `kiem-tra-dn.yml`: thông báo lỗi chỉ đúng tệp cần ghi.
- `dong-von.tsv`: thêm 3 chuỗi bảng FTSE trên trang chủ. Trước đây các chuỗi này chỉ được dịch nhờ `_chung.json` chứa chuỗi của hồ sơ SHB.
- Sửa hướng dẫn của tác vụ chạy mỗi giờ: ghi bản dịch vào tệp riêng, xử lý xung đột theo cách mới, và tự kiểm tra trước khi đẩy.

Đã kiểm tra trước khi đẩy:
- 60 gói hồ sơ và gói danh mục cho ra từ điển y hệt trước khi tách. `_chung.json` thu từ 3.188 xuống 346 chuỗi.
- Giả lập hai nhánh, mỗi nhánh thêm chuỗi vào một hồ sơ khác nhau rồi gộp: không xung đột. Dựng lại sau khi gộp không đổi gì.
- Giả lập gộp một nhánh kiểu cũ (bản PR #80 trước khi gộp): giữ dòng hai bên, chạy `tach_dn.py` rồi `dung.py`, còn 0 chuỗi thiếu.
- `dung.py --chat` và `trich_dn.py`: 0 chuỗi thiếu. `kiem_tra_dn.py`: 0 lỗi.
- Playwright chế độ EN, 60 hồ sơ cộng index, danh mục, bang-gia, phuong-phap: không có chữ sót mới. GEX, SBT, DPM còn vài nhãn do `dn.js` tự ghép, đã có từ trước, thuộc Issue #72.

Còn lại:
- Gói `i18n/dn/danh-sach.json` vẫn đổi theo mỗi PR. Nay mỗi chuỗi một dòng nên thường tự gộp được, nhưng nếu hai chuỗi mới đứng sát nhau khi xếp thứ tự thì vẫn có thể xung đột. Khi đó chạy lại `dung.py`.
