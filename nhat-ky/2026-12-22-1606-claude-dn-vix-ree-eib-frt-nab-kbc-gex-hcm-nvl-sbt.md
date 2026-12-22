## 2026-12-22 · Claude · Issue #9 · Hồ sơ doanh nghiệp: 10 mã Top 100 HOSE (lượt 2)

Đã làm:
- Thêm 10 hồ sơ (thu_tu 12–21): VIX (Chứng khoán VIX), REE (Cơ Điện Lạnh), EIB (Eximbank), FRT (FPT Retail), NAB (Nam A Bank), KBC (Kinh Bắc), GEX (GELEX), HCM (HSC), NVL (Novaland), SBT (TTC AgriS). Script: `tools/dn/dn_hose_101_b.py`. 174 nguồn công khai, có ngày; số liệu chủ yếu là Q3 và 9T/2026, SBT theo niên độ (Q1 NĐ 2026-2027).
- `danh-sach.json`: thay tên tạm bằng tên chính thức tiếng Việt, điền ngành, bỏ `ten_tam`. Chạy lại `tim_kiem.py`, `xuat_csv.py dn`, `kiem_tra_dn.py --ghi`.
- Bản tiếng Anh: thêm 1.380 chuỗi vào `tools/i18n/dn.tsv`, dựng lại `i18n/dn/`. `dung.py --chat` báo 0 chuỗi chưa dịch.
- Tách từ main mới nhất. Không có PR `claude/dn-*` nào đang mở (PR #61 đã gộp).
- Issue #53 đã đóng; không có Issue "Link nguồn hồ sơ doanh nghiệp bị chết" nào đang mở.

Đã kiểm tra:
- `kiem_tra_dn.py`: 0 lỗi. 10 cảnh báo ở các mã mới, cả 10 đều là quan hệ có độ tin cậy trung bình.
- Playwright, 10 mã × VI/EN × 1440/390 px: không có lỗi JavaScript, không tràn ngang. Lỗi Console chỉ gồm phông Google bị chặn trong môi trường kiểm thử và `data/tim-kiem.en.json` 404 (lỗi này có sẵn ở mọi hồ sơ).
- REE: bỏ một nguồn blog (Elibook) vì không đạt chuẩn nguồn. Tỷ lệ tại Điện gió Phú Cường hạ từ 99,99% về 90% theo ĐHĐCĐ 03/2026. Câu rủi ro thủy văn viết lại theo bài Báo Pháp luật 30/10/2026 (không có số 9,5%).
- Bản EN còn sót chuỗi ở GEX (nhãn biểu đồ theo mảng) và SBT (ghi chú quý theo niên độ), do `dn.js` tự ghép chuỗi. Đã mở Issue #72 cho Antigravity.

Chưa chắc / để lại cho người sau:
- VIX: không có cổ đông nào từ 5% (ĐHĐCĐ 06/2026), nên bản đồ sở hữu gần như trống.
- EIB: số cổ phiếu và tỷ lệ của Vietcombank lệch nhau (78,9 triệu cổ phiếu và 4,51%), đã ghi đối chiếu. Danh sách cổ đông lấy ngày 08/12/2026.
- NAB: cổ đông ghép từ nhiều mốc thời gian (02, 09 và 12/2026). LNTT Q3 có hai số: 1.544 tỷ (sơ bộ) và 1.598 tỷ (BCTC).
- KBC: không có danh sách cổ đông chốt cùng ngày; tỷ lệ ghép từ thông báo giao dịch 04–09/2026. Tăng trưởng doanh thu 9T có hai số: +25% và +4,2%.
- GEX: cổ đông chưa cập nhật sau đợt phát hành 45%. Dragon Capital và VIX lấy từ báo cáo KBSV, không có ngày chốt.
- HCM: tỷ lệ cổ đông lấy từ danh sách 25/03/2026, trước các đợt phát hành 09/2026. Chưa thấy nguồn báo đợt riêng lẻ 200 triệu cổ phiếu đã hoàn tất.
- NVL: chưa có LNST công ty mẹ; vốn chủ là số suy ra. Đợt chào bán 800,7 triệu cổ phiếu có hạn nộp tiền 28/12/2026. Dư nợ đầu năm lệch khoảng 5.000 tỷ giữa hai nguồn.
- SBT: LNTT niên độ 2025-2026 có ba số (908, 911 và 956 tỷ), đã ghi đối chiếu.
- FRT: chưa có vốn chủ và nợ phải trả tại 30/09/2026. Tỷ lệ tại Long Châu có hai số: 75,97% và 72%.
- Độ phủ: 50/101 mã. Lượt sau bắt đầu từ VND (thu_tu 22).
