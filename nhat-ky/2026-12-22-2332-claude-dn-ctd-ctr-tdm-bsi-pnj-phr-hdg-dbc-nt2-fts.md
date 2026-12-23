## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 6)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 52–61): CTD (Coteccons), CTR (Công trình Viettel), TDM (Nước Thủ Dầu Một), BSI (Chứng khoán BIDV), PNJ (Vàng bạc Đá quý Phú Nhuận), PHR (Cao su Phước Hòa), HDG (Tập đoàn Hà Đô), DBC (Dabaco), NT2 (Điện lực Dầu khí Nhơn Trạch 2), FTS (Chứng khoán FPT). Script: `tools/dn/dn_hose_101_f.py`. Dùng 167 nguồn công khai có ngày. Số liệu chủ yếu là Q3 và 9T/2026. CTD theo niên độ 01/07–30/06, số mới nhất là Q1 niên độ 2027 (07–09/2026).
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn` và `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: 1.534 chuỗi, ghi vào 10 tệp riêng `tools/i18n/dn/<mã>.tsv`, không sửa `tools/i18n/dn.tsv`. Dựng lại `i18n/dn/`.
- Bao gồm PR #91 (NLG, DGW, EVF, ORS, PC1, HSG, PET, VCF, DIG, CII), vì PR đó chưa gộp. Gộp không có xung đột.
- Issue #53 đã đóng. Không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở.

Đã kiểm tra:
- `kiem_tra_dn.py --chat`: 0 lỗi. 9 cảnh báo ở 9 mã mới (BSI không có), mỗi mã một, đều là quan hệ có độ tin cậy trung bình (TDM 9, PNJ 6, FTS 6, CTD 5, DBC 5, CTR 3, HDG 3, PHR 2, NT2 1).
- `dung.py --chat`: 0 chuỗi chưa dịch. `trich_dn.py`: 0 chuỗi thiếu.
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang. So với VND, `DVLang.missing` không còn chuỗi riêng nào của hồ sơ. Bản quét `quet_en.js` (giới hạn ở 12 hồ sơ mới cùng index, danh mục, phuong-phap): 15/15 trang đạt.
- Đổi 4 tên chỉ tiêu có dấu phẩy, ví dụ "Doanh thu (công ty mẹ, sơ bộ)" thành "Doanh thu công ty mẹ (sơ bộ)". Lý do: giao diện ghép "<chỉ tiêu>, <kỳ>" rồi tách theo dấu phẩy, nên bản EN không dịch được tên có dấu phẩy. Bỏ ngày khỏi vai trò của Phó Chủ tịch HĐQT CTR, vì nhãn rút gọn không dịch được; ngày vẫn còn ở quan hệ lãnh đạo.

Chưa chắc / để lại cho người sau:
- CTD:
  - Cổ đông lớn (Kustocem 17,9%, Thành Công 14,4%, The8th 10,6%) là cơ cấu năm 2025 theo VDSC, không có ngày chốt.
  - Không có Tổng Giám đốc từ 10/2024.
  - Backlog, ký mới Q1, tiền gửi và dự phòng có nhiều số lệch nhau, đã ghi đối chiếu.
- CTR:
  - Viettel 65,66% là số 02/2025, chưa có số sau đợt cổ tức cổ phiếu.
  - Số sơ bộ của công ty lệch BCTC 9 tháng, đã ghi đối chiếu.
- TDM:
  - Số Q3 và 9T/2026 chỉ có từ trang dữ liệu Stockbiz (FireAnt), ghi tin cậy trung bình.
  - Tổng Giám đốc theo tin bổ nhiệm 05/2022.
  - Cân đối là số 30/09/2025.
- BSI:
  - BCTN 2025 không ghi ngày công bố, tạm dùng ngày ĐHĐCĐ 22/04/2026.
  - Vốn chủ 30/09/2026 là số suy ra.
- PNJ:
  - Quý III lỗ khoảng 258 tỷ (vụ P-Lab).
  - Số 6 tháng của CafeF lệch số suy ra từ 9 tháng; chưa có nguồn giải thích.
  - Tỷ lệ gia đình Chủ tịch sau giao dịch bán (khoảng 9,6%) là số tự tính.
- PHR:
  - 9T/2026 chỉ có số công ty mẹ sơ bộ, chưa có BCTC hợp nhất Q3.
  - Tiền đền bù Bắc Tân Uyên 1 có ba số, đã ghi đối chiếu.
- HDG:
  - LNST 6 tháng của báo cáo tự lập và bản soát xét lệch nhau 178 tỷ; dùng số soát xét.
  - Chưa có LNST cổ đông mẹ, vốn chủ và nợ phải trả 30/09.
- DBC:
  - Ông Nguyễn Như So 23,3% là số 07/2025. Báo cáo phát triển bền vững 2025 ghi 23,89% nhưng không nêu tên.
  - Tổng Giám đốc ghi tin cậy trung bình.
- NT2:
  - PV Power 59,37% (26/01/2026).
  - Doanh thu 2025 trùng đúng số 9T/2026 (7.803 tỷ), ghi tin cậy trung bình.
  - Chưa có nợ vay 30/09/2026.
- FTS:
  - Chưa có cân đối, nợ vay 30/09/2026 và thị phần 2026.
  - Một nguồn còn ghi ông Nguyễn Điệp Tùng là Tổng Giám đốc. Đã chọn bà Nguyễn Thị Thu Hương theo các nguồn khác.
- Một vài tên công ty con không tìm được tên tiếng Anh chính thức, nên bản EN chuyển tự không dấu kèm loại hình.
- Độ phủ: 90/101 mã nếu gộp cả PR #91 và PR này. Lượt sau bắt đầu từ BHN (thu_tu 62).
