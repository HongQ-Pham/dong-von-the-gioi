from dnlib import Ho
h = Ho('SHB', 'Ngân hàng TMCP Sài Gòn – Hà Nội', 'shb.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnn1026', 'Việt Nam News — SHB báo lợi nhuận tăng 17%, hoàn tất phát hành cổ phiếu', '10/2026', 'https://vietnamnews.vn/economy/1802316/shb-reports-17-profit-growth-completes-share-issuance.html')
h.src('vcci1024', 'VCCI — Tập đoàn T&T sở hữu gần 8% cổ phần SHB (danh sách cổ đông trên 1%)', '25/10/2024', 'https://vcci.com.vn/tin-tuc/tap-doan-tt-so-huu-gan-8-co-phan-shb')
h.src('cafef0726', 'CafeF — SHB lãi hơn 9.000 tỷ trong 6 tháng, hoàn thành 51% kế hoạch năm', '31/07/2026', 'https://cafef.vn/shb-lai-hon-9000-ty-dong-trong-6-thang-hoan-thanh-51-ke-hoach-nam-188260731123736395.chn')
h.src('vnn_q1', 'VietNamNet — Quý I/2026, SHB báo lãi trước thuế 4.656 tỷ', '04/2026', 'https://vietnamnet.vn/quy-i-2026-ngan-hang-shb-bao-lai-truoc-thue-4-656-ty-dong-2515004.html')
h.d['gioi_thieu'] = 'Ngân hàng do gia đình ông Đỗ Quang Hiển và Tập đoàn T&T chi phối. Chi phí hoạt động thấp nhất nhóm (CIR ≈19%). Năm 2026 hoàn tất phát hành 750 triệu cổ phiếu, vốn điều lệ vượt 53.400 tỷ.'
h.ent('shb', 'Ngân hàng TMCP Sài Gòn – Hà Nội', 'ngan_hang', ma='SHB', san='HOSE', ngan='SHB', trungtam=True, mo_ta='Vốn điều lệ hơn 53.400 tỷ đồng sau đợt phát hành 750 triệu cổ phiếu (2026).')
h.ent('dqh', 'Đỗ Quang Hiển', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('dqv', 'Đỗ Quang Vinh', 'ca_nhan', vai='Con trai ông Đỗ Quang Hiển; cổ đông', an_vai=True)
h.ent('dvq', 'Đỗ Vinh Quang', 'ca_nhan', vai='Con trai ông Đỗ Quang Hiển; cổ đông', an_vai=True)
h.ent('dtth', 'Đỗ Thị Thu Hà', 'ca_nhan', vai='Cổ đông trên 1%', an_vai=True)
h.ent('tt', 'CTCP Tập đoàn T&T', 'holding', ngan='T&T Group', mo_ta='Tập đoàn do ông Đỗ Quang Hiển sáng lập.')
h.ent('shs', 'CTCP Chứng khoán Sài Gòn – Hà Nội (SHS)', 'cong_ty', nganh='Chứng khoán', ngan='SHS')
V = ('vcci1024',)
h.rel('tt', 'shb', 'so_huu', 7.85, '10/2024', V)
h.rel('dqh', 'shb', 'so_huu', 2.72, '10/2024', V)
h.rel('dqv', 'shb', 'so_huu', 2.77, '10/2024', V)
h.rel('dvq', 'shb', 'so_huu', 2.93, '10/2024', V)
h.rel('dtth', 'shb', 'so_huu', 2.03, '10/2024', V)
h.rel('shs', 'shb', 'so_huu', 1.46, '10/2024', V)
h.rel('dqh', 'tt', 'lanh_dao', src=V, chuc='Người sáng lập')
h.rel('dqv', 'dqh', 'gia_dinh', src=V, chuc='Con trai', tin='trung_binh')
h.rel('dvq', 'dqh', 'gia_dinh', src=V, chuc='Con trai', tin='trung_binh')
h.rel('dqh', 'shb', 'lanh_dao', src=V, chuc='Chủ tịch HĐQT')
h.d['kiem_soat'] = dict(nhom=['dqh', 'dqv', 'dvq', 'tt'], ten_nhom='Gia đình ông Đỗ Quang Hiển và T&T', chu_thich_co_dong='Danh sách cổ đông trên 1% công bố 10/2024; chưa có danh sách mới sau đợt phát hành 2026.', nguon_co_dong=['vcci1024'],
    ghi_chu='Ông Hiển, hai con trai và T&T cộng lại khoảng 16,3% (10/2024). Thêm Thủ công mỹ nghệ và người liên quan 2,44%, SHS 1,46%.', nguon=['vcci1024'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 14300, 'tỷ đồng', '9T/2026', ('vnn1026',), 'trung_binh', 'Ước tính; +17%; ≈81% kế hoạch năm'),
               F('Tổng tài sản', 993500, 'tỷ đồng', '30/09/2026', ('vnn1026',), ghi='+11,4% từ cuối 2025'),
               F('Dư nợ tín dụng', 678500, 'tỷ đồng', '30/09/2026', ('vnn1026',), ghi='+9,5%'),
               F('Huy động thị trường 1', 720800, 'tỷ đồng', '30/09/2026', ('vnn1026',), ghi='+12,2%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=4656, nguon=['vnn_q1'])]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 4656, 'tỷ đồng', 'Q1/2026', ('vnn_q1',)),
              F('Tổng thu nhập hoạt động', 26300, 'tỷ đồng', '9T/2026', ('vnn1026',), ghi='+16%; ngoài lãi ≈30%'),
              F('ROE', 25.9, '%', '9T/2026', ('vnn1026',), 'trung_binh', 'Ước tính'),
              F('CIR', 19.2, '%', '9T/2026', ('vnn1026',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Tập trung sở hữu gia đình', noi_dung='Nhóm ông Đỗ Quang Hiển và T&T chi phối HĐQT; tỷ lệ công khai mới nhất là 10/2024.', nguon=['vcci1024'])]
for a in (('2026-07-31', 'KQKD 6 tháng: lãi hơn 9.000 tỷ, đạt 51% kế hoạch năm', 'ket_qua', ('cafef0726',)),
          ('2026-10', 'Hội nghị nhà đầu tư: LNTT 9 tháng ước 14.300 tỷ; hoàn tất phát hành 750 triệu cổ phiếu', 'ket_qua', ('vnn1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Tỷ lệ nợ xấu và CAR 30/09/2026.', 'Danh sách cổ đông trên 1% sau đợt phát hành 2026.', 'Tổng Giám đốc 2026.', 'LNTT Q2 và Q3/2026 tách riêng (số 6 tháng chỉ có "hơn 9.000 tỷ").']
h.save()
