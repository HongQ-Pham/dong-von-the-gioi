# GAS, GVR, DGC, VJC, SSI, TCX
from dnlib import Ho
# ---------- GAS
h = Ho('GAS', 'Tổng Công ty Khí Việt Nam – CTCP', 'pv-gas.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126', 'Báo Pháp luật — PV GAS lãi ròng quý 3 tăng 80%, nắm hơn 50.800 tỷ tiền mặt', '04/11/2026', 'https://doanhnhan.baophapluat.vn/pvgas-gas-lai-rong-quy-3-tang-vot-80-nam-giu-khoi-tien-mat-khong-lo-hon-50-800-ty-dong.html')
h.src('sb0526', 'Stockbiz (Nhịp sống thị trường) — PV GAS không đáp ứng điều kiện công ty đại chúng', '25/05/2026', 'https://stockbiz.vn/tin-tuc/gas-pv-gas-khong-dap-ung-dieu-kien-cong-ty-dai-chung-chu-tich-hdqt-noi-gi/40135200', 'Tổng hợp thị trường')
h.src('nqs_kh', 'Người Quan sát — PV GAS báo lãi 9 tháng gấp đôi kế hoạch cả năm', '11/2026', 'https://nguoiquansat.vn/pv-gas-bao-lai-9-thang-gap-doi-ke-hoach-ca-nam-321947.html')
h.d['gioi_thieu'] = 'Doanh nghiệp khí lớn nhất Việt Nam, vận hành hệ thống đường ống và kinh doanh LNG, LPG. Petrovietnam nắm 95,76%, nên tỷ lệ tự do chuyển nhượng chỉ 4,24% (không đạt điều kiện công ty đại chúng). Nắm hơn 50.800 tỷ tiền và tiền gửi.'
h.ent('gas', 'Tổng Công ty Khí Việt Nam – CTCP', 'cong_ty', ma='GAS', san='HOSE', nganh='Khí', ngan='PV GAS', trungtam=True)
h.ent('pvn', 'Tập đoàn Công nghiệp – Năng lượng Quốc gia Việt Nam (Petrovietnam)', 'nha_nuoc', ngan='Petrovietnam')
h.ent('ntb', 'Nguyễn Thanh Bình', 'ca_nhan', vai='Chủ tịch HĐQT')
S = ('sb0526',)
h.rel('pvn', 'gas', 'so_huu', 95.76, '05/2026', S)
h.rel('ntb', 'gas', 'lanh_dao', ngay='05/2026', src=S, chuc='Chủ tịch HĐQT')
h.d['kiem_soat'] = dict(nhom=['pvn'], ten_nhom='Petrovietnam (Nhà nước)', chu_thich_co_dong='05/2026.', nguon_co_dong=['sb0526'],
    ghi_chu='17.494 cổ đông khác chỉ nắm 4,24%, dưới ngưỡng 10% của Luật Chứng khoán sửa đổi; PV GAS công bố không còn đáp ứng điều kiện công ty đại chúng từ cuối 2025.', nguon=['sb0526'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 121000, 'tỷ đồng', '9T/2026', ('bpl1126',), 'trung_binh', '"Gần 121.000 tỷ"; +32%'),
               F('Lợi nhuận sau thuế', 13400, 'tỷ đồng', '9T/2026', ('bpl1126',), 'trung_binh', '"Gần 13.400 tỷ"; +33%'),
               F('Tổng tài sản', 105000, 'tỷ đồng', '30/09/2026', ('bpl1126',), 'trung_binh', '"Hơn 105.000 tỷ"; +12%'),
               F('Tiền và tiền gửi', 50800, 'tỷ đồng', '30/09/2026', ('bpl1126',), 'trung_binh', '"Hơn 50.800 tỷ"; ≈48% tổng tài sản')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=81300, so_quy=2, nguon=['bpl1126'], cach_tinh='= 9T (≈121.000) − Q3 (≈39.700)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=39700, nguon=['bpl1126'], tin_cay='trung_binh', ghi='+11%')]
tc['kqkd'] = [F('Doanh thu thuần', 39700, 'tỷ đồng', 'Q3/2026', ('bpl1126',), 'trung_binh', '"Hơn"; +11%'), F('Lợi nhuận gộp', 6200, 'tỷ đồng', 'Q3/2026', ('bpl1126',), 'trung_binh', '+52%'),
              F('Lợi nhuận sau thuế', 4580, 'tỷ đồng', 'Q3/2026', ('bpl1126',), 'trung_binh', '"Gần"; +80%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Nguồn khí nội địa suy giảm', noi_dung='Nguồn khí trong nước giảm; doanh nghiệp chuyển sang LNG nhập khẩu, biên lợi nhuận phụ thuộc giá dầu và giá LNG.', nguon=['nqs_kh']),
                 dict(muc='Thanh khoản cổ phiếu', noi_dung='Tỷ lệ tự do chuyển nhượng 4,24%, không đạt chuẩn công ty đại chúng.', nguon=['sb0526'])]
h.ev('2026-11-04', 'KQKD 9 tháng: LNST gần 13.400 tỷ; Q3 +80%', 'ket_qua', ('bpl1126',))
h.d['chua_co'] = ['Kế hoạch 2026 bằng số tuyệt đối.', 'Tổng Giám đốc.', 'Công ty con (PV GAS D, PV GAS South, PV GAS LPG...) và tỷ lệ.', 'Nợ vay.']
h.save()

# ---------- GVR
h = Ho('GVR', 'Tập đoàn Công nghiệp Cao su Việt Nam – CTCP', 'cao-su-viet-nam.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Cao su Việt Nam ước lãi hơn 6.800 tỷ, lợi nhuận cả năm dự báo vượt 52% kế hoạch', '06/10/2026', 'https://doanhnhan.baophapluat.vn/cao-su-viet-nam-gvr-uoc-lai-hon-6-800-ty-dong-loi-nhuan-ca-nam-du-bao-vuot-52-ke-hoach.html')
h.src('bpl0626', 'Báo Pháp luật — GVR không bị hủy tư cách công ty đại chúng dù chưa đạt chuẩn', '08/06/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-cong-nghiep-cao-su-viet-nam-gvr-khong-bi-huy-tu-cach-cong-ty-dai-chung-du-chua-dat-chuan.html')
h.src('acbs_agm', 'ACBS — GVR: ĐHĐCĐ 2026', '06/2026', 'https://acbs.com.vn/acbsmedia/2026/06/GVR_2026-AGM-VN.pdf', 'Công ty chứng khoán')
h.d['gioi_thieu'] = 'Tập đoàn cao su nhà nước, quỹ đất lớn nhất Việt Nam; ngoài mủ cao su còn chế biến gỗ và khu công nghiệp. Bộ Tài chính nắm 96,77%. Lợi nhuận 2026 ước vượt xa kế hoạch nhờ giá và sản lượng mủ.'
h.ent('gvr', 'Tập đoàn Công nghiệp Cao su Việt Nam – CTCP', 'holding', ma='GVR', san='HOSE', nganh='Cao su, khu công nghiệp', ngan='Cao su Việt Nam', trungtam=True)
h.ent('btc', 'Bộ Tài chính', 'nha_nuoc', ngan='Bộ Tài chính')
h.rel('btc', 'gvr', 'so_huu', 96.77, '06/2026', ('bpl0626',))
h.src('tbtc0626', 'Thời báo Tài chính — Tập đoàn Công nghiệp Cao su Việt Nam báo lãi 5 tháng tăng hơn 30%', '18/06/2026', 'https://thoibaotaichinhvietnam.vn/tap-doan-cong-nghiep-cao-su-viet-nam-bao-lai-5-thang-tang-hon-30-nho-3-dong-luc-tang-truong-chinh-199297.html')
h.ent('dkp', 'Đỗ Khắc Phước', 'ca_nhan', vai='Thành viên HĐQT, Phó Tổng giám đốc thường trực')
h.ent('ttp', 'Trần Thanh Phụng', 'ca_nhan', vai='Phó Tổng giám đốc')
h.rel('dkp', 'gvr', 'lanh_dao', ngay='18/06/2026', src=('tbtc0626',), chuc='Thành viên HĐQT, Phó Tổng giám đốc thường trực')
h.rel('ttp', 'gvr', 'lanh_dao', ngay='18/06/2026', src=('tbtc0626',), chuc='Phó Tổng giám đốc')
h.d['kiem_soat'] = dict(nhom=['btc'], ten_nhom='Bộ Tài chính (Nhà nước)', chu_thich_co_dong='06/2026.', nguon_co_dong=['bpl0626'],
    ghi_chu='21.458 cổ đông khác nắm 3,23%. GVR chưa đạt ngưỡng 10% cổ phiếu tự do nhưng vẫn giữ tư cách đại chúng theo quy định chuyển tiếp (Nghị định 57/2026).', nguon=['bpl0626'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hợp nhất', 29428, 'tỷ đồng', '9T/2026', ('bpl1026',), 'trung_binh', 'Số ước; +28,9%'),
               F('Lợi nhuận trước thuế', 6818, 'tỷ đồng', '9T/2026', ('bpl1026',), 'trung_binh', 'Số ước; +9,6%; 98,8% kế hoạch'),
               F('Lợi nhuận sau thuế', 5311, 'tỷ đồng', '9T/2026', ('bpl1026',), 'trung_binh', 'Số ước; +1,8%'),
               F('Lợi nhuận trước thuế ước cả năm', 10488, 'tỷ đồng', 'Năm 2026', ('bpl1026',), 'trung_binh', 'Ước của công ty; 152% kế hoạch')]
tc['quy'] = []
tc['kqkd'] = list(tc['chinh'])
h.d['hoat_dong'] = [F('Mủ cao su tiêu thụ', 407688, 'tấn', '9T/2026', ('bpl1026',), 'trung_binh', 'Giá bình quân ≈53,7 triệu đồng/tấn'),
                    F('Doanh thu chế biến gỗ (7 công ty con)', 4907, 'tỷ đồng', '9T/2026', ('bpl1026',), 'trung_binh'),
                    F('Đất khu công nghiệp cho thuê mới', 18.3, 'ha', '9T/2026', ('bpl1026',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Số liệu ước', noi_dung='Kết quả 9 tháng là số ước của ban điều hành, chưa phải BCTC.', nguon=['bpl1026']),
                 dict(muc='Thanh khoản cổ phiếu', noi_dung='Cổ phiếu tự do chỉ 3,23%.', nguon=['bpl0626'])]
for a in (('2026-06-08', 'Công bố vẫn giữ tư cách công ty đại chúng theo quy định chuyển tiếp', 'quan_tri', ('bpl0626',)), ('2026-10-06', 'Ước KQKD 9 tháng: LNTT 6.818 tỷ', 'ket_qua', ('bpl1026',))):
    h.ev(*a)
h.d['chua_co'] = ['BCTC hợp nhất Q3/2026 (số hiện tại là ước).', 'Danh sách hơn 80 công ty con và tỷ lệ.', 'Chủ tịch HĐQT và Tổng Giám đốc 2026 (mới có hai lãnh đạo phát biểu tại ĐHĐCĐ 06/2026).', 'Tổng tài sản, nợ vay.']
h.save()

# ---------- DGC
h = Ho('DGC', 'CTCP Tập đoàn Hóa chất Đức Giang', 'duc-giang.json', phien_ban='2026-12-22'); F = Ho.F
h.src('inv1126', 'The Investor — Hóa chất Đức Giang giữ đà xuất khẩu, lợi nhuận bắt đầu hồi phục', '01/11/2026', 'https://theinvestor.vn/duc-giang-chemicals-maintains-export-momentum-as-profits-begin-to-recover-d20343.html')
h.src('dnhn0526', 'Doanh nghiệp và Hội nhập — Ông Đào Hữu Kha giữ chức Chủ tịch DGC', '11/05/2026', 'https://doanhnghiephoinhap.vn/ong-dao-huu-kha-giu-chuc-chu-tich-dgc-hoa-chat-duc-giang-ky-vong-phuc-hoi-sau-bien-co-135079.html')
h.src('ndt_em', 'Nhà Đầu tư — Em trai ông Đào Hữu Huyền được đề cử vào HĐQT DGC, cổ phiếu vào diện kiểm soát', '2026', 'https://nhadautu.vn/em-trai-ong-dao-huu-huyen-duoc-de-cu-vao-hdqt-dgc-co-phieu-vao-dien-kiem-soat-d104833.html')
h.src('bpl_dhcd', 'Báo Pháp luật — ĐHĐCĐ DGC: gấp rút tìm kiếm phương án gỡ kiểm soát cổ phiếu', '2026', 'https://doanhnhan.baophapluat.vn/dhdcd-hoa-chat-duc-giang-dgc-khang-dinh-khong-mo-rong-sang-bat-dong-san-gap-rut-tim-kiem-toan-go-an-kiem-soat-co-phieu.html')
h.d['gioi_thieu'] = 'Nhà sản xuất phốt pho vàng và hóa chất xuất khẩu lớn nhất Việt Nam. Năm 2026 cựu Chủ tịch Đào Hữu Huyền và con trai bị khởi tố; em trai ông là Đào Hữu Kha lên làm Chủ tịch từ 08/05/2026. Mỏ 25 tạm dừng phục vụ điều tra, lợi nhuận giảm gần một nửa.'
h.ent('dgc', 'CTCP Tập đoàn Hóa chất Đức Giang', 'cong_ty', ma='DGC', san='HOSE', nganh='Hóa chất', ngan='Hóa chất Đức Giang', trungtam=True)
h.ent('dhk', 'Đào Hữu Kha', 'ca_nhan', vai='Chủ tịch HĐQT (từ 08/05/2026)')
h.ent('ntnl', 'Ngô Thị Ngọc Lan', 'ca_nhan', vai='Vợ ông Đào Hữu Kha; cổ đông', an_vai=True)
h.ent('dhh', 'Đào Hữu Huyền', 'ca_nhan', vai='Cựu Chủ tịch HĐQT; bị khởi tố 2026')
D = ('dnhn0526',)
h.rel('dhk', 'dgc', 'so_huu', 5.97, '05/2026', D, ghi='22,7 triệu cổ phiếu.')
h.rel('ntnl', 'dgc', 'so_huu', 6.64, '05/2026', D)
h.rel('ntnl', 'dhk', 'gia_dinh', src=D, chuc='Vợ')
h.rel('dhk', 'dhh', 'gia_dinh', src=D, chuc='Em trai')
h.rel('dhk', 'dgc', 'lanh_dao', ngay='08/05/2026', src=D, chuc='Chủ tịch HĐQT')
h.rel('dhh', 'dgc', 'lanh_dao', ngay='đến 2026', src=D, chuc='Cựu Chủ tịch HĐQT', tin='trung_binh')
h.d['kiem_soat'] = dict(nhom=['dhk', 'ntnl', 'dhh'], ten_nhom='Gia đình họ Đào', chu_thich_co_dong='Tỷ lệ của ông Kha và vợ theo bài 05/2026.', nguon_co_dong=['dnhn0526'],
    ghi_chu='Ông Kha và vợ nắm khoảng 12,6%. Tỷ lệ của ông Huyền và con trai chưa có trong nguồn đã đọc. Cổ phiếu DGC vào diện kiểm soát năm 2026.', nguon=['dnhn0526', 'ndt_em'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu', 7009, 'tỷ đồng', '9T/2026', ('inv1126',), 'trung_binh', '"Khoảng"; −17,7%'), F('Lợi nhuận ròng', 1369, 'tỷ đồng', '9T/2026', ('inv1126',), ghi='−45,9%; 85,6% kế hoạch'),
               F('Doanh thu', 2469, 'tỷ đồng', 'Q3/2026', ('inv1126',), 'trung_binh', '"Khoảng"; −12,3%'), F('Lợi nhuận ròng', 507, 'tỷ đồng', 'Q3/2026', ('inv1126',), 'trung_binh', '"Gần"; −37%; +15% so với Q2')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=4540, so_quy=2, nguon=['inv1126'], cach_tinh='= 9T (≈7.009) − Q3 (≈2.469)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=2469, nguon=['inv1126'], tin_cay='trung_binh')]
tc['kqkd'] = list(tc['chinh'])
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Điều tra và nguồn quặng', noi_dung='Mỏ 25 tạm dừng phục vụ điều tra; phải dùng quặng apatit mua ngoài và nhập khẩu, chi phí phốt pho vàng tăng.', nguon=['inv1126']),
                 dict(muc='Quản trị', noi_dung='Cựu Chủ tịch và con trai bị khởi tố; cổ phiếu vào diện kiểm soát.', nguon=['dnhn0526', 'ndt_em', 'bpl_dhcd']),
                 dict(muc='Doanh thu trong nước sụt', noi_dung='Doanh thu nội địa quý III giảm gần 51%.', nguon=['inv1126'])]
for a in (('2026-03', 'Biến động lãnh đạo cấp cao; cựu Chủ tịch Đào Hữu Huyền bị khởi tố', 'quan_tri', ('dnhn0526', 'inv1126')),
          ('2026-05-08', 'Ông Đào Hữu Kha làm Chủ tịch HĐQT', 'quan_tri', D),
          ('2026-11-01', 'KQKD 9 tháng: lợi nhuận 1.369 tỷ, −45,9%', 'ket_qua', ('inv1126',))):
    h.ev(*a)
h.d['chua_co'] = ['Tỷ lệ sở hữu của ông Đào Hữu Huyền và con trai sau khi bị khởi tố.', 'Tiền và tiền gửi (DGC thường giữ lượng tiền lớn).', 'Công ty con.']
h.save()

# ---------- VJC
h = Ho('VJC', 'CTCP Hàng không VietJet', 'vietjet.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnn1126', 'Việt Nam News — Vietjet doanh thu 9 tháng 2,88 tỷ USD, lợi nhuận tăng', '04/11/2026', 'https://vietnamnews.vn/economy/1803521/vietjet-posts-nine-month-revenue-of-2-88-billion-profit-rises.html')
h.src('fpts0626', 'FPTS — Báo cáo định giá cập nhật VJC', '23/06/2026', 'https://static1.vietstock.vn/edocs/20941/20260623VJCValuation_Updated_ReportKhoaDDFinal_c02a9399.pdf', 'Công ty chứng khoán')
h.d['gioi_thieu'] = 'Hãng hàng không giá rẻ lớn nhất Việt Nam, của bà Nguyễn Thị Phương Thảo (Sovico, HDBank). Đội bay 104 tàu cuối 2025. Đòn bẩy rất cao (nợ ròng/vốn chủ 2,4 lần), nhạy với giá nhiên liệu.'
h.ent('vjc', 'CTCP Hàng không VietJet', 'cong_ty', ma='VJC', san='HOSE', nganh='Hàng không', ngan='Vietjet', trungtam=True)
h.ent('ntpt', 'Nguyễn Thị Phương Thảo', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('hdsunny', 'Công ty TNHH Đầu tư Hướng Dương Sunny', 'holding', ngan='Hướng Dương Sunny', mo_ta='Bà Nguyễn Thị Phương Thảo là Chủ tịch Hội đồng thành viên.')
h.ent('sovico', 'CTCP Tập đoàn Sovico', 'holding', ngan='Sovico')
P = ('fpts0626',)
h.rel('ntpt', 'vjc', 'so_huu', 8.0, 'cuối 2025', P)
h.rel('hdsunny', 'vjc', 'so_huu', 26.2, 'cuối 2025', P)
h.rel('sovico', 'vjc', 'so_huu', 7.6, 'cuối 2025', P)
h.rel('ntpt', 'hdsunny', 'lanh_dao', src=P, chuc='Chủ tịch Hội đồng thành viên')
h.rel('ntpt', 'sovico', 'lanh_dao', src=P, chuc='Chủ tịch HĐQT', tin='trung_binh')
h.rel('ntpt', 'vjc', 'lanh_dao', src=P, chuc='Chủ tịch HĐQT')
h.d['kiem_soat'] = dict(nhom=['ntpt', 'hdsunny', 'sovico'], ten_nhom='Bà Nguyễn Thị Phương Thảo và các công ty liên quan', chu_thich_co_dong='FPTS dựa trên số cuối 2025.', nguon_co_dong=['fpts0626'],
    ghi_chu='Trực tiếp 8,0% và gián tiếp khoảng 33,8% (Hướng Dương Sunny 26,2%, Sovico 7,6%), cộng khoảng 41,8%. HDBank thoái 1,01% cuối 2025.', nguon=['fpts0626'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu', 74390, 'tỷ đồng', '9T/2026', ('vnn1126',), ghi='≈2,88 tỷ USD'), F('Lợi nhuận sau thuế', 1720, 'tỷ đồng', '9T/2026', ('vnn1126',)),
               F('Tổng tài sản', 152800, 'tỷ đồng', '30/09/2026', ('vnn1126',)), F('Nợ ròng / vốn chủ sở hữu', 2.4, 'lần', '30/09/2026', ('vnn1126',))]
tc['quy'] = [dict(ky='6T/2026', gia_tri=51540, so_quy=2, nguon=['vnn1126'], cach_tinh='= 9T (74.390) − Q3 (22.850)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=22850, nguon=['vnn1126'], ghi='+35%')]
tc['kqkd'] = [F('Doanh thu', 22850, 'tỷ đồng', 'Q3/2026', ('vnn1126',), ghi='+35%'), F('Lợi nhuận sau thuế', 348, 'tỷ đồng', 'Q3/2026', ('vnn1126',)),
              F('Doanh thu', 74390, 'tỷ đồng', '9T/2026', ('vnn1126',)), F('Lợi nhuận sau thuế', 1720, 'tỷ đồng', '9T/2026', ('vnn1126',))]
tc['tinh_ra'] = [dict(chi_tieu='Biên LNST 9 tháng', cong_thuc='1.720 / 74.390', ket_qua=2.3, don_vi='%', ky='9T/2026')]
h.d['hoat_dong'] = [F('Chuyến bay', 39000, 'chuyến', 'Q3/2026', ('vnn1126',)), F('Hành khách', 7.3, 'triệu lượt', 'Q3/2026', ('vnn1126',)), F('Đội tàu bay', 104, 'tàu', 'cuối 2025', ('fpts0626',))]
h.d['no_vay'] = dict(chu_thich='Đòn bẩy cao do thuê và mua tàu bay.', co_cau=dict(ky='30/09/2026', chu_thich='Theo công bố KQKD.', nguon=['vnn1126'], dong=[['Nợ ròng / vốn chủ sở hữu', '2,4 lần', ['vnn1126']], ['Hệ số thanh toán', '1,38 lần', ['vnn1126']]]), trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Giá nhiên liệu', noi_dung='Nhiên liệu chiếm khoảng 38% chi phí; giá Jet A1 tăng 61–126% so với cùng kỳ do chiến sự Mỹ – Iran.', nguon=['fpts0626']),
                 dict(muc='Đòn bẩy', noi_dung='FPTS dự phóng nợ/vốn chủ khoảng 5,6 lần năm 2026.', nguon=['fpts0626']),
                 dict(muc='Cạnh tranh', noi_dung='Hãng mới Sun PhuQuoc Airways.', nguon=['fpts0626'])]
h.ev('2026-11-04', 'KQKD 9 tháng: doanh thu 74.390 tỷ, LNST 1.720 tỷ', 'ket_qua', ('vnn1126',))
h.d['chua_co'] = ['Lợi nhuận trước thuế; kế hoạch 2026.', 'Tên các cổ đông CTCP Aviation (4,2%), Dynamic & Development (5,9%) trong biểu đồ FPTS chưa rõ.', 'Danh sách trái phiếu.']
h.save()

# ---------- SSI
h = Ho('SSI', 'CTCP Chứng khoán SSI', 'ssi.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnf1026', 'VietnamFinance — SSI đã hoàn thành 77% kế hoạch kinh doanh cả năm', '21/10/2026', 'https://vietnamfinance.vn/ssi-da-hoan-thanh-77-ke-hoach-kinh-doanh-ca-nam-d152365.html')
h.src('vnb0325', 'VnBusiness — Gia đình Chủ tịch Nguyễn Duy Hưng tiếp tục củng cố quyền kiểm soát tại SSI', '31/03/2025', 'https://vnbusiness.vn/gia-dinh-chu-tich-nguyen-duy-hung-tiep-tuc-cung-co-quyen-kiem-soat-tai-ssi.html')
h.src('ssi_ir', 'SSI — Cơ cấu cổ đông (trang nhà đầu tư)', '', 'https://www.ssi.com.vn/en/investor-relation/shareholder-structure', 'Doanh nghiệp tự công bố')
h.d['gioi_thieu'] = 'Công ty chứng khoán lớn nhất Việt Nam theo vốn và thị phần môi giới (11,09% HOSE quý III/2026). Gia đình ông Nguyễn Duy Hưng và NDH Invest nắm khoảng 10%; Daiwa (Nhật Bản) là cổ đông lớn bên ngoài.'
h.ent('ssi', 'CTCP Chứng khoán SSI', 'cong_ty', ma='SSI', san='HOSE', nganh='Chứng khoán', ngan='SSI', trungtam=True, mo_ta='Vốn điều lệ hơn 30.032 tỷ đồng (09/2026).')
h.ent('ndh', 'Nguyễn Duy Hưng', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('ndhinv', 'Công ty TNHH Đầu tư NDH', 'holding', ngan='NDH Invest', mo_ta='Do ông Nguyễn Duy Hưng làm Chủ tịch.')
h.ent('ndk', 'Nguyễn Duy Khánh', 'ca_nhan', vai='Con trai ông Hưng; thành viên HĐQT', an_vai=True)
h.ent('nhn', 'Nguyễn Hồng Nam', 'ca_nhan', vai='Em ông Hưng; Tổng Giám đốc')
h.ent('daiwa', 'Daiwa Securities Group Inc.', 'holding', ngan='Daiwa', nuoc_ngoai=True)
V = ('vnb0325',)
h.rel('ndhinv', 'ssi', 'so_huu', 8.364, '03/2025', V)
h.rel('ndh', 'ssi', 'so_huu', 0.773, 'cuối 2024', V)
h.rel('ndk', 'ssi', 'so_huu', 0.232, '03/2025', V)
h.rel('nhn', 'ssi', 'so_huu', 0.135, '03/2025', V)
h.rel('ndh', 'ndhinv', 'lanh_dao', src=V, chuc='Chủ tịch')
h.rel('ndk', 'ndh', 'gia_dinh', src=V, chuc='Con trai')
h.rel('nhn', 'ndh', 'gia_dinh', src=V, chuc='Em trai')
h.rel('ndh', 'ssi', 'lanh_dao', src=V, chuc='Chủ tịch HĐQT')
h.rel('nhn', 'ssi', 'lanh_dao', src=V, chuc='Tổng Giám đốc')
h.rel('daiwa', 'ssi', 'so_huu', None, '03/2025', V, 'trung_binh', 'Cổ đông lớn nhất ngoài nhóm nội bộ; tỷ lệ chưa có trong nguồn đã đọc.')
h.d['kiem_soat'] = dict(nhom=['ndh', 'ndhinv', 'ndk', 'nhn'], ten_nhom='Ông Nguyễn Duy Hưng, NDH Invest và người liên quan', chu_thich_co_dong='Theo VnBusiness 03/2025.', nguon_co_dong=['vnb0325'],
    ghi_chu='Nhóm NDH và người liên quan nắm khoảng 10,03% (gồm cả ông Nguyễn Mạnh Hùng 0,531%). Tỷ lệ không lớn nhưng nắm vị trí Chủ tịch và Tổng Giám đốc.', nguon=['vnb0325'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hợp nhất', 9871, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='+5%'), F('Lợi nhuận trước thuế hợp nhất', 4510, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='+11%; ≈77% kế hoạch'),
               F('Tổng tài sản (công ty mẹ)', 92441, 'tỷ đồng', '30/09/2026', ('vnf1026',)), F('Dư nợ ký quỹ và ứng trước', 38294, 'tỷ đồng', '30/09/2026', ('vnf1026',))]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q3/2026', gia_tri=1295, nguon=['vnf1026'], ghi='Công ty mẹ')]
tc['kqkd'] = [F('Lợi nhuận trước thuế (công ty mẹ)', 1295, 'tỷ đồng', 'Q3/2026', ('vnf1026',)), F('Doanh thu tự doanh', 1414, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='≈46% doanh thu hoạt động'),
              F('Lãi cho vay ký quỹ và ứng trước', 1115, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='+11%'), F('Thị phần môi giới HOSE', 11.09, '%', 'Q3/2026', ('vnf1026',))]
tc['can_doi'] = [F('Vốn chủ sở hữu (công ty mẹ)', 38057, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='+22,5%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Phụ thuộc tự doanh', noi_dung='Doanh thu tự doanh chiếm gần một nửa doanh thu hoạt động quý III, biến động theo thị trường.', nguon=['vnf1026'])]
h.ev('2026-10-21', 'KQKD 9 tháng: LNTT hợp nhất 4.510 tỷ, 77% kế hoạch', 'ket_qua', ('vnf1026',))
h.d['chua_co'] = ['Tỷ lệ sở hữu của Daiwa.', 'Danh sách cổ đông 2026.', 'Công ty con (SSIAM, SSI Digital...).']
h.save()

# ---------- TCX
h = Ho('TCX', 'CTCP Chứng khoán Kỹ Thương', 'tcbs.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126', 'Báo Pháp luật — TCBS kiện toàn bộ máy lãnh đạo, lợi nhuận 9 tháng vượt 5.700 tỷ', '16/11/2026', 'https://doanhnhan.baophapluat.vn/tcbs-tcx-kien-toan-bo-may-lanh-dao-loi-nhuan-9-thang-vuot-5-700-ty-dong.html')
h.src('ndt1025', 'Nhà Đầu tư — Hơn 2,3 tỷ cổ phiếu TCX chính thức được niêm yết trên HoSE', '10/10/2025', 'https://nhadautu.vn/hon-23-ty-co-phieu-tcx-chinh-thuc-duoc-niem-yet-tren-hose-d99825.html')
h.src('cafef_ceo', 'CafeF — TCBS bổ nhiệm Tổng Giám đốc', '19/09/2026', 'https://cafef.vn/tcbs-bo-nhiem-tong-giam-doc-188260919110855839.chn')
h.d['gioi_thieu'] = 'Công ty chứng khoán của Techcombank, IPO và niêm yết HOSE năm 2025. Techcombank giữ 79,82% sau IPO. Mạnh về môi giới trực tuyến, phân phối trái phiếu và cho vay ký quỹ.'
h.ent('tcx', 'CTCP Chứng khoán Kỹ Thương', 'cong_ty', ma='TCX', san='HOSE', nganh='Chứng khoán', ngan='TCBS', trungtam=True, mo_ta='Hơn 2,3 tỷ cổ phiếu, vốn điều lệ hơn 23.133 tỷ đồng (10/2025).')
h.ent('tcb', 'Ngân hàng TMCP Kỹ Thương Việt Nam', 'ngan_hang', ma='TCB', ngan='Techcombank')
h.ent('ptHY', 'Phan Thị Hải Yến', 'ca_nhan', vai='Ứng viên HĐQT (11/2026); Phó TGĐ Techcombank')
h.ent('crypto', 'Sàn giao dịch tài sản mã hóa Techcom', 'cong_ty', ngan='Sàn tài sản mã hóa Techcom')
h.rel('tcb', 'tcx', 'so_huu', 79.82, '10/2025', ('ndt1025',), ghi='Sau IPO; khối ngoại 6,38% qua 89 cổ đông.')
h.rel('ptHY', 'tcx', 'lanh_dao', ngay='26/11/2026', src=('bpl1126',), chuc='Đề cử thay ông Alexandre Macaire trong HĐQT', tin='trung_binh')
h.rel('tcx', 'crypto', 'gop_von', 11, 'dự kiến', ('bpl1126',), 'trung_binh', 'HĐQT xin ý kiến mua cổ phần trong đợt tăng vốn lên 10.000 tỷ; sở hữu dự kiến 11%.')
h.d['kiem_soat'] = dict(nhom=['tcb'], ten_nhom='Techcombank', chu_thich_co_dong='Sau IPO, 10/2025.', nguon_co_dong=['ndt1025'], ghi_chu='Gần 27.000 cổ đông; khối ngoại 6,38%.', nguon=['ndt1025'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 5708, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+13%; 76% kế hoạch'), F('Lợi nhuận trước thuế', 2152, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='Cao nhất lịch sử'),
               F('Tổng tài sản', 96974, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+20%'), F('Thu nhập ròng ngân hàng đầu tư', 740, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+45%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='6T/2026', gia_tri=3556, so_quy=2, nguon=['bpl1126'], cach_tinh='= 9T (5.708) − Q3 (2.152)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=2152, nguon=['bpl1126'])]
tc['kqkd'] = list(tc['chinh']) + [F('Thu nhập ròng huy động vốn và phân phối trái phiếu', 1155, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+1%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Mảng tài sản mã hóa', noi_dung='Dự kiến góp vốn vào sàn tài sản mã hóa Techcom, lĩnh vực pháp lý mới.', nguon=['bpl1126'])]
for a in (('2025-10-09', 'HOSE chấp thuận niêm yết hơn 2,3 tỷ cổ phiếu TCX', 'von', ('ndt1025',)), ('2026-09-19', 'Bổ nhiệm Tổng Giám đốc mới', 'quan_tri', ('cafef_ceo',)),
          ('2026-11-26', 'Hạn lấy ý kiến cổ đông: miễn nhiệm ông Alexandre Macaire, bầu bà Phan Thị Hải Yến vào HĐQT', 'quan_tri', ('bpl1126',))):
    h.ev(*a)
h.d['chua_co'] = ['Tên Tổng Giám đốc mới (09/2026) và Chủ tịch HĐQT.', 'Dư nợ ký quỹ, vốn chủ sở hữu.', 'Tỷ lệ Techcombank năm 2026.']
h.save()
