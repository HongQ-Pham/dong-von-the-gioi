from dnlib import Ho
h = Ho('CTG', 'Ngân hàng TMCP Công Thương Việt Nam', 'vietinbank.json'); F = Ho.F
h.src('ir_cd', 'VietinBank — Thông tin cổ đông sở hữu trên 1% vốn điều lệ', '18/06/2025', 'https://investor.vietinbank.vn/en/w/thong-tin-co-dong-so-huu-tren-1-von-dieu-le-cua-vietinbank', 'Doanh nghiệp tự công bố')
h.src('ir_tt', 'VietinBank — Thông tin chung (vốn điều lệ)', 'truy cập 21/12/2026', 'https://investor.vietinbank.vn/en/investmenthighlights.aspx', 'Doanh nghiệp tự công bố')
h.src('tcbs1126', 'TCBS — Cập nhật KQKD quý III CTG (Vietstock lưu)', '03/11/2026', 'https://finance.vietstock.vn/downloadedoc/22810', 'Công ty chứng khoán')
h.src('dsc1226', 'DSC — CTG (Q3/2026): Dư địa tiếp tục cải thiện NIM hạn chế', '02/12/2026', 'https://www.dsc.com.vn/bao-cao-phan-tich/ctg_capnhat26q3', 'Công ty chứng khoán')
h.src('ssv0326', 'Shinhan Securities — Cập nhật CTG (danh sách công ty con)', '26/03/2026', 'https://shinhansec.com.vn/uploads/report/SSV_EN_Bao_cao_cap_nhat_CTG_Q1_2026.pdf', 'Công ty chứng khoán')
h.src('vnbiz1026', 'VietnamBiz — VietinBank dẫn đầu lợi nhuận quý III/2026', '31/10/2026', 'https://vietnambiz.vn/vietinbank-vuot-vietcombank-vuon-len-dan-dau-loi-nhuan-quy-iii2026-20261031102916834.htm')
h.src('ma1126', 'Mekong ASEAN — VietinBank soán ngôi vương lợi nhuận quý 3', '02/11/2026', 'https://mekongasean.vn/vietinbank-soan-ngoi-vuong-ve-loi-nhuan-quy-3-cua-vietcombank-61386.html')
h.src('nskd1026', 'Nhịp sống Kinh doanh — VietinBank lãi gần 39.600 tỷ sau 9 tháng', '31/10/2026', 'https://nhipsongkinhdoanh.vn/vietinbank-lai-gan-39-600-ty-dong-sau-9-thang-34638.htm')
h.src('ma0826', 'Mekong ASEAN — VietinBank được yêu cầu nâng sở hữu Nhà nước lên tối thiểu 65%', '07/08/2026', 'https://mekongasean.vn/vietinbank-duoc-yeu-cau-nang-so-huu-nha-nuoc-len-toi-thieu-65-58221.html')
h.src('vnp1226', 'VietnamPlus — VietinBank dành hơn 14.100 tỷ lợi nhuận giữ lại để chia cổ tức', '18/12/2026', 'https://www.vietnamplus.vn/vietinbank-danh-hon-14100-ty-dong-loi-nhuan-giu-lai-de-chia-co-tuc-post1155428.vnp')
h.src('ma0726', 'Mekong ASEAN — VietinBank chốt ngày chia gần 3.500 tỷ cổ tức', '10/07/2026', 'https://mekongasean.vn/vietinbank-chot-ngay-chia-gan-3500-ty-dong-co-tuc-57220.html')
h.src('ma0426', 'Mekong ASEAN — ĐHĐCĐ VietinBank 2026, dự án VietinBank Tower', '24/04/2026', 'https://mekongasean.vn/vietinbank-chuan-bi-ban-du-an-vietinbank-tower-54512.html')
h.src('dnse0426', 'DNSE (VietnamBiz) — Tường thuật ĐHĐCĐ VietinBank 2026', '24/04/2026', 'https://www.dnse.com.vn/senses/tin-tuc/live-dhdcd-vietinbank-nam-2026-se-tap-trung-xu-ly-no-du-kien-thu-hoi-khoang-10000-ty-tai-chinh-tieu-dung-la-mang-tiem-nang-35220064')
h.src('cafef0726', 'CafeF — Ông Nguyễn Thanh Tùng làm Phó Tổng Giám đốc VietinBank', '02/07/2026', 'https://cafef.vn/ong-nguyen-thanh-tung-giu-chuc-vu-pho-tong-giam-doc-vietinbank-18826070214321938.chn')
h.src('mt1226', 'MarketTimes — VietinBank bổ nhiệm thêm một Phó Tổng giám đốc', '13/12/2026', 'https://markettimes.vn/vietinbank-bo-nhiem-them-mot-pho-tong-giam-doc-135717.html')
h.src('tttt0425', 'Thị trường Tài chính Tiền tệ — ĐHĐCĐ VietinBank 2025', '18/04/2025', 'https://thitruongtaichinhtiente.vn/dhdcd-vietinbank-tiep-tuc-ke-hoach-tang-manh-von-dieu-le-trong-trung-han-67111.html')

h.d['gioi_thieu'] = 'Ngân hàng dẫn đầu lợi nhuận quý III/2026, vượt Vietcombank. Nhà nước nắm 64,46%, MUFG Bank (Nhật Bản) nắm 19,73%. Thủ tướng yêu cầu nâng phần vốn Nhà nước lên tối thiểu 65%.'
h.ent('ctg', 'Ngân hàng TMCP Công Thương Việt Nam', 'ngan_hang', ma='CTG', san='HOSE', ngan='VietinBank', trungtam=True, mo_ta='Thành lập năm 1988. Vốn điều lệ 77.669 tỷ đồng.')
h.ent('sbv', 'Ngân hàng Nhà nước Việt Nam', 'nha_nuoc', ngan='NHNN')
h.ent('mufg', 'MUFG Bank, Ltd.', 'ngan_hang', ngan='MUFG Bank', nuoc_ngoai=True, nganh='Ngân hàng Nhật Bản')
h.ent('cdoan', 'Công đoàn VietinBank', 'holding', ngan='Công đoàn VietinBank', mo_ta='Tổ chức công đoàn của ngân hàng, đứng tên cổ phần.')
h.ent('pru', 'Công ty TNHH Bảo hiểm Nhân thọ Prudential Việt Nam', 'cong_ty', ngan='Prudential VN', nganh='Bảo hiểm nhân thọ', nuoc_ngoai=True)
S = ('ma0426',)
for i, t, c, n, s in (('tmb', 'Trần Minh Bình', 'Chủ tịch HĐQT', '07/2026', ('cafef0726',)), ('ntmt', 'Nguyễn Trần Mạnh Trung', 'Thành viên HĐQT, Tổng Giám đốc', '07/2026', ('cafef0726', 'ma0426')),
                      ('ptth', 'Phạm Thị Thanh Hoài', 'Thành viên HĐQT', '04/2026', ('ma0426', 'dnse0426')), ('nth', 'Nguyễn Thế Huân', 'Thành viên HĐQT', '04/2026', S), ('dtvh', 'Đặng Thị Việt Hà', 'Thành viên HĐQT (bầu bổ sung 04/2026)', '24/04/2026', S),
                      ('ltt', 'Lê Thanh Tùng', 'Thành viên HĐQT', '04/2025', ('tttt0425',)), ('ntt', 'Nguyễn Thanh Tùng', 'Phó Tổng Giám đốc', '01/07/2026', ('cafef0726',)), ('lvd', 'Lê Việt Đức', 'Phó Tổng Giám đốc', '12/12/2026', ('mt1226',))):
    h.ent(i, t, 'ca_nhan', vai=c, an_vai=i not in ('tmb',))
    h.rel(i, 'ctg', 'lanh_dao', ngay=n, src=s, chuc=c, tin='trung_binh' if i == 'ltt' else 'cao', ghi='Chức danh theo nguồn 04/2025; chưa xác nhận lại năm 2026.' if i == 'ltt' else '')
h.rel('sbv', 'ctg', 'so_huu', 64.46, '30/09/2026', ('nskd1026', 'vnp1226', 'ir_cd'), ghi='Đại diện chủ sở hữu phần vốn nhà nước.')
h.rel('mufg', 'ctg', 'so_huu', 19.73, '30/09/2026', ('nskd1026', 'vnp1226', 'ir_cd'), ghi='Cổ đông chiến lược từ 2013 (khi đó là BTMU).')
h.rel('cdoan', 'ctg', 'so_huu', 1.15, '18/06/2025', ('ir_cd',), ghi='61.633.846 cổ phiếu tại thời điểm công bố.')
h.rel('pru', 'ctg', 'so_huu', 1.07, '18/06/2025', ('ir_cd',), ghi='57.619.985 cổ phiếu tại thời điểm công bố.')
for i, t, n, ty, ng, k in (('vgold', 'Công ty TNHH MTV Vàng bạc Đá quý VietinBank', 'Vàng bạc VietinBank', 100, 'Vàng bạc, đá quý', {}), ('vmt', 'Công ty TNHH MTV Chuyển tiền Toàn cầu VietinBank', 'Chuyển tiền VietinBank', 100, 'Chuyển tiền', {}),
                           ('vleas', 'Công ty TNHH MTV Cho thuê Tài chính VietinBank', 'VietinBank Leasing', 100, 'Cho thuê tài chính', {}), ('vcap', 'Công ty TNHH MTV Quản lý Quỹ VietinBank', 'VietinBank Capital', 100, 'Quản lý quỹ', {}),
                           ('vlao', 'Ngân hàng TNHH Công Thương Việt Nam tại Lào', 'VietinBank Lào', 100, 'Ngân hàng tại Lào', {}), ('cts', 'CTCP Chứng khoán VietinBank', 'Chứng khoán VietinBank', 75.64, 'Chứng khoán', dict(ma='CTS', san='HOSE')),
                           ('vbi', 'Tổng CTCP Bảo hiểm VietinBank', 'VBI', 73.40, 'Bảo hiểm', {})):
    h.ent(i, t, 'ngan_hang' if i == 'vlao' else 'cong_ty', ngan=n, nganh=ng, **k)
    h.rel('ctg', i, 'so_huu', ty, '03/2026', ('ssv0326',))
h.d['kiem_soat'] = dict(chu_thich_co_dong='NHNN và MUFG tại 30/09/2026; Công đoàn và Prudential theo công bố 18/06/2025 (chưa thấy bản mới hơn).', nguon_co_dong=['nskd1026', 'ir_cd'],
    ghi_chu='Nhà nước chi phối. Quyết định 40/2026/QĐ-TTg yêu cầu nâng lên tối thiểu 65%, tức còn thiếu 0,54 điểm %.', nguon=['ma0826'])
tc = h.d['tai_chinh']; T = ('tcbs1126',)
tc['chinh'] = [F('Lợi nhuận trước thuế', 39557, 'tỷ đồng', '9T/2026', ('tcbs1126', 'dsc1226', 'vnbiz1026'), ghi='+33,9%'),
               F('Tổng tài sản', 2951845, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'ma1126'), ghi='+6,7% từ đầu năm'),
               F('Cho vay khách hàng', 2141458, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'ma1126'), ghi='+7,5% từ đầu năm'),
               F('Tỷ lệ nợ xấu', 1.2, '%', '30/09/2026', ('tcbs1126', 'vnbiz1026', 'ma1126'), ghi='Cuối 2025: 1,1%. Bao phủ 160,4%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['chu_thich_quy'] = 'Q3 tăng 29% so với cùng kỳ, cao hơn Vietcombank (11.218 tỷ). Giảm so với Q2 vì dự phòng tăng từ 5.300 lên 7.780 tỷ.'
tc['quy'] = [dict(ky='Q3/2025', gia_tri=10614, nguon=['tcbs1126']), dict(ky='Q1/2026', gia_tri=11139, nguon=['tcbs1126']), dict(ky='Q2/2026', gia_tri=14729, nguon=['tcbs1126']), dict(ky='Q3/2026', gia_tri=13689, nguon=['tcbs1126', 'dsc1226'])]
tc['kqkd'] = [F('Thu nhập lãi thuần', 21816, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'ma1126'), ghi='+27%'),
              F('Tổng thu nhập hoạt động (TOI)', 28654, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'dsc1226'), ghi='+27,4%'),
              F('Chi phí hoạt động', 7185, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'ma1126'), ghi='+19,3%'),
              F('Chi phí dự phòng', 7780, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'ma1126'), ghi='+32,7%'),
              F('Lợi nhuận trước thuế', 13689, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'dsc1226'), ghi='+29,0%'),
              F('Lợi nhuận sau thuế', 10871, 'tỷ đồng', 'Q3/2026', ('tcbs1126', 'nskd1026'), ghi='+27,7%'),
              F('NIM', 3.0, '%', 'Q3/2026', T, ghi='Q3/2025: 2,6%'),
              F('Thu nhập lãi thuần', 61931, 'tỷ đồng', '9T/2026', ('ma1126', 'nskd1026'), ghi='+27,7%'),
              F('Chi phí dự phòng', 20781, 'tỷ đồng', '9T/2026', ('ma1126', 'nskd1026'), ghi='+22,6%'),
              F('Lợi nhuận sau thuế', 31615, 'tỷ đồng', '9T/2026', ('ma1126', 'nskd1026'), ghi='+33%'),
              F('Lợi nhuận trước thuế', 43446, 'tỷ đồng', 'Năm 2025', ('ssv0326',), ghi='+36,8%')]
KH = 2951845 - 1944301 - 207466
tc['can_doi_bd'] = dict(ky='30/09/2026', tong=2951845, phan=[['Tiền gửi khách hàng', 1944301], ['Nợ phải trả khác', KH], ['Vốn chủ sở hữu', 207466]], nguon=['tcbs1126'],
    ghi='"Nợ phải trả khác" tự tính, trong đó nợ Chính phủ và NHNN 173.263 tỷ, giấy tờ có giá 123.087 tỷ.')
tc['can_doi'] = [F('Tiền gửi khách hàng', 1944301, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'ma1126'), ghi='+8,4%'),
                 F('Giấy tờ có giá phát hành', 123087, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'nskd1026'), ghi='−29,3% từ đầu năm'),
                 F('Nợ xấu (nhóm 3–5)', 25781, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'ma1126'), ghi='+17,6% từ đầu năm'),
                 F('Nợ nhóm 2', 23063, 'tỷ đồng', '30/09/2026', T, ghi='+17,9% so với quý trước'),
                 F('Số dư dự phòng cho vay', 41353, 'tỷ đồng', '30/09/2026', ('tcbs1126', 'ma1126'), ghi='Cuối 2025: 34.810 tỷ'),
                 F('Vốn điều lệ', 77669, 'tỷ đồng', '30/09/2026', ('ir_tt', 'ma1126'))]
tc['tinh_ra'] = [dict(chi_tieu='Cho vay / tiền gửi khách hàng', cong_thuc='2.141.458 / 1.944.301', ket_qua=110.1, don_vi='%', ky='30/09/2026'),
                 dict(chi_tieu='Vốn chủ / Tổng tài sản', cong_thuc='207.466 / 2.951.845', ket_qua=7.0, don_vi='%', ky='30/09/2026')]
h.d['hoat_dong'] = [F('CASA', 22.7, '%', '30/09/2026', T, 'trung_binh', 'Cuối 2025: 24,8%'),
                    F('CIR', 24.7, '%', '9T/2026', ('tcbs1126', 'nskd1026'), ghi='Cùng kỳ: 27,2%'),
                    F('CAR hợp nhất', 10.1, '%', '30/06/2026', T, ghi='Vốn cấp 1: 7,7%'),
                    F('ROE trượt 4 quý', 22.1, '%', 'Q3/2026', T),
                    F('Dư nợ bán lẻ trên tổng dư nợ', 38.4, '%', '30/09/2026', T, ghi='Cuối 2025: 40,7%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Dư địa cải thiện biên lãi hạn chế', noi_dung='Chi phí huy động cao, định hướng giảm lãi suất cho vay. NIM đã lên 3,0%.', nguon=['dsc1226', 'tcbs1126']),
                 dict(muc='Nợ nhóm 2 đang tăng', noi_dung='Nợ nhóm 2 tăng 17,9% trong quý III, nợ nhóm 3 tăng 50,3%; có thể thành nợ xấu trong một đến hai quý tới.', nguon=['tcbs1126']),
                 dict(muc='Tín dụng bán lẻ chậm', noi_dung='Bán lẻ chỉ tăng 1,4% từ đầu năm; tăng trưởng dựa vào FDI (+25,1%) và doanh nghiệp lớn (+11,7%).', nguon=['tcbs1126']),
                 dict(muc='Vốn và tỷ lệ Nhà nước', noi_dung='CAR 10,1%; phải tăng vốn mà vẫn nâng tỷ lệ Nhà nước lên tối thiểu 65%. Phương án cổ tức cổ phiếu còn chờ phê duyệt.', nguon=['tcbs1126', 'ma0826', 'vnp1226'])]
for a in (('1988', 'Thành lập, tách từ Ngân hàng Nhà nước', 'lich_su', ('ssv0326',)), ('2008-12', 'Đấu giá cổ phần lần đầu', 'von', ('ssv0326',)), ('2013', 'Hoàn tất bán 20% cho BTMU (nay là MUFG Bank)', 'von', ('ssv0326',)),
          ('2026-04-24', 'ĐHĐCĐ: tổng tài sản tăng 5–10%, nợ xấu dưới 1,8%; bầu bổ sung bà Đặng Thị Việt Hà vào HĐQT', 'quan_tri', S),
          ('2026-07-01', 'Ông Nguyễn Thanh Tùng làm Phó Tổng Giám đốc', 'quan_tri', ('cafef0726',)),
          ('2026-08-05', 'Quyết định 40/2026/QĐ-TTg có hiệu lực: nâng vốn Nhà nước tại VietinBank lên tối thiểu 65%', 'phap_ly', ('ma0826',)),
          ('2026-08-27', 'Ngày dự kiến trả cổ tức tiền mặt 450 đồng/cổ phiếu, khoảng 3.495 tỷ (chốt quyền 24/07)', 'von', ('ma0726',)),
          ('2026-10-31', 'KQKD 9 tháng: LNTT 39.557 tỷ (+33,9%); dẫn đầu ngành trong quý III', 'ket_qua', ('vnbiz1026', 'nskd1026')),
          ('2026-12-12', 'Ông Lê Việt Đức làm Phó Tổng Giám đốc', 'quan_tri', ('mt1226',)),
          ('2026-12-18', 'Báo đưa tin HĐQT thông qua phương án cổ tức cổ phiếu khoảng 14.119 tỷ (18,2%), chờ phê duyệt', 'von', ('vnp1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tỷ lệ nợ xấu 30/09/2026', cac_so=[('1,2%', 'TCBS, VietnamBiz, Mekong ASEAN', 'tcbs1126'), ('2,89%', 'Nhịp sống Kinh doanh', 'nskd1026')], ket_luan='1,2% đúng: 25.781 / 2.141.458 = 1,20%. Số 2,89% mâu thuẫn với chính dữ liệu trong bài đó.'),
                    dict(chi_tieu='Sở hữu của NHNN và MUFG', cac_so=[('64,46% và 19,73%', 'VietinBank công bố', 'ir_cd'), ('NHNN 54,46%', 'DNSE', 'dnse0426'), ('MUFG 15,81%', 'Mekong ASEAN 08/2026', 'ma0826'), ('NHNN 64,49%', 'Shinhan', 'ssv0326')], ket_luan='Dùng số VietinBank công bố. DNSE nhiều khả năng gõ nhầm; Mekong ASEAN đảo tỷ lệ của MUFG với nhóm cổ đông còn lại (15,81%).'),
                    dict(chi_tieu='CASA Q3/2026', cac_so=[('22,7%', 'TCBS, bảng số', 'tcbs1126'), ('23,4%', 'TCBS, phần chữ, theo công bố ngân hàng', 'tcbs1126')], ket_luan='Khác mẫu số: 23,4% tính trên tổng nguồn huy động. Trang dùng số trong bảng.')]
h.d['chua_co'] = ['Danh sách đầy đủ HĐQT và Ban điều hành tháng 12/2026, gồm đại diện của MUFG.', 'Tỷ lệ của Công đoàn VietinBank và Prudential sau 06/2025.', 'Công ty liên doanh, liên kết (ví dụ Ngân hàng Indovina) và tỷ lệ, từ thuyết minh BCTC.', 'CAR và nhân sự tại 30/09/2026.', 'Kế hoạch lợi nhuận 2026 bằng số (ngân hàng chưa công bố).', 'Tình trạng chuyển nhượng dự án VietinBank Tower sau 04/2026.']
h.save()
