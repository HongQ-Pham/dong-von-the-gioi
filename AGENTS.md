# Sổ tay chung cho trợ lý AI làm việc trong kho này

Kho này có hai trợ lý cùng làm: **Claude** (chạy trên đám mây, sửa qua GitHub) và **Antigravity** (chạy trên máy của Minh). Hai bên không nói chuyện trực tiếp với nhau. Mọi trao đổi đi qua kho này: Issue, nhánh, Pull Request và tệp `NHAT-KY.md`. Minh là người giao việc và duyệt.

Trả lời Minh bằng tiếng Việt.

## Dự án là gì

"Dòng vốn thế giới": địa cầu 3D về dòng vốn, thị trường và kinh tế vĩ mô, kèm bảng giá trực tiếp.
Trang chạy tại https://hongq-pham.github.io/dong-von-the-gioi/ (GitHub Pages, nhánh `main`, thư mục gốc).

| Tệp | Vai trò |
|---|---|
| `index.html` | Toàn bộ địa cầu: HTML, CSS, JavaScript (three.js) trong một tệp |
| `bang-gia.html`, `song.js` | Bảng giá trực tiếp; `song.js` lấy giá từ VPS, CafeF, CNBC, Binance, Coinbase, Kraken, có dự phòng |
| `data/*.json` | Số liệu tĩnh: dòng vốn, vĩ mô, lịch sử 1880–2026 (`nam.json`), Việt Nam (`vn.json`) |
| `scripts/*.py` | Máy chủ GitHub Actions chạy để lấy số mới |
| `.github/workflows/update.yml` | Chạy 30 phút một lần, ghi kết quả vào nhánh `live` |
| `.github/workflows/nam.yml` | Cập nhật số theo năm ngày 3 và 18 hằng tháng |
| nhánh `live` | Số do máy chủ tự ghi. **Không sửa tay.** |
| nhánh `lich-su` | Lịch sử giá và dòng vốn. **Không sửa tay.** |
| `tex/`, `hd/`, `st/`, `lib/` | Ảnh nền, ảnh vệ tinh, đường phố, thư viện. Không sửa |

`index.html` trên nhánh `main` là bản gốc duy nhất. Sửa thẳng vào nó.

## Quy tắc về số liệu (quan trọng nhất)

1. Không bịa số. Mỗi con số phải có nguồn chính thức: IMF, Ngân hàng Thế giới, BIS, OECD, UNCTAD, Cục Thống kê, Ngân hàng Nhà nước, Bộ Tài chính, sở giao dịch.
2. Ghi rõ kỳ của số (tháng, quý, năm) và nguồn ngay cạnh số trên giao diện.
3. Không tìm được nguồn thì để trống và ghi "chưa có số", không ước đoán.
4. Không đưa khuyến nghị mua, bán, nắm giữ chứng khoán: đó là nghiệp vụ cần giấy phép.
5. Ảnh Sentinel-2 (EOX) theo giấy phép CC BY-NC-SA: không dùng cho mục đích thương mại.

## Cách chia việc

1. Mỗi việc là một **Issue** trên GitHub. Gắn nhãn `claude` hoặc `antigravity` để biết ai làm. Một Issue chỉ một người làm.
2. Ai nhận việc thì làm trên **nhánh riêng**: `claude/<tên-việc>` hoặc `antigravity/<tên-việc>`.
3. Không hai người cùng sửa một tệp lớn cùng lúc. Trước khi bắt đầu, xem các Pull Request đang mở; nếu có ai đang sửa `index.html` thì chờ hoặc báo Minh.
4. Làm xong: mở **Pull Request**, ghi trong đó đã làm gì, đã kiểm tra gì, còn gì chưa chắc. Minh duyệt rồi gộp vào `main`.
5. Trước khi bắt đầu bất kỳ việc gì: `git pull`, rồi đọc 10 mục cuối của `NHAT-KY.md`.
6. Làm xong mỗi việc: thêm một mục vào đầu `NHAT-KY.md` theo mẫu bên dưới.

## Mẫu nhật ký (`NHAT-KY.md`)

```
## 2026-12-21 · Claude · Issue #12
Đã làm: ...
Đã kiểm tra: ...
Chưa chắc / để lại cho người sau: ...
```

## Trước khi mở Pull Request

- Kiểm tra cú pháp JavaScript (ví dụ tách phần `<script>` ra rồi `node --check`).
- Mở trang trên trình duyệt, xem cả màn hình máy tính và điện thoại (rộng 390 px), không có lỗi trong Console.
- Bảng giá: thử khi một nguồn hỏng thì nguồn dự phòng có chạy không.
- Không đưa khóa API, mật khẩu, token vào kho. Kho này công khai.
- Không sửa workflow trong `.github/workflows/` nếu Issue không yêu cầu.
