# Top 100 HOSE, lượt 22/12/2026 (3): VND, VCI, HAG, VGC, KDH, PVD, DCM, KDC, DPM, BAF
from dnlib import Ho

# TEN: CTCP Chứng khoán VNDIRECT
# NGANH: Chứng khoán
# ---------- VND
h = Ho('VND', 'CTCP Chứng khoán VNDIRECT', 'vnd.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnf1022', 'VietnamFinance — VNDIRECT: Lợi nhuận giảm 65%, gánh nặng trăm tỷ vì "ôm" cổ phiếu HSG', '22/10/2026', 'https://vietnamfinance.vn/vndirect-loi-nhuan-giam-65-ganh-nang-tram-ty-vi-om-co-phieu-hsg-d152460.html')
h.src('bpl1021', 'Báo Pháp luật — Chứng khoán VNDIRECT (VND) duy trì đà tăng trưởng 9 tháng, xử lý thành công nợ xấu Trung Nam', '21/10/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vndirect-vnd-duy-tri-da-tang-truong-9-thang-xu-ly-thanh-cong-no-xau-trung-nam.html')
h.src('mk1021', 'Mekong ASEAN — Lãi VNDirect xuống đáy 7 quý, khoản đầu tư HSG tạm lỗ 29%', '21/10/2026', 'https://mekongasean.vn/lai-vndirect-xuong-day-7-quy-khoan-dau-tu-hsg-tam-lo-29-60941.html')
h.src('bpl0721', 'Báo Pháp luật — Lợi nhuận Chứng khoán VNDIRECT (VND) tăng 139% trong quý II/2026', '21/07/2026', 'https://doanhnhan.baophapluat.vn/loi-nhuan-chung-khoan-vndirect-vnd-tang-139-trong-quy-ii-2026.html')
h.src('tbtc0421', 'Thời báo Tài chính Việt Nam — Chứng khoán VNDirect ghi nhận lợi nhuận hơn 500 tỷ đồng trong quý I/2026', '21/04/2026', 'https://thoibaotaichinhvietnam.vn/chung-khoan-vndirect-ghi-nhan-loi-nhuan-hon-500-ty-dong-trong-quy-i2026-196070.html')
h.src('bctn25', 'VNDIRECT — Báo cáo thường niên năm 2025', '04/2026', 'https://www.vndirect.com.vn/cmsupload/beta/BCTN240426-1_21mb.pdf', 'Doanh nghiệp tự công bố')
h.src('dnse0521', 'DNSE — VNDirect sắp trả cổ tức tỷ lệ 5%, Tập đoàn IPA nhận gần 200 tỷ đồng', '21/05/2026', 'https://www.dnse.com.vn/senses/tin-tuc/vndirect-sap-tra-co-tuc-ty-le-5-tap-doan-ipa-nhan-gan-200-ty-dong-35229312', 'Tổng hợp thị trường')
h.src('bpl0518a', 'Báo Pháp luật — ĐHĐCĐ VNDIRECT 2026: sẵn sàng bứt phá với mục tiêu lãi vượt 3.000 tỷ, tự tin gỡ nút thắt trái phiếu Trung Nam', '18/05/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-vndirect-vnd-2026-san-sang-but-pha-voi-muc-tieu-lai-vuot-3-000-ty-dong-tu-tin-go-nut-that-trai-phieu-trung-nam.html')
h.src('bpl0518b', 'Báo Pháp luật — ĐHĐCĐ VNDIRECT 2026: nắm 4.000 tỷ trái phiếu Trung Nam, chủ động ghìm cương cho vay margin', '18/05/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-vndirect-vnd-2026-nam-4-000-ty-trai-phieu-trung-nam-chu-dong-ghim-cuong-cho-vay-margin-de-siet-quan-tri-rui-ro.html')
h.src('sb0518', 'Stockbiz (tổng hợp từ Người đưa tin) — VNDirect đặt mục tiêu lãi kỷ lục 2.414 tỷ đồng, dự kiến phát hành thêm 462 triệu cổ phiếu', '18/05/2026', 'https://stockbiz.vn/tin-tuc/vnd-vndirect-dat-muc-tieu-lai-ky-luc-2414-ty-dong-du-kien-phat-hanh-them-462-trieu-co-phieu/40007632', 'Tổng hợp thị trường')

h.d['gioi_thieu'] = 'Công ty chứng khoán lớn tại Hà Nội, vốn điều lệ khoảng 15.223 tỷ đồng. Tập đoàn I.P.A là cổ đông lớn nhất (25,84%), bà Phạm Minh Hương làm Chủ tịch HĐQT. Nguồn thu lớn nhất là tự doanh (danh mục FVTPL hơn 22.600 tỷ, chủ yếu trái phiếu), kế đến cho vay ký quỹ; lãi quý III/2026 giảm mạnh nhưng 9 tháng vẫn tăng nhẹ, và khoản phải thu khó đòi của nhóm Trung Nam đã giảm từ hơn 1.800 tỷ còn 43 tỷ.'
h.ent('vnd', 'CTCP Chứng khoán VNDIRECT', 'cong_ty', ma='VND', san='HOSE', nganh='Chứng khoán', ngan='VNDIRECT', trungtam=True, mo_ta='Vốn điều lệ 15.223 tỷ đồng (31/12/2025); khoảng 1,52 tỷ cổ phiếu lưu hành.')
h.ent('ipa', 'CTCP Tập đoàn Đầu tư I.P.A', 'holding', ma='IPA', ngan='Tập đoàn I.P.A', vai='Cổ đông lớn nhất')
h.ent('pmh', 'Phạm Minh Hương', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('nvl', 'Nguyễn Vũ Long', 'ca_nhan', vai='Tổng Giám đốc, thành viên HĐQT')
h.ent('vh', 'Vũ Hiền', 'ca_nhan', vai='Phó Chủ tịch thường trực HĐQT')
h.ent('mhd', 'Mai Hữu Đạt', 'ca_nhan', vai='Phó Chủ tịch HĐQT')
h.ent('pti', 'Tổng CTCP Bảo hiểm Bưu điện (PTI)', 'cong_ty', ma='PTI', ngan='Bảo hiểm PTI', vai='Công ty liên kết')
h.ent('tn', 'CTCP Năng lượng Trung Nam (nhóm Trung Nam)', 'cong_ty', ngan='Trung Nam', vai='Tổ chức phát hành trái phiếu VNDIRECT đang quản lý')
h.rel('ipa', 'vnd', 'so_huu', 25.84, '05/11/2025', ('bctn25', 'dnse0521'), ghi='393.318.477 cổ phần theo danh sách chốt 05/11/2025; vẫn khoảng 393,3 triệu cổ phiếu khi chốt quyền cổ tức 01/06/2026.')
h.rel('pmh', 'vnd', 'so_huu', 2.95, '21/05/2026', ('dnse0521', 'bctn25'), 'trung_binh', 'Khoảng 44,9 triệu cổ phiếu; tỷ lệ tự tính = 44,9 / 1.522,3 triệu cổ phiếu.')
h.rel('pmh', 'vnd', 'lanh_dao', ngay='2026', src=('bctn25', 'bpl0518a'), chuc='Chủ tịch HĐQT')
h.rel('nvl', 'vnd', 'lanh_dao', ngay='2026', src=('bctn25',), chuc='Tổng Giám đốc kiêm thành viên HĐQT')
h.rel('vh', 'vnd', 'lanh_dao', ngay='11/10/2024', src=('bctn25',), chuc='Phó Chủ tịch thường trực HĐQT')
h.rel('mhd', 'vnd', 'lanh_dao', ngay='2026', src=('bctn25',), chuc='Phó Chủ tịch HĐQT')
h.rel('vnd', 'pti', 'so_huu', 20, '31/12/2025', ('bctn25',), ghi='Vốn góp 836,1 tỷ đồng; PTI lãi trước thuế 373 tỷ năm 2025.')
h.rel('vnd', 'tn', 'kinh_doanh', None, '18/05/2026', ('bpl0518a', 'bpl0518b'), ghi='VNDIRECT quản lý hơn 4.000 tỷ trái phiếu Trung Nam; phải thu khó đòi giảm từ 1.835 tỷ (đầu năm) còn 43 tỷ (30/09/2026).')
h.d['kiem_soat'] = dict(nhom=['ipa', 'pmh'], ten_nhom='Tập đoàn I.P.A và bà Phạm Minh Hương', chu_thich_co_dong='I.P.A theo danh sách chốt 05/11/2025 (BCTN 2025); số cổ phiếu cá nhân theo DNSE 21/05/2026.', nguon_co_dong=['bctn25', 'dnse0521'],
    ghi_chu='I.P.A nắm 25,84%, đủ quyền phủ quyết nhưng không chi phối quá bán. Bà Phạm Minh Hương vừa là Chủ tịch HĐQT VNDIRECT vừa là cổ đông cá nhân khoảng 2,95%; nguồn đã đọc không nêu rõ quan hệ sở hữu giữa bà và I.P.A nên không vẽ quan hệ đó.', nguon=['bctn25', 'dnse0521'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hoạt động', 5391, 'tỷ đồng', '9T/2026', ('vnf1022',), 'trung_binh', 'Khoảng 5.391 tỷ, +3,4%'),
               F('Lợi nhuận trước thuế', 2199, 'tỷ đồng', '9T/2026', ('tbtc0421', 'bpl0721', 'vnf1022'), 'trung_binh', 'Tự cộng 3 quý', '= Q1 (681) + Q2 (1.106) + Q3 (412)'),
               F('Lợi nhuận sau thuế', 1757, 'tỷ đồng', '9T/2026', ('bpl1021', 'mk1021', 'vnf1022'), ghi='+gần 5%; đạt 73% kế hoạch LNST 2.414 tỷ'),
               F('Danh mục FVTPL (giá trị hợp lý)', 22612, 'tỷ đồng', '30/09/2026', ('mk1021', 'bpl1021'), ghi='Giá gốc hơn 22.572 tỷ; trái phiếu hơn 14.789 tỷ')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=681, nguon=['tbtc0421'], ghi='+42%'),
             dict(ky='Q2/2026', gia_tri=1106, nguon=['bpl0721'], ghi='+127%'),
             dict(ky='Q3/2026', gia_tri=412, nguon=['vnf1022'], ghi='Cùng kỳ: chưa có số')]
tc['kqkd'] = [F('Doanh thu hoạt động', 1715, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'mk1021', 'bpl1021'), ghi='−22,6%'),
              F('Lợi nhuận trước thuế', 412, 'tỷ đồng', 'Q3/2026', ('vnf1022',)),
              F('Lợi nhuận sau thuế', 329.5, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'mk1021'), ghi='−65%; thấp nhất 7 quý'),
              F('Chi phí hoạt động', 844, 'tỷ đồng', 'Q3/2026', ('vnf1022',), ghi='+khoảng 31%'),
              F('Lãi từ tài sản FVTPL', 1137, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'bpl1021'), ghi='Lỗ FVTPL tăng từ 355 lên hơn 702 tỷ'),
              F('Doanh thu môi giới', 115, 'tỷ đồng', 'Q3/2026', ('vnf1022',), ghi='Giảm gần 70%; Báo Pháp luật ghi 114 tỷ'),
              F('Lãi cho vay và phải thu', 375, 'tỷ đồng', 'Q3/2026', ('bpl1021', 'vnf1022'), ghi='Gần như không đổi'),
              F('Doanh thu hoạt động', 1869, 'tỷ đồng', 'Q2/2026', ('bpl0721',), ghi='+10%'),
              F('Lợi nhuận sau thuế', 883, 'tỷ đồng', 'Q2/2026', ('bpl0721',), ghi='+139%'),
              F('Doanh thu hoạt động', 1807, 'tỷ đồng', 'Q1/2026', ('tbtc0421',), 'trung_binh', '+44% (khoảng 1.807 tỷ)'),
              F('Lợi nhuận sau thuế', 545, 'tỷ đồng', 'Q1/2026', ('tbtc0421',), 'trung_binh', '+43%'),
              F('Lợi nhuận trước thuế', 1787, 'tỷ đồng', '6T/2026', ('bpl0721',), ghi='+85%'),
              F('Lợi nhuận sau thuế', 1428, 'tỷ đồng', '6T/2026', ('bpl0721',), ghi='Gấp đôi cùng kỳ'),
              F('Doanh thu thuần', 5091, 'tỷ đồng', 'Năm 2025', ('bpl0518a',)),
              F('Lợi nhuận trước thuế', 2508, 'tỷ đồng', 'Năm 2025', ('bctn25',), ghi='+20%'),
              F('Lợi nhuận sau thuế', 2022, 'tỷ đồng', 'Năm 2025', ('bctn25', 'bpl0518a'), ghi='+18%'),
              F('Kế hoạch lợi nhuận trước thuế', 3018, 'tỷ đồng', 'Năm 2026', ('bpl0518a', 'bpl0518b'), ghi='+20%; LNST kế hoạch 2.414 tỷ, doanh thu thuần 5.569 tỷ')]
tc['can_doi'] = [F('Tổng tài sản', 45636, 'tỷ đồng', '30/09/2026', ('vnf1022', 'mk1021', 'bpl1021'), 'trung_binh', 'Khoảng 45.636 tỷ, −12% từ đầu năm'),
                 F('Nợ phải trả', 23874, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='Đầu năm 30.726 tỷ'),
                 F('Vay ngắn hạn', 20018, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021', 'mk1021'), ghi='Đầu năm 26.463 tỷ'),
                 F('Dư nợ cho vay', 12232, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='−14,6% (đầu năm 14.319 tỷ)'),
                 F('Đầu tư nắm giữ đến ngày đáo hạn (HTM)', 6996, 'tỷ đồng', '30/09/2026', ('vnf1022',), 'trung_binh', 'Đầu năm 8.558 tỷ'),
                 F('Trái phiếu trong FVTPL', 14789, 'tỷ đồng', '30/09/2026', ('mk1021', 'bpl1021')),
                 F('Công cụ thị trường tiền tệ trong FVTPL', 4859, 'tỷ đồng', '30/09/2026', ('mk1021',), 'trung_binh'),
                 F('Phải thu khó đòi', 207, 'tỷ đồng', '30/09/2026', ('bpl1021',), ghi='−89%; riêng Trung Nam còn 43 tỷ'),
                 F('Tổng tài sản', 49866, 'tỷ đồng', '30/06/2026', ('bpl0721',)),
                 F('Tổng tài sản', 51629, 'tỷ đồng', '31/12/2025', ('bctn25',), ghi='+17%'),
                 F('Vốn chủ sở hữu', 20903, 'tỷ đồng', '31/12/2025', ('bctn25',)),
                 F('Tiền và tương đương tiền', 881, 'tỷ đồng', '31/12/2025', ('bctn25',))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu (suy ra)', gia_tri=21762, don_vi='tỷ đồng', ky='30/09/2026', nguon=['vnf1022', 'mk1021'], tin_cay='trung_binh', cong_thuc='Tổng tài sản 45.636 − Nợ phải trả 23.874'),
                 dict(chi_tieu='Nợ phải trả / Vốn chủ sở hữu', gia_tri=1.1, don_vi='lần', ky='30/09/2026', nguon=['vnf1022'], tin_cay='trung_binh', cong_thuc='23.874 / 21.762'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNTT 9T/2026', gia_tri=72.9, don_vi='%', ky='9T/2026', nguon=['tbtc0421', 'bpl0721', 'vnf1022', 'bpl0518a'], tin_cay='trung_binh', cong_thuc='2.199 / 3.018'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST 9T/2026', gia_tri=72.8, don_vi='%', ky='9T/2026', nguon=['bpl1021', 'bpl0518a'], tin_cay='cao', cong_thuc='1.757 / 2.414 (báo chí ghi 73%)')]
h.d['no_vay'] = dict(chu_thich='Nợ vay chủ yếu là vay ngắn hạn để cho vay ký quỹ và đầu tư giấy tờ có giá; đã giảm khoảng 6.400 tỷ trong 9 tháng 2026. Năm 2025 phát hành thêm trái phiếu, tỷ trọng trái phiếu trong nguồn vốn tăng từ 1% lên 4%.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC Q3/2026 do báo chí thuật lại; đầu năm theo BCTN 2025.', nguon=['vnf1022', 'bpl1021', 'bctn25'],
                dong=[['Vay ngắn hạn 30/09/2026', '20.018 tỷ (đầu năm 26.463 tỷ)', ['vnf1022', 'bpl1021', 'mk1021']],
                      ['Vay và thuê tài chính ngắn hạn 30/06/2026', '17.416 tỷ, gần 83% tổng nợ', ['bpl0721']],
                      ['Tổng nợ phải trả 30/09/2026', '23.874 tỷ (đầu năm 30.726 tỷ)', ['vnf1022', 'bpl1021']],
                      ['Trái phiếu phát hành năm 2025', '2.248,4 tỷ (3 lô)', ['bctn25']]]),
    nguon_tp=['bctn25'], chu_thich_tp='Các lô phát hành năm 2025 theo BCTN 2025; chưa có số dư từng lô tại 30/09/2026.',
    trai_phieu=[dict(ma='VND32501', loai='Riêng lẻ', quy_mo=250, lai='', dao_han='27/08/2026', bao_dam='', trang_thai='Đến hạn 27/08/2026; chưa có xác nhận tất toán trong nguồn đã đọc', nguon=['bctn25']),
                dict(ma='VND125032', loai='Ra công chúng, phát hành 12/12/2025', quy_mo=999.4, lai='', dao_han='2027', bao_dam='', trang_thai='Đang lưu hành', nguon=['bctn25']),
                dict(ma='VND125033', loai='Ra công chúng, phát hành 12/12/2025', quy_mo=999.0, lai='', dao_han='2028', bao_dam='', trang_thai='Đang lưu hành', nguon=['bctn25'])])
h.d['rui_ro'] = [dict(muc='Phụ thuộc tự doanh', noi_dung='Danh mục FVTPL hơn 22.600 tỷ, gần một nửa tổng tài sản; lỗ FVTPL quý III tăng lên hơn 702 tỷ, kéo LNST quý giảm 65%.', nguon=['vnf1022', 'mk1021']),
                 dict(muc='Cổ phiếu trong danh mục giảm giá', noi_dung='Nắm khoảng 55,3 triệu cổ phiếu HSG, giá trị hợp lý 394 tỷ, thấp hơn giá gốc khoảng 29% (≈160 tỷ); MWG cũng dưới giá gốc.', nguon=['vnf1022', 'mk1021']),
                 dict(muc='Trái phiếu Trung Nam', noi_dung='Đang quản lý hơn 4.000 tỷ trái phiếu nhóm Trung Nam; ban điều hành gọi dòng tiền Trung Nam là nút thắt lớn nhất. Phải thu khó đòi đã giảm còn 43 tỷ sau hoàn nhập khoảng 332 tỷ dự phòng.', nguon=['bpl0518a', 'bpl0518b', 'bpl1021']),
                 dict(muc='Mất thị phần môi giới', noi_dung='Doanh thu môi giới quý III giảm gần 70%; lãnh đạo nói chủ động chấp nhận giảm thị phần để giữ an toàn vốn.', nguon=['vnf1022', 'bpl0518b']),
                 dict(muc='Rủi ro do doanh nghiệp tự nêu', noi_dung='BCTN 2025 nêu rủi ro thị trường, lãi suất, tín dụng (ký quỹ, trái phiếu doanh nghiệp), thanh khoản và an ninh mạng.', nguon=['bctn25'])]
for a in (('2024-10-11', 'Ông Vũ Hiền được bầu Phó Chủ tịch thường trực HĐQT', 'quan_tri', ('bctn25',)),
          ('2025-11-05', 'Chốt danh sách cổ đông: I.P.A nắm 393,3 triệu cổ phần (25,84%)', 'co_dong', ('bctn25',)),
          ('2025-12-12', 'Phát hành hai lô trái phiếu ra công chúng VND125032 và VND125033, tổng khoảng 1.998 tỷ', 'von', ('bctn25',)),
          ('2026-04-21', 'Công bố KQKD Q1/2026: LNTT hơn 681 tỷ, +42%', 'ket_qua', ('tbtc0421',)),
          ('2026-05-18', 'ĐHĐCĐ 2026: kế hoạch LNTT 3.018 tỷ, cổ tức tiền 5%, phương án phát hành tối đa khoảng 462 triệu cổ phiếu (riêng lẻ, cổ đông hiện hữu 5:1, ESOP)', 'quan_tri', ('bpl0518a', 'sb0518')),
          ('2026-06-01', 'Chốt quyền cổ tức tiền 5% (khoảng 761 tỷ), dự kiến trả 19/06/2026', 'co_tuc', ('dnse0521',)),
          ('2026-07-21', 'KQKD Q2/2026: LNTT 1.106 tỷ, +127%', 'ket_qua', ('bpl0721',)),
          ('2026-10-21', 'KQKD 9 tháng: LNST 1.757 tỷ, +gần 5%; Q3 LNST −65%', 'ket_qua', ('bpl1021', 'mk1021'))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Vay ngắn hạn đầu năm 2026', cac_so=[('26.263 tỷ', 'VietnamFinance', 'vnf1022'), ('26.463 tỷ', 'Báo Pháp luật, Mekong ASEAN', 'bpl1021'), ('26.462,9 tỷ', 'BCTN 2025 (31/12/2025)', 'bctn25')], ket_luan='Dùng 26.463 tỷ theo BCTN; số của VietnamFinance nhiều khả năng sai chữ số.'),
                    dict(chi_tieu='Doanh thu môi giới Q3/2026', cac_so=[('khoảng 115 tỷ', 'VietnamFinance', 'vnf1022'), ('114 tỷ', 'Báo Pháp luật', 'bpl1021')], ket_luan='Lệch do làm tròn.'),
                    dict(chi_tieu='Tổng nợ phải trả đầu năm 2026', cac_so=[('30.727 tỷ', 'VietnamFinance', 'vnf1022'), ('30.726 tỷ', 'Báo Pháp luật / BCTN', 'bpl1021')], ket_luan='Lệch làm tròn; BCTN ghi 30.725,99 tỷ.')]
h.d['chua_co'] = ['LNTT 9T/2026 và LNTT Q3/2025 công bố trực tiếp (LNTT 9T đang tự cộng 2.199 tỷ).', 'Vốn chủ sở hữu, tiền và tương đương tiền tại 30/09/2026 (vốn chủ đang suy ra).',
                  'Danh sách cổ đông lớn mới nhất năm 2026 và quan hệ giữa bà Phạm Minh Hương với Tập đoàn I.P.A.', 'Tiến độ đợt phát hành khoảng 462 triệu cổ phiếu theo nghị quyết ĐHĐCĐ 2026.',
                  'Số dư trái phiếu đang lưu hành tại 30/09/2026; lãi suất từng lô.', 'Danh sách HĐQT đầy đủ và thay đổi nhân sự năm 2026.', 'Tỷ lệ an toàn tài chính, thị phần môi giới 2026.']
h.save()


# TEN: CTCP Chứng khoán Vietcap
# NGANH: Chứng khoán
# ---------- VCI
h = Ho('VCI', 'CTCP Chứng khoán Vietcap', 'vci.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnf1022', 'VietnamFinance — Chi phí lãi vay bào mòn lợi nhuận, dòng tiền Vietcap âm hơn 6.185 tỷ đồng', '22/10/2026', 'https://vietnamfinance.vn/chi-phi-lai-vay-bao-mon-loi-nhuan-dong-tien-vietcap-am-hon-6185-ty-dong-d152435.html')
h.src('bpl1021', 'Báo Pháp luật — Chứng khoán Vietcap (VCI) báo lãi 9 tháng tăng trưởng, mảng tư vấn và cho vay bứt phá', '21/10/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vietcap-vci-bao-lai-9-thang-tang-truong-mang-tu-van-va-cho-vay-but-pha.html')
h.src('h24_1113', '24HMoney — VCI quý III/2026: tự doanh kỳ vọng phục hồi', '13/11/2026', 'https://24hmoney.vn/news/vci-quy-iii-2026-tu-doanh-ky-vong-phuc-hoi-c30a2858046.html', 'Tổng hợp thị trường')
h.src('er0811', 'Vietcap — Earnings release: Vietcap achieves profit before tax of VND271bn in Q2 2026', '11/08/2026', 'https://www.vietcap.com.vn/en/news/vietcap-achieves-profit-before-tax-of-vnd271bn-in-q2-2026', 'Doanh nghiệp tự công bố')
h.src('er0126', 'Vietcap — Earnings release: Vietcap achieves profit before tax of VND1,629bn in 2025', '26/01/2026', 'https://www.vietcap.com.vn/en/news/vietcap-achieves-profit-before-tax-of-vnd1-629bn-in-2025', 'Doanh nghiệp tự công bố')
h.src('bpl0721', 'Báo Pháp luật — Tự doanh báo lỗ, Chứng khoán Vietcap (VCI) chật vật với mục tiêu lợi nhuận năm', '21/07/2026', 'https://doanhnhan.baophapluat.vn/tu-doanh-bao-lo-chung-khoan-vietcap-vci-chat-vat-voi-muc-tieu-loi-nhuan-nam.html')
h.src('bpl0330', 'Báo Pháp luật — ĐHĐCĐ 2026 Chứng khoán Vietcap (VCI): chốt mục tiêu lãi 2.300 tỷ, lộ diện nhóm cổ đông nắm giữ 30% vốn điều lệ', '30/03/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-2026-chung-khoan-vietcap-vci-chot-muc-tieu-lai-2-300-ty-dong-lo-dien-nhom-co-dong-nam-giu-30-von-dieu-le.html')
h.src('bpl0306', 'Báo Pháp luật — Chứng khoán Vietcap (VCI) đặt mục tiêu lãi 2.300 tỷ đồng, nâng vốn điều lệ vượt mốc 11.500 tỷ', '06/03/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vietcap-vci-dat-muc-tieu-lai-2-300-ty-dong-nang-von-dieu-le-vuot-moc-11-500-ty.html')
h.src('nq0331', 'Vietcap — CBTT Nghị quyết và Biên bản họp ĐHĐCĐ thường niên năm 2026', '31/03/2026', 'https://www.vietcap.com.vn/api/cms-api/uploads/froala/files/20260331%20-%20VCI%20-%20CBTT%20Nghi%20quyet%20va%20Bien%20ban%20hop%20DHDCD%20TN%20nam%202026.pdf', 'Doanh nghiệp tự công bố')
h.src('dnse0514', 'DNSE — Quỹ Đầu tư do bà Nguyễn Thanh Phượng làm Chủ tịch bán hết cổ phiếu VCI', '14/05/2026', 'https://www.dnse.com.vn/senses/tin-tuc/quy-dau-tu-do-ba-nguyen-thanh-phuong-lam-chu-tich-ban-het-co-phieu-vci-35227010', 'Tổng hợp thị trường')
h.src('bpl0514', 'Báo Pháp luật — Người thân lãnh đạo và quỹ liên quan đồng loạt thoái vốn tại Chứng khoán Vietcap (VCI)', '14/05/2026', 'https://doanhnhan.baophapluat.vn/nguoi-than-lanh-dao-va-quy-lien-quan-dong-loat-thoai-von-tai-chung-khoan-vietcap-vci.html')
h.src('vne0826', 'VnEconomy — Ông Tô Hải nâng tỷ lệ sở hữu tại VCI lên 17,83%', '26/08/2026', 'https://vneconomy.vn/ong-to-hai-nang-ty-le-so-huu-tai-vci-len-1783.htm')
h.src('bpl0910', 'Báo Pháp luật — Chứng khoán Vietcap (VCI): công ty của Chủ tịch đăng ký thoái vốn sau khi ông Tô Hải mua vào lượng lớn', '10/09/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vietcap-vci-cong-ty-cua-chu-tich-dang-ky-thoai-von-sau-khi-tong-giam-doc-mua-vao-luong-lon.html')
h.src('vne1012', 'VnEconomy — VCAM thoái vốn, rời ghế cổ đông tại VCI', '12/10/2026', 'https://vneconomy.vn/vcam-thoai-von-roi-ghe-co-dong-lon-tai-vci.htm')
h.src('vb0819', 'Việt Báo — Vietcap chi gần 390 tỷ đồng mua cổ phần doanh nghiệp đứng sau Katinat, Phê La', '19/08/2026', 'https://vietbao.vn/vietcap-chi-gan-390-ty-dong-mua-co-phan-doanh-nghiep-dung-sau-katinat-phe-la-603842.html')
h.src('nda1025', 'Nhà Đầu tư — Chứng khoán Vietcap gom thêm cổ phiếu FPT, tạm lỗ 82 tỷ (số Q3/2025, dùng làm nền so sánh)', '16/10/2025', 'https://nhadautu.vn/chung-khoan-vietcap-gom-them-co-phieu-fpt-tam-lo-82-ty-d99997.html')

h.d['gioi_thieu'] = 'Công ty chứng khoán TP.HCM (tên cũ Chứng khoán Bản Việt), vốn điều lệ khoảng 11.522 tỷ đồng sau đợt cổ phiếu thưởng và ESOP 2026. Ông Tô Hải là cổ đông lớn nhất (17,83% từ 08/2026), bà Nguyễn Thanh Phượng là Chủ tịch HĐQT. Mảng cho vay ký quỹ (dư nợ kỷ lục hơn 17.300 tỷ) và tư vấn tài chính tăng mạnh năm 2026, trong khi môi giới và tự doanh đi xuống; vay ngắn hạn tăng hơn 40% khiến chi phí lãi vay quý III gấp đôi cùng kỳ.'
h.ent('vci', 'CTCP Chứng khoán Vietcap', 'cong_ty', ma='VCI', san='HOSE', nganh='Chứng khoán', ngan='Vietcap', trungtam=True, mo_ta='Vốn điều lệ hơn 11.522 tỷ đồng; khoảng 1.152,2 triệu cổ phiếu sau ESOP (07/2026).')
h.ent('th', 'Tô Hải', 'ca_nhan', vai='Cổ đông lớn nhất; thành viên HĐQT')
h.ent('ntp', 'Nguyễn Thanh Phượng', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tmp', 'Tôn Minh Phương', 'ca_nhan', vai='Tổng Giám đốc, thành viên HĐQT')
h.ent('tntk', 'Trương Nguyễn Thiên Kim', 'ca_nhan', vai='Vợ ông Tô Hải; đã bán hết cổ phiếu (05/2026)', an_vai=True)
h.ent('bmn', 'Bùi Minh Nguyệt', 'ca_nhan', vai='Thành viên Ban kiểm soát', an_vai=True)
h.ent('nhom30', 'Nhóm cổ đông đề cử do bà Bùi Minh Nguyệt đại diện', 'holding', ngan='Nhóm cổ đông ~30%', mo_ta='Gần 344 triệu cổ phiếu, mỗi thành viên dưới 5%; nguồn không nêu danh tính từng thành viên.')
h.ent('vcam', 'CTCP Quản lý Quỹ đầu tư Chứng khoán Bản Việt (VCAM)', 'cong_ty', ngan='VCAM', vai='Đã thoái hết vốn tại VCI (10/2026)')
h.ent('hadasa', 'Hadasa Holdings (Katinat, Phê La)', 'cong_ty', ngan='Hadasa', vai='VCI đầu tư (AFS)')
h.ent('fpt', 'CTCP FPT', 'cong_ty', ma='FPT', san='HOSE', ngan='FPT', vai='Cổ phiếu trong danh mục AFS')
h.ent('kdh', 'CTCP Đầu tư và Kinh doanh Nhà Khang Điền', 'cong_ty', ma='KDH', san='HOSE', ngan='Khang Điền', vai='Cổ phiếu trong danh mục AFS')
h.rel('th', 'vci', 'so_huu', 17.83, '24/08/2026', ('vne0826', 'vne1012', 'bpl0910'), ghi='Khoảng 205,3–205,4 triệu cổ phiếu sau khi mua thỏa thuận 31,05 triệu cổ phiếu (04–24/08/2026); trước đó 15,13–15,19%.')
h.rel('ntp', 'vci', 'so_huu', 2.67, '10/2026', ('vne1012', 'bpl0910', 'dnse0514'), ghi='Hơn 30,8 triệu cổ phiếu (nguồn tháng 05/2026 ghi 2,68%).')
h.rel('nhom30', 'vci', 'so_huu', 30, '03/2026', ('bpl0330',), 'trung_binh', 'Gần 344 triệu cổ phiếu, gần 30% vốn; nhóm cùng đề cử nhân sự tại ĐHĐCĐ 2026, mỗi thành viên dưới 5%.')
h.rel('ntp', 'vci', 'lanh_dao', ngay='2026', src=('bpl0330', 'vne1012'), chuc='Chủ tịch HĐQT (nhiệm kỳ 2026–2031)')
h.rel('tmp', 'vci', 'lanh_dao', ngay='03/2026', src=('bpl0330',), chuc='Tổng Giám đốc, thành viên HĐQT 2026–2031')
h.rel('th', 'vci', 'lanh_dao', ngay='03/2026', src=('bpl0330', 'vne0826'), chuc='Thành viên HĐQT', ghi='Thôi Tổng Giám đốc từ 11/2025 theo Báo Pháp luật 30/03/2026.')
h.rel('bmn', 'vci', 'lanh_dao', ngay='03/2026', src=('bpl0330',), chuc='Thành viên Ban kiểm soát 2026–2031')
h.rel('bmn', 'nhom30', 'lanh_dao', ngay='03/2026', src=('bpl0330',), chuc='Đại diện nhóm đề cử', tin='trung_binh')
h.rel('tntk', 'th', 'gia_dinh', ngay='05/2026', src=('vne0826', 'dnse0514'), ghi='Vợ ông Tô Hải; đã bán toàn bộ 16,91 triệu cổ phiếu VCI (1,47%) từ 15/04 đến 04/05/2026.')
h.rel('ntp', 'vcam', 'lanh_dao', ngay='10/2026', src=('vne1012', 'bpl0910'), chuc='Chủ tịch HĐQT VCAM')
h.rel('vci', 'hadasa', 'so_huu', None, '23/04/2026', ('vb0819',), ghi='9,28 triệu cổ phần, gần 390 tỷ đồng, ghi vào AFS; nguồn không nêu tỷ lệ.')
h.rel('vci', 'fpt', 'so_huu', None, '30/06/2026', ('bpl0721',), ghi='AFS: giá gốc 649 tỷ, tạm lỗ 212 tỷ.')
h.rel('vci', 'kdh', 'so_huu', None, '30/06/2026', ('bpl0721',), ghi='AFS: giá gốc 930 tỷ, tạm lỗ 187 tỷ.')
h.d['kiem_soat'] = dict(nhom=['th'], ten_nhom='Ông Tô Hải', chu_thich_co_dong='Tỷ lệ ở các mốc 03/2026 (nhóm 30%), 08/2026 (ông Tô Hải), 10/2026 (bà Phượng).', nguon_co_dong=['vne0826', 'vne1012', 'bpl0330'],
    ghi_chu='Không có cổ đông chi phối. Ông Tô Hải là cổ đông lớn duy nhất được nêu (17,83%); một nhóm cổ đông do bà Bùi Minh Nguyệt đại diện cùng nắm gần 30% nhưng từng người dưới 5%. Bà Nguyễn Thanh Phượng nắm 2,67% và là Chủ tịch HĐQT.', nguon=['bpl0330', 'vne0826', 'vne1012'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hoạt động', 3887, 'tỷ đồng', '9T/2026', ('vnf1022',), ghi='+12,5%'),
               F('Lợi nhuận trước thuế', 1102, 'tỷ đồng', '9T/2026', ('vnf1022', 'bpl1021'), ghi='+khoảng 1,5%; đạt 47,9% kế hoạch 2.300 tỷ'),
               F('Lợi nhuận sau thuế', 959, 'tỷ đồng', '9T/2026', ('vnf1022', 'bpl1021'), 'trung_binh', 'Khoảng 959 tỷ, +6,6%'),
               F('Dư nợ margin và ứng trước', 17308, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), 'trung_binh', '+khoảng 7% từ đầu năm')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=404, nguon=['er0811']),
             dict(ky='Q2/2026', gia_tri=271, nguon=['er0811'], ghi='+28%'),
             dict(ky='Q3/2026', gia_tri=427, nguon=['vnf1022'], ghi='−17,8%', tin_cay='trung_binh')]
tc['kqkd'] = [F('Doanh thu hoạt động', 1305, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'h24_1113'), 'trung_binh', '−9,6%'),
              F('Lợi nhuận trước thuế', 427, 'tỷ đồng', 'Q3/2026', ('vnf1022',), 'trung_binh', '−17,8%'),
              F('Lợi nhuận sau thuế', 367, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'bpl1021'), ghi='−12,6%'),
              F('Lãi cho vay và phải thu', 472, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'bpl1021'), ghi='+50,5%'),
              F('Doanh thu tư vấn tài chính', 128, 'tỷ đồng', 'Q3/2026', ('vnf1022',), ghi='Gấp hơn 21 lần cùng kỳ'),
              F('Doanh thu môi giới', 187, 'tỷ đồng', 'Q3/2026', ('vnf1022', 'bpl1021'), 'trung_binh', 'Giảm gần một nửa'),
              F('Lãi từ tài sản FVTPL', 294, 'tỷ đồng', 'Q3/2026', ('vnf1022',), ghi='−56,2%'),
              F('Lãi từ tài sản AFS', 200, 'tỷ đồng', 'Q3/2026', ('vnf1022',), 'trung_binh', 'Gần 200 tỷ, gấp hơn 3,4 lần'),
              F('Chi phí lãi vay', 385, 'tỷ đồng', 'Q3/2026', ('vnf1022',), ghi='Tăng hơn 100%; chi phí tài chính 452 tỷ, gấp 2,2 lần'),
              F('Lợi nhuận trước thuế', 519, 'tỷ đồng', 'Q3/2025', ('nda1025',), ghi='Nền so sánh'),
              F('Tổng doanh thu', 1191, 'tỷ đồng', 'Q2/2026', ('er0811',), ghi='+2%'),
              F('Lợi nhuận sau thuế', 251, 'tỷ đồng', 'Q2/2026', ('er0811',), ghi='+36%'),
              F('Tổng doanh thu', 2619, 'tỷ đồng', '6T/2026', ('er0811',), ghi='+28%'),
              F('Lợi nhuận trước thuế', 675, 'tỷ đồng', '6T/2026', ('er0811', 'bpl0721'), ghi='+19%; đạt khoảng 29% kế hoạch'),
              F('Lợi nhuận sau thuế', 591, 'tỷ đồng', '6T/2026', ('er0811', 'bpl0721'), ghi='+24%'),
              F('Tổng doanh thu', 5021, 'tỷ đồng', 'Năm 2025', ('bpl0306',), 'trung_binh', 'Gần 5.021 tỷ'),
              F('Lợi nhuận trước thuế', 1629, 'tỷ đồng', 'Năm 2025', ('er0126', 'bpl0306'), ghi='+50%'),
              F('Lợi nhuận sau thuế', 1342, 'tỷ đồng', 'Năm 2025', ('er0126',), ghi='+47%'),
              F('Kế hoạch lợi nhuận trước thuế', 2300, 'tỷ đồng', 'Năm 2026', ('nq0331', 'bpl0330'), ghi='+41%; kế hoạch tổng doanh thu 6.525 tỷ (+30%)')]
tc['can_doi'] = [F('Tổng tài sản', 40401, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='+khoảng 12% từ đầu năm'),
                 F('Vay ngắn hạn', 22709, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='+41,4% từ đầu năm'),
                 F('Tài sản AFS (giá thị trường)', 13618, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='Cao hơn giá gốc khoảng 1.044 tỷ'),
                 F('Tài sản FVTPL', 4237, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl1021'), ghi='+khoảng 89%'),
                 F('Đầu tư HTM', 821, 'tỷ đồng', '30/09/2026', ('bpl1021',), ghi='Tăng gấp đôi'),
                 F('Tiền', 3000, 'tỷ đồng', '30/09/2026', ('bpl1021',), 'trung_binh', 'Hơn 3.000 tỷ'),
                 F('Vốn điều lệ', 11522, 'tỷ đồng', '30/09/2026', ('vnf1022', 'bpl0306'), 'trung_binh', 'Hơn 11.522 tỷ'),
                 F('Tổng tài sản', 39727, 'tỷ đồng', '30/06/2026', ('er0811', 'bpl0721'), ghi='+10% từ đầu năm'),
                 F('Vốn chủ sở hữu', 17138, 'tỷ đồng', '30/06/2026', ('er0811',), ghi='−5% từ đầu năm'),
                 F('Vay ngắn hạn', 21704, 'tỷ đồng', '30/06/2026', ('er0811', 'bpl0721'), ghi='Toàn bộ ngắn hạn; khoảng 96% nợ phải trả'),
                 F('Tổng tài sản', 36006, 'tỷ đồng', '31/12/2025', ('er0126',), ghi='+35%'),
                 F('Vốn chủ sở hữu', 18010, 'tỷ đồng', '31/12/2025', ('er0126',), ghi='+39%'),
                 F('Vay', 16065, 'tỷ đồng', '31/12/2025', ('er0126',), ghi='Toàn bộ ngắn hạn')]
tc['tinh_ra'] = [dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNTT 9T/2026', gia_tri=47.9, don_vi='%', ky='9T/2026', nguon=['vnf1022', 'nq0331'], tin_cay='cao', cong_thuc='1.102 / 2.300'),
                 dict(chi_tieu='LNTT quý IV cần để đạt kế hoạch', gia_tri=1198, don_vi='tỷ đồng', ky='Q4/2026', nguon=['vnf1022', 'nq0331'], tin_cay='cao', cong_thuc='2.300 − 1.102 (báo chí ghi khoảng 1.199 tỷ)'),
                 dict(chi_tieu='Vay / Vốn chủ sở hữu', gia_tri=1.27, don_vi='lần', ky='30/06/2026', nguon=['er0811'], tin_cay='cao', cong_thuc='21.704 / 17.138'),
                 dict(chi_tieu='LNTT Q1+Q2+Q3/2026 (đối chiếu số 9T)', gia_tri=1102, don_vi='tỷ đồng', ky='9T/2026', nguon=['er0811', 'vnf1022'], tin_cay='cao', cong_thuc='404 + 271 + 427 = 1.102')]
h.d['no_vay'] = dict(chu_thich='Toàn bộ nợ vay là ngắn hạn, chủ yếu tài trợ cho vay ký quỹ; vay tăng 41% trong 9 tháng, có thêm khoản vay hợp vốn nước ngoài tín chấp tháng 06/2026.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC Q3/2026 do báo chí thuật lại và thông cáo kết quả kinh doanh của Vietcap.', nguon=['vnf1022', 'er0811'],
                dong=[['Vay ngắn hạn 30/09/2026', '22.709 tỷ (+41,4% từ đầu năm)', ['vnf1022', 'bpl1021']],
                      ['Vay ngắn hạn 30/06/2026', '21.704 tỷ, khoảng 96% nợ phải trả', ['er0811', 'bpl0721']],
                      ['Vay 31/12/2025', '16.065 tỷ, toàn bộ ngắn hạn', ['er0126']],
                      ['Vay hợp vốn tín chấp (06/2026)', '170 triệu USD (≈4.471 tỷ), có thể nâng lên 370 triệu USD', ['er0811', 'vnf1022']],
                      ['Chi phí lãi vay Q3/2026', '385 tỷ, tăng hơn 100%', ['vnf1022']]]),
    nguon_tp=['er0126', 'vnf1022'], chu_thich_tp='Không thấy trái phiếu đang lưu hành trong các nguồn đã đọc; thông cáo 2025 ghi toàn bộ nợ vay là ngắn hạn.', trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Chi phí lãi vay tăng nhanh', noi_dung='Vay ngắn hạn tăng hơn 40% trong 9 tháng; chi phí lãi vay quý III gấp đôi cùng kỳ, làm LNTT quý giảm 17,8% dù doanh thu cho vay tăng 50%.', nguon=['vnf1022', 'bpl1021']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Dòng tiền thuần từ hoạt động kinh doanh 9T/2026 âm hơn 6.185 tỷ, bù bằng hơn 6.063 tỷ từ hoạt động tài chính (chủ yếu đi vay).', nguon=['vnf1022']),
                 dict(muc='Cổ phiếu trong danh mục giảm giá', noi_dung='Tại 30/06/2026, khoản FPT tạm lỗ 212 tỷ và KDH tạm lỗ 187 tỷ trong danh mục AFS; lỗ ròng FVTPL quý II là 71 tỷ.', nguon=['bpl0721']),
                 dict(muc='Môi giới suy giảm', noi_dung='Doanh thu môi giới quý III giảm gần một nửa; thị phần HOSE khoảng 7,8%, xếp thứ 4.', nguon=['vnf1022', 'h24_1113']),
                 dict(muc='Áp lực kế hoạch năm', noi_dung='Sau 9 tháng mới đạt 47,9% kế hoạch LNTT; quý IV cần khoảng 1.199 tỷ, cao hơn mọi quý trong năm.', nguon=['vnf1022'])]
for a in (('2025-11', 'Ông Tô Hải thôi chức Tổng Giám đốc', 'quan_tri', ('bpl0330',)),
          ('2025-12', 'Phát hành riêng lẻ 127,5 triệu cổ phiếu giá 31.000 đồng; 850,1 triệu cổ phiếu lưu hành cuối 2025', 'von', ('er0126',)),
          ('2026-01-26', 'Công bố KQKD 2025: LNTT 1.629 tỷ, +50%', 'ket_qua', ('er0126',)),
          ('2026-02-02', 'ĐHĐCĐ bất thường thông qua phát hành cổ phiếu thưởng tỷ lệ 20:7 (hơn 297,5 triệu cổ phiếu)', 'von', ('nq0331', 'bpl0306')),
          ('2026-03', 'ĐHĐCĐ 2026: kế hoạch LNTT 2.300 tỷ, ESOP tối đa 4,6 triệu cổ phiếu giá 11.000 đồng, bầu HĐQT 7 người nhiệm kỳ 2026–2031', 'quan_tri', ('bpl0330', 'nq0331')),
          ('2026-04-23', 'Mua 9,28 triệu cổ phần Hadasa Holdings (Katinat, Phê La), gần 390 tỷ', 'dau_tu', ('vb0819',)),
          ('2026-05-04', 'Bà Trương Nguyễn Thiên Kim (vợ ông Tô Hải) bán hết 16,91 triệu cổ phiếu', 'co_dong', ('vne0826', 'dnse0514')),
          ('2026-05-08', 'Quỹ Bản Việt Discovery (VCAMDF) bán hết 135.000 cổ phiếu VCI', 'co_dong', ('dnse0514', 'bpl0514')),
          ('2026-06', 'Ký vay hợp vốn tín chấp 170 triệu USD, có thể nâng lên 370 triệu USD', 'von', ('er0811',)),
          ('2026-07', 'Cổ phiếu ESOP có hiệu lực; số cổ phiếu lưu hành lên 1.152,2 triệu', 'von', ('er0811',)),
          ('2026-08-24', 'Ông Tô Hải mua xong 31,05 triệu cổ phiếu, nâng sở hữu lên 17,83%', 'co_dong', ('vne0826',)),
          ('2026-10-08', 'VCAM bán hết 580.500 cổ phiếu VCI', 'co_dong', ('vne1012', 'bpl0910')),
          ('2026-10-22', 'KQKD 9 tháng: LNTT 1.102 tỷ, đạt 47,9% kế hoạch', 'ket_qua', ('vnf1022',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Chức vụ ông Tô Hải', cac_so=[('Thôi Tổng Giám đốc từ 11/2025; TGĐ là bà Tôn Minh Phương', 'Báo Pháp luật 30/03/2026', 'bpl0330'), ('Thành viên HĐQT kiêm Tổng Giám đốc', 'Báo Pháp luật 14/05 và 10/09/2026', 'bpl0910'), ('Thành viên HĐQT', 'VnEconomy 26/08/2026', 'vne0826')], ket_luan='Dùng thông tin tại ĐHĐCĐ 2026 và VnEconomy: ông Tô Hải là thành viên HĐQT; các bài sau có thể ghi chức danh cũ.'),
                    dict(chi_tieu='Tỷ lệ sở hữu ông Tô Hải sau 24/08/2026', cac_so=[('17,83% (205,3–205,4 triệu cp)', 'VnEconomy', 'vne0826'), ('17,84% (hơn 205,5 triệu cp)', 'Báo Pháp luật', 'bpl0910')], ket_luan='Lệch làm tròn; dùng 17,83%.'),
                    dict(chi_tieu='Doanh thu tư vấn Q3/2026', cac_so=[('128 tỷ, gấp hơn 21 lần', 'VietnamFinance', 'vnf1022'), ('hơn 130 tỷ, gấp 16 lần', 'Báo Pháp luật', 'bpl1021')], ket_luan='Chưa xác định số gốc; dùng 128 tỷ.'),
                    dict(chi_tieu='Doanh thu Q2/2026', cac_so=[('1.191 tỷ tổng doanh thu, +2%', 'Thông cáo Vietcap', 'er0811'), ('1.176 tỷ doanh thu hoạt động, đi ngang', 'Báo Pháp luật', 'bpl0721')], ket_luan='Khác phạm vi (tổng doanh thu gồm doanh thu tài chính).'),
                    dict(chi_tieu='Vốn điều lệ sau tăng vốn 2026', cac_so=[('11.476,35 tỷ (chỉ cổ phiếu thưởng)', 'Nghị quyết ĐHĐCĐ', 'nq0331'), ('hơn 11.522 tỷ (gồm ESOP)', 'Báo Pháp luật, VietnamFinance', 'bpl0306')], ket_luan='11.522 tỷ là sau cả cổ phiếu thưởng và ESOP.')]
h.d['chua_co'] = ['Vốn chủ sở hữu và tổng nợ phải trả tại 30/09/2026 (Báo Pháp luật chỉ ghi nợ phải trả gần 60% tổng nguồn vốn).', 'Danh tính và số cổ phiếu từng thành viên nhóm cổ đông gần 30%.',
                  'Danh sách cổ đông lớn chính thức mới nhất (báo cáo quản trị 2026).', 'Công ty con, công ty liên kết (nếu có); tỷ lệ sở hữu tại Hadasa Holdings.',
                  'Kết quả bầu HĐQT chính thức và ngày họp ĐHĐCĐ 2026 (nghị quyết đã đọc không nêu rõ).', 'Cổ tức 2025 đợt 2 (dự kiến 2,5%) đã chi trả hay chưa.', 'Tỷ lệ an toàn tài chính 2026.']
h.save()


# TEN: CTCP Hoàng Anh Gia Lai
# NGANH: Nông nghiệp (trái cây, cà phê, chăn nuôi)
# ---------- HAG
h = Ho('HAG', 'CTCP Hoàng Anh Gia Lai', 'hag.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126', 'Báo Pháp luật — Hoàng Anh Gia Lai (HAG) lãi 9 tháng vượt 2.400 tỷ đồng, chi phí phát triển vườn cà phê phình to', '01/11/2026', 'https://doanhnhan.baophapluat.vn/hoang-anh-gia-lai-hag-lai-9-thang-vuot-2-400-ty-dong-chi-phi-phat-trien-vuon-ca-phe-phinh-to.html')
h.src('inv1126', "The Investor — HAGL's nine-month profit doubles on $59 mln bond interest waiver", '03/11/2026', 'https://theinvestor.vn/hagls-nine-month-profit-doubles-on-59-mln-bond-interest-waiver-d20355.html')
h.src('vnb1126', 'VnBusiness — HAGL lãi nghìn tỷ, bầu Đức bắt đáy cổ phiếu vẫn tạm lỗ', '02/11/2026', 'https://vnbusiness.vn/hagl-lai-nghin-ty-bau-duc-bat-day-co-phieu-van-tam-lo.html')
h.src('dnse0726', 'DNSE — Hoàng Anh Gia Lai báo lãi nghìn tỷ sau cú đảo chiều hoạt động tài chính', '30/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/hoang-anh-gia-lai-bao-lai-nghin-ty-sau-cu-dao-chieu-hoat-dong-tai-chinh-35253958', 'Tổng hợp thị trường')
h.src('vnf0726', 'VietnamFinance — Doanh thu trái cây giảm 31%, HAGL của bầu Đức vẫn lãi gấp đôi nhờ được miễn lãi vay', '28/07/2026', 'https://vietnamfinance.vn/doanh-thu-trai-cay-giam-31-hagl-cua-bau-duc-van-lai-gap-doi-nho-duoc-mien-lai-vay-d148241.html')
h.src('bpl0626', 'Báo Pháp luật — Chủ tịch Đoàn Nguyên Đức nâng sở hữu tại HAG, lợi nhuận quý I/2026 đạt đỉnh kỷ lục', '23/06/2026', 'https://doanhnhan.baophapluat.vn/chu-tich-doan-nguyen-duc-nang-so-huu-tai-hoang-anh-gia-lai-hag-loi-nhuan-quy-i-2026-dat-dinh-ky-luc.html')
h.src('dnse0726b', 'DNSE — Chủ tịch Đoàn Nguyên Đức nâng sở hữu lên gần 326 triệu cổ phiếu HAG', '08/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/chu-tich-doan-nguyen-duc-nang-so-huu-len-gan-326-trieu-co-phieu-hag-35244257', 'Tổng hợp thị trường')
h.src('bpl0326', 'Báo Pháp luật — Hoàng Anh Gia Lai (HAG) đặt mục tiêu lãi sau thuế 2026 hơn 4.200 tỷ đồng', '28/03/2026', 'https://doanhnhan.baophapluat.vn/hoang-anh-gia-lai-hag-dat-muc-tieu-lai-sau-thue-2026-hon-4-200-ty-dong.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ 2026 Hoàng Anh Gia Lai (HAG): sắp IPO công ty con nghìn tỷ, dừng phát triển mảng bất động sản', '17/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-2026-hoang-anh-gia-lai-hag-sap-ipo-cong-ty-con-nghin-ty-dung-phat-trien-mang-bat-dong-san.html')
h.src('bpl0426b', 'Báo Pháp luật — Hoàng Anh Gia Lai (HAG) tất toán nợ trái phiếu trước hạn, được DATC miễn giảm hơn 1.500 tỷ đồng tiền lãi', '02/04/2026', 'https://doanhnhan.baophapluat.vn/hoang-anh-gia-lai-hag-tat-toan-no-trai-phieu-truoc-han-duoc-datc-mien-giam-hon-1-500-ty-dong-tien-lai.html')
h.src('dnse0426', 'DNSE — HAGL dự kiến phát hành 2.000 tỷ đồng trái phiếu', '24/04/2026', 'https://www.dnse.com.vn/senses/tin-tuc/hagl-du-kien-phat-hanh-2000-ty-dong-trai-phieu-35220313', 'Tổng hợp thị trường')
h.src('vne0526', 'VnEconomy — HAG phát hành thành công 2.000 tỷ đồng trái phiếu riêng lẻ', '03/05/2026', 'https://vneconomy.vn/hag-phat-hanh-thanh-cong-2000-ty-dong-trai-phieu-rieng-le.htm')
h.src('cafef1226', 'CafeF — HAGL huy động thành công 400 tỷ đồng trái phiếu', '01/12/2026', 'https://cafef.vn/hagl-huy-dong-thanh-cong-400-ty-dong-trai-phieu-188261201135600855.chn')
h.src('bpl1226', 'Báo Pháp luật — Hoàng Anh Gia Lai (HAG) huy động thành công 400 tỷ đồng trái phiếu', '01/12/2026', 'https://doanhnhan.baophapluat.vn/hoang-anh-gia-lai-hag-huy-dong-thanh-cong-400-ty-dong-trai-phieu.md')
h.src('inv0926', 'The Investor — HAGL Invest sets IPO price at $2.3 amid strong profits, thin cash', '16/09/2026', 'https://theinvestor.vn/hagl-invest-setsipo-price-at23-amid-strongprofits-thincash-d20018.html')
h.src('nqs0926', 'Người Quan sát — Bầu Đức mua cổ phiếu công ty nhà Hoàng Anh Gia Lai "cháy hàng" trong đợt IPO', '28/09/2026', 'https://nguoiquansat.vn/tin-loi-bau-duc-mua-co-phieu-cong-ty-nha-hoang-anh-gia-lai-chay-hang-trong-dot-ipo-318895.html')
h.src('bgl0825', 'Báo Gia Lai — Hung Thang Loi Gia Lai raises VND 1 trillion via bond issuance', '28/08/2025', 'https://en.baogialai.com.vn/hung-thang-loi-gia-lai-raises-vnd-1-trillion-via-bond-issuance-post21.html')
h.src('thcl0326', 'Thương hiệu & Công luận — HAGL bổ nhiệm Phó Tổng Giám đốc', '17/03/2026', 'https://thuonghieucongluan.com.vn/hagl-bo-nhiem-pho-tong-giam-doc-a309647.html')
h.src('tt0426', 'Tuổi Trẻ — Hé lộ tổng thu nhập năm 2025 của bầu Đức tại Hoàng Anh Gia Lai', '01/04/2026', 'https://tuoitre.vn/he-lo-tong-thu-nhap-nam-2025-cua-bau-duc-tai-hoang-anh-gia-lai-20260401211657915.htm')
h.src('ocbs0226', 'Chứng khoán OCB (OCBS) — Báo cáo phân tích lần đầu HAG (số liệu BCTC 2025)', '25/02/2026', 'https://ocbs.com.vn/upload/files/HAG%20B%C3%A1o%20c%C3%A1o%20l%E1%BA%A7n%20%C4%91%E1%BA%A7u%2031_03_2026.pdf', 'Công ty chứng khoán')

h.d['gioi_thieu'] = 'Tập đoàn nông nghiệp Gia Lai do ông Đoàn Nguyên Đức (bầu Đức) làm Chủ tịch, có vườn cây ở Việt Nam, Lào và Campuchia. Trái cây (chủ yếu chuối, sầu riêng) mang về khoảng 3/4 doanh thu; từ 2026 công ty dồn vốn trồng cà phê, mục tiêu 20.000 ha đến cuối 2028. Lợi nhuận 9 tháng 2026 tăng gần gấp đôi chủ yếu nhờ DATC miễn khoảng 1.535 tỷ đồng lãi trái phiếu khi tất toán lô HAGLBOND16.26.'
h.ent('hag', 'CTCP Hoàng Anh Gia Lai', 'holding', ma='HAG', san='HOSE', nganh='Nông nghiệp', ngan='HAGL', trungtam=True,
      mo_ta='Vốn điều lệ 12.675 tỷ đồng, 1.267.399.283 cổ phiếu (31/12/2025, theo OCBS).')
h.ent('dnd', 'Đoàn Nguyên Đức', 'ca_nhan', vai='Chủ tịch HĐQT; cổ đông lớn nhất')
h.ent('dhn', 'Đoàn Hoàng Nam', 'ca_nhan', vai='Con trai ông Đức', an_vai=True)
h.ent('dha', 'Đoàn Hoàng Anh', 'ca_nhan', vai='Con gái ông Đức', an_vai=True)
h.ent('nxt', 'Nguyễn Xuân Thắng', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('nct', 'Nguyễn Chí Thắng', 'ca_nhan', vai='Phó Tổng Giám đốc (từ 16/03/2026)', an_vai=True)
h.ent('datc', 'Công ty TNHH MTV Mua bán nợ Việt Nam (DATC, Bộ Tài chính)', 'nha_nuoc', ngan='DATC', vai='Trái chủ duy nhất lô HAGLBOND16.26 (đã tất toán)')
h.ent('ocb', 'Ngân hàng TMCP Phương Đông (OCB)', 'ngan_hang', ma='OCB', san='HOSE', ngan='OCB', vai='Chủ nợ lớn nhất; bảo lãnh trái phiếu HAG12601')
h.ent('tpb', 'Ngân hàng TMCP Tiên Phong (TPBank)', 'ngan_hang', ma='TPB', san='HOSE', ngan='TPBank', vai='Bảo lãnh trái phiếu HAGL12602; cho vay ngắn hạn')
h.ent('hgi', 'CTCP Đầu tư Quốc tế Hoàng Anh Gia Lai (HAGL Invest, HGI)', 'cong_ty', ngan='HAGL Invest (HGI)',
      mo_ta='Tiền thân là Công ty TNHH Hùng Thắng Lợi Gia Lai; trồng chuối, sầu riêng, dâu tằm, mắc ca, cà phê trên 7.932 ha ở Lào. Vốn điều lệ 1.685 tỷ đồng; IPO 18,8 triệu cổ phiếu giá 60.600 đồng (09/2026).')
for i, t, n in (('cngl', 'CTCP Chăn nuôi Gia Lai', 'Chăn nuôi Gia Lai'),
                ('lopang', 'CTCP Gia súc Lơ Pang', 'Gia súc Lơ Pang'),
                ('leme', 'CTCP Lê Me', 'Lê Me'),
                ('traba', 'CTCP Chế biến Thức ăn Gia súc Trà Bá', 'Thức ăn gia súc Trà Bá'),
                ('mangyang', 'CTCP Nông nghiệp Mang Yang', 'Nông nghiệp Mang Yang'),
                ('phuquy', 'CTCP Nông nghiệp Phú Quý Gia Lai', 'Phú Quý Gia Lai'),
                ('catam', 'CTCP Thủy sản Cá tầm Bolaven', 'Cá tầm Bolaven'),
                ('daithang', 'Công ty TNHH Phát triển Nông nghiệp Đại Thắng (Lào)', 'Đại Thắng (Lào)'),
                ('bolaven', 'Công ty TNHH Nông nghiệp Công nghệ cao Bolaven', 'Bolaven CNC'),
                ('thethao', 'CTCP Thể thao LPBank Hoàng Anh Gia Lai', 'CLB bóng đá LPBank HAGL'),
                ('vientiane', 'Công ty TNHH HAGL Vientiane', 'HAGL Vientiane'),
                ('hra', 'Công ty TNHH Xây dựng và Kinh doanh Hạ tầng kỹ thuật HRA', 'HRA (mới lập 2026)'),
                ('stungtreng', 'CTCP Phát triển Nông nghiệp Stung Treng (Campuchia)', 'Stung Treng'),
                ('savan', 'CTCP Đầu tư Savannakhet (Lào)', 'Savannakhet')):
    h.ent(i, t, 'cong_ty', ngan=n)

# Cổ đông
h.rel('dnd', 'hag', 'so_huu', 25.72, '07/07/2026', ('dnse0726b', 'vnb1126'), ghi='Gần 326 triệu cổ phiếu sau khi mua 4 triệu cổ phiếu (29/06–07/07/2026). Từ 03 đến 07/2026 mua năm đợt, tổng 21 triệu cổ phiếu, giá vốn ước hơn 300 tỷ.')
h.rel('dhn', 'hag', 'so_huu', 4.1, '07/07/2026', ('dnse0726b', 'bpl0626'), ghi='52 triệu cổ phiếu.')
h.rel('dha', 'hag', 'so_huu', 1.03, '07/07/2026', ('dnse0726b', 'bpl0626'), ghi='13 triệu cổ phiếu.')
h.rel('dhn', 'dnd', 'gia_dinh', ngay='07/2026', src=('dnse0726b',), ghi='Con trai.')
h.rel('dha', 'dnd', 'gia_dinh', ngay='07/2026', src=('dnse0726b',), ghi='Con gái.')
# Lãnh đạo
h.rel('dnd', 'hag', 'lanh_dao', ngay='17/04/2026', src=('bpl0426', 'tt0426'), chuc='Chủ tịch HĐQT')
h.rel('nxt', 'hag', 'lanh_dao', ngay='01/04/2026', src=('tt0426',), chuc='Tổng Giám đốc', ghi='Theo thu nhập năm 2025 công bố 04/2026 (gần 1,33 tỷ đồng).')
h.rel('nct', 'hag', 'lanh_dao', ngay='16/03/2026', src=('thcl0326',), chuc='Phó Tổng Giám đốc', ghi='Sinh năm 1975, HĐQT bổ nhiệm.')
# Chủ nợ, bảo lãnh
h.rel('ocb', 'hag', 'bao_dam', ngay='29/04/2026', src=('vne0526', 'dnse0426'), ghi='Bảo lãnh thanh toán 2.135 tỷ đồng cho lô HAG12601 (gốc 2.000 tỷ + tối đa 135 tỷ lãi kỳ đầu).')
h.rel('ocb', 'hag', 'kinh_doanh', ngay='30/06/2026', src=('vnf0726',), ghi='OCB và Chứng khoán OCB (OCBS) là chủ nợ lớn nhất: 6.034 tỷ đồng, khoảng 70% dư nợ (gồm trái phiếu). OCBS thu xếp các lô trái phiếu.', tin='trung_binh')
h.rel('tpb', 'hag', 'bao_dam', ngay='26/11/2026', src=('cafef1226', 'bpl1226'), ghi='Bảo lãnh gốc 400 tỷ, lãi trong hạn và lãi chậm trả của lô HAGL12602.')
h.rel('datc', 'hag', 'kinh_doanh', ngay='30/03/2026', src=('bpl0426b', 'inv1126', 'bpl0326'), ghi='Trái chủ duy nhất HAGLBOND16.26; tất toán 26/03/2026 và miễn giảm hơn 1.500 tỷ tiền lãi.')
# Công ty con (tỷ lệ lợi ích của HAG cuối 2025 theo OCBS, trừ ghi chú khác)
O = ('ocbs0226',)
h.rel('hag', 'hgi', 'so_huu', 84.43, '09/2026', ('inv0926', 'ocbs0226'), 'trung_binh', 'Cuối 2025 là 93,14% (OCBS ghi 93,13%); giảm còn 84,43% sau khi HAG bán 14,68 triệu cổ phiếu trước IPO. Tỷ lệ sau đợt IPO 18,8 triệu cổ phiếu (09/2026) chưa có số; ĐHĐCĐ 04/2026 nêu HAG sẽ giữ khoảng 75%.')
h.rel('hag', 'cngl', 'so_huu', 97.96, '31/12/2025', O)
h.rel('hag', 'lopang', 'so_huu', 86.5, '31/12/2025', O)
h.rel('hag', 'leme', 'so_huu', 99.64, '31/12/2025', O)
h.rel('hag', 'traba', 'so_huu', 98.64, '31/12/2025', O)
h.rel('hag', 'mangyang', 'so_huu', 95.58, '31/12/2025', O)
h.rel('hag', 'phuquy', 'so_huu', 92.2, '31/12/2025', O)
h.rel('hag', 'catam', 'so_huu', 85.48, '31/12/2025', O)
h.rel('hag', 'daithang', 'so_huu', 93.13, '31/12/2025', O, ghi='Tỷ lệ lợi ích trùng với HGI; nguồn không nêu nắm trực tiếp hay qua HGI.')
h.rel('hag', 'bolaven', 'so_huu', 93.13, '31/12/2025', O, ghi='Tỷ lệ lợi ích trùng với HGI; nguồn không nêu nắm trực tiếp hay qua HGI.')
h.rel('hag', 'thethao', 'so_huu', 98.43, '31/12/2025', O)
h.rel('hag', 'vientiane', 'so_huu', 100, '31/12/2025', O)
h.rel('hag', 'hra', 'so_huu', 100, '01/12/2026', ('cafef1226', 'bpl1226'), ghi='Vốn điều lệ 60 tỷ đồng góp bằng tiền; trụ sở xã Hra, Gia Lai.')
h.rel('hag', 'stungtreng', 'gop_von', None, '29/04/2026', ('vne0526', 'dnse0426'), 'trung_binh', 'Hợp tác kinh doanh trồng cà phê; dự kiến rót 670 tỷ từ lô HAG12601. Nguồn không nêu tỷ lệ sở hữu.')
h.rel('hag', 'savan', 'gop_von', None, '29/04/2026', ('vne0526', 'dnse0426'), 'trung_binh', 'Hợp tác kinh doanh trồng cà phê; dự kiến rót 760 tỷ từ lô HAG12601. Nguồn không nêu tỷ lệ sở hữu.')
h.d['kiem_soat'] = dict(nhom=['dnd', 'dhn', 'dha'], ten_nhom='Gia đình ông Đoàn Nguyên Đức', chu_thich_co_dong='Sau giao dịch 29/06–07/07/2026.', nguon_co_dong=['dnse0726b'],
    ghi_chu='Ông Đức 25,72% cùng hai con (4,1% và 1,03%) nắm tổng 391,46 triệu cổ phiếu, 30,89% vốn. Ông Đức giữ ghế Chủ tịch HĐQT. Các nguồn đã đọc không nêu cổ đông lớn ngoài nhóm gia đình.', nguon=['dnse0726b', 'bpl0626'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('LNST thuộc cổ đông công ty mẹ', 2430, 'tỷ đồng', '9T/2026', ('inv1126',), 'trung_binh', '"Khoảng"; +95%; gồm khoảng 1.535 tỷ lãi trái phiếu được miễn'),
               F('Lợi nhuận sau thuế hợp nhất', 2674, 'tỷ đồng', '9T/2026', ('vnb1126', 'inv1126'), 'trung_binh', '"Hơn 2.674 tỷ"; gấp đôi cùng kỳ (1.312 tỷ)'),
               F('Tổng tài sản', 29380, 'tỷ đồng', '30/09/2026', ('inv1126', 'bpl1126'), ghi='+11% từ đầu năm'),
               F('Nợ vay', 8724, 'tỷ đồng', '30/09/2026', ('vnb1126', 'inv1126'), 'trung_binh', '"Khoảng"; ngắn hạn 5.470, dài hạn 3.250')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=1784, nguon=['bpl0626'], ghi='+29%'),
             dict(ky='Q2/2026', gia_tri=1923, nguon=['dnse0726', 'vnf0726'], ghi='−17,4%; VietnamFinance ghi 1.926'),
             dict(ky='Q3/2026', gia_tri=1910, nguon=['inv1126', 'bpl1126'], ghi='"Khoảng"; +1%', tin_cay='trung_binh')]
tc['kqkd'] = [F('Doanh thu thuần', 1910, 'tỷ đồng', 'Q3/2026', ('inv1126', 'bpl1126'), 'trung_binh', '"Khoảng 1,91 nghìn tỷ"; gần đi ngang (cùng kỳ 1.895)'),
              F('Doanh thu trái cây', 1460, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'inv1126'), 'trung_binh', '"Hơn"; khoảng 77% doanh thu'),
              F('Doanh thu hàng hóa', 401, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='−6%'),
              F('Doanh thu vật nuôi (heo, cá)', 35.41, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='−10%'),
              F('Lợi nhuận gộp', 871, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'inv1126'), ghi='+14%; biên gộp gần 46% (cùng kỳ 40%)'),
              F('Chi phí tài chính', 251, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'vnb1126'), ghi='+26%, chủ yếu lãi vay'),
              F('Lỗ khác', 78, 'tỷ đồng', 'Q3/2026', ('bpl1126',)),
              F('Lợi nhuận sau thuế hợp nhất', 470, 'tỷ đồng', 'Q3/2026', ('inv1126',), 'trung_binh', '"Khoảng"; +9% (cùng kỳ 432)'),
              F('LNST thuộc cổ đông công ty mẹ', 406, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'inv1126'), ghi='−2% (cùng kỳ 416)'),
              F('Doanh thu thuần', 1923, 'tỷ đồng', 'Q2/2026', ('dnse0726',), ghi='−17,4% (cùng kỳ 2.327)'),
              F('Doanh thu trái cây', 1381, 'tỷ đồng', 'Q2/2026', ('vnf0726',), ghi='−31%'),
              F('Lợi nhuận gộp', 652, 'tỷ đồng', 'Q2/2026', ('dnse0726', 'vnf0726'), ghi='−26,5%; biên gộp 33,9%'),
              F('Lãi trái phiếu được miễn giảm (ghi giảm chi phí tài chính)', 784, 'tỷ đồng', 'Q2/2026', ('vnf0726',), 'trung_binh', '"Hơn 784 tỷ"; kết quả tài chính quý dương 560,4 tỷ'),
              F('Lợi nhuận sau thuế hợp nhất', 1126, 'tỷ đồng', 'Q2/2026', ('dnse0726', 'vnf0726'), ghi='+116,8% (cùng kỳ 519,3)'),
              F('LNST thuộc cổ đông công ty mẹ', 995, 'tỷ đồng', 'Q2/2026', ('dnse0726',), 'trung_binh', '"Gần 995 tỷ"; hơn gấp đôi'),
              F('Doanh thu thuần', 1784, 'tỷ đồng', 'Q1/2026', ('bpl0626',), ghi='+29%'),
              F('Lợi nhuận gộp', 626, 'tỷ đồng', 'Q1/2026', ('bpl0626',), ghi='+11%'),
              F('Lợi nhuận sau thuế', 1173, 'tỷ đồng', 'Q1/2026', ('bpl0626',), ghi='+225%; cao nhất lịch sử; đối tác miễn tới 750 tỷ lãi vay'),
              F('Doanh thu thuần', 3707, 'tỷ đồng', '6T/2026', ('dnse0726',), ghi='Gần đi ngang; VietnamFinance ghi 3.732'),
              F('Lợi nhuận sau thuế hợp nhất', 2298, 'tỷ đồng', '6T/2026', ('vnf0726', 'dnse0726'), ghi='+161%; 55% kế hoạch'),
              F('Thu nhập khác (9T)', 1552, 'tỷ đồng', '9T/2026', ('vnb1126',), 'trung_binh', '"Hơn"; gồm hơn 1.534 tỷ lãi trái phiếu được miễn'),
              F('Doanh thu thuần', 4950, 'tỷ đồng', '9T/2026', ('bpl1126', 'inv1126', 'vnb1126'), 'trung_binh', '"Gần 4.950 tỷ", −12%; không khớp tổng ba quý, xem đối chiếu'),
              F('Lợi nhuận sau thuế hợp nhất', 2674, 'tỷ đồng', '9T/2026', ('vnb1126',), 'trung_binh', '"Hơn"; +104%'),
              F('LNST thuộc cổ đông công ty mẹ', 2430, 'tỷ đồng', '9T/2026', ('inv1126', 'bpl1126'), 'trung_binh', '+95% (cùng kỳ 1.250)'),
              F('Doanh thu kế hoạch', 8624, 'tỷ đồng', 'Năm 2026', ('bpl0326', 'dnse0726')),
              F('LNST kế hoạch', 4202, 'tỷ đồng', 'Năm 2026', ('bpl0326', 'dnse0726'), ghi='Gần gấp đôi 2025'),
              F('Doanh thu thuần', 7432, 'tỷ đồng', 'Năm 2025', ('ocbs0226', 'tt0426'), ghi='+28,5%'),
              F('Lợi nhuận trước thuế', 2202, 'tỷ đồng', 'Năm 2025', ('ocbs0226',)),
              F('Lợi nhuận sau thuế', 2240, 'tỷ đồng', 'Năm 2025', ('ocbs0226', 'tt0426')),
              F('LNST thuộc cổ đông công ty mẹ', 2123, 'tỷ đồng', 'Năm 2025', ('ocbs0226',), ghi='+110%')]
tc['can_doi'] = [F('Tổng tài sản', 29380, 'tỷ đồng', '30/09/2026', ('inv1126', 'bpl1126'), ghi='Báo Pháp luật ghi "gần 29.400 tỷ"'),
                 F('Tài sản ngắn hạn', 8200, 'tỷ đồng', '30/09/2026', ('bpl1126',), 'trung_binh', '"Gần"'),
                 F('Tiền và tiền gửi ngân hàng', 1630, 'tỷ đồng', '30/09/2026', ('inv1126',), 'trung_binh', '"Khoảng"; trong đó hơn 1.100 tỷ gửi OCB từ tiền IPO của HGI'),
                 F('Chi phí xây dựng cơ bản dở dang', 10525, 'tỷ đồng', '30/09/2026', ('vnb1126', 'bpl1126'), 'trung_binh', '"Hơn"; +25%, 36% tổng tài sản; vườn cây ăn quả hơn 5.660, cà phê gần 3.920 (gấp 2,2 lần)'),
                 F('Tài sản sinh học', 674, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='Ngắn hạn 507, dài hạn 167', cach='507 + 167'),
                 F('Nợ phải trả', 11800, 'tỷ đồng', '30/09/2026', ('bpl1126', 'vnb1126'), 'trung_binh', '"Gần"; giảm nhẹ từ đầu năm'),
                 F('Vay ngắn hạn', 5470, 'tỷ đồng', '30/09/2026', ('inv1126', 'bpl1126'), ghi='−15%, chủ yếu OCB và TPBank'),
                 F('Vay dài hạn', 3250, 'tỷ đồng', '30/09/2026', ('inv1126', 'bpl1126'), ghi='Gấp 2,3 lần do lô trái phiếu 2.000 tỷ'),
                 F('Tổng tài sản', 28265, 'tỷ đồng', '30/06/2026', ('dnse0726',)),
                 F('Tiền và tương đương tiền', 1243, 'tỷ đồng', '30/06/2026', ('dnse0726',), ghi='+83%'),
                 F('Đầu tư tài chính ngắn hạn', 3963, 'tỷ đồng', '30/06/2026', ('dnse0726',), ghi='Nắm giữ đến đáo hạn 1.898'),
                 F('Hàng tồn kho', 222, 'tỷ đồng', '30/06/2026', ('dnse0726',)),
                 F('Nợ phải trả', 10922, 'tỷ đồng', '30/06/2026', ('dnse0726',), ghi='Đầu năm 12.199'),
                 F('Vốn chủ sở hữu', 17344, 'tỷ đồng', '30/06/2026', ('dnse0726',), ghi='+3.161 tỷ từ đầu năm'),
                 F('Lợi nhuận sau thuế chưa phân phối', 3775, 'tỷ đồng', '30/06/2026', ('dnse0726',), ghi='Đầu năm 1.393'),
                 F('Tổng tài sản', 26382, 'tỷ đồng', '31/12/2025', ('ocbs0226',)),
                 F('Vốn chủ sở hữu', 14183, 'tỷ đồng', '31/12/2025', ('ocbs0226',), ghi='Gồm 971 tỷ lợi ích cổ đông không kiểm soát'),
                 F('Nợ ngắn hạn vượt tài sản ngắn hạn', 1827.8, 'tỷ đồng', '31/12/2025', ('ocbs0226',))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', cong_thuc='29.380 − 11.800', ket_qua=17580, don_vi='tỷ đồng', ky='30/09/2026', nguon=['inv1126', 'bpl1126'], tin_cay='trung_binh'),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu', cong_thuc='8.724 / 17.580', ket_qua=0.5, don_vi='lần', ky='30/09/2026', nguon=['vnb1126', 'inv1126'], tin_cay='trung_binh'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST', cong_thuc='2.674 / 4.202', ket_qua=63.6, don_vi='%', ky='9T/2026', nguon=['vnb1126', 'bpl0326'], tin_cay='trung_binh'),
                 dict(chi_tieu='LNST cổ đông mẹ Q1/2026 suy ra', cong_thuc='2.430 − 995 − 406', ket_qua=1029, don_vi='tỷ đồng', ky='Q1/2026', nguon=['inv1126', 'dnse0726'], tin_cay='trung_binh'),
                 dict(chi_tieu='Tổng doanh thu ba quý', cong_thuc='1.784 + 1.923 + 1.910', ket_qua=5617, don_vi='tỷ đồng', ky='9T/2026', nguon=['bpl0626', 'dnse0726', 'inv1126'], tin_cay='trung_binh')]
h.d['hoat_dong'] = [F('Diện tích cà phê đã trồng', 10000, 'ha', '17/11/2026', ('cafef1226',), ghi='Mục tiêu 20.000 ha ở Việt Nam, Lào, Campuchia đến 2028'),
                    F('Kế hoạch trồng mới cà phê', 7000, 'ha', 'Năm 2026', ('bpl0326', 'inv1126'), ghi='Cùng 1.000 ha dâu tằm, 700 ha sầu riêng; vốn khoảng 5.300 tỷ'),
                    F('Nhu cầu vốn vùng cà phê', 14220, 'tỷ đồng', '2026–2028', ('bpl1226',), 'trung_binh', '"Ước khoảng"; 2027 dự kiến 3.050 tỷ cho 5.000 ha'),
                    F('Diện tích được chứng nhận Rainforest Alliance', 2088, 'ha', '24/09/2026', ('bpl1226',), ghi='Hiệu lực đến 23/09/2029'),
                    F('Diện tích vườn cây của HGI tại Lào', 7932, 'ha', '09/2026', ('inv0926',)),
                    F('LNST của HGI', 716, 'tỷ đồng', '6T/2026', ('inv0926',), ghi='Kế hoạch 2026: 1.815 tỷ'),
                    F('Tiền thu từ IPO HGI', 1139, 'tỷ đồng', '09/2026', ('nqs0926',), 'trung_binh', '"Khoảng"; 18,8 triệu cổ phiếu × 60.600 đồng, bán hết 100%')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Sau khi tất toán lô HAGLBOND16.26 với DATC (03/2026), HAG chuyển sang vay OCB, TPBank và phát hành trái phiếu có ngân hàng bảo lãnh để trồng cà phê; nợ vay gần như đứng yên từ quý II.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do báo chí thuật lại.', nguon=['inv1126', 'bpl1126', 'vnb1126'],
        dong=[['Tổng nợ vay', 'khoảng 8.724 tỷ (+33 tỷ so với 30/06)', ['vnb1126', 'inv1126'], 'trung_binh', False],
              ['Vay ngắn hạn', '5.470 tỷ (−15% từ đầu năm; chủ yếu OCB, TPBank)', ['inv1126', 'bpl1126'], 'cao', False],
              ['Vay dài hạn', '3.250 tỷ (gấp 2,3 lần)', ['inv1126', 'bpl1126'], 'cao', False],
              ['Vay ngân hàng', '5.610 tỷ', ['inv1126'], 'cao', False],
              ['Trái phiếu đang lưu hành', '2.960 tỷ (hai lô, đáo hạn 08/2028 và 04/2029)', ['inv1126'], 'cao', False],
              ['Dư nợ OCB và OCBS, 30/06/2026', '6.034 tỷ, khoảng 70% dư nợ (gồm trái phiếu)', ['vnf0726'], 'trung_binh', True],
              ['Nợ vay 31/12/2025', '7.902 tỷ (ngắn hạn 6.472; dài hạn 1.430)', ['ocbs0226'], 'cao', False]],
        ghi='Sau ngày 30/09/2026 phát hành thêm lô HAGL12602 400 tỷ (26/11/2026).'),
    chu_thich_tp='Các lô do nhóm HAG phát hành hoặc tất toán từ 2025. Lô HTL12501 do công ty con Hùng Thắng Lợi Gia Lai (nay là HGI) phát hành.', nguon_tp=['vne0526', 'cafef1226', 'bgl0825', 'bpl0426b'],
    trai_phieu=[dict(ma='HAG12601', loai='Riêng lẻ, 20.000 trái phiếu mệnh giá 100 triệu', quy_mo=2000, lai='Cố định kết hợp thả nổi (nguồn không nêu mức)', dao_han='29/04/2029', bao_dam='OCB bảo lãnh thanh toán 2.135 tỷ', trang_thai='Đang lưu hành; phát hành 29/04/2026, kỳ hạn 36 tháng; vốn góp hợp tác trồng cà phê qua bốn công ty', nguon=['vne0526', 'dnse0426']),
                dict(ma='HAGL12602', loai='Riêng lẻ, 4.000 trái phiếu mệnh giá 100 triệu', quy_mo=400, lai='11,2%/năm (cố định kết hợp thả nổi)', dao_han='26/11/2030', bao_dam='TPBank bảo lãnh gốc, lãi và lãi chậm trả', trang_thai='Đang lưu hành; phát hành 26/11/2026, kỳ hạn 48 tháng', nguon=['cafef1226', 'bpl1226']),
                dict(ma='HTL12501', loai='Riêng lẻ, 10.000 trái phiếu (phát hành bởi Hùng Thắng Lợi Gia Lai, nay HGI)', quy_mo=1000, lai='10,5%/năm cố định', dao_han='08/08/2028', bao_dam='Có bảo lãnh thanh toán (nguồn không nêu bên bảo lãnh)', trang_thai='Đang lưu hành theo nguồn 2025; OCBS lưu ký', nguon=['bgl0825']),
                dict(ma='HAGLBOND16.26', loai='Trái phiếu tái cấu trúc, trái chủ duy nhất DATC', quy_mo=1099, lai='chưa có số', dao_han='30/12/2026 (rút về 26/03/2026)', bao_dam='chưa có số', trang_thai='Đã tất toán 26/03/2026; DATC miễn giảm khoảng 1.534,5 tỷ tiền lãi (nghị quyết 30/03/2026)', nguon=['bpl0426b', 'ocbs0226', 'bpl0326'])])
h.d['rui_ro'] = [dict(muc='Lợi nhuận 2026 dựa vào khoản một lần', noi_dung='Khoảng 1.535 tỷ lãi trái phiếu được DATC miễn chiếm phần lớn mức tăng LNST 9 tháng; riêng quý III không còn khoản này và LNST cổ đông mẹ giảm 2%.', nguon=['inv1126', 'bpl1126']),
                 dict(muc='Nhu cầu vốn lớn cho cà phê', noi_dung='Chi phí xây dựng dở dang hơn 10.500 tỷ (36% tổng tài sản); vùng cà phê 2026–2028 cần khoảng 14.220 tỷ, chưa tạo dòng tiền ngay.', nguon=['bpl1126', 'bpl1226', 'ocbs0226']),
                 dict(muc='Phụ thuộc một nhóm chủ nợ', noi_dung='OCB và OCBS chiếm khoảng 70% dư nợ (30/06/2026); các lô trái phiếu mới đều cần ngân hàng bảo lãnh.', nguon=['vnf0726', 'vne0526', 'cafef1226']),
                 dict(muc='Rủi ro nông nghiệp và giá bán', noi_dung='Thời tiết, dịch bệnh, đứt gãy chuỗi cung ứng và giá nông sản giảm có thể làm giảm EBITDA; doanh thu trái cây quý II giảm 31%.', nguon=['ocbs0226', 'vnf0726']),
                 dict(muc='Thanh khoản ngắn hạn', noi_dung='Cuối 2025 nợ ngắn hạn vượt tài sản ngắn hạn khoảng 1.828 tỷ đồng.', nguon=['ocbs0226'])]
for a in (('2025-08', 'Công ty con Hùng Thắng Lợi Gia Lai phát hành lô HTL12501 1.000 tỷ, lãi 10,5%', 'no_vay', ('bgl0825',)),
          ('2026-03-16', 'Bổ nhiệm ông Nguyễn Chí Thắng làm Phó Tổng Giám đốc', 'quan_tri', ('thcl0326',)),
          ('2026-03-26', 'Tất toán trước hạn lô HAGLBOND16.26 với DATC', 'no_vay', ('bpl0426b',)),
          ('2026-03-30', 'DATC ra nghị quyết miễn giảm hơn 1.500 tỷ tiền lãi trái phiếu', 'no_vay', ('bpl0426b', 'inv1126')),
          ('2026-04-17', 'ĐHĐCĐ 2026: kế hoạch doanh thu 8.624 tỷ, LNST 4.202 tỷ; dự kiến IPO HGI; dừng phát triển bất động sản sau dự án chung cư cuối cùng', 'quan_tri', ('bpl0426', 'bpl0326')),
          ('2026-04-29', 'Phát hành lô HAG12601 2.000 tỷ, OCB bảo lãnh', 'no_vay', ('vne0526',)),
          ('2026-07-07', 'Ông Đoàn Nguyên Đức mua xong 4 triệu cổ phiếu, nâng sở hữu lên 25,72%', 'co_dong', ('dnse0726b',)),
          ('2026-09-16', 'HGI chốt giá IPO 60.600 đồng/cổ phiếu', 'von', ('inv0926',)),
          ('2026-09-28', 'IPO HGI bán hết 18,8 triệu cổ phiếu, thu khoảng 1.139 tỷ', 'von', ('nqs0926',)),
          ('2026-11-01', 'KQKD 9 tháng: LNST cổ đông mẹ khoảng 2.430 tỷ, +95%', 'ket_qua', ('bpl1126', 'inv1126')),
          ('2026-11-26', 'Phát hành lô HAGL12602 400 tỷ, lãi 11,2%, TPBank bảo lãnh', 'no_vay', ('cafef1226', 'bpl1226')),
          ('2026-12-01', 'Lập Công ty TNHH Xây dựng và Kinh doanh Hạ tầng kỹ thuật HRA, vốn 60 tỷ, sở hữu 100%', 'dau_tu', ('cafef1226', 'bpl1226'))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Doanh thu thuần 9T/2026', cac_so=[('gần 4.950 tỷ, −12%', 'Báo Pháp luật, The Investor, VnBusiness', 'bpl1126'), ('1.784 (Q1)', 'Báo Pháp luật 23/06', 'bpl0626'), ('1.923 (Q2), 6T 3.707', 'DNSE', 'dnse0726'), ('khoảng 1.910 (Q3)', 'The Investor', 'inv1126')],
                         ket_luan='Cộng ba quý được khoảng 5.617 tỷ, gần bằng 9T/2025 (hơn 5.600 tỷ), không khớp mức 4.950 tỷ giảm 12% mà ba báo cùng nêu. Chưa có BCTC gốc để xác định; biểu đồ quý dùng số từng quý.'),
                    dict(chi_tieu='LNST hợp nhất 9T/2026', cac_so=[('hơn 2.674 tỷ', 'VnBusiness', 'vnb1126'), ('2,67 nghìn tỷ', 'The Investor', 'inv1126'), ('1.173 + 1.126 + khoảng 470 = 2.769', 'Báo Pháp luật Q1, DNSE Q2, The Investor Q3', 'bpl0626')],
                         ket_luan='Lệch khoảng 95 tỷ; có thể số Q1 do báo nêu khác số trong BCTC. Dùng 2.674 tỷ cho lũy kế.'),
                    dict(chi_tieu='Doanh thu và nợ vay quý II/2026', cac_so=[('Doanh thu 1.923; 6T 3.707', 'DNSE', 'dnse0726'), ('Doanh thu 1.926; 6T 3.732', 'VietnamFinance', 'vnf0726'), ('Nợ phải trả 10.922', 'DNSE', 'dnse0726'), ('"Tổng dư nợ vay" 10.922', 'VietnamFinance', 'vnf0726')],
                         ket_luan='10.922 tỷ là tổng nợ phải trả; VietnamFinance gọi nhầm là dư nợ vay (vay ngắn + dài hạn chỉ khoảng 8.654 tỷ). Doanh thu lệch nhỏ, dùng số DNSE.'),
                    dict(chi_tieu='Lô HAGLBOND16.26 và nghị quyết DATC', cac_so=[('dư nợ 1.099 tỷ', 'Báo Pháp luật 28/03; OCBS', 'bpl0326'), ('gốc phải trả 819 tỷ + 60 tỷ lãi', 'Báo Pháp luật 02/04', 'bpl0426b'), ('Nghị quyết 107/NQ-HĐTV', 'Báo Pháp luật 02/04', 'bpl0426b'), ('Nghị quyết 07/NQ-HDTV', 'The Investor', 'inv1126')],
                         ket_luan='Chênh giữa dư nợ 1.099 tỷ và 819 tỷ gốc thanh toán chưa được giải thích; số hiệu nghị quyết lệch giữa hai nguồn.'),
                    dict(chi_tieu='Tỷ lệ HAG sở hữu Hùng Thắng Lợi / HGI', cac_so=[('98,77% (vốn 1.285 tỷ)', 'Báo Gia Lai 08/2025', 'bgl0825'), ('93,14% cuối 2025; 84,43% trước IPO', 'The Investor', 'inv0926'), ('93,13%', 'OCBS', 'ocbs0226')],
                         ket_luan='Khác thời điểm: tỷ lệ giảm dần khi chuyển thành công ty cổ phần (vốn 1.685 tỷ) và HAG bán bớt trước IPO.')]
h.d['chua_co'] = ['Danh sách cổ đông lớn đầy đủ (ngoài gia đình ông Đức); biểu đồ cổ đông trong báo cáo OCBS có một cổ đông 5,96% nhưng không rõ tên ứng với tỷ lệ.',
                  'Tỷ lệ HAG nắm HGI sau IPO 09/2026 và ngày niêm yết HGI.',
                  'Lợi nhuận trước thuế từng quý 2026.',
                  'Vốn chủ sở hữu và hàng tồn kho 30/09/2026 công bố trực tiếp (đang tự tính vốn chủ khoảng 17.580 tỷ).',
                  'Lãi suất lô HAG12601.',
                  'Danh sách HĐQT, Ban kiểm soát nhiệm kỳ hiện tại đầy đủ.',
                  'Ngày họp ĐHĐCĐ 2026 chính xác (báo đăng 17/04/2026; thông báo dự kiến 17/04).']
h.save()


# TEN: Tổng Công ty Viglacera – CTCP
# NGANH: Bất động sản khu công nghiệp, vật liệu xây dựng
# ---------- VGC
h = Ho('VGC', 'Tổng Công ty Viglacera – CTCP', 'vgc.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1025', 'Báo Pháp luật — Viglacera (VGC) lãi quý III tăng gấp 5,2 lần, mảng kính và gương chuyển từ lỗ sang lãi', '25/10/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-lai-quy-iii-tang-gap-5-2-lan-mang-kinh-va-guong-chuyen-tu-lo-sang-lai.html')
h.src('zn1024', 'Znews — Viglacera lãi đột biến', '24/10/2026', 'https://znews.vn/viglacera-lai-dot-bien-post1691719.html')
h.src('vb1024', 'Việt Báo (theo VietTimes) — Cho thuê khu công nghiệp bùng nổ, Viglacera báo lãi tăng 400%', '24/10/2026', 'https://vietbao.vn/cho-thue-khu-cong-nghiep-bung-no-viglacera-bao-lai-tang-400-612890.html')
h.src('bpl1126', 'Báo Pháp luật — Viglacera (VGC) tiếp tục đóng một chi nhánh, đẩy mạnh tinh gọn bộ máy', '28/11/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-tiep-tuc-dong-mot-chi-nhanh-day-manh-tinh-gon-bo-may.html')
h.src('mk0726', 'Mekong ASEAN — Viglacera lần đầu lãi hơn 1.000 tỷ đồng trong một quý', '28/07/2026', 'https://mekongasean.vn/viglacera-la-n-da-u-lai-hon-1000-ty-do-ng-trong-mot-quy-57797.html')
h.src('thcl0826', 'Thương hiệu và Công luận — VGC ghi nhận 1.452,5 tỷ đồng lợi nhuận trước thuế sau 6 tháng', '01/08/2026', 'https://thuonghieucongluan.com.vn/vgc-ghi-nhan-1-452-5-ty-dong-loi-nhuan-truoc-thue-sau-6-thang-a328836.html')
h.src('bpl0726q', 'Báo Pháp luật — Viglacera (VGC) ghi nhận doanh thu kỷ lục, hoàn thành 80% chỉ tiêu lợi nhuận năm', '29/07/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-ghi-nhan-doanh-thu-ky-luc-hoan-thanh-80-chi-tieu-loi-nhuan-nam.html')
h.src('nqs0726', 'Người Quan sát — Viglacera (VGC) báo lãi quý II tăng 54%, mở rộng quỹ đất lên tới 6.000 ha', '29/07/2026', 'https://nguoiquansat.vn/viglacera-vgc-bao-lai-quy-ii-tang-54-mo-rong-quy-dat-len-toi-6-000-ha-306968.html')
h.src('qr_q1', 'Quartr — Viglacera (VGC) Q1 2026 earnings summary', '24/04/2026', 'https://quartr.com/events/viglacera-corporation-vgc-q1-2026_F9LpkLVt', 'Tổng hợp thị trường')
h.src('qr_q4', 'Quartr — Viglacera (VGC) Q4 2025 earnings summary', '27/01/2026', 'https://quartr.com/events/viglacera-corporation-vgc-q4-2025_F9LpkLVO', 'Tổng hợp thị trường')
h.src('bsc0626', 'BSC — VGC: cập nhật KQKD quý I/2026 và ĐHĐCĐ 2026', '01/06/2026', 'https://www.bsc.com.vn/en/bao-cao/15484-x-stock-vgc-51800-23-q1-2026-earnings-update-and-2026-agm', 'Công ty chứng khoán')
h.src('kbsv0226', 'KBSV — Báo cáo lần đầu VGC', '25/02/2026', 'https://kbsec.com.vn/pic/Service/KBSV_VGC_Baocaolandau_250226.pdf', 'Công ty chứng khoán')
h.src('tgd26', 'Viglacera — Báo cáo của Ban Tổng giám đốc tại ĐHĐCĐ thường niên 2026', '04/2026', 'https://www.viglacera.com.vn/storage/documents/quan-he-co-dong/dai-hoi-co-dong/20260403-7-bao-cao-cua-ban-tgd-tai-dhdcd-1.pdf', 'Doanh nghiệp tự công bố')
h.src('mk0426', "Mekong ASEAN — Tổng giám đốc Viglacera: 'Sẽ vượt kế hoạch năm 2026, cổ đông cứ yên tâm'", '25/04/2026', 'https://mekongasean.vn/to-ng-giam-doc-viglacera-se-vuot-ke-hoach-nam-2026-co-dong-cu-yen-tam-54534.html')
h.src('ndt0426', 'Nhà Đầu tư — Bộ Xây dựng sẽ lùi thời điểm thoái vốn Viglacera', '25/04/2026', 'https://nhadautu.vn/bo-xay-dung-se-lui-thoi-diem-thoai-von-viglacera-d104604.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ Viglacera (VGC) 2026: đề xuất lùi thời hạn thoái vốn nhà nước, chuẩn bị khởi công 900 ha khu công nghiệp', '27/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-viglacera-vgc-2026-de-xuat-lui-thoi-han-thoai-von-nha-nuoc-chuan-bi-khoi-cong-900-ha-khu-cong-nghiep.html')
h.src('bpl0126', 'Báo Pháp luật — Viglacera (VGC) đặt mục tiêu thận trọng: doanh thu đi ngang, lợi nhuận tăng nhẹ trong năm 2026', '02/01/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-dat-muc-tieu-than-trong-doanh-thu-di-ngang-loi-nhuan-tang-nhe-trong-nam-2026-90366.html')
h.src('bpl0726ct', 'Báo Pháp luật — Viglacera (VGC) chi gần 1.000 tỷ đồng trả cổ tức tỷ lệ 22%, mở rộng quỹ đất khu công nghiệp xanh', '15/07/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-chi-gan-1-000-ty-dong-tra-co-tuc-ty-le-22-mo-rong-quy-dat-khu-cong-nghiep-xanh.html')
h.src('bpl0726pfg', 'Báo Pháp luật — Viglacera (VGC) hoàn tất chuyển nhượng quyền sở hữu tại PFG', '17/07/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-hoan-tat-chuyen-nhuong-quyen-so-huu-tai-pfg.html')
h.src('bpl0626', 'Báo Pháp luật — Rót hơn 660 tỷ đồng "thâu tóm" nội bộ, Viglacera (VGC) sang trang mới cho toàn bộ đế chế ngành kính', '10/06/2026', 'https://doanhnhan.baophapluat.vn/rot-hon-660-ty-dong-thau-tom-noi-bo-viglacera-vgc-sang-trang-moi-cho-toan-bo-de-che-nganh-kinh.html')
h.src('bpl0826', 'Báo Pháp luật — Viglacera (VGC) có tân Tổng giám đốc', '01/08/2026', 'https://doanhnhan.baophapluat.vn/viglacera-vgc-co-tan-tong-giam-doc.html')
h.src('tcct0625', 'Tạp chí Công Thương — Tổng công ty Viglacera kiện toàn nhân sự cấp cao', '11/06/2025', 'https://tapchicongthuong.vn/tong-cong-ty-viglacera-kien-toan-nhan-su-cap-cao-141593.htm')

h.d['gioi_thieu'] = 'Tổng công ty vật liệu xây dựng và hạ tầng khu công nghiệp ở Hà Nội, có 19–20 khu công nghiệp với tổng quỹ đất khoảng 6.000 ha, chủ yếu ở phía Bắc, cùng các mảng gạch ốp lát, kính, sứ vệ sinh, gạch ngói và nhà ở. CTCP Hạ tầng GELEX nắm 50,21% và là cổ đông chi phối; Bộ Xây dựng còn giữ 38,58%, việc thoái vốn nhà nước đã lùi sang giai đoạn 2026–2030. Năm 2026 lợi nhuận tăng mạnh nhờ bàn giao đất khu công nghiệp và mảng kính có lãi trở lại.'
h.ent('vgc', 'Tổng Công ty Viglacera – CTCP', 'holding', ma='VGC', san='HOSE', nganh='Bất động sản khu công nghiệp, vật liệu xây dựng', ngan='Viglacera', trungtam=True,
      mo_ta='Hơn 448,3 triệu cổ phiếu lưu hành (07/2026); 21 công ty con trực tiếp và 18 công ty liên doanh, liên kết (cuối 2025).')
h.ent('gel', 'CTCP Hạ tầng GELEX', 'holding', ma='GEL', san='HOSE', ngan='Hạ tầng GELEX', mo_ta='Thuộc hệ sinh thái GELEX; vốn điều lệ 8.900 tỷ đồng (890 triệu cổ phiếu niêm yết HOSE, 01/2026).')
h.ent('bxd', 'Bộ Xây dựng (đại diện vốn nhà nước)', 'nha_nuoc', ngan='Bộ Xây dựng')
h.ent('tmh', 'Trần Mạnh Hữu', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tna', 'Trần Ngọc Anh', 'ca_nhan', vai='Tổng Giám đốc (từ 01/08/2026)')
h.ent('nat', 'Nguyễn Anh Tuấn', 'ca_nhan', vai='Nguyên Tổng Giám đốc', an_vai=True)
h.ent('dvh', 'Đinh Văn Hiệp', 'ca_nhan', vai='Thành viên HĐQT độc lập', an_vai=True)
h.ent('ntc', 'Nguyễn Thế Chinh', 'ca_nhan', vai='Phó Tổng Giám đốc', an_vai=True)
for i, t, n, k in (('vfg', 'Công ty TNHH Kính nổi Việt Nam', 'Kính nổi Việt Nam (VFG)', {}),
                   ('pfg', 'Công ty TNHH Kính nổi Siêu trắng Phú Mỹ', 'Kính Phú Mỹ (PFG)', {}),
                   ('dsg', 'CTCP Kính Viglacera Đáp Cầu', 'Kính Đáp Cầu (DSG)', {}),
                   ('ldk', 'Công ty TNHH Lắp dựng Kính Viglacera', 'Lắp dựng Kính (LDK)', {})):
    h.ent(i, t, 'cong_ty', ngan=n, **k)

h.rel('gel', 'vgc', 'so_huu', 50.21, '29/07/2026', ('bpl0726ct', 'kbsv0226'), ghi='Dự kiến nhận khoảng 495 tỷ đồng cổ tức 2025; KBSV 02/2026 ghi 50,2%; Mekong ASEAN ghi "hơn 50%".')
h.rel('bxd', 'vgc', 'so_huu', 38.58, '29/07/2026', ('bpl0726ct', 'kbsv0226', 'ndt0426'), ghi='Dự kiến nhận khoảng 380,5 tỷ đồng cổ tức 2025; thoái vốn lùi sang 2026–2030.')
h.rel('tmh', 'vgc', 'lanh_dao', ngay='25/04/2026', src=('mk0426', 'bpl0426', 'tcct0625'), chuc='Chủ tịch HĐQT', ghi='Được bầu Chủ tịch HĐQT sau ĐHĐCĐ 10/06/2025; trước đó là Trưởng Ban kiểm soát.')
h.rel('tna', 'vgc', 'lanh_dao', ngay='01/08/2026', src=('bpl0826',), chuc='Tổng Giám đốc', ghi='Trước đó là Thành viên HĐQT kiêm Phó Tổng Giám đốc.')
h.rel('nat', 'vgc', 'lanh_dao', ngay='01/08/2026', src=('bpl0826', 'mk0426'), chuc='Tổng Giám đốc đến hết 31/07/2026', ghi='Thôi chức Tổng Giám đốc và người đại diện theo pháp luật từ 01/08/2026 theo nguyện vọng cá nhân.')
h.rel('dvh', 'vgc', 'lanh_dao', ngay='25/04/2026', src=('mk0426', 'ndt0426'), chuc='Thành viên HĐQT độc lập (nhiệm kỳ 2024–2029)', ghi='Do Hạ tầng GELEX đề cử, thay ông Nguyễn Trọng Hiền; là Tổng Giám đốc CTCP Đầu tư KCN Dầu khí Long Sơn từ 02/2026.')
h.rel('ntc', 'vgc', 'lanh_dao', ngay='16/07/2026', src=('bpl0826',), tin='trung_binh', chuc='Phó Tổng Giám đốc', ghi='Trước đó là Giám đốc Ban Phát triển dự án bất động sản; bài không ghi rõ năm bổ nhiệm.')
h.rel('vgc', 'vfg', 'so_huu', 100, '31/03/2026', ('bpl0626', 'bpl0726pfg', 'kbsv0226'), ghi='VGC góp thêm 660,1 tỷ, vốn điều lệ VFG từ hơn 512 lên hơn 1.172 tỷ (06/2026); nguồn chưa nêu tỷ lệ sau tăng vốn.')
h.rel('vfg', 'pfg', 'so_huu', 65, '15/07/2026', ('bpl0726pfg', 'bpl0626'), ghi='VFG nhận toàn bộ 65% vốn PFG từ VGC (giá trị sổ sách 575,9 tỷ), hoàn tất 15/07/2026; PFG không còn là công ty con trực tiếp của VGC.')
h.rel('vgc', 'dsg', 'so_huu', 86.4, '31/03/2026', ('bpl0626', 'kbsv0226'), ghi='DSG có vốn chủ sở hữu âm hơn 7 tỷ (BCTC kiểm toán 2025); giữa 05/2026 không còn đáp ứng điều kiện công ty đại chúng.')
h.rel('vgc', 'ldk', 'so_huu', 100, '12/2025', ('kbsv0226',), 'trung_binh', 'KBSV ghi 100%; theo phương án tái cấu trúc 06/2026, DSG phải chuyển nhượng LDK ra ngoài hoặc cho VFG, nên chủ sở hữu trực tiếp chưa rõ.')
h.d['kiem_soat'] = dict(nhom=['gel'], ten_nhom='CTCP Hạ tầng GELEX',
    chu_thich_co_dong='Danh sách cổ đông nhận cổ tức 2025, ngày đăng ký cuối cùng 29/07/2026.', nguon_co_dong=['bpl0726ct', 'kbsv0226'],
    ghi_chu='Hạ tầng GELEX nắm 50,21% nên chi phối; Bộ Xây dựng nắm 38,58%; cổ đông khác khoảng 11,2% (KBSV). Thoái vốn nhà nước theo kế hoạch 2024–2025 chưa làm, Bộ Xây dựng đề xuất xem xét lại trong 2026–2030, một phần vì khó định giá các dự án tại Cuba.', nguon=['bpl0726ct', 'kbsv0226', 'ndt0426'])

tc = h.d['tai_chinh']
Q3 = ('bpl1025', 'zn1024')
tc['chinh'] = [F('Doanh thu thuần hợp nhất', 11531, 'tỷ đồng', '9T/2026', Q3 + ('vb1024',), ghi='+24%; đạt hơn 75% kế hoạch 15.300 tỷ'),
               F('Lợi nhuận sau thuế hợp nhất', 1769, 'tỷ đồng', '9T/2026', Q3 + ('vb1024',), 'trung_binh', '"Gần 1.769 tỷ"; +85%'),
               F('Tổng tài sản', 26610, 'tỷ đồng', '30/09/2026', Q3 + ('vb1024',), ghi='+174 tỷ so với đầu năm'),
               F('Vay và nợ thuê tài chính', 5251, 'tỷ đồng', '30/09/2026', Q3, 'trung_binh', '"Khoảng"; −335 tỷ so với đầu năm')]
tc['ten_quy'] = 'Doanh thu thuần hợp nhất'
tc['quy'] = [dict(ky='Q4/2025', gia_tri=3978.0, nguon=['qr_q4'], ghi='+6,7% (tự tính)'),
             dict(ky='Q1/2026', gia_tri=3274.2, nguon=['qr_q1', 'bsc0626'], ghi='+15%'),
             dict(ky='Q2/2026', gia_tri=4462.5, nguon=['thcl0826', 'mk0726'], ghi='+38%, cao kỷ lục'),
             dict(ky='Q3/2026', gia_tri=3795, nguon=['bpl1025', 'zn1024'], tin_cay='trung_binh', ghi='"Gần 3.795 tỷ"; +17%')]
tc['kqkd'] = [F('Doanh thu thuần', 3795, 'tỷ đồng', 'Q3/2026', Q3, 'trung_binh', 'Cùng kỳ 3.254 tỷ; +17%'),
              F('Lợi nhuận gộp', 1209, 'tỷ đồng', 'Q3/2026', Q3, ghi='+75%; biên gộp từ 21,3% lên 31,9%'),
              F('Lợi nhuận khác', 93.1, 'tỷ đồng', 'Q3/2026', Q3, ghi='Cùng kỳ lỗ 1,28 tỷ'),
              F('Lợi nhuận sau thuế', 616, 'tỷ đồng', 'Q3/2026', Q3 + ('vb1024',), 'trung_binh', '"Hơn 616 tỷ"; gấp 5,2 lần (cùng kỳ 118 tỷ)'),
              F('Doanh thu cho thuê hạ tầng KCN', 3271, 'tỷ đồng', '9T/2026', Q3, 'trung_binh', '+40%; lãi gộp khoảng 1.855 tỷ, gần 54% tổng lãi gộp'),
              F('Doanh thu gạch ốp lát', 3075, 'tỷ đồng', '9T/2026', Q3 + ('vb1024',), ghi='+12%'),
              F('Doanh thu kính và gương', 2109, 'tỷ đồng', '9T/2026', Q3 + ('vb1024',), ghi='+49%; từ lỗ gộp hơn 33 tỷ sang lãi gộp gần 186 tỷ'),
              F('Doanh thu sứ, sen vòi, phụ kiện', 983, 'tỷ đồng', '9T/2026', ('vb1024',)),
              F('Doanh thu gạch, ngói', 730, 'tỷ đồng', '9T/2026', Q3, 'trung_binh', '"Khoảng"; −15%'),
              F('Doanh thu thuần', 4462.5, 'tỷ đồng', 'Q2/2026', ('thcl0826', 'mk0726'), ghi='+38%'),
              F('Lợi nhuận trước thuế', 1036, 'tỷ đồng', 'Q2/2026', ('mk0726', 'nqs0726'), ghi='+42%; lần đầu vượt 1.000 tỷ một quý'),
              F('Lợi nhuận sau thuế', 831.2, 'tỷ đồng', 'Q2/2026', ('thcl0826', 'mk0726'), ghi='+54%'),
              F('LNST cổ đông công ty mẹ', 562.6, 'tỷ đồng', 'Q2/2026', ('thcl0826', 'bpl0726q'), ghi='+28%'),
              F('Lợi nhuận trước thuế', 1452.5, 'tỷ đồng', '6T/2026', ('thcl0826', 'mk0726'), ghi='+27%; 80% kế hoạch 1.820 tỷ'),
              F('Lợi nhuận sau thuế', 1152, 'tỷ đồng', '6T/2026', ('thcl0826', 'mk0726'), ghi='+37%'),
              F('LNST cổ đông công ty mẹ', 778.3, 'tỷ đồng', '6T/2026', ('thcl0826', 'bpl0726q'), ghi='+3%'),
              F('Lợi nhuận trước thuế', 416.0, 'tỷ đồng', 'Q1/2026', ('qr_q1',), ghi='Cùng kỳ 412,8 tỷ'),
              F('LNST cổ đông công ty mẹ', 215.7, 'tỷ đồng', 'Q1/2026', ('qr_q1', 'bsc0626'), ghi='BSC: −33% so với cùng kỳ'),
              F('Doanh thu thuần', 13315, 'tỷ đồng', 'Năm 2025', ('kbsv0226', 'tgd26'), ghi='+10,5%; kế hoạch 14.437 tỷ'),
              F('Lợi nhuận trước thuế', 2202, 'tỷ đồng', 'Năm 2025', ('tgd26', 'bpl0426'), ghi='Đã kiểm toán; vượt 26% kế hoạch 1.743 tỷ'),
              F('Lợi nhuận sau thuế', 1595, 'tỷ đồng', 'Năm 2025', ('kbsv0226',), ghi='+34,3%; cổ đông mẹ 1.403 tỷ (+27%)'),
              F('Kế hoạch doanh thu hợp nhất', 15300, 'tỷ đồng', 'Năm 2026', ('tgd26', 'mk0426', 'ndt0426'), ghi='+15% so với 2025'),
              F('Kế hoạch lợi nhuận trước thuế hợp nhất', 1820, 'tỷ đồng', 'Năm 2026', ('tgd26', 'mk0426', 'bpl0426'), ghi='−17% so với 2025; công ty mẹ 1.200 tỷ'),
              F('Cổ tức tiền mặt năm 2025', 22, '%', 'Năm 2025', ('bpl0726ct', 'ndt0426'), ghi='2.200 đồng/cp, khoảng 986 tỷ; trả từ 28/08/2026'),
              F('Kế hoạch cổ tức tiền mặt', 10, '%', 'Năm 2026', ('mk0426',))]
tc['can_doi'] = [F('Tổng tài sản', 26610, 'tỷ đồng', '30/09/2026', Q3 + ('vb1024',)),
                 F('Hàng tồn kho', 10413, 'tỷ đồng', '30/09/2026', Q3, 'trung_binh', '"Hơn"; +9%; khoảng 39% tổng tài sản; xem đối chiếu'),
                 F('Tiền và tương đương tiền', 918, 'tỷ đồng', '30/09/2026', Q3, 'trung_binh', '"Khoảng"; đầu năm gần 2.374 tỷ'),
                 F('Tiền gửi có kỳ hạn', 2600, 'tỷ đồng', '30/09/2026', Q3, 'trung_binh', '"Hơn 2.600 tỷ"'),
                 F('Tổng nợ phải trả', 14499, 'tỷ đồng', '30/09/2026', Q3 + ('vb1024',), ghi='−367 tỷ so với đầu năm'),
                 F('Vay và nợ thuê tài chính', 5251, 'tỷ đồng', '30/09/2026', Q3, 'trung_binh', '"Khoảng"'),
                 F('Tổng tài sản', 27670, 'tỷ đồng', '30/06/2026', ('mk0726', 'nqs0726'), ghi='+4,6% so với đầu năm'),
                 F('Hàng tồn kho', 9851, 'tỷ đồng', '30/06/2026', ('mk0726',), ghi='Dở dang 7.149,5 tỷ'),
                 F('Đầu tư tài chính ngắn hạn', 2990, 'tỷ đồng', '30/06/2026', ('mk0726', 'nqs0726')),
                 F('Tổng nợ phải trả', 15929, 'tỷ đồng', '30/06/2026', ('mk0726',), ghi='+7%'),
                 F('Doanh thu chưa thực hiện dài hạn', 2578, 'tỷ đồng', '30/06/2026', ('mk0726',))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=12111, don_vi='tỷ đồng', ky='30/09/2026', nguon=['bpl1025', 'zn1024'], tin_cay='trung_binh', cong_thuc='26.610 − 14.499'),
                 dict(chi_tieu='Vay / vốn chủ sở hữu', gia_tri=0.43, don_vi='lần', ky='30/09/2026', nguon=['bpl1025', 'zn1024'], tin_cay='trung_binh', cong_thuc='5.251 / 12.111'),
                 dict(chi_tieu='LNTT Q2/2026 suy ra', gia_tri=1036.5, don_vi='tỷ đồng', ky='Q2/2026', nguon=['thcl0826', 'qr_q1'], tin_cay='cao', cong_thuc='6T 1.452,5 − Q1 416,0; khớp số 1.036 tỷ Mekong ASEAN nêu'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch doanh thu 9T/2026', gia_tri=75.4, don_vi='%', ky='9T/2026', nguon=['bpl1025', 'tgd26'], tin_cay='cao', cong_thuc='11.531 / 15.300'),
                 dict(chi_tieu='Doanh thu Q4/2025 kiểm tra', gia_tri=3978, don_vi='tỷ đồng', ky='Q4/2025', nguon=['kbsv0226', 'bpl0126'], tin_cay='cao', cong_thuc='Năm 2025 13.315 − 9T/2025 9.337 = 3.978; khớp Quartr')]
h.d['hoat_dong'] = [F('Số khu công nghiệp', 19, 'KCN', '07/2026', ('nqs0726',), ghi='Tổng quỹ đất hơn 6.000 ha; KBSV 02/2026 ghi 20 KCN, hơn 5.966 ha'),
                    F('Đất KCN đã cho thuê (ký)', 111, 'ha', '04/2026', ('bpl0726ct', 'bpl0726q'), ghi='Kế hoạch 125 ha, phấn đấu 150 ha năm 2026'),
                    F('Đất KCN thương phẩm còn lại (11 KCN đang vận hành)', 707, 'ha', '06/2026', ('bsc0626',), 'trung_binh', '"Khoảng"; 6 KCN mới thêm khoảng 1.474 ha'),
                    F('KCN dự kiến khởi công', 900, 'ha', '04/2026', ('bpl0426',), 'trung_binh', 'Tây Phổ Yên 500 ha, Phù Ninh GĐ1 150 ha, KCN số 1 Hưng Yên 217 ha'),
                    F('Chi phí dở dang KCN Thuận Thành GĐ I', 1724, 'tỷ đồng', '30/06/2026', ('nqs0726',), 'trung_binh', '"Hơn"')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Nợ vay khoảng 5.250 tỷ, chia gần đều ngắn và dài hạn, giảm nhẹ trong 2026; vay/vốn chủ khoảng 0,43–0,48 lần.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất do báo chí và KBSV thuật lại.', nguon=['bpl1025', 'zn1024', 'mk0726', 'kbsv0226'],
        dong=[['Vay và nợ thuê tài chính 30/09/2026', 'khoảng 5.251 tỷ (−335 tỷ từ đầu năm)', ['bpl1025', 'zn1024'], 'trung_binh', False],
              ['Vay và nợ thuê tài chính 30/06/2026', '5.539 tỷ (ngắn hạn 2.908, dài hạn 2.631)', ['mk0726'], 'cao', False],
              ['Vay 31/12/2025', '5.585 tỷ (ngắn hạn 2.713, dài hạn 2.872)', ['kbsv0226'], 'cao', False],
              ['Nợ vay / vốn chủ sở hữu 31/12/2025', '0,48 lần', ['kbsv0226'], 'cao', False],
              ['Nợ vay / vốn chủ sở hữu 30/09/2026 (tự tính)', 'khoảng 0,43 lần', ['bpl1025'], 'trung_binh', False]]),
    chu_thich_tp='Chưa thấy trái phiếu đang lưu hành trong nguồn đã đọc.', nguon_tp=['kbsv0226'], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Lợi nhuận theo chu kỳ bàn giao đất KCN', noi_dung='Mảng cho thuê hạ tầng KCN tạo gần 54% lãi gộp 9 tháng; quý I/2026 bàn giao ít (khoảng 22 ha) làm doanh thu BĐS KCN giảm 41% và LNST cổ đông mẹ giảm 33%.', nguon=['zn1024', 'bsc0626']),
                 dict(muc='Vốn đọng ở dự án dở dang', noi_dung='Tồn kho hơn 10.000 tỷ (khoảng 39% tài sản), phần lớn là chi phí dở dang KCN như Thuận Thành, Sông Công II, Dốc Đá Trắng, Phú Hà, Vimariel (Cuba).', nguon=['zn1024', 'nqs0726', 'vb1024']),
                 dict(muc='Cạnh tranh vật liệu xây dựng', noi_dung='Gạch, kính, sứ chịu cạnh tranh từ doanh nghiệp trong nước và hàng nhập từ Trung Quốc, Ấn Độ, và phụ thuộc chu kỳ bất động sản; mảng gạch ngói 9 tháng giảm 15%.', nguon=['kbsv0226', 'bpl1025']),
                 dict(muc='Thương mại toàn cầu và FDI', noi_dung='Căng thẳng thương mại có thể làm chậm nhu cầu thuê đất KCN về dài hạn.', nguon=['kbsv0226']),
                 dict(muc='Thoái vốn nhà nước kéo dài', noi_dung='Kế hoạch thoái 38,58% vốn nhà nước chưa thực hiện, lùi sang 2026–2030; khó định giá dự án tại Cuba.', nguon=['ndt0426', 'mk0426']),
                 dict(muc='Công ty con ngành kính yếu', noi_dung='Kính Đáp Cầu (86,4%) có vốn chủ âm hơn 7 tỷ cuối 2025; đang tái cấu trúc mảng kính qua VFG.', nguon=['bpl0626'])]
for a in (('2025-06-10', 'ĐHĐCĐ bầu bổ sung ông Trần Mạnh Hữu vào HĐQT; sau đó ông được bầu làm Chủ tịch HĐQT', 'quan_tri', ('tcct0625',)),
          ('2026-01-28', 'CTCP Hạ tầng GELEX (cổ đông mẹ) được chấp thuận niêm yết 890 triệu cổ phiếu trên HOSE', 'co_dong', ('gel_bpl',)),
          ('2026-04-25', 'ĐHĐCĐ 2026: kế hoạch doanh thu 15.300 tỷ, LNTT 1.820 tỷ; cổ tức 2025 tiền mặt 22%; bầu ông Đinh Văn Hiệp vào HĐQT; đề xuất lùi thoái vốn nhà nước', 'quan_tri', ('mk0426', 'ndt0426', 'bpl0426')),
          ('2026-06-10', 'HĐQT duyệt góp thêm 660,1 tỷ vào VFG để VFG nhận 65% vốn PFG', 'tai_cau_truc', ('bpl0626',)),
          ('2026-07-15', 'Hoàn tất chuyển 65% vốn PFG sang VFG', 'tai_cau_truc', ('bpl0726pfg',)),
          ('2026-07-27', 'Công bố BCTC Q2/2026: LNTT 1.036 tỷ, lần đầu vượt 1.000 tỷ một quý', 'ket_qua', ('mk0726', 'nqs0726')),
          ('2026-07-29', 'Chốt danh sách nhận cổ tức tiền mặt 22% (khoảng 986 tỷ), trả từ 28/08/2026', 'co_tuc', ('bpl0726ct',)),
          ('2026-08-01', 'Ông Trần Ngọc Anh làm Tổng Giám đốc thay ông Nguyễn Anh Tuấn', 'quan_tri', ('bpl0826',)),
          ('2026-10-24', 'KQKD Q3/2026: doanh thu khoảng 3.795 tỷ, LNST hơn 616 tỷ, gấp 5,2 lần cùng kỳ', 'ket_qua', ('bpl1025', 'zn1024', 'vb1024')),
          ('2026-11-26', 'HĐQT chấm dứt hoạt động chi nhánh Công ty Sứ Viglacera Mỹ Xuân (sau chi nhánh Đà Nẵng và Công ty Xây dựng Viglacera)', 'tai_cau_truc', ('bpl1126',))):
    h.ev(*a)
h.src('gel_bpl', 'Báo Pháp luật — Hạ tầng GELEX (GEL) chính thức được chấp thuận niêm yết HOSE, định giá doanh nghiệp vượt mốc 1 tỷ USD', '28/01/2026', 'https://doanhnhan.baophapluat.vn/ha-tang-gelex-gel-chinh-thuc-duoc-chap-thuan-niem-yet-hose-dinh-gia-doanh-nghiep-vuot-moc-1-ty-usd.html')
h.d['doi_chieu'] = [dict(chi_tieu='Kế hoạch doanh thu hợp nhất 2026', cac_so=[('13.299 tỷ (dự thảo)', 'Báo Pháp luật 02/01/2026', 'bpl0126'), ('15.300 tỷ', 'Báo cáo Ban TGĐ tại ĐHĐCĐ 2026', 'tgd26')],
                         ket_luan='Số 13.299 tỷ là kế hoạch sơ bộ đầu năm; ĐHĐCĐ 25/04/2026 thông qua 15.300 tỷ. Dùng 15.300 tỷ.'),
                    dict(chi_tieu='Hàng tồn kho 30/09/2026', cac_so=[('hơn 10.413 tỷ', 'Báo Pháp luật, Znews', 'zn1024'), ('10.245 tỷ (dở dang 7.291 tỷ)', 'Việt Báo theo VietTimes', 'vb1024')],
                         ket_luan='Có thể khác nhau giữa giá gốc và giá trị thuần sau dự phòng; chưa có BCTC để xác nhận.'),
                    dict(chi_tieu='Lợi nhuận trước thuế 2025', cac_so=[('2.201 tỷ', 'KBSV', 'kbsv0226'), ('2.202 tỷ', 'Báo cáo Ban TGĐ', 'tgd26')], ket_luan='Lệch do làm tròn; dùng 2.202 tỷ.'),
                    dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch lợi nhuận 9T/2026', cac_so=[('vượt khoảng 25% chỉ tiêu năm', 'Znews', 'zn1024'), ('80% sau 6 tháng (LNTT 1.452,5 / 1.820)', 'Người Quan sát', 'nqs0726')],
                         ket_luan='Nguồn chưa nêu LNTT 9T/2026; "vượt 25%" ngụ ý LNTT 9T khoảng 2.275 tỷ nhưng chưa xác nhận, không đưa vào số chính.')]
h.d['chua_co'] = ['Lợi nhuận trước thuế và LNST cổ đông công ty mẹ quý III và 9T/2026.', 'Vốn chủ sở hữu công bố tại 30/09/2026 (đang dùng số suy ra 12.111 tỷ).', 'Tỷ lệ GELEX (GEX) sở hữu tại CTCP Hạ tầng GELEX.', 'Danh sách đầy đủ HĐQT, Ban kiểm soát và Ban Tổng giám đốc 2026.', 'Danh sách công ty con, liên kết kèm tỷ lệ cập nhật 2026 (các công ty KCN, Viglacera Tiên Sơn, Hạ Long, Thăng Long…).', 'Lưu chuyển tiền tệ 9T/2026.']
h.save()


# TEN: CTCP Đầu tư và Kinh doanh Nhà Khang Điền
# NGANH: Bất động sản nhà ở
# ---------- KDH
h = Ho('KDH', 'CTCP Đầu tư và Kinh doanh Nhà Khang Điền', 'kdh.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126a', 'Báo Pháp luật — Đầu tư và Kinh doanh Nhà Khang Điền (KDH) lãi hơn 1.267 tỷ đồng sau 9 tháng, hàng tồn kho gần 30.000 tỷ', '02/11/2026', 'https://doanhnhan.baophapluat.vn/dau-tu-va-kinh-doanh-nha-khang-dien-kdh-lai-hon-1-267-ty-dong-sau-9-thang-hang-ton-kho-gan-30-000-ty.html')
h.src('inv1126', 'The Investor — Vietnam\'s property major Khang Dien posts profit surge on one-off gains', '05/11/2026', 'https://theinvestor.vn/vietnams-property-major-khang-dien-posts-profit-surge-on-one-off-gains-d20361.html')
h.src('nqs1126', 'Người Quan sát — Khang Điền (KDH) lãi hơn 1.200 tỷ đồng dù doanh thu giảm 83%', '10/11/2026', 'https://nguoiquansat.vn/khang-dien-kdh-lai-hon-1-200-ty-dong-du-doanh-thu-giam-83-dong-luc-den-tu-dau-327155.html')
h.src('vb1126', 'Việt Báo — Nhóm quỹ VinaCapital nâng sở hữu tại Nhà Khang Điền lên 7,2%', '10/11/2026', 'https://vietbao.vn/nhom-quy-vinacapital-nang-so-huu-tai-nha-khang-dien-len-72-615279.html')
h.src('bpl1126b', 'Báo Pháp luật — Nhóm VinaCapital gom mạnh cổ phiếu Nhà Khang Điền (KDH), lợi nhuận 9 tháng vượt 1.267 tỷ đồng', '12/11/2026', 'https://doanhnhan.baophapluat.vn/nhom-vinacapital-gom-manh-co-phieu-nha-khang-dien-kdh-loi-nhuan-9-thang-vuot-1-267-ty-dong.md')
h.src('bpl1126d', 'Báo Pháp luật — Nhà Khang Điền (KDH) rót thêm 2.500 tỷ đồng vào công ty con, tăng vốn dự án 11A lên gần 13.000 tỷ', '14/11/2026', 'https://doanhnhan.baophapluat.vn/nha-khang-dien-kdh-rot-them-2-500-ty-dong-vao-cong-ty-con-tang-von-du-an-11a-len-gan-13-000-ty.md')
h.src('nqs1126b', 'Người Quan sát — Khang Điền (KDH) được dự báo lãi vượt 1.500 tỷ đồng năm 2026 (tổng hợp báo cáo ACBS)', '16/11/2026', 'https://nguoiquansat.vn/khang-dien-kdh-duoc-du-bao-lai-vuot-1-500-ty-dong-nam-2026-328438.html')
h.src('bpl1126c', 'Báo Pháp luật — VinaCapital gom vượt mốc 100 triệu cổ phiếu KDH, Dragon Capital chính thức rời nhóm cổ đông lớn', '19/11/2026', 'https://doanhnhan.baophapluat.vn/vinacapital-gom-vuot-moc-100-trieu-co-phieu-kdh-dragon-capital-chinh-thuc-roi-nhom-co-dong-lon.html')
h.src('bpl0926', 'Báo Pháp luật — Nhà Khang Điền (KDH) sắp phát hành 123 triệu cổ phiếu, Phó Tổng giám đốc chi đậm gom hàng', '05/09/2026', 'https://doanhnhan.baophapluat.vn/nha-khang-dien-kdh-sap-phat-hanh-123-trieu-co-phieu-pho-tong-giam-doc-chi-dam-gom-hang.html')
h.src('bpl0826', 'Báo Pháp luật — Thiếu gia 9x Nhà Khang Điền (KDH) vươn lên thành cổ đông lớn nhất gia đình Lý Điền Sơn', '24/08/2026', 'https://doanhnhan.baophapluat.vn/thieu-gia-9x-nha-khang-dien-kdh-vuon-len-thanh-co-dong-lon-nhat-gia-dinh-ly-dien-son.html')
h.src('bpl0826b', 'Báo Pháp luật — Bán 2% vốn dự án, Khang Điền (KDH) bất ngờ thu về khoản lợi nhuận tài chính gần 900 tỷ đồng', '07/08/2026', 'https://doanhnhan.baophapluat.vn/ban-2-von-du-an-khang-dien-kdh-bat-ngo-thu-ve-khoan-loi-nhuan-tai-chinh-gan-900-ty-dong.html')
h.src('mk0726', 'Mekong ASEAN — Khang Điền lập đỉnh lợi nhuận nhờ khoản thu tài chính gần 900 tỷ đồng', '31/07/2026', 'https://mekongasean.vn/khang-dien-lap-dinh-loi-nhuan-nho-khoan-thu-tai-chinh-gan-900-ty-dong-57951.html')
h.src('bdt0426', 'Báo Đầu tư — Nhà Khang Điền ghi nhận lãi đột biến quý I/2026 nhờ mua rẻ một công ty', '30/04/2026', 'https://baodautu.vn/nha-khang-dien-ghi-nhan-lai-dot-bien-quy-i2026-nho-mua-re-mot-cong-ty-d581426.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ Khang Điền (KDH) 2026: sạch nợ trái phiếu, nói không với phát hành vốn mới và mục tiêu lãi 1.500 tỷ đồng', '23/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-khang-dien-kdh-2026-sach-no-trai-phieu-noi-khong-voi-phat-hanh-von-moi-va-muc-tieu-lai-1-500-ty-dong.html')
h.src('bpl0526', 'Báo Pháp luật — Loạt sai phạm trái phiếu tại Nhà Khang Điền (KDH): sử dụng vốn sai mục đích, hồ sơ thiếu trung thực', '13/05/2026', 'https://doanhnhan.baophapluat.vn/loat-sai-pham-trai-phieu-tai-nha-khang-dien-kdh-su-dung-von-sai-muc-dich-ho-so-thieu-trung-thuc.html')
h.src('vnb0326', 'VnBusiness — Khang Điền chốt ngày họp ĐHĐCĐ 2026, hé lộ nhiều vấn đề tài chính đáng chú ý', '07/03/2026', 'https://vnbusiness.vn/khang-dien-chot-ngay-hop-dhdcd-2026-he-lo-nhieu-van-de-tai-chinh-dang-chu-y.html')

h.d['gioi_thieu'] = 'Chủ đầu tư nhà ở tại TP.HCM, tập trung khu Đông và Nam thành phố (Gladia by the Waters hợp tác với Keppel, dự án 11A, Bình Trưng Mới, Tân Tạo, Lê Minh Xuân mở rộng). Năm 2026 doanh thu bán nhà rất thấp do giữa hai chu kỳ mở bán, nhưng lợi nhuận 9 tháng vẫn đạt khoảng 1.268 tỷ nhờ các khoản một lần: lãi mua rẻ An Lập, bán 2% vốn Bình Trưng Mới và tiền bồi thường đất. Nợ vay tăng nhanh lên khoảng 17.776 tỷ để thâu tóm quỹ đất. Cổ đông lớn nhất được công bố là nhóm quỹ VinaCapital (khoảng 8,05%).'
h.ent('kdh', 'CTCP Đầu tư và Kinh doanh Nhà Khang Điền', 'holding', ma='KDH', san='HOSE', nganh='Bất động sản nhà ở', ngan='Nhà Khang Điền', trungtam=True,
      mo_ta='Vốn điều lệ hơn 11.220 tỷ đồng; dự kiến lên hơn 12.450 tỷ sau đợt cổ tức cổ phiếu 10% và ESOP (nửa cuối 2026).')
h.ent('vcg', 'Nhóm quỹ do VinaCapital quản lý', 'holding', ngan='Nhóm VinaCapital', nuoc_ngoai=True, mo_ta='Gồm Longwoods Worldwide Limited và các quỹ mở VinaCapital.')
h.ent('dc', 'Nhóm quỹ Dragon Capital', 'holding', ngan='Dragon Capital', nuoc_ngoai=True)
h.ent('mttt', 'Mai Trần Thanh Trang', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('lds', 'Lý Điền Sơn', 'ca_nhan', vai='Phó Chủ tịch HĐQT')
h.ent('vvm', 'Vương Văn Minh', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('ltk', 'Lý Tuấn Kiệt', 'ca_nhan', vai='Phó Tổng Giám đốc')
h.ent('dtn', 'Đoàn Thị Nguyên', 'ca_nhan', vai='Cổ đông, mẹ ông Lý Điền Sơn', an_vai=True)
h.ent('lhk', 'Lê Hoàng Khởi', 'ca_nhan', vai='Phó Tổng Giám đốc', an_vai=True)
h.ent('ntd', 'Nguyễn Thùy Dương', 'ca_nhan', vai='Phó Tổng Giám đốc', an_vai=True)
h.ent('keppel', 'Keppel', 'holding', ngan='Keppel', nuoc_ngoai=True)
for i, t, n in (('phucthong', 'Công ty TNHH Kinh doanh Bất động sản Phúc Thông', 'Phúc Thông'),
                ('anlap', 'CTCP Phát triển Bất động sản An Lập', 'An Lập'),
                ('khangphuc', 'Công ty TNHH MTV Đầu tư Kinh doanh nhà Khang Phúc', 'Khang Phúc (dự án 11A)'),
                ('btm', 'Công ty TNHH Bất động sản Bình Trưng Mới', 'Bình Trưng Mới (liên kết)'),
                ('phuocnguyen', 'CTCP Đầu tư Bất động sản Phước Nguyên', 'Phước Nguyên'),
                ('gladia', 'Dự án Gladia by the Waters (liên doanh KDH – Keppel)', 'Gladia by the Waters'),
                ('lmx', 'Dự án Lê Minh Xuân mở rộng', 'Lê Minh Xuân mở rộng')):
    h.ent(i, t, 'cong_ty', ngan=n)

h.rel('vcg', 'kdh', 'so_huu', 8.0542, '17/11/2026', ('bpl1126c', 'bpl1126b', 'vb1126'), ghi='Hơn 100,3 triệu cp sau khi Longwoods mua thêm 1 triệu cp; trước đó gần 99,3 triệu cp (7,9739%). Từ 6,2% đầu 11/2026.')
h.rel('dc', 'kdh', 'so_huu', 4.99, '12/11/2026', ('bpl1126c',), ghi='Bán 710.000 cp, còn 62,19 triệu cp; không còn là cổ đông lớn.')
h.rel('ltk', 'kdh', 'so_huu', 1.838, '21/08/2026', ('bpl0926', 'bpl0826', 'vb1126'), ghi='20.623.635 cp sau khi mua 20 triệu cp (23/07–21/08/2026); trước đó 0,056%.')
h.rel('dtn', 'kdh', 'so_huu', None, '31/12/2025', ('bpl0826',), ghi='Hơn 17,82 triệu cp (khoảng 1,6%, tự tính theo khoảng 1.122 triệu cp); phần lớn do ông Lý Điền Sơn tặng 17,7 triệu cp tháng 11/2025.')
h.rel('lds', 'kdh', 'so_huu', None, '31/12/2025', ('bpl0826',), ghi='1.125.159 cp sau khi tặng cổ phiếu cho mẹ (khoảng 0,1%).')
h.rel('mttt', 'kdh', 'lanh_dao', ngay='22/04/2026', src=('bpl0426', 'bpl0926'), chuc='Chủ tịch HĐQT', ghi='Đăng ký mua 1,4 triệu cp ESOP 2026.')
h.rel('lds', 'kdh', 'lanh_dao', ngay='09/2026', src=('bpl0926', 'bpl0826'), chuc='Phó Chủ tịch HĐQT', ghi='Đăng ký mua 1,3 triệu cp ESOP 2026.')
h.rel('vvm', 'kdh', 'lanh_dao', ngay='22/04/2026', src=('bpl0426', 'bpl0926'), chuc='Tổng Giám đốc', ghi='Đăng ký mua 1,2 triệu cp ESOP 2026.')
h.rel('ltk', 'kdh', 'lanh_dao', ngay='03/2026', src=('bpl0826', 'bpl0926'), chuc='Phó Tổng Giám đốc', ghi='Từ 03/2026; trước đó là Giám đốc Khối Điều hành Tổ chức, Phó Giám đốc Tài chính.')
h.rel('lhk', 'kdh', 'lanh_dao', ngay='09/2026', src=('bpl0926',), chuc='Phó Tổng Giám đốc')
h.rel('ntd', 'kdh', 'lanh_dao', ngay='22/04/2026', src=('bpl0426',), chuc='Phó Tổng Giám đốc')
h.rel('lds', 'ltk', 'gia_dinh', ngay='08/2026', src=('bpl0926', 'bpl0826'), ghi='Con trai ông Lý Điền Sơn.')
h.rel('dtn', 'lds', 'gia_dinh', ngay='08/2026', src=('bpl0826',), ghi='Mẹ ông Lý Điền Sơn.')
h.rel('kdh', 'phucthong', 'so_huu', 99, '03/2026', ('vnb0326',))
h.rel('phucthong', 'anlap', 'so_huu', 99, '02/03/2026', ('vnb0326', 'bdt0426', 'nqs1126b'), ghi='Mua 99% vốn giá 2.552,8 tỷ, hoàn tất 02/03/2026; lãi mua rẻ 285,2 tỷ. Dự án 8,2 ha, chuyển sang khoảng 3.000 căn nhà ở xã hội.')
h.rel('kdh', 'khangphuc', 'so_huu', 100, '14/11/2026', ('bpl1126d',), ghi='Góp thêm 2.500 tỷ, vốn điều lệ từ 6.100 lên 8.600 tỷ (hạn 31/12/2026). Chủ dự án 11A (16,4 ha, Bình Hưng): tổng vốn tăng từ 4.770 lên 12.948 tỷ; đã đầu tư 2.158,28 tỷ đến 30/09/2026.')
h.rel('kdh', 'phuocnguyen', 'so_huu', None, '11/2026', ('inv1126',), ghi='Công ty con gián tiếp; nắm phần vốn còn lại tại Bình Trưng Mới.')
h.rel('phuocnguyen', 'btm', 'so_huu', 48.95, '23/06/2026', ('bpl0826b', 'inv1126'), ghi='Nhóm KDH bán 2% cho ông Nguyễn Tuấn Thành giá 68,3 tỷ (hoàn tất 23/06/2026), sở hữu từ 50,95% xuống 48,95%; Bình Trưng Mới chuyển thành công ty liên kết. The Investor ghi khoảng 49%.')
h.rel('kdh', 'gladia', 'so_huu', 51, '11/2026', ('nqs1126',), 'trung_binh', 'Tỷ lệ theo dự án do Vietcap nêu; pháp nhân chủ dự án chưa xác định. Dự án 11,8 ha, Bình Trưng Đông.')
h.rel('keppel', 'gladia', 'so_huu', 49, '11/2026', ('nqs1126',), 'trung_binh', 'Đối tác liên doanh.')
h.rel('kdh', 'lmx', 'so_huu', 100, '11/2026', ('nqs1126b',), 'trung_binh', '109,9 ha; ACBS ghi chuyển sang khoảng 30.000 căn nhà ở xã hội, BCTN 2025 vẫn ghi là khu công nghiệp.')
h.d['kiem_soat'] = dict(nhom=['lds', 'ltk', 'dtn'], ten_nhom='Gia đình ông Lý Điền Sơn (nhà sáng lập)',
    chu_thich_co_dong='Tổng hợp từ thông báo giao dịch 08–11/2026; không phải danh sách chốt cùng ngày.', nguon_co_dong=['bpl1126c', 'bpl0926', 'bpl0826'],
    ghi_chu='Nguồn công khai không nêu cổ đông nào nắm trên 10%. Phần sở hữu trực tiếp đã công bố của gia đình ông Lý Điền Sơn chỉ khoảng 3,5% (ông Kiệt 1,838%, bà Nguyên khoảng 1,6%, ông Sơn khoảng 0,1%); nhóm VinaCapital (8,05%) là cổ đông lớn duy nhất từ 5% trở lên sau khi Dragon Capital xuống 4,99%. Các công ty liên quan tới gia đình (nếu có) chưa có nguồn.', nguon=['bpl1126c', 'bpl0826', 'bpl0926'])

tc = h.d['tai_chinh']
N9 = ('bpl1126a', 'vb1126')
tc['chinh'] = [F('Doanh thu thuần', 483.4, 'tỷ đồng', '9T/2026', N9 + ('inv1126',), ghi='−83,1%'),
               F('Lợi nhuận sau thuế hợp nhất', 1267.7, 'tỷ đồng', '9T/2026', N9 + ('nqs1126',), ghi='+50,8%; 84,5% kế hoạch 1.500 tỷ'),
               F('Tổng tài sản', 43310, 'tỷ đồng', '30/09/2026', ('bpl1126a', 'nqs1126b'), ghi='+27,1% so với đầu năm'),
               F('Tổng vay ngắn và dài hạn', 17776, 'tỷ đồng', '30/09/2026', ('bpl1126a',), ghi='+75,1%; 76,7% nợ phải trả')]
tc['ten_quy'] = 'Lợi nhuận sau thuế hợp nhất'
tc['quy'] = [dict(ky='Q4/2025', gia_tri=793, nguon=['vnb0326'], ghi='Tăng hơn gấp đôi'),
             dict(ky='Q1/2026', gia_tri=327.05, nguon=['bdt0426'], ghi='+175,6%; gồm lãi mua rẻ An Lập 285,2 tỷ'),
             dict(ky='Q2/2026', gia_tri=750, nguon=['mk0726'], tin_cay='trung_binh', ghi='"Gần 750 tỷ"; +277%'),
             dict(ky='Q3/2026', gia_tri=168.79, nguon=['vb1126', 'bpl1126a'], ghi='−67,9%')]
tc['kqkd'] = [F('Doanh thu thuần', 41.43, 'tỷ đồng', 'Q3/2026', N9, ghi='−96,2%; chuyển nhượng BĐS gần 25 tỷ (cùng kỳ hơn 1.080 tỷ)'),
              F('Lợi nhuận gộp', 6.15, 'tỷ đồng', 'Q3/2026', N9, ghi='−99,2%; biên gộp 14,8% (cùng kỳ 70,6%)'),
              F('Lãi từ công ty liên doanh, liên kết', 132.7, 'tỷ đồng', 'Q3/2026', N9 + ('inv1126',), ghi='Cùng kỳ không có'),
              F('Lợi nhuận khác', 126.63, 'tỷ đồng', 'Q3/2026', ('vb1126', 'nqs1126'), ghi='Chủ yếu bồi thường đất bị ảnh hưởng bởi dự án giao thông; cùng kỳ lỗ 5,24 tỷ'),
              F('Lợi nhuận sau thuế', 168.79, 'tỷ đồng', 'Q3/2026', N9, ghi='−67,9%'),
              F('LNST cổ đông công ty mẹ', 176, 'tỷ đồng', 'Q3/2026', ('nqs1126',), ghi='Theo Vietcap; −25% so với cùng kỳ'),
              F('Doanh thu tài chính', 916, 'tỷ đồng', '9T/2026', ('nqs1126', 'inv1126'), ghi='Gấp khoảng 32 lần; gần 896 tỷ từ chuyển nhượng vốn Bình Trưng Mới'),
              F('LNST cổ đông công ty mẹ', 1209, 'tỷ đồng', '9T/2026', ('nqs1126',), ghi='+117%'),
              F('Doanh thu thuần', 160, 'tỷ đồng', 'Q2/2026', ('mk0726',), 'trung_binh', '"Hơn 160 tỷ"; −85%'),
              F('Doanh thu tài chính', 906, 'tỷ đồng', 'Q2/2026', ('mk0726',), 'trung_binh', '"Hơn 906 tỷ"; xem đối chiếu'),
              F('Lợi nhuận trước thuế', 800, 'tỷ đồng', 'Q2/2026', ('mk0726',), 'trung_binh', '"Hơn 800 tỷ"; +226%'),
              F('Lợi nhuận trước thuế', 1156, 'tỷ đồng', '6T/2026', ('mk0726',), ghi='+188%'),
              F('Doanh thu thuần', 281.36, 'tỷ đồng', 'Q1/2026', ('bdt0426',), ghi='−60,4%'),
              F('Lợi nhuận khác', 279.14, 'tỷ đồng', 'Q1/2026', ('bdt0426',), ghi='Chủ yếu lãi mua rẻ An Lập 285,2 tỷ'),
              F('Doanh thu thuần', 4673.8, 'tỷ đồng', 'Năm 2025', ('vnb0326',), ghi='+42,6%'),
              F('Lợi nhuận sau thuế', 1045, 'tỷ đồng', 'Năm 2025', ('nqs1126b',), 'trung_binh', 'Theo ACBS; VnBusiness ghi khoảng 1.100 tỷ (+30%); xem đối chiếu'),
              F('Kế hoạch doanh thu', 4200, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'vb1126')),
              F('Kế hoạch lợi nhuận sau thuế', 1500, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'vb1126'), ghi='+44% so với 2025'),
              F('Cổ tức cổ phiếu năm 2025', 10, '%', 'Năm 2025', ('bpl0926', 'bpl0426'), ghi='Dự kiến phát hành 112,22 triệu cp, nửa cuối 2026')]
tc['can_doi'] = [F('Tổng tài sản', 43310, 'tỷ đồng', '30/09/2026', ('bpl1126a', 'nqs1126b')),
                 F('Hàng tồn kho', 29912, 'tỷ đồng', '30/09/2026', ('bpl1126a',), ghi='+28,6%; 69,1% tổng tài sản; phần lớn quyền sử dụng đất đang thế chấp vay ngân hàng'),
                 F('Tiền và tương đương tiền', 6199, 'tỷ đồng', '30/09/2026', ('bpl1126a',), 'trung_binh', '"Hơn"; +143,6%'),
                 F('Tổng nợ phải trả', 23165, 'tỷ đồng', '30/09/2026', ('bpl1126a', 'nqs1126b'), ghi='+79,4%'),
                 F('Người mua trả tiền trước', 1863, 'tỷ đồng', '30/09/2026', ('bpl1126a',), ghi='+189%'),
                 F('Tổng vay ngắn và dài hạn', 17776, 'tỷ đồng', '30/09/2026', ('bpl1126a',)),
                 F('Tổng nợ phải trả', 19500, 'tỷ đồng', '30/06/2026', ('mk0726',), 'trung_binh', '"Gần"; +51%'),
                 F('Tổng tài sản', 39861.9, 'tỷ đồng', '31/03/2026', ('bdt0426',), ghi='+17%'),
                 F('Tổng tài sản', 34064.3, 'tỷ đồng', '31/12/2025', ('vnb0326',), ghi='+10,8%'),
                 F('Hàng tồn kho', 23264.4, 'tỷ đồng', '31/12/2025', ('vnb0326',)),
                 F('Tiền và tương đương tiền', 2546.6, 'tỷ đồng', '31/12/2025', ('vnb0326',))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=20145, don_vi='tỷ đồng', ky='30/09/2026', nguon=['bpl1126a'], tin_cay='trung_binh', cong_thuc='43.310 − 23.165'),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu', gia_tri=0.88, don_vi='lần', ky='30/09/2026', nguon=['bpl1126a'], tin_cay='trung_binh', cong_thuc='17.776 / 20.145'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST 9T/2026', gia_tri=84.5, don_vi='%', ky='9T/2026', nguon=['bpl1126a', 'bpl0426'], tin_cay='cao', cong_thuc='1.267,7 / 1.500'),
                 dict(chi_tieu='Khoản thu một lần chính trong 9T/2026', gia_tri=1310, don_vi='tỷ đồng', ky='9T/2026', nguon=['nqs1126b', 'inv1126'], tin_cay='trung_binh', cong_thuc='Lãi mua rẻ An Lập 285 + bồi thường 129 + lãi chuyển nhượng Bình Trưng Mới 896 (trước thuế)'),
                 dict(chi_tieu='LNST Q2/2026 suy ra', gia_tri=771.9, don_vi='tỷ đồng', ky='Q2/2026', nguon=['bpl1126a', 'bdt0426', 'vb1126'], tin_cay='trung_binh', cong_thuc='9T 1.267,68 − Q3 168,79 − Q1 327,05; Mekong ASEAN ghi "gần 750 tỷ"')]
h.d['hoat_dong'] = [F('Tổng mức đầu tư dự án 11A', 12948, 'tỷ đồng', '11/2026', ('bpl1126d',), ghi='Tăng từ 4.770 tỷ; 16,4 ha; mở bán từ Q1/2028 theo ACBS'),
                    F('Giá trị giao dịch phân khu thấp tầng Gladia', 4000, 'tỷ đồng', '04/2026', ('bpl0426',), 'trung_binh', '"Hơn 4.000 tỷ", hơn 100 sản phẩm; cao tầng hơn 600 căn mở bán Q3/2026'),
                    F('Hạn mức tín dụng VietinBank cho BT Mả Lạng và Chợ Gà – Gạo', 13500, 'tỷ đồng', '22/10/2026', ('nqs1126',), 'trung_binh', '"Gần 13.500 tỷ"; chưa rõ đã giải ngân bao nhiêu'),
                    F('Tổng vốn đầu tư dự án BT Mả Lạng – Chợ Gà Gạo', 15700, 'tỷ đồng', '11/2026', ('nqs1126b',), 'trung_binh', '"Khoảng"; khởi công 2027')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Nợ vay ngân hàng tăng từ khoảng 10.149 tỷ cuối 2025 lên 17.776 tỷ tại 30/09/2026, chủ yếu vay dài hạn để mua quỹ đất (An Lập) và làm dự án; công ty cho biết không còn dư nợ trái phiếu từ giữa 2025.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất do báo chí thuật lại.', nguon=['bpl1126a', 'mk0726', 'bdt0426', 'vnb0326'],
        dong=[['Tổng vay 30/09/2026', '17.776 tỷ (+75,1% từ đầu năm), chủ yếu ngân hàng', ['bpl1126a'], 'cao', False],
              ['Nợ vay / vốn chủ sở hữu (tự tính)', 'khoảng 0,88 lần', ['bpl1126a'], 'trung_binh', False],
              ['Tổng vay 30/06/2026', 'khoảng 16.660 tỷ, khoảng 85% nợ phải trả', ['mk0726'], 'trung_binh', False],
              ['Tổng vay 31/03/2026', '15.348,2 tỷ (ngắn hạn 1.952,4; dài hạn 13.395,8), bằng 71,3% vốn chủ', ['bdt0426'], 'cao', False],
              ['Tổng vay 31/12/2025', '10.149,4 tỷ (ngắn hạn 1.801,8; dài hạn 8.347,6)', ['vnb0326'], 'cao', False],
              ['Lưu chuyển tiền kinh doanh 6T/2026', 'âm gần 1.500 tỷ', ['mk0726'], 'trung_binh', True],
              ['Lưu chuyển tiền kinh doanh năm 2025', 'âm 3.174,7 tỷ (năm thứ năm liên tiếp âm)', ['vnb0326'], 'cao', True]]),
    chu_thich_tp='Công ty cho biết đã tất toán toàn bộ trái phiếu từ giữa 2025 và không có kế hoạch phát hành trái phiếu năm 2026.', nguon_tp=['bpl0426'], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Lợi nhuận dựa vào khoản một lần', noi_dung='Doanh thu 9 tháng chỉ 483 tỷ (−83%); lợi nhuận đến chủ yếu từ lãi mua rẻ An Lập, bán vốn Bình Trưng Mới và tiền bồi thường đất, không lặp lại hằng năm.', nguon=['nqs1126b', 'inv1126', 'bpl1126a']),
                 dict(muc='Nợ vay tăng nhanh', noi_dung='Vay tăng 75% trong 9 tháng lên 17.776 tỷ, phần lớn đất dự án đang thế chấp; dòng tiền kinh doanh âm 5 năm liên tiếp đến 2025.', nguon=['bpl1126a', 'vnb0326']),
                 dict(muc='Pháp lý và điều chỉnh quy hoạch', noi_dung='Nhiều dự án (Bình Trưng Mới, An Lập, Lê Minh Xuân mở rộng, Tân Tạo) đang chuyển đổi hoặc điều chỉnh quy hoạch; thời điểm mở bán lùi sang 2027–2028.', nguon=['nqs1126b']),
                 dict(muc='Tuân thủ trái phiếu', noi_dung='Kết luận 46/KL-TTCP (06/02/2026) nêu hồ sơ phát hành trái phiếu riêng lẻ thiếu chính xác, công bố chậm và dùng hơn 100 tỷ sai phương án; UBCKNN không xử phạt vì hết thời hiệu.', nguon=['bpl0526', 'vnb0326'])]
for a in (('2026-02-06', 'Thanh tra Chính phủ ban hành Kết luận 46/KL-TTCP nêu sai phạm trong phát hành, sử dụng vốn trái phiếu', 'phap_ly', ('bpl0526', 'vnb0326')),
          ('2026-03-02', 'Hoàn tất mua 99% CTCP Phát triển BĐS An Lập giá 2.552,8 tỷ qua Phúc Thông', 'mo_rong', ('bdt0426', 'vnb0326')),
          ('2026-04-22', 'ĐHĐCĐ 2026: kế hoạch doanh thu 4.200 tỷ, LNST 1.500 tỷ, cổ tức 10%, ESOP 10,86 triệu cp', 'quan_tri', ('bpl0426',)),
          ('2026-05-08', 'UBCKNN gửi văn bản yêu cầu thực hiện kết luận thanh tra; không xử phạt vì hết thời hiệu', 'phap_ly', ('bpl0526',)),
          ('2026-06-23', 'Bán 2% vốn Bình Trưng Mới giá 68,3 tỷ, Bình Trưng Mới thành công ty liên kết, ghi nhận gần 896 tỷ doanh thu tài chính', 'thoai_von', ('bpl0826b', 'inv1126')),
          ('2026-08-21', 'Ông Lý Tuấn Kiệt hoàn tất mua 20 triệu cp, nâng sở hữu lên 1,838%', 'co_dong', ('bpl0926', 'bpl0826')),
          ('2026-09-05', 'Công bố kế hoạch phát hành 112,22 triệu cp cổ tức 10% và 10,864 triệu cp ESOP', 'von', ('bpl0926',)),
          ('2026-10-22', 'Ký thỏa thuận tín dụng với VietinBank, hạn mức gần 13.500 tỷ cho dự án BT', 'no', ('nqs1126',)),
          ('2026-11-02', 'KQKD 9T/2026: doanh thu 483,4 tỷ (−83,1%), LNST 1.267,7 tỷ (+50,8%)', 'ket_qua', ('bpl1126a',)),
          ('2026-11-06', 'Longwoods (VinaCapital) mua thỏa thuận 12,5 triệu cp KDH, khoảng 179,4 tỷ', 'co_dong', ('vb1126', 'bpl1126b')),
          ('2026-11-12', 'Dragon Capital xuống 4,99%, không còn là cổ đông lớn', 'co_dong', ('bpl1126c',)),
          ('2026-11-14', 'Góp thêm 2.500 tỷ vào Khang Phúc; tổng vốn dự án 11A lên 12.948 tỷ', 'mo_rong', ('bpl1126d',)),
          ('2026-11-17', 'Nhóm VinaCapital vượt 100 triệu cp, đạt 8,0542%', 'co_dong', ('bpl1126c',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='LNST năm 2025', cac_so=[('khoảng 1.100 tỷ, +30%', 'VnBusiness 07/03/2026', 'vnb0326'), ('1.045 tỷ', 'ACBS (Người Quan sát 16/11/2026)', 'nqs1126b')],
                         ket_luan='Kế hoạch 1.500 tỷ được nêu là +44% so với 2025, ngụ ý khoảng 1.042 tỷ, khớp 1.045 tỷ hơn; chưa có BCTC kiểm toán để xác nhận.'),
                    dict(chi_tieu='Doanh thu tài chính Q2/2026', cac_so=[('hơn 896 tỷ', 'Báo Pháp luật 07/08/2026', 'bpl0826b'), ('hơn 906 tỷ', 'Mekong ASEAN 31/07/2026', 'mk0726')],
                         ket_luan='896 tỷ có thể là riêng lãi chuyển nhượng Bình Trưng Mới (The Investor), 906 tỷ là tổng doanh thu tài chính quý.'),
                    dict(chi_tieu='Tỷ lệ nhóm VinaCapital', cac_so=[('7,2% sau khi mua 12,5 triệu cp ngày 06/11', 'Việt Báo', 'vb1126'), ('8,09% sau giao dịch 10/11', 'Báo Pháp luật 12/11', 'bpl1126b'), ('7,9739% → 8,0542% (17/11)', 'Báo Pháp luật 19/11', 'bpl1126c')],
                         ket_luan='Các thông báo không khớp nhau; dùng số mới nhất 8,0542% (19/11/2026).'),
                    dict(chi_tieu='LNST Q2/2026', cac_so=[('gần 750 tỷ', 'Mekong ASEAN', 'mk0726'), ('771,9 tỷ (tự tính 9T − Q1 − Q3)', 'Báo Pháp luật, Báo Đầu tư', 'bpl1126a')],
                         ket_luan='Chênh khoảng 22 tỷ, có thể do Q1 được điều chỉnh trong BCTC bán niên soát xét; giữ 750 tỷ (trung bình) trên biểu đồ.')]
h.d['doi_chieu'].append(dict(chi_tieu='Vốn chủ sở hữu', cac_so=[('khoảng 21.526 tỷ 31/03/2026 (vay 15.348,2 bằng 71,3% vốn chủ, tự tính)', 'Báo Đầu tư', 'bdt0426'), ('khoảng 20.145 tỷ 30/09/2026 (tài sản − nợ, tự tính)', 'Báo Pháp luật', 'bpl1126a')],
                         ket_luan='Vốn chủ suy ra giảm dù có lãi; có thể do Bình Trưng Mới thôi hợp nhất (giảm lợi ích cổ đông thiểu số) hoặc trả cổ tức. Cần BCTC để xác nhận.'))
h.d['chua_co'] = ['Danh sách cổ đông lớn chốt cùng một ngày (BCTN 2025, báo cáo quản trị 2026) và các công ty liên quan tới gia đình ông Lý Điền Sơn.', 'Lợi nhuận trước thuế Q3 và 9T/2026.', 'Vốn chủ sở hữu công bố tại 30/09/2026 (đang dùng số suy ra 20.145 tỷ) và cơ cấu vay ngắn/dài hạn tại 30/09/2026.', 'Tình trạng hoàn tất đợt phát hành cổ phiếu cổ tức 10% và ESOP.', 'Pháp nhân chủ dự án Gladia và tỷ lệ Keppel theo thuyết minh BCTC.', 'Danh sách đầy đủ công ty con (Bình Trưng, Tân Tạo, Lê Minh Xuân…) kèm tỷ lệ.']
h.save()


# TEN: Tổng Công ty CP Khoan và Dịch vụ Khoan Dầu khí
# NGANH: Dịch vụ khoan dầu khí
# ---------- PVD
h = Ho('PVD', 'Tổng Công ty CP Khoan và Dịch vụ Khoan Dầu khí', 'pvd.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126', 'Báo Pháp luật — PV Drilling (PVD): lợi nhuận quý III lao dốc 70% vì gánh nặng lãi vay', '03/11/2026', 'https://doanhnhan.baophapluat.vn/pv-drilling-pvd-loi-nhuan-quy-iii-lao-doc-70-vi-ganh-nang-lai-vay.html')
h.src('sb0826', 'Stockbiz (dẫn BSC) — PVD: doanh thu tăng 25%, vì sao lợi nhuận của PV Drilling lại đi lùi?', '21/08/2026', 'https://stockbiz.vn/tin-tuc/pvd-doanh-thu-tang-25-vi-sao-loi-nhuan-cua-pv-drilling-lai-di-lui/41517071', 'Tổng hợp thị trường')
h.src('nqs0926', 'Người Quan sát — Giàn khoan kín lịch năm 2026, PV Drilling (PVD) được dự báo lãi 1.200 tỷ đồng', '14/09/2026', 'https://nguoiquansat.vn/gian-khoan-kin-lich-nam-2026-pv-drilling-pvd-duoc-du-bao-lai-1-200-ty-dong-316109.html')
h.src('bpl0626', 'Báo Pháp luật — PV Drilling (PVD) chốt quyền phát hành gần 372 triệu cổ phiếu thưởng, lợi nhuận quý I tăng bằng lần', '25/06/2026', 'https://doanhnhan.baophapluat.vn/pv-drilling-pvd-chot-quyen-phat-hanh-gan-372-trieu-co-phieu-thuong-loi-nhuan-quy-i-tang-bang-lan.html')
h.src('cafef0726', 'CafeF — PV Drilling hoàn tất tăng vốn điều lệ vượt 9.200 tỷ đồng', '29/07/2026', 'https://cafef.vn/pv-drilling-hoan-tat-tang-von-dieu-le-vuot-9200-ty-dong-188260729112248993.chn')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ PV Drilling (PVD) 2026: lợi nhuận quý 1 tăng 104%, chốt phương án thưởng cổ phiếu tỷ lệ 66,9%', '21/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-pv-drilling-pvd-2026-loi-nhuan-quy-1-tang-104-chot-phuong-an-thuong-co-phieu-ty-le-66-9.html')
h.src('bdt0426', 'Báo Đầu tư — PV Drilling kiện toàn nhân sự cấp cao', '21/04/2026', 'https://baodautu.vn/pv-drilling-kien-toan-nhan-su-cap-cao-d574823.html')
h.src('sggp0426', 'Sài Gòn Giải Phóng — PV Drilling đạt kết quả kinh doanh cao nhất trong một thập niên', '24/04/2026', 'https://www.sggp.org.vn/pv-drilling-dat-ket-qua-kinh-doanh-cao-nhat-trong-mot-thap-nien-post849480.html')
h.src('sggp0626', 'Sài Gòn Giải Phóng — PV Drilling hoàn thành vượt kế hoạch 6 tháng đầu năm 2026', '24/06/2026', 'https://www.sggp.org.vn/pv-drilling-hoan-thanh-vuot-ke-hoach-6-thang-dau-nam-2026-post858851.html')
h.src('tcct0626', 'Tạp chí Công Thương — PV Drilling (PVD): chuẩn bị có thêm giàn khoan mới, đón đầu nhu cầu khoan bùng nổ', '03/06/2026', 'https://tapchicongthuong.vn/pv-drilling--pvd-chuan-bi-co-them-gian-khoan-moi--don-dau-nhu-cau-khoan-bung-no-522964.htm')
h.src('tcct0526', 'Tạp chí Công Thương — PV Drilling (PVD): cơ hội trong thách thức, đẩy mạnh mảng dịch vụ giếng khoan', '06/05/2026', 'https://tapchicongthuong.vn/pv-drilling--pvd-co-hoi-trong-thach-thuc--day-manh-mang-dich-vu-gieng-khoan-515628.htm')
h.src('nqs0726', 'Người Quan sát — Doanh nghiệp dầu khí Việt Nam đưa giàn khoan từ châu Phi về nước, vận hành ngay trong năm 2027', '29/07/2026', 'https://nguoiquansat.vn/doanh-nghiep-dau-khi-viet-nam-dua-gian-khoan-tu-chau-phi-ve-nuoc-van-hanh-ngay-trong-nam-2027-306996.html')
h.src('inv0924', 'The Investor — Dragon Capital-linked team no longer major shareholder of PV Drilling', '25/09/2024', 'https://theinvestor.vn/dragon-capital-linked-team-no-longer-major-shareholder-of-pv-drilling-d12438.html')
h.src('pvd9t25', 'PV Drilling — PV Drilling nine-month net profit increased sharply year over year (kết quả 9T/2025)', '', 'https://pvdrilling.com.vn/en-US/news/pv-drillings-news/pv-drilling-nine-month-net-profit-increased-sharply-year-over-year', 'Doanh nghiệp tự công bố')
h.src('pvdbh', 'PV Drilling — Trang giới thiệu PVD Baker Hughes', '', 'https://www.pvdrilling.com.vn/en-US/pvd-baker-hughes-en', 'Doanh nghiệp tự công bố')
h.src('pvdws', 'PV Drilling — Trang giới thiệu PVD Well Services', '', 'https://www.pvdrilling.com.vn/en-US/pvd-well-services-1', 'Doanh nghiệp tự công bố')

h.d['gioi_thieu'] = 'Nhà thầu khoan dầu khí lớn nhất Việt Nam, thuộc Tập đoàn Dầu khí Việt Nam (PVN nắm khoảng 50,4%). Có đội giàn khoan tự nâng hoạt động ở Việt Nam, Malaysia, Indonesia, Brunei và mảng dịch vụ kỹ thuật giếng khoan. Năm 2026 công ty mở rộng mạnh: đưa PV DRILLING IX vào vận hành (04/2026), nhận giàn thứ tám PV DRILLING X (07/2026), thuê thêm giàn và tăng vốn điều lệ lên khoảng 9.282 tỷ đồng bằng cổ phiếu thưởng. Doanh thu 9T/2026 tăng gần một nửa nhưng lợi nhuận giảm vì lãi vay, khấu hao và biên lãi thấp của giàn đi thuê.'
h.ent('pvd', 'Tổng Công ty CP Khoan và Dịch vụ Khoan Dầu khí', 'holding', ma='PVD', san='HOSE', nganh='Dịch vụ khoan dầu khí', ngan='PV Drilling', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 9.282 tỷ đồng sau đợt thưởng cổ phiếu tỷ lệ 66,9% (chốt quyền 15/07/2026).')
h.ent('pvn', 'Tập đoàn Công nghiệp – Năng lượng Quốc gia Việt Nam (Petrovietnam, PVN)', 'nha_nuoc', ngan='Petrovietnam', vai='Cổ đông chi phối')
h.ent('mtt', 'Mai Thế Toàn', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('nxc', 'Nguyễn Xuân Cường', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('ndh', 'Nguyễn Duyên Hiếu', 'ca_nhan', vai='Thành viên HĐQT (TGĐ PVTrans)', an_vai=True)
h.ent('pvdbh', 'Công ty TNHH Liên doanh Kỹ thuật giếng khoan PV Drilling & Baker Hughes', 'cong_ty', ngan='PVD Baker Hughes', mo_ta='Thành lập 2011; dịch vụ kỹ thuật giếng khoan công nghệ cao.')
h.ent('bhn', 'Baker Hughes Nederland Holdings B.V.', 'holding', ngan='Baker Hughes', nuoc_ngoai=True)
h.ent('pvdws', 'Công ty TNHH Dịch vụ Giếng khoan PVD (PVD Well Services)', 'cong_ty', ngan='PVD Well Services', mo_ta='Thành lập 26/11/2001; chạy ống chống, cho thuê dụng cụ khoan, kiểm soát chất rắn.')

h.rel('pvn', 'pvd', 'so_huu', 50.41, '25/09/2024', ('inv0924',), 'trung_binh', 'Tỷ lệ do The Investor nêu năm 2024; chưa tìm được số cập nhật 2026. Đợt thưởng cổ phiếu 2026 chia đều theo tỷ lệ nên về nguyên tắc không làm đổi tỷ lệ.')
h.rel('mtt', 'pvd', 'lanh_dao', ngay='21/04/2026', src=('bpl0426', 'bdt0426'), chuc='Chủ tịch HĐQT', ghi='Tái đắc cử HĐQT nhiệm kỳ mới tại ĐHĐCĐ 21/04/2026.')
h.rel('nxc', 'pvd', 'lanh_dao', ngay='21/04/2026', src=('bpl0426', 'bdt0426', 'sggp0626'), chuc='Thành viên HĐQT, Tổng Giám đốc')
h.rel('ndh', 'pvd', 'lanh_dao', ngay='21/04/2026', src=('bpl0426', 'bdt0426'), chuc='Thành viên HĐQT (mới)', ghi='Đang là Tổng Giám đốc PVTrans.')
h.rel('pvd', 'pvdbh', 'so_huu', 51, 'không ghi ngày', ('pvdbh',), ghi='Theo trang giới thiệu của PV Drilling.')
h.rel('bhn', 'pvdbh', 'so_huu', 49, 'không ghi ngày', ('pvdbh',), 'trung_binh', 'Phần còn lại sau 51% của PV Drilling; trang không ghi trực tiếp.', cach_tinh='100 − 51')
h.rel('pvd', 'pvdws', 'so_huu', None, 'không ghi ngày', ('pvdws',), ghi='Trang ghi là công ty con của PV Drilling, không nêu tỷ lệ.')
h.d['kiem_soat'] = dict(nhom=['pvn'], ten_nhom='Petrovietnam (Nhà nước)', chu_thich_co_dong='Tỷ lệ PVN theo The Investor 25/09/2024; chưa có danh sách cổ đông lớn 2026.', nguon_co_dong=['inv0924'],
    ghi_chu='PVN nắm khoảng 50,4% nên chi phối PV Drilling. Các quỹ ngoại (nhóm Dragon Capital) từng xuống dưới 5% từ 09/2024. Chưa có tỷ lệ cập nhật của các cổ đông khác.', nguon=['inv0924'])

tc = h.d['tai_chinh']
B = ('bpl1126',)
tc['chinh'] = [F('Doanh thu thuần', 9647, 'tỷ đồng', '9T/2026', B, ghi='+47,3%; khoảng 86% kế hoạch 11.185 tỷ'),
               F('Lợi nhuận sau thuế', 560.1, 'tỷ đồng', '9T/2026', B, ghi='Giảm khoảng 17%; khoảng 70% kế hoạch 800 tỷ'),
               F('Tổng tài sản', 30433.7, 'tỷ đồng', '30/09/2026', B, ghi='+7,5% so với đầu năm'),
               F('Nợ vay và thuê tài chính', 6231.5, 'tỷ đồng', '30/09/2026', B, ghi='+41,3% so với đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=3401.1, nguon=['bpl0626'], ghi='+126,3%; CafeF ghi khoảng 3.538 tỷ'),
             dict(ky='Q2/2026', gia_tri=3028, nguon=['sb0826'], ghi='+25%; Người Quan sát ghi 3.036 tỷ'),
             dict(ky='Q3/2026', gia_tri=3213.5, nguon=['bpl1126'], ghi='+25%')]
tc['kqkd'] = [F('Doanh thu thuần', 3213.5, 'tỷ đồng', 'Q3/2026', B, ghi='+25%'),
              F('Giá vốn hàng bán', 2803.1, 'tỷ đồng', 'Q3/2026', B, ghi='+42,9%'),
              F('Lợi nhuận gộp', 410.5, 'tỷ đồng', 'Q3/2026', B, ghi='−32,6%; biên gộp khoảng 12,8%'),
              F('Chi phí lãi vay', 83, 'tỷ đồng', 'Q3/2026', B, ghi='Tăng gần 79%'),
              F('Chi phí quản lý doanh nghiệp', 235.8, 'tỷ đồng', 'Q3/2026', B, ghi='+19,1%'),
              F('Lãi từ công ty liên doanh, liên kết', 63.7, 'tỷ đồng', 'Q3/2026', B),
              F('Lợi nhuận sau thuế', 81.7, 'tỷ đồng', 'Q3/2026', B, ghi='−70,5%'),
              F('LNST thuộc cổ đông công ty mẹ', 70.9, 'tỷ đồng', 'Q3/2026', B, ghi='−74,5%'),
              F('Doanh thu thuần', 3028, 'tỷ đồng', 'Q2/2026', ('sb0826',), ghi='+25%'),
              F('Lợi nhuận gộp', 544, 'tỷ đồng', 'Q2/2026', ('sb0826',), ghi='+5%'),
              F('Chi phí lãi vay', 111, 'tỷ đồng', 'Q2/2026', ('sb0826',), ghi='+139%'),
              F('Lợi nhuận sau thuế', 179, 'tỷ đồng', 'Q2/2026', ('nqs0926',), ghi='−28,5%'),
              F('LNST thuộc cổ đông công ty mẹ', 163, 'tỷ đồng', 'Q2/2026', ('sb0826',), ghi='−32%'),
              F('Doanh thu thuần', 3401.1, 'tỷ đồng', 'Q1/2026', ('bpl0626',), ghi='+126,3%'),
              F('Lợi nhuận trước thuế', 400, 'tỷ đồng', 'Q1/2026', ('bpl0426',), 'trung_binh', '"Hơn 400 tỷ"; +104%'),
              F('Lợi nhuận sau thuế', 300.05, 'tỷ đồng', 'Q1/2026', ('bpl0626', 'cafef0726'), ghi='+109,9%'),
              F('Doanh thu thuần', 6429, 'tỷ đồng', '6T/2026', ('sb0826',), ghi='+63%; Người Quan sát ghi 6.437 tỷ'),
              F('Lợi nhuận sau thuế', 479, 'tỷ đồng', '6T/2026', ('nqs0926',), ghi='+22%'),
              F('LNST thuộc cổ đông công ty mẹ', 469, 'tỷ đồng', '6T/2026', ('sb0826',), ghi='+19%'),
              F('Chi phí lãi vay', 177, 'tỷ đồng', '6T/2026', ('sb0826',), 'trung_binh', '"Khoảng"'),
              F('Doanh thu thuần', 9647, 'tỷ đồng', '9T/2026', B, ghi='+47,3%'),
              F('Lợi nhuận sau thuế', 560.1, 'tỷ đồng', '9T/2026', B, ghi='Giảm khoảng 17% (9T/2025: 673 tỷ)'),
              F('LNST thuộc cổ đông công ty mẹ', 540, 'tỷ đồng', '9T/2026', B, ghi='−19,4%'),
              F('Doanh thu kế hoạch', 11185, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bpl0626'), ghi='−3,2% so với 2025; giả định Brent 56 USD/thùng'),
              F('LNST kế hoạch', 800, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bpl0626'), ghi='−24% so với 2025'),
              F('Doanh thu', 11553, 'tỷ đồng', 'Năm 2025', ('sggp0426',), ghi='Vượt 60% kế hoạch'),
              F('Lợi nhuận sau thuế', 1052, 'tỷ đồng', 'Năm 2025', ('sggp0426', 'bpl0426'), ghi='Vượt 98% kế hoạch; cao nhất khoảng 10 năm'),
              F('Doanh thu', 6945, 'tỷ đồng', '9T/2025', ('pvd9t25',), ghi='Nền so sánh'),
              F('Lợi nhuận sau thuế', 673, 'tỷ đồng', '9T/2025', ('pvd9t25',), ghi='Nền so sánh')]
tc['can_doi'] = [F('Tổng tài sản', 30433.7, 'tỷ đồng', '30/09/2026', B, ghi='+7,5% so với đầu năm'),
                 F('Nợ phải trả', 12958.6, 'tỷ đồng', '30/09/2026', B, ghi='+15,6%'),
                 F('Tiền và tương đương tiền', 1514, 'tỷ đồng', '30/09/2026', B, ghi='Giảm 307,3 tỷ'),
                 F('Đầu tư nắm giữ đến ngày đáo hạn ngắn hạn', 1216, 'tỷ đồng', '30/09/2026', B, ghi='+75,2%'),
                 F('Phải thu ngắn hạn', 5776.9, 'tỷ đồng', '30/09/2026', B),
                 F('Hàng tồn kho', 1930.5, 'tỷ đồng', '30/09/2026', B),
                 F('Nợ vay và thuê tài chính', 6231.5, 'tỷ đồng', '30/09/2026', B, ghi='+41,3%'),
                 F('Tổng tài sản', 29800, 'tỷ đồng', '30/06/2026', ('sb0826', 'nqs0926'), 'trung_binh', '"Khoảng / hơn"'),
                 F('Nợ phải trả', 12209, 'tỷ đồng', '30/06/2026', ('sb0826',)),
                 F('Nợ vay', 5474, 'tỷ đồng', '30/06/2026', ('sb0826', 'nqs0926')),
                 F('Tiền', 1317, 'tỷ đồng', '30/06/2026', ('sb0826',), 'trung_binh', '"Khoảng"'),
                 F('Tổng tài sản', 29542.2, 'tỷ đồng', '31/03/2026', ('bpl0626', 'cafef0726'), ghi='+4,4% (tăng 1.232,3 tỷ)'),
                 F('Nợ phải trả', 12095, 'tỷ đồng', '31/03/2026', ('cafef0726',), 'trung_binh', '"Hơn"; +7,9%'),
                 F('Tài sản cố định', 14468, 'tỷ đồng', '31/03/2026', ('cafef0726',), 'trung_binh', '"Khoảng"; 49% tổng tài sản'),
                 F('Vốn điều lệ', 9282, 'tỷ đồng', '07/2026', ('cafef0726',), 'trung_binh', '"Khoảng"; trước đợt thưởng 5.563 tỷ'),
                 F('Quỹ đầu tư phát triển', 3719, 'tỷ đồng', '31/12/2025', ('tcct0526', 'cafef0726'), ghi='Dùng toàn bộ để thưởng cổ phiếu')]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=17475.1, don_vi='tỷ đồng', ky='30/09/2026', nguon=['bpl1126'], tin_cay='trung_binh', cong_thuc='30.433,7 − 12.958,6'),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu suy ra', gia_tri=0.36, don_vi='lần', ky='30/09/2026', nguon=['bpl1126'], tin_cay='trung_binh', cong_thuc='6.231,5 / 17.475,1'),
                 dict(chi_tieu='Tổng tài sản đầu năm suy ra', gia_tri=28309.9, don_vi='tỷ đồng', ky='31/12/2025', nguon=['bpl0626'], tin_cay='trung_binh', cong_thuc='29.542,2 − 1.232,3'),
                 dict(chi_tieu='LNST 9T/2026 so cùng kỳ', gia_tri=-16.8, don_vi='%', ky='9T/2026', nguon=['bpl1126', 'pvd9t25'], tin_cay='trung_binh', cong_thuc='560,1 / 673 − 1'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST 9T/2026', gia_tri=70, don_vi='%', ky='9T/2026', nguon=['bpl1126'], tin_cay='cao', cong_thuc='560,1 / 800')]
h.d['hoat_dong'] = [F('Hiệu suất sử dụng giàn khoan', 91, '%', 'Q3/2026', B, ghi='Cùng kỳ 87%'),
                    F('Số giàn thuê vận hành bình quân', 3.7, 'giàn', 'Q3/2026', B, ghi='Cùng kỳ 1,1 giàn'),
                    F('Số giàn thuê vận hành bình quân', 3.1, 'giàn', '6T/2026', ('nqs0926',), ghi='Cùng kỳ 1,1 giàn'),
                    F('Doanh thu mảng khoan', 1980, 'tỷ đồng', 'Q2/2026', ('sb0826', 'nqs0926'), ghi='+46%; biên gộp khoảng 12%'),
                    F('Doanh thu dịch vụ kỹ thuật giếng khoan', 912, 'tỷ đồng', 'Q2/2026', ('sb0826',), ghi='Biên gộp gần 31%'),
                    F('Giá thuê giàn bình quân', 90000, 'USD/ngày', '6T/2026', ('sggp0626', 'bpl0426'), 'trung_binh', '"Khoảng"'),
                    F('Số giàn khoan sở hữu', 8, 'giàn', '07/2026', ('tcct0626', 'nqs0726'), ghi='Sau khi nhận PV DRILLING X'),
                    F('Vốn đầu tư kế hoạch', 4229, 'tỷ đồng', 'Năm 2026', ('bpl0426',), ghi='Gồm giàn tự nâng đa năng (JU10, khoảng 2.252,5 tỷ), thiết bị HWU và thiết bị khác')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Nợ vay tăng nhanh để mua và tái khởi động PV DRILLING IX và X; phần lớn là vay dài hạn. Chưa thấy báo chí nêu trái phiếu đang lưu hành.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do Báo Pháp luật thuật lại; các kỳ trước theo CafeF, BSC.', nguon=['bpl1126', 'sb0826', 'cafef0726'],
        dong=[['Vay và nợ thuê tài chính, 30/09/2026', '6.231,5 tỷ (+41,3% từ đầu năm)', ['bpl1126'], 'cao', False],
              ['Vay dài hạn, 30/09/2026', '5.094,3 tỷ', ['bpl1126'], 'cao', False],
              ['Vay và nợ thuê tài chính ngắn hạn, 30/09/2026', '1.137,2 tỷ', ['bpl1126'], 'cao', False],
              ['Nợ vay, 30/06/2026', '5.474 tỷ', ['sb0826', 'nqs0926'], 'cao', False],
              ['Nợ vay, 31/03/2026', 'khoảng 5.522 tỷ', ['cafef0726'], 'trung_binh', False],
              ['Chi phí lãi vay Q3/2026', '83 tỷ (tăng gần 79%)', ['bpl1126'], 'cao', True],
              ['Chi phí lãi vay 6T/2026', 'khoảng 177 tỷ', ['sb0826'], 'trung_binh', False]],
        ghi='Chưa thấy nguồn nêu trái phiếu đang lưu hành.'),
    chu_thich_tp='Chưa tìm được thông tin trái phiếu doanh nghiệp đang lưu hành.', nguon_tp=[], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Lãi vay tăng', noi_dung='Khoản vay mua giàn PV DRILLING VIII, IX làm chi phí lãi vay quý III tăng gần 79%, kéo LNST quý giảm hơn 70%.', nguon=['bpl1126']),
                 dict(muc='Biên lãi thấp của giàn đi thuê', noi_dung='Số giàn thuê bình quân tăng lên 3,7; mảng khoan có biên gộp giảm mạnh.', nguon=['bpl1126']),
                 dict(muc='Giàn hoạt động ít hơn kế hoạch', noi_dung='Thời gian hoạt động thực tế của PV DRILLING V, VI và IX trong quý III thấp hơn kế hoạch; lãi chênh lệch tỷ giá giảm.', nguon=['bpl1126']),
                 dict(muc='Giá dầu và giá thuê giàn', noi_dung='Kế hoạch 2026 dựa trên Brent 56 USD/thùng và giá thuê khoảng 90.000 USD/ngày, thấp hơn mức cần để đóng giàn mới (khoảng 200.000 USD/ngày cho giàn khoảng 200 triệu USD).', nguon=['bpl0426']),
                 dict(muc='Lịch khoan 2027 chưa kín', noi_dung='PV DRILLING X dự kiến khoan từ Q2/2027 nhưng chưa có hợp đồng công bố.', nguon=['nqs0726'])]
for a in (('2025-09', 'Giàn PV DRILLING VIII bắt đầu khai thác (phục vụ Vietsovpetro)', 'mo_rong', ('tcct0626', 'sggp0426')),
          ('2026-04', 'Giàn PV DRILLING IX vào vận hành thương mại', 'mo_rong', ('sggp0626', 'nqs0726')),
          ('2026-04-21', 'ĐHĐCĐ 2026: kế hoạch doanh thu 11.185 tỷ, LNST 800 tỷ; không chia cổ tức tiền 2025; thưởng cổ phiếu 66,9%; bầu HĐQT nhiệm kỳ mới', 'quan_tri', ('bpl0426', 'bdt0426')),
          ('2026-07-15', 'Chốt quyền nhận cổ phiếu thưởng tỷ lệ 100:66,9 (khoảng 371,9 triệu cổ phiếu)', 'von', ('bpl0626', 'cafef0726')),
          ('2026-07-28', 'Nhận quyền sở hữu giàn tự nâng dự kiến mang tên PV DRILLING X tại Namibia', 'mo_rong', ('nqs0726',)),
          ('2026-07-29', 'Hoàn tất phát hành cổ phiếu thưởng, vốn điều lệ lên khoảng 9.282 tỷ', 'von', ('cafef0726',)),
          ('2026-11-03', 'KQKD Q3/2026: LNST 81,7 tỷ, −70,5%; 9 tháng đạt khoảng 70% kế hoạch lợi nhuận', 'ket_qua', B)):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Doanh thu Q1/2026', cac_so=[('3.401,1 tỷ, +126,3%', 'Báo Pháp luật 25/06', 'bpl0626'), ('khoảng 3.538 tỷ, +105,2%', 'CafeF 29/07', 'cafef0726'), ('khoảng 3.500 tỷ, +130%', 'Báo Pháp luật 21/04 (ĐHĐCĐ)', 'bpl0426')],
                         ket_luan='Dùng 3.401,1 tỷ vì khớp với 6T (6.429) − Q2 (3.028) của BSC; số 3.538 có thể là tổng doanh thu.'),
                    dict(chi_tieu='Doanh thu và LNST Q2, 6T/2026', cac_so=[('Q2 3.028 tỷ; 6T 6.429 tỷ', 'BSC qua Stockbiz', 'sb0826'), ('Q2 3.036 tỷ; 6T 6.437 tỷ', 'Người Quan sát', 'nqs0926')],
                         ket_luan='Lệch 8 tỷ ở cả hai kỳ, có thể do khác dòng doanh thu; dùng số BSC cho biểu đồ.'),
                    dict(chi_tieu='Tăng tổng tài sản nửa đầu 2026', cac_so=[('Hơn 29.800 tỷ, +20% từ đầu năm', 'Người Quan sát', 'nqs0926'), ('Đầu năm khoảng 28.310 tỷ (tự tính từ số 31/03)', 'Báo Pháp luật', 'bpl0626')],
                         ket_luan='29.800 / 28.310 chỉ tăng khoảng 5%; số +20% của Người Quan sát có thể là của nợ vay hoặc so cùng kỳ. Không dùng mức +20%.'),
                    dict(chi_tieu='Nhiệm kỳ HĐQT mới', cac_so=[('2026–2030', 'Báo Pháp luật', 'bpl0426'), ('2026–2031', 'Báo Đầu tư', 'bdt0426')], ket_luan='Chưa xác định; cần đối chiếu nghị quyết ĐHĐCĐ.')]
h.d['chua_co'] = ['Danh sách cổ đông lớn và tỷ lệ của PVN cập nhật năm 2026 (đang dùng 50,41% từ 09/2024).',
                  'LNTT Q2, Q3 và 9T/2026.',
                  'Vốn chủ sở hữu công bố 30/09/2026 (đang là số suy ra).',
                  'Tỷ lệ sở hữu tại các công ty con, liên doanh khác (PVD Offshore, PVD Tech, PVD Logging, PVD Deepwater, Vietubes, BJ-PV Drilling…) và tỷ lệ tại PVD Well Services.',
                  'Giá mua giàn PV DRILLING X và PV DRILLING IX.',
                  'Báo cáo thường niên 2025 (không truy cập được bản phân tích Shinhan 12/03/2026).']
h.save()


# TEN: Tổng Công ty Phân bón Dầu khí Cà Mau
# NGANH: Phân bón (urê, NPK)
# ---------- DCM
h = Ho('DCM', 'Tổng Công ty Phân bón Dầu khí Cà Mau', 'dcm.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1126', 'Báo Pháp luật — Phân bón Cà Mau (DCM): doanh thu quý III/2026 tăng 92%, chi phí tài chính tăng hơn 5 lần', '01/11/2026', 'https://doanhnhan.baophapluat.vn/phan-bon-ca-mau-dcm-doanh-thu-quy-iii-2026-tang-92-chi-phi-tai-chinh-tang-hon-5-lan.html')
h.src('bpl1126b', 'Báo Pháp luật — Lợi nhuận 9 tháng vượt xa chỉ tiêu, Đạm Cà Mau (DCM) nâng mạnh kế hoạch tài chính năm 2026', '12/11/2026', 'https://doanhnhan.baophapluat.vn/loi-nhuan-9-thang-vuot-xa-chi-tieu-dam-ca-mau-dcm-nang-manh-ke-hoach-tai-chinh-nam-2026.html')
h.src('tbtc0726', 'Thời báo Tài chính Việt Nam — Đạm Cà Mau lãi hơn 1.850 tỷ đồng sau 6 tháng', '30/07/2026', 'https://thoibaotaichinhvietnam.vn/dam-ca-mau-lai-hon-1-850-ty-dong-sau-6-thang-201479.html')
h.src('vnb0726', 'VnBusiness — Lãi tăng gần 55%, điều gì khiến dòng tiền của Đạm Cà Mau bất ngờ chuyển sang âm?', '30/07/2026', 'https://vnbusiness.vn/lai-tang-gan-55-dieu-gi-khien-dong-tien-cua-dam-ca-mau-bat-ngo-chuyen-sang-am.html')
h.src('vnb0926', 'VnBusiness — Đạm Cà Mau biến động nhân sự cấp cao ngay trước ĐHCĐ bất thường', '21/09/2026', 'https://vnbusiness.vn/dam-ca-mau-bien-dong-nhan-su-cap-cao-ngay-truoc-dhcd-bat-thuong.html')
h.src('tbtc0926', 'Thời báo Tài chính Việt Nam — PVCFC mở rộng không gian phát triển, gia tăng giá trị bền vững', '21/09/2026', 'https://thoibaotaichinhvietnam.vn/pvcfc-mo-rong-khong-gian-phat-trien-gia-tang-gia-tri-ben-vung-204139.html')
h.src('vne0426', 'VnEconomy — PVCFC: Kiện toàn bộ máy quản trị hướng tới tăng trưởng bền vững', '22/04/2026', 'https://vneconomy.vn/pvcfc-kien-toan-bo-may-quan-tri-huong-toi-tang-truong-ben-vung.htm')
h.src('tp0426', 'Tiền Phong — Lãnh đạo Đạm Cà Mau nói về nguy cơ cạn mỏ khí', '22/04/2026', 'https://tienphong.vn/lanh-dao-dam-ca-mau-noi-ve-nguy-co-can-mo-khi-post1837750.html')
h.src('acbs0426', 'ACBS — DCM: Cập nhật nhanh trước ĐHĐCĐ 2026', '28/04/2026', 'https://acbs.com.vn/acbsmedia/2026/04/DCM_2026-Cap-nhat-nhanh-280426.pdf', 'Công ty chứng khoán')
h.src('acbs0826', 'ACBS — DCM: Cập nhật nhanh KQKD quý II/2026', '05/08/2026', 'https://acbs.com.vn/acbsmedia/2026/08/DCM_Cap-nhat-nhanh-05.08.2026.pdf', 'Công ty chứng khoán')
h.src('dnhn0626', 'Doanh nghiệp Hội nhập — Đạm Cà Mau sắp chi hơn 1.000 tỷ đồng trả cổ tức cho cổ đông trong tháng 7', '29/06/2026', 'https://doanhnghiephoinhap.vn/dam-ca-mau-sap-chi-hon-1000-ty-dong-tra-co-tuc-cho-co-dong-trong-thang-7-141460.html')
h.src('nqs1126', 'Người Quan sát — Xuất khẩu urê tháng 10/2026 tăng gần 50%, Đạm Cà Mau (DCM) vượt xa kế hoạch năm', '19/11/2026', 'https://nguoiquansat.vn/xuat-khau-ure-thang-10-26-tang-gan-50-dam-ca-mau-dcm-vuot-xa-ke-hoach-nam-329099.html')
h.src('h24_1126', '24HMoney — Phân hóa cực lớn tại nhóm phân bón quý III', '12/11/2026', 'https://24hmoney.vn/news/phan-hoa-cuc-lon-tai-nhom-phan-bon-quy-iii-ong-lon-lai-hang-tram-ty-doanh-nghiep-giam-soc-gan-96-c2a2857717.html', 'Tổng hợp thị trường')
h.src('mk1025', 'Mekong ASEAN — Đạm Cà Mau mở rộng quy mô để hoàn thiện chuỗi giá trị', '19/10/2025', 'https://mekongasean.vn/dam-ca-mau-mo-rong-quy-mo-de-hoan-thien-chuoi-gia-tri-47602.html')
h.src('dnse1125', 'DNSE — PVCFC chính thức trở thành Tổng công ty', '13/11/2025', 'https://www.dnse.com.vn/senses/tin-tuc/pvcfc-chinh-thuc-tro-thanh-tong-cong-ty-35156320', 'Tổng hợp thị trường')
h.src('ndt1124', 'Nhà Đầu tư — Đạm Cà Mau báo lãi thấp nhất 4 quý', '01/11/2024', 'https://nhadautu.vn/dam-ca-mau-bao-lai-thap-nhat-4-quy-d90315.html')

h.d['gioi_thieu'] = 'Nhà sản xuất urê hạt đục và NPK tại Cà Mau (thương hiệu PVCFC), dùng khí từ cụm khí – điện – đạm Cà Mau. Tập đoàn Công nghiệp – Năng lượng Quốc gia Việt Nam (PVN) nắm 75,56% vốn. Cuối 2025 công ty đổi tên thành Tổng công ty. Năm 2026 lợi nhuận tăng mạnh nhờ giá urê thế giới tăng vọt sau xung đột Trung Đông và đẩy mạnh xuất khẩu; 9 tháng đã vượt kế hoạch lợi nhuận năm sau khi nâng.'
h.ent('dcm', 'Tổng Công ty Phân bón Dầu khí Cà Mau', 'cong_ty', ma='DCM', san='HOSE', nganh='Phân bón', ngan='Đạm Cà Mau (PVCFC)', trungtam=True,
      mo_ta='Khoảng 529 triệu cổ phiếu lưu hành (2026). Công suất urê 800.000 tấn/năm, NPK Cà Mau 300.000 tấn/năm, NPK Hàn – Việt 360.000 tấn/năm.')
h.ent('pvn', 'Tập đoàn Công nghiệp – Năng lượng Quốc gia Việt Nam (Petrovietnam)', 'nha_nuoc', ngan='PVN', mo_ta='Cổ đông chi phối; cung cấp khí nguyên liệu.')
h.ent('cdk', 'Cổ đông khác (tự do chuyển nhượng)', 'holding', ngan='Cổ đông khác')
h.ent('vtt', 'Văn Tiến Thanh', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('ntt', 'Nguyễn Thanh Tùng', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('kvf', 'Công ty TNHH Phân bón Hàn – Việt (KVF)', 'cong_ty', ngan='Phân bón Hàn – Việt', mo_ta='Nhà máy NPK 360.000 tấn/năm, mua từ Taekwang (Hàn Quốc) 04/2024.')
h.ent('ppc', 'CTCP Bao bì Dầu khí Việt Nam (PPC)', 'cong_ty', ngan='Bao bì Dầu khí')
h.rel('pvn', 'dcm', 'so_huu', 75.56, '05/08/2026', ('acbs0426', 'acbs0826', 'dnhn0626'), ghi='Dự kiến nhận khoảng 799 tỷ cổ tức tiền mặt năm 2025.')
h.rel('cdk', 'dcm', 'so_huu', 24.44, '28/04/2026', ('acbs0426',), 'trung_binh', 'ACBS ghi tỷ lệ cổ phiếu tự do chuyển nhượng 24,4%; không có cổ đông nào khác từ 5% được nêu.')
h.rel('vtt', 'dcm', 'lanh_dao', ngay='22/04/2026', src=('vne0426', 'tp0426'), chuc='Chủ tịch HĐQT nhiệm kỳ 2026–2031', ghi='Trước đó là Thành viên HĐQT kiêm Tổng Giám đốc; thay ông Trần Ngọc Nguyên (PVN điều động).')
h.rel('ntt', 'dcm', 'lanh_dao', ngay='22/04/2026', src=('vne0426', 'tp0426'), chuc='Thành viên HĐQT, Tổng Giám đốc')
h.rel('dcm', 'kvf', 'so_huu', 100, '19/10/2025', ('mk1025', 'ndt1124'), ghi='Hoàn tất mua 100% vốn 04/2024; ghi nhận 167 tỷ lãi mua rẻ năm 2024.')
h.rel('dcm', 'ppc', 'so_huu', None, '13/11/2025', ('dnse1125',), 'trung_binh', 'Nguồn gọi là công ty con, không nêu tỷ lệ.')
h.d['kiem_soat'] = dict(nhom=['pvn'], ten_nhom='Petrovietnam (Nhà nước)', chu_thich_co_dong='ACBS 28/04 và 05/08/2026; Doanh nghiệp Hội nhập 29/06/2026.', nguon_co_dong=['acbs0426', 'acbs0826', 'dnhn0626'],
    ghi_chu='PVN nắm 75,56% vốn, cử người giữ ghế Chủ tịch và Tổng Giám đốc. Phần còn lại (khoảng 24,4%) là cổ phiếu tự do chuyển nhượng; nguồn không nêu cổ đông lớn nào khác.', nguon=['acbs0426', 'vne0426'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 17734, 'tỷ đồng', '9T/2026', ('bpl1126', 'bpl1126b'), ghi='+42,6%; 93,7% kế hoạch đã nâng (18.926 tỷ)'),
               F('Lợi nhuận trước thuế', 2562, 'tỷ đồng', '9T/2026', ('bpl1126', 'bpl1126b'), ghi='+49%; vượt khoảng 6% kế hoạch đã nâng (2.419 tỷ)'),
               F('Lợi nhuận sau thuế', 2284, 'tỷ đồng', '9T/2026', ('bpl1126', 'nqs1126'), ghi='+49,6%; mức cao kỷ lục 9 tháng'),
               F('Tổng tài sản', 19860, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+12,6% so với đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=5286, nguon=['acbs0426', 'acbs0826'], ghi='+55%'),
             dict(ky='Q2/2026', gia_tri=6712.2, nguon=['tbtc0726', 'acbs0826'], ghi='+11,2%'),
             dict(ky='Q3/2026', gia_tri=5741, nguon=['bpl1126', 'bpl1126b'], ghi='+92,1%')]
tc['kqkd'] = [F('Doanh thu thuần', 5741, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='+92,1%'),
              F('Lợi nhuận gộp', 1098, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='+67,3%; biên gộp 19,1% (cùng kỳ 22%)'),
              F('Chi phí tài chính', 144.3, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'h24_1126'), ghi='Gấp hơn 5 lần; lãi vay khoảng 37,4 tỷ'),
              F('Chi phí bán hàng', 358.4, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='+32,2%'),
              F('Chi phí quản lý doanh nghiệp', 154, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='+43,5%'),
              F('Lợi nhuận trước thuế', 501.4, 'tỷ đồng', 'Q3/2026', ('bpl1126',), ghi='+32,4%'),
              F('Lợi nhuận sau thuế', 432.3, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'h24_1126'), ghi='+31,8%'),
              F('Doanh thu thuần', 6712.2, 'tỷ đồng', 'Q2/2026', ('tbtc0726',), ghi='+11,2%'),
              F('Lợi nhuận gộp', 2000.7, 'tỷ đồng', 'Q2/2026', ('tbtc0726',), ghi='+61,3%'),
              F('Chi phí bán hàng', 417.5, 'tỷ đồng', 'Q2/2026', ('tbtc0726',), ghi='+94,7%'),
              F('Chi phí quản lý doanh nghiệp', 451.7, 'tỷ đồng', 'Q2/2026', ('tbtc0726', 'vnb0926'), ghi='+96,9%'),
              F('Lợi nhuận trước thuế', 1187.2, 'tỷ đồng', 'Q2/2026', ('tbtc0726',), ghi='+33,7%'),
              F('Lợi nhuận sau thuế', 1067.4, 'tỷ đồng', 'Q2/2026', ('tbtc0726', 'acbs0826'), ghi='+35,5%'),
              F('Doanh thu thuần', 5286, 'tỷ đồng', 'Q1/2026', ('acbs0426',), ghi='+55%'),
              F('Lợi nhuận sau thuế', 788, 'tỷ đồng', 'Q1/2026', ('acbs0426',), ghi='+91%'),
              F('Doanh thu thuần', 11998.2, 'tỷ đồng', '6T/2026', ('tbtc0726', 'acbs0826'), ghi='+27%'),
              F('Lợi nhuận trước thuế', 2064.9, 'tỷ đồng', '6T/2026', ('tbtc0726', 'vnb0926'), ghi='+53,9%'),
              F('Lợi nhuận sau thuế', 1856.1, 'tỷ đồng', '6T/2026', ('tbtc0726', 'acbs0826'), ghi='+54,7%'),
              F('Doanh thu thuần', 17734, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+42,6%'),
              F('Lợi nhuận trước thuế', 2562, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+49%'),
              F('Lợi nhuận sau thuế', 2284, 'tỷ đồng', '9T/2026', ('bpl1126',), ghi='+49,6%'),
              F('Kế hoạch doanh thu hợp nhất (đã nâng)', 18926, 'tỷ đồng', 'Năm 2026', ('bpl1126b', 'nqs1126'), ghi='Ban đầu 17.615 tỷ; nghị quyết 04/11/2026'),
              F('Kế hoạch lợi nhuận trước thuế (đã nâng)', 2419, 'tỷ đồng', 'Năm 2026', ('bpl1126b',), ghi='Ban đầu 1.320 tỷ'),
              F('Kế hoạch lợi nhuận sau thuế (đã nâng)', 2168, 'tỷ đồng', 'Năm 2026', ('bpl1126b', 'nqs1126'), ghi='Ban đầu 1.182 tỷ'),
              F('Doanh thu hợp nhất', 17033, 'tỷ đồng', 'Năm 2025', ('vne0426', 'tp0426'), ghi='107% kế hoạch; Tiền Phong ghi hơn 17.032 tỷ'),
              F('Lợi nhuận trước thuế hợp nhất', 2207, 'tỷ đồng', 'Năm 2025', ('vne0426', 'tp0426'), ghi='137% kế hoạch'),
              F('Lợi nhuận sau thuế hợp nhất', 1961, 'tỷ đồng', 'Năm 2025', ('tp0426',))]
tc['can_doi'] = [F('Tổng tài sản', 19860, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+12,6% so với đầu năm'),
                 F('Tài sản ngắn hạn', 16453.4, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='Khoảng 83% tổng tài sản'),
                 F('Tiền và tương đương tiền', 3470, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+35%'),
                 F('Đầu tư tài chính ngắn hạn', 4555, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+11,1%'),
                 F('Nợ phải trả', 7977, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+16,5%; nợ ngắn hạn 6.910 tỷ'),
                 F('Vay và nợ thuê tài chính ngắn hạn', 2699, 'tỷ đồng', '30/09/2026', ('bpl1126',), ghi='+21,3%'),
                 F('Tổng tài sản', 21836.6, 'tỷ đồng', '30/06/2026', ('tbtc0726',), ghi='+23,8%'),
                 F('Hàng tồn kho', 5664.1, 'tỷ đồng', '30/06/2026', ('tbtc0726', 'vnb0726'), ghi='Đầu năm 4.808,9 tỷ'),
                 F('Nợ phải trả', 10338.1, 'tỷ đồng', '30/06/2026', ('tbtc0726', 'vnb0726'), ghi='+50,9%; gồm cổ tức phải trả 1.052 tỷ'),
                 F('Vốn chủ sở hữu', 11498.5, 'tỷ đồng', '30/06/2026', ('tbtc0726',), ghi='+6,5%; lợi nhuận chưa phân phối 2.081,5 tỷ'),
                 F('Tổng tài sản', 17643.6, 'tỷ đồng', '31/12/2025', ('tbtc0726',)),
                 F('Nợ phải trả', 6849.3, 'tỷ đồng', '31/12/2025', ('tbtc0726', 'vnb0726'))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=11883, don_vi='tỷ đồng', ky='30/09/2026', nguon=['bpl1126'], tin_cay='trung_binh', cong_thuc='19.860 − 7.977'),
                 dict(chi_tieu='Nợ phải trả / Vốn chủ sở hữu', gia_tri=0.67, don_vi='lần', ky='30/09/2026', nguon=['bpl1126'], tin_cay='trung_binh', cong_thuc='7.977 / 11.883'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST đã nâng', gia_tri=105.4, don_vi='%', ky='9T/2026', nguon=['bpl1126', 'bpl1126b'], tin_cay='cao', cong_thuc='2.284 / 2.168'),
                 dict(chi_tieu='Lợi nhuận trước thuế Q3/2026 suy ra từ lũy kế', gia_tri=497.1, don_vi='tỷ đồng', ky='Q3/2026', nguon=['bpl1126', 'tbtc0726'], tin_cay='trung_binh', cong_thuc='2.562 − 2.064,9 (lệch 4,3 tỷ so với số quý 501,4)')]
h.d['hoat_dong'] = [F('Tiêu thụ urê lũy kế', 811410, 'tấn', '10T/2026', ('nqs1126',), ghi='Xuất khẩu 440.200 tấn, nội địa 371.210 tấn'),
                    F('Tiêu thụ urê', 70400, 'tấn', 'Tháng 10/2026', ('nqs1126',), ghi='−10% so với tháng trước; xuất khẩu 26.990 tấn (+49%)'),
                    F('Kế hoạch sản lượng urê quy đổi (đã nâng)', 950000, 'tấn', 'Năm 2026', ('bpl1126b',), ghi='Ban đầu 926.000 tấn'),
                    F('Sản lượng urê', 966730, 'tấn', 'Năm 2025', ('vne0426',), ghi='Kỷ lục'),
                    F('Giá urê thế giới đỉnh', 850, 'USD/tấn', '04/2026', ('acbs0826',), 'trung_binh', '"Khoảng"; bình quân 2025 khoảng 410 USD/tấn'),
                    F('Thị phần phân bón nội địa', 10.62, '%', 'Năm 2024', ('mk1025',), ghi='Theo BCTN 2024')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Nợ vay gần như toàn bộ là vay ngắn hạn ngân hàng tài trợ vốn lưu động; tiền và đầu tư ngắn hạn (khoảng 8.000 tỷ) lớn hơn nợ vay.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất do báo chí thuật lại.', nguon=['bpl1126', 'tbtc0726', 'vnb0726'],
        dong=[['Vay và nợ thuê tài chính ngắn hạn, 30/09/2026', '2.699 tỷ (+21,3% so với đầu năm)', ['bpl1126'], 'cao', False],
              ['Vay ngắn hạn, 30/06/2026', '3.565,7 tỷ (đầu năm 2.225,6 tỷ)', ['tbtc0726', 'vnb0726'], 'cao', False],
              ['Vay dài hạn, 30/06/2026', '24,2 tỷ', ['tbtc0726'], 'cao', False],
              ['Chi phí lãi vay Q3/2026', 'khoảng 37,4 tỷ (gần gấp đôi cùng kỳ)', ['bpl1126'], 'trung_binh', False],
              ['Chi phí lãi vay Q2/2026', '32,3 tỷ (cùng kỳ 18 tỷ)', ['tbtc0726'], 'cao', False],
              ['Nợ ròng / EBITDA', '0,9 lần (2025)', ['acbs0826'], 'cao', False]]),
    chu_thich_tp='Chưa thấy trái phiếu đang lưu hành trong các nguồn đã đọc.', nguon_tp=['bpl1126'], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Nguồn khí nguyên liệu', noi_dung='Mỏ PM3-CAA đang suy giảm; lãnh đạo nói khí đủ đến khoảng 2028, PVN đàm phán đưa mỏ Nam Du – U Minh, Khánh Mỹ – Đầm Dơi vào cấp khí 2028–2030; lâu dài có thể phải dùng LNG.', nguon=['tp0426', 'tbtc0926', 'acbs0426']),
                 dict(muc='Giá urê biến động', noi_dung='Giá urê tăng vọt lên khoảng 850–900 USD/tấn sau xung đột Trung Đông rồi giảm; ACBS lưu ý tăng trưởng nửa cuối năm chậm hơn và giá cao có thể làm giảm cầu trong nước.', nguon=['acbs0826', 'tp0426']),
                 dict(muc='Biên lợi nhuận và chi phí', noi_dung='Quý III biên gộp giảm từ 22% xuống 19,1%, chi phí tài chính gấp hơn 5 lần, chi phí bán hàng và quản lý tăng 32–44%.', nguon=['h24_1126', 'bpl1126']),
                 dict(muc='Vốn lưu động', noi_dung='Dòng tiền kinh doanh 6T/2026 âm 1.041,6 tỷ do phải thu tăng khoảng 2.683 tỷ và tồn kho tăng gần 870 tỷ; vay ngắn hạn tăng hơn 60%.', nguon=['vnb0726']),
                 dict(muc='Dư cung nội địa', noi_dung='Bốn nhà máy urê trong nước có công suất khoảng 2,6 triệu tấn/năm, cao hơn nhu cầu 1,8–2 triệu tấn, nên phụ thuộc xuất khẩu.', nguon=['tp0426'])]
for a in (('2024-04', 'Hoàn tất mua 100% Phân bón Hàn – Việt (KVF) từ Taekwang', 'mua_ban', ('mk1025', 'ndt1124')),
          ('2025-11', 'Đổi tên thành Tổng công ty Phân bón Dầu khí Cà Mau sau ĐHĐCĐ bất thường', 'quan_tri', ('dnse1125', 'mk1025')),
          ('2026-04-22', 'ĐHĐCĐ 2026: ông Văn Tiến Thanh làm Chủ tịch HĐQT thay ông Trần Ngọc Nguyên; ông Nguyễn Thanh Tùng làm Tổng Giám đốc; kế hoạch doanh thu 17.615 tỷ, LNTT 1.320 tỷ', 'quan_tri', ('vne0426', 'tp0426')),
          ('2026-04-28', 'KQKD Q1/2026: doanh thu 5.286 tỷ (+55%), LNST 788 tỷ (+91%)', 'ket_qua', ('acbs0426',)),
          ('2026-07-10', 'Chốt danh sách nhận cổ tức tiền mặt 20% năm 2025 (hơn 1.058 tỷ), trả dự kiến 21/07', 'co_tuc', ('dnhn0626',)),
          ('2026-07-30', 'KQKD 6 tháng: LNST 1.856 tỷ (+54,7%)', 'ket_qua', ('tbtc0726',)),
          ('2026-09-17', 'Ông Nguyễn Tuấn Anh thôi Phó Tổng Giám đốc', 'quan_tri', ('vnb0926',)),
          ('2026-09-23', 'ĐHĐCĐ bất thường (dự kiến): định hướng đến 2050, bổ sung khí mỏ Nam Du – U Minh vào hợp đồng mua khí, kiện toàn HĐQT', 'quan_tri', ('tbtc0926', 'vnb0926')),
          ('2026-11-01', 'KQKD 9 tháng: doanh thu 17.734 tỷ (+42,6%), LNTT 2.562 tỷ (+49%)', 'ket_qua', ('bpl1126',)),
          ('2026-11-04', 'HĐQT nâng kế hoạch 2026: doanh thu 18.926 tỷ, LNTT 2.419 tỷ, LNST 2.168 tỷ', 'ke_hoach', ('bpl1126b', 'nqs1126')),
          ('2026-11-19', 'Lũy kế 10 tháng tiêu thụ 811.410 tấn urê, xuất khẩu vượt 60% kế hoạch năm', 'hoat_dong', ('nqs1126',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Doanh thu 6T và 9T/2026', cac_so=[('11.998,2 tỷ (6T, doanh thu thuần)', 'Thời báo Tài chính, ACBS', 'tbtc0726'), ('12.312,1 tỷ (6T)', 'VnBusiness', 'vnb0926'), ('17.734 tỷ (9T, doanh thu thuần)', 'Báo Pháp luật', 'bpl1126'), ('18.305 tỷ (9T, doanh thu bán hàng)', 'Người Quan sát', 'nqs1126')], ket_luan='Số lớn hơn nhiều khả năng là doanh thu bán hàng trước giảm trừ; dùng doanh thu thuần.'),
                    dict(chi_tieu='Tên Chủ tịch HĐQT', cac_so=[('Văn Tiến Thanh', 'VnEconomy', 'vne0426'), ('Văn Tiến Thanh', 'Tiền Phong', 'tp0426'), ('Vũ Tiến Thanh', 'VnBusiness', 'vnb0926')], ket_luan='Hai nguồn ghi Văn Tiến Thanh (Tổng Giám đốc cũ); coi "Vũ" là lỗi gõ.'),
                    dict(chi_tieu='LNTT Q3/2026', cac_so=[('501,4 tỷ (số quý)', 'Báo Pháp luật', 'bpl1126'), ('497,1 tỷ (9T 2.562 − 6T 2.064,9, tự tính)', 'Thời báo Tài chính + Báo Pháp luật', 'tbtc0726')], ket_luan='Lệch 4,3 tỷ, có thể do điều chỉnh số 6T sau soát xét; dùng số quý đã công bố.'),
                    dict(chi_tieu='LNST Q3/2026', cac_so=[('432,3 tỷ', 'Báo Pháp luật 01/11', 'bpl1126'), ('430 tỷ (lợi nhuận ròng)', 'Báo Pháp luật 12/11', 'bpl1126b')], ket_luan='Lệch nhỏ do làm tròn hoặc phần cổ đông thiểu số; dùng 432,3 tỷ.')]
h.d['chua_co'] = ['Kết quả biểu quyết ĐHĐCĐ bất thường 23/09/2026 và tên thành viên HĐQT mới được bầu.', 'Vốn chủ sở hữu 30/09/2026 công bố trực tiếp (đang suy ra 11.883 tỷ).', 'LNTT Q1/2026 công bố trực tiếp.', 'Tỷ lệ sở hữu tại CTCP Bao bì Dầu khí Việt Nam và danh sách đầy đủ công ty con, liên kết.', 'Danh sách cổ đông lớn khác ngoài PVN (nếu có) theo báo cáo quản trị 2026.', 'Giá khí đầu vào 2026 và điều khoản hợp đồng khí mới.']
h.save()


# TEN: CTCP Tập đoàn KIDO
# NGANH: Thực phẩm thiết yếu (dầu ăn, thực phẩm đóng gói)
# ---------- KDC
h = Ho('KDC', 'CTCP Tập đoàn KIDO', 'kdc.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Tập đoàn KIDO (KDC): lợi nhuận quý III tăng gấp 4 lần nhờ thương vụ thoái vốn mảng kem', '31/10/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-kido-kdc-loi-nhuan-quy-iii-tang-gap-4-lan-nho-thuong-vu-thoai-von-mang-kem.html')
h.src('bpl1126', 'Báo Pháp luật — Tập đoàn KIDO (KDC) nhận án phạt từ UBCKNN, lợi nhuận 9 tháng vẫn bứt phá 151% nhờ thoái vốn', '07/11/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-kido-kdc-nhan-an-phat-tu-ubcknn-loi-nhuan-9-thang-van-but-pha-151-nho-thoai-von.html')
h.src('bpl0926', 'Báo Pháp luật — Lãi trước thuế bán niên của KIDO (KDC) tăng mạnh sau soát xét', '03/09/2026', 'https://doanhnhan.baophapluat.vn/lai-truoc-thue-ban-nien-cua-kido-kdc-tang-manh-sau-soat-xet.html')
h.src('mk0926', 'Mekong ASEAN — Lợi nhuận Kido tăng mạnh sau soát xét 6 tháng đầu năm 2026', '03/09/2026', 'https://mekongasean.vn/loi-nhuan-kido-tang-manh-sau-soat-xet-6-thang-dau-nam-2026-59181.html')
h.src('bpl0926b', 'Báo Pháp luật — KIDO Group (KDC) thoái vốn mảng kem, nhượng lại quyền sở hữu thương hiệu Merino và Celano', '19/09/2026', 'https://doanhnhan.baophapluat.vn/kido-group-kdc-thoai-von-mang-kem-nhuong-lai-quyen-so-huu-thuong-hieu-merino-va-celano.html')
h.src('dnse0826', 'DNSE (theo Mekong ASEAN) — Lãi quý 2 giảm 60%, Kido mới hoàn thành 13% kế hoạch lợi nhuận năm', '03/08/2026', 'https://www.dnse.com.vn/senses/tin-tuc/lai-quy-2-giam-60-kido-moi-hoan-thanh-13-ke-hoach-loi-nhuan-nam-35258588', 'Tổng hợp thị trường')
h.src('dnse0726', 'DNSE — BCTC quý 2/2026 KDC: lũy kế LNST công ty mẹ đạt 7,12 tỷ đồng', '31/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/bctc-quy-22026-kdc-q1-bu-dap-q2-luy-ke-loi-nhuan-sau-thue-cong-ty-me-dat-712-ty-dong-35255337', 'Tổng hợp thị trường')
h.src('bpl0526', 'Báo Pháp luật — ĐHĐCĐ KIDO (KDC) 2026: tái cấu trúc mạnh tay, hé lộ kế hoạch IPO Tường An, Thọ Phát', '29/05/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-kido-kdc-2026-tai-cau-truc-manh-tay-san-sang-loai-bo-nhan-su-mu-ai-va-he-lo-ke-hoach-ipo-tuong-an-tho-phat.html')
h.src('vnf0526', 'VietnamFinance — KIDO thận trọng với kế hoạch 2026, kỳ vọng tăng trưởng từ mở rộng ngành hàng và AI', '28/05/2026', 'https://vietnamfinance.vn/kido-than-trong-voi-ke-hoach-2026-ky-vong-tang-truong-tu-mo-rong-nganh-hang-va-ai-d145439.html')
h.src('ndt0526', 'Nhà Đầu tư — CEO Tập đoàn KIDO: sẽ có đột phá vào cuối năm 2026 hoặc đầu 2027', '28/05/2026', 'https://nhadautu.vn/ceo-tap-doan-kido-seco-dot-pha-vao-cuoi-nam-2026-hoac-dau-2027-d105282.html')
h.src('tl0626', 'The Leader — KIDO mạnh tay "đại phẫu" hệ sinh thái', '02/06/2026', 'https://theleader.vn/kido-manh-tay-dai-phau-he-sinh-thai-d46177.html')
h.src('bpl0226', 'Báo Pháp luật — Tập đoàn KIDO (KDC) chốt phương án chi 750 tỷ đồng mua lại cổ phiếu sau một năm lỡ hẹn mục tiêu tài chính', '15/02/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-kido-kdc-chot-phuong-an-chi-750-ty-dong-mua-lai-co-phieu-sau-mot-nam-lo-hen-muc-tieu-tai-chinh.html')
h.src('bpl0326', 'Báo Pháp luật — KIDO (KDC) đổi lịch họp ĐHĐCĐ 2026, Phó Tổng Giám đốc thoái sạch vốn trước đợt mua lại 14,5 triệu cổ phiếu', '27/03/2026', 'https://doanhnhan.baophapluat.vn/kido-kdc-doi-lich-hop-dhdcd-2026-pho-tong-giam-doc-thoai-sach-von-truoc-dot-mua-lai-14-5-trieu-co-phieu.html')
h.src('bpl0526b', 'Báo Pháp luật — Vợ Chủ tịch KIDO (KDC) mua hụt cổ phiếu, doanh nghiệp rục rịch chi hàng trăm tỷ gom cổ phiếu quỹ', '25/05/2026', 'https://doanhnhan.baophapluat.vn/vo-chu-tich-kido-kdc-mua-hut-co-phieu-doanh-nghiep-ruc-rich-chi-hang-tram-ty-gom-co-phieu-quy.html')
h.src('mk0526', 'Mekong ASEAN — Vợ chủ tịch Kido muốn mua thêm 1,5 triệu cổ phiếu KDC', '26/05/2026', 'https://mekongasean.vn/vo-chu-tich-kido-muon-mua-them-15-trieu-co-phieu-kdc-55593.html')
h.src('dnse0726b', 'DNSE — Kido đã mua lại hơn 13 triệu cổ phiếu với giá hơn 50.000 đồng/cp', '07/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/kido-da-mua-lai-hon-13-trieu-co-phieu-voi-gia-hon-50000-dongcp-35244144', 'Tổng hợp thị trường')
h.src('cafef1226', 'CafeF — Một thành viên HĐQT Kido đăng ký mua 1 triệu cổ phiếu KDC', '16/12/2026', 'https://cafef.vn/mot-thanh-vien-hdqt-kido-dang-ky-mua-1-trieu-co-phieu-kdc-188261216065629791.chn')
h.src('cafef1026', 'CafeF — Nhóm nhà đầu tư VinaCapital giảm sở hữu tại Kido xuống dưới 6%', '27/10/2026', 'https://cafef.vn/nhom-nha-dau-tu-vinacapital-giam-so-huu-tai-kido-xuong-duoi-6-188261027141958992.chn')
h.src('vnb1026', 'VnBusiness — Cổ đông ngoại liên tiếp giảm sở hữu giữa lúc KIDO tái cấu trúc mảng kem', '27/10/2026', 'https://vnbusiness.vn/co-dong-ngoai-lien-tiep-giam-so-huu-giua-luc-kido-tai-cau-truc-mang-kem.html')
h.src('dnse0826b', 'DNSE — Cổ đông ngoại Star Pacifica không còn là cổ đông lớn của Kido', '25/08/2026', 'https://www.dnse.com.vn/senses/tin-tuc/co-dong-ngoai-star-pacifica-khong-con-la-co-dong-lon-cua-kido-35276856', 'Tổng hợp thị trường')
h.src('sb0125', 'Stockbiz — KDC: gia đình Chủ tịch Trần Kim Thành đang sở hữu bao nhiêu cổ phần tại KIDO (theo báo cáo quản trị 2024)', '23/01/2025', 'https://stockbiz.vn/tin-tuc/kdc-gia-dinh-chu-tich-tran-kim-thanh-dang-so-huu-bao-nhieu-co-phan-tai-kido/30360602', 'Tổng hợp thị trường')
h.src('vnb1225', 'VnBusiness — Kido bị phạt và truy thu thuế hơn 3,7 tỷ đồng, tiền mặt giảm mạnh', '18/12/2025', 'https://vnbusiness.vn/kido-bi-phat-va-truy-thu-thue-hon-37-ty-dong-tien-mat-giam-manh.html')
h.src('ndt1125', 'Nhà Đầu tư — Tập đoàn KIDO bán tiếp 49% vốn KDF giá 2.500 tỷ đồng', '03/11/2025', 'https://nhadautu.vn/tap-doan-kido-ban-tiep-49-von-kdf-gia-2500-ty-dong-d100455.html')
h.src('vs_tln', 'Vietstock — Hồ sơ lãnh đạo Trần Lệ Nguyên (danh sách người có liên quan)', 'truy cập 12/2026', 'https://finance.vietstock.vn/lanh-dao-doanh-nghiep/tran-le-nguyen/3244.htm', 'Tổng hợp thị trường')

h.d['gioi_thieu'] = 'Tập đoàn thực phẩm thiết yếu TP.HCM của gia đình ông Trần Kim Thành và ông Trần Lệ Nguyên, nay chủ yếu kinh doanh dầu ăn (Tường An, Vocarimex, KIDO Nhà Bè) và thực phẩm đóng gói, phân phối qua Thọ Phát; có thêm trung tâm thương mại (Hùng Vương Plaza, Vạn Hạnh Mall qua Bắc Bình) và quỹ đất TP.HCM. Năm 2026 KIDO gần như rút khỏi mảng kem (bán cho Nutifood, còn 14,7% Nuti KD), mua lại khoảng 13,46 triệu cổ phiếu quỹ và tái cấu trúc mảng dầu để niêm yết lại Tường An. Lợi nhuận 9T/2026 tăng mạnh chủ yếu nhờ thoái vốn.'
h.ent('kdc', 'CTCP Tập đoàn KIDO', 'holding', ma='KDC', san='HOSE', nganh='Thực phẩm thiết yếu', ngan='KIDO', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 2.898 tỷ đồng; 13,46 triệu cổ phiếu quỹ, 276,3 triệu cổ phiếu có quyền biểu quyết (12/2026).')
h.ent('tkt', 'Trần Kim Thành', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tln', 'Trần Lệ Nguyên', 'ca_nhan', vai='Phó Chủ tịch HĐQT, Tổng Giám đốc')
h.ent('vbl', 'Vương Bửu Linh', 'ca_nhan', vai='Thành viên HĐQT, Phó TGĐ', an_vai=True)
h.ent('vnx', 'Vương Ngọc Xiềm', 'ca_nhan', vai='Thành viên HĐQT, Phó TGĐ', an_vai=True)
h.ent('ppk', 'Công ty TNHH MTV PPK', 'holding', ngan='PPK', mo_ta='Ông Trần Kim Thành là người đại diện theo pháp luật (theo báo cáo quản trị 2024).')
h.ent('kinv', 'Công ty TNHH Kido Investment', 'holding', ngan='Kido Investment')
h.ent('vcg', 'Nhóm quỹ VinaCapital (Liva Holdings, Vina QSR)', 'holding', ngan='Nhóm VinaCapital', nuoc_ngoai=True)
h.ent('star', 'Star Pacifica Pte. Ltd.', 'holding', ngan='Star Pacifica', nuoc_ngoai=True)
for i, t, n, ma in (('tac', 'CTCP Dầu thực vật Tường An', 'Tường An', 'TAC'),
                    ('voc', 'Tổng Công ty Công nghiệp Dầu thực vật Việt Nam (Vocarimex)', 'Vocarimex', 'VOC'),
                    ('nhabe', 'CTCP KIDO Nhà Bè', 'KIDO Nhà Bè', None),
                    ('hvp', 'Hùng Vương Plaza', 'Hùng Vương Plaza', None),
                    ('bacbinh', 'CTCP Đầu tư Xây dựng Bắc Bình (vận hành Vạn Hạnh Mall)', 'Bắc Bình', None),
                    ('nutikd', 'CTCP Thực phẩm Quốc tế Nuti KD (trước là KIDO Foods, KDF)', 'Nuti KD (mảng kem cũ)', None),
                    ('thophat', 'Thọ Phát', 'Thọ Phát', None)):
    k = dict(ngan=n)
    if ma: k.update(ma=ma)
    h.ent(i, t, 'cong_ty', **k)
h.ent('nutifood', 'CTCP Thực phẩm Dinh dưỡng Nutifood', 'cong_ty', ngan='Nutifood', vai='Bên mua mảng kem')

h.rel('tln', 'kdc', 'so_huu', 12.73, '06/02/2026', ('dnse0826b', 'sb0125'), 'trung_binh', 'Khoảng 36,9 triệu cổ phiếu, cổ đông lớn nhất theo BCTN 2025 (DNSE thuật lại, không nêu tỷ lệ). Tỷ lệ tự tính trên khoảng 289,8 triệu cổ phiếu trước đợt mua cổ phiếu quỹ; báo cáo quản trị 2024 ghi 12,74%.', cach_tinh='36,9 / 289,8')
h.rel('ppk', 'kdc', 'so_huu', 8.6, '31/12/2024', ('sb0125',), 'trung_binh', 'Số cuối 2024; chưa có số cập nhật 2026.')
h.rel('kinv', 'kdc', 'so_huu', 6.94, '31/12/2024', ('sb0125',), 'trung_binh', 'Hơn 20,1 triệu cổ phiếu, số cuối 2024; chưa có số cập nhật 2026.')
h.rel('vcg', 'kdc', 'so_huu', 5.42, '22/10/2026', ('cafef1026', 'vnb1026'), ghi='Gần 15 triệu cổ phiếu sau khi Liva Holdings bán 1,9 triệu cổ phiếu (Liva còn 4,47%, Vina QSR 0,95%).')
h.rel('star', 'kdc', 'so_huu', 4.9487, '14/08/2026', ('dnse0826b', 'vnb1026'), ghi='Gần 13,7 triệu cổ phiếu sau khi bán 250.000 cổ phiếu; không còn là cổ đông lớn.')
h.rel('vnx', 'kdc', 'so_huu', 1.65, '16/12/2026', ('cafef1226',), ghi='4,57 triệu cổ phiếu; đăng ký mua thêm 1 triệu cổ phiếu từ 21/12/2026 đến 18/01/2027.')
h.rel('vbl', 'kdc', 'so_huu', 1.197, '22/05/2026', ('bpl0526b', 'mk0526'), ghi='Gần 3,5 triệu cổ phiếu sau khi mua 674.300/2 triệu cổ phiếu đăng ký; đăng ký mua thêm 1,5 triệu cổ phiếu trong 01–29/06/2026 (kết quả chưa có).')
h.rel('tkt', 'kdc', 'so_huu', 0.31, '31/12/2024', ('sb0125',), 'trung_binh', '896.322 cổ phiếu, số cuối 2024.')
h.rel('tkt', 'ppk', 'lanh_dao', ngay='31/12/2024', src=('sb0125',), chuc='Người đại diện theo pháp luật', tin='trung_binh')
h.rel('tkt', 'kdc', 'lanh_dao', ngay='28/05/2026', src=('bpl0526', 'vnf0526'), chuc='Chủ tịch HĐQT')
h.rel('tln', 'kdc', 'lanh_dao', ngay='28/05/2026', src=('bpl0526', 'vnf0526', 'vs_tln'), chuc='Phó Chủ tịch HĐQT, Tổng Giám đốc')
h.rel('vbl', 'kdc', 'lanh_dao', ngay='26/05/2026', src=('mk0526',), chuc='Thành viên HĐQT, Phó Tổng Giám đốc')
h.rel('vnx', 'kdc', 'lanh_dao', ngay='16/12/2026', src=('cafef1226',), chuc='Thành viên HĐQT, Phó Tổng Giám đốc')
h.rel('tln', 'tac', 'lanh_dao', ngay='12/2026', src=('vs_tln',), chuc='Chủ tịch HĐQT', tin='trung_binh')
h.rel('vbl', 'tkt', 'gia_dinh', ngay='26/05/2026', src=('mk0526', 'bpl0526b'), ghi='Vợ ông Trần Kim Thành.')
h.rel('tln', 'tkt', 'gia_dinh', ngay='12/2026', src=('vs_tln', 'sb0125'), ghi='Em trai ông Trần Kim Thành.')
h.rel('vnx', 'tln', 'gia_dinh', ngay='12/2026', src=('vs_tln', 'sb0125'), ghi='Vợ ông Trần Lệ Nguyên.')
h.rel('kdc', 'tac', 'so_huu', 72.39, '02/06/2026', ('tl0626',), ghi='Phương án tái cấu trúc: KIDO nâng lên tối thiểu 97%; Tường An tăng vốn từ 338,8 tỷ lên hơn 3.188 tỷ để hoán đổi cổ phần Vocarimex.')
h.rel('kdc', 'voc', 'so_huu', 93.85, '02/06/2026', ('tl0626',), ghi='Theo phương án mới, Tường An sẽ nắm 93% Vocarimex.')
h.rel('kdc', 'nhabe', 'so_huu', 51, '02/06/2026', ('tl0626', 'bpl0526'), ghi='Theo phương án mới, Vocarimex sẽ nắm 99% KIDO Nhà Bè.')
h.rel('voc', 'tac', 'so_huu', 27, '05/2026', ('bpl0526',), 'trung_binh', 'Vocarimex sẽ thoái toàn bộ khoảng 27% vốn tại Tường An theo phương án tái cấu trúc.')
h.rel('kdc', 'hvp', 'so_huu', 75.39, '2024', ('ndt0526',), 'trung_binh', 'Nâng lên 75,39% năm 2024.')
h.rel('kdc', 'bacbinh', 'so_huu', 40.05, '2025', ('ndt0526', 'mk0926'), 'trung_binh', 'Hoàn tất mua 40,05% năm 2025; công ty liên kết.')
h.rel('kdc', 'nutikd', 'so_huu', 14.7, '18/09/2026', ('bpl0926b', 'vnb1026'), ghi='Không còn là công ty liên kết sau khi bán cho Nutifood (trước đó 49%).')
h.rel('nutifood', 'nutikd', 'so_huu', None, '18/09/2026', ('bpl0926b', 'bpl1026'), 'trung_binh', 'Bên mua phần vốn KIDO bán ra; nguồn không nêu tổng tỷ lệ Nutifood đang nắm.')
h.rel('kdc', 'thophat', 'so_huu', None, '05/2026', ('bpl0526', 'tl0626'), 'trung_binh', 'Công ty phân phối của KIDO, dự kiến niêm yết; nguồn không nêu tỷ lệ.')
h.d['kiem_soat'] = dict(nhom=['tln', 'tkt', 'vbl', 'vnx', 'ppk', 'kinv'], ten_nhom='Gia đình ông Trần Kim Thành – Trần Lệ Nguyên', chu_thich_co_dong='Kết hợp BCTN 2025 (06/02/2026), báo cáo quản trị 2024 và các báo cáo giao dịch 2026.', nguon_co_dong=['dnse0826b', 'sb0125', 'cafef1226', 'bpl0526b'],
    ghi_chu='Hai anh em ông Trần Kim Thành (Chủ tịch) và ông Trần Lệ Nguyên (TGĐ, khoảng 12,7%) cùng vợ và các công ty liên quan (PPK, Kido Investment) là nhóm kiểm soát. Tỷ lệ PPK, Kido Investment và ông Thành là số cuối 2024 nên con số cộng gộp chỉ mang tính tham khảo. Theo BCTN 2025, năm cổ đông lớn nắm hơn 118,6 triệu cổ phiếu, khoảng 41%. Cổ đông ngoại Star Pacifica, Liva Holdings lần lượt xuống dưới 5% trong 08 và 10/2026; nhóm VinaCapital còn 5,42%.', nguon=['dnse0826b', 'sb0125', 'cafef1026'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 6916, 'tỷ đồng', '9T/2026', ('bpl1126', 'bpl1026'), ghi='+5%; khoảng 58% kế hoạch 12.000 tỷ'),
               F('Lợi nhuận sau thuế', 317.3, 'tỷ đồng', '9T/2026', ('bpl1126',), 'trung_binh', 'Tăng khoảng 151%; Báo Pháp luật 31/10 ghi 284,3 tỷ, xem đối chiếu'),
               F('Tổng tài sản', 12828, 'tỷ đồng', '30/06/2026', ('bpl0926', 'mk0926'), ghi='−7,7% so với đầu năm (sau soát xét)'),
               F('Tiền và tương đương tiền', 450, 'tỷ đồng', '30/06/2026', ('bpl0926', 'dnse0826'), ghi='−71% (đầu năm 1.542 tỷ)')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=2481.6, nguon=['vnf0526', 'tl0626', 'dnse0826'], ghi='+16%; VietnamFinance ghi "gần 2.482"', cach_tinh='= 6T (4.345,4) − Q2 (1.863,8)', tin_cay='trung_binh'),
             dict(ky='Q2/2026', gia_tri=1863.8, nguon=['dnse0826'], ghi='−7,3%'),
             dict(ky='Q3/2026', gia_tri=2570, nguon=['bpl1026', 'bpl1126'], ghi='"Hơn 2.570 tỷ"; +5,8%', tin_cay='trung_binh')]
tc['kqkd'] = [F('Doanh thu thuần', 2570, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), 'trung_binh', '"Hơn"; +5,8%'),
              F('Lợi nhuận gộp', 522.5, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), ghi='+10,6%; biên gộp 20,3% (cùng kỳ 19,4%)'),
              F('Doanh thu tài chính', 383.8, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), ghi='Gấp 10,7 lần (cùng kỳ 35,9 tỷ), chủ yếu từ thoái vốn mảng kem'),
              F('Lợi nhuận sau thuế', 217, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), ghi='Cùng kỳ 66,7 tỷ'),
              F('Doanh thu thuần', 1863.8, 'tỷ đồng', 'Q2/2026', ('dnse0826',), ghi='−7,3%'),
              F('Lợi nhuận gộp', 408.2, 'tỷ đồng', 'Q2/2026', ('dnse0826',), ghi='+9,8%; biên gộp 21,9%'),
              F('Lợi nhuận trước thuế', 52.9, 'tỷ đồng', 'Q2/2026', ('dnse0826',), ghi='−60%; theo BCTC tự lập, trước soát xét'),
              F('LNST thuộc cổ đông công ty mẹ', -6, 'tỷ đồng', 'Q2/2026', ('dnse0726',), ghi='BCTC tự lập'),
              F('Doanh thu thuần', 2481.6, 'tỷ đồng', 'Q1/2026', ('vnf0526', 'dnse0826'), 'trung_binh', '+16%', cach='= 6T (4.345,4) − Q2 (1.863,8)'),
              F('Lợi nhuận trước thuế', 38, 'tỷ đồng', 'Q1/2026', ('vnf0526', 'bpl0526'), ghi='Cùng kỳ lỗ 47 tỷ'),
              F('Lợi nhuận sau thuế', 32, 'tỷ đồng', 'Q1/2026', ('vnf0526',), ghi='Cùng kỳ lỗ hơn 67 tỷ'),
              F('Doanh thu thuần', 4345.4, 'tỷ đồng', '6T/2026', ('dnse0826', 'bpl0926'), ghi='+4,5%'),
              F('Lợi nhuận gộp', 873, 'tỷ đồng', '6T/2026', ('bpl0926b',), ghi='Tăng gần 20%'),
              F('Lợi nhuận trước thuế (sau soát xét)', 148.7, 'tỷ đồng', '6T/2026', ('bpl0926', 'mk0926'), ghi='Tự lập 90,6 tỷ; thêm gần 57 tỷ lãi từ Nuti KD; +76%'),
              F('Lợi nhuận sau thuế (sau soát xét)', 100, 'tỷ đồng', '6T/2026', ('bpl0926b',), 'trung_binh', '"Khoảng"; +74%'),
              F('Lãi từ công ty liên doanh, liên kết (sau soát xét)', 121.5, 'tỷ đồng', '6T/2026', ('mk0926',), ghi='LG Vina Cosmetics 25 tỷ, Bắc Bình 40 tỷ, Nuti KD gần 57 tỷ'),
              F('Doanh thu thuần', 6916, 'tỷ đồng', '9T/2026', ('bpl1126', 'bpl1026'), ghi='+5%; Báo Pháp luật 31/10 ghi 6.915,7 tỷ'),
              F('Lợi nhuận sau thuế', 317.3, 'tỷ đồng', '9T/2026', ('bpl1126',), 'trung_binh', 'Tăng khoảng 151%'),
              F('Doanh thu kế hoạch', 12000, 'tỷ đồng', 'Năm 2026', ('bpl0526', 'vnf0526', 'tl0626'), ghi='Chưa gồm ngành hàng mới'),
              F('LNTT kế hoạch', 700, 'tỷ đồng', 'Năm 2026', ('bpl0526', 'vnf0526'), ghi='Gần đi ngang so với 2025'),
              F('Doanh thu thuần', 9054, 'tỷ đồng', 'Năm 2025', ('bpl0226',), ghi='+8,7%; khoảng 70% kế hoạch 13.000 tỷ'),
              F('Lợi nhuận trước thuế', 721, 'tỷ đồng', 'Năm 2025', ('bpl0226',), ghi='Gấp 6,8 lần 2024; khoảng 90% kế hoạch 800 tỷ'),
              F('Lợi nhuận sau thuế', 587, 'tỷ đồng', 'Năm 2025', ('bpl0226',), ghi='Gấp 8,7 lần 2024'),
              F('Doanh thu thuần', 6586.2, 'tỷ đồng', '9T/2025', ('vnb1225',), ghi='Nền so sánh'),
              F('Lợi nhuận sau thuế', 126.6, 'tỷ đồng', '9T/2025', ('vnb1225',), ghi='Nền so sánh'),
              F('Lợi nhuận sau thuế', 66.7, 'tỷ đồng', 'Q3/2025', ('vnb1225',), ghi='Nền so sánh')]
tc['can_doi'] = [F('Tổng tài sản', 12828, 'tỷ đồng', '30/06/2026', ('bpl0926', 'mk0926'), ghi='Sau soát xét; −7,7%'),
                 F('Tài sản ngắn hạn', 5327, 'tỷ đồng', '30/06/2026', ('bpl0926',), ghi='−20%'),
                 F('Tiền và tương đương tiền', 450, 'tỷ đồng', '30/06/2026', ('bpl0926', 'dnse0826'), ghi='Đầu năm 1.542 tỷ'),
                 F('Tài sản dài hạn', 7501, 'tỷ đồng', '30/06/2026', ('bpl0926',), ghi='+4%'),
                 F('Đầu tư tài chính dài hạn', 2761, 'tỷ đồng', '30/06/2026', ('bpl0926',)),
                 F('Tài sản cố định', 2450, 'tỷ đồng', '30/06/2026', ('bpl0926',)),
                 F('Nợ phải trả', 6576, 'tỷ đồng', '30/06/2026', ('bpl0926', 'mk0926'), ghi='+6,6%; nợ ngắn hạn 5.542 tỷ'),
                 F('Vay ngắn hạn', 3516, 'tỷ đồng', '30/06/2026', ('bpl0926', 'mk0926'), 'trung_binh', '"Hơn"'),
                 F('Đầu tư vào dự án Lavenue Crown (8–12 Lê Duẩn)', 1069.5, 'tỷ đồng', '31/03/2026', ('ndt0526',), ghi='Đã trích lập dự phòng 753,7 tỷ'),
                 F('Vốn điều lệ', 2898, 'tỷ đồng', '12/2026', ('cafef1226', 'bpl0326'), 'trung_binh', '"Hơn"; cổ phiếu quỹ 13,46 triệu'),
                 F('Tổng tài sản', 13074.9, 'tỷ đồng', '30/09/2025', ('vnb1225',), ghi='Nền so sánh'),
                 F('Vốn chủ sở hữu', 7277.2, 'tỷ đồng', '30/09/2025', ('vnb1225',), ghi='Nền so sánh')]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=6252, don_vi='tỷ đồng', ky='30/06/2026', nguon=['bpl0926', 'mk0926'], tin_cay='trung_binh', cong_thuc='12.828 − 6.576'),
                 dict(chi_tieu='Nợ phải trả / vốn chủ sở hữu suy ra', gia_tri=1.05, don_vi='lần', ky='30/06/2026', nguon=['bpl0926'], tin_cay='trung_binh', cong_thuc='6.576 / 6.252'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch doanh thu 9T/2026', gia_tri=57.6, don_vi='%', ky='9T/2026', nguon=['bpl1126', 'bpl0526'], tin_cay='cao', cong_thuc='6.916 / 12.000'),
                 dict(chi_tieu='Tăng LNST 9T/2026 so cùng kỳ', gia_tri=150.6, don_vi='%', ky='9T/2026', nguon=['bpl1126', 'vnb1225'], tin_cay='trung_binh', cong_thuc='317,3 / 126,6 − 1'),
                 dict(chi_tieu='Tỷ lệ cổ phiếu quỹ / tổng cổ phiếu', gia_tri=4.6, don_vi='%', ky='12/2026', nguon=['cafef1226'], tin_cay='trung_binh', cong_thuc='13,46 / (276,3 + 13,46)')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Nợ vay chủ yếu là vay ngắn hạn ngân hàng cho vốn lưu động mảng dầu ăn; tiền mặt giảm mạnh sau đợt mua cổ phiếu quỹ khoảng 677 tỷ.',
    co_cau=dict(ky='30/06/2026', chu_thich='Theo BCTC bán niên 2026 do báo chí thuật lại.', nguon=['bpl0926', 'mk0926', 'dnse0826'],
        dong=[['Vay ngắn hạn, 30/06/2026 (sau soát xét)', 'hơn 3.516 tỷ', ['bpl0926', 'mk0926'], 'trung_binh', False],
              ['Vay ngắn hạn, 30/06/2026 (tự lập)', '3.515,4 tỷ (+7,5% từ đầu năm)', ['dnse0826'], 'cao', False],
              ['Nợ ngắn hạn, 30/06/2026', '5.542 tỷ', ['bpl0926'], 'cao', False],
              ['Tiền và tương đương tiền, 30/06/2026', '450 tỷ (đầu năm 1.542 tỷ)', ['bpl0926'], 'cao', True]],
        ghi='Vay dài hạn và số dư nợ vay 30/09/2026 chưa có trong nguồn đã đọc.'),
    chu_thich_tp='Chưa tìm được thông tin trái phiếu đang lưu hành.', nguon_tp=[], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Lợi nhuận dựa vào thoái vốn', noi_dung='Lợi nhuận quý III/2026 tăng chủ yếu nhờ doanh thu tài chính 383,8 tỷ từ thương vụ bán mảng kem; quý II, LNST công ty mẹ âm 6 tỷ.', nguon=['bpl1026', 'dnse0726']),
                 dict(muc='Thanh khoản giảm', noi_dung='Tiền và tương đương tiền 30/06/2026 giảm 71% còn 450 tỷ, trong khi vay ngắn hạn hơn 3.516 tỷ; công ty đã chi khoảng 677 tỷ mua cổ phiếu quỹ.', nguon=['bpl0926', 'dnse0726b']),
                 dict(muc='Số liệu thay đổi sau soát xét', noi_dung='LNTT 6T/2026 tăng từ 90,6 tỷ lên 148,7 tỷ sau soát xét do bổ sung lãi từ Nuti KD; LNST 9T giữa các bài báo cũng lệch.', nguon=['bpl0926', 'mk0926']),
                 dict(muc='Tuân thủ', noi_dung='Bị UBCKNN phạt 65 triệu đồng (quyết định 663/QĐ-XPHC ngày 30/10/2026) vì mua cổ phiếu quỹ dưới khối lượng tối thiểu; cuối 2025 bị phạt và truy thu thuế hơn 3,7 tỷ.', nguon=['bpl1126', 'cafef1226', 'vnb1225']),
                 dict(muc='Dự án bất động sản', noi_dung='Khoản đầu tư 1.069,5 tỷ vào dự án Lavenue Crown đã trích lập dự phòng 753,7 tỷ; các khu đất vàng TP.HCM đang xin chuyển đổi công năng, chưa ghi nhận lợi nhuận trong 2026.', nguon=['ndt0526', 'bpl0526']),
                 dict(muc='Kế hoạch tham vọng', noi_dung='Kế hoạch doanh thu 12.000 tỷ cao hơn 2025 khoảng 30%; sau 9 tháng mới đạt khoảng 58%. Năm 2025 cũng chỉ đạt khoảng 70% kế hoạch doanh thu.', nguon=['bpl0526', 'bpl1126', 'bpl0226'])]
for a in (('2025-11', 'HĐQT tìm đối tác bán 49% KDF, giá dự kiến 2.500 tỷ', 'tai_cau_truc', ('ndt1125',)),
          ('2025-12-15', 'HĐQT thông qua phương án chuyển nhượng 49% KDF cho Nutifood', 'tai_cau_truc', ('bpl0926b',)),
          ('2026-02-25', 'Ông Trần Quốc Nguyên (TV HĐQT, Phó TGĐ) bắt đầu bán toàn bộ 189.742 cổ phiếu, hoàn tất 24/03/2026', 'quan_tri', ('bpl0326',)),
          ('2026-03-06', 'ĐHĐCĐ bất thường thông qua mua lại tối đa 14,49 triệu cổ phiếu để giảm vốn', 'von', ('bpl0326', 'bpl0226')),
          ('2026-05-28', 'ĐHĐCĐ 2026: kế hoạch doanh thu 12.000 tỷ, LNTT 700 tỷ; cổ tức tiền 10%; tái cấu trúc mảng dầu, dự kiến niêm yết Tường An và Thọ Phát', 'quan_tri', ('bpl0526', 'vnf0526', 'tl0626')),
          ('2026-06-30', 'Kết thúc mua cổ phiếu quỹ: 13,46 triệu cổ phiếu, giá bình quân 50.288 đồng, khoảng 677 tỷ', 'von', ('dnse0726b', 'cafef1226')),
          ('2026-08-14', 'Star Pacifica bán 250.000 cổ phiếu, xuống 4,9487%', 'co_dong', ('dnse0826b',)),
          ('2026-09-03', 'BCTC bán niên soát xét: LNTT 148,7 tỷ, cao hơn bản tự lập 64%', 'ket_qua', ('bpl0926', 'mk0926')),
          ('2026-09-18', 'Hoàn tất bán phần lớn vốn Nuti KD (mảng kem) cho Nutifood, còn 14,7%; trả lại 34 nhãn hiệu gồm Merino, Celano', 'tai_cau_truc', ('bpl0926b', 'vnb1026')),
          ('2026-10-22', 'Liva Holdings (VinaCapital) bán 1,9 triệu cổ phiếu, xuống 4,47%', 'co_dong', ('cafef1026',)),
          ('2026-10-30', 'UBCKNN phạt 65 triệu đồng vì vi phạm khi mua cổ phiếu quỹ', 'phap_ly', ('bpl1126', 'cafef1226')),
          ('2026-10-31', 'KQKD Q3/2026: LNST 217 tỷ, doanh thu tài chính gấp 10,7 lần', 'ket_qua', ('bpl1026',)),
          ('2026-12-21', 'Bà Vương Ngọc Xiềm bắt đầu đợt đăng ký mua 1 triệu cổ phiếu (đến 18/01/2027)', 'co_dong', ('cafef1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='LNST 9T/2026', cac_so=[('317,3 tỷ, +151%', 'Báo Pháp luật 07/11', 'bpl1126'), ('284,3 tỷ, +246%', 'Báo Pháp luật 31/10', 'bpl1026')],
                         ket_luan='Dùng 317,3 tỷ: khớp với 6T sau soát xét (khoảng 100 tỷ) + Q3 (217 tỷ), và 317,3 / 126,6 (9T/2025) ≈ +151%. Số 284,3 tỷ có thể là LNST công ty mẹ hoặc bản trước điều chỉnh, chưa xác định.'),
                    dict(chi_tieu='Tổng tài sản và nợ phải trả 30/06/2026', cac_so=[('12.828 / 6.576 tỷ', 'Báo Pháp luật, Mekong ASEAN (sau soát xét)', 'bpl0926'), ('12.755 / 6.252,7 tỷ', 'DNSE theo Mekong ASEAN (tự lập)', 'dnse0826')],
                         ket_luan='Khác bản báo cáo: dùng số sau soát xét.'),
                    dict(chi_tieu='Kết quả năm 2025', cac_so=[('Doanh thu 9.054 tỷ, LNTT 721 tỷ', 'Báo Pháp luật 02/2026 (BCTC Q4)', 'bpl0226'), ('Doanh thu 9.292 tỷ, LNTT 727 tỷ', 'Báo Pháp luật 05/2026 (ĐHĐCĐ)', 'bpl0526')],
                         ket_luan='Có thể khác phạm vi (doanh thu thuần hay tổng doanh thu) hoặc số kiểm toán; chưa xác định. Dùng số BCTC Q4 cho bảng.'),
                    dict(chi_tieu='Doanh thu Q1/2026', cac_so=[('gần 2.482 tỷ, +16%', 'VietnamFinance', 'vnf0526'), ('2.532 tỷ, +15%', 'Báo Pháp luật (ĐHĐCĐ)', 'bpl0526')],
                         ket_luan='Dùng 2.481,6 tỷ vì khớp 6T (4.345,4) − Q2 (1.863,8).'),
                    dict(chi_tieu='Số cổ phiếu của Star Pacifica', cac_so=[('19,4 triệu cổ phiếu (06/02/2026, BCTN 2025)', 'DNSE', 'dnse0826b'), ('hơn 13,9 triệu cổ phiếu trước khi bán 14/08/2026', 'DNSE, Stockbiz', 'dnse0826b')],
                         ket_luan='Nguồn không giải thích khoản chênh 5,5 triệu cổ phiếu; dùng số sau giao dịch 08/2026.')]
h.d['chua_co'] = ['Danh sách cổ đông lớn và tỷ lệ cập nhật 2026 của PPK, Kido Investment, ông Trần Kim Thành (đang dùng số 31/12/2024).',
                  'LNTT và LNST cổ đông công ty mẹ Q3/2026, 9T/2026.',
                  'Bảng cân đối 30/09/2026 (tổng tài sản, vốn chủ, nợ vay).',
                  'Giá bán phần vốn Nuti KD cho Nutifood năm 2026 và lãi thoái vốn ghi nhận.',
                  'Tỷ lệ sở hữu tại Thọ Phát, LG Vina Cosmetics; tiến độ hoán đổi cổ phần Tường An – Vocarimex.',
                  'Kết quả đợt đăng ký mua 1,5 triệu cổ phiếu của bà Vương Bửu Linh (06/2026).']
h.save()


# TEN: Tổng Công ty Phân bón và Hóa chất Dầu khí – CTCP
# NGANH: Phân bón và hóa chất
# ---------- DPM
h = Ho('DPM', 'Tổng Công ty Phân bón và Hóa chất Dầu khí – CTCP', 'dpm.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl0526', 'Báo Pháp luật — Đạm Phú Mỹ (DPM) báo lãi quý I/2026 tăng gần gấp đôi cùng kỳ', '05/05/2026', 'https://doanhnhan.baophapluat.vn/dam-phu-my-dpm-bao-lai-quy-i-2026-tang-gan-gap-doi-cung-ky.html')
h.src('tp0526', 'Tiền Phong — PVFCCo - Phú Mỹ (DPM) đặt doanh thu 17.600 tỷ đồng và tăng tốc chuyển dịch xanh', '08/05/2026', 'https://tienphong.vn/pvfcco-phu-my-dpm-dat-doanh-thu-17-600-ty-dong-va-tang-toc-chuyen-dich-xanh-post1841682.html')
h.src('tct0426', 'Tạp chí Công Thương — PVFCCo - Phú Mỹ đặt mục tiêu doanh thu 17.600 tỷ đồng, tăng tốc chuyển dịch xanh', '23/04/2026', 'https://tapchicongthuong.vn/pvfcco-phu-my-dat-muc-tieu-doanh-thu-17-600-ty-dong--tang-toc-chuyen-dich-xanh-512418.htm')
h.src('tct0426b', 'Tạp chí Công Thương — PVFCCo tái bổ nhiệm lãnh đạo cấp cao, tăng cường ổn định quản trị', '14/04/2026', 'https://tapchicongthuong.vn/pvfcco-tai-bo-nhiem-lanh-dao-cap-cao--tang-cuong-on-dinh-quan-tri-510062.htm')
h.src('bpl0326', 'Báo Pháp luật — Phân bón và Hóa chất Dầu khí (DPM) đặt mục tiêu lãi năm 2026 đạt 680 tỷ đồng, sắp chi nghìn tỷ trả cổ tức', '31/03/2026', 'https://doanhnhan.baophapluat.vn/phan-bon-va-hoa-chat-dau-khi-dpm-dat-muc-tieu-lai-nam-2026-dat-680-ty-dong-sap-chi-nghin-ty-tra-co-tuc.html')
h.src('bpl0726', 'Báo Pháp luật — Sản lượng tiêu thụ vượt mốc 970.000 tấn, Đạm Phú Mỹ (DPM) chốt quyền chia cổ tức 15% bằng tiền mặt', '17/07/2026', 'https://doanhnhan.baophapluat.vn/san-luong-tieu-thu-vuot-moc-970-000-tan-dam-phu-my-dpm-chot-quyen-chia-co-tuc-15-bang-tien-mat.html')
h.src('nqs0726', 'Người Quan sát — Giá urê tăng mạnh, Đạm Phú Mỹ (DPM) báo lãi đột biến, ôm hơn 10.000 tỷ đồng tiền gửi ngân hàng', '30/07/2026', 'https://nguoiquansat.vn/gia-ure-tang-manh-dam-phu-my-dpm-bao-lai-dot-bien-om-hon-10-000-ty-dong-tien-gui-ngan-hang-307425.html')
h.src('acbs0826', 'ACBS — DPM: Cập nhật nhanh KQKD quý II/2026', '05/08/2026', 'https://acbs.com.vn/acbsmedia/2026/08/DPM_Cap-nhat-nhanh-05.08.2026.pdf', 'Công ty chứng khoán')
h.src('sb0826', 'Stockbiz (dẫn KIS) — DPM: lộ lý do khiến Đạm Phú Mỹ khó lặp lại mức lãi kỷ lục ở quý II', '20/08/2026', 'https://stockbiz.vn/tin-tuc/dpm-lo-ly-do-khien-dam-phu-my-kho-lap-lai-muc-lai-ky-luc-o-quy-ii/41514250', 'Tổng hợp thị trường')
h.src('nqs0826', 'Người Quan sát — Đạm Phú Mỹ (DPM) lập công ty con vốn 220 tỷ đồng', '18/08/2026', 'https://nguoiquansat.vn/dam-phu-my-dpm-lap-cong-ty-con-von-220-ty-dong-311234.html')
h.src('vnb1026', 'VnBusiness — 9 tháng đầu năm 2026: PVFCCo – Phú Mỹ duy trì đà tăng trưởng, mở rộng không gian phát triển', '23/10/2026', 'https://vnbusiness.vn/9-thang-dau-nam-2026-pvfcco-phu-my-duy-tri-da-tang-truong-mo-rong-khong-gian-phat-trien.html')
h.src('h24_1026', '24HMoney (VDSC) — DPM: Doanh thu tăng nhưng lợi nhuận giảm 83%, biên lợi nhuận đã tạo đáy?', '31/10/2026', 'https://24hmoney.vn/posts/-c55a2852549.html', 'Tổng hợp thị trường')
h.src('cafef1126', 'CafeF — 9 tháng đã hoàn thành gấp đôi mục tiêu lợi nhuận cả năm, ông lớn ngành phân bón tăng 113% kế hoạch năm 2026', '05/11/2026', 'https://cafef.vn/9-thang-da-hoan-thanh-gap-doi-muc-tieu-loi-nhuan-ca-nam-ong-lon-nganh-phan-bon-tang-113-ke-hoach-nam-2026-188261105105540776.chn')
h.src('bpl1126', 'Báo Pháp luật — PVFCCo – Phú Mỹ nâng kế hoạch lợi nhuận 2026 lên 1.445 tỷ đồng', '05/11/2026', 'https://doanhnhan.baophapluat.vn/pvfcco-phu-my-nang-ke-hoach-loi-nhuan-2026-len-1-445-ty-dong.html')
h.src('inv1126', 'Investify — Đạm Phú Mỹ nâng kế hoạch lãi gấp đôi, lãi quý III giảm 81%', '05/11/2026', 'https://investify.vn/blog/2026-11-05-dam-phu-my-nang-ke-hoach-lai', 'Tổng hợp thị trường')
h.src('dbnd1126', 'Đại biểu Nhân dân — Công bố và trao quyết định bổ nhiệm Phó Tổng Giám đốc PVFCCo - Phú Mỹ', '04/11/2026', 'https://daibieunhandan.vn/cong-bo-va-trao-quyet-dinh-bo-nhiem-pho-tong-giam-doc-pvfcco-phu-my-10441831.html')
h.src('h24_1126', '24HMoney — Phân hóa cực lớn tại nhóm phân bón quý III', '12/11/2026', 'https://24hmoney.vn/news/phan-hoa-cuc-lon-tai-nhom-phan-bon-quy-iii-ong-lon-lai-hang-tram-ty-doanh-nghiep-giam-soc-gan-96-c2a2857717.html', 'Tổng hợp thị trường')
h.src('bm1126', 'Báo Mới — PVFCCo lãi quý III giảm hơn 80%, đem 9.100 tỷ đồng gửi ngân hàng', '23/11/2026', 'https://baomoi.com/pvfcco-lai-quy-iii-giam-hon-80-dem-9-100-ty-dong-gui-ngan-hang-c56579741.epi', 'Tổng hợp thị trường')
h.src('h24_1226', '24HMoney — DPM cuối năm 2026 có gì?', '08/12/2026', 'https://24hmoney.vn/news/dpm-cuoi-nam-2026-co-gi-c30a2867699.html', 'Tổng hợp thị trường')
h.src('abs0326', 'ABS — DPM: Báo cáo cập nhật', '27/03/2026', 'https://www.abs.vn/wp-content/uploads/2026/03/DPM_260327_Note-1.pdf', 'Công ty chứng khoán')

h.d['gioi_thieu'] = 'Nhà sản xuất urê Phú Mỹ, NPK, UFC85 và hóa chất (PVFCCo), nhà máy tại Phú Mỹ, dùng khí do PVN cung cấp với giá neo theo dầu FO Singapore. PVN nắm 59,59% vốn. Năm 2026 lãi lớn nửa đầu năm nhờ giá urê tăng vọt, nhưng quý III lợi nhuận giảm hơn 80% khi giá khí tăng nhanh hơn giá bán; công ty vẫn nâng kế hoạch LNST năm lên 1.445 tỷ. Giữ hơn 9.000 tỷ tiền và tiền gửi.'
h.ent('dpm', 'Tổng Công ty Phân bón và Hóa chất Dầu khí – CTCP', 'cong_ty', ma='DPM', san='HOSE', nganh='Phân bón và hóa chất', ngan='Đạm Phú Mỹ (PVFCCo)', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 6.800 tỷ đồng (679.925.021 cổ phiếu, 31/12/2025).')
h.ent('pvn', 'Tập đoàn Công nghiệp – Năng lượng Quốc gia Việt Nam (Petrovietnam)', 'nha_nuoc', ngan='PVN', mo_ta='Cổ đông chi phối; cung cấp khí nguyên liệu.')
h.ent('cdk', 'Cổ đông khác', 'holding', ngan='Cổ đông khác')
h.ent('nxh', 'Nguyễn Xuân Hòa', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('pct', 'Phan Công Thành', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('hcpm', 'Công ty TNHH Hóa chất Phú Mỹ', 'cong_ty', ngan='Hóa chất Phú Mỹ', mo_ta='Vốn điều lệ 220 tỷ đồng, sản xuất và bán buôn hóa chất cơ bản (08/2026).')
h.ent('vnpoly', 'CTCP Hóa dầu và Xơ sợi Đình Vũ (VNPOLY)', 'cong_ty', ngan='Xơ sợi Đình Vũ', mo_ta='Công ty liên kết; DPM có nghĩa vụ bảo lãnh trả thay khoảng 57,5 triệu USD cho PVN.')
h.rel('pvn', 'dpm', 'so_huu', 59.59, '05/08/2026', ('acbs0826',))
h.rel('cdk', 'dpm', 'so_huu', 40.41, '05/08/2026', ('acbs0826',), 'trung_binh', 'Phần còn lại sau PVN (tự tính); nguồn không nêu cổ đông lớn khác.')
h.rel('nxh', 'dpm', 'lanh_dao', ngay='04/11/2026', src=('tct0426', 'tct0426b', 'dbnd1126'), chuc='Chủ tịch HĐQT, Bí thư Đảng ủy')
h.rel('pct', 'dpm', 'lanh_dao', ngay='23/04/2026', src=('tct0426', 'tp0526'), chuc='Tổng Giám đốc')
h.rel('dpm', 'hcpm', 'so_huu', 100, '18/08/2026', ('nqs0826',), ghi='Góp toàn bộ bằng tiền.')
h.rel('dpm', 'vnpoly', 'gop_von', None, '27/03/2026', ('abs0326',), 'trung_binh', 'Công ty liên kết, nguồn không nêu tỷ lệ.')
h.rel('dpm', 'vnpoly', 'bao_dam', None, '27/03/2026', ('abs0326',), ghi='Nghĩa vụ bảo lãnh: trả PVN khoảng 57,5 triệu USD; đã trích 158,5 tỷ (2024) và 138,3 tỷ (2025), khoảng 46% nghĩa vụ.')
h.d['kiem_soat'] = dict(nhom=['pvn'], ten_nhom='Petrovietnam (Nhà nước)', chu_thich_co_dong='ACBS 05/08/2026.', nguon_co_dong=['acbs0826'],
    ghi_chu='PVN nắm 59,59% vốn, cử người giữ ghế Chủ tịch HĐQT; ĐHĐCĐ 2026 gọi PVN là cổ đông lớn và cam kết cấp khí. Nguồn không nêu cổ đông lớn khác.', nguon=['acbs0826', 'tp0526'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 16737, 'tỷ đồng', '9T/2026', ('cafef1126', 'h24_1226'), ghi='+27%; 90% kế hoạch đã nâng'),
               F('Lợi nhuận trước thuế', 1734, 'tỷ đồng', '9T/2026', ('cafef1126', 'inv1126'), ghi='+57%; 98% kế hoạch đã nâng'),
               F('Lợi nhuận sau thuế', 1371, 'tỷ đồng', '9T/2026', ('cafef1126', 'h24_1126'), ghi='+59%; 95% kế hoạch đã nâng'),
               F('Tổng tài sản', 18383, 'tỷ đồng', '30/09/2026', ('cafef1126',), ghi='+3% so với đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=5623, nguon=['bpl0526'], ghi='+36,5%'),
             dict(ky='Q2/2026', gia_tri=6986, nguon=['nqs0726', 'sb0826'], ghi='+31,8%'),
             dict(ky='Q3/2026', gia_tri=4128, nguon=['h24_1226', 'inv1126'], ghi='+11%; −41% so với Q2')]
tc['kqkd'] = [F('Doanh thu thuần', 4128, 'tỷ đồng', 'Q3/2026', ('h24_1226', 'inv1126', 'h24_1026'), ghi='+11%'),
              F('Lợi nhuận gộp', 581, 'tỷ đồng', 'Q3/2026', ('h24_1026', 'h24_1226'), ghi='−19%; biên gộp 14,1% (cùng kỳ 19,3%, Q2 23,8%)'),
              F('Doanh thu tài chính', 66, 'tỷ đồng', 'Q3/2026', ('h24_1226',), ghi='−43%'),
              F('Lợi nhuận sau thuế', 45, 'tỷ đồng', 'Q3/2026', ('inv1126', 'bm1126', 'h24_1126'), 'trung_binh', '"Khoảng/gần 45 tỷ"; −81% (cùng kỳ 239 tỷ)'),
              F('LNST thuộc cổ đông công ty mẹ', 40.3, 'tỷ đồng', 'Q3/2026', ('h24_1226', 'h24_1026'), ghi='−83%'),
              F('Doanh thu thuần', 6986, 'tỷ đồng', 'Q2/2026', ('nqs0726', 'sb0826'), ghi='+32%'),
              F('Lợi nhuận gộp', 1665, 'tỷ đồng', 'Q2/2026', ('nqs0726', 'sb0826'), ghi='+86%; biên gộp 23,8%'),
              F('Lợi nhuận trước thuế', 1116, 'tỷ đồng', 'Q2/2026', ('nqs0726',), 'trung_binh', '"Khoảng"; +122%'),
              F('Lợi nhuận sau thuế', 916, 'tỷ đồng', 'Q2/2026', ('sb0826', 'acbs0826'), ghi='+121,5%; ACBS ghi 915 tỷ'),
              F('Doanh thu thuần', 5623, 'tỷ đồng', 'Q1/2026', ('bpl0526',), ghi='+36,5%'),
              F('Lợi nhuận gộp', 941, 'tỷ đồng', 'Q1/2026', ('bpl0526',), ghi='+43,7%'),
              F('Lợi nhuận sau thuế', 410.8, 'tỷ đồng', 'Q1/2026', ('bpl0526',), ghi='Khoảng 1,9 lần cùng kỳ'),
              F('Doanh thu thuần', 12609, 'tỷ đồng', '6T/2026', ('nqs0726', 'acbs0826'), ghi='+34%'),
              F('Lợi nhuận trước thuế', 1631, 'tỷ đồng', '6T/2026', ('nqs0726',), 'trung_binh', '"Khoảng"; +116%'),
              F('Lợi nhuận sau thuế', 1326, 'tỷ đồng', '6T/2026', ('acbs0826',), ghi='Khoảng 2,1 lần cùng kỳ'),
              F('Doanh thu thuần', 16737, 'tỷ đồng', '9T/2026', ('cafef1126',), ghi='+27%'),
              F('Lợi nhuận trước thuế', 1734, 'tỷ đồng', '9T/2026', ('cafef1126',), ghi='+57%'),
              F('Lợi nhuận sau thuế', 1371, 'tỷ đồng', '9T/2026', ('cafef1126',), ghi='+59%'),
              F('LNST thuộc cổ đông công ty mẹ', 1348, 'tỷ đồng', '9T/2026', ('bm1126',), 'trung_binh', '"Hơn 1.348 tỷ"; nguồn tổng hợp'),
              F('Kế hoạch doanh thu hợp nhất (đã nâng)', 19000, 'tỷ đồng', 'Năm 2026', ('bpl1126', 'cafef1126'), ghi='Ban đầu 17.600 tỷ; nghị quyết 04/11/2026'),
              F('Kế hoạch LNTT hợp nhất (đã nâng)', 1770, 'tỷ đồng', 'Năm 2026', ('bpl1126', 'cafef1126'), ghi='Ban đầu 850 tỷ'),
              F('Kế hoạch LNST hợp nhất (đã nâng)', 1445, 'tỷ đồng', 'Năm 2026', ('bpl1126', 'cafef1126'), ghi='Ban đầu 680 tỷ'),
              F('Doanh thu thuần', 16564, 'tỷ đồng', 'Năm 2025', ('abs0326',), ghi='+22,7%'),
              F('Lợi nhuận trước thuế', 1352.6, 'tỷ đồng', 'Năm 2025', ('tp0526', 'abs0326'), ghi='330% kế hoạch'),
              F('Lợi nhuận sau thuế', 1095, 'tỷ đồng', 'Năm 2025', ('tp0526',), ghi='Cổ đông công ty mẹ 1.074 tỷ (ABS)')]
tc['can_doi'] = [F('Tổng tài sản', 18383, 'tỷ đồng', '30/09/2026', ('cafef1126',), ghi='+3%'),
                 F('Đầu tư tài chính ngắn hạn', 9100, 'tỷ đồng', '30/09/2026', ('bm1126',), 'trung_binh', '"Hơn 9.100 tỷ", chủ yếu tiền gửi ngân hàng'),
                 F('Tổng tài sản', 18496, 'tỷ đồng', '30/06/2026', ('nqs0726',), 'trung_binh', '"Khoảng"; +4%'),
                 F('Tiền, tương đương tiền và đầu tư ngắn hạn', 10230, 'tỷ đồng', '30/06/2026', ('nqs0726',), 'trung_binh', 'Khoảng 55% tổng tài sản'),
                 F('Nợ phải trả', 6951, 'tỷ đồng', '30/06/2026', ('nqs0726',), 'trung_binh', '"Khoảng"; +11%'),
                 F('Hàng tồn kho', 2627, 'tỷ đồng', '30/06/2026', ('nqs0726',), 'trung_binh', 'Giảm gần 24%'),
                 F('Tổng tài sản', 18156, 'tỷ đồng', '31/03/2026', ('bpl0526',)),
                 F('Tiền và tiền gửi ngân hàng', 9044, 'tỷ đồng', '31/03/2026', ('bpl0526',)),
                 F('Tổng tài sản', 17777, 'tỷ đồng', '31/12/2025', ('abs0326',)),
                 F('Vốn chủ sở hữu', 11533, 'tỷ đồng', '31/12/2025', ('abs0326',)),
                 F('Nợ phải trả', 6244, 'tỷ đồng', '31/12/2025', ('abs0326',)),
                 F('Tiền và tiền gửi ngân hàng', 9003, 'tỷ đồng', '31/12/2025', ('abs0326',))]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', gia_tri=11545, don_vi='tỷ đồng', ky='30/06/2026', nguon=['nqs0726'], tin_cay='trung_binh', cong_thuc='18.496 − 6.951'),
                 dict(chi_tieu='Nợ phải trả / Vốn chủ sở hữu', gia_tri=0.6, don_vi='lần', ky='30/06/2026', nguon=['nqs0726'], tin_cay='trung_binh', cong_thuc='6.951 / 11.545'),
                 dict(chi_tieu='Lợi nhuận trước thuế Q3/2026 suy ra', gia_tri=103, don_vi='tỷ đồng', ky='Q3/2026', nguon=['cafef1126', 'nqs0726'], tin_cay='trung_binh', cong_thuc='9T 1.734 − 6T 1.631'),
                 dict(chi_tieu='Lợi nhuận trước thuế Q1/2026 suy ra', gia_tri=515, don_vi='tỷ đồng', ky='Q1/2026', nguon=['nqs0726', 'tp0526'], tin_cay='trung_binh', cong_thuc='6T 1.631 − Q2 1.116; khớp số ước 515 tỷ tại ĐHĐCĐ'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNTT đã nâng', gia_tri=98, don_vi='%', ky='9T/2026', nguon=['cafef1126'], tin_cay='cao', cong_thuc='1.734 / 1.770')]
h.d['hoat_dong'] = [F('Sản lượng urê Phú Mỹ (quy đổi)', 688000, 'tấn', '9T/2026', ('vnb1026',), 'trung_binh', 'Ước tính; 105% kế hoạch 9 tháng'),
                    F('Sản lượng NPK', 160000, 'tấn', '9T/2026', ('vnb1026',), 'trung_binh', '"Gần"; 115% kế hoạch'),
                    F('Tổng phân bón tiêu thụ', 1210000, 'tấn', '9T/2026', ('vnb1026',), 'trung_binh', '"Hơn"; vượt 22% kế hoạch'),
                    F('Urê xuất khẩu', 163000, 'tấn', '9T/2026', ('vnb1026',), 'trung_binh', '"Gần"'),
                    F('Phân bón kinh doanh (nhập khẩu, thương mại)', 393000, 'tấn', '9T/2026', ('vnb1026',), 'trung_binh', '"Gần"; vượt 80% kế hoạch'),
                    F('Giá khí đầu vào', 11.23, 'USD/mmBTU', 'Q2/2026', ('sb0826',), ghi='+8% so với cùng kỳ (theo KIS)'),
                    F('Sản lượng urê Phú Mỹ', 889200, 'tấn', 'Năm 2025', ('tp0526',)),
                    F('Sản lượng NPK', 203600, 'tấn', 'Năm 2025', ('tp0526',), ghi='+53%')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Toàn bộ nợ vay là vay ngắn hạn tài trợ vốn lưu động; tiền và tiền gửi (hơn 9.000 tỷ) lớn hơn nhiều so với nợ vay. Kế hoạch đầu tư 2026 (gần 1.400 tỷ) dùng toàn bộ vốn chủ.',
    co_cau=dict(ky='30/06/2026', chu_thich='Theo BCTC do báo chí và công ty chứng khoán thuật lại.', nguon=['nqs0726', 'bpl0526', 'abs0326'],
        dong=[['Vay và nợ thuê tài chính ngắn hạn, 30/06/2026', 'khoảng 3.232 tỷ (giảm hơn 22% so với đầu năm)', ['nqs0726'], 'trung_binh', False],
              ['Vay ngắn hạn, 31/03/2026', 'hơn 3.100 tỷ', ['bpl0526'], 'trung_binh', False],
              ['Nợ vay, 31/12/2025', '4.164 tỷ, toàn bộ ngắn hạn', ['abs0326'], 'cao', False],
              ['Nghĩa vụ bảo lãnh VNPOLY', 'khoảng 57,5 triệu USD phải trả PVN; đã thực hiện khoảng 46%', ['abs0326'], 'cao', True],
              ['Nhu cầu vốn đầu tư 2026', 'gần 1.400 tỷ, toàn bộ từ vốn chủ', ['cafef1126', 'bpl1126'], 'cao', False]]),
    chu_thich_tp='Chưa thấy trái phiếu đang lưu hành trong các nguồn đã đọc.', nguon_tp=['abs0326'], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Giá khí đầu vào', noi_dung='Giá khí neo theo dầu FO Singapore; quý III giá khí tăng khoảng 18% trong khi giá urê bán ra giảm khoảng 4%, biên gộp còn 14,1%.', nguon=['inv1126', 'abs0326', 'sb0826']),
                 dict(muc='Giá urê giảm từ đỉnh', noi_dung='Giá urê từ khoảng 850 USD/tấn (04/2026) giảm về khoảng 380–400 USD/tấn; xuất khẩu có thể giảm khi Trung Quốc cấp lại hạn ngạch.', nguon=['acbs0826', 'sb0826', 'h24_1226']),
                 dict(muc='Nghĩa vụ bảo lãnh VNPOLY', noi_dung='Phải trả PVN khoảng 57,5 triệu USD thay VNPOLY; còn trích lập khoảng 29–35 tỷ mỗi quý trong 10–12 quý tới; phải thu liên quan đã trích dự phòng 521,9 tỷ.', nguon=['abs0326']),
                 dict(muc='Nhu cầu nội địa và thời tiết', noi_dung='El Niño có thể làm giảm cầu urê đến đầu 2027; giá phân bón cao có thể làm giảm tiêu thụ trong nước.', nguon=['acbs0826', 'h24_1226']),
                 dict(muc='Chi phí hoạt động tăng', noi_dung='Chi phí quản lý 9 tháng tăng 47%; quý III chi phí bán hàng tăng 21%.', nguon=['inv1126', 'h24_1026'])]
for a in (('2025-12', 'Đưa sản phẩm DAP Phú Mỹ ra thị trường', 'san_pham', ('abs0326',)),
          ('2026-03-31', 'Công bố kế hoạch 2026: doanh thu hơn 17.600 tỷ, LNST 680 tỷ; cổ tức 2025 tiền mặt 15%', 'ke_hoach', ('bpl0326',)),
          ('2026-04-13', 'Tái bổ nhiệm Phó Tổng Giám đốc Tạ Quang Huy và Trần Thị Phương Thảo', 'quan_tri', ('tct0426b',)),
          ('2026-04-23', 'ĐHĐCĐ 2026: thông qua kế hoạch LNTT 850 tỷ, cổ tức 2026 dự kiến 12%; bổ sung ông Cao Chí Kiên, ông Triệu Quốc Tuấn (độc lập) vào HĐQT', 'quan_tri', ('tp0526', 'tct0426')),
          ('2026-05-05', 'KQKD Q1/2026: doanh thu 5.623 tỷ (+36,5%), LNST 410,8 tỷ', 'ket_qua', ('bpl0526',)),
          ('2026-07', 'Chốt danh sách nhận cổ tức tiền mặt 15% năm 2025 (khoảng 1.019 tỷ)', 'co_tuc', ('bpl0726', 'bpl0326')),
          ('2026-07-30', 'KQKD 6 tháng: LNTT khoảng 1.631 tỷ (+116%)', 'ket_qua', ('nqs0726',)),
          ('2026-08-18', 'Lập Công ty TNHH Hóa chất Phú Mỹ, vốn 220 tỷ, sở hữu 100%', 'mo_rong', ('nqs0826',)),
          ('2026-10-31', 'KQKD Q3/2026: LNST cổ đông mẹ khoảng 40 tỷ, −83%', 'ket_qua', ('h24_1026',)),
          ('2026-11-01', 'Ông Lê Trọng Đĩnh Chi làm Phó Tổng Giám đốc, kiêm Giám đốc Nhà máy Đạm Phú Mỹ', 'quan_tri', ('dbnd1126',)),
          ('2026-11-04', 'HĐQT nâng kế hoạch 2026: doanh thu 19.000 tỷ, LNTT 1.770 tỷ, LNST 1.445 tỷ', 'ke_hoach', ('bpl1126', 'cafef1126'))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='LNST Q3/2026', cac_so=[('khoảng 45 tỷ (hợp nhất)', 'Investify, Báo Mới, 24HMoney', 'inv1126'), ('40 tỷ (cổ đông mẹ)', '24HMoney (VDSC) 31/10', 'h24_1026'), ('40,3 tỷ (cổ đông mẹ)', '24HMoney 08/12', 'h24_1226')], ket_luan='Khác phạm vi: 45 tỷ là LNST hợp nhất (1.371 − 1.326), 40 tỷ là phần cổ đông công ty mẹ.'),
                    dict(chi_tieu='LNST 9T/2026', cac_so=[('1.371 tỷ', 'CafeF', 'cafef1126'), ('hơn 1.348 tỷ', 'Báo Mới', 'bm1126')], ket_luan='1.371 tỷ là LNST hợp nhất; 1.348 tỷ nhiều khả năng là phần cổ đông mẹ.'),
                    dict(chi_tieu='Doanh thu năm 2025', cac_so=[('17.074,7 tỷ (tổng doanh thu)', 'Tiền Phong', 'tp0526'), ('16.564 tỷ (doanh thu thuần)', 'ABS', 'abs0326')], ket_luan='Khác phạm vi; dùng doanh thu thuần để so với 2026.'),
                    dict(chi_tieu='Doanh thu Q1/2026', cac_so=[('khoảng 5.706 tỷ (ước tại ĐHĐCĐ)', 'Tiền Phong', 'tp0526'), ('5.623 tỷ (BCTC)', 'Báo Pháp luật', 'bpl0526')], ket_luan='Số ước trước khi có BCTC; dùng 5.623 tỷ.')]
h.d['chua_co'] = ['Vốn chủ sở hữu, nợ phải trả, tiền và nợ vay tại 30/09/2026.', 'LNTT riêng Q1 và Q3/2026 công bố trực tiếp (đang suy ra).', 'Danh sách đầy đủ công ty con (các công ty phân bón vùng miền, bao bì) và tỷ lệ sở hữu; tỷ lệ tại VNPOLY.', 'Cổ đông lớn khác ngoài PVN theo báo cáo quản trị 2026.', 'Ngày chốt và ngày trả cổ tức 2025 chính xác.']
h.save()


# TEN: CTCP Nông nghiệp BAF Việt Nam
# NGANH: Chăn nuôi heo, thức ăn chăn nuôi, thực phẩm
# ---------- BAF
h = Ho('BAF', 'CTCP Nông nghiệp BAF Việt Nam', 'baf.json', phien_ban='2026-12-22'); F = Ho.F
h.src('cafef1026', 'CafeF — BAF báo lãi gần 331 tỷ đồng sau 9 tháng', '30/10/2026', 'https://cafef.vn/baf-bao-lai-gan-331-ty-dong-sau-9-thang-18826103020115074.chn')
h.src('vnf1026', 'VietnamFinance — BAF: Doanh thu quý III bứt phá, mở rộng kênh phân phối thịt sạch', '30/10/2026', 'https://vietnamfinance.vn/baf-doanh-thu-quy-iii-but-pha-mo-rong-kenh-phan-phoi-thit-sach-d152954.html')
h.src('dsc1226', 'Chứng khoán DSC — BAF (Q3/2026): Doanh thu tăng mạnh, lãi vay bào mòn lợi nhuận', '09/12/2026', 'https://www.dsc.com.vn/bao-cao-phan-tich/BAF-Capnhat26Q3', 'Công ty chứng khoán')
h.src('dddn1126', 'Diễn đàn Doanh nghiệp — Phép thử với BAF', '29/11/2026', 'https://diendandoanhnghiep.vn/phep-thu-voi-baf-10188183.html')
h.src('bpl1226', 'Báo Pháp luật — Nông nghiệp BAF Việt Nam (BAF) huy động thành công hơn 608 tỷ đồng từ đợt phát hành cho cổ đông hiện hữu', '03/12/2026', 'https://doanhnhan.baophapluat.vn/nong-nghiep-baf-viet-nam-baf-huy-dong-thanh-cong-hon-608-ty-dong-tu-dot-phat-hanh-cho-co-dong-hien-huu.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ BAF Việt Nam 2026 đặt mục tiêu lãi gấp 8 lần, khởi công trại heo tầng', '23/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-baf-viet-nam-2026-dat-muc-tieu-lai-gap-8-lan-khoi-cong-trai-heo-tang-va-tu-tin-dua-thit-heo-an-chay-canh-tranh-truc-dien.html')
h.src('nqs0826', 'Người Quan sát — BAF gia tăng nợ vay lên 6.200 tỷ đồng để mở rộng hệ thống chăn nuôi, lợi nhuận quý II/2026 giảm sốc 50%', '02/08/2026', 'https://nguoiquansat.vn/baf-gia-tang-no-vay-len-6-200-ty-dong-de-mo-rong-he-thong-chan-nuoi-loi-nhuan-quy-ii-2026-giam-soc-50-307969.html')
h.src('bpl0826', 'Báo Pháp luật — BAF Việt Nam (BAF): doanh thu tăng hơn 54% nhưng lợi nhuận quý II giảm một nửa do chi phí tài chính và mở rộng trang trại', '03/08/2026', 'https://doanhnhan.baophapluat.vn/baf-viet-nam-baf-doanh-thu-tang-hon-54-nhung-loi-nhuan-quy-ii-giam-mot-nua-do-chi-phi-tai-chinh-va-mo-rong-trang-trai.md')
h.src('dnse0726', 'DNSE — BCTC quý 2/2026 BAF: LNST công ty mẹ đạt 104,49 tỷ đồng, giảm 50,26%', '31/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/bctc-quy-22026-baf-loi-nhuan-sau-thue-cong-ty-me-q22026-dat-10449-ty-dong-giam-5026-so-voi-cung-ky-35255546', 'Tổng hợp thị trường')
h.src('tcct0726', 'Tạp chí Công Thương — BAF tăng 61% sản lượng heo 6 tháng đầu năm 2026, đẩy mạnh đầu tư cho chu kỳ tăng trưởng mới', '31/07/2026', 'https://tapchicongthuong.vn/baf-tang-61--san-luong-heo-6-thang-dau-nam-2026--day-manh-dau-tu-cho-chu-ky-tang-truong-moi-538213.htm')
h.src('vnb0926', 'VnBusiness — BAF thêm lãnh đạo mới, lập công ty 100 tỷ khi áp lực nợ vay và định giá cao', '18/09/2026', 'https://vnbusiness.vn/baf-them-lanh-dao-moi-lap-cong-ty-100-ty-khi-ap-luc-no-vay-va-dinh-gia-cao.html')
h.src('bpl0526', 'Báo Pháp luật — BAF Việt Nam thế chấp vốn tại hai công ty con, vay 50 triệu USD từ định chế tài chính Hà Lan', '20/05/2026', 'https://doanhnhan.baophapluat.vn/baf-viet-nam-the-chap-von-tai-hai-cong-ty-con-vay-50-trieu-usd-tu-dinh-che-tai-chinh-ha-lan.html')
h.src('vs0626', 'Vietstock — BAF Viet Nam acquires livestock company in Quang Tri', '02/06/2026', 'https://en.vietstock.vn/2026/06/baf-viet-nam-acquires-livestock-company-in-quang-tri-52011-634632.htm')
h.src('bm0626', 'Báo Mới — BaF Việt Nam (BAF) rót 810 tỷ đồng thành lập 4 công ty con', '22/06/2026', 'https://baomoi.com/baf-viet-nam-baf-rot-810-ty-dong-thanh-lap-4-cong-ty-con-c55450860.epi')
h.src('tl1026', 'The Leader — Siba Holdings giữa áp lực vốn của hệ sinh thái ông Trương Sỹ Bá', '15/10/2026', 'https://theleader.vn/siba-holdings-giua-ap-luc-von-cua-he-sinh-thai-ong-truong-sy-ba-d48078.html')
h.src('vcap0126', 'Vietcap — Báo cáo phân tích BAF: Tiếp tục mở rộng quy mô trang trại; mảng 3F bước vào giai đoạn hái quả', '15/01/2026', 'https://finance.vietstock.vn/downloadedoc/18571', 'Công ty chứng khoán')
h.src('bpl0126', 'Báo Pháp luật — BAF Việt Nam (BAF): doanh thu năm 2025 vượt 5.000 tỷ đồng, quý IV báo lỗ do giá vốn tăng cao', '30/01/2026', 'https://doanhnhan.baophapluat.vn/baf-viet-nam-baf-doanh-thu-nam-2025-vuot-5-000-ty-dong-quy-iv-bao-lo-do-gia-von-tang-cao.html')
h.src('bpl0126b', 'Báo Pháp luật — BAF Việt Nam (BAF) hút thành công 1.000 tỷ đồng trái phiếu, áp lực nợ vay gia tăng, dòng tiền kinh doanh âm kỷ lục', '10/01/2026', 'https://doanhnhan.baophapluat.vn/baf-viet-nam-baf-hut-thanh-cong-1-000-ty-dong-trai-phieu-ap-luc-no-vay-gia-tang-dong-tien-kinh-doanh-am-ky-luc.html')
h.src('dnhn1225', 'Doanh nghiệp Hội nhập — Huy động 1.000 tỷ đồng trái phiếu, Nông nghiệp BAF dùng chiêu đảo nợ để nuôi tham vọng mở rộng hệ thống chăn nuôi', '03/12/2025', 'https://doanhnghiephoinhap.vn/huy-dong-1000-ty-dong-trai-phieu-nong-nghiep-baf-dung-chieu-dao-no-de-nuoi-tham-vong-mo-rong-he-thong-chan-nuoi-122596.html')
h.src('sa1226', 'StockAnalysis — BAF Vietnam Agriculture JSC, bảng cân đối kế toán (FY2025)', '12/2026', 'https://stockanalysis.com/quote/hose/BAF/financials/balance-sheet/', 'Tổng hợp thị trường')

h.d['gioi_thieu'] = 'Doanh nghiệp chăn nuôi heo khép kín 3F (thức ăn, trang trại, thực phẩm) thuộc hệ sinh thái Tân Long của ông Trương Sỹ Bá; CTCP Siba Holdings là cổ đông lớn nhất với 31,47%. Năm 2026 BAF mở rộng nhanh đàn heo (ước khoảng 1 triệu con), doanh thu 9 tháng tăng 63% nhưng lợi nhuận giảm vì lãi vay và giá vốn tăng; nợ vay lên hơn 6.200 tỷ đồng giữa năm.'
h.ent('baf', 'CTCP Nông nghiệp BAF Việt Nam', 'holding', ma='BAF', san='HOSE', nganh='Chăn nuôi heo 3F', ngan='BAF', trungtam=True,
      mo_ta='Vốn điều lệ 3.040,22 tỷ đồng (30/06/2026); sau cổ tức, thưởng cổ phiếu 20%, chào bán 40,5 triệu cổ phiếu và ESOP (06–11/2026) lên hơn 412,3 triệu cổ phiếu, vốn hơn 4.100 tỷ.')
h.ent('siba', 'CTCP Siba Holdings', 'holding', ngan='Siba Holdings', vai='Cổ đông lớn nhất', mo_ta='Pháp nhân nắm vốn tại BAF, SBG và AAN trong hệ sinh thái ông Trương Sỹ Bá.')
h.ent('tanlong', 'Tập đoàn Tân Long', 'holding', ngan='Tân Long Group', mo_ta='Thương mại nông sản, nguyên liệu thức ăn chăn nuôi, chế biến lương thực.')
h.ent('tsb', 'Trương Sỹ Bá', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('bhg', 'Bùi Hương Giang', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('nqt', 'Nguyễn Quốc Toán', 'ca_nhan', vai='Phó Tổng Giám đốc (từ 15/09/2026)', an_vai=True)
h.ent('nvp', 'Nguyễn Văn Phú', 'ca_nhan', vai='Thành viên HĐQT (từ 04/2026)', an_vai=True)
h.ent('fmo', 'Ngân hàng Phát triển Doanh nghiệp Hà Lan (FMO)', 'ngan_hang', ngan='FMO', nuoc_ngoai=True, vai='Cho vay 50 triệu USD')
h.ent('muyuan', 'Tập đoàn Muyuan (Trung Quốc)', 'cong_ty', ngan='Muyuan', nuoc_ngoai=True, vai='Đối tác trại heo tầng Tây Ninh')
for i, t, n in (('giahan', 'Công ty TNHH Sản xuất và Thương mại Gia Hân (Quảng Trị)', 'Gia Hân'),
                ('bdfood', 'Công ty TNHH Chế biến Thực phẩm BAF Bình Định', 'BAF Bình Định Food'),
                ('hungphat1', 'Công ty TNHH Hùng Phát Farm Một', 'Hùng Phát Farm 1'),
                ('thanhdat', 'CTCP CNC Thành Đạt Gia Lai', 'Thành Đạt Gia Lai')):
    h.ent(i, t, 'cong_ty', ngan=n)

h.rel('siba', 'baf', 'so_huu', 31.47, '15/01/2026', ('vcap0126', 'tl1026'), ghi='95,7 triệu cổ phiếu (01/2026). The Leader 10/2026 vẫn ghi 31,47%; tỷ lệ sau đợt chào bán 40,5 triệu cổ phiếu (10–12/2026) chưa có số.')
h.rel('tsb', 'siba', 'so_huu', None, '31/12/2025', ('tl1026',), 'trung_binh', 'Theo BCTC 2025 của BAF, 127,3 triệu cổ phần Siba Holdings của ông Bá được dùng bảo đảm cho lô trái phiếu 500 tỷ phát hành 05/2025. Tỷ lệ chưa có số.')
h.rel('tsb', 'baf', 'lanh_dao', ngay='23/04/2026', src=('bpl0426', 'vcap0126'), chuc='Chủ tịch HĐQT')
h.rel('tsb', 'siba', 'lanh_dao', ngay='15/10/2026', src=('tl1026',), chuc='Chủ tịch HĐQT')
h.rel('tsb', 'tanlong', 'lanh_dao', ngay='15/10/2026', src=('tl1026', 'vcap0126'), chuc='Chủ tịch HĐQT')
h.rel('bhg', 'baf', 'lanh_dao', ngay='23/04/2026', src=('bpl0426', 'vcap0126'), chuc='Tổng Giám đốc; tái đắc cử HĐQT nhiệm kỳ 2026–2031')
h.rel('bhg', 'tanlong', 'lanh_dao', ngay='15/01/2026', src=('vcap0126',), chuc='Phó Tổng Giám đốc')
h.rel('nqt', 'baf', 'lanh_dao', ngay='15/09/2026', src=('vnb0926',), chuc='Phó Tổng Giám đốc')
h.rel('nvp', 'baf', 'lanh_dao', ngay='23/04/2026', src=('bpl0426',), chuc='Thành viên HĐQT')
h.rel('baf', 'giahan', 'so_huu', 100, '02/06/2026', ('vs0626',), ghi='Nhận chuyển nhượng toàn bộ vốn điều lệ 110 tỷ; trại 15.000 nái, 450.000 heo thịt/năm.')
h.rel('baf', 'bdfood', 'so_huu', 100, '18/09/2026', ('vnb0926',), ghi='Vốn điều lệ 100 tỷ; giết mổ, chế biến thịt.')
h.rel('baf', 'hungphat1', 'so_huu', None, '20/05/2026', ('bpl0526',), 'trung_binh', 'Vốn điều lệ 216 tỷ; HĐQT duyệt trả 54 tỷ mua 25% và cầm cố toàn bộ phần vốn cho khoản vay FMO. Tỷ lệ hiện tại chưa có số.')
h.rel('baf', 'thanhdat', 'so_huu', 99.9, '20/05/2026', ('bpl0526',), 'trung_binh', 'Cầm cố 99,9% cổ phần cho khoản vay FMO; tỷ lệ suy từ phần cầm cố.')
h.rel('fmo', 'baf', 'kinh_doanh', ngay='20/05/2026', src=('bpl0526', 'dddn1126'), ghi='Hạn mức tín dụng 50 triệu USD (30 triệu từ FMO và quỹ liên kết, 20 triệu từ tổ chức quốc tế khác) cho hai dự án trại heo mới.')
h.rel('baf', 'muyuan', 'kinh_doanh', ngay='23/04/2026', src=('bpl0426',), ghi='Hợp tác trại heo tầng tại Tây Ninh, tổng vốn 12.000 tỷ, 64.000 nái và 1,6 triệu heo thịt/năm; dự kiến khởi công quý III/2026, vận hành quý III/2027.')
h.d['kiem_soat'] = dict(nhom=['siba'], ten_nhom='Siba Holdings (hệ sinh thái ông Trương Sỹ Bá)', chu_thich_co_dong='Cổ đông lớn theo Vietcap 01/2026.', nguon_co_dong=['vcap0126', 'tl1026'],
    ghi_chu='Siba Holdings nắm 31,47%; ông Trương Sỹ Bá là Chủ tịch BAF, Siba Holdings và Tân Long, đồng thời sở hữu cổ phần Siba Holdings. Tổng Giám đốc Bùi Hương Giang là Phó Tổng Giám đốc Tân Long. Tỷ lệ ông Bá nắm trực tiếp tại BAF chưa có số.', nguon=['vcap0126', 'tl1026'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 5956.09, 'tỷ đồng', '9T/2026', ('vnf1026', 'cafef1026', 'dsc1226'), ghi='+63% (cùng kỳ 3.646,71)'),
               F('Lợi nhuận sau thuế', 331.1, 'tỷ đồng', '9T/2026', ('bpl1226', 'cafef1026'), ghi='−9,4%; 41,7% kế hoạch 793 tỷ'),
               F('Tổng tài sản', 13516, 'tỷ đồng', '30/06/2026', ('bpl0826',), 'trung_binh', '"Hơn"; +25,4% từ đầu năm; số 30/09 chưa có'),
               F('Nợ vay và thuê tài chính', 6237.1, 'tỷ đồng', '30/06/2026', ('dnse0726', 'bpl0826'), ghi='+56,8% từ đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=1762, nguon=['bpl0526'], ghi='"Hơn"; +56,8%', tin_cay='trung_binh'),
             dict(ky='Q2/2026', gia_tri=2137, nguon=['nqs0826', 'bpl0826'], ghi='+54,1%'),
             dict(ky='Q3/2026', gia_tri=2067, nguon=['cafef1026', 'dsc1226'], ghi='+82%')]
tc['kqkd'] = [F('Doanh thu thuần', 2067, 'tỷ đồng', 'Q3/2026', ('cafef1026', 'dsc1226', 'vnf1026'), ghi='+81,9%'),
              F('Lợi nhuận trước thuế', 20.5, 'tỷ đồng', 'Q3/2026', ('dsc1226',), ghi='−22,2%'),
              F('Lợi nhuận sau thuế', 21.2, 'tỷ đồng', 'Q3/2026', ('cafef1026', 'vnf1026'), ghi='Khoảng −6%'),
              F('Chi phí lãi vay', 142, 'tỷ đồng', 'Q3/2026', ('dddn1126',), ghi='+138%'),
              F('Doanh thu thuần', 2137, 'tỷ đồng', 'Q2/2026', ('nqs0826', 'bpl0826'), ghi='+54,1%'),
              F('Lợi nhuận gộp', 346, 'tỷ đồng', 'Q2/2026', ('bpl0826',), 'trung_binh', '"Hơn"; +4,4% (DNSE ghi +9,44%)'),
              F('Chi phí tài chính', 145.2, 'tỷ đồng', 'Q2/2026', ('bpl0826', 'dnse0726'), 'trung_binh', '"Khoảng"; +118,7%; lãi vay +136%'),
              F('Lợi nhuận sau thuế', 104.7, 'tỷ đồng', 'Q2/2026', ('bpl0826', 'nqs0826'), 'trung_binh', '"Gần"; −50%'),
              F('LNST thuộc cổ đông công ty mẹ', 104.49, 'tỷ đồng', 'Q2/2026', ('dnse0726', 'vnb0926'), ghi='−50,26%'),
              F('Doanh thu thuần', 1762, 'tỷ đồng', 'Q1/2026', ('bpl0526',), 'trung_binh', '"Hơn"; +56,8%'),
              F('Lợi nhuận sau thuế', 206, 'tỷ đồng', 'Q1/2026', ('bpl0526',), 'trung_binh', '"Hơn"; +54,5%; ĐHĐCĐ nêu LNTT khoảng 210 tỷ'),
              F('Doanh thu thuần', 3899.3, 'tỷ đồng', '6T/2026', ('dnse0726', 'tcct0726'), ghi='+55,3%; 105% kế hoạch 6 tháng'),
              F('Lợi nhuận gộp', 797.5, 'tỷ đồng', '6T/2026', ('tcct0726',), ghi='+31,4%'),
              F('Lợi nhuận sau thuế', 310.9, 'tỷ đồng', '6T/2026', ('tcct0726', 'nqs0826'), ghi='−9,3% (cùng kỳ 343)'),
              F('LNST thuộc cổ đông công ty mẹ', 310.49, 'tỷ đồng', '6T/2026', ('dnse0726',), ghi='−5,08%'),
              F('Lợi nhuận gộp', 1144.4, 'tỷ đồng', '9T/2026', ('bpl1226',), ghi='Biên gộp 19,2% (cùng kỳ khoảng 23,9%)'),
              F('Chi phí tài chính', 409.1, 'tỷ đồng', '9T/2026', ('bpl1226',), ghi='Trong đó lãi vay 370,1'),
              F('Lợi nhuận sau thuế', 331.1, 'tỷ đồng', '9T/2026', ('bpl1226', 'cafef1026'), ghi='−9,4%'),
              F('LNST thuộc cổ đông công ty mẹ', 329, 'tỷ đồng', '9T/2026', ('dsc1226',), ghi='−9,4%'),
              F('Doanh thu kế hoạch', 8431, 'tỷ đồng', 'Năm 2026', ('bpl1226', 'bpl0426'), ghi='Khoảng +70%'),
              F('LNST kế hoạch', 793, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bpl1226'), ghi='Gần 8 lần 2025'),
              F('Doanh thu thuần', 5045, 'tỷ đồng', 'Năm 2025', ('bpl0126',)),
              F('Lợi nhuận gộp', 822, 'tỷ đồng', 'Năm 2025', ('bpl0126',), 'trung_binh', '"Gần"; +61%'),
              F('Lợi nhuận sau thuế', 100, 'tỷ đồng', 'Năm 2025', ('bpl0126',), ghi='Quý IV/2025 lỗ 264 tỷ khi giá heo hơi về 45.000–46.000 đồng/kg'),
              F('Lợi nhuận sau thuế', 365.34, 'tỷ đồng', '9T/2025', ('bpl0126b',), ghi='Nền so sánh')]
tc['can_doi'] = [F('Tổng tài sản', 13516, 'tỷ đồng', '30/06/2026', ('bpl0826',), 'trung_binh', '"Hơn"; +25,4%'),
                 F('Nợ phải trả', 9160, 'tỷ đồng', '30/06/2026', ('bpl0826',), 'trung_binh', '"Hơn"; +36,4%'),
                 F('Vốn chủ sở hữu', 4356, 'tỷ đồng', '30/06/2026', ('bpl0826',), 'trung_binh', '"Gần"; +7,2%'),
                 F('Vay và nợ thuê tài chính', 6237.1, 'tỷ đồng', '30/06/2026', ('dnse0726', 'bpl0826', 'vnb0926')),
                 F('Vay ngắn hạn', 3019, 'tỷ đồng', '30/06/2026', ('nqs0826',), 'trung_binh', '"Khoảng"; +840 tỷ'),
                 F('Vay dài hạn', 3218, 'tỷ đồng', '30/06/2026', ('nqs0826',), 'trung_binh', '"Khoảng"; đầu năm 1.798'),
                 F('Phải trả người bán ngắn hạn', 2102, 'tỷ đồng', '30/06/2026', ('bpl0826',), 'trung_binh', '"Hơn"'),
                 F('Chi phí xây dựng cơ bản dở dang', 2085, 'tỷ đồng', '30/06/2026', ('nqs0826',), ghi='Đầu năm khoảng 1.400'),
                 F('Nguyên giá tài sản cố định', 4739.97, 'tỷ đồng', '30/06/2026', ('dnse0726', 'vnb0926')),
                 F('Tổng tài sản', 12173, 'tỷ đồng', '31/03/2026', ('bpl0526',), 'trung_binh', '"Hơn"; +12,9%'),
                 F('Nợ phải trả', 7903, 'tỷ đồng', '31/03/2026', ('bpl0526',), 'trung_binh', '"Khoảng"; 64,9% tổng nguồn vốn'),
                 F('Tổng tài sản', 10676, 'tỷ đồng', '31/12/2025', ('bpl0126',), 'trung_binh', '"Gần"; +43%'),
                 F('Hàng tồn kho', 2692, 'tỷ đồng', '31/12/2025', ('bpl0126',), ghi='Chủ yếu heo; +21%'),
                 F('Vốn chủ sở hữu', 4064.1, 'tỷ đồng', '31/12/2025', ('sa1226',), 'trung_binh', 'Trang tổng hợp nước ngoài'),
                 F('Nợ phải trả', 6715.9, 'tỷ đồng', '31/12/2025', ('sa1226',), 'trung_binh', 'Trang tổng hợp nước ngoài')]
tc['tinh_ra'] = [dict(chi_tieu='Nợ vay / vốn chủ sở hữu', cong_thuc='6.237,1 / 4.356', ket_qua=1.43, don_vi='lần', ky='30/06/2026', nguon=['dnse0726', 'bpl0826'], tin_cay='trung_binh'),
                 dict(chi_tieu='Lợi nhuận gộp Q3/2026 suy ra', cong_thuc='1.144,4 − 797,5', ket_qua=346.9, don_vi='tỷ đồng', ky='Q3/2026', nguon=['bpl1226', 'tcct0726'], tin_cay='trung_binh'),
                 dict(chi_tieu='Biên lợi nhuận gộp Q3/2026 suy ra', cong_thuc='346,9 / 2.067', ket_qua=16.8, don_vi='%', ky='Q3/2026', nguon=['bpl1226', 'tcct0726', 'cafef1026'], tin_cay='trung_binh'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST', cong_thuc='331,1 / 793', ket_qua=41.8, don_vi='%', ky='9T/2026', nguon=['bpl1226'], tin_cay='cao'),
                 dict(chi_tieu='Nợ vay đầu năm suy ra', cong_thuc='6.237,1 / 1,568', ket_qua=3977, don_vi='tỷ đồng', ky='31/12/2025', nguon=['dnse0726'], tin_cay='trung_binh')]
h.d['hoat_dong'] = [F('Sản lượng heo bán ra', 848000, 'con', '9T/2026', ('dddn1126',), 'trung_binh', '"Khoảng"'),
                    F('Sản lượng heo bán ra', 316000, 'con', 'Q3/2026', ('dddn1126',), 'trung_binh', '"Khoảng"; +45%'),
                    F('Sản lượng heo bán ra', 532000, 'con', '6T/2026', ('tcct0726', 'nqs0826'), 'trung_binh', '"Khoảng"; +61%; 99% kế hoạch'),
                    F('Sản lượng heo bán ra', 240000, 'con', 'Q1/2026', ('bpl0526', 'bpl0426'), 'trung_binh', '"Khoảng"; +50%'),
                    F('Kế hoạch heo bán ra', 1240000, 'con', 'Năm 2026', ('bpl0426',), ghi='"Hơn"; +60%'),
                    F('Sản lượng heo bán ra', 782000, 'con', 'Năm 2025', ('bpl0126',), 'trung_binh', '"Gần"; +140%'),
                    F('Quy mô đàn heo (ước)', 1000000, 'con', '10/2026', ('cafef1026', 'vnf1026'), 'trung_binh', 'Ước tính; 07/2026 khoảng 900.000'),
                    F('Công suất thức ăn chăn nuôi', 750000, 'tấn/năm', '2026', ('tcct0726', 'dddn1126'), ghi='Sau nhà máy thứ ba tại Bình Định (nay Gia Lai)'),
                    F('Tỷ trọng thực phẩm trong doanh thu', 20, '%', '6T/2026', ('tcct0726', 'vnf1026'), 'trung_binh', '"Khoảng"; thương hiệu anfarm'),
                    F('Điểm bán nhượng quyền BAF Meatshop', 1200, 'điểm', '10/2026', ('vnf1026',), 'trung_binh', '"Khoảng"; cùng 42 SIBA Mart, 32 nhà hàng Cơm Ngon SIBA')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Nợ vay tăng nhanh để xây trại mới: từ khoảng 3.977 tỷ đầu năm lên 6.237 tỷ giữa 2026; chi phí lãi vay 9 tháng 370 tỷ. Vốn mới đến từ trái phiếu ra công chúng, tín dụng FMO và chào bán cổ phiếu.',
    co_cau=dict(ky='30/06/2026', chu_thich='Theo BCTC Q2/2026 do báo chí thuật lại; số 30/09/2026 chưa có.', nguon=['dnse0726', 'nqs0826', 'bpl0826'],
        dong=[['Vay và nợ thuê tài chính', '6.237,1 tỷ (+56,8%)', ['dnse0726', 'bpl0826'], 'cao', True],
              ['Vay ngắn hạn', 'khoảng 3.019 tỷ', ['nqs0826'], 'trung_binh', False],
              ['Vay dài hạn', 'khoảng 3.218 tỷ (đầu năm 1.798)', ['nqs0826'], 'trung_binh', False],
              ['Vay mới / trả gốc 6T/2026', '3.935 tỷ / 1.775 tỷ', ['nqs0826'], 'trung_binh', False],
              ['Dòng tiền kinh doanh 6T/2026', 'khoảng −226 tỷ', ['nqs0826'], 'trung_binh', True],
              ['Chi phí lãi vay 9T/2026', '370,1 tỷ', ['bpl1226'], 'cao', False],
              ['Tín dụng FMO', 'hạn mức 50 triệu USD, không tuần hoàn', ['bpl0526'], 'cao', False]],
        ghi='Đợt chào bán 40,5 triệu cổ phiếu (12/2026) thu khoảng 607,7 tỷ ròng để trả nợ nhà cung cấp.'),
    chu_thich_tp='Trái phiếu do BAF phát hành hoặc đã được ĐHĐCĐ thông qua theo các nguồn đã đọc.', nguon_tp=['bpl0126b', 'dnhn1225', 'tl1026', 'bpl0426'],
    trai_phieu=[dict(ma='BAF12502', loai='Ra công chúng; không chuyển đổi, không chứng quyền', quy_mo=1000, lai='10%/năm cố định, trả 6 tháng/lần', dao_han='36 tháng từ 01/2026 (ngày cụ thể chưa có)', bao_dam='Không có tài sản bảo đảm', trang_thai='Kết thúc đợt chào bán 05/01/2026; 670 tỷ bổ sung vốn chăn nuôi, 330 tỷ trả nợ MSB, E.Sun, BIDV', nguon=['bpl0126b', 'dnhn1225']),
                dict(ma='chưa có số', loai='Lô 500 tỷ phát hành 05/2025', quy_mo=500, lai='chưa có số', dao_han='chưa có số', bao_dam='127,3 triệu cổ phần Siba Holdings của ông Trương Sỹ Bá', trang_thai='Theo BCTC 2025 do The Leader dẫn', nguon=['tl1026']),
                dict(ma='chưa có số', loai='Trái phiếu chuyển đổi (ĐHĐCĐ 2026 thông qua)', quy_mo=1200, lai='10%/năm cố định', dao_han='3 năm', bao_dam='Không bảo đảm, không chứng quyền; chuyển đổi sau 1, 2, 3 năm', trang_thai='Phương án; kết quả phát hành chưa có. 700 tỷ cho dự án chăn nuôi, 500 tỷ cơ cấu nợ', nguon=['bpl0426'])])
h.d['rui_ro'] = [dict(muc='Nợ vay và lãi vay tăng nhanh', noi_dung='Nợ vay tăng 56,8% trong 6 tháng lên 6.237 tỷ, khoảng 1,43 lần vốn chủ; lãi vay quý III tăng 138% lên 142 tỷ, làm LNTT quý giảm 22%.', nguon=['dnse0726', 'dddn1126', 'dsc1226']),
                 dict(muc='Dòng tiền kinh doanh âm kéo dài', noi_dung='Dòng tiền kinh doanh âm nhiều năm liền (9T/2025 âm 566 tỷ, 6T/2026 khoảng âm 226 tỷ), đầu tư dựa vào vay và phát hành.', nguon=['bpl0126b', 'nqs0826']),
                 dict(muc='Giá heo hơi', noi_dung='Quý IV/2025 lỗ 264 tỷ khi giá heo hơi về đáy 45.000–46.000 đồng/kg; biên gộp 9T/2026 giảm từ 23,9% còn 19,2%.', nguon=['bpl0126', 'bpl1226']),
                 dict(muc='Pha loãng cổ phiếu', noi_dung='Năm 2026 phát hành cổ tức, thưởng 20%, chào bán 11,11% và ESOP, đưa số cổ phiếu lên hơn 412,3 triệu; EPS ngắn hạn giảm.', nguon=['dddn1126']),
                 dict(muc='Trại mới chưa đạt công suất', noi_dung='Khấu hao và lãi vay của các trại mới đè lên lợi nhuận; nguồn cho rằng tăng trưởng bền vững phụ thuộc việc các dự án đạt công suất nửa đầu 2027.', nguon=['dddn1126', 'tcct0726'])]
for a in (('2026-01-05', 'Kết thúc chào bán lô trái phiếu BAF12502 1.000 tỷ, lãi 10%', 'no_vay', ('bpl0126b',)),
          ('2026-01-30', 'KQKD 2025: doanh thu 5.045 tỷ, LNST 100 tỷ; quý IV lỗ 264 tỷ', 'ket_qua', ('bpl0126',)),
          ('2026-04-23', 'ĐHĐCĐ 2026: kế hoạch LNST 793 tỷ; trái phiếu chuyển đổi 1.200 tỷ; dự án trại heo tầng 12.000 tỷ với Muyuan', 'quan_tri', ('bpl0426',)),
          ('2026-05-20', 'Hạn mức tín dụng 50 triệu USD từ FMO, cầm cố vốn tại Hùng Phát Farm Một và Thành Đạt Gia Lai', 'no_vay', ('bpl0526',)),
          ('2026-06-02', 'Nhận chuyển nhượng 100% vốn Gia Hân (Quảng Trị), vốn 110 tỷ', 'dau_tu', ('vs0626',)),
          ('2026-06-22', 'Góp 810 tỷ thành lập 4 công ty con 100% vốn tại Hà Nội', 'dau_tu', ('bm0626',)),
          ('2026-07-31', 'KQKD 6 tháng: doanh thu 3.899 tỷ (+55%), LNST 311 tỷ (−9%)', 'ket_qua', ('tcct0726', 'dnse0726')),
          ('2026-09-15', 'Bổ nhiệm ông Nguyễn Quốc Toán làm Phó Tổng Giám đốc; lập BAF Bình Định Food vốn 100 tỷ', 'quan_tri', ('vnb0926',)),
          ('2026-10-30', 'KQKD 9 tháng: doanh thu 5.956 tỷ (+63%), LNST 331 tỷ (−9%)', 'ket_qua', ('cafef1026', 'vnf1026')),
          ('2026-12-03', 'Bán hết 40,54 triệu cổ phiếu cho cổ đông hiện hữu giá 15.000 đồng, thu hơn 608 tỷ', 'von', ('bpl1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tổng tài sản 31/12/2025', cac_so=[('gần 10.676 tỷ', 'Báo Pháp luật', 'bpl0126'), ('10.780 tỷ', 'StockAnalysis', 'sa1226')], ket_luan='Lệch khoảng 104 tỷ, có thể do số trước và sau kiểm toán; dùng số Báo Pháp luật.'),
                    dict(chi_tieu='Tăng trưởng lợi nhuận gộp Q2/2026', cac_so=[('+4,4% (hơn 346 tỷ)', 'Báo Pháp luật', 'bpl0826'), ('+9,44%', 'DNSE', 'dnse0726')], ket_luan='Chưa xác định; giữ số tuyệt đối 346 tỷ.'),
                    dict(chi_tieu='LNST 6T/2026 so cùng kỳ', cac_so=[('310,9 tỷ, −9,3% (hợp nhất)', 'Tạp chí Công Thương, Người Quan sát', 'tcct0726'), ('310,49 tỷ, −5,08% (cổ đông mẹ)', 'DNSE', 'dnse0726')], ket_luan='Khác chỉ tiêu (hợp nhất và cổ đông mẹ), không mâu thuẫn.'),
                    dict(chi_tieu='Số cổ phiếu ESOP 2026', cac_so=[('8 triệu (2,63%)', 'ĐHĐCĐ, Báo Pháp luật', 'bpl0426'), ('khoảng 6,95 triệu', 'Diễn đàn Doanh nghiệp', 'dddn1126')], ket_luan='Có thể phát hành thực tế thấp hơn phương án; chưa có công bố kết quả ESOP.')]
h.d['chua_co'] = ['Bảng cân đối 30/09/2026 (tổng tài sản, vốn chủ, nợ vay, tiền, hàng tồn kho).',
                  'Danh sách cổ đông lớn đầy đủ và tỷ lệ của Siba Holdings sau đợt chào bán 12/2026; tỷ lệ ông Trương Sỹ Bá nắm trực tiếp tại BAF.',
                  'Tên, vốn của 4 công ty con lập 06/2026 tại Hà Nội; tỷ lệ BAF nắm Hùng Phát Farm Một.',
                  'Kết quả phát hành trái phiếu chuyển đổi 1.200 tỷ; mã và đáo hạn lô 500 tỷ (05/2025).',
                  'Lợi nhuận trước thuế Q1, Q2/2026 công bố trực tiếp (ĐHĐCĐ chỉ nêu Q1 khoảng 210 tỷ).',
                  'Vốn điều lệ chính xác sau các đợt phát hành 2026.']
h.save()

