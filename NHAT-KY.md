# Nhật ký làm việc

Mục mới nhất ở trên cùng. Mẫu và quy tắc xem trong AGENTS.md.

## 2026-12-21 · Claude · Hồ sơ doanh nghiệp: ACB, BID, CTG
Đã làm: thêm 3 hồ sơ ngân hàng VN30: `data/dn/acb.json` (15 nguồn), `bidv.json` (14 nguồn), `vietinbank.json` (16 nguồn), kèm script `tools/dn/dn_acb.py`, `dn_bid.py`, `dn_ctg.py`; cập nhật `danh-sach.json`.
Đã kiểm tra: dnlib kiểm tra khóa nguồn; node --check dn.js; mở 3 trang ở 1440 px và 390 px bằng Playwright, không lỗi JavaScript, không tràn ngang (chỉ phông Google bị chặn ở máy thử); cộng lại LNTT các quý khớp số 9 tháng.
Chưa chắc / để lại cho người sau: phần lớn số Q3/2026 lấy từ báo chí và công ty chứng khoán, chưa đối chiếu BCTC gốc. Nhóm Âu Lạc tại ACB: 9,59% hay 7,39%, chưa rõ. NHNN tại BIDV dùng 76,73% (nhiều báo ghi 80,99% theo vốn cũ). Ban lãnh đạo VietinBank và cổ đông nhỏ của CTG chưa có danh sách mới. Bố cục bản đồ: khi hai hàng cổ đông đều có nút ở giữa thì đường nối đi xuyên qua nút dưới (ACB: bà Đặng Ngọc Lan qua Nhóm Âu Lạc; CTG: NHNN qua MUFG), dễ hiểu nhầm; nên sửa trong `dn.js` ở một việc riêng.

## 2026-12-21 · Claude · Bản đồ doanh nghiệp: khuôn chung và đợt 1 VN30
Đã làm: tách mã trang ra `dn.js` thành khuôn chung cho mọi công ty (`doanh-nghiep.html?ma=XXX`); tự xếp tầng bản đồ; hỗ trợ ngân hàng (không có mục nợ vay), cổ đông nhà nước, nước ngoài. Thêm `data/dn/danh-sach.json` (30 mã VN30 hiệu lực 03/08/2026) và 3 hồ sơ mới: FPT, VCB, HPG. Script dựng dữ liệu đặt ở `tools/dn/`, có kiểm tra toàn vẹn nguồn. Quy trình ghi trong `docs/cau-truc-du-lieu.md`.
Đã kiểm tra: node --check; chụp 4 hồ sơ ở 1440 px và 390 px, không tràn ngang, không lỗi (trừ phông Google bị chặn ở máy thử).
Chưa chắc / để lại cho người sau: danh sách VN30 lấy từ rổ 2025 cộng các thay đổi 01/2026 và 07/2026 do báo chí đưa, chưa đối chiếu văn bản HOSE; tỷ lệ sở hữu công ty con của VCB, HPG chưa có (cần thuyết minh BCTC); FPT chưa có bảng cân đối sau khi tách FPT Telecom.

## 2026-12-21 · Claude · Bản đồ doanh nghiệp (bản xem trước Vingroup)
Đã làm: trang `doanh-nghiep.html` + dữ liệu `data/dn/vingroup.json` (25 thực thể, 45 quan hệ, 40 nguồn) + `docs/cau-truc-du-lieu.md`. Thư viện `lib/d3.min.js` (d3 7.9.0, giấy phép ISC, kèm `lib/d3.LICENSE`). Bản đồ sở hữu xếp tầng, tính sở hữu xuyên, tô đường kiểm soát, cảnh báo sở hữu chéo; tài chính theo quý, theo mảng, cân đối; nợ vay, 9 lô trái phiếu; rủi ro; dòng thời gian; đối chiếu số lệch; danh sách nguồn.
Đã kiểm tra: node --check; chụp 1440 px và 390 px, không lỗi Console (trừ phông Google bị chặn trong máy thử của Claude), không tràn ngang; mọi khóa nguồn trong JSON đều tồn tại.
Chưa chắc / để lại cho người sau: chưa có link tới trang này từ `index.html` (đang chờ PR #4 của Antigravity sửa `index.html`); cơ cấu VIG lấy từ hồ sơ ĐHĐCĐ 04/2026 chưa đối chiếu văn bản gốc; chưa có thuyết minh BCTC Q3/2026 (công ty con đầy đủ, bên liên quan). Xem mục "Còn thiếu" trên trang.

## 2026-12-21 · Claude · (không có Issue)
Đã làm: lập AGENTS.md và nhật ký này để Claude và Antigravity cùng làm trên kho. Trước đó Claude đã làm: bảng giá trực tiếp (bang-gia.html, song.js) với nguồn dự phòng, đồng hồ nhiều múi giờ, ánh sáng mặt trời theo giờ thực, mục Lịch sử 1880–2026, đối chiếu giá hai nguồn (scripts/gia.py), số tháng và quý (scripts/quy.py), kiểm sức khỏe nguồn (scripts/suckhoe.py).
Đã kiểm tra: phiên sáng 21/12 bảng giá Việt Nam chạy trực tiếp từ VPS; khi CNBC từ chối thì bảng TradingView dự phòng hiện ra.
Chưa chắc / để lại cho người sau: VN-Index trên trang mới khớp giữa VPS và VNDirect, chưa đối chiếu được với báo; dòng FDI theo cặp nước còn dừng ở 2025.
