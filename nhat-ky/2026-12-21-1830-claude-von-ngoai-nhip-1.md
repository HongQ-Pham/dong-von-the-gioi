## 2026-12-21 · Claude · Issue #31
Đã làm: thêm `scripts/von_ngoai.py` (ghi `live/von-ngoai.json`) và `data/von-ngoai/lich-chi-so.json` (lịch FTSE, MSCI có nguồn). Thêm một bước vào `update.yml` chạy sau Tổng quan; `data/von-ngoai` thêm vào sparse-checkout.
Đã kiểm tra: chạy script trên bản sao `flows.json`, `tongquan.json` của nhánh `live` lúc 11:10Z ngày 21/12; kiểm hàm đếm chuỗi phiên với 3 trường hợp.
Chưa chắc / để lại cho người sau: tỷ giá trung tâm, liên ngân hàng, OMO, room ngoại chưa có bước lấy số vì máy Claude chưa được mở sbv.gov.vn, vsd.vn; script ghi lý do trong khối `chua_co`. Số khối ngoại lấy từ VNDirect (gộp ba sàn), không phải trực tiếp từ sở. USD/VND, DXY, US10Y lấy từ Yahoo.
