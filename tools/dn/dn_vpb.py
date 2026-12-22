from dnlib import Ho
h = Ho('VPB', 'Ngân hàng TMCP Việt Nam Thịnh Vượng', 'vpbank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vpb_q3', 'VPBank — Thông cáo: Lợi nhuận gần 30.000 tỷ sau 9 tháng, tăng gần 47%', '19/10/2026', 'https://www.vpbank.com.vn/tin-tuc/thong-cao-bao-chi/2026/vpbank-dat-loi-nhuan-gan-30000-ty-dong-sau-9-thang-tang-gan-47-so-voi-cung-ky-nam-ngoai', 'Doanh nghiệp tự công bố')
h.src('vnf0726', 'VietnamFinance — VPBank đón thêm cổ đông cá nhân nắm trên 1% vốn', '27/07/2026', 'https://vietnamfinance.vn/vpbank-don-them-co-dong-ca-nhan-nam-giu-tren-1-von-dieu-le-d148161.html')
h.src('vpb_ar25', 'VPBank — Báo cáo thường niên 2025 (Vietstock lưu)', '30/03/2026', 'https://static2.vietstock.vn/vietstock/2026/3/30/20260330___vpb___bao_cao_thuong_nien_2025.pdf', 'Doanh nghiệp tự công bố')
h.d['gioi_thieu'] = 'Ngân hàng tư nhân có quy mô tín dụng lớn nhất nhóm tư nhân, sở hữu FE Credit (tài chính tiêu dùng), chứng khoán VPBankS và bảo hiểm OPES. Gia đình Chủ tịch Ngô Chí Dũng và người liên quan nắm hơn một phần ba vốn; SMBC (Nhật Bản) giữ 15%.'
h.ent('vpb', 'Ngân hàng TMCP Việt Nam Thịnh Vượng', 'ngan_hang', ma='VPB', san='HOSE', ngan='VPBank', trungtam=True, mo_ta='Vốn điều lệ 100.000 tỷ đồng (10/2026); dự kiến lên 106.244 tỷ sau đợt phát hành riêng lẻ hơn 624 triệu cổ phiếu cho một nhà đầu tư nước ngoài.')
h.ent('ncd', 'Ngô Chí Dũng', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('ncd_lq', 'Người liên quan của ông Ngô Chí Dũng', 'holding', ngan='Người liên quan ông Dũng', mo_ta='Nhóm cá nhân và tổ chức liên quan theo công bố của ngân hàng; không phải một pháp nhân.')
h.ent('smbc', 'Sumitomo Mitsui Banking Corporation (SMBC)', 'ngan_hang', ngan='SMBC', nuoc_ngoai=True, nganh='Ngân hàng Nhật Bản')
h.ent('fec', 'Công ty Tài chính TNHH MTV Ngân hàng Việt Nam Thịnh Vượng (FE Credit)', 'cong_ty', nganh='Tài chính tiêu dùng', ngan='FE Credit')
V = ('vnf0726',)
h.rel('ncd', 'vpb', 'so_huu', 4.14, '08/07/2026', V, ghi='328,5 triệu cổ phiếu.')
h.rel('ncd_lq', 'vpb', 'so_huu', 29.5, '08/07/2026', V, ghi='2,34 tỷ cổ phiếu; cộng ông Dũng là 33,64%.')
h.rel('ncd_lq', 'ncd', 'gia_dinh', src=V, chuc='Người liên quan')
h.rel('smbc', 'vpb', 'so_huu', 15.0, '08/07/2026', V, ghi='Gần 1,2 tỷ cổ phiếu; cổ đông tổ chức lớn nhất.')
h.rel('ncd', 'vpb', 'lanh_dao', ngay='07/2026', src=V, chuc='Chủ tịch HĐQT')
h.rel('vpb', 'fec', 'so_huu', None, '2026', ('vpb_ar25',), 'trung_binh', 'Công ty con; VPBank đã bán 49% cho SMBC Consumer Finance năm 2021 (tỷ lệ hiện tại cần đối chiếu báo cáo thường niên).')
h.d['kiem_soat'] = dict(nhom=['ncd', 'ncd_lq'], ten_nhom='Ông Ngô Chí Dũng và người liên quan', chu_thich_co_dong='Danh sách cổ đông trên 1% hiệu lực 08/07/2026.', nguon_co_dong=['vnf0726'],
    ghi_chu='Nhóm ông Dũng nắm 33,64%, đủ quyền phủ quyết các nghị quyết cần 65% phiếu. Có 5 cổ đông tổ chức trên 1% nhưng báo chỉ nêu tên SMBC.', nguon=['vnf0726'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế hợp nhất', 30000, 'tỷ đồng', '9T/2026', ('vpb_q3',), 'trung_binh', 'Ngân hàng công bố "gần 30.000 tỷ"; +47%; đạt 72,4% kế hoạch.'),
               F('Tổng tài sản hợp nhất', 1600000, 'tỷ đồng', '30/09/2026', ('vpb_q3',), 'trung_binh', '"Hơn 1,6 triệu tỷ"; +27,8% từ đầu năm.'),
               F('Dư nợ tín dụng (ngân hàng mẹ)', 1100000, 'tỷ đồng', '30/09/2026', ('vpb_q3',), 'trung_binh', '"1,1 triệu tỷ"; +gần 30%.'),
               F('Tỷ lệ nợ xấu (ngân hàng mẹ, TT31)', 2.0, '%', '30/09/2026', ('vpb_q3',), 'trung_binh', '"Khoảng 2%"; hợp nhất dưới 3%.')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q3/2026', gia_tri=11000, nguon=['vpb_q3'], tin_cay='trung_binh', ghi='"Hơn 11.000 tỷ"; quý kỷ lục thứ hai liên tiếp')]
tc['kqkd'] = [F('Lợi nhuận trước thuế hợp nhất', 11000, 'tỷ đồng', 'Q3/2026', ('vpb_q3',), 'trung_binh', '"Hơn 11.000 tỷ"'),
              F('Tổng thu nhập hoạt động (ngân hàng mẹ)', 48900, 'tỷ đồng', '9T/2026', ('vpb_q3',), ghi='+32,6%'),
              F('Lợi nhuận ngân hàng mẹ', 25200, 'tỷ đồng', '9T/2026', ('vpb_q3',), 'trung_binh', '+gần 48%; thông cáo không ghi rõ trước hay sau thuế.'),
              F('Hệ số an toàn vốn (CAR, Basel II)', 13.0, '%', '30/09/2026', ('vpb_q3',), 'trung_binh', '"Trên 13%"')]
tc['can_doi'] = [F('Tiền gửi khách hàng và giấy tờ có giá', 987000, 'tỷ đồng', '30/09/2026', ('vpb_q3',), ghi='+34,2% từ đầu năm')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Tăng trưởng tín dụng nhanh', noi_dung='Dư nợ ngân hàng mẹ tăng gần 30% trong 9 tháng, gấp đôi mức chung của ngành.', nguon=['vpb_q3']),
                 dict(muc='Nợ xấu hợp nhất', noi_dung='Nợ xấu hợp nhất gần 3%, cao hơn ngân hàng mẹ do FE Credit.', nguon=['vpb_q3'])]
for a in (('2026-07-08', 'Cập nhật danh sách cổ đông trên 1%: thêm một cá nhân nắm 1,24%', 'von', V),
          ('2026-10-19', 'KQKD 9 tháng: LNTT hợp nhất gần 30.000 tỷ, vốn điều lệ lên 100.000 tỷ', 'ket_qua', ('vpb_q3',))):
    h.ev(*a)
h.d['chua_co'] = ['Tên nhà đầu tư nước ngoài trong đợt phát hành riêng lẻ hơn 624 triệu cổ phiếu (báo nước ngoài 09/2026 đưa tin SMBC đang đàm phán tăng sở hữu, chưa xác nhận).', 'Tỷ lệ sở hữu tại FE Credit, VPBankS, OPES.', 'Tên 4 cổ đông tổ chức còn lại trên 1%.', 'Tổng Giám đốc và danh sách HĐQT 2026.']
h.save()
