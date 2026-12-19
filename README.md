# Dòng vốn thế giới

Địa cầu 3D: giá thị trường và dòng vốn ngoại, tự cập nhật 30 phút một lần bằng GitHub Actions. Trang tĩnh, không cần máy chủ.

- `index.html`, `data/`, `tex/`, `hd/`, `st/`: trang web.
- `scripts/update.py`: lấy số mới (chỉ dùng thư viện chuẩn của Python).
- `.github/workflows/update.yml`: chạy phút 7 và 37 mỗi giờ, ghi `market.json`, `flows.json` vào nhánh `live`. Trang đọc nhánh đó.

## Bật lần đầu
1. Settings → Pages → Deploy from a branch → `main`, `/ (root)`.
2. Tab Actions → "Cập nhật 30 phút" → Run workflow.

## Số liệu
Giá: Yahoo Finance (điểm cuối không chính thức, có thể đổi hoặc chặn bất cứ lúc nào). Dòng vốn theo ngày: VNDirect (khối ngoại ở HOSE, HNX, UPCoM), TWSE (Đài Loan), HKEX (Stock Connect chiều nam). Theo tuần: Bộ Tài chính Nhật Bản. FDI, tín dụng, nợ giữa các nước là số theo quý hoặc năm nên không đổi hằng ngày.

Nguồn nào lỗi thì trang giữ số cũ kèm giờ của số đó, không điền số đoán.

## Giấy phép dữ liệu
Ảnh Sentinel-2 cloudless 2024 © EOX, CC BY-NC-SA 4.0: **không dùng cho mục đích thương mại**. Đường phố © OpenStreetMap contributors, ODbL. Đèn đêm: Earth Observation Group, Colorado School of Mines. Bản đồ nền: Natural Earth. Các nguồn khác ghi trong mục "Lớp bản đồ" của trang.
