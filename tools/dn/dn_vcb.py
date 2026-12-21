from dnlib import Ho
h = Ho('VCB', 'Ngân hàng TMCP Ngoại thương Việt Nam', 'vietcombank.json'); F = Ho.F
h.src('vnf1126', 'VietnamFinance — So "găng" lợi nhuận ba ngân hàng quốc doanh 9 tháng 2026', '02/11/2026', 'https://vietnamfinance.vn/so-gang-loi-nhuan-ba-ngan-hang-quoc-doanh-sau-9-thang-nam-2026-d153036.html')
h.src('dsc1226', 'DSC — VCB (Q3/2026): Thận trọng trong mở rộng tín dụng', '04/12/2026', 'https://dsc.com.vn/bao-cao-phan-tich/vcb-capnhat26q3', 'Công ty chứng khoán')
h.src('sb_vcb', 'Stockbiz (tổng hợp báo cáo DSC, Shinhan về Q2/2026)', '2026', 'https://stockbiz.vn/zh/markets/research?ma=VCB', 'Tổng hợp thị trường')
h.src('vnp1026', 'VietnamPlus — Ngân hàng tăng lợi nhuận nhờ hoạt động cốt lõi', '10/2026', 'https://www.vietnamplus.vn/ngan-hang-tang-loi-nhuan-nho-hoat-dong-kinh-doanh-cot-loi-post1145519.vnp')
h.src('vnb1026', 'VnBusiness — Cuộc phân hóa nghìn tỷ tại nhóm ngân hàng quý III/2026', '11/2026', 'https://vnbusiness.vn/cuoc-phan-hoa-nghin-ty-tai-nhom-ngan-hang-quy-iii2026.html')
h.src('h24_vcb', '24hmoney — VCB: Có gì kỳ vọng cho cuối 2026', '11/2026', 'https://24hmoney.vn/news/vcb-co-gi-ky-vong-cho-cuoi-2026-c30a2863625.html')
h.src('vs_cd', 'Vietstock — Cổ đông lớn VCB (31/12/2025)', '31/12/2025', 'https://finance.vietstock.vn/VCB/co-dong-lon.htm', 'Tổng hợp thị trường')
h.src('vs_hs', 'Vietstock — Hồ sơ doanh nghiệp VCB (danh sách công ty con)', '2026', 'https://finance.vietstock.vn/VCB/ho-so-doanh-nghiep.htm', 'Tổng hợp thị trường')
h.src('acbs0826', 'ACBS — Cập nhật VCB', '07/08/2026', 'https://acbs.com.vn/acbsmedia/2026/08/VCB_cap-nhat_ACBS_07.08.2026-VN.pdf', 'Công ty chứng khoán')
h.src('bbw_pp', 'BBW — Mizuho dự kiến nâng sở hữu tại Vietcombank lên 16,5%', '2026', 'https://bbw.vn/mizuho-du-kien-nang-so-huu-tai-vietcombank-len-165-62020.html')
h.src('vnb_pp', 'VnBusiness — Hai nhà đầu tư lớn rót gần 80% vốn vào đợt phát hành 17.800 tỷ của Vietcombank', '2026', 'https://vnbusiness.vn/hai-nha-dau-tu-lon-rot-gan-80-von-vao-dot-phat-hanh-17800-ty-dong-cua-vietcombank.html')
h.src('h24_mz', '24hmoney — Mizuho tiếp tục rót thêm tiền vào Vietcombank', '11/2026', 'https://24hmoney.vn/news/mot-ong-lon-nhat-ban-tiep-tuc-rot-them-tien-vao-vietcombank-c4a2856748.html')
h.src('vnba_dh', 'Hiệp hội Ngân hàng — ĐHĐCĐ Vietcombank 2026', '2026', 'https://vnba.org.vn/vi/dhdcd-vietcombank-2026--thong-qua-ke-hoach-phat-hanh-hon-1-ty-co-phieu--de-ngo-co-hoi-hien-dien-tai-trung-tam-tai-chinh-quoc-te-viet-nam-21611.htm')
h.src('sb_dh', 'Stockbiz (Nhịp sống thị trường) — Chủ tịch Vietcombank về đợt chào bán riêng lẻ', '04/2026', 'https://stockbiz.vn/tin-tuc/chu-tich-vietcombank-mizuho-se-tham-gia-dot-chao-ban-co-phieu-rieng-le-muc-tieu-hoan-tat-trong-nam-2026/39748785', 'Tổng hợp thị trường')
h.src('bm_kh', 'Báo Mới — Kế hoạch 2026 của Vietcombank', '2026', 'https://baomoi.com/vietcombank-ghi-nhan-quy-lai-thuan-cao-nhat-lich-su-c55079192.epi')
h.src('vnn_b3', 'VietNamNet — Vietcombank 6 tháng đầu năm (Basel III, Moody\'s)', '2026', 'https://vietnamnet.vn/vietcombank-6-thang-dau-nam-mo-rong-dong-luc-tang-truong-2535646.html')

h.d['gioi_thieu'] = 'Ngân hàng lợi nhuận lớn nhất Việt Nam. Nhà nước nắm 74,8%, Mizuho (Nhật Bản) là cổ đông chiến lược nước ngoài từ năm 2011. Lợi thế: chi phí vốn thấp và nợ xấu thấp nhất nhóm quốc doanh.'
h.ent('vcb', 'Ngân hàng TMCP Ngoại thương Việt Nam', 'ngan_hang', ma='VCB', san='HOSE', ngan='Vietcombank', trungtam=True, mo_ta='Ngân hàng thương mại nhà nước nắm cổ phần chi phối.')
h.ent('sbv', 'Ngân hàng Nhà nước Việt Nam', 'nha_nuoc', ngan='NHNN')
h.ent('mizuho', 'Mizuho Bank, Ltd.', 'ngan_hang', ngan='Mizuho', nuoc_ngoai=True, nganh='Ngân hàng Nhật Bản')
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
h.ent('ntt', 'Nguyễn Thanh Tùng', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('lqv', 'Lê Quang Vinh', 'ca_nhan', vai='Thành viên HĐQT, Tổng Giám đốc')
for i, t, n in (('vcbs', 'Công ty TNHH Chứng khoán Vietcombank', 'VCBS'), ('vcbl', 'Công ty TNHH MTV Cho thuê Tài chính Vietcombank', 'VCB Leasing'),
                ('vcblao', 'Ngân hàng TNHH Ngoại thương Việt Nam tại Lào', 'VCB Lào'), ('vinafico', 'Công ty Tài chính Việt Nam tại Hồng Kông (Vinafico)', 'Vinafico'),
                ('vcbr', 'Công ty TNHH MTV Kiều hối Vietcombank', 'VCB Kiều hối'), ('vcbf', 'Công ty liên doanh Quản lý Quỹ đầu tư chứng khoán Vietcombank', 'VCBF'),
                ('vcb198', 'Công ty TNHH Cao ốc Vietcombank 198', 'Cao ốc VCB 198'), ('bonday', 'Công ty Liên doanh TNHH Vietcombank Bonday Bến Thành', 'VCB Bonday Bến Thành')):
    h.ent(i, t, 'cong_ty', ngan=n)
VS = ('vs_cd',)
h.rel('sbv', 'vcb', 'so_huu', 74.80, '31/12/2025', ('vs_cd', 'acbs0826'), ghi='Cơ quan đại diện chủ sở hữu phần vốn nhà nước.')
h.rel('mizuho', 'vcb', 'so_huu', 15.00, '31/12/2025', ('vs_cd', 'acbs0826'), ghi='Cổ đông chiến lược từ 2011; dự kiến lên 16,5% nếu đợt chào bán riêng lẻ hoàn tất.')
h.rel('scic', 'vcb', 'gop_von', None, 'dự kiến 2026', ('bbw_pp',), 'trung_binh', 'Dự kiến mua 100,4 triệu cổ phiếu trong đợt chào bán riêng lẻ; chưa có xác nhận hoàn tất.')
for b in ('vcbs', 'vcbl', 'vcblao', 'vinafico', 'vcbr', 'vcbf', 'vcb198', 'bonday'):
    h.rel('vcb', b, 'so_huu', None, '2026', ('vs_hs',), 'trung_binh', 'Có trong danh sách công ty con, liên doanh; tỷ lệ chưa có từ nguồn công khai đã đọc.')
h.rel('ntt', 'vcb', 'lanh_dao', ngay='04/2026', src=('sb_dh',), chuc='Chủ tịch HĐQT')
h.rel('lqv', 'vcb', 'lanh_dao', ngay='04/2026', src=('vnba_dh',), chuc='Thành viên HĐQT, Tổng Giám đốc')
h.d['kiem_soat'] = dict(chu_thich_co_dong='Danh sách cổ đông lớn tại 31/12/2025; ACBS ghi cùng tỷ lệ ở 08/2026. Khoảng 25,2% cổ phiếu tự do chuyển nhượng.', nguon_co_dong=['vs_cd', 'acbs0826'],
    ghi_chu='Nhà nước kiểm soát tuyệt đối (74,8%). Cổ đông nước ngoài bị trần 30% tổng cộng; Mizuho đã dùng 15%.', nguon=['acbs0826'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 40440, 'tỷ đồng', '9T/2026', ('vnf1126', 'dsc1226'), ghi='+22,1%; đạt ~87% kế hoạch năm'),
               F('Tổng tài sản', 2682409, 'tỷ đồng', '30/09/2026', ('vnf1126',), ghi='+9,8% từ đầu năm'),
               F('Cho vay khách hàng', 1816093, 'tỷ đồng', '30/09/2026', ('vnf1126',), ghi='+8,5%; ngành +11,6%'),
               F('Tỷ lệ nợ xấu', 0.71, '%', '30/09/2026', ('vnf1126',), ghi='Bao phủ nợ xấu ≈243%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['chu_thich_quy'] = 'Q3 đi ngang so với cùng kỳ vì tăng trích lập dự phòng. Q2 có hơn 3.000 tỷ thu nhập một lần từ hợp nhất công ty con sở hữu tòa nhà Vietcombank Bến Thành.'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=11802, nguon=['sb_vcb'], cach_tinh='= 6T (29.222) − Q2 (17.420)', tin_cay='trung_binh'),
             dict(ky='Q2/2026', gia_tri=17420, nguon=['sb_vcb']), dict(ky='Q3/2026', gia_tri=11218, nguon=['dsc1226', 'vnf1126'])]
tc['kqkd'] = [F('Tổng thu nhập hoạt động (TOI)', 25431, 'tỷ đồng', 'Q3/2026', ('dsc1226', 'h24_vcb'), ghi='+40,9%'),
              F('Lợi nhuận trước thuế', 11218, 'tỷ đồng', 'Q3/2026', ('dsc1226',), ghi='−0,2% vì đẩy mạnh trích lập'),
              F('NIM', 2.72, '%', 'Q3/2026', ('h24_vcb',), ghi='Quý phục hồi đầu tiên sau 3 quý giảm'),
              F('Tổng thu nhập hoạt động (TOI)', 72983, 'tỷ đồng', '9T/2026', ('dsc1226',), ghi='+37%'),
              F('Lợi nhuận trước thuế', 40440, 'tỷ đồng', '9T/2026', ('dsc1226', 'vnf1126')),
              F('Chi phí nhân viên', 13489, 'tỷ đồng', '9T/2026', ('vnf1126',), ghi='+28,5%'),
              F('Lợi nhuận trước thuế kế hoạch', 46221, 'tỷ đồng', 'Năm 2026', ('bm_kh',), ghi='+5%; nợ xấu dưới 1,5%')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 1781703, 'tỷ đồng', '30/09/2026', ('vnf1126',), ghi='+6,5%'),
                 F('Tổng huy động (tiền gửi và giấy tờ có giá)', 1829095, 'tỷ đồng', '30/09/2026', ('vnf1126',), ghi='+7,6%'),
                 F('Nợ xấu (nhóm 3–5)', 12818, 'tỷ đồng', '30/09/2026', ('vnf1126',), ghi='Tăng 0,13 điểm % từ đầu năm'),
                 F('Số cổ phiếu lưu hành', 8356, 'triệu cổ phiếu', '08/2026', ('acbs0826',))]
tc['tinh_ra'] = [dict(chi_tieu='Cho vay / tiền gửi khách hàng', cong_thuc='1.816.093 / 1.781.703', ket_qua=101.9, don_vi='%', ky='30/09/2026'),
                 dict(chi_tieu='Lợi nhuận trước thuế trên mỗi nhân viên, 9 tháng', cong_thuc='40.440 tỷ / 23.260 người', ket_qua=1.74, don_vi='tỷ đồng', ky='9T/2026')]
h.d['hoat_dong'] = [F('Nhân sự', 23260, 'người', '30/09/2026', ('vnf1126',), ghi='−197 từ đầu năm'),
                    F('Thu nhập bình quân', 64.4, 'triệu đồng/tháng', '9T/2026', ('vnf1126',)),
                    F('Tăng trưởng tín dụng', 8.5, '%', '9T/2026', ('h24_vcb', 'vnf1126'), ghi='Bình quân ngành 11,6%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Tín dụng tăng chậm', noi_dung='Cho vay tăng 8,5% trong 9 tháng, thấp hơn bình quân ngành 11,6%.', nguon=['h24_vcb']),
                 dict(muc='Chi phí dự phòng tăng', noi_dung='Lợi nhuận Q3/2026 đi ngang so với cùng kỳ do đẩy mạnh trích lập.', nguon=['dsc1226']),
                 dict(muc='Nợ xấu nhích lên', noi_dung='Tỷ lệ nợ xấu 0,71%, tăng 0,13 điểm % so với đầu năm; vẫn thấp nhất nhóm quốc doanh.', nguon=['vnf1126']),
                 dict(muc='Lợi nhuận một lần', noi_dung='Q2/2026 có hơn 3.000 tỷ thu nhập từ hợp nhất công ty con sở hữu tòa nhà; loại khoản này thì LNTT Q2 tăng 30,7% thay vì 57,9%.', nguon=['sb_vcb'])]
for a in (('2011', 'Mizuho mua 15% vốn với 567,3 triệu USD, thành cổ đông chiến lược', 'von', ('h24_mz',)),
          ('2026-03', 'Áp dụng phương pháp tiêu chuẩn Basel III; Moody\'s nâng triển vọng lên "Tích cực"', 'quan_tri', ('vnn_b3',)),
          ('2026-04-24', 'ĐHĐCĐ thường niên: thông qua phát hành riêng lẻ hơn 543 triệu cổ phiếu (+6,5% vốn)', 'quan_tri', ('sb_dh', 'vnba_dh')),
          ('2026-06', 'Hợp nhất công ty con sở hữu tòa nhà Vietcombank Bến Thành, ghi nhận hơn 3.000 tỷ thu nhập', 'tai_cau_truc', ('sb_vcb',)),
          ('2026', 'Chốt phương án chào bán riêng lẻ 17.817 tỷ cho 6 nhà đầu tư; Mizuho dự kiến mua 184,7 triệu cổ phiếu', 'von', ('bbw_pp', 'vnb_pp')),
          ('2026-10', 'KQKD 9 tháng: LNTT 40.440 tỷ (+22,1%)', 'ket_qua', ('vnf1126',)),
          ('2026-11-09', 'Lãnh đạo Mizuho và Vietcombank gặp tại Tokyo về kế hoạch góp thêm vốn', 'von', ('h24_mz',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Lợi nhuận trước thuế 9T/2026', cac_so=[('40.440 tỷ (+22,1%)', 'VietnamFinance, DSC, VietnamPlus', 'vnf1126'), ('43.789 tỷ (+32%)', 'VnBusiness', 'vnb1026')], ket_luan='Ba nguồn khớp 40.440 tỷ; số của VnBusiness nhiều khả năng nhầm với ngân hàng khác.'),
                    dict(chi_tieu='LNTT Q3/2026', cac_so=[('11.218 tỷ', 'DSC', 'dsc1226'), ('11.200 tỷ', 'VietnamPlus (làm tròn)', 'vnp1026')], ket_luan='Khớp.')]
h.d['chua_co'] = ['Tỷ lệ sở hữu tại từng công ty con (thuyết minh BCTC).', 'Vốn chủ sở hữu và hệ số an toàn vốn (CAR) 30/09/2026.', 'CASA và thu nhập lãi thuần Q3/2026 từ BCTC gốc.', 'Danh sách đầy đủ HĐQT và Ban điều hành 2026.', 'Kết quả cuối cùng của đợt chào bán riêng lẻ 17.817 tỷ.']
h.save()
