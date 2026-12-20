# Dòng vốn thế giới

Địa cầu 3D: giá thị trường và dòng vốn ngoại, tự cập nhật 30 phút một lần bằng GitHub Actions. Trang tĩnh, không cần máy chủ.

- `index.html`, `data/`, `tex/`, `hd/`, `st/`: trang web.
- `bang-gia.html`, `song.js`: bảng giá chạy trực tiếp. Trình duyệt người xem nối thẳng tới VPS (Việt Nam, 3 giây), CNBC (thế giới, 5 giây), Binance hoặc Coinbase (tiền mã hóa, tức thời); biểu đồ lấy từ VNDirect, CNBC, Binance và vẽ bằng Lightweight Charts™ của TradingView (Apache 2.0). Dự phòng: CafeF, gold-api.com, Coinbase, Kraken, bảng nhúng TradingView; mỗi phút đối chiếu chéo một lần. Đây là điểm cuối không chính thức, có thể đổi bất cứ lúc nào.
- `scripts/suckhoe.py`: thử từng nguồn mỗi 30 phút; hỏng 3 lượt liền thì mở Issue, sống lại thì đóng.
- `scripts/update.py`: lấy số mới (chỉ dùng thư viện chuẩn của Python).
- `.github/workflows/update.yml`: chạy phút 7 và 37 mỗi giờ, ghi vào nhánh `live`. Trang đọc nhánh đó.
- `scripts/gia.py`: đối chiếu từng giá Yahoo với CNBC, lấy giá Việt Nam từ VNDirect, Vietcombank, PNJ. Hai bên lệch thì dùng CNBC và ghi rõ ở `x`.
- `scripts/quy.py`: số tháng và quý của IMF, BIS (`quy.json`).
- `scripts/so_nam.py`, `scripts/sukien.txt`: số theo năm 1880 đến nay và sự kiện (`data/nam.json`), chạy ngày 3 và 18 hằng tháng.

## Bật lần đầu
1. Settings → Pages → Deploy from a branch → `main`, `/ (root)`.
2. Tab Actions → "Cập nhật 30 phút" → Run workflow.

## Số liệu
Giá: Yahoo Finance và CNBC (điểm cuối không chính thức, có thể đổi hoặc chặn bất cứ lúc nào). Dòng vốn theo ngày: VNDirect (khối ngoại ở HOSE, HNX, UPCoM), TWSE (Đài Loan), HKEX (Stock Connect chiều nam). Theo tuần: Bộ Tài chính Nhật Bản. FDI, tín dụng, nợ giữa các nước là số theo quý hoặc năm nên không đổi hằng ngày.

Nguồn nào lỗi thì trang giữ số cũ kèm giờ của số đó, không điền số đoán.

Số theo năm, thứ tự ưu tiên: Ngân hàng Thế giới, IMF WEO, Global Macro Database. Khủng hoảng: Global Macro Database. Giá hàng hóa: World Bank Pink Sheet. Lãi suất chính sách: BIS.

## Giấy phép dữ liệu
Ảnh Sentinel-2 cloudless 2024 © EOX, CC BY-NC-SA 4.0: **không dùng cho mục đích thương mại**. Đường phố © OpenStreetMap contributors, ODbL. Đèn đêm: Earth Observation Group, Colorado School of Mines. Bản đồ nền: Natural Earth. Các nguồn khác ghi trong mục "Lớp bản đồ" của trang.
