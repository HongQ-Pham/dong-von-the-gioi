# Nhật ký làm việc

Mục mới nhất ở trên cùng. Mẫu và quy tắc xem trong AGENTS.md.

## 2026-12-21 · Antigravity · Issue #1
Đã làm: kiểm tra trực quan địa cầu tại `http://localhost:8000/` (`python3 -m http.server 8000`) mà không sửa code; lưu 8 ảnh chụp màn hình trong `docs/kiem-tra/` (`desktop-tong-quan.png`, `anh-sang-05h.png` đến `anh-sang-08h.png`, `mobile-390px-tong-quan.png`, `mobile-390px-cai-dat.png`, `mobile-390px-dia-cau.png`).
Đã kiểm tra:
- Xoay và phóng to/thu nhỏ (12.105 km ↔ 6.383 km): phản hồi trơn tru, không treo; tuy nhiên khi kéo chuột xoay địa cầu bị bôi đen chọn chữ trên toàn bộ giao diện và nhãn địa danh (thiếu `user-select: none`).
- Ánh sáng lúc 05:00 → 08:00 (thanh "Xem thử ánh sáng lúc khác trong ngày"): chuyển dần mượt và đúng hướng mặt trời mọc từ Đông sang Tây (05:00 Nhật Bản/Úc sáng, Việt Nam tối có đèn thành phố; 06:00 Đài Loan/Thượng Hải/Singapore sáng; 07:00 Việt Nam/Thái Lan sáng; 08:00 lan sang Đông Ấn Độ/Bangladesh; góc nghiêng đường ranh giới ngày–đêm phù hợp mùa đông 21/12).
- Đồng hồ góc dưới phải (1440×900): nằm gọn phía trên thanh trạng thái đáy (~1–2 px), không che chữ hay nút giao diện nào (kể cả khi mở Cài đặt hoặc Lịch sử), chỉ nằm trên nền địa cầu.
- Di động 390 px (390×844): không bị cuộn ngang toàn trang, ngăn Cài đặt gọn vừa khung ngang; phát hiện các lỗi: (1) thanh điều hướng đáy rộng 516 px trên màn 390 px làm khuất 2 mục "Lịch sử" và "Cài đặt" sang phải mà không có gợi ý cuộn ngang; (2) thanh chỉ số trên cùng bị cắt chữ thẻ "Đồng USD (DXY" ở mép phải; (3) khi mở ngăn Tổng quan, dòng cuối "Cán cân thương mại..." bị mép trên thanh điều hướng đáy cắt nửa dòng.
- Console: phát sinh lỗi `404` cho `/favicon.ico`; một số thẻ lãi suất trên bản đồ (Nhật Bản, Hàn Quốc, Việt Nam, Khu vực euro) hơi chồng lên tên quốc gia ở góc nhìn rộng.
Chưa chắc / để lại cho người sau: kiểm tra này chạy trên máy ảo Linux từ xa của Antigravity (không phải máy vật lý có GPU của Minh) và trình duyệt kiểm thử chặn chạy script đo `requestAnimationFrame` nên chưa có số FPS thực tế; cần Minh đo lại FPS và kiểm chứng tải tile ảnh chi tiết (`/tex/t/`, `/tex/n/`) cùng `data/nam.json` trên máy thật (do proxy môi trường kiểm thử chặn các request sau đó với mã 403, không đi tới `http.server`).

## 2026-12-21 · Claude · (không có Issue)
Đã làm: lập AGENTS.md và nhật ký này để Claude và Antigravity cùng làm trên kho. Trước đó Claude đã làm: bảng giá trực tiếp (bang-gia.html, song.js) với nguồn dự phòng, đồng hồ nhiều múi giờ, ánh sáng mặt trời theo giờ thực, mục Lịch sử 1880–2026, đối chiếu giá hai nguồn (scripts/gia.py), số tháng và quý (scripts/quy.py), kiểm sức khỏe nguồn (scripts/suckhoe.py).
Đã kiểm tra: phiên sáng 21/12 bảng giá Việt Nam chạy trực tiếp từ VPS; khi CNBC từ chối thì bảng TradingView dự phòng hiện ra.
Chưa chắc / để lại cho người sau: VN-Index trên trang mới khớp giữa VPS và VNDirect, chưa đối chiếu được với báo; dòng FDI theo cặp nước còn dừng ở 2025.
