from dnlib import Ho
h = Ho('TCB', 'Ngân hàng TMCP Kỹ Thương Việt Nam', 'techcombank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('tcb_q3', 'Techcombank — Thông cáo kết quả kinh doanh quý 3/2026', '10/2026', 'https://techcombank.com/thong-tin/thong-bao/ket-qua-kinh-doanh-quy-3-nam-2026', 'Doanh nghiệp tự công bố')
h.src('dbnd1026', 'Đại biểu Nhân dân — Lợi nhuận 9 tháng tiến sát 29.000 tỷ, Techcombank tiếp tục bứt phá', '21/10/2026', 'https://daibieunhandan.vn/loi-nhuan-9-thang-tien-sat-29-000-ty-dong-techcombank-tiep-tuc-but-pha-10434999.html')
h.src('dnhn0826', 'Doanh nghiệp và Hội nhập — Cơ cấu cổ đông của Techcombank hiện ra sao', '28/08/2026', 'https://doanhnghiephoinhap.vn/co-cau-co-dong-cua-techcombank-hien-ra-sao-147429.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ Techcombank 2026', '25/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-techcombank-tcb-2026-von-dieu-le-lap-dinh-he-thong-quy-1-lai-8-900-ty-cung-muc-chia-co-tuc-khung-len-toi-67.html')
h.src('tcb_q2', 'Techcombank — Thông cáo kết quả kinh doanh quý 2/2026', '07/2026', 'https://techcombank.com/content/dam/techcombank/public-site/documents/2q26-press-release-vie.pdf', 'Doanh nghiệp tự công bố')
h.src('tcb_ar25', 'Techcombank — Báo cáo thường niên 2025', '2026', 'https://techcombank.com/content/dam/techcombank/public-site/documents/techcombank-bao-cao-thuong-nien-2025-vie-update.pdf', 'Doanh nghiệp tự công bố')

h.d['gioi_thieu'] = 'Ngân hàng tư nhân lớn nhất về lợi nhuận, mạnh về tiền gửi không kỳ hạn (CASA) và hệ sinh thái chứng khoán TCBS. Gia đình Chủ tịch Hồ Hùng Anh nắm gần 20%; nhóm Masan khoảng 15%. Năm 2026 tăng vốn mạnh qua cổ tức cổ phiếu 60%.'
h.ent('tcb', 'Ngân hàng TMCP Kỹ Thương Việt Nam', 'ngan_hang', ma='TCB', san='HOSE', ngan='Techcombank', trungtam=True, mo_ta='ĐHĐCĐ 25/04/2026 duyệt tăng vốn điều lệ lên 113.738 tỷ đồng.')
h.ent('hha', 'Hồ Hùng Anh', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('nttt', 'Nguyễn Thị Thanh Thủy', 'ca_nhan', vai='Vợ ông Hồ Hùng Anh; cổ đông', an_vai=True)
h.ent('ham', 'Hồ Anh Minh', 'ca_nhan', vai='Con ông Hồ Hùng Anh; cổ đông', an_vai=True)
h.ent('hta', 'Hồ Thủy Anh', 'ca_nhan', vai='Con ông Hồ Hùng Anh; cổ đông', an_vai=True)
h.ent('masan', 'Nhóm Masan (CTCP Tập đoàn Masan và bên liên quan)', 'holding', ngan='Nhóm Masan', mo_ta='Gồm công ty thuộc Masan và ông Nguyễn Đăng Quang (Phó Chủ tịch HĐQT Techcombank).')
h.ent('ndq', 'Nguyễn Đăng Quang', 'ca_nhan', vai='Phó Chủ tịch HĐQT; Chủ tịch Masan')
h.ent('ncs', 'Nguyễn Cảnh Sơn', 'ca_nhan', vai='Phó Chủ tịch HĐQT', an_vai=True)
h.ent('jl', 'Jens Lottner', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('tcbs', 'CTCP Chứng khoán Kỹ Thương (TCBS)', 'cong_ty', nganh='Chứng khoán', ngan='TCBS')
D = ('dnhn0826',)
h.rel('hha', 'tcb', 'so_huu', 1.1, '30/06/2026', D)
h.rel('nttt', 'tcb', 'so_huu', 4.9, '30/06/2026', D)
h.rel('ham', 'tcb', 'so_huu', 4.8, '30/06/2026', D)
h.rel('hta', 'tcb', 'so_huu', 4.8, '30/06/2026', D)
h.rel('masan', 'tcb', 'so_huu', 15.2, '07/2024', D, 'trung_binh', 'Công bố cuối 07/2024 (lần cuối công bố cổ đông trên 1% trước Luật Các TCTD sửa đổi). SSI ghi 14,8%.')
h.rel('ndq', 'masan', 'lanh_dao', src=D, chuc='Chủ tịch HĐQT Masan')
h.rel('ncs', 'tcb', 'so_huu', 0.5, '30/06/2026', D, ghi='Vợ ông Sơn (bà Nguyễn Phương Hoa) nắm 2,14%.')
h.rel('nttt', 'hha', 'gia_dinh', src=D, chuc='Vợ')
h.rel('ham', 'hha', 'gia_dinh', src=D, chuc='Con')
h.rel('hta', 'hha', 'gia_dinh', src=D, chuc='Con')
h.rel('hha', 'tcb', 'lanh_dao', ngay='25/04/2026', src=('bpl0426',), chuc='Chủ tịch HĐQT')
h.rel('jl', 'tcb', 'lanh_dao', ngay='25/04/2026', src=('bpl0426',), chuc='Tổng Giám đốc')
h.rel('ndq', 'tcb', 'lanh_dao', src=D, chuc='Phó Chủ tịch HĐQT')
h.rel('ncs', 'tcb', 'lanh_dao', src=D, chuc='Phó Chủ tịch HĐQT')
h.rel('tcb', 'tcbs', 'so_huu', None, '2026', ('dbnd1026',), 'trung_binh', 'Công ty con; tỷ lệ chưa có từ nguồn đã đọc. TCBS lãi trước thuế 5.700 tỷ trong 9 tháng 2026.')
h.d['kiem_soat'] = dict(nhom=['hha', 'nttt', 'ham', 'hta'], ten_nhom='Gia đình ông Hồ Hùng Anh', chu_thich_co_dong='Tỷ lệ tại 30/06/2026.', nguon_co_dong=['dnhn0826'],
    ghi_chu='Cả gia đình ông Hồ Hùng Anh (gồm thêm con Hồ Minh Anh khoảng 2% và em vợ khoảng 1,9%) nắm khoảng 19,75%. Cộng nhóm Masan (≈15%) thì hai nhóm sáng lập nắm khoảng 35%. Từ 07/2024 ngân hàng không còn phải công bố danh sách cổ đông trên 1%.', nguon=['dnhn0826'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 28900, 'tỷ đồng', '9T/2026', ('dbnd1026', 'tcb_q3'), ghi='+23,7%'),
               F('Tổng tài sản', 1300000, 'tỷ đồng', '30/09/2026', ('dbnd1026',), ghi='+16,7% so với cùng kỳ; khoảng 1,3 triệu tỷ'),
               F('Tiền gửi khách hàng', 692100, 'tỷ đồng', '30/09/2026', ('dbnd1026',), ghi='CASA 35,5%'),
               F('Tỷ lệ nợ xấu', 1.36, '%', '30/09/2026', ('dbnd1026',), ghi='Gồm ảnh hưởng CIC; không tính là 1,26%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=8900, nguon=['bpl0426'], ghi='+22,6%'),
             dict(ky='Q2/2026', gia_tri=9600, nguon=['dbnd1026', 'bpl0426'], cach_tinh='= 9T (28.900) − Q1 (8.900) − Q3 (10.400)', tin_cay='trung_binh'),
             dict(ky='Q3/2026', gia_tri=10400, nguon=['dbnd1026'], ghi='+25,8%; cao nhất lịch sử')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 10400, 'tỷ đồng', 'Q3/2026', ('dbnd1026',), ghi='+25,8%'),
              F('NIM', 3.5, '%', 'Q3/2026', ('dbnd1026',), ghi='Q2: 3,4%'),
              F('Tổng thu nhập hoạt động (TOI)', 45200, 'tỷ đồng', '9T/2026', ('dbnd1026',), ghi='+17,1%'),
              F('Lợi nhuận trước thuế', 28900, 'tỷ đồng', '9T/2026', ('dbnd1026',), ghi='+23,7%'),
              F('Hệ số an toàn vốn (CAR)', 15.0, '%', '30/09/2026', ('dbnd1026',))]
tc['can_doi'] = [F('Cho vay khách hàng doanh nghiệp', 542400, 'tỷ đồng', '30/09/2026', ('dbnd1026',), ghi='+20% từ đầu năm'),
                 F('Cho vay bán lẻ và SME', 419000, 'tỷ đồng', '30/09/2026', ('dbnd1026',), ghi='+12,7% từ đầu năm'),
                 F('CASA', 245900, 'tỷ đồng', '30/09/2026', ('dbnd1026',), ghi='35,5% tiền gửi')]
tc['tinh_ra'] = [dict(chi_tieu='Tổng cho vay khách hàng', cong_thuc='542.400 + 419.000', ket_qua=961400, don_vi='tỷ đồng', ky='30/09/2026')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Nợ xấu tăng', noi_dung='Tỷ lệ nợ xấu lên 1,36% cuối Q3/2026 từ 1,15% cuối Q2.', nguon=['dbnd1026']),
                 dict(muc='Tập trung cho vay doanh nghiệp lớn', noi_dung='Cho vay doanh nghiệp tăng 20% từ đầu năm, nhanh hơn bán lẻ; báo chí nêu giải ngân mạnh cho dự án hạ tầng và bên liên quan hệ sinh thái.', nguon=['dbnd1026', 'dnhn0826'])]
for a in (('2026-04-25', 'ĐHĐCĐ: cổ tức tiền 7% và cổ phiếu 60%, tăng vốn điều lệ lên 113.738 tỷ', 'quan_tri', ('bpl0426',)),
          ('2026-10-21', 'KQKD 9 tháng: LNTT 28.900 tỷ; Q3 lập kỷ lục 10.400 tỷ', 'ket_qua', ('dbnd1026',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tỷ lệ của nhóm Masan', cac_so=[('15,2%', 'Công bố của ngân hàng 07/2024', 'dnhn0826'), ('14,8%', 'SSI (dẫn lại)', 'dnhn0826')], ket_luan='Khác cách tính bên liên quan; chưa có số mới hơn 07/2024.')]
h.d['chua_co'] = ['Danh sách cổ đông trên 1% sau 07/2024 (luật không còn bắt buộc công bố).', 'Tỷ lệ sở hữu tại TCBS sau IPO và tại Techcom Life, Techcom Capital.', 'Danh sách đầy đủ HĐQT 2026 (xem báo cáo thường niên 2025).', 'Kế hoạch lợi nhuận 2026 bằng số tuyệt đối.']
h.save()
