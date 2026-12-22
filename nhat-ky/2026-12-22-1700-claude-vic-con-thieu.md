## 2026-12-22 · Claude · Issue #9 (Vingroup: mục "Còn thiếu")
Đã làm:
- Tỷ lệ sở hữu VinFast lấy từ 20-F năm tài chính 2025 nộp SEC (mục rủi ro: "Vingroup, VIG and Asian Star hold equity interests of 50.7%, 32.9% and 14.3%… majority owned by Mr. Pham"). Đã thêm:
  - nguồn `sec20f25`;
  - thực thể Asian Star;
  - quan hệ VIG → VinFast 32,9% và Asian Star → VinFast 14,3%;
  - nguồn 20-F cho quan hệ Vingroup → VinFast 50,7%.
- Mục "Còn thiếu": đã thu hẹp lại theo những gì vừa tìm được.
  - Còn thiếu bảng mục 7 của 20-F (số cổ phần, quyền biểu quyết). Công cụ đọc web chỉ đọc được 120.000 ký tự đầu của tệp, chưa tới mục 7.
  - Nghị quyết ĐHĐCĐ 23/04/2026 có trên trang IR của Vingroup nhưng là PDF ảnh quét. Cần OCR trên Actions (cách giống `scripts/bctc.py`), chưa làm.
- Thêm bản tiếng Anh vào `dn.tsv`.

Đã kiểm tra:
- `scripts/kiem_tra_dn.py --chat`: 0 lỗi.
- `dung.py --chat`: 0 chuỗi chưa dịch.
- Trang VIC ở chế độ Anh: `DVLang.missing` = 0, hiện đúng 32,9% và Asian Star.

Chưa làm (môi trường này chặn ircdn.vingroup.net, hnx.vn, cbonds.hnx.vn):
- Công ty con và bên liên quan trong thuyết minh BCTC Q3/2026.
- Từng lô trái phiếu trên HNX.
- OCR nghị quyết ĐHĐCĐ.
