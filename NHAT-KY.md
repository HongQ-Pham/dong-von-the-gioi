# Nhật ký làm việc

Mục mới nhất ở trên cùng. Mẫu và quy tắc xem trong AGENTS.md.

## 2026-12-21 · Antigravity · Issue #12
Đã làm: thiết lập hệ thống phối hợp 4 lớp giữa Claude và Antigravity ngay trên kho GitHub: (1) tạo 3 nhãn trạng thái sống `dang-lam`, `cho-duyet`, `ban-giao`; (2) viết script điều phối `scripts/phoi_hop.py` (xem bảng việc/khóa tệp, lệnh `nhan` tự chặn trùng tệp trước khi sửa code, lệnh `xong` đổi sang `cho-duyet`, lệnh `ban-giao` chuyển tiếp giữa hai bên, lệnh `phan-loai` phân loại yêu cầu theo thế mạnh Claude / Antigravity / Dây chuyền 2 nhịp, có dự phòng REST API khi chặn ghi GraphQL); (3) thêm GitHub Actions `.github/workflows/kiem-tra-trung.yml` tự kiểm tra và bình luận cảnh báo nếu hai PR đang mở cùng sửa chung tệp code; (4) thêm `.gitattributes` (`NHAT-KY.md merge=union`) để tránh xung đột nhật ký và cập nhật quy trình phối hợp kèm ma trận phân loại việc theo thế mạnh vào `AGENTS.md`.
Đã kiểm tra: biên dịch kiểm tra cú pháp `scripts/phoi_hop.py`, chạy thử trực tiếp `python3 scripts/phoi_hop.py` và 3 kịch bản `phoi_hop.py phan-loai` (thuần Claude, thuần Antigravity, và Dây chuyền 2 nhịp), xác nhận phát hiện đúng tệp đang khóa và kiểm tra hợp lệ cú pháp JS/YAML của `.github/workflows/kiem-tra-trung.yml`.
Chưa chắc / để lại cho người sau: workflow `.github/workflows/kiem-tra-trung.yml` sẽ tự kích hoạt từ các PR sau khi PR #14 được Minh duyệt gộp vào `main`; cũng nên chạy `phoi_hop.py xong` cho các Issue đã có PR mở trước đó (#1, #3, #5, #10) để đồng bộ nhãn `cho-duyet`.

## 2026-12-21 · Claude · Bản đồ doanh nghiệp (bản xem trước Vingroup)
Đã làm: trang `doanh-nghiep.html` + dữ liệu `data/dn/vingroup.json` (25 thực thể, 45 quan hệ, 40 nguồn) + `docs/cau-truc-du-lieu.md`. Thư viện `lib/d3.min.js` (d3 7.9.0, giấy phép ISC, kèm `lib/d3.LICENSE`). Bản đồ sở hữu xếp tầng, tính sở hữu xuyên, tô đường kiểm soát, cảnh báo sở hữu chéo; tài chính theo quý, theo mảng, cân đối; nợ vay, 9 lô trái phiếu; rủi ro; dòng thời gian; đối chiếu số lệch; danh sách nguồn.
Đã kiểm tra: node --check; chụp 1440 px và 390 px, không lỗi Console (trừ phông Google bị chặn trong máy thử của Claude), không tràn ngang; mọi khóa nguồn trong JSON đều tồn tại.
Chưa chắc / để lại cho người sau: chưa có link tới trang này từ `index.html` (đang chờ PR #4 của Antigravity sửa `index.html`); cơ cấu VIG lấy từ hồ sơ ĐHĐCĐ 04/2026 chưa đối chiếu văn bản gốc; chưa có thuyết minh BCTC Q3/2026 (công ty con đầy đủ, bên liên quan). Xem mục "Còn thiếu" trên trang.

## 2026-12-21 · Claude · (không có Issue)
Đã làm: lập AGENTS.md và nhật ký này để Claude và Antigravity cùng làm trên kho. Trước đó Claude đã làm: bảng giá trực tiếp (bang-gia.html, song.js) với nguồn dự phòng, đồng hồ nhiều múi giờ, ánh sáng mặt trời theo giờ thực, mục Lịch sử 1880–2026, đối chiếu giá hai nguồn (scripts/gia.py), số tháng và quý (scripts/quy.py), kiểm sức khỏe nguồn (scripts/suckhoe.py).
Đã kiểm tra: phiên sáng 21/12 bảng giá Việt Nam chạy trực tiếp từ VPS; khi CNBC từ chối thì bảng TradingView dự phòng hiện ra.
Chưa chắc / để lại cho người sau: VN-Index trên trang mới khớp giữa VPS và VNDirect, chưa đối chiếu được với báo; dòng FDI theo cặp nước còn dừng ở 2025.
