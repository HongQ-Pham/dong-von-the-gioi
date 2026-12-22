## 2026-12-22 · Claude · Issue #41
Đã làm:
- Tìm ra vì sao room ngoại (PR #70) không bao giờ có số trên trang. Log bước "Vốn ngoại" của update.yml (lượt 09:35 UTC 22/12) báo `room ngoại lỗi: [Errno 2] No such file or directory: 'data/dn/danh-sach.json'`. Nguyên nhân: workflow chỉ lấy một phần mã nguồn (sparse checkout) và phần đó không có `data/dn`.
- `.github/workflows/update.yml`: thêm `data/dn` vào sparse checkout. Thêm `room-ngoai` vào danh sách tệp cũ lấy lại từ nhánh `live`, để `can_lay()` không hỏi lại HOSE ở mọi lượt 30 phút.

Đã kiểm tra:
- YAML vẫn đọc được.
- Lỗi trên là lỗi thiếu tệp, xảy ra trước khi gọi HOSE.

Chưa chắc:
- api.hsx.vn có trả lời máy chủ GitHub đặt ở Mỹ không: chưa kiểm được, vì môi trường làm việc này chặn host đó. Lượt chạy đầu sau khi gộp sẽ cho biết. Nếu bị chặn, khóa ROOM trong `chua_co` sẽ ghi lý do mới.
- ETF ngoại (Fubon, VanEck VNM, Diamond) và nhóm NHNN: chưa làm. Môi trường này chặn vaneck.com, fubon.com, dragoncapital.com.vn. sbv.gov.vn chặn truy cập tự động (403). Không viết bộ lấy số khi chưa xem được cấu trúc trang gốc.
