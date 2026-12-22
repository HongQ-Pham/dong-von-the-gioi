# MSN, MCH, VNM, SAB, MWG
from dnlib import Ho
# ---------- MSN
h = Ho('MSN', 'CTCP Tập đoàn Masan', 'masan.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Masan báo lãi 9 tháng vượt 10.300 tỷ, hoàn thành sớm kế hoạch năm', '22/10/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-masan-msn-bao-lai-9-thang-vuot-moc-10-300-ty-dong-hoan-thanh-som-ke-hoach-nam.html')
h.src('vnb1024', 'VnBusiness — Cổ đông nào nắm nhiều cổ phiếu Masan Group nhất', '25/10/2024', 'https://vnbusiness.vn/co-dong-nao-nam-giu-nhieu-nhat-co-phieu-cua-masan-group.html')
h.src('vnb1126', 'VnBusiness — Vừa đón thêm cổ đông ngoại, người nội bộ Masan có động thái gây chú ý', '11/11/2026', 'https://vnbusiness.vn/vua-don-them-co-dong-ngoai-nguoi-noi-bo-masan-co-dong-thai-gay-chu-y.html')
h.src('bpl_mch', 'Báo Pháp luật — Masan nâng sở hữu tại Masan Consumer lên gần 75%', '25/10/2026', 'https://doanhnhan.baophapluat.vn/masan-group-msn-nang-so-huu-tai-masan-consumer-mch-len-gan-75-loi-nhuan-9-thang-vuot-5-200-ty-dong.html')
h.src('dnhn0826', 'Doanh nghiệp và Hội nhập — Cơ cấu cổ đông Techcombank', '28/08/2026', 'https://doanhnghiephoinhap.vn/co-cau-co-dong-cua-techcombank-hien-ra-sao-147429.html')
h.d['gioi_thieu'] = 'Tập đoàn tiêu dùng – bán lẻ của ông Nguyễn Đăng Quang: Masan Consumer (MCH), chuỗi WinMart/WinCommerce, thịt Masan MEATLife, khoáng sản Masan High-Tech Materials và khoản đầu tư lớn vào Techcombank. Lợi nhuận 9 tháng 2026 gấp 2,3 lần, vượt kế hoạch năm.'
h.ent('msn', 'CTCP Tập đoàn Masan', 'holding', ma='MSN', san='HOSE', ngan='Masan Group', trungtam=True)
h.ent('masancorp', 'CTCP Masan', 'holding', ngan='CTCP Masan', mo_ta='Công ty qua đó ông Nguyễn Đăng Quang nắm phần lớn cổ phần Masan Group.')
h.ent('ndq', 'Nguyễn Đăng Quang', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('nhy', 'Nguyễn Hoàng Yến', 'ca_nhan', vai='Vợ ông Nguyễn Đăng Quang; cổ đông')
h.ent('mch', 'CTCP Hàng tiêu dùng Masan (Masan Consumer)', 'cong_ty', ma='MCH', ngan='Masan Consumer')
h.ent('lepus', 'Lepus Investment', 'cong_ty', ngan='Lepus', mo_ta='Công ty con 98% của Masan Group.')
h.ent('wcm', 'CTCP WinCommerce', 'cong_ty', ngan='WinCommerce', nganh='Bán lẻ (WinMart)')
h.ent('mml', 'CTCP Masan MEATLife', 'cong_ty', ma='MML', ngan='Masan MEATLife')
h.ent('mht', 'CTCP Masan High-Tech Materials', 'cong_ty', ma='MSR', ngan='Masan High-Tech Materials')
h.ent('tcb', 'Ngân hàng TMCP Kỹ Thương Việt Nam', 'ngan_hang', ma='TCB', ngan='Techcombank')
V = ('vnb1024',)
h.rel('masancorp', 'msn', 'so_huu', 31.19, '07/2024', V, 'trung_binh', 'Báo cáo quản trị 07/2024; chưa có số mới hơn.')
h.rel('nhy', 'msn', 'so_huu', 3.35, '11/2026', ('vnb1126',), ghi='Danh sách 07/2024 ghi 3,36%.')
h.rel('ndq', 'masancorp', 'gop_von', None, '2024', V, 'trung_binh', 'Ông Quang nắm Masan Group chủ yếu gián tiếp qua CTCP Masan; tỷ lệ trong CTCP Masan chưa công bố.')
h.rel('nhy', 'ndq', 'gia_dinh', src=V, chuc='Vợ')
h.rel('ndq', 'msn', 'lanh_dao', src=V + ('vnb1126',), chuc='Chủ tịch HĐQT')
h.rel('msn', 'mch', 'so_huu', 74.9, '23/10/2026', ('bpl_mch',), ghi='Từ 69,4%; gồm 5,58% qua Lepus.')
h.rel('msn', 'lepus', 'so_huu', 98, '10/2026', ('bpl_mch',))
h.rel('lepus', 'mch', 'so_huu', 5.58, '23/10/2026', ('bpl_mch',))
for b in ('wcm', 'mml', 'mht'):
    h.rel('msn', b, 'so_huu', None, '2026', ('bpl1026',), 'trung_binh', 'Công ty con; tỷ lệ chưa có từ nguồn đã đọc.')
h.rel('msn', 'tcb', 'so_huu', 15.2, '07/2024', ('dnhn0826',), 'trung_binh', 'Nhóm Masan (gồm bên liên quan) theo công bố 07/2024; SSI ghi 14,8%.')
h.d['kiem_soat'] = dict(nhom=['ndq', 'masancorp', 'nhy'], ten_nhom='Ông Nguyễn Đăng Quang, vợ và CTCP Masan', chu_thich_co_dong='Báo cáo quản trị 07/2024; tỷ lệ bà Yến cập nhật 11/2026.', nguon_co_dong=['vnb1024', 'vnb1126'],
    ghi_chu='CTCP Masan 31,19% cộng bà Yến khoảng 3,4% là khoảng 34,5%. Ông Quang chỉ nắm trực tiếp 18 cổ phiếu.', nguon=['vnb1024'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 89118, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+52,7%'),
               F('LNST trước lợi ích cổ đông thiểu số', 10325, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='Gấp 2,3 lần; vượt kế hoạch cơ sở 10.000 tỷ'),
               F('LNST thuộc cổ đông công ty mẹ', 8042, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='Gấp 3,1 lần'),
               F('Nợ ròng / EBITDA', 2.0, 'lần', 'Q3/2026', ('bpl1026',), ghi='Từ 2,4 lần ở Q2')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=52137, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (89.118) − Q3 (36.981)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=36981, nguon=['bpl1026'], ghi='+74,7%')]
tc['kqkd'] = [F('Doanh thu thuần', 36981, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+74,7%'),
              F('LNST trước lợi ích CĐTS', 4552, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Gấp 2,4 lần'),
              F('LNST thuộc cổ đông công ty mẹ', 3671, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Gấp 3 lần'),
              F('EBITDA', 19500, 'tỷ đồng', '9T/2026', ('bpl1026',), 'trung_binh', '"Khoảng 19.500 tỷ"')]
h.d['hoat_dong'] = [F('Doanh thu WinCommerce', 12775, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+21,2%; 5.486 cửa hàng'),
                    F('Doanh thu Masan High-Tech Materials', 14557, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Gấp 7,1 lần'),
                    F('Lãi từ Techcombank (công ty liên kết)', 1410, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+13,5%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Đòn bẩy tài chính', noi_dung='Nợ ròng/EBITDA 2,0 lần; báo chí nêu nợ ròng vẫn tăng dù lợi nhuận tăng.', nguon=['bpl1026']),
                 dict(muc='Lợi nhuận một phần từ khoáng sản', noi_dung='MHT đóng góp 2.148 tỷ LNST quý III nhờ giá vonfram; mảng này biến động theo giá hàng hóa.', nguon=['bpl1026'])]
for a in (('2026-10-09', 'Lepus mua 73 triệu cổ phiếu MCH (đến 23/10), Masan nâng sở hữu MCH lên 74,9%', 'von', ('bpl_mch',)),
          ('2026-10-22', 'KQKD 9 tháng: LNST trước CĐTS 10.325 tỷ', 'ket_qua', ('bpl1026',)),
          ('2026-11-13', 'Con gái Chủ tịch đăng ký bán gần 8,5 triệu cổ phiếu MSN', 'von', ('vnb1126',))):
    h.ev(*a)
h.d['chua_co'] = ['Tỷ lệ của CTCP Masan sau 07/2024.', 'Tỷ lệ tại WinCommerce, MML, MHT, Phúc Long.', 'Nợ vay, trái phiếu chi tiết.', 'Cổ đông nước ngoài lớn (SK, Alibaba, Bain...).']
h.save()

# ---------- MCH
h = Ho('MCH', 'CTCP Hàng tiêu dùng Masan', 'masan-consumer.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Masan nâng sở hữu tại Masan Consumer lên gần 75%, lợi nhuận 9 tháng vượt 5.200 tỷ', '25/10/2026', 'https://doanhnhan.baophapluat.vn/masan-group-msn-nang-so-huu-tai-masan-consumer-mch-len-gan-75-loi-nhuan-9-thang-vuot-5-200-ty-dong.html')
h.src('vnb_vh', 'VnBusiness — Cổ phiếu MCH tăng 11 phiên liên tiếp, vốn hóa gần 193.000 tỷ', '2026', 'https://vnbusiness.vn/co-phieu-mch-tang-11-phien-lien-tiep-von-hoa-masan-consumer-len-gan-193000-ty.html')
h.d['gioi_thieu'] = 'Công ty hàng tiêu dùng của Masan (nước mắm Chin-su, mì Omachi, Kokomi, cà phê Vinacafé, bia, nước giải khát). Vào rổ VN30 từ 08/2026. Masan Group nắm 74,9%.'
h.ent('mch', 'CTCP Hàng tiêu dùng Masan', 'cong_ty', ma='MCH', san='HOSE', nganh='Hàng tiêu dùng', ngan='Masan Consumer', trungtam=True)
h.ent('msn', 'CTCP Tập đoàn Masan', 'holding', ma='MSN', ngan='Masan Group')
h.ent('lepus', 'Lepus Investment', 'cong_ty', ngan='Lepus', mo_ta='Công ty con 98% của Masan Group.')
h.ent('dthy', 'Đỗ Thị Hoàng Yến', 'ca_nhan', vai='Chủ tịch HĐQT')
B = ('bpl1026',)
h.rel('msn', 'mch', 'so_huu', 74.9, '23/10/2026', B, ghi='Gồm phần qua Lepus; trước đó 69,4%.')
h.rel('msn', 'lepus', 'so_huu', 98, '10/2026', B)
h.rel('lepus', 'mch', 'so_huu', 5.58, '23/10/2026', B, ghi='Mua 73 triệu cổ phiếu 09–23/10/2026.')
h.rel('dthy', 'mch', 'lanh_dao', ngay='10/2026', src=B, chuc='Chủ tịch HĐQT')
h.d['kiem_soat'] = dict(nhom=['msn', 'lepus'], ten_nhom='Masan Group', chu_thich_co_dong='Sau đợt mua của Lepus, 23/10/2026.', nguon_co_dong=['bpl1026'], ghi_chu='Tỷ lệ tự do chuyển nhượng khoảng 25%.', nguon=['bpl1026'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 24380, 'tỷ đồng', '9T/2026', B, ghi='+14,6%'), F('LNST trước lợi ích CĐTS', 5222, 'tỷ đồng', '9T/2026', B, ghi='+12%'),
               F('Doanh thu thuần', 8743, 'tỷ đồng', 'Q3/2026', B, ghi='+16%; tăng trưởng quý cao nhất 3 năm'), F('LNST trước lợi ích CĐTS', 1938, 'tỷ đồng', 'Q3/2026', B, ghi='+14,1%')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=15637, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (24.380) − Q3 (8.743)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=8743, nguon=['bpl1026'])]
tc['kqkd'] = list(tc['chinh'])
tc['tinh_ra'] = [dict(chi_tieu='Biên LNST 9 tháng', cong_thuc='5.222 / 24.380', ket_qua=21.4, don_vi='%', ky='9T/2026')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Thanh khoản cổ phiếu', noi_dung='Masan Group tăng sở hữu lên 74,9% làm giảm lượng cổ phiếu tự do.', nguon=['bpl1026'])]
h.ev('2026-10-23', 'Masan Group nâng sở hữu lên 74,9% qua Lepus', 'von', B)
h.d['chua_co'] = ['Tổng tài sản, tiền mặt, nợ vay.', 'Doanh thu theo ngành hàng.', 'Tổng Giám đốc.', 'Ngày chuyển niêm yết sang HOSE.']
h.save()

# ---------- VNM
h = Ho('VNM', 'CTCP Sữa Việt Nam', 'vinamilk.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Vinamilk lãi ròng quý III tăng 17%, hoàn thành gần 88% kế hoạch năm', '31/10/2026', 'https://doanhnhan.baophapluat.vn/sua-viet-nam-vinamilk-lai-rong-quy-iii-tang-17-hoan-thanh-gan-88-ke-hoach-loi-nhuan-nam.html')
h.src('inv0126', 'The Investor — JC&C lên kế hoạch thoái toàn bộ 6% còn lại tại Vinamilk', '25/01/2026', 'https://theinvestor.vn/jcc-plans-full-exit-from-vietnams-dairy-giant-vinamilk-with-sale-of-remaining-6-stake-d18221.html')
h.src('inv_ac', 'The Investor — Thành viên HĐQT Alain Cany rời Vinamilk sau khi JC&C giảm sở hữu', '2026', 'https://theinvestor.vn/vinamilk-board-member-alain-cany-to-step-down-following-jccs-ownership-reduction-d18320.html')
h.d['gioi_thieu'] = 'Doanh nghiệp sữa lớn nhất Việt Nam. Nhà nước (SCIC) nắm 36%, F&N (Singapore, thuộc ThaiBev) gần 25%. Nắm lượng tiền và tiền gửi gần 27.000 tỷ, gần nửa tổng tài sản. JC&C rút khỏi Vinamilk đầu 2026.'
h.ent('vnm', 'CTCP Sữa Việt Nam', 'cong_ty', ma='VNM', san='HOSE', nganh='Sữa và thực phẩm', ngan='Vinamilk', trungtam=True)
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
h.ent('fn', 'F&N Dairy Investments Pte. Ltd.', 'holding', ngan='F&N', nuoc_ngoai=True, mo_ta='Thuộc Fraser and Neave (Singapore).')
h.ent('pv', 'Platinum Victory Pte. Ltd. (JC&C)', 'holding', ngan='Platinum Victory', nuoc_ngoai=True, mo_ta='Thuộc Jardine Cycle & Carriage.')
I = ('inv0126',)
h.rel('scic', 'vnm', 'so_huu', 36.0, '01/2026', I, ghi='Gần 752,5 triệu cổ phiếu.')
h.rel('fn', 'vnm', 'so_huu', 25.0, '01/2026', I, 'trung_binh', '"Gần 25%"; mua thêm 96 triệu cổ phiếu (4,6%) từ Platinum Victory 12/2025.')
h.rel('pv', 'vnm', 'so_huu', 6.02, '01/2026', I, 'trung_binh', 'Đăng ký bán toàn bộ 125,76 triệu cổ phiếu 28/01–26/02/2026; kết quả chưa xác nhận trong nguồn đã đọc.')
h.src('ndt0426', 'Nhà Đầu tư — Tăng trưởng quý I khởi sắc, Vinamilk vẫn giữ kế hoạch 2026 thận trọng', '23/04/2026', 'https://nhadautu.vn/tang-truong-quy-i-khoi-sac-vinamilk-van-giu-ke-hoach-2026-than-trong-d104512.html')
h.ent('mkl', 'Mai Kiều Liên', 'ca_nhan', vai='Thành viên HĐQT, Tổng Giám đốc')
h.rel('mkl', 'vnm', 'lanh_dao', ngay='23/04/2026', src=('ndt0426',), chuc='Thành viên HĐQT, Tổng Giám đốc')
h.d['kiem_soat'] = dict(nhom=['scic'], ten_nhom='SCIC (Nhà nước)', chu_thich_co_dong='Theo The Investor, 01/2026.', nguon_co_dong=['inv0126'],
    ghi_chu='SCIC 36% đủ quyền phủ quyết; F&N gần 25% là cổ đông lớn thứ hai và đã nhiều lần muốn tăng sở hữu.', nguon=['inv0126'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 53461, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+14,5%; 80,4% kế hoạch'),
               F('Lợi nhuận sau thuế', 8605, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+30,6%; 87,6% kế hoạch'),
               F('Tổng tài sản', 57892, 'tỷ đồng', '30/09/2026', ('bpl1026',)),
               F('Tiền và tiền gửi có kỳ hạn', 26940, 'tỷ đồng', '30/09/2026', ('bpl1026',), 'trung_binh', '"Khoảng 26.940 tỷ"; 46,5% tổng tài sản')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=34996, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (53.461) − Q3 (18.465)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=18465, nguon=['bpl1026'], ghi='+8,7%')]
tc['kqkd'] = [F('Doanh thu thuần', 18465, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+8,7%'), F('Lợi nhuận trước thuế', 3694, 'tỷ đồng', 'Q3/2026', ('bpl1026',)),
              F('LNST thuộc cổ đông công ty mẹ', 2964, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+17,3%'),
              F('Doanh thu nước ngoài', 12148, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+27,9%'), F('Biên lợi nhuận gộp', 42.5, '%', '9T/2026', ('bpl1026',))]
tc['can_doi'] = [F('Vốn chủ sở hữu', 38264, 'tỷ đồng', '30/09/2026', ('bpl1026',)), F('Dòng tiền kinh doanh', 7746, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+10,5%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Cổ đông lớn thay đổi', noi_dung='JC&C thoái toàn bộ; Nhà nước nhiều lần đăng ký thoái vốn; F&N có thể tăng sở hữu.', nguon=['inv0126'])]
for a in (('2025-12', 'F&N mua 96 triệu cổ phiếu (4,6%) từ Platinum Victory, giá trị khoảng 6.010 tỷ', 'von', I),
          ('2026-01-28', 'Platinum Victory đăng ký bán toàn bộ 6,02% (đến 26/02/2026)', 'von', I),
          ('2026-10-31', 'KQKD 9 tháng: LNST 8.605 tỷ, +30,6%', 'ket_qua', ('bpl1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Kết quả đợt bán của Platinum Victory (02/2026).', 'Chủ tịch HĐQT 2026 (đã có Tổng Giám đốc).', 'Tỷ lệ tại công ty con (Mộc Châu Milk, Driftwood, Angkor Milk...).']
h.save()

# ---------- SAB
h = Ho('SAB', 'Tổng CTCP Bia – Rượu – Nước giải khát Sài Gòn', 'sabeco.json', phien_ban='2026-12-22'); F = Ho.F
h.src('inv1026', 'The Investor — Sabeco do ThaiBev kiểm soát báo lãi 9 tháng tăng 8,9%', '30/10/2026', 'https://theinvestor.vn/thaibev-controlled-sabeco-posts-89-nine-month-profit-rise-plans-149-mln-cash-dividend-d20335.html')
h.src('vcci_tm', 'VCCI — Sabeco nắm hơn 18.500 tỷ tiền nhàn rỗi', '2026', 'https://www.vcci.com.vn/news/sabeco-nam-hon-18500-ty-tien-nhan-roi-thu-lai-ngan-hang-hang-tram-ty-dong')
h.d['gioi_thieu'] = 'Hãng bia lớn nhất Việt Nam (Saigon, 333). Vietnam Beverage (thuộc ThaiBev, Thái Lan) nắm 53,59% từ năm 2017; SCIC giữ 36%. Doanh thu tăng chậm do luật nồng độ cồn khi lái xe, biên lãi gộp cải thiện.'
h.ent('sab', 'Tổng CTCP Bia – Rượu – Nước giải khát Sài Gòn', 'cong_ty', ma='SAB', san='HOSE', nganh='Bia, đồ uống', ngan='Sabeco', trungtam=True)
h.ent('vbc', 'Công ty TNHH Vietnam Beverage', 'holding', ngan='Vietnam Beverage', nuoc_ngoai=True, mo_ta='Pháp nhân Việt Nam thuộc ThaiBev (Thái Lan).')
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
I = ('inv1026',)
h.rel('vbc', 'sab', 'so_huu', 53.59, '10/2026', I, ghi='Hơn 687 triệu cổ phiếu.')
h.rel('scic', 'sab', 'so_huu', 36.0, '10/2026', I, ghi='Hơn 461 triệu cổ phiếu.')
h.src('nqs0426', 'Người Quan sát — Chủ hãng Bia Sài Gòn lãi quý I hơn 1.200 tỷ, tăng 56%', '23/04/2026', 'https://nguoiquansat.vn/chu-hang-bia-sai-gon-lai-quy-i-hon-1-200-ty-tang-56-lanh-dao-noi-quy-ii-2026-bat-dau-chiu-rui-ro-287836.html')
h.ent('ttcl', 'Tan Teck Chuan Lester', 'ca_nhan', vai='Tổng Giám đốc', nuoc_ngoai=True)
h.rel('ttcl', 'sab', 'lanh_dao', ngay='23/04/2026', src=('nqs0426',), chuc='Tổng Giám đốc')
h.d['kiem_soat'] = dict(nhom=['vbc'], ten_nhom='ThaiBev (qua Vietnam Beverage)', chu_thich_co_dong='Theo The Investor 10/2026.', nguon_co_dong=['inv1026'],
    ghi_chu='Hai cổ đông nắm 89,6%; tỷ lệ tự do chuyển nhượng khoảng 10%.', nguon=['inv1026'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 20030, 'tỷ đồng', '9T/2026', I, ghi='+5,1%'), F('Lợi nhuận sau thuế', 3760, 'tỷ đồng', '9T/2026', I, ghi='+8,9%'),
               F('Biên lợi nhuận gộp', 38.0, '%', '9T/2026', I, ghi='Từ 35,2%'), F('Dòng tiền kinh doanh', 4120, 'tỷ đồng', '9T/2026', I, ghi='+23,1%')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=13350, so_quy=2, nguon=['inv1026'], cach_tinh='= 9T (20.030) − Q3 (6.680)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=6680, nguon=['inv1026'], ghi='+3,8%')]
tc['kqkd'] = [F('Doanh thu thuần', 6680, 'tỷ đồng', 'Q3/2026', I, ghi='+3,8%'), F('Lợi nhuận gộp', 2550, 'tỷ đồng', 'Q3/2026', I, ghi='+6,7%'),
              F('Lợi nhuận gộp', 7620, 'tỷ đồng', '9T/2026', I, ghi='+13,5%'), F('Tạm ứng cổ tức tiền mặt', 3850, 'tỷ đồng', '2026', I, ghi='30% (3.000 đồng/cp); chốt 29/12/2026, trả 02/02/2027')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Nhu cầu bia chậm', noi_dung='Quy định xử phạt nồng độ cồn và sức mua yếu làm doanh thu tăng chậm.', nguon=['inv1026'])]
h.ev('2026-10-30', 'KQKD 9 tháng: LNST 3.760 tỷ; tạm ứng cổ tức tiền 30%', 'ket_qua', I)
h.d['chua_co'] = ['Tổng tài sản, tiền gửi 30/09/2026 (báo chí nêu hơn 18.500 tỷ tiền nhàn rỗi ở kỳ trước).', 'Chủ tịch HĐQT 2026 (đã có Tổng Giám đốc).', 'Công ty con và liên kết.']
h.save()

# ---------- MWG
h = Ho('MWG', 'CTCP Đầu tư Thế Giới Di Động', 'the-gioi-di-dong.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1226', 'Báo Pháp luật — Thế Giới Di Động vượt kế hoạch lợi nhuận năm sau 9 tháng', '07/12/2026', 'https://doanhnhan.baophapluat.vn/the-gioi-di-dong-mwg-vuot-ke-hoach-loi-nhuan-nam-sau-9-thang-doanh-thu-10-thang-dat-hon-167-200-ty-dong.html')
h.src('vb1026', 'Vietbao — Bức tranh tài sản hơn 107.000 tỷ của Thế Giới Di Động', '29/10/2026', 'https://vietbao.vn/buc-tranh-tai-san-hon-107000-ty-dong-cua-the-gioi-di-dong-co-gi-dang-chu-y-613623.html')
h.src('bpl0426', 'Báo Pháp luật — Dragon Capital trở lại ghế cổ đông lớn MWG', '01/04/2026', 'https://doanhnhan.baophapluat.vn/quy-ngoai-dragon-capital-tro-lai-ghe-co-dong-lon-the-gioi-di-dong-mwg-chot-phuong-an-chia-3-000-ty-dong-tien-mat.html')
h.d['gioi_thieu'] = 'Nhà bán lẻ lớn nhất Việt Nam: Thế Giới Di Động, Điện Máy Xanh, Bách Hóa Xanh và EraBlue (Indonesia). Lợi nhuận 9 tháng 2026 gần gấp đôi, vượt kế hoạch năm. Sở hữu phân tán, không có cổ đông chi phối công bố.'
h.ent('mwg', 'CTCP Đầu tư Thế Giới Di Động', 'cong_ty', ma='MWG', san='HOSE', nganh='Bán lẻ', ngan='Thế Giới Di Động', trungtam=True)
h.ent('dc', 'Nhóm quỹ Dragon Capital', 'holding', ngan='Dragon Capital', nuoc_ngoai=True)
h.ent('bhx', 'CTCP Thương mại Bách Hóa Xanh', 'cong_ty', ngan='Bách Hóa Xanh', nganh='Bán lẻ thực phẩm')
h.ent('erablue', 'EraBlue (Indonesia)', 'cong_ty', ngan='EraBlue', nganh='Bán lẻ điện máy')
h.rel('dc', 'mwg', 'so_huu', 5.0, '26/03/2026', ('bpl0426',), ghi='73,53 triệu cổ phiếu, "hơn 5%".')
h.rel('mwg', 'bhx', 'so_huu', None, '2026', ('bpl1226',), 'trung_binh', 'Công ty con; tỷ lệ chưa có từ nguồn đã đọc.')
h.rel('mwg', 'erablue', 'gop_von', None, '2026', ('bpl1226',), 'trung_binh', 'Liên doanh tại Indonesia; tỷ lệ chưa có.')
h.src('bpl0426b', 'Báo Pháp luật — ĐHĐCĐ Thế Giới Di Động: chủ động cắt nửa ESOP, mục tiêu thu 1 tỷ USD từ Apple', '18/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-the-gioi-di-dong-mwg-chu-dong-cat-nua-esop-de-bao-ve-co-dong-he-lo-muc-tieu-thu-1-ty-usd-tu-apple.html')
h.ent('ndtai', 'Nguyễn Đức Tài', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('dvhe', 'Đoàn Văn Hiểu Em', 'ca_nhan', vai='Thành viên HĐQT')
h.rel('ndtai', 'mwg', 'lanh_dao', ngay='18/04/2026', src=('bpl0426b',), chuc='Chủ tịch HĐQT')
h.rel('dvhe', 'mwg', 'lanh_dao', ngay='18/04/2026', src=('bpl0426b',), chuc='Thành viên HĐQT')
h.d['kiem_soat'] = dict(nhom=[], ten_nhom='Không có cổ đông chi phối công bố', chu_thich_co_dong='Dragon Capital là cổ đông lớn duy nhất có công bố mới (03/2026).', nguon_co_dong=['bpl0426'],
    ghi_chu='Nhóm sáng lập (ông Nguyễn Đức Tài và cộng sự) nắm tỷ lệ nhỏ; cần báo cáo quản trị để có số.', nguon=['bpl0426'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 147827, 'tỷ đồng', '9T/2026', ('bpl1226',), ghi='+30,1%'), F('Lợi nhuận sau thuế', 9634, 'tỷ đồng', '9T/2026', ('bpl1226',), ghi='+93,1%; 104,7% kế hoạch năm'),
               F('Tổng tài sản', 107392, 'tỷ đồng', '30/09/2026', ('vb1026',), ghi='+28%'), F('Vay ngắn hạn', 27774, 'tỷ đồng', '30/09/2026', ('vb1026',), ghi='Giảm từ 29.931 tỷ')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=95213, so_quy=2, nguon=['bpl1226'], cach_tinh='= 9T (147.827) − Q3 (52.614)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=52614, nguon=['bpl1226'], ghi='+32%')]
tc['kqkd'] = [F('Doanh thu thuần', 52614, 'tỷ đồng', 'Q3/2026', ('bpl1226',), ghi='+32%'), F('Lợi nhuận sau thuế', 3521, 'tỷ đồng', 'Q3/2026', ('bpl1226',), ghi='+97,4%; kỷ lục'),
              F('Biên lợi nhuận gộp', 21.6, '%', '9T/2026', ('bpl1226',), ghi='Từ 19,6%'), F('Doanh thu', 167235, 'tỷ đồng', '10T/2026', ('bpl1226',), ghi='90,4% kế hoạch')]
tc['can_doi'] = [F('Tiền và tương đương tiền', 6456, 'tỷ đồng', '30/09/2026', ('vb1026',)), F('Hàng tồn kho', 35054, 'tỷ đồng', '30/09/2026', ('vb1026',)), F('Vốn chủ sở hữu', 52395, 'tỷ đồng', '30/09/2026', ('vb1026',), ghi='+58%')]
h.d['hoat_dong'] = [F('Doanh thu Điện Máy Xanh, Thế Giới Di Động', 112100, 'tỷ đồng', '10T/2026', ('bpl1226',), 'trung_binh', '"Khoảng"; +28%'),
                    F('Doanh thu Bách Hóa Xanh', 52000, 'tỷ đồng', '10T/2026', ('bpl1226',), 'trung_binh', '"Khoảng"; +35%; 4.318 cửa hàng'),
                    F('Doanh thu EraBlue', 5289, 'tỷ đồng', '10T/2026', ('bpl1226',), ghi='+85%')]
h.d['no_vay'] = dict(chu_thich='Nợ vay chủ yếu ngắn hạn tài trợ hàng tồn kho.', co_cau=dict(ky='30/09/2026', chu_thich='BCTC hợp nhất Q3/2026 theo Vietbao.', nguon=['vb1026'], dong=[['Vay ngắn hạn', '27.774 tỷ', ['vb1026']], ['Hàng tồn kho', '35.054 tỷ', ['vb1026']]]), trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Hàng tồn kho tăng', noi_dung='Tồn kho tăng từ 27.267 lên 35.054 tỷ trong 9 tháng; dự phòng giảm giá 776 tỷ.', nguon=['vb1026'])]
for a in (('2026-03-26', 'Dragon Capital trở lại ghế cổ đông lớn (trên 5%)', 'von', ('bpl0426',)), ('2026-10', 'KQKD 9 tháng: LNST 9.634 tỷ, vượt kế hoạch năm', 'ket_qua', ('bpl1226',))):
    h.ev(*a)
h.d['chua_co'] = ['Sở hữu của nhóm sáng lập (ông Nguyễn Đức Tài, ông Trần Lê Quân...).', 'Tỷ lệ tại Bách Hóa Xanh và kế hoạch IPO.', 'Danh sách đầy đủ HĐQT và Tổng Giám đốc 2026 (mới có Chủ tịch và một thành viên).']
h.save()
