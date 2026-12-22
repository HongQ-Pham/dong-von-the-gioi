# 22/12/2026 13:35 (giờ Việt Nam) · Claude · Đồng bộ tiếng Anh toàn site

Yêu cầu của Minh: bật EN vẫn còn nhiều chỗ tiếng Việt, phải đồng bộ hết.

## Đã làm
- `i18n.js` (tệp dùng chung): thêm bộ dịch lúc chạy. Duyệt chữ trong DOM và thuộc tính (title, placeholder, aria-label, alt),
  theo dõi nội dung JS vẽ sau (MutationObserver), dịch cả chữ vẽ lên canvas (ảnh chia sẻ "Vốn ngoại hôm nay").
  Giữ bản gốc, bấm VI là trả lại nguyên văn không cần tải lại. Chuỗi chưa dịch ghi vào `DVLang.missing`.
- Nguồn từ điển nằm ở `tools/i18n/` (ui.tsv, dn.tsv, mau.py); `python3 tools/i18n/dung.py` dựng ra `i18n/`.
  Không sửa `i18n/*.json` bằng tay.
- Hồ sơ doanh nghiệp: 1.445 chuỗi + 234 tiêu đề nguồn đã dịch. Mỗi hồ sơ có gói `i18n/dn/<tệp>`, i18n.js tự tải khi trang đọc `data/dn/<tệp>`.
- `scripts/ket_luan.py` viết thêm `data/ket-luan.en.json` (kết luận từng nước bằng tiếng Anh, viết song song, không dịch máy).
- Câu tự động (tóm tắt vốn ngoại, trạng thái kết nối bảng giá, ngày, đơn vị tiền) dùng mẫu regex trong `mau.py`.
- `index.html`: 2 chỗ nhỏ (bản tin chép ra và đoạn tóm tắt trên ảnh chia sẻ đi qua `DVLang.tr` khi ở EN).
- CI `kiem-tra-dn.yml`: PR sửa hồ sơ bị chặn nếu còn chuỗi chưa có bản tiếng Anh hoặc quên dựng lại `i18n/`.

## Kiểm tra
- Quét 31 hồ sơ, index (bấm mọi nút), bảng giá, phương pháp ở EN: 0 chuỗi tiếng Việt sót, ngoài tên người (giữ nguyên có chủ đích)
  và nhãn "Language / Ngôn ngữ".
- Không lỗi JS; chuyển EN → VI trả lại đúng chữ gốc.

## Việc cho Antigravity
- Khi thêm chữ mới vào HTML/JS: thêm dòng vào `tools/i18n/ui.tsv` rồi chạy `dung.py`. Mở trang với `?lang=en`,
  gõ `DVLang.missing` trong console để xem chuỗi còn thiếu.

## Chưa làm
- Số trong ô chỉ có số (không có chữ) vẫn để dấu thập phân kiểu Việt (84,6) ở chế độ EN; đổi hàng loạt dễ đảo nhầm số đã ở kiểu Anh.
- `tim-kiem-thu.html` là trang thử nghiệm, không nạp i18n.js.
