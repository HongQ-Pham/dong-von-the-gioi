## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 5)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 42–51): NLG (Nam Long), DGW (Digiworld), EVF (EVNFinance), ORS (Chứng khoán Tiên Phong), PC1, HSG (Hoa Sen), PET (Petrosetco), VCF (Vinacafé Biên Hòa), DIG (DIC Corp), CII. Script: `tools/dn/dn_hose_101_e.py`, dùng 173 nguồn công khai có ngày. Số liệu chủ yếu là Q3 và 9T/2026. HSG ghi theo niên độ 01/10–30/09, số mới nhất là cả niên độ 2025–2026.
- EVF làm theo khuôn ngân hàng: biểu đồ quý là LNTT, không có khối nợ vay. ORS làm theo khuôn công ty chứng khoán.
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn` và `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: 1.556 chuỗi, ghi vào 10 tệp riêng `tools/i18n/dn/<mã>.tsv`. Không sửa `tools/i18n/dn.tsv`, nên `i18n/dn/_chung.json` không đổi.
- Tách từ main mới nhất. Không còn PR `claude/dn-*` nào mở để bao gồm. Không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở; Issue #53 đã đóng.

Đã kiểm tra trước khi đẩy:
- `kiem_tra_dn.py`: 0 lỗi. Mỗi mã mới có 1 cảnh báo, đều là quan hệ có độ tin cậy trung bình (PET 12 quan hệ, EVF 7, CII 6).
- `dung.py --chat` báo 0 chuỗi chưa dịch, `trich_dn.py` báo 0 chuỗi thiếu.
- `tools/i18n/quet_en.js` (bước CI chạy): 83/83 trang không còn chuỗi sót.
  - Lần quét đầu còn 9 chuỗi do `dn.js` tự ghép: chức danh bị tách theo dấu phẩy, "số + đơn vị" (tấn, đồng), mã trái phiếu "chưa có mã".
  - Đã sửa ở dữ liệu: đổi cách viết chức danh, đưa đơn vị vào tên chỉ tiêu, ghi mã trái phiếu là "chưa có số". Không sửa `dn.js` hay `dn.tsv`.
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang.

Chưa chắc / để lại cho người sau:
- NLG: tỷ lệ của Ibeworth (Keppel Land) có hai nguồn lệch nhau. Báo chí 08/2025 ghi đã bán hết, BCTN 2025 vẫn ghi 5,75%. Giữ 5,75% với độ tin cậy trung bình. LNTT, LNST Q2 và Q3 là số tự trừ. Phần tài sản bảo đảm của 6 lô trái phiếu chưa chắc.
- DGW: Created Future nắm 32,06% (08/09/2026). Chưa có LNTT, LNST cổ đông mẹ và vốn chủ 9T. Doanh thu Q3 có hai số: 10.757 tỷ (báo cáo nhanh) và 11.022 tỷ (BCTC); dùng số BCTC.
- EVF: cổ đông lớn có số chỉ có nhóm Amber Capital, khoảng 6% (12/2025). EVN đã thoái hết vốn năm 2017; giữ quan hệ với tỷ lệ 0 để ghi lịch sử. Chưa có CAR, NIM.
- ORS: chỉ biết TPBank nắm 51% (31/12/2025). Quyền Tổng Giám đốc từ 05/11/2026. Phần rủi ro có nêu việc nguyên Chủ tịch bị khởi tố năm 2025 (chỉ ghi vai trò, không ghi tên).
- PC1: lãnh đạo bị khởi tố 05/2026; ghi là "bị khởi tố, tạm giam để điều tra" theo Tuổi Trẻ. LNST 6T theo SHS (505 tỷ) lệch số suy từ 9T trừ Q3 (477,6 tỷ), đã ghi đối chiếu. Chưa có tỷ lệ sở hữu sau đợt cổ tức cổ phiếu 11/2026.
- HSG: tỷ lệ ông Lê Phước Vũ khoảng 17% là số đầu 2026. Tên Tổng Giám đốc chỉ có từ trang tổng hợp, để tin cậy trung bình.
- PET: tỷ lệ tại các công ty con lấy từ BCTN 2024. Số năm 2025 là số ước.
- VCF: hồ sơ rút gọn. Masan Beverage nắm 98,79%. Tên Tổng Giám đốc cũ có hai cách viết.
- DIG: cổ đông lớn có số chỉ có gia đình Chủ tịch, khoảng 5,9% (tự cộng). Vốn chủ 30/09 là số suy ra.
- CII: cổ đông lớn chỉ có HFIC 3,8% (2025). Số Q3 là 9T trừ 6T. Cân đối dùng số 30/06. Có 9 lô trái phiếu, gồm 2 lô chuyển đổi.
- 8 nguồn Báo Pháp luật dùng URL đuôi `.md`, đúng như kết quả tìm kiếm trả về. Khi mở, các link này có thể hiện bản thô thay vì trang báo.
- Tên tiếng Anh của nhiều công ty con là tên tự dịch, chưa đối chiếu với tên chính thức.
- Độ phủ: 80/101 mã. Lượt sau bắt đầu từ CTD (thu_tu 52).
