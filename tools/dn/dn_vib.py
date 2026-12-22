from dnlib import Ho
h = Ho('VIB', 'Ngân hàng TMCP Quốc tế Việt Nam', 'vib.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnp1026', 'VietnamPlus — VIB đạt gần 7.600 tỷ lợi nhuận 9 tháng', '28/10/2026', 'https://www.vietnamplus.vn/vib-dat-7600-ty-dong-loi-nhuan-9-thang-tiep-tuc-nang-cao-hieu-qua-hoat-dong-post1144805.vnp')
h.src('tcct0824', 'Tạp chí Công thương — Chủ tịch VIB và người liên quan nắm hơn 20% vốn', '09/08/2024', 'https://tapchicongthuong.vn/ngan-hang-vib--chu-tich-hdqt-va-nguoi-co-lien-quan-nam-hon-20--von-124864.htm')
h.src('vnb0325', 'VnBusiness — CBA rút khỏi VIB sau khi bán 4,4% cổ phần', '05/03/2025', 'https://vnbusiness.vn/cba-cua-uc-rut-khoi-vib-sau-khi-ban-44-co-phan.html')
h.src('tt0325', 'Tuổi Trẻ — Lộ diện "cá mập" mua cổ phiếu VIB khi ngân hàng Úc rút vốn', '08/03/2025', 'https://tuoitre.vn/lo-dien-ca-map-chi-hang-nghin-ti-dong-mua-co-phieu-vib-khi-ngan-hang-uc-rut-von-20250308220944116.htm')
h.d['gioi_thieu'] = 'Ngân hàng bán lẻ mạnh về cho vay mua nhà, ô tô và thẻ. Commonwealth Bank of Australia (CBA) rút hết vốn ngày 05/03/2025 sau 15 năm. Gia đình Chủ tịch Đặng Khắc Vỹ và hai công ty liên quan nắm khoảng 20,8% (06/2024).'
h.ent('vib', 'Ngân hàng TMCP Quốc tế Việt Nam', 'ngan_hang', ma='VIB', san='HOSE', ngan='VIB', trungtam=True)
h.ent('dkv', 'Đặng Khắc Vỹ', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tth', 'Trần Thị Thảo Hiền', 'ca_nhan', vai='Vợ ông Đặng Khắc Vỹ; cổ đông', an_vai=True)
h.ent('beston', 'CTCP Beston', 'cong_ty', ngan='Beston', mo_ta='Công ty liên quan ông Đặng Khắc Vỹ.')
h.ent('funderra', 'CTCP Funderra', 'cong_ty', ngan='Funderra', mo_ta='Công ty liên quan ông Đặng Khắc Vỹ.')
h.ent('dxh', 'Đỗ Xuân Hoàng', 'ca_nhan', vai='Thành viên HĐQT; cổ đông', an_vai=True)
h.ent('pyn', 'PYN Elite Fund', 'holding', ngan='PYN Elite', nuoc_ngoai=True)
h.ent('cba', 'Commonwealth Bank of Australia', 'ngan_hang', ngan='CBA', nuoc_ngoai=True, mo_ta='Cựu cổ đông chiến lược (2010–03/2025).')
T = ('tcct0824',)
h.rel('dkv', 'vib', 'so_huu', 4.949, '28/06/2024', T)
h.rel('tth', 'vib', 'so_huu', 4.928, '28/06/2024', T)
h.rel('beston', 'vib', 'so_huu', 4.681, '28/06/2024', T)
h.rel('funderra', 'vib', 'so_huu', 4.680, '28/06/2024', T)
h.rel('tth', 'dkv', 'gia_dinh', src=T, chuc='Vợ')
h.rel('dkv', 'beston', 'gop_von', None, '2024', T, 'trung_binh', 'Công bố là bên liên quan; quan hệ sở hữu cụ thể chưa nêu.')
h.rel('dkv', 'funderra', 'gop_von', None, '2024', T, 'trung_binh', 'Công bố là bên liên quan; quan hệ sở hữu cụ thể chưa nêu.')
h.rel('dxh', 'vib', 'so_huu', 9.3, '28/06/2024', T, ghi='Gồm người liên quan.')
h.rel('pyn', 'vib', 'so_huu', 1.8, '03/2025', ('tt0325',), 'trung_binh', 'Mua 54 triệu cổ phiếu khi CBA thoái vốn.')
h.rel('cba', 'vib', 'so_huu', 0, '05/03/2025', ('vnb0325',), ghi='Đã bán hết; từng nắm 19,84% (06/2024).')
h.rel('dkv', 'vib', 'lanh_dao', src=T + ('tt0325',), chuc='Chủ tịch HĐQT')
h.d['kiem_soat'] = dict(nhom=['dkv', 'tth', 'beston', 'funderra'], ten_nhom='Ông Đặng Khắc Vỹ, vợ và hai công ty liên quan', chu_thich_co_dong='Tỷ lệ tại 28/06/2024; chưa có danh sách cổ đông trên 1% sau khi CBA rút.', nguon_co_dong=['tcct0824'],
    ghi_chu='Nhóm ông Vỹ 20,77% (06/2024). Sau khi CBA bán 19,84% (09/2024–03/2025), nhóm này thành cổ đông chi phối duy nhất có công bố.', nguon=['tcct0824', 'vnb0325'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 7600, 'tỷ đồng', '9T/2026', ('vnp1026',), 'trung_binh', '"Gần 7.600 tỷ"; +8%'),
               F('Tổng tài sản', 600000, 'tỷ đồng', '30/09/2026', ('vnp1026',), 'trung_binh', '"Gần 600.000 tỷ"; +8%'),
               F('Cho vay khách hàng', 411000, 'tỷ đồng', '30/09/2026', ('vnp1026',), 'trung_binh', '"Hơn 411.000 tỷ"; +8%'),
               F('Tỷ lệ nợ xấu', 2.29, '%', '30/09/2026', ('vnp1026',))]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = []
tc['kqkd'] = [F('Tổng thu nhập hoạt động', 17300, 'tỷ đồng', '9T/2026', ('vnp1026',), ghi='+18%; ngoài lãi 23%'),
              F('Chi phí hoạt động', 5300, 'tỷ đồng', '9T/2026', ('vnp1026',), ghi='−2%'),
              F('Chi phí dự phòng', 4300, 'tỷ đồng', '9T/2026', ('vnp1026',)),
              F('ROE', 16.2, '%', '9T/2026', ('vnp1026',))]
tc['can_doi'] = [F('Tiền gửi khách hàng', 322000, 'tỷ đồng', '30/09/2026', ('vnp1026',), ghi='+9%'),
                 F('LDR', 77, '%', '30/09/2026', ('vnp1026',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Nợ xấu', noi_dung='Nợ xấu 2,29%, chi phí dự phòng 9 tháng 4.300 tỷ, hơn nửa lợi nhuận trước thuế.', nguon=['vnp1026']),
                 dict(muc='Mất cổ đông chiến lược nước ngoài', noi_dung='CBA rút hết vốn 03/2025; chưa có đối tác nước ngoài thay thế.', nguon=['vnb0325'])]
for a in (('2025-03-05', 'CBA bán nốt 4,4%, chấm dứt vai trò cổ đông chiến lược', 'von', ('vnb0325',)),
          ('2026-10-28', 'KQKD 9 tháng: LNTT gần 7.600 tỷ, +8%', 'ket_qua', ('vnp1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Danh sách cổ đông trên 1% sau khi CBA rút (2025–2026).', 'Tổng Giám đốc 2026.', 'Lợi nhuận từng quý 2026.', 'Kế hoạch lợi nhuận 2026.']
h.save()
