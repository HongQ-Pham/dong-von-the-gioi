from dnlib import Ho
h = Ho('BID', 'Ngân hàng TMCP Đầu tư và Phát triển Việt Nam', 'bidv.json'); F = Ho.F
h.src('cbtt0626', 'BIDV — Báo cáo công bố thông tin tỷ lệ an toàn vốn 30/06/2026', '30/06/2026', 'https://bidv.com.vn/wps/wcm/connect/b2f1a1ab-2711-461b-828f-a07bc0dd22a0/Bao+cao+CBTT+30.06.2026_VIE.pdf?MOD=AJPERES&CACHEID=ROOTWORKSPACE-b2f1a1ab-2711-461b-828f-a07bc0dd22a0-q2aSuuC', 'Doanh nghiệp tự công bố')
h.src('bidv_ld', 'BIDV — Trang ban lãnh đạo', 'truy cập 21/12/2026', 'https://bidv.com.vn/en/ve-bidv/ban-lanh-dao?tab=1', 'Doanh nghiệp tự công bố')
h.src('tcbs0726', 'TCBS — Báo cáo phân tích lần đầu BID', '02/07/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/07/20260702_BID_Bao_cao_phan_tich_chi_tiet.pdf', 'Công ty chứng khoán')
h.src('vs_hs', 'Vietstock — Hồ sơ doanh nghiệp BID (số cổ phần cổ đông lớn 31/12/2025)', '2026', 'https://finance.vietstock.vn/BID/ho-so-doanh-nghiep.htm', 'Tổng hợp thị trường')
h.src('vs1026', 'Vietstock — Giảm dự phòng, BIDV tăng 39% LNTT quý 3', '30/10/2026', 'https://vietstock.vn/2026/10/giam-du-phong-rui-ro-bidv-tang-39-loi-nhuan-truoc-thue-quy-3-737-1509741.htm')
h.src('nqs1026', 'Người Quan sát — BIDV lãi gần 29.500 tỷ sau 9 tháng, nợ dưới tiêu chuẩn tăng gần 3 lần', '31/10/2026', 'https://nguoiquansat.vn/ngan-hang-co-tong-tai-san-lon-nhat-viet-nam-lai-gan-29-500-ty-sau-9-thang-no-duoi-tieu-chuan-tang-gan-3-lan-325369.html')
h.src('ma1126', 'Mekong ASEAN — BIDV tăng lợi nhuận, tổng tài sản gần 3,5 triệu tỷ', '02/11/2026', 'https://mekongasean.vn/bidv-tang-loi-nhuan-tong-tai-san-gan-35-trieu-ty-dong-61354.html')
h.src('vnb1226', 'VnBusiness — Lợi nhuận tăng 39,3%, BIDV vẫn chịu sức ép từ nợ xấu', '09/12/2026', 'https://vnbusiness.vn/loi-nhuan-tang-393-bidv-van-chiu-suc-ep-tu-no-xau.html')
h.src('ma0626', 'Mekong ASEAN — BIDV thay Chủ tịch HĐQT và Tổng giám đốc', '17/06/2026', 'https://mekongasean.vn/bidv-thay-chu-tich-hdqt-va-tong-giam-doc-56378.html')
h.src('ma0426', 'Mekong ASEAN — ĐHĐCĐ BIDV 2026', '24/04/2026', 'https://mekongasean.vn/dhdcd-bidv-chu-tich-phan-duc-tu-nghi-huu-tu-17-tang-von-len-ga-n-100000-ty-do-ng-54470.html')
h.src('vnf0826', 'VietnamFinance — BIDV phát hành gần 500 triệu cổ phiếu', '26/08/2026', 'https://vietnamfinance.vn/bidv-phat-hanh-gan-500-trieu-co-phieu-tang-von-dieu-le-len-gan-77800-ty-d149734.html')
h.src('vb0726', 'Vietbao — Big 3 chi hơn 10.500 tỷ đồng cổ tức', '15/07/2026', 'https://vietbao.vn/big-3-chi-hon-10500-ty-dong-co-tuc-ngan-hang-nha-nuoc-nhan-gan-70-599036.html')
h.src('vs0326', 'Vietstock — Hoàn tất chào bán riêng lẻ, BIDV tăng vốn lên hơn 72.800 tỷ', '26/03/2026', 'https://vietstock.vn/2026/03/hoan-tat-chao-ban-rieng-le-bidv-tang-von-dieu-le-len-hon-72800-ty-757-1416714.htm')
h.src('nqs1226', 'Người Quan sát — BIDV dẫn đầu Big 4 về vốn điều lệ', '17/12/2026', 'https://nguoiquansat.vn/vuot-vietcombank-bidv-vuon-len-dan-dau-nhom-big-4-ve-von-dieu-le-333824.html')

h.d['gioi_thieu'] = 'Ngân hàng có tổng tài sản lớn nhất Việt Nam, gần 3,5 triệu tỷ đồng. Nhà nước nắm 76,7%, KEB Hana Bank (Hàn Quốc) là cổ đông chiến lược. Năm 2026 tăng vốn ba lần, thay cả Chủ tịch lẫn Tổng Giám đốc; nợ xấu tăng mạnh trong khi trích lập giảm.'
h.ent('bid', 'Ngân hàng TMCP Đầu tư và Phát triển Việt Nam', 'ngan_hang', ma='BID', san='HOSE', ngan='BIDV', trungtam=True, mo_ta='Thành lập 26/04/1957; niêm yết HOSE 24/01/2014. Vốn điều lệ 91.754 tỷ đồng sau đợt phát hành kết thúc 09/12/2026.')
h.ent('sbv', 'Ngân hàng Nhà nước Việt Nam', 'nha_nuoc', ngan='NHNN')
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
h.ent('hana', 'KEB Hana Bank', 'ngan_hang', ngan='KEB Hana', nuoc_ngoai=True, nganh='Ngân hàng Hàn Quốc')
LD = (('lnl', 'Lê Ngọc Lâm', 'Chủ tịch HĐQT', '01/07/2026'), ('hvh', 'Hoàng Việt Hùng', 'Thành viên HĐQT, Tổng Giám đốc', '01/07/2026'), ('kss', 'Kim Sang Soo', 'Thành viên HĐQT, đại diện KEB Hana Bank', '24/04/2026'),
      ('txh', 'Trần Xuân Hoàng', 'Thành viên HĐQT', '2026'), ('nvd', 'Ngô Văn Dũng', 'Thành viên HĐQT', '2026'), ('pqt', 'Phạm Quang Tùng', 'Thành viên HĐQT', '2026'), ('lkh', 'Lê Kim Hòa', 'Thành viên HĐQT', '2026'),
      ('dvt', 'Đặng Văn Tuyên', 'Thành viên HĐQT', '2026'), ('qhh', 'Quách Hùng Hiệp', 'Thành viên HĐQT', '2026'), ('nvt', 'Nguyễn Văn Thạnh', 'Thành viên độc lập HĐQT', '2026'))
for i, t, c, n in LD:
    h.ent(i, t, 'ca_nhan', vai=c, an_vai=i not in ('lnl',))
    h.rel(i, 'bid', 'lanh_dao', ngay=n, src=('bidv_ld', 'ma0626') if i in ('lnl', 'hvh') else ('bidv_ld', 'ma0426') if i == 'kss' else ('bidv_ld',), chuc=c)
h.rel('kss', 'hana', 'lanh_dao', ngay='04/2026', src=('ma0426',), chuc='Giám đốc điều hành Khối Toàn cầu; đại diện phần vốn tại BIDV')
h.rel('sbv', 'bid', 'so_huu', 76.73, '07/2026', ('tcbs0726', 'vs_hs'), ghi='5.586.154.083 cổ phần (31/12/2025) trên 7,28 tỷ cổ phiếu sau đợt riêng lẻ. Hai đợt phát hành sau chia đều cho cổ đông nên không đổi tỷ lệ.')
h.rel('hana', 'bid', 'so_huu', 14.21, '07/2026', ('tcbs0726', 'ma0426'), ghi='Cổ đông chiến lược từ 11/2019; giảm từ 15% vì không tham gia đợt riêng lẻ Q1/2026.')
h.rel('scic', 'bid', 'gop_von', None, '03/2026', ('vs0326',), 'trung_binh', 'Có tên trong danh sách mua đợt chào bán riêng lẻ; nguồn không nêu số cổ phiếu. Cổ phiếu bị hạn chế chuyển nhượng 1 năm từ 24/03/2026.')
SUB = (('bamc', 'Công ty TNHH Quản lý Nợ và Khai thác Tài sản BIDV', 'BAMC', 100, 'Quản lý nợ và tài sản', 0), ('bidc', 'Ngân hàng Đầu tư và Phát triển Campuchia', 'BIDC', 98.5, 'Ngân hàng tại Campuchia', 0),
       ('lvb', 'Ngân hàng Liên doanh Lào – Việt', 'LaoVietBank', 65, 'Ngân hàng tại Lào', 0), ('mhbs', 'CTCP Chứng khoán MHB', 'MHBS', 60, 'Chứng khoán', 0),
       ('bsi', 'CTCP Chứng khoán BIDV', 'BSC', 51.97, 'Chứng khoán', 'BSI'), ('bic', 'Tổng CTCP Bảo hiểm BIDV', 'BIC', 51.01, 'Bảo hiểm phi nhân thọ', 'BIC'),
       ('bsl', 'Công ty TNHH Cho thuê Tài chính BIDV – SuMi TRUST', 'BSL', 50, 'Cho thuê tài chính', 0), ('tower', 'Công ty Liên doanh Tháp BIDV', 'BIDV Tower', 55, 'Bất động sản văn phòng (liên doanh)', 0),
       ('vrb', 'Ngân hàng Liên doanh Việt – Nga', 'VRB', 49.5, 'Ngân hàng (liên doanh)', 0), ('metlife', 'Công ty TNHH Bảo hiểm Nhân thọ BIDV MetLife', 'BIDV MetLife', 37.25, 'Bảo hiểm nhân thọ (liên doanh)', 0),
       ('valc', 'CTCP Cho thuê Máy bay Việt Nam', 'VALC', 18.52, 'Cho thuê máy bay (liên kết)', 0))
T = ('tcbs0726',)
for i, t, n, ty, ng, ma in SUB:
    h.ent(i, t, 'ngan_hang' if i in ('bidc', 'lvb', 'vrb') else 'cong_ty', ngan=n, nganh=ng, **(dict(ma=ma, san='HOSE') if ma else {}))
    h.rel('bid', i, 'so_huu', ty, '07/2026', T + (('cbtt0626',) if i in ('bamc', 'bidc', 'lvb', 'mhbs', 'bsi', 'bic', 'bsl') else ()))
for i, t, n, ty, ng, me in (('cvs', 'CTCP Chứng khoán Campuchia – Việt Nam', 'CVS', 98.5, 'Chứng khoán tại Campuchia', 'bidc'), ('lvi', 'Công ty Liên doanh Bảo hiểm Lào – Việt', 'LVI', 33.15, 'Bảo hiểm tại Lào', 'bic'),
                            ('cvi', 'Công ty Bảo hiểm Campuchia – Việt Nam', 'CVI', 26.01, 'Bảo hiểm tại Campuchia', 'bic')):
    h.ent(i, t, 'cong_ty', ngan=n, nganh=ng)
    h.rel('bid', i, 'so_huu', ty, '07/2026', T, ghi='Tỷ lệ lợi ích gián tiếp của BIDV, qua ' + me.upper() + '.')
    h.rel(me, i, 'gop_von', None, '30/06/2026', ('cbtt0626',), ghi='Đơn vị trực tiếp nắm vốn; tỷ lệ trực tiếp chưa có.')
h.d['kiem_soat'] = dict(chu_thich_co_dong='Theo TCBS 07/2026, sau đợt chào bán riêng lẻ. Sở hữu nước ngoài khoảng 18,1%, trần 30%.', nguon_co_dong=['tcbs0726'],
    ghi_chu='Nhà nước kiểm soát tuyệt đối. Nhiều báo năm 2026 vẫn ghi 80,99% và 15%, là tỷ lệ cũ; xem mục Đối chiếu.', nguon=['tcbs0726', 'vs_hs'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 29483, 'tỷ đồng', '9T/2026', ('nqs1026', 'vs1026', 'vnb1226'), ghi='+24,8%'),
               F('Tổng tài sản', 3493271, 'tỷ đồng', '30/09/2026', ('ma1126',), ghi='+4,9% từ đầu năm; lớn nhất ngành'),
               F('Cho vay khách hàng', 2561795, 'tỷ đồng', '30/09/2026', ('ma1126',), ghi='+8% từ đầu năm'),
               F('Tỷ lệ nợ xấu', 1.85, '%', '30/09/2026', ('nqs1026', 'vs1026', 'ma1126'), ghi='Cuối 2025: 1,47%. Bao phủ 73,4%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['chu_thich_quy'] = 'Q3 tăng 39,3% so với cùng kỳ; khoảng một nửa mức tăng đến từ giảm trích lập dự phòng, theo Người Quan sát.'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=8572, nguon=['ma0626']), dict(ky='Q2/2026', gia_tri=10333, nguon=['vnf0826', 'ma0626'], cach_tinh='= 6T (18.905) − Q1 (8.572)'),
             dict(ky='Q3/2026', gia_tri=10579, nguon=['nqs1026', 'vs1026'])]
tc['kqkd'] = [F('Thu nhập lãi thuần', 17056, 'tỷ đồng', 'Q3/2026', ('ma1126', 'nqs1026'), ghi='+12,4%'),
              F('Tổng thu nhập hoạt động (TOI)', 23206, 'tỷ đồng', 'Q3/2026', ('ma1126',), ghi='+9,7%'),
              F('Chi phí hoạt động', 7987, 'tỷ đồng', 'Q3/2026', ('ma1126', 'vs1026'), ghi='+8,3%'),
              F('Chi phí dự phòng', 4640, 'tỷ đồng', 'Q3/2026', ('ma1126', 'nqs1026'), ghi='−25%'),
              F('Lợi nhuận trước thuế', 10579, 'tỷ đồng', 'Q3/2026', ('nqs1026', 'vs1026'), ghi='+39,3%'),
              F('Lợi nhuận sau thuế', 8473, 'tỷ đồng', 'Q3/2026', ('nqs1026', 'ma1126'), ghi='+39,2%'),
              F('NIM', 2.07, '%', 'Q3/2026', ('vnb1226',), 'trung_binh', 'Nguồn ghi "khoảng"'),
              F('Thu nhập lãi thuần', 50594, 'tỷ đồng', '9T/2026', ('ma1126', 'nqs1026'), ghi='+14,7%'),
              F('Chi phí dự phòng', 15959, 'tỷ đồng', '9T/2026', ('vs1026', 'nqs1026'), ghi='−5,4%'),
              F('Lợi nhuận sau thuế', 23647, 'tỷ đồng', '9T/2026', ('nqs1026',), ghi='+24,8%'),
              F('Lợi nhuận trước thuế', 37788, 'tỷ đồng', 'Năm 2025', T, ghi='Hợp nhất')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 2360525, 'tỷ đồng', '30/09/2026', ('ma1126',), ghi='+6,2%'),
                 F('Giấy tờ có giá phát hành', 311013, 'tỷ đồng', '30/09/2026', ('nqs1026',), ghi='+38%, chủ yếu chứng chỉ tiền gửi'),
                 F('Nợ xấu (nhóm 3–5)', 47486, 'tỷ đồng', '30/09/2026', ('nqs1026', 'vs1026'), ghi='+35,8%; nhóm 5 là 26.973 tỷ'),
                 F('Nợ nhóm 2', 39505, 'tỷ đồng', '30/09/2026', ('nqs1026', 'vnb1226'), ghi='+25,6%'),
                 F('Số dư dự phòng cho vay', 34871, 'tỷ đồng', '30/09/2026', ('ma1126', 'nqs1026'), ghi='Gần như không đổi so với cuối 2025'),
                 F('Vốn tự có hợp nhất', 269065, 'tỷ đồng', '30/06/2026', ('cbtt0626',), ghi='Vốn cấp 1: 191.499 tỷ'),
                 F('Vốn điều lệ', 91754, 'tỷ đồng', '09/12/2026', ('nqs1226',), ghi='Đầu năm: 70.214 tỷ')]
tc['tinh_ra'] = [dict(chi_tieu='Cho vay / tiền gửi khách hàng', cong_thuc='2.561.795 / 2.360.525', ket_qua=108.5, don_vi='%', ky='30/09/2026'),
                 dict(chi_tieu='Lợi nhuận trước thuế trên mỗi nhân viên, 9 tháng', cong_thuc='29.483 tỷ / 28.769 người', ket_qua=1.02, don_vi='tỷ đồng', ky='9T/2026')]
h.d['hoat_dong'] = [F('CAR hợp nhất', 10.01, '%', '30/06/2026', ('cbtt0626',), ghi='Cấp 1: 7,12%. Riêng lẻ: 9,84%'),
                    F('Tỷ trọng tiền gửi không kỳ hạn', 19.9, '%', '30/09/2026', ('nqs1026',), ghi='Đầu năm: 21,1%'),
                    F('CIR', 32.7, '%', '9T/2026', ('nqs1026',), ghi='Cùng kỳ: 33,8%'),
                    F('Nhân sự', 28769, 'người', '30/09/2026', ('ma1126',), ghi='−504 từ đầu năm'),
                    F('Sở hữu nước ngoài', 18.1, '%', '07/2026', T, ghi='Trần 30%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='An toàn vốn mỏng và pha loãng', noi_dung='CAR hợp nhất 10,01%, vốn cấp 1 chỉ 7,12%. Số cổ phiếu tăng từ 7,02 lên 9,18 tỷ trong năm 2026.', nguon=['tcbs0726', 'cbtt0626', 'nqs1226']),
                 dict(muc='Nợ xấu tăng mạnh', noi_dung='Nợ xấu tăng 35,8% trong 9 tháng; nợ nhóm 3 gấp 2,9 lần, nợ nhóm 2 tăng 25,6%.', nguon=['nqs1026', 'vnb1226']),
                 dict(muc='Bộ đệm dự phòng giảm', noi_dung='Bao phủ nợ xấu từ 99,9% xuống 73,4%; có thể phải tăng trích lập trong quý IV.', nguon=['vnb1226', 'nqs1026']),
                 dict(muc='Biên lãi mỏng', noi_dung='Chi phí lãi Q3 tăng 57,4%, nhanh hơn thu nhập lãi (+39,7%). TCBS xếp biên lãi mỏng và áp lực thanh khoản vào nhóm rủi ro chính.', nguon=['nqs1026', 'tcbs0726'])]
for a in (('1957-04-26', 'Thành lập với tên Ngân hàng Kiến thiết Việt Nam', 'lich_su', T), ('2011-12-28', 'Phát hành cổ phiếu lần đầu ra công chúng', 'von', T), ('2014-01-24', 'Niêm yết trên HOSE', 'von', T),
          ('2015-05-25', 'Sáp nhập Ngân hàng MHB', 'tai_cau_truc', T), ('2019-11-11', 'KEB Hana Bank mua 603,3 triệu cổ phiếu, khoảng 20.300 tỷ đồng', 'von', T),
          ('2026-03-24', 'Hoàn tất chào bán riêng lẻ 258,7 triệu cổ phiếu, giá bình quân 38.900 đồng, thu khoảng 10.064 tỷ', 'von', ('vs0326',)),
          ('2026-04-24', 'ĐHĐCĐ: kế hoạch nâng vốn điều lệ lên tối đa 99.558 tỷ; ông Kim Sang Soo thay đại diện KEB Hana', 'quan_tri', ('ma0426', 'bidv_ld')),
          ('2026-07-01', 'Ông Lê Ngọc Lâm làm Chủ tịch HĐQT, ông Hoàng Việt Hùng làm Tổng Giám đốc; ông Phan Đức Tú nghỉ hưu', 'quan_tri', ('ma0626', 'bidv_ld')),
          ('2026-08-18', 'Phát hành 498 triệu cổ phiếu thưởng từ quỹ dự trữ, vốn lên 77.782 tỷ', 'von', ('vnf0826',)),
          ('2026-08-20', 'Ngày dự kiến trả cổ tức tiền mặt khoảng 3.276 tỷ (chốt quyền 20/07)', 'von', ('vb0726',)),
          ('2026-10-30', 'KQKD 9 tháng: LNTT 29.483 tỷ (+24,8%), nợ xấu 47.486 tỷ', 'ket_qua', ('vs1026', 'nqs1026')),
          ('2026-12-09', 'Kết thúc phát hành 1,397 tỷ cổ phiếu trả cổ tức (tỷ lệ 17,96%), vốn lên 91.754 tỷ', 'von', ('nqs1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Sở hữu của NHNN và KEB Hana', cac_so=[('76,73% và 14,21%', 'TCBS, 07/2026', 'tcbs0726'), ('80,99% và 15%', 'Vietbao 07/2026', 'vb0726'), ('80,99% và 15%', 'VietnamFinance 08/2026', 'vnf0826'), ('5.586.154.083 và 1.034.627.290 cổ phần', 'Vietstock, 31/12/2025', 'vs_hs')],
                         ket_luan='Dùng số TCBS: số cổ phần chia cho 7,28 tỷ cổ phiếu ra đúng 76,73% và 14,21%. Mức 80,99% và 15% khớp với vốn cũ 68.975 tỷ (đầu 2025), trước các đợt phát hành riêng lẻ. Vì vậy số cổ tức báo chí ước tính theo tỷ lệ cũ cũng cao hơn thực tế.'),
                    dict(chi_tieu='LNTT 9T/2026', cac_so=[('29.483 tỷ (+24,8%)', 'Người Quan sát, Vietstock, VnBusiness', 'nqs1026'), ('28.483 tỷ (+20,5%)', 'Mekong ASEAN', 'ma1126')], ket_luan='29.483 tỷ đúng: bằng 6T (18.905) cộng Q3 (10.579), lệch 1 do làm tròn.'),
                    dict(chi_tieu='Ngày của cổ tức tiền mặt', cac_so=[('Chốt quyền 20/07, trả 20/08', 'Vietbao', 'vb0726'), ('Chốt danh sách ngày 20/08', 'VietnamFinance', 'vnf0826')], ket_luan='Dùng 20/07 và 20/08; VietnamFinance nhiều khả năng lẫn ngày trả với ngày chốt quyền.')]
h.d['chua_co'] = ['Vốn chủ sở hữu và CAR tại 30/09/2026.', 'Số cổ phiếu SCIC và từng nhà đầu tư mua trong đợt riêng lẻ 03/2026.', 'Chỉ tiêu lợi nhuận 2026 bằng số (phụ thuộc phê duyệt của cơ quan nhà nước).', 'Tỷ lệ trực tiếp của BIC tại LVI, CVI và của BIDC tại CVS.', 'Công ty Lương thực Campuchia – Việt Nam (lợi ích gián tiếp 32,51% theo TCBS) chưa đưa lên bản đồ vì chưa rõ đơn vị nắm vốn.']
h.save()
