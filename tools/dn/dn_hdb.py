from dnlib import Ho
h = Ho('HDB', 'Ngân hàng TMCP Phát triển TP.HCM', 'hdbank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnba1126', 'Hiệp hội Ngân hàng — HDBank: LNTT 9 tháng đạt 18.379 tỷ, tăng 24,2%', '03/11/2026', 'https://vnba.org.vn/vi/hdbank--loi-nhuan-truoc-thue-9-thang-dat-18-379-ty-dong--tang-24-2-24129.htm')
h.src('vnb0625', 'VnBusiness — Sovico điều chỉnh tỷ lệ sở hữu tại HDBank', '25/06/2025', 'https://vnbusiness.vn/sovico-dieu-chinh-ty-le-so-huu-tai-hdbank-de-tuan-thu-quy-dinh-moi.html')
h.src('plo0426', 'Pháp Luật TP.HCM — ĐHĐCĐ HDBank 2026: lợi nhuận tăng 41%', '04/2026', 'https://plo.vn/dhdcd-hdbank-2026-loi-nhuan-tang-41-quy-mo-gan-12-trieu-ty-thu-hut-nha-dau-tu-ngoai-post905797.html')
h.src('vt_lq', 'VietTimes — HDBank cho nhóm công ty liên quan lãnh đạo vay hơn 10.000 tỷ', '11/2026', 'https://viettimes.vn/hdbank-cho-nhom-cong-ty-lien-quan-lanh-dao-ngan-hang-vay-hon-10000-ty-post207772.html')
h.d['gioi_thieu'] = 'Ngân hàng thuộc hệ sinh thái Sovico (bà Nguyễn Thị Phương Thảo, Vietjet). Mảng tài chính tiêu dùng HD Saison và chứng khoán HDS. Tín dụng tăng gần 29% trong 9 tháng 2026; báo chí nêu dư nợ lớn cho công ty liên quan lãnh đạo.'
h.ent('hdb', 'Ngân hàng TMCP Phát triển TP.HCM', 'ngan_hang', ma='HDB', san='HOSE', ngan='HDBank', trungtam=True, mo_ta='Vốn điều lệ 65.069 tỷ đồng sau cổ tức cổ phiếu và cổ phiếu thưởng 30% (2026).')
h.ent('sovico', 'CTCP Tập đoàn Sovico', 'holding', ngan='Sovico')
h.ent('ntpt', 'Nguyễn Thị Phương Thảo', 'ca_nhan', vai='Phó Chủ tịch thường trực HĐQT; Chủ tịch Sovico')
h.ent('kbh', 'Kim Byoungho', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('pvd', 'Phạm Văn Đẩu', 'ca_nhan', vai='Cổ đông trên 1%', an_vai=True)
h.ent('ddt', 'Đào Duy Tường', 'ca_nhan', vai='Cổ đông trên 1%', an_vai=True)
h.ent('hfic', 'Công ty Đầu tư Tài chính Nhà nước TP.HCM (HFIC)', 'nha_nuoc', ngan='HFIC')
h.ent('bg', 'Baillie Gifford Pacific Fund', 'holding', ngan='Baillie Gifford', nuoc_ngoai=True)
h.ent('hdsaison', 'Công ty Tài chính TNHH HD SAISON', 'cong_ty', nganh='Tài chính tiêu dùng', ngan='HD SAISON')
h.ent('hds', 'CTCP Chứng khoán HD (HDS)', 'cong_ty', nganh='Chứng khoán', ngan='HDS')
S = ('vnb0625',)
h.rel('sovico', 'hdb', 'so_huu', 14.281, '11/03/2025', S, 'trung_binh', 'Người liên quan của Sovico thêm 4,961% (cả nhóm 19,272%). Sovico dự kiến bán 50 triệu cổ phiếu 06–07/2025 để tuân thủ trần sở hữu mới.')
h.rel('ntpt', 'hdb', 'so_huu', 3.725, '11/03/2025', S)
h.rel('ntpt', 'sovico', 'lanh_dao', src=S, chuc='Chủ tịch HĐQT Sovico')
h.rel('pvd', 'hdb', 'so_huu', 4.315, '11/03/2025', S)
h.rel('ddt', 'hdb', 'so_huu', 2.728, '11/03/2025', S)
h.rel('hfic', 'hdb', 'so_huu', 2.666, '11/03/2025', S)
h.rel('bg', 'hdb', 'so_huu', 1.937, '11/03/2025', S)
h.rel('kbh', 'hdb', 'lanh_dao', ngay='04/2026', src=('plo0426',), chuc='Chủ tịch HĐQT')
h.rel('ntpt', 'hdb', 'lanh_dao', ngay='04/2026', src=('plo0426',), chuc='Phó Chủ tịch thường trực HĐQT')
h.rel('hdb', 'hdsaison', 'so_huu', None, '2026', ('vnba1126',), 'trung_binh', 'Công ty con; tỷ lệ chưa có từ nguồn đã đọc.')
h.rel('hdb', 'hds', 'so_huu', None, '2026', ('vnba1126',), 'trung_binh', 'Công ty liên quan; HDS chuẩn bị IPO quý IV/2026.')
h.d['kiem_soat'] = dict(nhom=['sovico', 'ntpt'], ten_nhom='Nhóm Sovico (bà Nguyễn Thị Phương Thảo)', chu_thich_co_dong='Danh sách cổ đông trên 1% tại 11/03/2025; chưa có danh sách 2026.', nguon_co_dong=['vnb0625'],
    ghi_chu='Sovico và người liên quan 19,272% cộng bà Thảo 3,725% là khoảng 23% (03/2025), trước đợt Sovico giảm sở hữu. Số hiện tại cần danh sách mới.', nguon=['vnb0625'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 18379, 'tỷ đồng', '9T/2026', ('vnba1126',), ghi='+24,2%; ≈61% kế hoạch 30.100 tỷ'),
               F('Tổng tài sản hợp nhất', 1143000, 'tỷ đồng', '30/09/2026', ('vnba1126',), ghi='+22,7% từ đầu năm'),
               F('Dư nợ tín dụng', 756000, 'tỷ đồng', '30/09/2026', ('vnba1126',), ghi='+28,55%'),
               F('Tỷ lệ nợ xấu hợp nhất', 2.55, '%', '30/09/2026', ('vnba1126',), ghi='Riêng lẻ 2,45%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='6T/2026', gia_tri=13188, so_quy=2, nguon=['vnba1126'], cach_tinh='= 9T (18.379) − Q3 (5.191)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=5191, nguon=['vnba1126'])]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 5191, 'tỷ đồng', 'Q3/2026', ('vnba1126',)),
              F('Tổng thu nhập hoạt động', 34062, 'tỷ đồng', '9T/2026', ('vnba1126',), ghi='+12,2%'),
              F('Lợi nhuận trước thuế', 18379, 'tỷ đồng', '9T/2026', ('vnba1126',), ghi='+24,2%'),
              F('ROE', 22.8, '%', '9T/2026', ('vnba1126',)),
              F('Lợi nhuận trước thuế kế hoạch', 30100, 'tỷ đồng', 'Năm 2026', ('plo0426',), ghi='+41%; cổ tức dự kiến 30%')]
tc['can_doi'] = [F('Tổng huy động', 1024000, 'tỷ đồng', '30/09/2026', ('vnba1126',)),
                 F('Vốn chủ sở hữu', 94304, 'tỷ đồng', '30/09/2026', ('vnba1126',)),
                 F('Hệ số an toàn vốn (CAR)', 13.9, '%', '30/09/2026', ('vnba1126',)),
                 F('LNTT HD SAISON', 1184, 'tỷ đồng', '9T/2026', ('vnba1126',), ghi='+8,7%'),
                 F('LNTT Chứng khoán HD', 2241, 'tỷ đồng', '9T/2026', ('vnba1126',), ghi='66% kế hoạch')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Cho vay bên liên quan', noi_dung='Báo chí nêu nhóm công ty liên quan lãnh đạo ngân hàng vay hơn 10.000 tỷ đồng.', nguon=['vt_lq']),
                 dict(muc='Tín dụng tăng nhanh, nợ xấu trên 2,5%', noi_dung='Tín dụng +28,55% trong 9 tháng; nợ xấu hợp nhất 2,55%.', nguon=['vnba1126'])]
for a in (('2026-04', 'ĐHĐCĐ: kế hoạch LNTT trên 30.100 tỷ (+41%), cổ tức 30%', 'quan_tri', ('plo0426',)),
          ('2026-11-03', 'KQKD 9 tháng: LNTT 18.379 tỷ; vốn điều lệ lên 65.069 tỷ', 'ket_qua', ('vnba1126',))):
    h.ev(*a)
h.d['chua_co'] = ['Danh sách cổ đông trên 1% năm 2026 (sau khi Sovico giảm sở hữu).', 'Tỷ lệ sở hữu tại HD SAISON, Vikki Bank, HDS.', 'Tổng Giám đốc 2026.']
h.save()
