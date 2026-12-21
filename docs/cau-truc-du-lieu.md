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
