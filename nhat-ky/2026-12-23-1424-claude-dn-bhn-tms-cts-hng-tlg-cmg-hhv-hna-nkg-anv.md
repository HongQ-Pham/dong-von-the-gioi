## 2026-12-23 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 7)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 62–71): BHN (Habeco), TMS (Transimex), CTS (Chứng khoán VietinBank, tên mới sau ĐHĐCĐ bất thường cuối 2025), HNG (Nông nghiệp Quốc tế Hoàng Anh Gia Lai), TLG (Thiên Long), CMG (Tập đoàn Công nghệ CMC), HHV (Hạ tầng Giao thông Đèo Cả), HNA (Thủy điện Hủa Na), NKG (Thép Nam Kim), ANV (Nam Việt). Script: `tools/dn/dn_hose_101_g.py`. Dùng 207 nguồn công khai có ngày. Số liệu chủ yếu là Q3 và 9T/2026. CMG theo niên độ 01/04–31/03, số mới nhất là Q2 và 6T niên độ 2026 (04–09/2026).
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn` và `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: 2.031 chuỗi, ghi vào 10 tệp riêng `tools/i18n/dn/<mã>.tsv`, không sửa `tools/i18n/dn.tsv`. Dựng lại `i18n/dn/`.
- Bao gồm PR #91 và PR #92 (PR #92 đã bao gồm PR #91). Gộp không có xung đột.
- Issue #53 đã đóng. Không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở.

Đã kiểm tra:
- `kiem_tra_dn.py --chat`: 0 lỗi. Mỗi mã mới có tối đa một cảnh báo, đều là quan hệ có độ tin cậy trung bình (CMG 9, HNG 8, TMS 7, NKG 4, ANV 3, TLG 2, HHV 2, HNA 2). BHN và CTS không có cảnh báo.
- `dung.py --chat`: 0 chuỗi chưa dịch. `trich_dn.py`: 0 chuỗi thiếu.
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang. Ở bản EN, sau khi gói dịch tải xong, `DVLang.missing` không còn chuỗi riêng nào của hồ sơ so với VND. `quet_en.js`: 103 trang, 0 trang có vấn đề. Lỗi Console duy nhất là Google Fonts bị proxy của môi trường chạy chặn.
- Sửa hai nhãn vai HHV, vì giao diện rút gọn thành chuỗi có dấu "…" không dịch được. Dòng tự tính sản lượng điện của HNA đổi đơn vị sang GWh, vì chuỗi "<số> triệu kWh" do giao diện ghép không vào được gói dịch riêng.

Chưa chắc / để lại cho người sau:
- BHN:
  - Bộ Công Thương 81,79%, Carlsberg 17,34% (BCTN 2025, chốt 26/03/2026). DNSE và 24HMoney ghi tỷ lệ Nhà nước khác (36,79% và 47%), đã ghi đối chiếu.
  - LNST 6T/2026: số báo chí 311,3 tỷ lệch Q1 + Q2 (317,2 tỷ).
  - Chưa có LNTT Q3 và 9T/2026, chưa có sản lượng bia.
- TMS:
  - Nhóm ông Bùi Minh Tuấn, Vina Investment và Vinaprint khoảng 22,4%. Chưa có báo cáo quản trị xác nhận.
  - Tỷ lệ công ty con lấy từ bảng CafeF không ghi ngày. Chưa có tỷ lệ tại Seaspimex và VNF sau các đợt mua năm 2026.
  - Số Q3 là 9T trừ 6T, có ghi công thức.
- CTS:
  - VietinBank 75,64%. Số 30/06/2026 lấy từ trang tổng hợp FireAnt/Stockbiz; số do công ty công bố mới đến 28/11/2025.
  - LNTT Q1/2026 có hai số (82 và 65,84 tỷ), đã ghi đối chiếu.
- HNG:
  - Nhóm THACO 37,17%. Các tỷ lệ trùng số từ 05/2020, chưa có báo cáo quản trị 2026 xác nhận.
  - Chưa rõ ông Trần Bá Dương còn là Chủ tịch HĐQT HNG sau khi rời THACO Agri (20/11/2026).
  - Lỗ lũy kế 30/06/2026: bản tự lập và bản soát xét lệch khoảng 2.800 tỷ.
- TLG:
  - Kokuyo (qua Synergy và An Thịnh) nắm 46,82% từ 06/11/2026. Chào mua công khai thêm 18,19% chưa có kết quả.
  - HĐQT mới do Kokuyo đề cử có hiệu lực từ 01/01/2027. Chủ tịch mới chưa công bố.
  - Chưa có cân đối 30/09/2026.
- CMG:
  - Tỷ lệ cổ đông (Samsung SDS 30,06%, MVI, Mỹ Linh, PYN, Geleximco, Bảo Việt) lấy từ trang hồ sơ 24HMoney không có ngày chốt. Ngày ghi là ngày truy cập 12/2026.
  - Tỷ lệ công ty con là số 31/03/2025.
  - LNST Q2 niên độ 2026 của Người Quan sát có thể nhầm chỉ tiêu.
- HHV:
  - Tỷ lệ tại 6 dự án BOT/PPP chỉ có một nguồn (Shinhan, quý 1/2026).
  - Danh sách HĐQT chưa đủ. Chưa có tổng tài sản và vốn chủ 30/09/2026.
  - Không dùng tệp TCBS về HHV, vì cổ đông và lãnh đạo trong đó là của công ty khác.
- HNA:
  - PV Power 80,72% (30/09/2026). Lilama và MB có trong hồ sơ nhưng không có tỷ lệ.
  - Mức tăng trưởng doanh thu báo nêu không khớp số cùng kỳ, đã ghi đối chiếu.
  - Lãnh đạo theo BCTN 2025, chưa kiểm lại sau ĐHĐCĐ 24/04/2026.
- NKG:
  - Nhóm ông Hồ Minh Quang 19,12%.
  - LNST 2025 có ba số (197,1 / 179 / 103 tỷ sau điều chỉnh theo kết luận UBCK).
  - Thông báo ngày 02/10/2026 của cơ quan chống bán phá giá Úc chỉ ghi trong `chua_co`, vì chưa có loại nguồn cho cơ quan nhà nước nước ngoài.
- ANV:
  - Gia đình ông Doãn Tới khoảng 67,6%. Quan hệ cha con với ông Doãn Chí Thanh chỉ có nguồn năm 2019.
  - Thị trường xuất khẩu lớn nhất có hai cách ghi (Mỹ hoặc Trung Quốc), đã ghi đối chiếu.
- Một số tiêu đề nguồn được dựng lại từ đường dẫn bài, nên có thể lệch vài chữ so với tiêu đề gốc. URL đều lấy nguyên văn từ kết quả tìm kiếm.
- Độ phủ: 100/101 mã nếu gộp PR này. Còn VSC (thu_tu 72) cho lượt sau.
