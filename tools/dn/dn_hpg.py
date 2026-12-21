from dnlib import Ho
h = Ho('HPG', 'Công ty Cổ phần Tập đoàn Hòa Phát', 'hoa-phat.json'); F = Ho.F
h.src('tcct1026', 'Tạp chí Công thương — Hòa Phát đạt 23.746 tỷ LNST sau 9 tháng', '10/2026', 'https://tapchicongthuong.vn/sau-9-thang--hoa-phat-dat-23-746-ty-dong-loi-nhuan-sau-thue--vuot-8--ke-hoach-nam-561927.htm')
h.src('bpl1026', 'Báo Pháp luật — HPG lãi 23.746 tỷ sau 9 tháng', '29/10/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-hoa-phat-hpg-lai-23-746-ty-dong-sau-9-thang-vuot-8-ke-hoach-ca-nam.html')
h.src('vb1026', 'Vietbao — Hòa Phát nộp ngân sách tại 20 tỉnh, thành', '10/2026', 'https://vietbao.vn/hoa-phat-dat-23746-ty-dong-loi-nhuan-sau-thue-nop-ngan-sach-tai-20-tinh-thanh-613631.html')
h.src('vb1126', 'Vietbao — Hòa Phát tăng vay ngắn hạn, dư nợ vượt 100.000 tỷ', '11/2026', 'https://vietbao.vn/hoa-phat-tang-vay-ngan-han-du-no-vuot-moc-100000-ty-dong-614246.html')
h.src('vnx0726', 'VnExpress — Hòa Phát vay nợ kỷ lục (6 tháng 2026)', '07/2026', 'https://vnexpress.net/hoa-phat-vay-no-ky-luc-5103785.html')
h.src('bpl_sl', 'Báo Pháp luật — Hòa Phát bán hơn 10,3 triệu tấn thép trong 9 tháng', '10/2026', 'https://doanhnhan.baophapluat.vn/hoa-phat-ban-hon-10-3-trieu-tan-thep-trong-9-thang-tang-39-so-voi-cung-ky-nam-truoc-0248b535.html')
h.src('h24_sl', '24hmoney — HRC trên 2 triệu tấn trong quý 3', '10/2026', 'https://24hmoney.vn/news/sau-9-thang-hoa-phat-dat-23-746-ty-dong-loi-nhuan-sau-thue-vuot-8-ke-hoach-nam-c1a2851516.html')
h.src('ssv0826', 'Shinhan Securities — Báo cáo cập nhật HPG Q2/2026', '2026', 'https://shinhansec.com.vn/uploads/report/SSV___Báo_cáo_update_Q22026.pdf', 'Công ty chứng khoán')
h.src('cafef1126', 'CafeF — Con trai tỷ phú Trần Đình Long nhận trọng trách; lập Nguyên vật liệu Hòa Phát', '27/11/2026', 'https://cafef.vn/con-trai-ty-phu-tran-dinh-long-nhan-trong-trach-dac-biet-188261127143320101.chn')
h.src('dbnd', 'Đại biểu Nhân dân — Toàn cảnh hệ sinh thái tỷ phú Trần Đình Long', '2026', 'https://daibieunhandan.vn/de-che-thep-va-dong-mau-hpg-toan-canh-he-sinh-thai-ty-phu-tran-dinh-long-10417418.html')
h.src('zn0426', 'Znews — Con trai ông Trần Đình Long nâng sở hữu lên 2,73%', '04/2026', 'https://znews.vn/gan-1000-co-dong-hoa-phat-di-hop-sang-nay-post1645167.html')
h.src('vs_hs', 'Vietstock — Hồ sơ doanh nghiệp HPG (mốc lịch sử, công ty con)', '2026', 'https://finance.vietstock.vn/HPG/ho-so-doanh-nghiep.htm', 'Tổng hợp thị trường')
h.src('bm_dh', 'Báo Mới — ĐHĐCĐ Hòa Phát 2026, bầu HĐQT nhiệm kỳ 2026–2031', '04/2026', 'https://baomoi.com/gan-1000-co-dong-hoa-phat-di-hop-sang-nay-c54984939.epi')
h.src('tcct_dq2', 'Tạp chí Công thương — Hòa Phát 9 tháng 2025, Dung Quất 2 hoàn thành', '10/2025', 'https://tapchicongthuong.vn/hoa-phat-hoan-thanh-78--ke-hoach-loi-nhuan-nam-sau-9-thang-nam-2025-289885.htm')
h.src('nqs_ma', 'Người Quan sát — Sở hữu cổ phiếu HPG của các con ông Trần Đình Long', '07/08/2026', 'https://nguoiquansat.vn/tiet-lo-bat-ngo-ve-luong-so-huu-co-phieu-hpg-cua-con-gai-ty-phu-tran-dinh-long-309030.html')

h.d['gioi_thieu'] = 'Nhà sản xuất thép lớn nhất Việt Nam; thép chiếm khoảng 96–97% doanh thu. Gia đình người sáng lập Trần Đình Long nắm khoảng 35% vốn. Khu liên hợp Dung Quất 2 kéo sản lượng thép cuộn cán nóng tăng mạnh từ 2025.'
h.ent('hpg', 'Công ty Cổ phần Tập đoàn Hòa Phát', 'cong_ty', ma='HPG', san='HOSE', nganh='Thép', ngan='Hòa Phát', trungtam=True, mo_ta='Thành lập 1992; tổ chức theo mô hình tập đoàn từ 01/2007.')
h.ent('tdl', 'Trần Đình Long', 'ca_nhan', vai='Chủ tịch HĐQT; người sáng lập')
h.ent('vth', 'Vũ Thị Hiền', 'ca_nhan', vai='Vợ ông Trần Đình Long; cổ đông lớn')
h.ent('tvm', 'Trần Vũ Minh', 'ca_nhan', vai='Con trai ông Trần Đình Long; cổ đông', an_vai=True)
h.ent('daiphong', 'Công ty TNHH Thương mại và Đầu tư Đại Phong', 'holding', ngan='Đại Phong')
for i, t, n in (('gthp', 'CTCP Gang thép Hòa Phát', 'Gang thép HP'), ('dq', 'CTCP Thép Hòa Phát Dung Quất', 'Thép Dung Quất'),
                ('spthp', 'CTCP Sản phẩm thép Hòa Phát', 'Sản phẩm thép HP'), ('nnhp', 'Nông nghiệp Hòa Phát', 'Nông nghiệp HP'),
                ('nvl', 'Nguyên vật liệu Hòa Phát', 'Nguyên vật liệu HP')):
    h.ent(i, t, 'cong_ty', ngan=n)
h.rel('tdl', 'hpg', 'so_huu', 25.80, 'Q2/2026; 25,797% tại 11/2026', ('ssv0826', 'cafef1126'))
h.rel('vth', 'hpg', 'so_huu', 6.88, 'Q2/2026; 6,879% tại 11/2026', ('ssv0826', 'cafef1126'))
h.rel('tvm', 'hpg', 'so_huu', 2.73, 'sau đợt mua 04/2026', ('zn0426',))
h.rel('daiphong', 'hpg', 'so_huu', None, '2026', ('dbnd',), 'trung_binh', 'Bên liên quan của gia đình ông Long; tỷ lệ riêng chưa có. Báo nêu tổng nhóm ≈35,45%.')
for b in ('gthp', 'dq', 'spthp', 'nnhp'):
    h.rel('hpg', b, 'so_huu', None, '2026', ('vs_hs',) if b in ('gthp', 'spthp') else ('vb1026',), 'trung_binh', 'Công ty con; tỷ lệ chưa có từ nguồn công khai đã đọc.')
h.rel('hpg', 'nvl', 'so_huu', 99.9, 'dự kiến, 11/2026', ('cafef1126',), 'trung_binh', 'Tỷ lệ dự kiến khi thành lập.')
h.rel('tdl', 'hpg', 'lanh_dao', ngay='2026', src=('bpl1026', 'cafef1126'), chuc='Chủ tịch HĐQT')
h.rel('vth', 'tdl', 'gia_dinh', src=('cafef1126',), chuc='Vợ')
h.rel('tvm', 'tdl', 'gia_dinh', src=('nqs_ma',), chuc='Con trai')
h.d['kiem_soat'] = dict(nhom=['tdl', 'vth', 'tvm'], ten_nhom='Gia đình ông Trần Đình Long (chưa tính Đại Phong)', chu_thich_co_dong='Theo báo cáo cổ đông lớn 2026.', nguon_co_dong=['ssv0826', 'cafef1126'],
    ghi_chu='Báo chí cộng cả phần qua Công ty Đại Phong thì nhóm gia đình và bên liên quan nắm khoảng 35,45%. Hòa Phát có gần 300.000 cổ đông, nhiều nhất sàn.', nguon=['dbnd'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu', 171539, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+54%; đạt 82% kế hoạch năm'),
               F('Lợi nhuận sau thuế', 23746, 'tỷ đồng', '9T/2026', ('bpl1026', 'tcct1026'), ghi='+104%; vượt 8% kế hoạch năm'),
               F('Nợ vay', 105700, 'tỷ đồng', '30/09/2026', ('vb1126',), ghi='Cao nhất từ trước đến nay; phần lớn ngắn hạn'),
               F('Thép thô sản xuất', 3.7, 'triệu tấn', 'Q3/2026', ('bpl_sl',), ghi='+3% so với Q2')]
tc['chu_thich_quy'] = 'Báo chí nêu doanh thu 6 tháng gộp, nên cột đầu là hai quý.'
tc['quy'] = [dict(ky='6T/2026', gia_tri=108870, so_quy=2, nguon=['vnx0726']), dict(ky='Q3/2026', gia_tri=62669, nguon=['tcct1026'], ghi='+70% so với Q3/2025')]
tc['kqkd'] = [F('Doanh thu', 62669, 'tỷ đồng', 'Q3/2026', ('tcct1026',), ghi='+70%'),
              F('Lợi nhuận sau thuế', 8265, 'tỷ đồng', 'Q3/2026', ('tcct1026', 'vb1126'), ghi='+106%; biên ròng ≈13,2%'),
              F('Doanh thu', 171539, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+54%'),
              F('Lợi nhuận sau thuế', 23746, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+104%; biên ròng ≈13,8%'),
              F('Nộp ngân sách', 12038, 'tỷ đồng', '9T/2026', ('vb1026',)),
              F('Doanh thu kế hoạch', 210000, 'tỷ đồng', 'Năm 2026', ('bpl1026',)),
              F('Lợi nhuận sau thuế kế hoạch', 22000, 'tỷ đồng', 'Năm 2026', ('bpl1026',))]
tc['tinh_ra'] = [dict(chi_tieu='Doanh thu Q3 kiểm lại', cong_thuc='171.539 − 108.870', ket_qua=62669, don_vi='tỷ đồng', ky='Q3/2026'),
                 dict(chi_tieu='Nợ vay / doanh thu 9 tháng', cong_thuc='105.700 / 171.539', ket_qua=61.6, don_vi='%', ky='9T/2026')]
h.d['hoat_dong'] = [F('Thép bán ra', 10.3, 'triệu tấn', '9T/2026', ('bpl_sl',), ghi='+39%'),
                    F('Thép cuộn cán nóng (HRC) bán ra', 2, 'triệu tấn', 'Q3/2026', ('h24_sl',), ghi='Trên 2 triệu tấn; +64% so với cùng kỳ'),
                    F('Thép xây dựng và thép cuộn chất lượng cao', 1.3, 'triệu tấn', 'Q3/2026', ('bpl_sl',), ghi='+26%'),
                    F('Heo cung cấp ra thị trường', 365000, 'con', '9T/2026', ('vb1026',)),
                    F('Thức ăn chăn nuôi', 274000, 'tấn', '9T/2026', ('vb1026',))]
h.d['no_vay'] = dict(chu_thich='Dư nợ vay lần đầu vượt 100.000 tỷ, chủ yếu vay ngắn hạn làm vốn lưu động sau khi Dung Quất 2 vận hành.',
    co_cau=dict(ky='30/09/2026', chu_thich='Nguồn báo chí; cơ cấu chi tiết chờ BCTC.', nguon=['vb1126'],
                dong=[['Tổng nợ vay, 30/09/2026', '> 105.700 tỷ', ['vb1126']], ['Tính chất', 'Phần lớn ngắn hạn, phục vụ vốn lưu động', ['vb1126']]]),
    trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Nợ vay ngắn hạn tăng', noi_dung='Dư nợ vay vượt 105.700 tỷ, cao nhất lịch sử, phần lớn ngắn hạn.', nguon=['vb1126']),
                 dict(muc='Giá thép', noi_dung='Giá thép thành phẩm vào pha điều chỉnh; tăng trưởng dựa nhiều vào sản lượng Dung Quất 2.', nguon=['bpl1026']),
                 dict(muc='Tập trung một ngành', noi_dung='Thép chiếm 96–97% doanh thu và 77% lợi nhuận.', nguon=['vb1026', 'vb1126'])]
for a in (('1992', 'Thành lập Công ty TNHH Thiết bị Phụ tùng Hòa Phát', 'lich_su', ('vs_hs',)), ('2007-01', 'Tái cấu trúc theo mô hình tập đoàn', 'tai_cau_truc', ('vs_hs',)),
          ('2025-09', 'Khu liên hợp gang thép Dung Quất 2 hoàn thành đồng bộ', 'mo_rong', ('tcct_dq2',)),
          ('2026-04', 'ĐHĐCĐ: bầu HĐQT và Ban kiểm soát nhiệm kỳ 2026–2031', 'quan_tri', ('bm_dh',)),
          ('2026-04', 'Con trai Trần Vũ Minh mua thêm gần 33 triệu cổ phiếu, nâng lên 2,73%', 'von', ('zn0426',)),
          ('2026-10-29', 'KQKD 9 tháng: LNST 23.746 tỷ, vượt kế hoạch năm', 'ket_qua', ('bpl1026',)),
          ('2026-11-27', 'Lập công ty Nguyên vật liệu Hòa Phát, dự kiến sở hữu 99,9%', 'mo_rong', ('cafef1126',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tỷ trọng thép trong doanh thu 9T/2026', cac_so=[('97%', 'Vietbao (dẫn thông cáo)', 'vb1026'), ('khoảng 96%', 'Vietbao bài nợ vay', 'vb1126')], ket_luan='Chênh do làm tròn hoặc cách gộp "thép và sản phẩm liên quan"; cần BCTC theo bộ phận.')]
h.d['chua_co'] = ['Tỷ lệ sở hữu tại từng công ty con (thuyết minh BCTC Q3/2026).', 'Tổng tài sản, vốn chủ sở hữu 30/09/2026.', 'Cơ cấu nợ vay theo ngân hàng và kỳ hạn.', 'Danh sách HĐQT nhiệm kỳ 2026–2031.', 'Doanh thu Q1 và Q2/2026 tách riêng.']
h.save()
