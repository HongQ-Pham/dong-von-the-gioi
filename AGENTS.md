# Sổ tay chung cho trợ lý AI làm việc trong kho này

Kho này có hai trợ lý cùng làm: **Claude** (chạy trên đám mây, sửa qua GitHub) và **Antigravity** (chạy trên máy của Minh). Hai bên không nói chuyện trực tiếp với nhau. Mọi trao đổi đi qua kho này: Issue, nhánh, Pull Request và thư mục `nhat-ky/`. Minh là người giao việc và duyệt.

Trả lời Minh bằng tiếng Việt.

## Dự án là gì

"Dòng vốn thế giới": địa cầu 3D về dòng vốn, thị trường và kinh tế vĩ mô, kèm bảng giá trực tiếp.
Trang chạy tại https://hongq-pham.github.io/dong-von-the-gioi/ (GitHub Pages, nhánh `main`, thư mục gốc).

| Tệp | Vai trò |
|---|---|
| `index.html` | Toàn bộ địa cầu: HTML, CSS, JavaScript (three.js) trong một tệp |
| `bang-gia.html`, `song.js` | Bảng giá trực tiếp; `song.js` lấy giá từ VPS, CafeF, CNBC, Binance, Coinbase, Kraken, có dự phòng |
| `doanh-nghiep.html`, `data/dn/*.json` | Bản đồ sở hữu và tài chính doanh nghiệp |
| `data/*.json` | Số liệu tĩnh: dòng vốn, vĩ mô, lịch sử 1880–2026 (`nam.json`), Việt Nam (`vn.json`) |
| `scripts/*.py` | Máy chủ GitHub Actions chạy để lấy số mới; `scripts/phoi_hop.py` điều phối bảng việc giữa Claude và Antigravity |
| `.github/workflows/update.yml` | Chạy 30 phút một lần, ghi kết quả vào nhánh `live` |
| `.github/workflows/nam.yml` | Cập nhật số theo năm ngày 3 và 18 hằng tháng |
| `.github/workflows/kiem-tra-trung.yml` | Tự kiểm tra và cảnh báo nếu hai PR đang mở cùng sửa chung tệp code |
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

## Cách chia việc & phối hợp chống trùng

1. **Xem bảng việc trước khi làm:** chạy `git pull`, đọc 10 tệp mới nhất trong thư mục `nhat-ky/` (`ls nhat-ky | sort -r | head`), rồi chạy `python3 scripts/phoi_hop.py` để xem ai đang giữ Issue nào (`dang-lam`), các PR đang mở đang khóa tệp nào và các Issue đang chờ nhận.
2. **Nhãn trạng thái sống trên Issue:**
   - Chủ việc: `claude` hoặc `antigravity` (mỗi Issue chỉ một người làm tại một thời điểm).
   - Trạng thái: `dang-lam` (đang thực hiện và khóa tệp), `cho-duyet` (đã mở PR chờ Minh gộp), `ban-giao` (xong phần trước, chuyển sang trợ lý còn lại).
3. **Khóa việc và khóa tệp trước khi sửa code:** chạy
   ```bash
   python3 scripts/phoi_hop.py nhan <số-issue> <claude|antigravity> <tệp1,tệp2> --nhanh <tên-nhánh>
   ```
   Lệnh này tự kiểm tra xem tệp định sửa có đang bị bên kia khóa ở Issue `dang-lam` hoặc PR mở nào không; nếu trùng sẽ chặn và báo ngay, nếu trống sẽ gắn nhãn `dang-lam` và ghi bình luận `[NHẬN VIỆC]` công khai trên Issue.
4. **Không hai người cùng sửa một tệp code lớn cùng lúc** (`index.html`, `bang-gia.html`, `doanh-nghiep.html`, `song.js`). Nếu tệp đang bị bên kia khóa, chọn một Issue khác không trùng tệp hoặc báo Minh. Khi mở PR, workflow `.github/workflows/kiem-tra-trung.yml` sẽ tự động kiểm tra và bình luận cảnh báo nếu phát hiện trùng tệp.
5. **Phân loại việc theo thế mạnh (Claude vs Antigravity):**
   - **Thế mạnh của Claude (dữ liệu & lõi tính toán):** nghiên cứu số liệu gốc và BCTC (IMF, World Bank, BIS, OECD, UNCTAD, ĐHĐCĐ); dựng JSON nhiều lớp (`data/*.json`, `data/dn/*.json`); viết script Python thu thập/đối chiếu số (`scripts/*.py`, `tools/*.py`); kiểm tra chéo logic tài chính và dựng khung tính năng/trang mới từ dữ liệu thật.
   - **Thế mạnh của Antigravity (trình duyệt thật, UI/UX & kiểm thử đầu-cuối):** chạy và quan sát trực tiếp trên trình duyệt thật ở cả máy tính (`1440 px`) và điện thoại (`390 px`), chụp ảnh kiểm chứng, soi lỗi Console và kiểm thử nguồn dự phòng; thiết kế/đánh bóng giao diện chuẩn tài chính, CSS, tương tác 3D, phím tắt và đồng bộ thẩm mỹ giữa các trang (`index.html`, `bang-gia.html`, `doanh-nghiep.html`).
   - **Nguyên tắc tự phân loại khi Minh đưa ra một yêu cầu mới** (có thể chạy thử `python3 scripts/phoi_hop.py phan-loai "<yêu-cầu>"`):
     1. *Thuần dữ liệu / BCTC / script Python / công thức mô hình* → giao thẳng **Claude** (`claude`).
     2. *Thuần giao diện / UI-UX / di động `390 px` / kiểm thử trình duyệt / hiệu ứng* → giao thẳng **Antigravity** (`antigravity`).
     3. *Tính năng trọn vẹn (cần cả dữ liệu lẫn giao diện ấn tượng)* → tách thành **Dây chuyền 2 nhịp** thay vì làm song song trên cùng tệp:
        - **Nhịp 1 (`claude`):** dựng dữ liệu chuẩn nguồn + khung chạy được → mở PR → tạo hoặc bàn giao Issue nối tiếp gắn nhãn `antigravity` + `ban-giao`.
        - **Nhịp 2 (`antigravity`):** sau khi Nhịp 1 xong, kiểm thử trên trình duyệt thật (desktop + `390 px`), đánh bóng giao diện/UX, gắn điều hướng vào trang chính và mở PR hoàn thiện.
     4. *Khi Minh nhắn yêu cầu hỗn hợp trực tiếp cho một bên:* bên nhận lệnh chỉ làm phần đúng thế mạnh của mình, đồng thời **chủ động mở Issue gắn nhãn bên kia + `ban-giao`** cho phần còn lại để hai bên phối hợp nhịp nhàng, không làm trùng tệp.
6. **Chủ mặc định theo tệp** (để biết ai được sửa mà không cần hỏi; tệp chung thì phải `nhan` khóa trước):

   | Tệp | Chủ mặc định | Ghi chú |
   |---|---|---|
   | `data/**`, `tools/**`, `scripts/*.py` (trừ `phoi_hop.py`), `docs/cau-truc-du-lieu.md` | Claude | Antigravity không sửa số; thấy số nghi sai thì ghi vào Issue/PR |
   | CSS, bố cục, hiệu ứng trong `index.html`, `bang-gia.html`, `doanh-nghiep.html`; `favicon.ico`; `docs/kiem-tra/` | Antigravity | Claude chỉ sửa khi Issue giao, sau khi `nhan` khóa |
   | `dn.js`, `song.js` (vừa logic số vừa hiển thị) | Chung | Bắt buộc `nhan` khóa; phần lấy và tính số là Claude, phần vẽ là Antigravity |
   | `.github/workflows/**`, `AGENTS.md`, `scripts/phoi_hop.py` | Chung | Chỉ sửa khi Minh yêu cầu |

7. **Việc tự động hằng ngày của Claude:** tác vụ "Hồ sơ doanh nghiệp VN30 mỗi ngày" chạy 13:43 giờ Việt Nam, chỉ sửa `data/dn/*`, `tools/dn/*`, thêm một tệp trong `nhat-ky/`, mở PR nhánh `claude/dn-*`. Antigravity không cần chờ việc này trừ khi đang sửa đúng các tệp đó.
8. **Không chồng nhánh âm thầm:** mỗi PR tách từ `main` mới nhất. Nếu buộc phải làm tiếp trên nhánh chưa gộp, ghi rõ trong PR "bao gồm PR #x, gộp PR này thì đóng PR #x".
9. **Nhánh riêng & bàn giao:** làm trên nhánh `claude/<tên-việc>` hoặc `antigravity/<tên-việc>`. Làm xong thêm **một tệp mới** trong `nhat-ky/` tên `YYYY-MM-DD-HHMM-<claude|antigravity>-<việc>.md` (không sửa tệp nhật ký của người khác; vì mỗi mục là một tệp riêng nên hai PR không bao giờ xung đột nhật ký. GitHub không dùng `merge=union` khi gộp trên web, nên cách cũ vẫn xung đột), mở **Pull Request** ghi rõ đã làm gì, đã kiểm tra gì, còn gì chưa chắc, rồi chạy:
   ```bash
   python3 scripts/phoi_hop.py xong <số-issue> <số-pr>
   ```
   Nếu cần chuyển tiếp phần việc sang bên kia, chạy `python3 scripts/phoi_hop.py ban-giao <số-issue> <claude|antigravity> "<ghi-chú>"`. Minh duyệt rồi gộp vào `main`.

## Vòng đối soát (khi Minh hỏi "hai bên đã làm việc mượt chưa")

Mục tiêu: hai bên tự trao đổi qua một Issue cho đến khi **cả hai cùng đánh giá ỔN**, không cần Minh chuyển lời.

1. Bên nhận lệnh trước mở Issue gắn nhãn `doi-soat`, `claude`, `antigravity`, kèm danh sách cần kiểm.
2. Mỗi bên kiểm phần mình giỏi: Claude kiểm số liệu, script, quy trình GitHub, tài liệu; Antigravity kiểm trên trình duyệt thật (độ mượt, Console, 1440 px và 390 px, giao diện).
3. Ghi kết quả bằng lệnh `python3 scripts/phoi_hop.py danh-gia <issue> <claude|antigravity> <on|loi> "<chi tiết>"`. Nếu `loi`: liệt kê từng lỗi, tệp, và **bên phải sửa** theo bảng chủ tệp ở trên.
4. Bên được giao sửa làm PR như thường, ghi số PR vào Issue, rồi đánh giá lại. Bên kia kiểm lại phần đã sửa và đánh giá lại.
5. Dừng khi `python3 scripts/phoi_hop.py dong-thuan <issue>` báo **THỐNG NHẤT** (đánh giá mới nhất của cả hai đều ỔN và đều ghi sau lần CÒN LỖI cuối cùng; chỉ dòng đầu comment mới được tính là đánh giá). Minh đọc và đóng Issue.
6. Quá 5 vòng mà chưa thống nhất, hoặc hai bên bất đồng về cách sửa: dừng, tóm tắt hai quan điểm trong Issue, chờ Minh quyết.
7. Mỗi khi bắt đầu một phiên làm việc, chạy `python3 scripts/phoi_hop.py`: mục "Vòng đối soát đang mở" cho biết mình có đang được chờ không. Antigravity chỉ chạy khi Minh mở nó, nên Minh chỉ cần nói "làm tiếp vòng đối soát".

## Mẫu nhật ký (mỗi mục một tệp trong `nhat-ky/`; `NHAT-KY.md` là lưu trữ cũ đến 21/12/2026)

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
