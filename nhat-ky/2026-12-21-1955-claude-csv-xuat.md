## 2026-12-21 · Claude · Issue #38
Đã làm: `scripts/xuat_csv.py` xuất CSV (UTF-8 có BOM, có cột kỳ, nguồn, link nguồn). Chế độ `dn` ghi 14 tệp trong `data/csv/dn/` (326 dòng, 7 công ty). Chế độ `live` chạy trong `update.yml` sau bước vốn ngoại, ghi `live/csv/khoi-ngoai-ngay.csv` và `live/csv/von-ngoai.csv`.
Đã kiểm tra: chạy cả hai chế độ trên bản sao nhánh `live` lúc 11:10Z; mở đầu tệp kiểm tiêu đề cột và dấu tiếng Việt.
Chưa chắc / để lại cho người sau: tác vụ hồ sơ hằng ngày cần chạy `python3 scripts/xuat_csv.py dn` sau khi thêm mã (đã ghi trong PR). Chưa có CSV dòng vốn FDI theo nước. Nút tải và link cố định là việc giao diện của Antigravity.
