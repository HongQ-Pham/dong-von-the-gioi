# Lịch sử dòng vốn và giá

Nhánh này do lịch tự động ghi, chỉ thêm, không xóa. Mỗi lần ghi là một commit nên xem lại được mọi phiên bản cũ.

- `dong-von.csv`: `chuoi`, `ky` (ngày phiên, hoặc ngày cuối tuần với Nhật Bản), `gia_tri_rong` (bản tệ, dương là vốn vào ròng; riêng `JP_mua_rong_nuoc_ngoai_tuan` dương là người Nhật mua ròng chứng khoán nước ngoài), `don_vi`, `nguon`, `lay_luc` (UTC), `da_sua` (số lần nguồn sửa lại số).
- `gia/<ngày>.csv`: mỗi dòng là một lần giá đổi. `gio_cua_gia` là giờ nguồn gắn cho giá, với một số mã chỉ là giờ mở phiên.

Giá lấy từ điểm cuối không chính thức của Yahoo Finance: dùng để theo dõi, không nên trích trong công trình khoa học. Khối ngoại Việt Nam lấy qua VNDirect, là bên phân phối lại số của các sở giao dịch.

- `yeu-to/<tên>.csv`: lịch sử ngày của VIX, DXY, lợi suất Mỹ, S&P 500, USD/VND, VN-Index và dòng vốn khối ngoại (VN_NGOAI), lấy mỗi ngày một lần.
- `du-bao.csv`: sổ dự báo khối ngoại theo tuần. Dự báo ghi trước khi tuần có kết quả, không sửa lại; kết quả thực tế điền sau.
