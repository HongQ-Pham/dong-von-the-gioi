## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 4)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 32–41): DXG (Bluemarq Group, tên cũ Tập đoàn Đất Xanh), DHG (Dược Hậu Giang), TCH (Hoàng Huy), BMP (Nhựa Bình Minh), SJS (SJ Group, tên cũ Sudico), BWE (Biwase), PVT (PVTrans), VCG (Vinaconex), VHC (Vĩnh Hoàn), HAH (Hải An). Script: `tools/dn/dn_hose_101_d.py`. Dùng 190 nguồn công khai có ngày. Số liệu chủ yếu là Q3 và 9T/2026. TCH theo niên độ 01/04–31/03, số mới nhất là nửa đầu niên độ 2026.
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn` và `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: thêm 1.591 chuỗi vào `tools/i18n/dn.tsv`, dựng lại `i18n/dn/`. `dung.py --chat` báo 0 chuỗi chưa dịch.
- Tách từ main mới nhất. PR #80 đã gộp trong lúc chạy, nên không còn PR `claude/dn-*` nào để bao gồm. Issue #53 đã đóng, không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở.

Đã kiểm tra:
- `kiem_tra_dn.py`: 0 lỗi. 10 cảnh báo ở các mã mới, mỗi mã một, đều là quan hệ có độ tin cậy trung bình (BWE 13 quan hệ, TCH và HAH mỗi mã 5).
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang. Ở bản EN, `DVLang.missing` của cả 10 mã không có chuỗi nào ngoài nhóm chuỗi giao diện chung mà hồ sơ VND cũng có.
- Đổi loại nguồn "Báo cáo phân tích" thành "Công ty chứng khoán" và "Công bố thông tin" thành "Doanh nghiệp tự công bố" cho khớp bộ từ đã có, vì `dn.js` ghép loại nguồn vào chuỗi và bản EN không dịch được loại mới. Thêm bản dịch "14.860 đồng/cổ phiếu" (BMP) vì chuỗi này do giao diện tự ghép.

Chưa chắc / để lại cho người sau:
- DXG: đổi tên thành Bluemarq Group ngày 06/05/2026. Từ 16/04/2026 Chủ tịch là ông Bùi Ngọc Đức, Tổng Giám đốc là ông Nguyễn Trường Sơn. Tỷ lệ của ông Lương Trí Thìn (16,94%) là số 01/2024. LNST Q3 có ba số (3,2 / 15 / 15,2 tỷ), đã ghi đối chiếu.
- DHG: chưa có tên Chủ tịch HĐQT và danh sách công ty con, vì BCTN trên dhgpharma.com.vn không đọc được. Taisho nắm 51,01%, SCIC 43,31% (chốt 23/03/2026).
- TCH: chưa có tên Tổng Giám đốc, chưa có LNTT Q2 niên độ. Vốn chủ là số suy ra. Tỷ lệ tại HHS và CRV là số 06/2025.
- BMP: chưa có tỷ lệ SCG tại Nawaplastic. Tỷ lệ 100% tại Bình Minh Miền Bắc suy từ loại hình TNHH MTV.
- SJS: cổ đông lớn duy nhất có tỷ lệ là An Phát (21,33%, 13/05/2026). Bên mua khoảng 44 triệu cổ phiếu chưa được công bố. Dư nợ vay "giảm 40%" mâu thuẫn với số đầu năm, đã ghi đối chiếu.
- BWE: tỷ lệ TDM (37,42%) và Biwelco (10,3%) có thể vẫn tính theo vốn cũ. Biwelco có ba số lệch nhau. LNST 2025 có hai số (899 và 1.026,4 tỷ).
- PVT: cộng ba quý LNST lệch số 9T khoảng 28 tỷ. LNTT 9T có hai số. Số năm 2025 là số ước.
- VCG: cộng ba quý LNST lệch số 9T khoảng 48 tỷ. Vốn chủ 30/09 là số suy ra. Pacific Holdings khoảng 45,14% (04/2026), chưa có số sau đợt cổ tức cổ phiếu 8%. Phần rủi ro có nêu việc lãnh đạo bị tạm giam điều tra, ghi đúng là "cáo buộc" theo báo chí.
- VHC: chưa có tỷ lệ tại Thành Ngọc và Feed One, chưa có LNTT Q3 và 9T. Doanh thu, lợi nhuận năm 2025 có hai số.
- HAH: không thấy Gemadept trong danh sách cổ đông lớn 2025–2026. Số cổ phiếu tăng từ 168,9 lên 188,3 triệu nhưng chưa rõ đợt phát hành nào, nên tỷ lệ giữa các nguồn lệch nhau.
- Độ phủ: 70/101 mã. Lượt sau bắt đầu từ NLG (thu_tu 42).
