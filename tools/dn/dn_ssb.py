from dnlib import Ho
h = Ho('SSB', 'Ngân hàng TMCP Đông Nam Á', 'seabank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('antd1126', 'An ninh Thủ đô — SeABank lãi trước thuế 3.940 tỷ 9 tháng, tổng tài sản vượt 429.376 tỷ', '05/11/2026', 'https://anninhthudo.vn/seabank-lai-truoc-thue-3940-ty-dong-9-thang-dau-nam-tong-tai-san-vuot-429376-ty-dong-post674651.antd')
h.src('dnse0926', 'DNSE — Người thân lãnh đạo SeABank đăng ký bán 8 triệu cổ phiếu SSB', '20/09/2026', 'https://www.dnse.com.vn/senses/tin-tuc/nguoi-than-lanh-dao-seabank-dang-ky-ban-8-trieu-co-phieu-ssb-35286901', 'Tổng hợp thị trường')
h.src('vb_tg', 'Vietbao — SeABank lãi gần 3.940 tỷ sau 9 tháng, tiền gửi khách hàng giảm gần một nửa', '11/2026', 'https://vietbao.vn/seabank-lai-truoc-thue-gan-3940-ty-dong-sau-9-thang-tien-gui-khach-hang-giam-gan-mot-nua-614105.html')
h.src('ssb_dh26', 'SeABank — Tài liệu ĐHĐCĐ thường niên 2026', '2026', 'https://cloud-cdn.seabank.com.vn/seabank-web/TAI%20LIEU%20DHDCD%202026_VN_ver%205.1.pdf', 'Doanh nghiệp tự công bố')
h.d['gioi_thieu'] = 'Ngân hàng tư nhân gắn với gia đình bà Nguyễn Thị Nga (Tập đoàn BRG). Quy mô nhỏ hơn các ngân hàng VN30 khác (tổng tài sản khoảng 430.000 tỷ). Người thân lãnh đạo liên tục bán bớt cổ phiếu trong 2026.'
h.ent('ssb', 'Ngân hàng TMCP Đông Nam Á', 'ngan_hang', ma='SSB', san='HOSE', ngan='SeABank', trungtam=True, mo_ta='NHNN chấp thuận tăng vốn điều lệ từ 34.288 lên 34.688 tỷ đồng ngày 28/10/2026.')
h.ent('ntn', 'Nguyễn Thị Nga', 'ca_nhan', vai='Phó Chủ tịch thường trực HĐQT')
h.ent('ltt', 'Lê Thu Thủy', 'ca_nhan', vai='Phó Chủ tịch HĐQT; con gái bà Nguyễn Thị Nga')
h.ent('lta', 'Lê Tuấn Anh', 'ca_nhan', vai='Con trai bà Nguyễn Thị Nga; cổ đông', an_vai=True)
D = ('dnse0926',)
h.rel('lta', 'ssb', 'so_huu', 1.1, '09/2026', D, ghi='Gần 38,2 triệu cổ phiếu; đăng ký bán 8 triệu, nếu xong còn 0,869%.')
h.rel('ntn', 'ssb', 'lanh_dao', ngay='09/2026', src=D, chuc='Phó Chủ tịch thường trực HĐQT')
h.rel('ltt', 'ssb', 'lanh_dao', ngay='09/2026', src=D, chuc='Phó Chủ tịch HĐQT')
h.rel('ltt', 'ntn', 'gia_dinh', src=D, chuc='Con gái')
h.rel('lta', 'ntn', 'gia_dinh', src=D, chuc='Con trai')
h.d['kiem_soat'] = dict(nhom=['ntn', 'ltt', 'lta'], ten_nhom='Gia đình bà Nguyễn Thị Nga', chu_thich_co_dong='Chỉ có tỷ lệ của ông Lê Tuấn Anh (09/2026).', nguon_co_dong=['dnse0926'],
    ghi_chu='Gia đình bà Nga giữ hai ghế Phó Chủ tịch HĐQT. Tỷ lệ sở hữu của bà Nga, bà Thủy và BRG chưa có từ nguồn công khai đã đọc.', nguon=['dnse0926'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 3940, 'tỷ đồng', '9T/2026', ('antd1126',)),
               F('Tổng tài sản', 429376, 'tỷ đồng', '30/09/2026', ('antd1126',), ghi='+8,31% từ đầu năm'),
               F('Dư nợ tín dụng', 272634, 'tỷ đồng', '30/09/2026', ('antd1126',), ghi='+11,3%'),
               F('Tỷ lệ nợ xấu', 2.28, '%', '30/09/2026', ('antd1126',))]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='6T/2026', gia_tri=2625, so_quy=2, nguon=['antd1126'], cach_tinh='= 9T (3.940) − Q3 (≈1.315)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=1315, nguon=['antd1126'], ghi='+37,5%')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 1315, 'tỷ đồng', 'Q3/2026', ('antd1126',), ghi='+37,5%'),
              F('Thu nhập lãi thuần', 7132, 'tỷ đồng', '9T/2026', ('antd1126',), ghi='103% kế hoạch 9 tháng'),
              F('Lợi nhuận trước thuế', 3940, 'tỷ đồng', '9T/2026', ('antd1126',))]
tc['can_doi'] = [F('Tiền gửi và giấy tờ có giá', 242809, 'tỷ đồng', '30/09/2026', ('antd1126',), ghi='+9,48%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Cơ cấu huy động', noi_dung='Báo chí nêu tiền gửi khách hàng giảm gần một nửa, bù bằng nguồn vốn khác.', nguon=['vb_tg']),
                 dict(muc='Người thân lãnh đạo bán cổ phiếu', noi_dung='Ông Lê Tuấn Anh và một số lãnh đạo đăng ký bán cổ phiếu trong 2026.', nguon=['dnse0926'])]
for a in (('2026-09-20', 'Ông Lê Tuấn Anh đăng ký bán 8 triệu cổ phiếu SSB', 'von', D),
          ('2026-10-28', 'NHNN chấp thuận tăng vốn điều lệ lên 34.688 tỷ', 'von', ('antd1126',)),
          ('2026-11-05', 'KQKD 9 tháng: LNTT 3.940 tỷ; nợ xấu 2,28%', 'ket_qua', ('antd1126',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tiền gửi khách hàng', cac_so=[('Tiền gửi và giấy tờ có giá +9,48%', 'An ninh Thủ đô', 'antd1126'), ('Tiền gửi khách hàng giảm gần một nửa', 'Vietbao', 'vb_tg')], ket_luan='Hai chỉ tiêu khác nhau (tổng gồm giấy tờ có giá và tiền gửi tổ chức tín dụng); cần BCTC quý III để tách.')]
h.d['chua_co'] = ['Tỷ lệ sở hữu của bà Nguyễn Thị Nga, bà Lê Thu Thủy và Tập đoàn BRG.', 'Chủ tịch HĐQT và Tổng Giám đốc 2026.', 'Kế hoạch lợi nhuận 2026.', 'CAR.']
h.save()
