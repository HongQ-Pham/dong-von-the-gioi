# Cấu trúc dữ liệu: Bản đồ doanh nghiệp

Mỗi doanh nghiệp là một tệp `data/dn/<ma>.json`. Bản đầu tiên là `vingroup.json`. Trang `doanh-nghiep.html` đọc tệp này và tự vẽ mọi thứ. Thêm công ty mới nghĩa là thêm tệp dữ liệu, không cần sửa giao diện.

Mô hình học từ bốn nền tảng:

- Orbis: mỗi thực thể một mã, sở hữu tính xuyên.
- Capital IQ: phân loại quan hệ.
- Qichacha và Tianyancha: bản đồ thâm nhập cổ phần, cảnh báo sở hữu chéo.
- Bloomberg: mỗi số đi kèm nguồn và ngày.

## Nguyên tắc

1. Không có nguồn thì không có số. Mọi số, quan hệ và sự kiện đều có trường `nguon` trỏ tới khóa trong `nguon`.
2. Mỗi số có kỳ (`ky` hoặc `ngay`). Một chỉ tiêu ở hai kỳ là hai bản ghi.
3. `tin_cay` là `cao` hoặc `trung_binh`. Giá trị `trung_binh` dùng khi nguồn là báo chí thuật lại, khi số được tính ngược, hoặc khi các nguồn chưa khớp nhau. Giao diện hiện chấm vàng cho mức này.
4. Số tự tính phải ghi `cach_tinh` hoặc `cong_thuc`. Giao diện gắn nhãn "tự tính".
5. Các nguồn lệch nhau thì ghi vào `doi_chieu`, không âm thầm chọn một số.
6. Không lưu thông tin cá nhân ngoài vai trò đã công bố: chức vụ, tỷ lệ sở hữu, quan hệ gia đình mà báo chí đã nêu cùng vai trò đó.

## Các khối

| Khối | Nội dung | Trường chính |
|---|---|---|
| `nguon` | Từ điển nguồn | `ten`, `ngay`, `url`, `loai` (doanh nghiệp tự công bố, cơ quan lưu ký, công ty chứng khoán, báo chí…) |
| `thuc_the` | Nút trên bản đồ | `id`, `ten`, `loai` (`cong_ty`, `holding`, `ca_nhan`, `ngan_hang`), `ma`, `san`, `nganh`, `vai`, `mo_ta` |
| `quan_he` | Cạnh có hướng `tu → den` | `loai` (`so_huu`, `gop_von`, `lanh_dao`, `gia_dinh`, `kinh_doanh`, `bao_dam`), `ty_le` (%), `ngay`, `chuc`, `nguon`, `tin_cay`, `ghi_chu` |
| `tai_chinh` | Số tài chính | `chinh` (4 số đầu trang), `quy`, `kqkd`, `mang_9t26`, `can_doi`, `tinh_ra` |
| `no_vay` | Nợ | `co_cau_*`, `du_no_trai_phieu`, `trai_phieu[]` (`ma`, `quy_mo`, `lai`, `dao_han`, `bao_dam`, `trang_thai`) |
| `hoat_dong` | Chỉ tiêu vận hành | như một số tài chính |
| `rui_ro` | Rủi ro do nguồn nêu | `muc`, `noi_dung`, `nguon` |
| `su_kien` | Dòng thời gian | `ngay` (ISO, có thể chỉ năm/tháng), `noi_dung`, `loai`, `nguon` |
| `doi_chieu` | Chỗ các nguồn lệch nhau | `chi_tieu`, `cac_so[[giá trị, nơi ghi, khóa nguồn]]`, `ket_luan` |
| `chua_co` | Danh sách việc thu thập tiếp | chuỗi |

Một số tài chính có dạng: `{chi_tieu, gia_tri, don_vi, ky, nguon[], tin_cay, ghi_chu, cach_tinh}`.

## Phân tích trang tự làm

- **Sở hữu tính xuyên.** Lấy mọi đường `so_huu` có tỷ lệ từ một người tới một công ty, nhân tỷ lệ dọc đường rồi cộng các đường lại. Đường nào đi qua một nút hai lần (sở hữu chéo) thì bỏ. Đường thiếu tỷ lệ không được tính.
- **Sở hữu chéo.** Hai công ty nắm cổ phần của nhau thì đường nối tô màu san hô.
- **Đường kiểm soát.** Khi chọn một nút, mọi đường sở hữu đi ngược lên tới cá nhân được tô vàng.

## Kế hoạch mở rộng

1. Tách mỗi thực thể thành một mã toàn cục (ví dụ mã số doanh nghiệp), để một người hay một công ty xuất hiện ở nhiều tập đoàn vẫn là cùng một nút.
2. Lấy số trực tiếp từ báo cáo tài chính gốc (HOSE, HNX, website doanh nghiệp) bằng `scripts/`, chạy định kỳ như `update.yml`.
3. Thêm khối `ben_lien_quan` từ thuyết minh báo cáo tài chính: giao dịch, số dư, bảo lãnh.

## Trường bổ sung (từ bản khuôn chung, 21/12/2026)

- Đầu tệp: `ma`, `san`, `gioi_thieu` (một đoạn giới thiệu ngắn).
- `loai` của thực thể có thêm `nha_nuoc` (NHNN, SCIC, bộ ngành). Bản đồ xếp các thực thể này cùng hàng với cá nhân. `nuoc_ngoai: true` để tô màu cổ đông nước ngoài. `an_vai: true` để ẩn chức danh dưới nút khi hàng quá chật.
- `kiem_soat`: `nhom` (danh sách id để cộng thành một nhóm), `ten_nhom`, `chu_thich_co_dong`, `nguon_co_dong`, `ghi_chu`, `nguon`.
- `tai_chinh.ten_quy`, `tai_chinh.chu_thich_quy`: dùng khi biểu đồ quý không phải doanh thu, ví dụ lợi nhuận trước thuế của ngân hàng. Một cột có `so_quy: 2` là số gộp hai quý.
- `tai_chinh.mang`: `{ky, ten_loi ('Lãi gộp' hoặc 'LNTT'), chu_thich, nguon, ghi, rows:[{mang, doanh_thu, lai_gop, bien, tang}]}`.
- `tai_chinh.can_doi_bd`: `{ky, tong, phan:[[tên, giá trị]], nguon, ghi}` để vẽ cột cân đối. Dòng nào trong `can_doi` đã vẽ thì đánh `an_trong_bang: true`.
- `no_vay`: `null` nếu không áp dụng (ngân hàng) hoặc chưa có. Nếu có: `{tieu_de, chu_thich, co_cau:{ky, chu_thich, nguon, loai, tien_te, lai, dong:[[tên, giá trị, nguồn, độ tin cậy, tô đỏ]], ghi}, chu_thich_tp, nguon_tp, trai_phieu:[...]}`.
- `data/dn/danh-sach.json`: danh sách công ty (rổ VN30). `tep` là tên tệp hồ sơ; `null` nghĩa là chưa làm. Trang mở bằng `doanh-nghiep.html?ma=FPT`.

## Dòng tiền và thác nước lợi nhuận (từ BCTC gốc, 22/12/2026)

Hai khối cho sơ đồ Sankey dòng tiền và thác nước lợi nhuận (Issue #59). **Không viết tay**: `scripts/bctc.py` đọc PDF gốc
trong `data/bctc/nguon.json` (OCR nếu là bản scan), giải các phương trình cân đối, ghi `data/bctc/<MÃ>-<kỳ>.json`;
`scripts/bctc_vao_dn.py` đưa bảng có `trang_thai` = `khop` vào hồ sơ. Chỉ dùng cột kỳ này.

| Khóa | Nội dung |
|---|---|
| `luu_chuyen_tien` | `ky`, `don_vi` (tỷ đồng), `nguon`, `tien_dau_ky`, `kinh_doanh`, `dau_tu`, `tai_chinh`, `chenh_lech_ty_gia`, `tien_cuoi_ky`; `chi_tiet.{kinh_doanh,dau_tu,tai_chinh}` = `[[nhãn, số]]`, xếp theo độ lớn. Số âm = tiền ra |
| `thac_nuoc` | `ky`, `don_vi`, `nguon`, `buoc` = `[[nhãn, số]]`: doanh thu thuần, giá vốn, chi phí bán hàng và quản lý, tài chính và liên kết, lợi nhuận khác, thuế, bước cuối là lợi nhuận sau thuế; `co_dong_me` |

`kiem_tra_dn.py` báo LỖI khi: đầu kỳ + 3 dòng tiền + tỷ giá lệch cuối kỳ quá 2 tỷ, chi tiết cộng lại lệch dòng tổng quá 2 tỷ,
các bước thác nước cộng lại lệch lợi nhuận sau thuế quá 2 tỷ, hoặc nguồn chưa khai báo.

## Quy trình làm một hồ sơ mới

1. Lấy số từ công bố chính thức: website quan hệ cổ đông của doanh nghiệp, HOSE, HNX, VSDC. Báo cáo phân tích của công ty chứng khoán dùng được khi nó là tệp công khai. Báo chí chỉ dùng khi thuật lại công bố, và phải ghi tên tờ báo.
2. Không dùng API nội bộ của công ty chứng khoán hay trang dữ liệu trả phí.
3. Ghi mọi số vào script `tools/dn/dn_<ma>.py`, theo khuôn `dn_fpt.py`. Thư viện `dnlib.py` tự kiểm tra: id quan hệ phải tồn tại, khóa nguồn phải tồn tại, đúng một thực thể `trungtam`.
4. Có hai nguồn lệch nhau thì ghi vào `doi_chieu`. Số tự tính thì ghi công thức.
5. Chụp thử ở 1440 px và 390 px. Không được có tràn ngang hay lỗi Console.
6. Mở PR trên nhánh `claude/dn-<ma>`. Minh duyệt rồi mới gộp.
