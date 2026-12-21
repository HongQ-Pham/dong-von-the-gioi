# Nhật ký làm việc

Mục mới nhất ở trên cùng. Mẫu và quy tắc xem trong AGENTS.md.

## 2026-12-21 · Antigravity · Issue #3
Đã làm: sửa 3 lỗi phát hiện từ Issue #1 trong `index.html` và thêm `favicon.ico` ở thư mục gốc: (1) thêm `user-select: none` cho địa cầu/nhãn/đồng hồ/thanh điều hướng/dải chỉ số và chặn tạo vùng chọn văn bản khi kéo chuột xoay trên canvas; (2) sửa hiển thị di động ≤ 760 px (390 px): nút thanh điều hướng đáy `70px` để lộ mục kế tiếp kèm nút gợi ý cuộn ngang `›` (`#nav-more`, tự ẩn khi tới cuối), làm mờ mềm mép cuộn ngang của dải chỉ số `#ks` (`mask-image`), chỉnh khoảng cách/đệm đáy ngăn `Tổng quan` để 7 dấu hiệu hiển thị trọn vẹn; (3) tạo `favicon.ico` biểu tượng địa cầu và thêm `<link rel="icon" href="favicon.ico">` vào `index.html`.
Đã kiểm tra: tách phần `<script>` trong `index.html` chạy `node --check` đạt; kiểm tra trên trình duyệt ở cả `1440×900` (kéo xoay địa cầu không còn bôi đen chữ, hết lỗi `404` cho `/favicon.ico`, `#nav-more` ẩn đúng) và `390×844` (dải chỉ số mờ mép mượt, 7 dòng ngăn `Tổng quan` hiển thị đủ không bị cắt dở, bấm `›` cuộn sang thấy `Lịch sử` & `Cài đặt` rồi tự ẩn, mở `Cài đặt` gọn trong khung).
Chưa chắc / để lại cho người sau: chưa kiểm thử thao tác vuốt cảm ứng trực tiếp trên điện thoại thật (mới thử trên trình duyệt 390×844); các lỗi nhỏ khác chưa thuộc Issue #3 (như vài thẻ lãi suất hơi chồng tên nước ở góc nhìn rộng) vẫn để tách riêng nếu Minh muốn chỉnh sau.

## 2026-12-21 · Claude · (không có Issue)
Đã làm: lập AGENTS.md và nhật ký này để Claude và Antigravity cùng làm trên kho. Trước đó Claude đã làm: bảng giá trực tiếp (bang-gia.html, song.js) với nguồn dự phòng, đồng hồ nhiều múi giờ, ánh sáng mặt trời theo giờ thực, mục Lịch sử 1880–2026, đối chiếu giá hai nguồn (scripts/gia.py), số tháng và quý (scripts/quy.py), kiểm sức khỏe nguồn (scripts/suckhoe.py).
Đã kiểm tra: phiên sáng 21/12 bảng giá Việt Nam chạy trực tiếp từ VPS; khi CNBC từ chối thì bảng TradingView dự phòng hiện ra.
Chưa chắc / để lại cho người sau: VN-Index trên trang mới khớp giữa VPS và VNDirect, chưa đối chiếu được với báo; dòng FDI theo cặp nước còn dừng ở 2025.
