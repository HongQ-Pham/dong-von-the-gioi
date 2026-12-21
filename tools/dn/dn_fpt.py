from dnlib import Ho
h = Ho('FPT', 'Công ty Cổ phần FPT', 'fpt.json'); F = Ho.F
h.src('tcbs0626', 'TCBS — Báo cáo phân tích lần đầu FPT', '29/06/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/06/20260629_FPT_Bao_cao_phan_tich_lan_dau-1.pdf', 'Công ty chứng khoán')
h.src('tl1026', 'The Leader — FPT báo lãi trước thuế hơn 8.700 tỷ', '21/10/2026', 'https://theleader.vn/fpt-bao-lai-truoc-thue-hon-8700-ty-dong-d48187.html')
h.src('nqs1026', 'Người Quan sát — FPT báo lãi gần 8.800 tỷ, dịch vụ AI tăng 55%', '21/10/2026', 'https://nguoiquansat.vn/fpt-bao-lai-gan-8-800-ty-dong-mang-dich-vu-ai-tang-truong-55-323215.html')
h.src('bpl1026', 'Báo Pháp luật — FPT báo lãi ròng quý 3 cao kỷ lục', '10/2026', 'https://doanhnhan.baophapluat.vn/fpt-bao-lai-rong-quy-3-cao-ky-luc-mang-cong-nghe-dong-gop-89-doanh-thu.html')
h.src('cafef1026', 'CafeF — FPT lãi hơn 2.700 tỷ trong quý 3', '21/10/2026', 'https://cafef.vn/fpt-lai-hon-2700-ty-trong-quy-3-tiep-tuc-lap-ky-luc-moi-188261021093213162.chn')
h.src('vnx1026', 'VnExpress — FPT báo lãi kỷ lục', '10/2026', 'https://vnexpress.net/fpt-bao-lai-ky-luc-5135023.html')
h.src('kbsv0926', 'KBSV — Cập nhật FPT (Vietstock lưu)', '15/09/2026', 'https://finance.vietstock.vn/downloadedoc/22211', 'Công ty chứng khoán')
h.src('vb1026', 'Vietbao — FPT dự chi gần 1.900 tỷ tạm ứng cổ tức', '10/2026', 'https://vietbao.vn/fpt-du-chi-gan-1900-ty-dong-tam-ung-co-tuc-loi-nhuan-9-thang-tang-17-613630.html')
h.src('vtt_tg', 'VietTimes — FPT sắp phát hành cổ phiếu thưởng; sở hữu gia đình ông Trương Gia Bình', '2026', 'https://viettimes.vn/fpt-sap-phat-hanh-co-phieu-thuong-gia-dinh-chu-tich-truong-gia-binh-nhan-ve-bao-nhieu-post205626.html')
h.src('vtt_fox', 'VietTimes — FPT Telecom chuyển giao về Bộ Công an', '2026', 'https://viettimes.vn/fpt-telecom-chuyen-giao-ve-bo-cong-an-loi-nhuan-fpt-se-thay-doi-ra-sao-post196759.html')
h.src('vnb_scic', 'VnBusiness — SCIC và người đại diện vốn tại FPT', '2026', 'https://vnbusiness.vn/fpt-ve-day-hon-1-nam-scic-mua-vao-nho-giot.html')
h.src('nhdt_dh', 'Nhà Đầu tư — ĐHĐCĐ FPT 2026, bổ sung ông Toshikazu Nambu vào HĐQT', '16/04/2026', 'https://nhadautu.vn/chu-tich-truong-gia-binh-fpt-dang-trong-qua-trinh-tai-sinh-manh-me-d104340.html')
h.src('ssi_fox', 'Stockbiz (tổng hợp báo cáo phân tích) — FPT ghi nhận FOX là công ty liên kết từ 2026', '2026', 'https://stockbiz.vn/ja/markets/research?ma=FPT&trang=2', 'Tổng hợp thị trường')

h.d['gioi_thieu'] = 'Tập đoàn công nghệ lớn nhất Việt Nam: dịch vụ công nghệ thông tin cho thị trường trong nước và nước ngoài, giáo dục, đầu tư. Từ năm 2026, FPT Telecom chuyển thành công ty liên kết nên doanh thu không còn gộp mảng viễn thông.'
h.ent('fpt', 'Công ty Cổ phần FPT', 'cong_ty', ma='FPT', san='HOSE', nganh='Công nghệ thông tin', ngan='FPT', trungtam=True,
      mo_ta='Thành lập 13/09/1988; niêm yết HOSE 13/12/2006. Ba khối: Công nghệ, Viễn thông (từ 2026 là công ty liên kết), Giáo dục – Đầu tư.')
h.ent('tgb', 'Trương Gia Bình', 'ca_nhan', vai='Chủ tịch HĐQT; cổ đông lớn nhất')
h.ent('tttt', 'Trương Thị Thanh Thanh', 'ca_nhan', vai='Chị gái ông Trương Gia Bình; cổ đông', an_vai=True)
h.ent('bqn', 'Bùi Quang Ngọc', 'ca_nhan', vai='Phó Chủ tịch HĐQT')
h.ent('dcb', 'Đỗ Cao Bảo', 'ca_nhan', vai='Thành viên HĐQT')
h.ent('nvk', 'Nguyễn Văn Khoa', 'ca_nhan', vai='Tổng Giám đốc từ 03/2019')
h.ent('ntp', 'Nguyễn Thế Phương', 'ca_nhan', vai='Phó Tổng Giám đốc')
h.ent('pmt', 'Phạm Minh Tuấn', 'ca_nhan', vai='Phó Tổng Giám đốc')
h.ent('tn', 'Toshikazu Nambu', 'ca_nhan', vai='Thành viên HĐQT, bổ sung tại ĐHĐCĐ 2026')
h.ent('tthl', 'Trần Thị Hồng Lĩnh', 'ca_nhan', vai='Thành viên HĐQT, đại diện vốn SCIC')
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
h.ent('bca', 'Bộ Công an', 'nha_nuoc', ngan='Bộ Công an')
h.ent('fsoft', 'FPT Software', 'cong_ty', nganh='Dịch vụ CNTT nước ngoài', ngan='FPT Software')
h.ent('fis', 'FPT IS', 'cong_ty', nganh='Tích hợp hệ thống trong nước', ngan='FPT IS')
h.ent('fsc', 'FPT Smart Cloud', 'cong_ty', nganh='Điện toán đám mây, AI', ngan='FPT Smart Cloud')
h.ent('fedu', 'Tổ chức Giáo dục FPT', 'cong_ty', nganh='Giáo dục', ngan='Giáo dục FPT')
h.ent('fox', 'CTCP Viễn thông FPT', 'cong_ty', ma='FOX', san='UPCoM', nganh='Viễn thông, internet', ngan='FPT Telecom')
h.ent('frt', 'CTCP Bán lẻ Kỹ thuật số FPT', 'cong_ty', ma='FRT', san='HOSE', nganh='Bán lẻ (FPT Shop, Long Châu)', ngan='FPT Retail')
h.ent('foc', 'CTCP Dịch vụ Trực tuyến FPT', 'cong_ty', ma='FOC', san='UPCoM', nganh='Quảng cáo, nội dung số', ngan='FPT Online')
h.ent('fts', 'CTCP Chứng khoán FPT', 'cong_ty', ma='FTS', san='HOSE', nganh='Chứng khoán', ngan='FPT Securities')
h.ent('tpb', 'Ngân hàng TMCP Tiên Phong', 'ngan_hang', ma='TPB', san='HOSE', ngan='TPBank')

T = ('tcbs0626',)
h.rel('tgb', 'fpt', 'so_huu', 6.89, '30/06/2026', ('tcbs0626', 'vtt_tg'))
h.rel('scic', 'fpt', 'so_huu', 5.67, 'cuối 2025', T)
h.rel('tttt', 'fpt', 'so_huu', 1.47, '30/06/2026', ('vtt_tg',))
h.rel('bqn', 'fpt', 'so_huu', 1.48, '06/2026', T)
h.rel('dcb', 'fpt', 'so_huu', 0.93, '06/2026', T)
h.rel('ntp', 'fpt', 'so_huu', 0.36, '06/2026', T)
h.rel('nvk', 'fpt', 'so_huu', 0.32, '06/2026', T)
h.rel('pmt', 'fpt', 'so_huu', 0.17, '06/2026', T)
for b, t, g in (('fsoft', 100, ''), ('fis', 100, ''), ('fsc', 100, ''), ('fedu', 100, ''), ('fox', 45.7, 'Công ty liên kết từ năm tài chính 2026, không còn hợp nhất.'),
                ('frt', 46.5, ''), ('foc', 23.9, ''), ('fts', 17.6, ''), ('tpb', 6.8, '')):
    h.rel('fpt', b, 'so_huu', t, '06/2026', T, ghi=g)
h.rel('bca', 'fox', 'so_huu', 50.2, 'nhận chuyển giao từ SCIC, 07/2025', ('vtt_fox',), ghi='Cổ đông lớn nhất của FPT Telecom.')
for p, c, s in (('tgb', 'Chủ tịch HĐQT', T), ('bqn', 'Phó Chủ tịch HĐQT', T), ('dcb', 'Thành viên HĐQT', T), ('nvk', 'Tổng Giám đốc', T),
                ('ntp', 'Phó Tổng Giám đốc', T), ('pmt', 'Phó Tổng Giám đốc', T), ('tn', 'Thành viên HĐQT (từ 04/2026)', ('nhdt_dh',)), ('tthl', 'Thành viên HĐQT, đại diện vốn SCIC', ('vnb_scic',))):
    h.rel(p, 'fpt', 'lanh_dao', ngay='2026', src=s, chuc=c)
h.rel('tthl', 'scic', 'lanh_dao', ngay='2026', src=('vnb_scic',), chuc='Người đại diện phần vốn SCIC tại FPT')
h.rel('tttt', 'tgb', 'gia_dinh', src=('vtt_tg',), chuc='Chị gái')

h.d['kiem_soat'] = dict(nhom=['tgb', 'tttt'], ten_nhom='Gia đình ông Trương Gia Bình', chu_thich_co_dong='Theo TCBS 06/2026 và báo cáo quản trị 30/06/2026. Sở hữu nước ngoài 29,4% (room 49%).', nguon_co_dong=['tcbs0626', 'vtt_tg'],
    ghi_chu='Cơ cấu phân tán: không cổ đông nào trên 7%. Nhóm sáng lập và lãnh đạo khác cộng lại khoảng 10,3%; cổ đông tự do khoảng 77,1%.', nguon=['tcbs0626'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu', 40023, 'tỷ đồng', '9T/2026', ('tl1026', 'vb1026'), ghi='+12,4% so với cùng kỳ đã loại FPT Telecom'),
               F('Lợi nhuận trước thuế', 8770, 'tỷ đồng', '9T/2026', ('tl1026',), ghi='+17,0%'),
               F('LNST cổ đông công ty mẹ', 7778, 'tỷ đồng', '9T/2026', ('vb1026', 'vnx1026'), ghi='+13,3%'),
               F('Tổng tài sản', 88142, 'tỷ đồng', '31/12/2025', T, ghi='Còn hợp nhất FPT Telecom')]
tc['ten_quy'] = 'LNST cổ đông công ty mẹ'
tc['chu_thich_quy'] = 'Lợi nhuận sau thuế thuộc cổ đông công ty mẹ theo quý năm 2026 (doanh thu theo quý chưa đủ nguồn).'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=2487, nguon=['tcbs0626']), dict(ky='Q2/2026', gia_tri=2568, nguon=['kbsv0926']),
             dict(ky='Q3/2026', gia_tri=2723, nguon=['bpl1026'], cach_tinh='= 9T (7.778) − Q1 (2.487) − Q2 (2.568) = 2.723, khớp số báo nêu')]
tc['kqkd'] = [F('Doanh thu', 40023, 'tỷ đồng', '9T/2026', ('tl1026',), ghi='Số liệu báo cáo giảm 19,9% vì không còn hợp nhất FPT Telecom'),
              F('Lợi nhuận trước thuế', 8770, 'tỷ đồng', '9T/2026', ('tl1026',)),
              F('LNST cổ đông công ty mẹ', 7778, 'tỷ đồng', '9T/2026', ('vb1026',), ghi='EPS 9T 4.142 đồng'),
              F('LNST cổ đông công ty mẹ', 2723, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Cao nhất từ trước đến nay'),
              F('Doanh thu thuần', 12480, 'tỷ đồng', 'Q1/2026', T, ghi='−22,3% do tách FPT Telecom'),
              F('Doanh thu thuần', 70113, 'tỷ đồng', 'Năm 2025', T, ghi='Còn hợp nhất FPT Telecom'),
              F('Lợi nhuận trước thuế', 13044, 'tỷ đồng', 'Năm 2025', T),
              F('Lợi nhuận sau thuế', 11232, 'tỷ đồng', 'Năm 2025', T, ghi='ROE 28,3%')]
tc['mang'] = dict(ky='9 tháng 2026', ten_loi='LNTT', chu_thich='Khối công nghệ mang 89% doanh thu nhưng chỉ 58% lợi nhuận trước thuế; giáo dục, đầu tư lãi nhờ công ty liên kết.', nguon=['tl1026', 'nqs1026'],
    rows=[dict(mang='Công nghệ', doanh_thu=35515, lai_gop=5052, tang=14.8, nguon=['tl1026']),
          dict(mang='Giáo dục, đầu tư và khác', doanh_thu=4508, lai_gop=3719, tang=-3.1, nguon=['nqs1026'])])
tc['can_doi_bd'] = dict(ky='31/12/2025', tong=88142, phan=[['Nợ vay', 21074], ['Nợ phải trả khác', 88142 - 21074 - 43748], ['Vốn chủ sở hữu', 43748]], nguon=['tcbs0626'],
    ghi='Còn hợp nhất FPT Telecom. Nợ vay = ngắn hạn 19.170 + dài hạn 1.904. "Nợ phải trả khác" tự tính.')
tc['tinh_ra'] = [dict(chi_tieu='Tiền và đầu tư ngắn hạn', cong_thuc='10.522 + 29.631', ket_qua=40153, don_vi='tỷ đồng', ky='31/12/2025'),
                 dict(chi_tieu='Tiền và đầu tư ngắn hạn trừ nợ vay', cong_thuc='40.153 − 21.074', ket_qua=19079, don_vi='tỷ đồng', ky='31/12/2025'),
                 dict(chi_tieu='Vốn chủ / Tổng tài sản', cong_thuc='43.748 / 88.142', ket_qua=49.6, don_vi='%', ky='31/12/2025')]
h.d['hoat_dong'] = [F('Doanh thu CNTT nước ngoài', 28538, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+11,6%'),
                    F('Hợp đồng ký mới CNTT nước ngoài', 36137, 'tỷ đồng', '9T/2026', ('nqs1026',), ghi='+23,1%'),
                    F('Dự án trên 10 triệu USD giành được', 16, 'dự án', '9T/2026', ('nqs1026',)),
                    F('Tỷ trọng Nhật Bản trong doanh thu xuất khẩu', 43.7, '%', '2025', T),
                    F('Sở hữu nước ngoài', 29.4, '%', '06/2026', T, ghi='Room tối đa 49%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='AI thay đổi ngành dịch vụ CNTT', noi_dung='Rủi ro duy nhất TCBS xếp mức "cao": AI có thể làm giảm nhu cầu thuê ngoài lập trình truyền thống.', nguon=['tcbs0626']),
                 dict(muc='Phụ thuộc Nhật Bản', noi_dung='Nhật chiếm 43,7% doanh thu xuất khẩu; nhạy với tỷ giá JPY/VND.', nguon=['tcbs0626']),
                 dict(muc='Thị trường Mỹ chững lại', noi_dung='Mỹ chỉ tăng 0,8%, chiếm 23,1% xuất khẩu (2025).', nguon=['tcbs0626']),
                 dict(muc='Khó so sánh số liệu', noi_dung='Từ 2026 FPT Telecom không còn hợp nhất; số báo cáo giảm dù hoạt động tăng.', nguon=['tcbs0626', 'vnx1026']),
                 dict(muc='Pha loãng', noi_dung='Cổ tức bằng cổ phiếu 15–20%; năm 2026 phát hành hơn 171 triệu cổ phiếu thưởng.', nguon=['tcbs0626', 'vtt_tg']),
                 dict(muc='Khối ngoại bán ròng', noi_dung='Sở hữu nước ngoài giảm còn 29,4% so với mức trần 49%.', nguon=['tcbs0626'])]
for a in (('1988-09-13', 'Thành lập với tên Công ty Công nghệ Thực phẩm', 'lich_su', T), ('1999', 'Đẩy mạnh xuất khẩu phần mềm, lập FPT Software', 'mo_rong', T),
          ('2002', 'Cổ phần hóa', 'von', T), ('2006-12-13', 'Niêm yết trên HOSE', 'von', T), ('2014', 'Mua RWE IT Slovakia, thương vụ M&A nước ngoài đầu tiên', 'mo_rong', T),
          ('2018', 'Bắt đầu thoái vốn mảng phân phối và bán lẻ (2018–2020)', 'thoai_von', T),
          ('2025-07', 'Phần vốn nhà nước tại FPT Telecom chuyển từ SCIC sang Bộ Công an (50,2%)', 'von', ('vtt_fox',)),
          ('2026-01-01', 'FPT Telecom chuyển sang công ty liên kết (45,66%), không còn hợp nhất', 'tai_cau_truc', ('ssi_fox', 'tcbs0626')),
          ('2026-04-16', 'ĐHĐCĐ thường niên: bổ sung ông Toshikazu Nambu vào HĐQT; định hướng "AI native"', 'quan_tri', ('nhdt_dh',)),
          ('2026-10-21', 'KQKD 9 tháng: doanh thu 40.023 tỷ, LNTT 8.770 tỷ (+17%)', 'ket_qua', ('tl1026',)),
          ('2026-10', 'Dự chi gần 1.900 tỷ tạm ứng cổ tức tiền mặt', 'von', ('vb1026',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='LNST cổ đông mẹ Q3/2026', cac_so=[('2.723 tỷ', 'Báo Pháp luật', 'bpl1026'), ('2.273 tỷ', 'CafeF (đoạn tóm tắt)', 'cafef1026'), ('7.778 − 2.487 − 2.568 = 2.723 tỷ', 'Tính ngược từ 9T và hai quý đầu', 'kbsv0926')], ket_luan='2.723 tỷ đúng; 2.273 nhiều khả năng là lỗi đảo số. Tiêu đề CafeF cũng ghi "hơn 2.700 tỷ".'),
                    dict(chi_tieu='Nợ vay 31/12/2025', cac_so=[('21.074 tỷ', 'Bảng số TCBS (19.170 + 1.904)', 'tcbs0626'), ('~21.900 tỷ', 'Phần chữ cùng báo cáo', 'tcbs0626')], ket_luan='Dùng số trong bảng; cần đối chiếu BCTC kiểm toán 2025.'),
                    dict(chi_tieu='Tăng trưởng doanh thu 9T/2026', cac_so=[('−19,9%', 'Số báo cáo, không loại FPT Telecom', 'vnx1026'), ('+12,4%', 'So sánh tương đương đã loại FPT Telecom', 'tl1026')], ket_luan='Cả hai đúng; trang dùng số so sánh tương đương và ghi rõ.')]
h.d['chua_co'] = ['Bảng cân đối 30/09/2026 sau khi tách FPT Telecom.', 'Doanh thu theo quý năm 2025 đã điều chỉnh loại FPT Telecom.', 'Danh sách đầy đủ công ty con ở nước ngoài (Nhật, Mỹ, châu Âu) từ thuyết minh BCTC.', 'Tỷ lệ sở hữu của SCIC sau đợt phát hành cổ phiếu thưởng 2026.']
h.save()
