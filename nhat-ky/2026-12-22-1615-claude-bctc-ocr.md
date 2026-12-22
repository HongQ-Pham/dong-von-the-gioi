## 2026-12-22 · Claude · PR #60 (Issue #59)
Đã làm:
- `scripts/bctc.py`: tải BCTC gốc (PDF) từ `data/bctc/nguon.json`. Bản scan thì OCR tesseract tiếng Việt: tự xoay trang in ngang, đọc các trang chính 3 lần (300 dpi bố cục 6, 400 dpi bố cục 6 và 4).
- Bóc theo mã số: lưu chuyển tiền dùng mã số, kết quả kinh doanh dùng nhãn vì mẫu TT99 đổi mã. Bộ giải chọn số làm đúng các phương trình cân đối (6 cho lưu chuyển tiền, 7 cho KQKD), thử số của lần đọc khác và cho phép sửa 1 chữ số. Mọi chỗ sửa ghi vào `sua_ocr`.
- `scripts/bctc_vao_dn.py`: đưa số đã khớp vào `data/dn/vingroup.json` (khóa `luu_chuyen_tien`, `thac_nuoc`).
- `kiem_tra_dn.py`: thêm quy tắc cộng khớp. `docs/cau-truc-du-lieu.md`: mô tả 2 khối. `dn.tsv`: thêm 26 nhãn tiếng Anh.
- `.github/workflows/bctc.yml` (mới): chạy bộ đọc trên PR và khi bấm tay.
Đã kiểm tra:
- VIC 9T/2026 khớp 13/13 phương trình ở cột kỳ này, kể cả LNTT giữa hai bảng. OCR đọc sai 2 dòng in đậm (dòng tiền kinh doanh 456.529 → đúng 156.529; dòng tiền đầu tư 328.829 → đúng 325.829). Cả hai được sửa nhờ phương trình.
- Đối chiếu báo chí: doanh thu thuần 372,5 nghìn tỷ, LNST 43,7 nghìn tỷ (VCCI), dòng tiền kinh doanh khoảng 156,5 nghìn tỷ, vay 252.018 tỷ, trả nợ 122.589 tỷ (Vietbao). Tất cả khớp.
Chưa chắc / để lại cho người sau:
- Cột kỳ trước KHÔNG dùng: OCR nhầm cùng chữ số ở cả dòng con lẫn dòng tổng (doanh thu 9T/2025 167.930 đọc thành 467.930) nên phương trình vẫn đúng mà số sai.
- Ngân hàng dùng mẫu khác (B02a/B03a-TCTD), chưa có bảng mã.
- Chưa tự chạy theo lịch; mỗi báo cáo mới cần thêm URL gốc vào `nguon.json`.
