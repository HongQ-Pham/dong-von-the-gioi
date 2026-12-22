## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 3)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 22–31): VND (VNDIRECT), VCI (Vietcap), HAG (Hoàng Anh Gia Lai), VGC (Viglacera), KDH (Khang Điền), PVD (PV Drilling), DCM (Đạm Cà Mau), KDC (KIDO), DPM (Đạm Phú Mỹ), BAF (BAF Việt Nam). Script: `tools/dn/dn_hose_101_c.py`. 181 nguồn công khai có ngày (trừ 3 trang giới thiệu của PV Drilling); số liệu chủ yếu là Q3 và 9T/2026.
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn`, `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: thêm 1.547 chuỗi vào `tools/i18n/dn.tsv`, dựng lại `i18n/dn/`. `dung.py --chat` báo 0 chuỗi chưa dịch.
- Tách từ main mới nhất. Không có PR `claude/dn-*` nào đang mở. Không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở (Issue #53 đã đóng).

Đã kiểm tra:
- `kiem_tra_dn.py`: 0 lỗi. 17 cảnh báo ở các mã mới: 10 cảnh báo là quan hệ có độ tin cậy trung bình (mỗi mã một). 7 cảnh báo còn lại ở PVD: 3 trang website PV Drilling không ghi ngày, 3 quan hệ sở hữu công ty con không có ngày, và tỷ lệ PVN 50,41% lấy từ 09/2024.
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang. Ở bản EN, `DVLang.missing` chỉ còn các chuỗi giao diện chung (mã nào cũng có) và nhãn biểu đồ theo mảng của DPM. Nhãn này do `dn.js` tự ghép, đã có trong Issue #72.
- DPM tràn ngang ở 1440 px vì tên nguồn Stockbiz quá dài. Đã rút gọn thành "Stockbiz (dẫn KIS)", và đổi tương tự cho PVD.
- PVD: bỏ hai nguồn blog Elibook (không đạt chuẩn nguồn), cùng các số và câu chỉ dựa trên blog đó.
- VCI: mã hóa dấu cách trong URL nghị quyết ĐHĐCĐ thành %20 (URL gốc lấy từ kết quả tìm kiếm).
- DCM: dùng tên "Tổng Công ty Phân bón Dầu khí Cà Mau", vì công ty đã đổi tên năm 2025.

Chưa chắc / để lại cho người sau:
- VND: LNTT 9T là số tự cộng ba quý, vốn chủ 30/09 là số suy ra. Cổ đông lớn (I.P.A 25,84%) theo danh sách chốt 11/2025. Vay ngắn hạn đầu năm có hai số: 26.263 và 26.463 tỷ.
- VCI: các nguồn lệch nhau về chức vụ của ông Tô Hải. Đang ghi bà Tôn Minh Phương là Tổng Giám đốc, đã ghi đối chiếu. Chưa có vốn chủ 30/09 và danh sách công ty con.
- HAG: doanh thu 9T theo báo là "gần 4.950 tỷ", lệch với tổng ba quý (khoảng 5.617 tỷ), đã ghi đối chiếu. Chưa có tỷ lệ tại HGI sau IPO.
- VGC: chưa có LNTT và LNST cổ đông mẹ Q3/9T. Vốn chủ là số suy ra.
- KDH: lợi nhuận 9T chủ yếu đến từ khoản một lần. Vốn chủ suy ra thấp hơn mức suy ra hồi Q1, cần BCTC để xác nhận.
- PVD: chưa có danh sách cổ đông 2026. Chưa có LNTT Q2, Q3 và 9T.
- DCM: LNTT Q3 suy từ lũy kế lệch 4,3 tỷ so với số quý. Tên Chủ tịch có báo ghi "Vũ", có báo ghi "Văn"; đã ghi đối chiếu.
- KDC: LNST 9T có hai số (317,3 và 284,3 tỷ). Cân đối mới nhất là 30/06. Tỷ lệ cổ đông là số từ 2024–2025.
- DPM: thiếu vốn chủ, nợ phải trả, tiền và nợ vay tại 30/09.
- BAF: cân đối mới nhất là 30/06. Chưa có tỷ lệ Siba Holdings sau đợt chào bán 12/2026.
- Độ phủ: 60/101 mã. Lượt sau bắt đầu từ DXG (thu_tu 32).
