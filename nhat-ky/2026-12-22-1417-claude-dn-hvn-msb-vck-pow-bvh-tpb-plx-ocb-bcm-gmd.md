## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE

Đã làm:
- Thêm 10 hồ sơ (thu_tu 2–11): HVN (Vietnam Airlines), MSB, VCK (Chứng khoán VPS), POW (PV Power), BVH (Bảo Việt), TPB (TPBank), PLX (Petrolimex), OCB, BCM (Becamex), GMD (Gemadept). Script: `tools/dn/dn_hose_101.py`. 125 nguồn công khai, có ngày; số liệu chủ yếu Q3 và 9T/2026.
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn`, `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: thêm 949 chuỗi vào `tools/i18n/dn.tsv`, dựng lại `i18n/dn/`. `dung.py --chat` báo 0 chuỗi chưa dịch.
- Tách từ main mới nhất (đã có PR #58 đồng bộ tiếng Anh).

Đã kiểm tra:
- `kiem_tra_dn.py`: 0 lỗi; 10 cảnh báo ở các mã mới (phần lớn là quan hệ tin cậy trung bình; VCK có số sở hữu 11/2025, cũ hơn 365 ngày).
- Playwright, 10 mã × VI/EN × 1440/390 px: không lỗi JavaScript, không tràn ngang; bản EN chỉ còn tên người chưa dịch.
- Lỗi phát hiện và đã sửa trong dữ liệu: `no_vay.co_cau.loai`/`tien_te` của BCM, GMD ghi chuỗi thay vì mảng tỷ trọng làm `dn.js` báo `arr.map is not a function`; trạng thái lô trái phiếu BCM đang lưu hành.

Chưa chắc / để lại cho người sau:
- HVN: QĐ 2054/QĐ-TTg (CafeF) ghi vốn Nhà nước hiện tại 39,29%, còn báo cáo trình ĐHĐCĐ ghi SCIC 47,13% + Bộ Tài chính 39,29%. Đã ghi đối chiếu.
- PLX: ba nguồn ghi ba cơ quan đại diện vốn Nhà nước (Ủy ban Quản lý vốn, SCIC, Bộ Tài chính); dùng Bộ Tài chính theo nguồn mới nhất (09/2026).
- TPB: chưa có bài công bố riêng LNTT quý III; Q3 là số tự tính. OCB: cổ đông ngoài Aozora theo danh sách 03/2025.
- MSB: danh sách cổ đông 06/2026, trước đợt tăng vốn lên 46.800 tỷ.
- BVH: lãnh đạo là quyền Chủ tịch, quyền TGĐ từ 10/02/2026; chưa thấy tin bầu chính thức.
- Thẻ số đầu trang ở chế độ EN vẫn hiện số kiểu Việt và "9T/2026" (có cả ở hồ sơ cũ): lỗi giao diện, đã mở Issue cho Antigravity.
- Độ phủ: 40/101 mã trong danh sách (sàn có 483 mã). Lượt sau bắt đầu từ VIX (thu_tu 12).
