from dnlib import Ho
h = Ho('ACB', 'Ngân hàng TMCP Á Châu', 'acb.json'); F = Ho.F
h.src('bctc25', 'ACB — Báo cáo tài chính hợp nhất 2025 (KPMG kiểm toán, ký 24/02/2026)', '24/02/2026', 'https://acb.com.vn/acbwebsite/files/ACB-FS2025-Consol-VN_searchable.pdf', 'Doanh nghiệp tự công bố')
h.src('ma1026', 'Mekong ASEAN — ACB mở rộng tín dụng, lợi nhuận 9 tháng vượt 16.600 tỷ', '28/10/2026', 'https://mekongasean.vn/acb-mo-rong-tin-dung-loi-nhuan-9-thang-vuot-16600-ty-dong-61202.html')
h.src('vne1026', 'VnEconomy — 9 tháng, ACB lãi 16.600 tỷ, bằng 74% kế hoạch năm', '27/10/2026', 'https://vneconomy.vn/9-thang-acb-lai-bao-16600-ty-bang-74-ke-hoach-nam.htm')
h.src('kttd1026', 'Kinh tế Tiêu dùng — ACB: nợ xấu vượt 9.000 tỷ đồng', '29/10/2026', 'https://kinhtetieudung.vn/acb-loi-nhuan-quy-iii-tang-93-no-xau-vuot-9000-ty-dong-a30937.html')
h.src('ndt1026', 'Người Đưa Tin — Nợ xấu ACB tăng hơn 36% sau 9 tháng', '29/10/2026', 'https://www.nguoiduatin.vn/no-xau-acb-tang-hon-36-sau-9-thang-204261029100300107.htm')
h.src('dsc1226', 'DSC — ACB (Q3/2026): Áp lực nợ xấu tăng lên', '04/12/2026', 'https://dsc.com.vn/bao-cao-phan-tich/acb-capnhat26q3', 'Công ty chứng khoán')
h.src('vnbiz0726', 'VietnamBiz — Dự phòng tăng gấp hơn 2 lần kéo lùi lợi nhuận quý II của ACB', '24/07/2026', 'https://vietnambiz.vn/chi-phi-du-phong-tang-gap-hon-2-lan-keo-lui-loi-nhuan-quy-ii-cua-acb-20267249102950.htm')
h.src('pnvn1126', 'Phụ nữ Việt Nam — Cơ cấu sở hữu tại ACB dịch chuyển ra sao', '24/11/2026', 'https://phunuvietnam.vn/sau-buoc-lui-cua-von-ngoai-co-cau-so-huu-tai-acb-dich-chuyen-ra-sao-238261122223214383.htm')
h.src('vb1126', 'Vietbao (dẫn VietTimes) — Cổ đông ngoại rời danh sách trên 1% tại ACB', '17/11/2026', 'https://vietbao.vn/co-dong-ngoai-ban-toan-bo-co-phieu-acb-616108.html')
h.src('elib0826', 'Elibook (dẫn báo cáo SHS 13/08/2026) — Cổ đông ACB', '21/08/2026', 'https://elibook.vn/2026/08/21/acb-trong-luc-loi-nhuan-quy-2-hut-hoi-ai-dang-am-tham-tranh-ghe-quyen-luc/', 'Tổng hợp thị trường')
h.src('tg0924', 'Thương gia — ACB bổ sung danh sách cổ đông trên 1% vốn', '11/09/2024', 'https://thuonggiaonline.vn/ngan-hang-acb-thay-doi-thong-tin-ve-danh-sach-co-dong-nam-tren-1-von-dieu-le-post554580.html')
h.src('fili0426', 'Fili (Vietstock) — ĐHĐCĐ ACB 2026', '09/04/2026', 'https://fili.vn/2026/04/dhdcd-acb-chia-co-tuc-tong-ty-le-20-bang-tien-va-co-phieu-tang-von-len-hon-58000-ty-dong-737-1425022.htm')
h.src('ma0426', 'Mekong ASEAN — ĐHĐCĐ ACB: cổ tức 20%, lập công ty bảo hiểm', '09/04/2026', 'https://mekongasean.vn/dhdcd-acb-co-tuc-20-muc-tieu-lai-22000-ty-do-ng-tha-nh-lap-cong-ty-ba-o-hie-m-53784.html')
h.src('tbtc0326', 'Thời báo Tài chính — ACB muốn lập công ty bảo hiểm vốn 500 tỷ', '23/03/2026', 'https://thoibaotaichinhvietnam.vn/acb-muon-lap-cong-ty-bao-hiem-von-dieu-le-500-ty-dong-194274.html')
h.src('ma1226', 'Mekong ASEAN — ACB tái bổ nhiệm 3 phó tổng giám đốc', '18/12/2026', 'https://mekongasean.vn/acb-tai-bo-nhiem-3-pho-tong-giam-doc-63061.html')

h.d['gioi_thieu'] = 'Ngân hàng tư nhân không có cổ đông nhà nước chi phối, mạnh về bán lẻ và doanh nghiệp nhỏ. Cổ đông phân tán thành ba nhóm lớn; năm 2026 nhóm Âu Lạc nổi lên thành cổ đông lớn. Nợ xấu tăng nhanh trong quý III/2026.'
h.ent('acb', 'Ngân hàng TMCP Á Châu', 'ngan_hang', ma='ACB', san='HOSE', ngan='ACB', trungtam=True, mo_ta='Ngân hàng thương mại cổ phần tư nhân. Vốn điều lệ 58.044 tỷ đồng (30/09/2026).')
for i, t, v in (('thh', 'Trần Hùng Huy', 'Chủ tịch HĐQT; cổ đông'), ('dtt', 'Đặng Thu Thủy', 'Thành viên HĐQT; mẹ ông Trần Hùng Huy'),
                ('ndk', 'Nguyễn Đức Kiên', 'Cổ đông trên 1%'), ('dnl', 'Đặng Ngọc Lan', 'Cổ đông trên 1%; vợ ông Nguyễn Đức Kiên'), ('ntkt', 'Nguyễn Thị Kim Thanh', 'Cổ đông trên 1%; mẹ vợ ông Nguyễn Đức Kiên'),
                ('ntl', 'Nguyễn Thành Long', 'Phó Chủ tịch HĐQT'), ('ttp', 'Từ Tiến Phát', 'Tổng Giám đốc'), ('hvv', 'Hiep Van Vo', 'Thành viên HĐQT'), ('dth', 'Đinh Thị Hoa', 'Thành viên HĐQT'),
                ('dvt', 'Đàm Văn Tuấn', 'Thành viên HĐQT; Phó Tổng Giám đốc'), ('dmt', 'Đỗ Minh Toàn', 'Thành viên HĐQT'), ('nvh', 'Nguyễn Văn Hòa', 'Thành viên HĐQT; Phó Tổng Giám đốc'), ('tbq', 'Trịnh Bảo Quốc', 'Thành viên độc lập HĐQT')):
    h.ent(i, t, 'ca_nhan', vai=v, an_vai=i not in ('thh', 'ttp', 'ntl'))
h.ent('aulac', 'Nhóm cổ đông Âu Lạc (bà Ngô Thu Thúy và người liên quan)', 'holding', ngan='Nhóm Âu Lạc', mo_ta='Nhóm cổ đông liên quan bà Ngô Thu Thúy, Chủ tịch HĐQT CTCP Âu Lạc. Đây là một nhóm, không phải một pháp nhân.')
h.ent('gsen', 'CTCP Đầu tư Thương mại Giang Sen', 'cong_ty', ngan='Giang Sen')
h.ent('bthanh', 'CTCP Đầu tư Thương mại Bách Thanh', 'cong_ty', ngan='Bách Thanh')
h.ent('acbs', 'Công ty TNHH Chứng khoán ACB', 'cong_ty', nganh='Chứng khoán', ngan='ACBS')
h.ent('acba', 'Công ty TNHH Quản lý Nợ và Khai thác Tài sản Ngân hàng Á Châu', 'cong_ty', nganh='Quản lý nợ và tài sản', ngan='ACBA')
h.ent('acbl', 'Công ty TNHH MTV Cho thuê Tài chính Ngân hàng Á Châu', 'cong_ty', nganh='Cho thuê tài chính', ngan='ACBL')
h.ent('acbc', 'Công ty TNHH MTV Quản lý Quỹ ACB', 'cong_ty', nganh='Quản lý quỹ', ngan='ACBC')
h.ent('acbi', 'Công ty TNHH Bảo hiểm Phi nhân thọ ACB', 'cong_ty', nganh='Bảo hiểm phi nhân thọ', ngan='Bảo hiểm ACB')

P = ('pnvn1126',)
h.rel('thh', 'acb', 'so_huu', 3.43, '13/02/2026', P, ghi='Hơn 176 triệu cổ phiếu, trước đợt cổ tức cổ phiếu 13%.')
h.rel('dtt', 'acb', 'so_huu', 1.19, '13/02/2026', P)
h.rel('ndk', 'acb', 'so_huu', 2.81, '13/02/2026', P)
h.rel('dnl', 'acb', 'so_huu', 3.50, '13/02/2026', P)
h.rel('ntkt', 'acb', 'so_huu', 1.17, '13/02/2026', P)
h.rel('aulac', 'acb', 'so_huu', 9.59, '12/06/2026', ('pnvn1126', 'vb1126'), 'trung_binh', 'Tổng cả nhóm, khoảng 492,65 triệu cổ phiếu; trong đó bà Nguyễn Thiên Hương Jenny 2,95%. Có nguồn ghi nhóm giảm còn 7,39% ngày 24/06/2026, xem mục Đối chiếu.')
h.rel('gsen', 'acb', 'gop_von', None, '09/2024', ('tg0924',), 'trung_binh', 'Tỷ lệ công bố 09/2024 là 1,79%; chưa có số 2026.')
h.rel('bthanh', 'acb', 'gop_von', None, '09/2024', ('tg0924',), 'trung_binh', 'Tỷ lệ công bố 09/2024 là 1,25%; chưa có số 2026.')
B = ('bctc25',)
for b in ('acbs', 'acba', 'acbl'): h.rel('acb', b, 'so_huu', 100, '31/12/2025', B)
h.rel('acbs', 'acbc', 'so_huu', 100, '31/12/2025', B)
h.rel('acb', 'acbc', 'so_huu', None, '31/12/2025', B, ghi='Công ty con gián tiếp: ACBS nắm 100%.', ty_le_chu='gián tiếp')
T = ('ma0426', 'tbtc0326')
h.rel('acba', 'acbi', 'so_huu', 91, 'đề án 04/2026', T, 'trung_binh', 'Tỷ lệ theo đề án trình ĐHĐCĐ; vốn điều lệ 500 tỷ.')
h.rel('acbs', 'acbi', 'so_huu', 9, 'đề án 04/2026', T, 'trung_binh', 'Tỷ lệ theo đề án trình ĐHĐCĐ.')
h.rel('acb', 'acbi', 'so_huu', None, '2026', ('ma0426', 'ma1226'), 'trung_binh', 'Sở hữu gián tiếp qua ACBA và ACBS.', ty_le_chu='gián tiếp')
for p, c in (('thh', 'Chủ tịch HĐQT'), ('ntl', 'Phó Chủ tịch HĐQT'), ('dtt', 'Thành viên HĐQT'), ('hvv', 'Thành viên HĐQT'), ('dth', 'Thành viên HĐQT'), ('dvt', 'Thành viên HĐQT, Phó Tổng Giám đốc'),
             ('dmt', 'Thành viên HĐQT'), ('nvh', 'Thành viên HĐQT, Phó Tổng Giám đốc'), ('tbq', 'Thành viên độc lập HĐQT'), ('ttp', 'Tổng Giám đốc')):
    h.rel(p, 'acb', 'lanh_dao', ngay='02/2026', src=('bctc25', 'fili0426') if p in ('thh', 'ttp') else B, chuc=c)
h.rel('dtt', 'thh', 'gia_dinh', src=P, chuc='Mẹ')
h.rel('dnl', 'ndk', 'gia_dinh', src=P, chuc='Vợ')
h.rel('ntkt', 'dnl', 'gia_dinh', src=P, chuc='Mẹ')

h.d['kiem_soat'] = dict(nhom=['thh', 'dtt'], ten_nhom='Ông Trần Hùng Huy và mẹ (đứng tên trực tiếp)', nguon=['vb1126', 'pnvn1126'],
    chu_thich_co_dong='Cá nhân tại 13/02/2026, nhóm Âu Lạc tại 12/06/2026: hai mốc khác nhau. Cổ tức cổ phiếu chia đều nên không làm đổi tỷ lệ.', nguon_co_dong=['pnvn1126'],
    ghi_chu='Tính cả người và công ty liên quan, nhóm ông Trần Hùng Huy nắm 12,68% (13/02/2026). Không nhóm nào nắm quyền chi phối tuyệt đối. Không cộng gộp số "người liên quan" của từng người vì trùng nhau.')
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 16614, 'tỷ đồng', '9T/2026', ('ma1026', 'dsc1226'), ghi='+3,4%; đạt 74% kế hoạch năm'),
               F('Tổng tài sản', 1104000, 'tỷ đồng', '30/09/2026', ('ma1026',), 'trung_binh', '+7,7% từ đầu năm; nguồn ghi tròn "hơn 1,104 triệu tỷ"'),
               F('Cho vay khách hàng', 765614, 'tỷ đồng', '30/09/2026', ('ma1026', 'kttd1026'), ghi='+11,5% từ đầu năm; trước dự phòng'),
               F('Tỷ lệ nợ xấu', 1.19, '%', '30/09/2026', ('kttd1026', 'ndt1026'), ghi='Cuối 2025: 0,97%. Bao phủ 90,9%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['chu_thich_quy'] = 'Q2 giảm 11,9% so với cùng kỳ vì dự phòng tăng gấp gần 2,3 lần; Q3 tăng 9,2%.'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=5368, nguon=['vnbiz0726'], cach_tinh='= 6T (10.735) − Q2 (5.367)'),
             dict(ky='Q2/2026', gia_tri=5367, nguon=['vnbiz0726']), dict(ky='Q3/2026', gia_tri=5879, nguon=['ma1026', 'dsc1226'])]
tc['kqkd'] = [F('Thu nhập lãi thuần', 8195, 'tỷ đồng', 'Q3/2026', ('ma1026', 'kttd1026'), ghi='+21,1%'),
              F('Tổng thu nhập hoạt động (TOI)', 9898, 'tỷ đồng', 'Q3/2026', ('ma1026', 'dsc1226'), ghi='+18,1%'),
              F('Chi phí dự phòng', 934, 'tỷ đồng', 'Q3/2026', ('ma1026', 'kttd1026'), ghi='Cùng kỳ 289 tỷ (+223%)'),
              F('Lợi nhuận trước thuế', 5879, 'tỷ đồng', 'Q3/2026', ('ma1026', 'dsc1226'), ghi='+9,2%'),
              F('NIM', 3.08, '%', 'Q3/2026', ('vne1026',)),
              F('Thu nhập lãi thuần', 22969, 'tỷ đồng', '9T/2026', ('ndt1026', 'vb1126'), ghi='+15,9%'),
              F('Tổng thu nhập hoạt động (TOI)', 27946, 'tỷ đồng', '9T/2026', ('dsc1226', 'ma1026'), ghi='+9%'),
              F('Chi phí hoạt động', 8651, 'tỷ đồng', '9T/2026', ('ma1026',), ghi='+6,3%'),
              F('Chi phí dự phòng', 2680, 'tỷ đồng', '9T/2026', ('kttd1026', 'ndt1026'), ghi='+94,5%'),
              F('Lợi nhuận sau thuế', 13312, 'tỷ đồng', '9T/2026', ('ndt1026', 'kttd1026'), ghi='+3,7%'),
              F('Lợi nhuận trước thuế', 19539, 'tỷ đồng', 'Năm 2025', B, ghi='2024: 21.006 tỷ (−7%)'),
              F('Lợi nhuận trước thuế kế hoạch', 22338, 'tỷ đồng', 'Năm 2026', ('fili0426', 'ndt1026'), ghi='+14%; nợ xấu dưới 2%')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 596302, 'tỷ đồng', '30/09/2026', ('ma1026',), ghi='+1,9% từ đầu năm, chậm hơn cho vay nhiều'),
                 F('Giấy tờ có giá phát hành', 210711, 'tỷ đồng', '30/09/2026', ('ma1026',), ghi='+58,1% từ đầu năm'),
                 F('Vốn chủ sở hữu', 104013, 'tỷ đồng', '30/09/2026', ('ma1026', 'ndt1026'), ghi='+10%'),
                 F('Nợ xấu (nhóm 3–5)', 9094, 'tỷ đồng', '30/09/2026', ('ma1026', 'kttd1026'), ghi='+36,3%; nhóm 5 là 5.193 tỷ'),
                 F('Nợ nhóm 2', 7094, 'tỷ đồng', '30/09/2026', ('kttd1026',), ghi='+184,5% từ đầu năm')]
tc['can_doi_bd'] = dict(ky='31/12/2025', tong=1025850, phan=[['Tiền gửi khách hàng', 585180], ['Giấy tờ có giá', 133294], ['Nợ phải trả khác', 1025850 - 585180 - 133294 - 94520], ['Vốn chủ sở hữu', 94520]], nguon=['bctc25'],
    ghi='Số kiểm toán (KPMG). "Nợ phải trả khác" tự tính. Dùng mốc này vì chưa có đủ các dòng của 30/09/2026.')
tc['tinh_ra'] = [dict(chi_tieu='Cho vay / tiền gửi khách hàng', cong_thuc='765.614 / 596.302', ket_qua=128.4, don_vi='%', ky='30/09/2026'),
                 dict(chi_tieu='Vốn chủ / Tổng tài sản', cong_thuc='94.520 / 1.025.850', ket_qua=9.2, don_vi='%', ky='31/12/2025')]
h.d['hoat_dong'] = [F('CASA', 21, '%', '30/09/2026', ('kttd1026',), 'trung_binh', 'Cuối 2025: 22,3%'),
                    F('CIR', 31, '%', 'Q3/2026', ('vne1026',)),
                    F('CAR hợp nhất', 12, '%', '30/09/2026', ('vne1026', 'ndt1026'), 'trung_binh', 'Theo Thông tư 14, nguồn ghi "khoảng"'),
                    F('LDR (Thông tư 25)', 79, '%', '30/09/2026', ('vne1026', 'ndt1026'), 'trung_binh', 'Trần 85%. Khác tỷ lệ cho vay/tiền gửi thô ở trên vì cách tính khác'),
                    F('LNTT của ACBS', 793, 'tỷ đồng', '9T/2026', ('vne1026',)),
                    F('Nhân sự', 13345, 'người', '30/06/2026', ('vnbiz0726',), ghi='Cuối 2025: 13.229 (BCTC)'),
                    F('Sở hữu nước ngoài', 24.1, '%', '08/2026', ('elib0826',), 'trung_binh', 'Trần 30%; số do trang tổng hợp dẫn lại')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Nợ xấu tăng nhanh hơn tín dụng', noi_dung='Nợ xấu tăng 36,3% trong 9 tháng, cho vay chỉ tăng 11,5%; nợ nhóm 2 gấp hơn 2,8 lần.', nguon=['kttd1026', 'dsc1226']),
                 dict(muc='Bộ đệm dự phòng mỏng đi', noi_dung='Bao phủ nợ xấu giảm từ 114,3% xuống 90,9%.', nguon=['kttd1026', 'ma1026']),
                 dict(muc='Tiền gửi tăng chậm', noi_dung='Tiền gửi chỉ tăng 1,9%; ngân hàng bù bằng giấy tờ có giá (+58,1%), chi phí lãi Q3 tăng 67,2%.', nguon=['ma1026', 'ndt1026']),
                 dict(muc='Cơ cấu cổ đông đang dịch chuyển', noi_dung='Nhóm Âu Lạc vượt 5% từ 26/03/2026; Principal Global Investors rời danh sách cổ đông trên 1% theo cập nhật 11/11/2026.', nguon=['pnvn1126', 'vb1126'])]
for a in (('2026-02-24', 'Công bố BCTC kiểm toán 2025: LNTT 19.539 tỷ, giảm 7%', 'ket_qua', B),
          ('2026-03-26', 'Nhóm Âu Lạc lần đầu thành cổ đông lớn với 5,01% vốn', 'von', ('vb1126', 'pnvn1126')),
          ('2026-04-09', 'ĐHĐCĐ: cổ tức 20% (13% cổ phiếu, 7% tiền mặt), mục tiêu LNTT 22.338 tỷ', 'quan_tri', ('fili0426', 'ma0426')),
          ('2026-05', 'Moody\'s nâng triển vọng lên "Tích cực"', 'quan_tri', ('vne1026',)),
          ('2026-06-12', 'Nhóm Âu Lạc nâng sở hữu lên 9,59%', 'von', ('vb1126', 'pnvn1126')),
          ('2026-08-21', 'Báo đưa tin ACB thành lập công ty bảo hiểm phi nhân thọ vốn 500 tỷ', 'mo_rong', ('ma1026',)),
          ('2026-10-27', 'KQKD 9 tháng: LNTT 16.614 tỷ (+3,4%), nợ xấu 9.094 tỷ', 'ket_qua', ('vne1026', 'ma1026')),
          ('2026-11-11', 'Principal Global Investors không còn trong danh sách cổ đông trên 1%', 'von', ('vb1126',)),
          ('2026-12-18', 'Tái bổ nhiệm 3 Phó Tổng Giám đốc: Ngô Tấn Long, Bùi Tấn Tài, Nguyễn Đức Thái Hân', 'quan_tri', ('ma1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Sở hữu của nhóm Âu Lạc', cac_so=[('9,59% (12/06/2026)', 'Phụ nữ Việt Nam, VietTimes', 'pnvn1126'), ('7,39% (24/06/2026)', 'Elibook dẫn SHS', 'elib0826')], ket_luan='Chưa kết luận được. Hai bài tháng 11/2026 vẫn ghi 9,59%, còn SHS ghi nhóm đã giảm vào cuối tháng 6. Trang dùng 9,59% với mức tin cậy trung bình; cần văn bản công bố của ACB.'),
                    dict(chi_tieu='Tỷ lệ nợ xấu 30/09/2026', cac_so=[('1,19%', 'Tính trên BCTC, hợp nhất', 'kttd1026'), ('1,18%', 'Gồm nợ theo CIC', 'vne1026'), ('1,04%', 'Nợ xấu riêng của ACB, chưa kéo theo CIC', 'ndt1026')], ket_luan='Khác định nghĩa, không phải sai số. Trang dùng 1,19% (9.094 / 765.614).'),
                    dict(chi_tieu='CASA 30/09/2026', cac_so=[('21%', 'Kinh tế Tiêu dùng, từ BCTC', 'kttd1026'), ('khoảng 22%', 'VnEconomy, theo ngân hàng', 'vne1026')], ket_luan='Dùng 21%: khớp 124.991 / 596.302 tỷ.'),
                    dict(chi_tieu='Kế hoạch LNTT 2026', cac_so=[('22.338 tỷ', 'Fili, Mekong ASEAN, Người Đưa Tin', 'fili0426'), ('22.274 tỷ', 'Thời báo Tài chính (trước đại hội)', 'tbtc0326')], ket_luan='Dùng 22.338 tỷ, là số được nêu tại và sau đại hội.')]
h.d['chua_co'] = ['Tổng tài sản chính xác và bảng cân đối đủ dòng tại 30/09/2026 từ BCTC gốc.', 'Tỷ lệ cổ đông trên 1% cập nhật sau 13/02/2026 cho nhóm ông Trần Hùng Huy và ông Nguyễn Đức Kiên.', 'Tỷ lệ 2026 của Giang Sen và Bách Thanh.', 'Tỷ lệ sở hữu thực tế tại Bảo hiểm ACB sau khi thành lập (đang dùng số đề án).', 'Thay đổi HĐQT nếu có sau 02/2026 (danh sách lấy từ BCTC 2025).', 'Ngày Fitch nâng xếp hạng ACB lên BB trong năm 2026.']
h.save()
