# Top 100 HOSE, lượt 22/12/2026 (2): VIX, REE, EIB, FRT, NAB, KBC, GEX, HCM, NVL, SBT
from dnlib import Ho

# TEN: CTCP Chứng khoán VIX
# NGANH: Chứng khoán
# ---------- VIX
h = Ho('VIX', 'CTCP Chứng khoán VIX', 'vix.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnf1026', 'VietnamFinance — Quý III/2026 của VIX: lợi nhuận lao dốc 93%, danh mục tự doanh phình lên 23.000 tỷ', '20/10/2026', 'https://vietnamfinance.vn/quy-iii-2026-cua-vix-loi-nhuan-lao-doc-93-danh-muc-tu-doanh-phinh-len-23000-ty-dong-d152303.html')
h.src('bpl0826', 'Báo Pháp luật — Chứng khoán VIX: lợi nhuận bán niên 2026 "bốc hơi" 90% do danh mục tự doanh biến động mạnh', '14/08/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vix-vix-loi-nhuan-ban-nien-2026-boc-hoi-90-do-danh-muc-tu-doanh-bien-dong-manh.html')
h.src('bdt0726', 'Báo Đầu tư — Tự doanh lao dốc, lợi nhuận Chứng khoán VIX giảm sốc 94%', '20/07/2026', 'https://baodautu.vn/tu-doanh-lao-doc-loi-nhuan-chung-khoan-vix-giam-soc-94-d648556.html')
h.src('bpl0726', 'Báo Pháp luật — Lỗ tự doanh tăng đột biến, lợi nhuận quý II của Chứng khoán VIX giảm hơn 93%', '19/07/2026', 'https://doanhnhan.baophapluat.vn/lo-tu-doanh-tang-dot-bien-loi-nhuan-quy-ii-cua-chung-khoan-vix-vix-giam-hon-93.html')
h.src('bpl0626', 'Báo Pháp luật — ĐHĐCĐ Chứng khoán VIX 2026: chốt tăng vốn lên 25.700 tỷ giữa 128.000 cổ đông nhỏ lẻ', '26/06/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-chung-khoan-vix-2026-von-nho-khong-choi-duoc-voi-khach-lon-chot-tang-von-len-25-700-ty-dong-giua-128-000-co-dong-nho-le.html')
h.src('bpl0626b', 'Báo Pháp luật — Chứng khoán VIX biến động thượng tầng: đổi Chủ tịch, Tổng Giám đốc từ nhiệm', '29/06/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-vix-vix-bien-dong-thuong-tang-doi-chu-tich-tong-giam-doc-tu-nhiem.html')
h.src('nqs0626', 'Người Quan sát — Chứng khoán VIX có tân Chủ tịch HĐQT và Tổng Giám đốc', '29/06/2026', 'https://nguoiquansat.vn/chung-khoan-vix-co-tan-chu-tich-hdqt-va-tong-giam-doc-300804.html')
h.src('nqs0926', 'Người Quan sát — Gần 130.000 cổ đông được chia cổ tức, Chứng khoán VIX hoàn tất tăng vốn lên 25.700 tỷ', '11/09/2026', 'https://nguoiquansat.vn/gan-130-000-co-dong-duoc-chia-co-tuc-chung-khoan-vix-hoan-tat-tang-von-len-25-700-ty-dong-315604.html')
h.src('dbnd0326', 'Đại biểu Nhân dân — Chứng khoán VIX: khoảng trống cổ đông lớn và bài toán quản trị khi vốn điều lệ chạm mốc tỷ USD', '09/03/2026', 'https://daibieunhandan.vn/chung-khoan-vix-khoang-trong-co-dong-lon-va-bai-toan-quan-tri-khi-von-dieu-le-cham-muc-ty-usd-10409105.html')
h.src('sb1026', 'Stockbiz (tổng hợp từ Asean Times) — Chứng khoán VIX sở hữu hơn 1% vốn của VPBank', '09/10/2026', 'https://stockbiz.vn/tin-tuc/chung-khoan-vix-so-huu-hon-1-von-cua-vpbank/42205521', 'Tổng hợp thị trường')

h.d['gioi_thieu'] = 'Công ty chứng khoán có vốn điều lệ 25.728 tỷ đồng (09/2026), thuộc nhóm ba công ty chứng khoán vốn lớn nhất. Cơ cấu cổ đông rất phân tán: khoảng 128.000–130.000 cổ đông và không ai nắm từ 5% trở lên. Tự doanh là mảng lớn nhất (danh mục FVTPL hơn 23.000 tỷ, nhiều cổ phiếu hệ sinh thái GELEX), nên lợi nhuận 2026 giảm mạnh khi giá cổ phiếu trong danh mục đi xuống.'
h.ent('vix', 'CTCP Chứng khoán VIX', 'cong_ty', ma='VIX', san='HOSE', nganh='Chứng khoán', ngan='Chứng khoán VIX', trungtam=True, mo_ta='Vốn điều lệ 25.728 tỷ đồng sau khi trả cổ tức bằng cổ phiếu 5% (09/2026).')
h.ent('cdnl', 'Cổ đông nhỏ lẻ (không ai từ 5% trở lên)', 'holding', ngan='Cổ đông phân tán', mo_ta='Khoảng 128.000 cổ đông tại ngày chốt danh sách ĐHĐCĐ 2026.')
h.ent('hhh', 'Hà Huy Hùng', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('ntd', 'Nguyễn Tuấn Dũng', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('vpb', 'Ngân hàng TMCP Việt Nam Thịnh Vượng (VPBank)', 'ngan_hang', ma='VPB', san='HOSE', ngan='VPBank', vai='VIX đầu tư')
h.rel('cdnl', 'vix', 'so_huu', None, '06/2026', ('bpl0626', 'dbnd0326'), ghi='Không cá nhân hay tổ chức nào nắm từ 5% vốn; nguồn không nêu tỷ lệ cụ thể của từng cổ đông.')
h.rel('hhh', 'vix', 'lanh_dao', ngay='29/06/2026', src=('bpl0626b', 'nqs0626'), chuc='Chủ tịch HĐQT', ghi='Thành viên HĐQT từ 05/2025.')
h.rel('ntd', 'vix', 'lanh_dao', ngay='29/06/2026', src=('bpl0626b', 'nqs0626'), chuc='Tổng Giám đốc', ghi='Thôi Chủ tịch HĐQT (hết nhiệm kỳ 2021–2026), thay ông Trương Ngọc Lân làm Tổng Giám đốc.')
h.rel('vix', 'vpb', 'so_huu', 1.17, '09/10/2026', ('sb1026',), 'trung_binh', 'Gần 117 triệu cổ phiếu VPB, khoảng 1,17% vốn điều lệ.')
h.d['kiem_soat'] = dict(nhom=[], ten_nhom='Không có cổ đông lớn', chu_thich_co_dong='ĐHĐCĐ 26/06/2026.', nguon_co_dong=['bpl0626', 'dbnd0326'],
    ghi_chu='Từ đầu 2026 không cá nhân hay tổ chức nào nắm từ 5% vốn. Trước đây cổ đông lớn lần lượt là VincomSC, XuanThanhSC rồi nhóm liên quan hệ sinh thái GELEX; nhóm này rời vị trí cổ đông lớn cuối 2022 (nguồn không nêu tỷ lệ).', nguon=['dbnd0326', 'bpl0626'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hoạt động', 5050.3, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='Giảm hơn 18%'),
               F('Lợi nhuận trước thuế', 423.7, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='−91,7%; ≈12% kế hoạch 3.500 tỷ'),
               F('Danh mục FVTPL (giá trị hợp lý)', 23099.1, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='+58,9% từ đầu năm; giá gốc 19.433 tỷ'),
               F('Dư nợ cho vay ký quỹ', 12415.5, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='−19% từ đầu năm')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=156, nguon=['bpl0626b', 'bpl0626'], ghi='−66%'),
             dict(ky='Q2/2026', gia_tri=75.6, nguon=['bpl0826', 'bpl0626b'], cach_tinh='= 6T (231,6) − Q1 (156)', tin_cay='trung_binh'),
             dict(ky='Q3/2026', gia_tri=192.1, nguon=['vnf1026'])]
tc['kqkd'] = [F('Doanh thu hoạt động', 2047.6, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='−36,4% (cùng kỳ 3.221,8)'),
              F('Lợi nhuận trước thuế', 192.1, 'tỷ đồng', 'Q3/2026', ('vnf1026',)),
              F('Lợi nhuận sau thuế', 173.8, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='−92,9% (cùng kỳ 2.449,4)'),
              F('Lỗ từ tài sản FVTPL', 1717.8, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='Gồm 1.362,8 tỷ chênh lệch giảm đánh giá lại'),
              F('Doanh thu hoạt động', 1349.3, 'tỷ đồng', 'Q2/2026', ('bpl0726', 'bdt0726'), ghi='−31,7%'),
              F('Lợi nhuận sau thuế', 75.88, 'tỷ đồng', 'Q2/2026', ('bpl0726', 'bdt0726'), ghi='−93,7%'),
              F('Lãi cho vay và phải thu', 347.91, 'tỷ đồng', 'Q2/2026', ('bpl0726', 'bdt0726'), ghi='+62,3%'),
              F('Lợi nhuận trước thuế', 231.6, 'tỷ đồng', '6T/2026', ('bpl0826',), ghi='Giảm gần 90% (cùng kỳ hơn 2.067 tỷ)'),
              F('Lợi nhuận sau thuế', 388.1, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='−90,6%'),
              F('Chi phí hoạt động', 4239.3, 'tỷ đồng', '9T/2026', ('vnf1026',), ghi='Cùng kỳ 806,9 tỷ'),
              F('Lợi nhuận trước thuế', 6717, 'tỷ đồng', 'Năm 2025', ('bpl0626',), ghi='Mức cao kỷ lục'),
              F('Lợi nhuận sau thuế', 5410, 'tỷ đồng', 'Năm 2025', ('nqs0926',)),
              F('Kế hoạch lợi nhuận trước thuế', 3500, 'tỷ đồng', 'Năm 2026', ('bpl0626',), ghi='LNST kế hoạch 2.800 tỷ; thấp hơn 2025 khoảng 48%')]
tc['can_doi'] = [F('Tổng tài sản', 39860.1, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='+16,7% từ đầu năm'),
                 F('Vốn chủ sở hữu', 32865.7, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='Tăng hơn 11.410 tỷ từ đầu năm'),
                 F('Nợ phải trả', 6994.5, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='Đầu năm 12.712,3 tỷ'),
                 F('Vốn góp của chủ sở hữu', 25727.9, 'tỷ đồng', '30/09/2026', ('vnf1026', 'nqs0926'), ghi='Đầu năm 15.314,3 tỷ'),
                 F('Cổ phiếu niêm yết trong FVTPL', 12310.6, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='Đầu năm 10.030,9 tỷ'),
                 F('Ủy thác đầu tư trong FVTPL', 7603.5, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='Đầu năm 2.487,4 tỷ'),
                 F('Cổ phiếu chưa niêm yết trong FVTPL', 2048.9, 'tỷ đồng', '30/09/2026', ('vnf1026',)),
                 F('Trái phiếu chưa niêm yết trong FVTPL', 1136.1, 'tỷ đồng', '30/09/2026', ('vnf1026',)),
                 F('Lợi nhuận chưa phân phối', 5005.6, 'tỷ đồng', '30/09/2026', ('vnf1026',), ghi='Trong đó lãi chưa thực hiện 2.932,9 tỷ'),
                 F('Tiền và tương đương tiền', 2263.8, 'tỷ đồng', '30/09/2026', ('vnf1026',))]
tc['tinh_ra'] = [dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNTT 9T/2026', gia_tri=12.1, don_vi='%', ky='9T/2026', nguon=['vnf1026', 'bpl0626'], tin_cay='cao', cong_thuc='423,7 / 3.500'),
                 dict(chi_tieu='Nợ phải trả / Vốn chủ sở hữu', gia_tri=0.21, don_vi='lần', ky='30/09/2026', nguon=['vnf1026'], tin_cay='cao', cong_thuc='6.994,5 / 32.865,7')]
h.d['no_vay'] = dict(chu_thich='Nợ vay chủ yếu là vay ngắn hạn ngân hàng để cho vay ký quỹ; đã giảm mạnh sau đợt tăng vốn đầu 2026.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo VietnamFinance dẫn BCTC Q3/2026.', nguon=['vnf1026'],
                dong=[['Vay ngắn hạn', '5.650 tỷ (đầu năm 11.332 tỷ)', ['vnf1026']],
                      ['Vay ngắn hạn 30/06/2026', '4.559,5 tỷ (−59,8% từ đầu năm)', ['bpl0726', 'bdt0726']],
                      ['Tổng nợ phải trả', '6.994,5 tỷ', ['vnf1026']]]),
    trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Phụ thuộc tự doanh', noi_dung='Danh mục FVTPL hơn 23.000 tỷ, khoảng 58% tổng tài sản; quý III lỗ FVTPL 1.717,8 tỷ, kéo LNST quý giảm 92,9%.', nguon=['vnf1026']),
                 dict(muc='Tập trung cổ phiếu hệ sinh thái', noi_dung='Danh mục nắm lớn GEX, GEE, EIB, VPX, TCB, VSC; riêng GEE giảm từ 4.419 tỷ (cuối 2025) xuống khoảng 2.252 tỷ giữa 08/2026, giá gốc 1.677 tỷ.', nguon=['bpl0826', 'sb1026']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Dòng tiền thuần từ hoạt động kinh doanh 9T/2026 âm 5.130,1 tỷ, bù bằng hơn 11.026 tỷ thu từ phát hành cổ phiếu.', nguon=['vnf1026']),
                 dict(muc='Không có cổ đông lớn', noi_dung='Sở hữu phân tán trong khoảng 128.000 cổ đông, không ai từ 5%; báo chí đặt câu hỏi về quản trị khi vốn điều lệ lên mức tỷ USD.', nguon=['dbnd0326', 'bpl0626'])]
for a in (('2025-05', 'Ông Hà Huy Hùng vào HĐQT; ông Nguyễn Tuấn Dũng làm Chủ tịch HĐQT', 'quan_tri', ('bpl0626b', 'bpl0626')),
          ('2026-06', 'Đến 30/06/2026 đã phát hành khoảng 919 triệu cổ phiếu, vốn chủ sở hữu lên 32.696 tỷ', 'von', ('bdt0726',)),
          ('2026-06-26', 'ĐHĐCĐ 2026: kế hoạch LNTT 3.500 tỷ, chia cổ tức cổ phiếu 5%', 'quan_tri', ('bpl0626',)),
          ('2026-06-29', 'Ông Hà Huy Hùng làm Chủ tịch HĐQT; ông Nguyễn Tuấn Dũng làm Tổng Giám đốc thay ông Trương Ngọc Lân', 'quan_tri', ('bpl0626b', 'nqs0626')),
          ('2026-09', 'Phát hành 122,5 triệu cổ phiếu trả cổ tức 5%; vốn điều lệ lên 25.728 tỷ', 'von', ('nqs0926',)),
          ('2026-10-09', 'Lộ diện nắm gần 117 triệu cổ phiếu VPB (≈1,17% vốn VPBank)', 'dau_tu', ('sb1026',)),
          ('2026-10-20', 'KQKD 9 tháng: LNTT 423,7 tỷ, −91,7%', 'ket_qua', ('vnf1026',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Doanh thu 6T/2026', cac_so=[('3.002,71 tỷ, +1,6%', 'Báo Pháp luật 19/07 (doanh thu hoạt động)', 'bpl0726'), ('3.033 tỷ (cùng kỳ 2.956)', 'Báo Pháp luật 14/08 (tổng doanh thu)', 'bpl0826')], ket_luan='Khác phạm vi (có thể gồm doanh thu tài chính). Q1 1.653,4 + Q2 1.349,3 + Q3 2.047,6 = 5.050,3 tỷ, khớp số 9T của VietnamFinance, nên dùng doanh thu hoạt động.'),
                    dict(chi_tieu='Vốn điều lệ đầu 2026', cac_so=[('15.314,3 tỷ (vốn góp đầu năm)', 'VietnamFinance', 'vnf1026'), ('24.500 tỷ', 'Báo Pháp luật (ĐHĐCĐ)', 'bpl0626')], ket_luan='15.314 tỷ là số 31/12/2025; 24.500 tỷ là sau đợt phát hành khoảng 919 triệu cổ phiếu nửa đầu 2026.'),
                    dict(chi_tieu='Tổng tài sản 30/06/2026', cac_so=[('38.592,3 tỷ', 'Báo Pháp luật', 'bpl0726'), ('hơn 38.529 tỷ', 'Báo Đầu tư', 'bdt0726')], ket_luan='Lệch nhỏ, chưa xác định số đúng; không dùng cho biểu đồ.')]
h.d['chua_co'] = ['Danh sách HĐQT, Ban kiểm soát nhiệm kỳ 2026–2031 đầy đủ.', 'LNTT riêng quý II/2026 công bố trực tiếp (đang tự tính 75,6 tỷ).', 'Công ty con, công ty liên kết (nếu có).', 'Chi tiết danh mục tự doanh 30/09/2026 theo mã cổ phiếu.', 'Tỷ lệ an toàn tài chính 30/09/2026.', 'Thị phần môi giới 2026.']
h.save()

# TEN: CTCP Cơ Điện Lạnh
# NGANH: Điện, nước, bất động sản cho thuê, cơ điện (M&E)
# ---------- REE
h = Ho('REE', 'CTCP Cơ Điện Lạnh', 'ree.json', phien_ban='2026-12-22'); F = Ho.F
h.src('ar25', 'REE — Báo cáo thường niên năm 2025', '16/03/2026', 'https://static2.vietstock.vn/vietstock/2026/3/17/20260316___ree___bao_cao_thuong_nien_nam_2025.pdf', 'Doanh nghiệp tự công bố')
h.src('cafef_q3', 'CafeF — Cơ Điện Lạnh (REE) báo doanh thu cao nhất lịch sử, mảng BĐS đi lùi', '30/10/2026', 'https://cafef.vn/co-dien-lanh-ree-bao-doanh-thu-cao-nhat-lich-su-mang-bds-di-lui-188261030081005122.chn')
h.src('bpl_q3', 'Báo Pháp luật — REE lãi ròng 9 tháng vượt 2.100 tỷ đồng, đẩy mạnh giải ngân dự án năng lượng', '30/10/2026', 'https://doanhnhan.baophapluat.vn/cong-ty-co-phan-co-dien-lanh-ree-lai-rong-9-thang-vuot-2-100-ty-dong-day-manh-giai-ngan-du-an-nang-luong.html')
h.src('vnb_q3', 'VnBusiness — REE: Nợ phải trả phình thêm 2.740 tỷ đồng, cổ phiếu giảm gần 30% từ đỉnh', '02/11/2026', 'https://vnbusiness.vn/ree-no-phai-tra-phinh-them-2740-ty-dong-co-phieu-giam-gan-30-dinh.html')
h.src('mk_q2', 'Mekong ASEAN — REE có hơn 14.000 tỷ đồng lợi nhuận chưa phân phối', '01/08/2026', 'https://mekongasean.vn/ree-co-hon-14000-ty-dong-loi-nhuan-chua-phan-phoi-57980.html')
h.src('bm_q1', 'Báo Mới (theo Mekong ASEAN) — REE báo lãi quý 1/2026 cao nhất 11 quý', '30/04/2026', 'https://baomoi.com/ree-bao-lai-quy-1-2026-cao-nhat-11-quy-c55057820.epi')
h.src('bpl_dh', 'Báo Pháp luật — ĐHĐCĐ 2026: REE đặt mục tiêu lãi hơn 2.800 tỷ đồng, dồn lực cho năng lượng tái tạo', '31/03/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-2026-co-dien-lanh-ree-dat-muc-tieu-lai-hon-2-800-ty-dong-don-luc-cho-nang-luong-tai-tao.html')
h.src('bpl_von', 'Báo Pháp luật — REE tăng vốn lên 6.229 tỷ đồng, bà Nguyễn Thị Mai Thanh rời ghế Chủ tịch', '26/05/2026', 'https://doanhnhan.baophapluat.vn/ree-tang-von-len-6-229-ty-dong-nu-tuong-nguyen-thi-mai-thanh-roi-ghe-chu-tich.html')
h.src('bpl_pv07', 'Báo Pháp luật — Platinum Victory muốn nâng sở hữu tại REE lên gần 45%, ông Nguyễn Ngọc Thái Bình chính thức làm Tổng Giám đốc', '18/07/2026', 'https://doanhnhan.baophapluat.vn/platinum-victory-muon-nang-so-huu-tai-ree-len-gan-45-ong-nguyen-ngoc-thai-binh-chinh-thuc-lam-tong-giam-doc.html')
h.src('bpl_pv09', 'Báo Pháp luật — REE: quỹ ngoại Platinum Victory tiếp tục mua hụt 20,5 triệu cổ phiếu, hoàn tất phân phối cổ phiếu ESOP', '24/09/2026', 'https://doanhnhan.baophapluat.vn/co-dien-lanh-ree-quy-ngoai-platinum-victory-tiep-tuc-mua-hut-20-5-trieu-co-phieu-hoan-tat-phan-phoi-co-phieu-esop.html')
h.src('mk_dhbt', 'Mekong ASEAN — Bà Nguyễn Thị Mai Thanh chính thức rời HĐQT REE sau hơn 3 thập kỷ gắn bó', '11/07/2026', 'https://mekongasean.vn/ba-nguyen-thi-mai-thanh-chinh-thuc-roi-hdqt-ree-sau-hon-3-thap-ky-gan-bo-57251.html')
h.src('vnb0226', 'VnBusiness — Hai lãnh đạo có liên quan tới cổ đông ngoại đều từ nhiệm chức vụ tại REE', '10/02/2026', 'https://vnbusiness.vn/hai-lanh-dao-co-lien-quan-toi-co-dong-ngoai-deu-tu-nhiem-chuc-vu-tai-ree.html')
h.src('inv0526', 'The Investor — JC&C-backed REE’s longtime chairwoman to step down as son takes CEO role', '16/05/2026', 'https://theinvestor.vn/jcc-backed-rees-longtime-chairwoman-to-step-down-as-son-takes-ceo-role-d19090.html')
h.src('dnse1125', 'DNSE — Con trai Chủ tịch Mai Thanh muốn bán 400.000 cổ phiếu REE', '21/11/2025', 'https://www.dnse.com.vn/senses/tin-tuc/con-trai-chu-tich-mai-thanh-muon-ban-400000-co-phieu-ree-35159952')
h.src('vs_mt', 'Vietstock — Hồ sơ lãnh đạo Nguyễn Thị Mai Thanh', '08/2026', 'https://finance.vietstock.vn/lanh-dao-doanh-nghiep/nguyen-thi-mai-thanh/4673.htm', 'Tổng hợp thị trường')
h.src('vnf1026', 'VietnamFinance — Doanh nghiệp cơ điện gắn với tên tuổi nữ tướng Mai Thanh muốn lập công ty tài chính tại VIFC', '22/10/2026', 'https://vietnamfinance.vn/dn-co-dien-gan-voi-ten-tuoi-nu-tuong-mai-thanh-muon-lap-cong-ty-tai-chinh-tai-vifc-d152479.html')
h.src('bpl_sp2', 'Báo Pháp luật — Nhóm Cơ Điện Lạnh (REE) thoái sạch vốn tại Thủy điện Sử Pán 2', '11/09/2026', 'https://doanhnhan.baophapluat.vn/nhom-co-dien-lanh-ree-thoai-sach-von-tai-thuy-dien-su-pan-2-sp2.html')
h.src('bdt1226', 'Báo Đấu thầu — REE khánh thành loạt nhà máy điện gió tại Vĩnh Long', '18/12/2026', 'https://baodauthau.vn/ree-khanh-thanh-loat-nha-may-dien-gio-tai-vinh-long-post216041.html')

h.d['gioi_thieu'] = 'Tập đoàn đa ngành TP.HCM, khởi đầu từ cơ điện lạnh, nay lợi nhuận đến chủ yếu từ điện (thủy điện, điện gió, nắm cổ phần các nhà máy lớn qua REE Energy), nước sạch và cho thuê văn phòng. Platinum Victory (công ty con 100% của JC&C, Singapore) là cổ đông lớn nhất với 41,7%; từ 10/07/2026 đại diện của quỹ giữ ghế Chủ tịch, nhà sáng lập Nguyễn Thị Mai Thanh rời HĐQT.'
h.ent('ree', 'CTCP Cơ Điện Lạnh', 'holding', ma='REE', san='HOSE', nganh='Điện, nước, bất động sản, cơ điện', ngan='REE', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 6.229 tỷ đồng sau đợt cổ tức cổ phiếu 15% (chốt quyền 19/05/2026).')
h.ent('pv', 'Platinum Victory Pte. Ltd.', 'holding', ngan='Platinum Victory', nuoc_ngoai=True, mo_ta='Công ty đầu tư 100% vốn của Jardine Cycle & Carriage (JC&C).')
h.ent('jcc', 'Jardine Cycle & Carriage', 'holding', ngan='JC&C', nuoc_ngoai=True)
h.ent('nmt', 'Nguyễn Thị Mai Thanh', 'ca_nhan', vai='Nhà sáng lập; Chủ tịch Ủy ban Chiến lược')
h.ent('nnh', 'Nguyễn Ngọc Hải', 'ca_nhan', vai='Cổ đông lớn', an_vai=True)
h.ent('ntb', 'Nguyễn Ngọc Thái Bình', 'ca_nhan', vai='Tổng Giám đốc (từ 2026)')
h.ent('llw', 'Lee Liang Whye', 'ca_nhan', vai='Chủ tịch HĐQT (từ 10/07/2026)')
h.ent('hfic', 'Công ty Đầu tư Tài chính Nhà nước TP.HCM (HFIC)', 'nha_nuoc', ngan='HFIC')
for i, t, n, ma in (('reee', 'CTCP Năng lượng REE', 'REE Energy', None),
                    ('tbc', 'CTCP Thủy điện Thác Bà', 'Thủy điện Thác Bà', 'TBC'),
                    ('vsh', 'CTCP Thủy điện Vĩnh Sơn – Sông Hinh', 'Vĩnh Sơn – Sông Hinh', 'VSH'),
                    ('tmp', 'CTCP Thủy điện Thác Mơ', 'Thủy điện Thác Mơ', 'TMP'),
                    ('tbc2', 'CTCP Thủy điện Thác Bà 2', 'Thác Bà 2', None),
                    ('chp', 'CTCP Thủy điện Miền Trung', 'Thủy điện Miền Trung', 'CHP'),
                    ('tbw', 'CTCP Phong điện Thuận Bình', 'Phong điện Thuận Bình', None),
                    ('pc', 'Cụm dự án điện gió Phú Cường 1A, 1B', 'Điện gió Phú Cường', None),
                    ('sp2', 'CTCP Thủy điện Sử Pán 2', 'Sử Pán 2 (đã thoái)', 'SP2'),
                    ('reef', 'Công ty TNHH REE Energy Finance', 'REE Energy Finance (VIFC)', None),
                    ('me', 'CTCP Kỹ thuật Cơ Điện Lạnh REE (REE M&E)', 'REE M&E', None),
                    ('reetech', 'CTCP Điện máy R.E.E (Reetech)', 'Reetech', None),
                    ('land', 'CTCP Bất động sản REE (REE Land)', 'REE Land', None),
                    ('water', 'CTCP Nước REE (REE Water)', 'REE Water', None),
                    ('tdw', 'CTCP Cấp nước Thủ Đức', 'Cấp nước Thủ Đức', 'TDW')):
    k = dict(ngan=n)
    if ma: k.update(ma=ma)
    h.ent(i, t, 'cong_ty', **k)

A = ('ar25',)
h.rel('pv', 'ree', 'so_huu', 41.7, '22/09/2026', ('bpl_pv09', 'ar25'), ghi='Khoảng 259,8 triệu cổ phiếu. Đăng ký mua thêm ba đợt (01–02, 06–07, 08–09/2026) để lên 44,99% nhưng không mua được.')
h.rel('jcc', 'pv', 'so_huu', 100, '16/05/2026', ('inv0526',))
h.rel('nmt', 'ree', 'so_huu', 12.8, '27/02/2026', A + ('dnse1125',), ghi='Danh sách trong BCTN 2025, trước đợt cổ tức cổ phiếu 15%.')
h.rel('nnh', 'ree', 'so_huu', 5.5, '27/02/2026', A)
h.rel('hfic', 'ree', 'so_huu', 5.3, '27/02/2026', A, ghi='BCTN ghi "Nhà nước (HFIC)".')
h.rel('ntb', 'ree', 'so_huu', 1.98, '21/11/2025', ('dnse1125',), 'trung_binh', 'Hơn 10,7 triệu cổ phiếu trước khi đăng ký bán 400.000 cổ phiếu (11/2025); tỷ lệ mới chưa có.')
h.rel('nnh', 'nmt', 'gia_dinh', ngay='08/2026', src=('vs_mt',), ghi='Chồng bà Nguyễn Thị Mai Thanh (theo danh sách người liên quan).')
h.rel('ntb', 'nmt', 'gia_dinh', ngay='05/2026', src=('mk_dhbt', 'inv0526'), ghi='Con trai bà Nguyễn Thị Mai Thanh.')
h.rel('llw', 'ree', 'lanh_dao', ngay='10/07/2026', src=('mk_dhbt', 'bpl_pv07'), chuc='Chủ tịch HĐQT; đại diện Platinum Victory')
h.rel('ntb', 'ree', 'lanh_dao', ngay='10/07/2026', src=('bpl_von', 'bpl_pv07'), chuc='Tổng Giám đốc, người đại diện theo pháp luật')
h.rel('nmt', 'ree', 'lanh_dao', ngay='10/07/2026', src=('mk_dhbt',), chuc='Chủ tịch Ủy ban Chiến lược (rời HĐQT 10/07/2026)')
h.rel('llw', 'pv', 'lanh_dao', ngay='2026', src=('mk_dhbt',), chuc='Người đại diện')
h.rel('ree', 'reee', 'so_huu', 100, '31/12/2025', A + ('vnf1026',), ghi='Vốn điều lệ REE Energy 10.500 tỷ đồng.')
h.rel('reee', 'tbc', 'so_huu', 60.42, '31/12/2025', A, ghi='Tỷ lệ của nhóm REE theo BCTN.')
h.rel('reee', 'vsh', 'so_huu', 52.58, '31/12/2025', A)
h.rel('reee', 'tmp', 'so_huu', 42.63, '31/12/2025', A)
h.rel('reee', 'tbc2', 'so_huu', 35.6, '31/12/2025', A)
h.rel('reee', 'chp', 'so_huu', 24.25, '31/12/2025', A)
h.rel('reee', 'tbw', 'so_huu', 50, '31/12/2025', A)
h.rel('reee', 'pc', 'so_huu', 90, '03/2026', ('bpl_dh',), 'trung_binh', 'ĐHĐCĐ 03/2026 nêu đã mua 90%.')
h.rel('reee', 'sp2', 'so_huu', None, '30/09/2026', ('bpl_sp2',), 'trung_binh', 'Đăng ký bán toàn bộ 8.068.250 cổ phiếu (39,12%) trong 14–30/09/2026; Q3 ghi nhận 86 tỷ lãi thoái vốn.')
h.rel('reee', 'reef', 'so_huu', 100, '22/10/2026', ('vnf1026',), ghi='Vốn dự kiến 1 triệu USD (26,2 tỷ đồng), đặt tại Trung tâm Tài chính Quốc tế TP.HCM.')
h.rel('ree', 'me', 'so_huu', 90.91, '31/12/2025', A)
h.rel('ree', 'reetech', 'so_huu', 99.99, '31/12/2025', A)
h.rel('ree', 'land', 'so_huu', 100, '31/12/2025', A)
h.rel('ree', 'water', 'so_huu', 100, '31/12/2025', A)
h.rel('water', 'tdw', 'so_huu', 44.17, '31/12/2025', A, ghi='Tỷ lệ của nhóm REE theo BCTN.')
h.d['kiem_soat'] = dict(nhom=['pv'], ten_nhom='Platinum Victory (JC&C)', chu_thich_co_dong='Danh sách cổ đông lớn chốt 27/02/2026 (BCTN 2025); Platinum Victory cập nhật 09/2026.', nguon_co_dong=['ar25', 'bpl_pv09'],
    ghi_chu='Platinum Victory 41,7% là cổ đông lớn nhất và giữ ghế Chủ tịch từ 10/07/2026. Gia đình bà Mai Thanh (bà 12,8%, ông Nguyễn Ngọc Hải 5,5%, con trai khoảng 2%) giữ ghế Tổng Giám đốc. HFIC 5,3%; cổ đông khác 34,7%.', nguon=['ar25', 'mk_dhbt', 'dnse1125'])

tc = h.d['tai_chinh']
C = ('cafef_q3',)
tc['chinh'] = [F('Doanh thu thuần', 8167, 'tỷ đồng', '9T/2026', C, ghi='+14%; 67% kế hoạch năm'),
               F('LNST thuộc cổ đông công ty mẹ', 2134, 'tỷ đồng', '9T/2026', C, ghi='+12%; 76% kế hoạch năm'),
               F('Tổng tài sản', 44397.6, 'tỷ đồng', '30/09/2026', ('vnb_q3', 'cafef_q3'), ghi='+11% so với đầu năm'),
               F('Nợ vay', 11465, 'tỷ đồng', '30/09/2026', C, 'trung_binh', '"Khoảng"; +6% so với đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=2471, nguon=['mk_q2'], cach_tinh='= 6T (4.897) − Q2 (2.426)', tin_cay='trung_binh'),
             dict(ky='Q2/2026', gia_tri=2426, nguon=['mk_q2'], ghi='Khoảng −3,5%', tin_cay='trung_binh'),
             dict(ky='Q3/2026', gia_tri=3269.6, nguon=['vnb_q3', 'cafef_q3'], ghi='+28,1%; cao nhất lịch sử')]
tc['kqkd'] = [F('Doanh thu thuần', 3269.6, 'tỷ đồng', 'Q3/2026', ('vnb_q3', 'cafef_q3'), ghi='+28,1%'),
              F('Lợi nhuận gộp', 1088, 'tỷ đồng', 'Q3/2026', C, ghi='+16%; biên gộp 33,3% (cùng kỳ 36,7%)'),
              F('Doanh thu tài chính', 213, 'tỷ đồng', 'Q3/2026', C + ('bpl_q3',), ghi='Gấp đôi; gồm hơn 105 tỷ lãi tiền gửi và 86 tỷ lãi thoái vốn Sử Pán 2'),
              F('Chi phí lãi vay', 192.2, 'tỷ đồng', 'Q3/2026', ('vnb_q3',), ghi='Cùng kỳ 179 tỷ'),
              F('Lãi từ công ty liên doanh, liên kết', 219.7, 'tỷ đồng', 'Q3/2026', ('vnb_q3',), ghi='Cùng kỳ 242,6 tỷ'),
              F('Chi phí quản lý doanh nghiệp', 185.1, 'tỷ đồng', 'Q3/2026', ('vnb_q3',), ghi='+47,9%'),
              F('Lợi nhuận sau thuế', 926, 'tỷ đồng', 'Q3/2026', C, 'trung_binh', '"Gần 926 tỷ"; +12%'),
              F('LNST thuộc cổ đông công ty mẹ', 788, 'tỷ đồng', 'Q3/2026', C + ('vnb_q3',), ghi='+17%'),
              F('LNST công ty mẹ (riêng)', 159.8, 'tỷ đồng', 'Q3/2026', ('vnb_q3',), ghi='−49,6%; cổ tức nhận về giảm từ 244,1 xuống 36,97 tỷ'),
              F('Doanh thu thuần', 2426, 'tỷ đồng', 'Q2/2026', ('mk_q2',), 'trung_binh', '"Khoảng"; −3,5%'),
              F('Lợi nhuận sau thuế', 782, 'tỷ đồng', 'Q2/2026', ('mk_q2',), ghi='+6%'),
              F('Lợi nhuận sau thuế', 939, 'tỷ đồng', 'Q1/2026', ('mk_q2', 'bm_q1'), 'trung_binh', 'Báo Mới ghi "gần 939 tỷ", cao nhất 11 quý', cach='= 6T (1.721) − Q2 (782)'),
              F('Doanh thu thuần', 4897, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+7%'),
              F('Lợi nhuận trước thuế', 1939, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+12%'),
              F('Lợi nhuận sau thuế', 1721, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+11%'),
              F('Doanh thu thuần', 8167, 'tỷ đồng', '9T/2026', C, ghi='+14%'),
              F('Lợi nhuận sau thuế', 2647, 'tỷ đồng', '9T/2026', C, ghi='+11%'),
              F('LNST thuộc cổ đông công ty mẹ', 2134, 'tỷ đồng', '9T/2026', C, ghi='+12%'),
              F('Doanh thu kế hoạch', 12230, 'tỷ đồng', 'Năm 2026', ('bpl_dh',), ghi='+22,2% so với 2025'),
              F('LNST kế hoạch', 2814, 'tỷ đồng', 'Năm 2026', ('bpl_dh',), ghi='+11,3%; khớp mức tăng so với LNST cổ đông mẹ 2025 (2.529 tỷ)'),
              F('Doanh thu', 10012, 'tỷ đồng', 'Năm 2025', A),
              F('Lợi nhuận sau thuế hợp nhất', 3150, 'tỷ đồng', 'Năm 2025', A),
              F('LNST thuộc cổ đông công ty mẹ', 2529, 'tỷ đồng', 'Năm 2025', A)]
tc['can_doi'] = [F('Tổng tài sản', 44397.6, 'tỷ đồng', '30/09/2026', ('vnb_q3',)),
                 F('Tài sản ngắn hạn', 14600, 'tỷ đồng', '30/09/2026', ('bpl_q3',), 'trung_binh', '"Hơn 14.600 tỷ"'),
                 F('Tiền và tương đương tiền', 3000, 'tỷ đồng', '30/09/2026', ('bpl_q3',), 'trung_binh', '"Khoảng"; 30/06/2026 là 3.332 tỷ'),
                 F('Chứng khoán kinh doanh', 733, 'tỷ đồng', '30/09/2026', ('bpl_q3',), ghi='Chủ yếu cổ phiếu VIB'),
                 F('Hàng tồn kho', 2090, 'tỷ đồng', '30/09/2026', C, ghi='+37%'),
                 F('Chi phí xây dựng cơ bản dở dang', 4857, 'tỷ đồng', '30/09/2026', C, ghi='Đầu năm 2.433 tỷ; điện gió 3.950,5 tỷ, thủy điện 723 tỷ'),
                 F('Nợ phải trả', 18018.8, 'tỷ đồng', '30/09/2026', ('vnb_q3', 'cafef_q3'), ghi='+18%, tăng khoảng 2.740 tỷ'),
                 F('Nợ vay', 11465, 'tỷ đồng', '30/09/2026', C, 'trung_binh', '"Khoảng"'),
                 F('Vốn chủ sở hữu', 25677, 'tỷ đồng', '30/06/2026', ('mk_q2',), 'trung_binh', '"Khoảng"; lợi nhuận chưa phân phối khoảng 14.081 tỷ'),
                 F('Tổng tài sản', 40075, 'tỷ đồng', '31/12/2025', A),
                 F('Vốn chủ sở hữu', 24797, 'tỷ đồng', '31/12/2025', A, ghi='Phần của cổ đông công ty mẹ 20.946 tỷ')]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', cong_thuc='44.397,6 − 18.018,8', ket_qua=26378.8, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu', cong_thuc='11.465 / 26.378,8', ket_qua=43.5, don_vi='%', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='LNST cổ đông mẹ 6T/2026 suy ra', cong_thuc='2.134 − 788', ket_qua=1346, don_vi='tỷ đồng', ky='6T/2026', tin_cay='trung_binh')]
h.d['hoat_dong'] = [F('Doanh thu mảng cơ điện lạnh và thương mại', 3208, 'tỷ đồng', '9T/2026', C, ghi='+41%'),
                    F('LNST mảng cơ điện lạnh và thương mại', 205, 'tỷ đồng', '9T/2026', C, ghi='+86%'),
                    F('Giá trị hợp đồng M&E ký mới', 9069, 'tỷ đồng', '9T/2026', C),
                    F('Doanh thu mảng năng lượng', 3900, 'tỷ đồng', '9T/2026', ('bpl_q3',), 'trung_binh', '"Hơn 3.900 tỷ"; giá điện bình quân +42%, sản lượng giảm nhẹ'),
                    F('LNST mảng năng lượng', 1100, 'tỷ đồng', '9T/2026', ('bpl_q3',), 'trung_binh', '"Hơn 1.100 tỷ"'),
                    F('Doanh thu mảng bất động sản', 961, 'tỷ đồng', '9T/2026', C, ghi='−7%; phát triển BĐS giảm từ 175 tỷ còn khoảng 1 tỷ'),
                    F('Lợi nhuận mảng bất động sản', 404, 'tỷ đồng', '9T/2026', C, ghi='−13%; Báo Pháp luật ghi LNST cho thuê văn phòng 411 tỷ'),
                    F('LNST mảng nước và môi trường', 276, 'tỷ đồng', '9T/2026', ('bpl_q3',)),
                    F('LNST mảng năng lượng', 695, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+6,7%'),
                    F('LNST mảng nước và môi trường', 190, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+18%'),
                    F('LNST mảng cơ điện lạnh và thương mại', 89, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='+109%'),
                    F('LNST mảng bất động sản', 254, 'tỷ đồng', '6T/2026', ('mk_q2',), ghi='−21%'),
                    F('Tỷ lệ lấp đầy văn phòng cho thuê', 91.9, '%', '03/2026', ('bpl_dh',), ghi='Mục tiêu 97%'),
                    F('Công suất điện gió Duyên Hải 2 và 3 (V1-3, V1-5, V1-6)', 128, 'MW', '17/12/2026', ('bdt1226',), ghi='Khánh thành 17/12/2026; dự kiến gần 344 triệu kWh/năm'),
                    F('Công suất cụm V3-5 và V3-7 (khởi công)', 449, 'MW', '17/12/2026', ('bdt1226',), ghi='Dự kiến vận hành cuối 2028'),
                    F('Công suất điện gió Phú Cường', 200, 'MW', '03/2026', ('bpl_dh',), ghi='Khoảng 300 triệu USD; Báo Pháp luật 10/2026 ghi vốn hơn 9.000 tỷ, vận hành dự kiến Q4/2027')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Nợ vay tăng theo giải ngân điện gió (cơ cấu vốn dự án 30% tự có, 70% vay); phần lớn là vay dài hạn.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do báo chí thuật lại; số cuối 2025 theo BCTN.', nguon=['cafef_q3', 'bpl_q3', 'vnb_q3', 'ar25'],
        dong=[['Tổng nợ vay, 30/09/2026', 'khoảng 11.465 tỷ (+6%)', ['cafef_q3'], 'trung_binh', False],
              ['Vay dài hạn, 30/09/2026', 'hơn 10.000 tỷ', ['bpl_q3', 'vnb_q3'], 'trung_binh', False],
              ['Vay ngắn hạn, 30/09/2026', 'khoảng 1.300 tỷ', ['bpl_q3', 'vnb_q3'], 'trung_binh', False],
              ['Nợ ròng / vốn chủ, 30/09/2026', '16% (đầu năm 17%)', ['bpl_q3', 'vnb_q3'], 'cao', False],
              ['Vay và nợ thuê tài chính, 30/06/2026', 'khoảng 10.195 tỷ', ['mk_q2'], 'trung_binh', False],
              ['Vay ngắn hạn / dài hạn, 31/12/2025', '1.473 / 9.380 tỷ', ['ar25'], 'cao', False],
              ['Chi phí lãi vay Q3/2026', '192,2 tỷ (cùng kỳ 179 tỷ)', ['vnb_q3'], 'cao', False]],
        ghi='Chi phí xây dựng dở dang gấp đôi đầu năm (4.857 tỷ) cho thấy nợ vay còn tăng khi các dự án điện gió vào giai đoạn giải ngân lớn.'),
    chu_thich_tp='Lô trái phiếu dài hạn do báo chí nêu năm 2026; dư nợ hiện tại chưa có.', nguon_tp=['bpl_pv09'],
    trai_phieu=[dict(ma='REEH1929001', loai='Riêng lẻ', quy_mo=2318, lai='', dao_han='28/01/2029', bao_dam='', trang_thai='Đang lưu hành; phát hành 28/01/2019, kỳ hạn 10 năm; trả khoảng 81,8 tỷ lãi trong 6T/2026', nguon=['bpl_pv09'])])
h.d['rui_ro'] = [dict(muc='Thủy văn và El Niño', noi_dung='Sản lượng điện 9 tháng 2026 giảm nhẹ do thủy văn; mảng điện được bù nhờ giá điện bình quân tăng 42% và nguồn thu từ nhiệt điện, năng lượng tái tạo.', nguon=['bpl_q3']),
                 dict(muc='Nợ vay tăng theo điện gió', noi_dung='Nợ phải trả tăng khoảng 2.740 tỷ trong 9 tháng; xây dựng dở dang gấp đôi; chi phí lãi vay tăng.', nguon=['vnb_q3', 'cafef_q3']),
                 dict(muc='Lợi nhuận công ty mẹ riêng giảm', noi_dung='LNST công ty mẹ riêng Q3 giảm gần 50% do cổ tức nhận từ công ty con giảm mạnh.', nguon=['vnb_q3']),
                 dict(muc='Biên lợi nhuận và chi phí', noi_dung='Biên gộp Q3 giảm từ 36,7% xuống 33,3%; chi phí bán hàng và quản lý tăng 43–48%; mảng bất động sản đi lùi.', nguon=['cafef_q3', 'bpl_q3']),
                 dict(muc='Thay đổi quản trị', noi_dung='Chủ tịch, Tổng Giám đốc và Giám đốc tài chính cùng thay trong năm 2026; cổ đông lớn nhất đăng ký mua thêm nhiều lần không thành.', nguon=['mk_dhbt', 'bpl_pv09'])]
for a in (('2026-01-20', 'Platinum Victory đăng ký mua hơn 17,8 triệu cổ phiếu để lên 44,99%', 'von', ('vnb0226',)),
          ('2026-03-31', 'ĐHĐCĐ 2026: kế hoạch doanh thu 12.230 tỷ, LNST 2.814 tỷ; cổ tức 2025 gồm 10% tiền và 15% cổ phiếu; bầu ông Lee Liang Whye và ông Nirukt Narain Sapru vào HĐQT', 'quan_tri', ('bpl_dh',)),
          ('2026-05-19', 'Chốt quyền nhận cổ tức cổ phiếu 15%, vốn điều lệ lên khoảng 6.229 tỷ', 'von', ('bpl_von',)),
          ('2026-05-31', 'Ông Ashok Ramachandran thôi chức Tổng Giám đốc', 'quan_tri', ('bpl_von', 'bpl_pv07')),
          ('2026-07-10', 'ĐHĐCĐ bất thường: bà Nguyễn Thị Mai Thanh và ông Ashok Ramachandran rời HĐQT; ông Lee Liang Whye làm Chủ tịch; ông Nguyễn Ngọc Thái Bình làm Tổng Giám đốc', 'quan_tri', ('mk_dhbt', 'bpl_pv07')),
          ('2026-08-19', 'Kết thúc phân phối 500.000 cổ phiếu ESOP giá 10.000 đồng cho 54 người', 'von', ('bpl_pv09',)),
          ('2026-09-22', 'Platinum Victory kết thúc đợt đăng ký mua 20,48 triệu cổ phiếu, không mua được cổ phiếu nào', 'von', ('bpl_pv09',)),
          ('2026-09-30', 'REE Energy hết hạn bán toàn bộ 39,12% Thủy điện Sử Pán 2', 'tai_cau_truc', ('bpl_sp2', 'bpl_q3')),
          ('2026-10-22', 'Lập REE Energy Finance tại Trung tâm Tài chính Quốc tế TP.HCM, vốn 1 triệu USD', 'mo_rong', ('vnf1026',)),
          ('2026-10-30', 'KQKD 9 tháng: doanh thu 8.167 tỷ, LNST cổ đông mẹ 2.134 tỷ, +12%', 'ket_qua', C),
          ('2026-12-17', 'Khánh thành 128 MW điện gió Duyên Hải 2, 3; khởi công cụm V3-5, V3-7 (449 MW) tại Vĩnh Long', 'mo_rong', ('bdt1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Lợi nhuận mảng bất động sản 9T/2026', cac_so=[('404 tỷ (mảng bất động sản)', 'CafeF', 'cafef_q3'), ('411 tỷ (LNST cho thuê văn phòng)', 'Báo Pháp luật', 'bpl_q3')], ket_luan='Khác phạm vi: số của Báo Pháp luật chỉ tính cho thuê văn phòng; mảng phát triển BĐS gần như không có doanh thu.'),
                    dict(chi_tieu='Sở hữu của bà Nguyễn Thị Mai Thanh', cac_so=[('12,8% (27/02/2026)', 'BCTN 2025', 'ar25'), ('80.092.114 cổ phiếu (08/2026), khoảng 12,86% trên 622,9 triệu cổ phiếu (tự tính)', 'Vietstock', 'vs_mt')], ket_luan='Khớp nhau sau đợt cổ tức cổ phiếu 15%; dùng 12,8% của BCTN.'),
                    dict(chi_tieu='Thời điểm ông Nguyễn Ngọc Thái Bình nhận chức Tổng Giám đốc', cac_so=[('hiệu lực 10/07/2026 (Nghị quyết 12/2026/NQ-HĐQT-REE)', 'Báo Pháp luật', 'bpl_von'), ('được bổ nhiệm tháng 05/2026', 'Mekong ASEAN', 'mk_dhbt')], ket_luan='HĐQT ra nghị quyết 05/2026, hiệu lực 10/07/2026; trong khoảng 31/05–10/07 bà Mai Thanh tạm làm người đại diện pháp luật.')]
h.d['chua_co'] = ['LNTT Q3/2026 và 9T/2026.', 'Vốn chủ sở hữu 30/09/2026 (hiện là số suy ra).', 'Dư nợ còn lại và lãi suất trái phiếu REEH1929001.', 'Tỷ lệ sở hữu tại Thủy điện Trị An, Sông Ba, BWE, Điện gió Duyên Hải; tỷ lệ mới của ông Nguyễn Ngọc Thái Bình.', 'Tổng công suất điện đang vận hành sau khi Duyên Hải 2, 3 vào vận hành.', 'Danh sách cổ đông lớn sau đợt cổ tức cổ phiếu 05/2026.']
h.save()

# TEN: Ngân hàng TMCP Xuất Nhập khẩu Việt Nam
# NGANH: Ngân hàng
# ---------- EIB
h = Ho('EIB', 'Ngân hàng TMCP Xuất Nhập khẩu Việt Nam', 'eximbank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl_cd', 'Báo Pháp luật — Eximbank duy trì cơ cấu 6 cổ đông nắm từ 1% vốn cùng các định chế lớn', '10/12/2026', 'https://doanhnhan.baophapluat.vn/eximbank-eib-duy-tri-co-cau-6-co-dong-nam-tu-1-von-cung-cac-dinh-che-lon.html')
h.src('antd1126', 'An ninh Thủ đô — Eximbank: lợi nhuận hụt hơi, cho vay khách hàng giảm hơn 32.000 tỷ đồng', '05/11/2026', 'https://anninhthudo.vn/eximbank-loi-nhuan-hut-hoi-cho-vay-khach-hang-giam-hon-32000-ty-dong-post674588.antd')
h.src('inv1126', 'The Investor — Eximbank posts contrasting results in Q3', '04/11/2026', 'https://theinvestor.vn/eximbank-posts-contrasting-results-in-q3-d20359.html')
h.src('bpl1026', 'Báo Pháp luật — Eximbank lợi nhuận 9 tháng đạt 864 tỷ đồng, tiếp tục định hướng phát triển thận trọng và bền vững', '31/10/2026', 'https://doanhnhan.baophapluat.vn/eximbank-eib-loi-nhuan-9-thang-dat-864-ty-dong-tiep-tuc-dinh-huong-phat-trien-than-trong-va-ben-vung.html')
h.src('tbtc1026', 'Thời báo Tài chính — Eximbank công bố kết quả kinh doanh quý III', '31/10/2026', 'https://thoibaotaichinhvietnam.vn/eximbank-cong-bo-ket-qua-kinh-doanh-quy-iii-tiep-tuc-dinh-huong-phat-trien-than-trong-va-ben-vung-206208.html')
h.src('vt1026', 'VietTimes — ĐHĐCĐ bất thường Eximbank: đưa CEO vào HĐQT, bỏ trần 6% cho khối ngoại', '14/10/2026', 'https://viettimes.vn/dhdcd-bat-thuong-eximbank-dua-ceo-vao-hdqt-do-tran-6-cho-khoi-ngoai-post206986.html')
h.src('vt0926', 'VietTimes — Nợ xấu tăng, dự phòng mỏng và thách thức tiềm ẩn của Eximbank', '28/09/2026', 'https://viettimes.vn/no-xau-tang-du-phong-mong-va-thach-thuc-tiem-an-cua-eximbank-post206355.html')
h.src('nqs0926', 'Người Quan sát — Eximbank trước thềm ĐHĐCĐ bất thường: lợi nhuận 6 tháng giảm 55%, nợ xấu vượt ngưỡng 3%', '17/09/2026', 'https://nguoiquansat.vn/eximbank-truoc-them-dhdcd-bat-thuong-loi-nhuan-6-thang-giam-55-no-xau-vuot-nguong-3-316733.html')
h.src('bdt0826', 'Báo Đầu tư — Eximbank có Tổng giám đốc mới là bà Phạm Thị Huyền Trang', '01/08/2026', 'https://baodautu.vn/eximbank-co-tong-giam-doc-moi-la-ba-pham-thi-huyen-trang-d659747.html')
h.src('antd0726', 'An ninh Thủ đô — Eximbank thay Chủ tịch Hội đồng quản trị', '25/07/2026', 'https://anninhthudo.vn/eximbank-thay-chu-tich-hoi-dong-quan-tri-post660824.antd')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ Eximbank 2026: giữ lại gần 3.400 tỷ đồng lợi nhuận để củng cố nền tảng', '28/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-eximbank-eib-2026-giu-lai-gan-3-400-ty-dong-loi-nhuan-de-cung-co-nen-tang-cuu-chu-tich-gelex-gia-nhap-hdqt.html')
h.src('bdt0426', 'Báo Đầu tư — ĐHĐCĐ Eximbank: những điểm đáng chú ý trong kế hoạch kinh doanh và phương án nhân sự cấp cao', '13/04/2026', 'https://baodautu.vn/dhdcd-eximbank-nhung-diem-dang-chu-y-trong-ke-hoach-kinh-doanh-va-phuong-an-nhan-su-cap-cao-d567196.html')
h.src('bpl0126', 'Báo Pháp luật — Eximbank báo lãi hơn 1.500 tỷ đồng, ưu tiên dự phòng rủi ro trong giai đoạn chuyển đổi', '30/01/2026', 'https://doanhnhan.baophapluat.vn/eximbank-eib-bao-lai-hon-1-500-ty-dong-uu-tien-du-phong-rui-ro-trong-giai-doan-chuyen-doi.html')
h.src('vnba1124', 'Hiệp hội Ngân hàng — Eximbank được Ngân hàng Nhà nước chấp thuận tăng vốn điều lệ', '27/11/2024', 'https://vnba.org.vn/vi/eximbank-duoc-ngan-hang-nha-nuoc-chap-thuan-tang-von-dieu-le-16089.htm')
h.src('eib_amc', 'Eximbank — Trang Eximbank AMC (website)', '12/2026', 'https://eximbank.com.vn/en/eximbank-amc', 'Doanh nghiệp tự công bố')

h.d['gioi_thieu'] = 'Ngân hàng thương mại cổ phần tư nhân, cổ đông phân tán: Gelex nắm 10%, Chứng khoán VIX 4,83% và Vietcombank 4,51% (danh sách 08/12/2026). Năm 2026 thay gần hết HĐQT và ban điều hành, bỏ trần 6% sở hữu nước ngoài. Lợi nhuận 9 tháng 2026 giảm 57,8% vì chi phí lãi và dự phòng tăng; cho vay khách hàng thu hẹp 17,6%.'
h.ent('eib', 'Ngân hàng TMCP Xuất Nhập khẩu Việt Nam', 'ngan_hang', ma='EIB', san='HOSE', ngan='Eximbank', trungtam=True, mo_ta='Vốn điều lệ 18.688,1 tỷ đồng từ 25/11/2024 (QĐ 2570/QĐ-NHNN). Mạng lưới 215 chi nhánh và phòng giao dịch.')
h.ent('gex', 'CTCP Tập đoàn GELEX', 'holding', ma='GEX', ngan='GELEX')
h.ent('vix', 'CTCP Chứng khoán VIX', 'cong_ty', ma='VIX', ngan='Chứng khoán VIX')
h.ent('vcb', 'Ngân hàng TMCP Ngoại thương Việt Nam (Vietcombank)', 'ngan_hang', ma='VCB', ngan='Vietcombank')
h.ent('nbh', 'Nguyễn Bích Huyền', 'ca_nhan', vai='Cổ đông')
h.ent('ltct', 'Lương Thị Cẩm Tú', 'ca_nhan', vai='Cổ đông')
h.ent('ltml', 'Lê Thị Mai Loan', 'ca_nhan', vai='Cổ đông')
h.ent('hfic', 'Công ty Đầu tư Tài chính Nhà nước TP.HCM (HFIC)', 'nha_nuoc', ngan='HFIC')
h.ent('nlqa', 'Nguyễn Lê Quốc Anh', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('ptht', 'Phạm Thị Huyền Trang', 'ca_nhan', vai='Tổng Giám đốc, thành viên HĐQT')
h.ent('amc', 'Công ty TNHH Quản lý nợ và Khai thác tài sản Ngân hàng TMCP Xuất Nhập khẩu Việt Nam (Eximbank AMC)', 'cong_ty', ngan='Eximbank AMC')
C = ('bpl_cd',); N = '08/12/2026'
h.rel('gex', 'eib', 'so_huu', 10, N, C, 'trung_binh', '"Khoảng 187 triệu cổ phiếu".')
h.rel('vix', 'eib', 'so_huu', 4.83, N, C, ghi='90 triệu cổ phiếu.')
h.rel('vcb', 'eib', 'so_huu', 4.51, N, C, 'trung_binh', '"Khoảng 78,9 triệu cổ phiếu"; số cổ phiếu và tỷ lệ chưa khớp nhau (xem đối chiếu).')
h.rel('nbh', 'eib', 'so_huu', 2.9, N, C, ghi='54 triệu cổ phiếu; người có liên quan thêm 36 triệu (1,94%).')
h.rel('ltct', 'eib', 'so_huu', 1.12, N, C, 'trung_binh', '"Hơn 19,5 triệu cổ phiếu".')
h.rel('ltml', 'eib', 'so_huu', 1.03, N, C, 'trung_binh', '"Gần 18 triệu cổ phiếu"; người có liên quan 19.540 cổ phiếu.')
h.rel('hfic', 'eib', 'so_huu', 0.45, '03/11/2026', C, 'trung_binh', 'Gần 8,49 triệu cổ phiếu; đăng ký bán toàn bộ, giá khởi điểm 17.393 đồng, hạn chót 22/03/2027.')
h.rel('nlqa', 'eib', 'lanh_dao', ngay='24/07/2026', src=('antd0726', 'inv1126', 'vt1026'), chuc='Chủ tịch HĐQT', ghi='Cựu Tổng Giám đốc Techcombank (2016–2020); được bầu sau ĐHĐCĐ bất thường 24/07/2026.')
h.rel('ptht', 'eib', 'lanh_dao', ngay='01/08/2026', src=('bdt0826', 'inv1126', 'vt1026'), chuc='Tổng Giám đốc, thành viên HĐQT', ghi='Chủ tịch HĐQT từ 04/2026 đến 07/2026; vào lại HĐQT tại ĐHĐCĐ bất thường 14/10/2026.')
h.rel('eib', 'amc', 'so_huu', None, '12/2026', ('eib_amc',), 'trung_binh', 'Công ty quản lý nợ mang tên ngân hàng; nguồn chưa nêu tỷ lệ sở hữu.')
h.d['kiem_soat'] = dict(nhom=['gex'], ten_nhom='Không có cổ đông chi phối', chu_thich_co_dong='Danh sách cổ đông từ 1% công bố ngày 08/12/2026 (Báo Pháp luật thuật lại).', nguon_co_dong=['bpl_cd'],
    ghi_chu='Gelex là cổ đông lớn nhất với 10%; 6 cổ đông từ 1% cộng khoảng 24,4%. Từ 14/10/2026 bỏ trần 6% sở hữu nước ngoài, áp trần chung 30% theo Luật Các tổ chức tín dụng.', nguon=['bpl_cd', 'vt1026'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế hợp nhất', 864, 'tỷ đồng', '9T/2026', ('bpl1026', 'antd1126', 'inv1126'), ghi='−57,8%; ≈57% kế hoạch năm'),
               F('Tổng tài sản', 241495, 'tỷ đồng', '30/09/2026', ('antd1126', 'inv1126'), ghi='−11,6% so với đầu năm'),
               F('Cho vay khách hàng', 151866, 'tỷ đồng', '30/09/2026', ('antd1126', 'inv1126'), ghi='−17,6% so với đầu năm (184.216 tỷ)'),
               F('Tỷ lệ nợ xấu', 2.62, '%', '30/09/2026', ('inv1126',), ghi='30/06/2026: 3,08%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=338, nguon=['bpl0426'], ghi='22,3% kế hoạch năm'),
             dict(ky='Q2/2026', gia_tri=341, nguon=['bdt0826', 'nqs0926'], ghi='−48,2%'),
             dict(ky='Q3/2026', gia_tri=185.8, nguon=['antd1126', 'inv1126'], ghi='−66,8%')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 185.8, 'tỷ đồng', 'Q3/2026', ('antd1126', 'inv1126'), ghi='−66,8%'),
              F('Lợi nhuận sau thuế', 144, 'tỷ đồng', 'Q3/2026', ('antd1126',), ghi='Chưa bằng một phần ba cùng kỳ'),
              F('Thu nhập lãi thuần', 1090, 'tỷ đồng', 'Q3/2026', ('antd1126',), ghi='−25,6% (cùng kỳ 1.465 tỷ)'),
              F('Chi phí lãi', 3418, 'tỷ đồng', 'Q3/2026', ('antd1126',), ghi='+42,8%'),
              F('Lợi nhuận trước thuế hợp nhất', 864, 'tỷ đồng', '9T/2026', ('bpl1026', 'antd1126'), ghi='Cùng kỳ 2.049 tỷ'),
              F('Tổng thu nhập hoạt động thuần', 4692, 'tỷ đồng', '9T/2026', ('bpl1026', 'tbtc1026')),
              F('Thu nhập lãi thuần', 3866, 'tỷ đồng', '9T/2026', ('antd1126',), 'trung_binh', '"Khoảng 3.866 tỷ"; giảm gần 10%'),
              F('Chi phí hoạt động', 2831, 'tỷ đồng', '9T/2026', ('bpl1026', 'tbtc1026'), ghi='−1,9%'),
              F('Chi phí dự phòng rủi ro tín dụng', 997, 'tỷ đồng', '9T/2026', ('bpl1026', 'antd1126'), ghi='+93,4% (cùng kỳ 516 tỷ)'),
              F('Lợi nhuận trước thuế', 678, 'tỷ đồng', '6T/2026', ('bdt0826', 'nqs0926'), ghi='−54,5%; LNST 520 tỷ'),
              F('Lợi nhuận trước thuế', 1511.7, 'tỷ đồng', 'Năm 2025', ('bpl0126', 'bdt0426'), ghi='29,12% kế hoạch 5.188 tỷ'),
              F('Kế hoạch lợi nhuận trước thuế', 1515, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bdt0426', 'inv1126'), ghi='HĐQT từng đặt 4.066 tỷ (17/03/2026) trước khi hạ')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 158299, 'tỷ đồng', '30/09/2026', ('antd1126', 'inv1126'), ghi='−10,7% so với đầu năm (177.304 tỷ)'),
                 F('Tiền gửi và vay các TCTD khác', 26702, 'tỷ đồng', '30/09/2026', ('antd1126',), ghi='−34,7% so với đầu năm'),
                 F('Nợ xấu (nhóm 3–5)', 3973, 'tỷ đồng', '30/09/2026', ('inv1126',), 'trung_binh', '"Khoảng 3.973 tỷ"; −31,4% so với 30/06/2026'),
                 F('Tỷ lệ an toàn vốn (CAR)', 13, '%', '30/09/2026', ('bpl1026', 'tbtc1026'), 'trung_binh', 'Nguồn ghi "trên 13%"'),
                 F('Tỷ lệ cho vay/huy động (LDR)', 73, '%', '30/09/2026', ('bpl1026', 'tbtc1026')),
                 F('Nợ xấu (nhóm 3–5)', 5794, 'tỷ đồng', '30/06/2026', ('vt0926', 'nqs0926'), ghi='+9,9% so với đầu năm; tỷ lệ 3,08%'),
                 F('Nợ nhóm 2', 3061, 'tỷ đồng', '30/06/2026', ('vt0926',), ghi='+≈40% so với đầu năm'),
                 F('Tỷ lệ bao phủ nợ xấu', 31.7, '%', '30/06/2026', ('bdt0826', 'vt0926'), ghi='Cuối 2025: 43,8%'),
                 F('Nợ đã xử lý theo dõi ngoại bảng', 14471, 'tỷ đồng', '30/06/2026', ('vt0926',), ghi='+hơn 10%'),
                 F('Tổng tài sản', 273270, 'tỷ đồng', '31/12/2025', ('bpl0126',), ghi='+13,97%'),
                 F('Tổng huy động', 242669, 'tỷ đồng', '31/12/2025', ('bpl0126',), ghi='+15,52%'),
                 F('Dư nợ tín dụng', 196077, 'tỷ đồng', '31/12/2025', ('bpl0126',), ghi='+16,55%'),
                 F('Tỷ lệ nợ xấu', 2.86, '%', '31/12/2025', ('vt0926', 'bdt0826')),
                 F('Lợi nhuận chưa phân phối lũy kế', 3397, 'tỷ đồng', '31/12/2025', ('bdt0426', 'bpl0426'), ghi='Không chia cổ tức năm 2025'),
                 F('Vốn điều lệ', 18688.1, 'tỷ đồng', '25/11/2024', ('vnba1124',), ghi='18.688.106.070.000 đồng')]
tc['tinh_ra'] = [F('LNTT 9T so với kế hoạch năm', 57, '%', '9T/2026', ('bpl1026', 'bpl0426'), cach='= 864 / 1.515'),
                 F('LNTT 9T cộng từ ba quý', 864.8, 'tỷ đồng', '9T/2026', ('bpl0426', 'bdt0826', 'antd1126'), cach='= 338 + 341 + 185,8; khớp số 9T công bố 864 tỷ')]
h.d['hoat_dong'] = [F('Chi nhánh và phòng giao dịch', 215, 'điểm', '10/2026', ('bpl1026',)),
                    F('Ngân hàng đại lý', 600, 'ngân hàng', '10/2026', ('bpl1026',), 'trung_binh', '"Khoảng 600"')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Bộ đệm dự phòng mỏng', noi_dung='Tỷ lệ bao phủ nợ xấu giảm từ 43,8% cuối 2025 xuống 31,7% tại 30/06/2026, thấp xa mức trung bình ngành 78,8% do TCBS tính.', nguon=['vt0926', 'bdt0826']),
                 dict(muc='Nợ nhóm 2 tăng', noi_dung='Nợ cần chú ý tăng khoảng 40% lên 3.061 tỷ nửa đầu năm; TCBS cảnh báo một phần có thể chuyển thành nợ xấu trong 1–2 quý.', nguon=['vt0926']),
                 dict(muc='Biên lãi thu hẹp', noi_dung='Chi phí lãi quý III tăng 42,8% trong khi thu nhập lãi chỉ tăng khoảng 16,8%; thu nhập lãi thuần quý giảm 25,6%.', nguon=['antd1126']),
                 dict(muc='Quy mô co lại', noi_dung='9 tháng 2026 cho vay khách hàng giảm 17,6%, tiền gửi khách hàng giảm 10,7%, tổng tài sản giảm 11,6%.', nguon=['antd1126']),
                 dict(muc='Lợi nhuận dựa vào thu hồi nợ', noi_dung='Nửa đầu năm khoảng 322 tỷ lợi nhuận khác đến từ thu hồi nợ đã xử lý, nguồn thu khó duy trì đều.', nguon=['vt0926']),
                 dict(muc='Biến động nhân sự cấp cao', noi_dung='Trong năm 2026 thay Chủ tịch HĐQT hai lần, Tổng Giám đốc một lần và nhiều thành viên HĐQT, Ban Kiểm soát.', nguon=['antd0726', 'bdt0826', 'bdt0426'])]
for a in (('2024-11-25', 'NHNN chấp thuận tăng vốn điều lệ lên 18.688,1 tỷ đồng qua trả cổ tức bằng cổ phiếu', 'von', ('vnba1124',)),
          ('2026-01-30', 'KQKD 2025: LNTT 1.511,7 tỷ, chỉ đạt 29,12% kế hoạch', 'ket_qua', ('bpl0126',)),
          ('2026-04-28', 'ĐHĐCĐ thường niên: kế hoạch LNTT 1.515 tỷ, không chia cổ tức 2025; bầu ông Nguyễn Trọng Hiền (cựu Chủ tịch Gelex) vào HĐQT', 'quan_tri', ('bpl0426', 'bdt0426')),
          ('2026-07-24', 'ĐHĐCĐ bất thường lần 1: bầu 5 thành viên HĐQT; ông Nguyễn Lê Quốc Anh làm Chủ tịch', 'quan_tri', ('antd0726',)),
          ('2026-08-01', 'Bà Phạm Thị Huyền Trang nhận chức Tổng Giám đốc, thay Quyền TGĐ Trần Tấn Lộc', 'quan_tri', ('bdt0826',)),
          ('2026-10-14', 'ĐHĐCĐ bất thường lần 2: HĐQT lên 8 người, bỏ trần 6% sở hữu nước ngoài', 'quan_tri', ('vt1026',)),
          ('2026-10-31', 'KQKD 9 tháng: LNTT 864 tỷ, −57,8%', 'ket_qua', ('bpl1026', 'tbtc1026')),
          ('2026-11-03', 'HFIC công bố kế hoạch bán toàn bộ 0,45% vốn tại Eximbank', 'von', ('bpl_cd',)),
          ('2026-12-04', 'Viconship (VSC) ra khỏi danh sách cổ đông từ 1%', 'von', ('bpl_cd',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Lợi nhuận trước thuế 6T/2026', cac_so=[('khoảng 730 tỷ (ước, công bố tại ĐHĐCĐ bất thường 24/07)', 'An ninh Thủ đô', 'antd0726'), ('678 tỷ (BCTC)', 'Báo Đầu tư, Người Quan sát', 'bdt0826')],
                         ket_luan='Số ước trước BCTC; trang dùng 678 tỷ, khớp Q1 338 + Q2 341.'),
                    dict(chi_tieu='Tỷ lệ nợ xấu 30/06/2026', cac_so=[('≈2,88%', 'An ninh Thủ đô (số ước)', 'antd0726'), ('3,08%', 'Báo Đầu tư, VietTimes (BCTC soát xét)', 'vt0926')],
                         ket_luan='Dùng 3,08% theo BCTC.'),
                    dict(chi_tieu='Sở hữu của Vietcombank', cac_so=[('4,51%', 'Báo Pháp luật', 'bpl_cd'), ('≈4,22% nếu tính 78,9 triệu cổ phiếu / 1.868,8 triệu', 'tự tính từ Báo Pháp luật và VNBA', 'vnba1124')],
                         ket_luan='Số cổ phiếu và tỷ lệ trong bài không khớp; giữ 4,51% (tỷ lệ được nêu ở cả bài 07/2026), cần bản công bố gốc.'),
                    dict(chi_tieu='Dư nợ đầu năm 2026', cac_so=[('196.077 tỷ (dư nợ tín dụng)', 'Báo Pháp luật 01/2026', 'bpl0126'), ('184.216 tỷ (cho vay khách hàng)', 'An ninh Thủ đô', 'antd1126')],
                         ket_luan='Hai chỉ tiêu khác nhau (tín dụng gồm cả trái phiếu doanh nghiệp); không gộp.')]
h.d['chua_co'] = ['CASA và NIM 2026 do Eximbank công bố.', 'Tỷ lệ bao phủ nợ xấu tại 30/09/2026.', 'LNST 9T/2026 và vốn chủ sở hữu 30/09/2026.',
                  'Tỷ lệ sở hữu và vốn điều lệ của Eximbank AMC.', 'Danh sách đầy đủ 8 thành viên HĐQT sau 14/10/2026.']
h.save()

# TEN: CTCP Bán lẻ Kỹ thuật số FPT
# NGANH: Bán lẻ dược phẩm và thiết bị công nghệ
# ---------- FRT
h = Ho('FRT', 'CTCP Bán lẻ Kỹ thuật số FPT', 'frt.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — FPT Retail ghi nhận doanh thu 48.273 tỷ đồng sau 9 tháng, tăng 33% so với cùng kỳ', '29/10/2026', 'https://doanhnhan.baophapluat.vn/fpt-retail-ghi-nhan-doanh-thu-48-273-ty-dong-sau-9-thang-tang-33-so-voi-cung-ky.html')
h.src('dnse1026', 'DNSE — FPT Retail mang 11.200 tỷ đồng gửi ngân hàng', '30/10/2026', 'https://www.dnse.com.vn/senses/tin-tuc/fpt-retail-mang-11200-ty-dong-gui-ngan-hang-35289453', 'Công ty chứng khoán')
h.src('tl1026', 'TheLEADER — Long Châu đóng góp 69% doanh thu FPT Retail', '31/10/2026', 'https://theleader.vn/long-chau-dong-gop-69-doanh-thu-fpt-retail-d48350.html')
h.src('bbw1126', 'BBW — FRT quý III: lợi nhuận gấp đôi nhờ biên gộp', '05/11/2026', 'https://bbw.vn/frt-quy-iii-loi-nhuan-gap-doi-nho-bien-gop-61346.html')
h.src('ndt0726', 'Nhà Đầu tư — FPT Retail đạt doanh thu 30.742 tỷ đồng sau nửa năm, thực hiện 52% kế hoạch', '30/07/2026', 'https://nhadautu.vn/fpt-retail-lap-ky-luc-loi-nhuan-gui-8648-ty-dong-ngan-hang-huong-lai-82-945-nam-d106658.html')
h.src('ndt1025', 'Nhà Đầu tư — FPT Retail: Lãi gấp 2,3 lần cùng kỳ, tiền gửi tăng vọt (số Q3/2025)', '30/10/2025', 'https://nhadautu.vn/fpt-retail-lai-gap-23-lan-cung-ky-tien-gui-tang-vot-d100354.html')
h.src('sb0826', 'Stockbiz — FRT: chủ nhà thuốc Long Châu thông báo thay đổi quan trọng', '11/08/2026', 'https://stockbiz.vn/tin-tuc/frt-chu-nha-thuoc-long-chau-thong-bao-thay-doi-quan-trong-co-phieu-tang-kich-tran/41378929', 'Tổng hợp thị trường')
h.src('sb0726', 'Stockbiz — FRT: FPT Retail hoàn tất phát hành hơn 8,5 triệu cổ phiếu trả cổ tức', '11/07/2026', 'https://stockbiz.vn/tin-tuc/frt-fpt-retail-hoan-tat-phat-hanh-hon-85-trieu-co-phieu-tra-co-tuc/40861299', 'Tổng hợp thị trường')
h.src('bpl0726', 'Báo Pháp luật — FPT Retail (FRT) lãi quý I tăng vọt 76%, hoàn tất đợt chia 8,5 triệu cổ phiếu cổ tức', '12/07/2026', 'https://doanhnhan.baophapluat.vn/fpt-retail-frt-lai-quy-i-tang-vot-76-hoan-tat-dot-chia-8-5-trieu-co-phieu-co-tuc.html')
h.src('tbtc0426', 'Thời báo Tài chính Việt Nam — Lợi nhuận trước thuế quý I đạt 472 tỷ đồng, FPT Retail hoàn thành 30% kế hoạch năm 2026', '28/04/2026', 'https://thoibaotaichinhvietnam.vn/loi-nhuan-truoc-thue-quy-i-dat-472-ty-dong-fpt-retail-hoan-thanh-30-ke-hoach-nam-2026-196481.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ 2026 FPT Retail (FRT) chốt mục tiêu doanh thu 59.500 tỷ đồng', '17/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-2026-fpt-retail-frt-chot-muc-tieu-doanh-thu-59-500-ty-dong-dua-hon-30-loai-thuoc-hiem-the-gioi-ve-viet-nam.html')
h.src('vnd0426', 'VNDirect — FRT báo cáo ĐHĐCĐ 2026', '17/04/2026', 'https://www.vndirect.com.vn/cmsupload/beta/FRT_Bao-cao-DHCD_2026_20260417.pdf', 'Công ty chứng khoán')
h.src('bpl0726lc', 'Báo Pháp luật — Chuỗi nhà thuốc Long Châu chiếm 20% thị phần, gánh 96% lợi nhuận FPT Retail', '09/07/2026', 'https://doanhnhan.baophapluat.vn/chuoi-nha-thuoc-long-chau-chiem-20-thi-phan-ganh-96-loi-nhuan-fpt-retail.html')
h.src('ssv0826', 'Shinhan Securities — FRT Update Q2 2026', '11/08/2026', 'https://shinhansec.com.vn/uploads/report/FRT_Update_Q2_2026_VN.pdf', 'Công ty chứng khoán')
h.src('bpl1126', 'Báo Pháp luật — Long Châu được định giá gấp 18,3 lần FPT Shop (thuật lại báo cáo Vietcap 17/11/2026)', '19/11/2026', 'https://doanhnhan.baophapluat.vn/long-chau-duoc-dinh-gia-gap-18-3-lan-fpt-shop-phan-von-cua-nhom-nhan-vien-gan-5-000-ty-dong.html')
h.src('inv0426', 'The Investor — Gates Foundation, Dragon Capital emerge as major shareholders in FPT Retail', '03/04/2026', 'https://theinvestor.vn/gates-foundation-dragon-capital-emerge-as-major-shareholders-in-fpt-retail-d18761.html')
h.src('vt0726', 'VietTimes — Nhóm Dragon Capital không còn là cổ đông lớn tại FPT Retail', '19/07/2026', 'https://viettimes.vn/nhom-dragon-capital-khong-con-la-co-dong-lon-tai-fpt-retail-post203212.html')
h.src('cafef0726', 'CafeF — Nhóm quỹ ngoại Dragon Capital trở lại ghế cổ đông lớn tại FPT Retail', '29/07/2026', 'https://cafef.vn/nhom-quy-ngoai-dragon-capital-tro-lai-ghe-co-dong-lon-tai-fpt-retail-188260729112116317.chn')
h.src('vnb0926', 'VnBusiness — Dragon Capital lại rời ghế cổ đông lớn FPT Retail', '29/09/2026', 'https://vnbusiness.vn/dragon-capital-lai-roi-ghe-co-dong-lon-fpt-retail-chi-vai-thang-hai-lan-vuot-roi-ha-nguong-5.html')
h.src('bpl1026ft', 'Báo Pháp luật — Fortune vinh danh Chủ tịch FPT Retail trong top 100 phụ nữ quyền lực nhất châu Á 2026', '07/10/2026', 'https://doanhnhan.baophapluat.vn/fortune-vinh-danh-chu-tich-fpt-retail-trong-top-100-phu-nu-quyen-luc-nhat-chau-a-2026.html')

h.d['gioi_thieu'] = 'Nhà bán lẻ thuộc Tập đoàn FPT, vận hành chuỗi nhà thuốc và tiêm chủng FPT Long Châu cùng chuỗi điện thoại, máy tính FPT Shop. Long Châu đóng góp khoảng 69% doanh thu 9 tháng 2026 và phần lớn lợi nhuận. Vốn điều lệ khoảng 1.788 tỷ đồng từ 07/08/2026 sau đợt trả cổ tức bằng cổ phiếu tỷ lệ 5%.'
h.ent('frt', 'CTCP Bán lẻ Kỹ thuật số FPT', 'holding', ma='FRT', san='HOSE', nganh='Bán lẻ dược phẩm, thiết bị công nghệ', ngan='FPT Retail', trungtam=True,
      mo_ta='Vốn điều lệ tăng từ hơn 1.703 lên hơn 1.788 tỷ đồng (đăng ký thay đổi lần thứ 58, 07/08/2026).')
h.ent('fpt', 'CTCP FPT', 'holding', ma='FPT', san='HOSE', ngan='Tập đoàn FPT')
h.ent('dc', 'Nhóm quỹ Dragon Capital', 'holding', ngan='Dragon Capital', nuoc_ngoai=True, mo_ta='Gồm Hanoi Investments Holdings, Vietnam Enterprise Investments, Amersham Industries, Norges Bank (quỹ thành viên theo báo cáo), Samsung Vietnam Securities Master Investment Trust…')
h.ent('nbd', 'Nguyễn Bạch Điệp', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('htk', 'Hoàng Trung Kiên', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('lc', 'FPT Long Châu (chuỗi nhà thuốc, tiêm chủng)', 'cong_ty', ngan='FPT Long Châu', mo_ta='2.741 nhà thuốc và 244 trung tâm tiêm chủng cuối 09/2026.')
h.ent('creador', 'Quỹ đầu tư tư nhân Creador (Malaysia)', 'holding', ngan='Creador', nuoc_ngoai=True)
h.ent('nvlc', 'Nhóm nhân viên FPT Retail', 'holding', ngan='Nhân viên (ESOP)')
h.ent('fshop', 'FPT Shop (chuỗi ICT, gồm F.Studio)', 'cong_ty', ngan='FPT Shop', mo_ta='622 cửa hàng cuối 09/2026.')

h.rel('fpt', 'frt', 'so_huu', 46.54, '07/2026', ('bpl0726lc', 'ssv0826'), 'trung_binh', 'Báo Pháp luật ghi 46,54% không kèm ngày; Shinhan 11/08/2026 ghi 46,5%. Chưa thấy báo cáo cổ đông lớn sau đợt cổ tức cổ phiếu.')
h.rel('dc', 'frt', 'so_huu', 4.9518, '09/2026', ('vnb0926',), ghi='Mua ròng âm 195.000 cổ phiếu; từ 5,061% xuống 4,9518% (khoảng 8,85 triệu cổ phiếu), không còn là cổ đông lớn. Năm 2026 đã nhiều lần vượt rồi xuống dưới ngưỡng 5%.')
h.rel('nbd', 'frt', 'lanh_dao', ngay='10/2026', src=('bpl1026ft',), chuc='Chủ tịch HĐQT')
h.rel('htk', 'frt', 'lanh_dao', ngay='08/2026', src=('sb0826',), chuc='Tổng Giám đốc, người đại diện theo pháp luật')
h.rel('frt', 'lc', 'so_huu', 75.97, 'Q3/2026', ('bpl1126',), 'trung_binh', 'Ước tính của Vietcap (17/11/2026); Shinhan dùng 72% trong định giá. Xem đối chiếu.')
h.rel('creador', 'lc', 'so_huu', 13, 'Q3/2026', ('bpl1126',), 'trung_binh', '"Khoảng 13%" theo Vietcap.')
h.rel('nvlc', 'lc', 'so_huu', 11.03, 'Q3/2026', ('bpl1126',), 'trung_binh', 'Ước tính của Vietcap.')
h.rel('frt', 'fshop', 'so_huu', 100, '08/2026', ('ssv0826',), 'trung_binh', 'Chuỗi ICT do FRT vận hành; Shinhan định giá với tỷ lệ 100%.')
h.d['kiem_soat'] = dict(nhom=['fpt'], ten_nhom='Tập đoàn FPT', chu_thich_co_dong='Tỷ lệ ở các mốc khác nhau trong 2026.', nguon_co_dong=['bpl0726lc', 'ssv0826', 'vnb0926'],
    ghi_chu='Tập đoàn FPT là cổ đông chi phối với khoảng 46,5%. Shinhan ghi tỷ lệ tự do chuyển nhượng 49,1%; khối ngoại khoảng 32,44% (Báo Pháp luật, 07/2026). Quỹ Gates Foundation Trust mua 66.087 cổ phiếu cuối 03/2026, tỷ lệ nhỏ.', nguon=['ssv0826', 'bpl0726lc', 'inv0426'])

tc = h.d['tai_chinh']
B = ('bpl1026', 'tl1026')
tc['chinh'] = [F('Doanh thu thuần', 48273, 'tỷ đồng', '9T/2026', B + ('dnse1026',), ghi='+33%; 81% kế hoạch (tự tính)'),
               F('Lợi nhuận trước thuế', 1724, 'tỷ đồng', '9T/2026', B, ghi='+114%; vượt kế hoạch năm 1.550 tỷ'),
               F('Lợi nhuận sau thuế', 1384, 'tỷ đồng', '9T/2026', ('dnse1026',), ghi='Gấp 2,2 lần cùng kỳ'),
               F('Tổng tài sản', 30533, 'tỷ đồng', '30/09/2026', ('dnse1026',), ghi='+29% so với đầu năm')]
tc['quy'] = [dict(ky='Q3/2025', gia_tri=13110, nguon=['ndt1025'], ghi='+26,3%'),
             dict(ky='Q1/2026', gia_tri=15117, nguon=['tbtc0426', 'bpl0726'], ghi='+30%'),
             dict(ky='Q2/2026', gia_tri=15626, nguon=['ndt0726', 'sb0826'], ghi='+37%'),
             dict(ky='Q3/2026', gia_tri=17530, nguon=['dnse1026', 'bbw1126'], ghi='+33,7%')]
tc['kqkd'] = [F('Doanh thu thuần', 17530, 'tỷ đồng', 'Q3/2026', ('dnse1026', 'bbw1126'), ghi='+33,7%'),
              F('Biên lợi nhuận gộp', 19.96, '%', 'Q3/2026', ('bbw1126',), ghi='Cùng kỳ 19,37%'),
              F('Lợi nhuận từ hoạt động bán hàng', 706, 'tỷ đồng', 'Q3/2026', ('bbw1126',), 'trung_binh', '"Khoảng 706 tỷ", trước lãi vay và lãi tiền gửi; cùng kỳ 339 tỷ'),
              F('Doanh thu tài chính', 229.9, 'tỷ đồng', 'Q3/2026', ('bbw1126',)),
              F('Chi phí tài chính', 257.1, 'tỷ đồng', 'Q3/2026', ('bbw1126',)),
              F('Lợi nhuận trước thuế', 686, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'ndt0726'), 'trung_binh', cach='= 9T (1.724) − 6T (1.038)'),
              F('Lợi nhuận sau thuế', 559.1, 'tỷ đồng', 'Q3/2026', ('bbw1126', 'dnse1026'), ghi='+110%'),
              F('LNST cổ đông công ty mẹ', 440.3, 'tỷ đồng', 'Q3/2026', ('bbw1126',), ghi='+101%; phần cổ đông không kiểm soát 21,2%'),
              F('Lợi nhuận trước thuế', 566, 'tỷ đồng', 'Q2/2026', ('ndt0726',), ghi='Gấp 2,7 lần; Shinhan ghi 598 tỷ, xem đối chiếu'),
              F('Lợi nhuận sau thuế', 451, 'tỷ đồng', 'Q2/2026', ('ndt0726', 'sb0826'), ghi='Gấp 2,9 lần'),
              F('Lợi nhuận trước thuế', 472, 'tỷ đồng', 'Q1/2026', ('tbtc0426',), ghi='30% kế hoạch năm'),
              F('Lợi nhuận sau thuế', 374.6, 'tỷ đồng', 'Q1/2026', ('bpl0726',), 'trung_binh', '"Gần 374,6 tỷ"; +76%'),
              F('Doanh thu tài chính', 542, 'tỷ đồng', '9T/2026', ('dnse1026',), ghi='Gấp 3 lần; chủ yếu lãi tiền gửi'),
              F('Chi phí tài chính', 617, 'tỷ đồng', '9T/2026', ('dnse1026',), ghi='Toàn bộ là lãi vay; gấp 2,2 lần'),
              F('Lợi nhuận trước thuế', 1724, 'tỷ đồng', '9T/2026', B, ghi='+114%'),
              F('Lợi nhuận sau thuế', 1384, 'tỷ đồng', '9T/2026', ('dnse1026',)),
              F('Dòng tiền thuần từ hoạt động kinh doanh', -1356, 'tỷ đồng', '9T/2026', ('bbw1126',), ghi='Cùng kỳ dương 2.545 tỷ'),
              F('Doanh thu thuần', 51083, 'tỷ đồng', 'Năm 2025', ('vnd0426',), ghi='+27%'),
              F('Lợi nhuận trước thuế', 1219, 'tỷ đồng', 'Năm 2025', ('vnd0426',), ghi='Gấp 2,3 lần'),
              F('Lợi nhuận sau thuế', 984, 'tỷ đồng', 'Năm 2025', ('vnd0426', 'ssv0826')),
              F('Doanh thu kế hoạch', 59500, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'vnd0426'), ghi='+16%; Long Châu 41.000 tỷ, FPT Shop 18.500 tỷ'),
              F('Lợi nhuận trước thuế kế hoạch', 1550, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'vnd0426'), ghi='+27%')]
tc['can_doi'] = [F('Tổng tài sản', 30533, 'tỷ đồng', '30/09/2026', ('dnse1026',), ghi='+29%'),
                 F('Hàng tồn kho', 15577, 'tỷ đồng', '30/09/2026', ('dnse1026',), ghi='+33%; giá gốc khoảng 15.700 tỷ theo BBW'),
                 F('Tiền gửi có kỳ hạn trên 3 đến 12 tháng', 11273, 'tỷ đồng', '30/09/2026', ('dnse1026',), ghi='Đầu năm 6.015 tỷ; lãi suất 8,85–9,6%/năm'),
                 F('Vay ngắn hạn', 14229, 'tỷ đồng', '30/09/2026', ('dnse1026', 'bbw1126'), ghi='Đầu năm 10.052 tỷ; tín chấp'),
                 F('Nợ vay ròng', 2445, 'tỷ đồng', '30/09/2026', ('bbw1126',), ghi='Đầu năm 1.166 tỷ'),
                 F('Tổng tài sản', 23714, 'tỷ đồng', '31/12/2025', ('vnd0426',), ghi='+50%'),
                 F('Vốn chủ sở hữu', 5139, 'tỷ đồng', '31/12/2025', ('vnd0426',), ghi='+142%'),
                 F('Nợ phải trả', 20513, 'tỷ đồng', '31/03/2026', ('bpl0726',), 'trung_binh', '"Hơn 20.513 tỷ"; +10,4%')]
tc['tinh_ra'] = [dict(chi_tieu='Tiền và tiền gửi suy ra', cong_thuc='Vay ngắn hạn 14.229 − nợ ròng 2.445', ket_qua=11784, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNTT', cong_thuc='1.724 / 1.550', ket_qua=111.2, don_vi='%', ky='9T/2026', tin_cay='cao'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch doanh thu', cong_thuc='48.273 / 59.500', ket_qua=81.1, don_vi='%', ky='9T/2026', tin_cay='cao')]
h.d['hoat_dong'] = [F('Doanh thu Long Châu', 33408, 'tỷ đồng', '9T/2026', B + ('dnse1026',), ghi='+35%; 69% doanh thu hợp nhất'),
                    F('Doanh thu FPT Shop', 15014, 'tỷ đồng', '9T/2026', B + ('dnse1026',), ghi='+30%'),
                    F('Lợi nhuận sau thuế FPT Shop', 85.8, 'tỷ đồng', '9T/2026', ('dnse1026',), ghi='Gấp 34 lần; riêng Q3 68,2 tỷ'),
                    F('Doanh thu trực tuyến', 8283, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+29%'),
                    F('Số nhà thuốc Long Châu', 2741, 'nhà thuốc', '30/09/2026', B + ('bbw1126',), ghi='+324 so với đầu năm'),
                    F('Số trung tâm tiêm chủng Long Châu', 244, 'trung tâm', '30/09/2026', B + ('bbw1126',), ghi='+21 so với đầu năm'),
                    F('Doanh thu bình quân mỗi nhà thuốc', 1.3, 'tỷ đồng/tháng', '9T/2026', B, 'trung_binh', '"Khoảng"; cùng kỳ 1,2 tỷ'),
                    F('Số cửa hàng FPT Shop', 622, 'cửa hàng', '30/09/2026', B + ('dnse1026',)),
                    F('Doanh thu bình quân mỗi cửa hàng FPT Shop', 3, 'tỷ đồng/tháng', 'Q3/2026', B, 'trung_binh', '"Khoảng"; +28%'),
                    F('EBITDA biên mảng dược', 6.90, '%', '9T/2026', ('bbw1126',), ghi='Cùng kỳ 4,81%'),
                    F('EBITDA biên mảng ICT', 2.67, '%', '9T/2026', ('bbw1126',), ghi='Cùng kỳ 1,57%'),
                    F('Số lao động', 26002, 'người', '30/09/2026', ('bbw1126',), ghi='+8,7%')]
h.d['no_vay'] = dict(tieu_de='Nợ vay', chu_thich='Toàn bộ là vay ngắn hạn tín chấp để tài trợ hàng tồn kho; song song FRT giữ lượng lớn tiền gửi có kỳ hạn nên nợ ròng thấp hơn nhiều so với dư nợ gộp.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC Q3/2026 do báo chí thuật lại.', nguon=['dnse1026', 'bbw1126', 'ndt0726'],
        dong=[['Vay ngắn hạn, 30/09/2026', '14.229 tỷ (tín chấp)', ['dnse1026', 'bbw1126'], 'cao', True],
              ['Vay ngắn hạn, 30/06/2026', '13.075 tỷ; không có vay dài hạn', ['ndt0726'], 'cao', False],
              ['Vay ngắn hạn, 31/12/2025', '10.052 tỷ; vay dài hạn 0', ['ndt0726', 'ssv0826'], 'cao', False],
              ['Lãi suất vay VND, 30/09/2026', '6,17–7,8%/năm (đầu năm 4,2–6,8%)', ['dnse1026'], 'cao', False],
              ['Nợ vay ròng, 30/09/2026', '2.445 tỷ (đầu năm 1.166 tỷ)', ['bbw1126'], 'cao', False],
              ['Nợ vay / vốn chủ sở hữu, 30/06/2026', '2,2 lần', ['ndt0726'], 'cao', False]],
        ghi='Chi phí lãi vay 9T/2026 là 617 tỷ, gấp 2,2 lần cùng kỳ (DNSE).'),
    chu_thich_tp='Chưa thấy trái phiếu đang lưu hành trong nguồn đã đọc.', nguon_tp=['dnse1026'], trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Đòn bẩy cao', noi_dung='Vay ngắn hạn tăng hơn 4.100 tỷ trong 9 tháng; Shinhan nêu tỷ lệ đòn bẩy cao là rủi ro chính.', nguon=['ssv0826', 'dnse1026']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Dòng tiền thuần từ hoạt động kinh doanh 9 tháng âm 1.356 tỷ do tồn kho tăng gần 3.700 tỷ.', nguon=['bbw1126']),
                 dict(muc='Giảm giá hàng tồn kho', noi_dung='Tồn kho chiếm phần lớn tài sản; Shinhan nêu rủi ro giảm giá hàng tồn kho.', nguon=['ssv0826', 'bpl0726']),
                 dict(muc='Chi phí đầu vào ICT', noi_dung='Thiếu hụt RAM, chip và xung đột địa chính trị làm tăng giá thiết bị và chi phí logistics; cầu ICT có thể yếu.', nguon=['vnd0426', 'ssv0826']),
                 dict(muc='Cạnh tranh', noi_dung='Cạnh tranh trong bán lẻ dược phẩm và thiết bị.', nguon=['ssv0826'])]
for a in (('2026-03-30', 'Nhóm Dragon Capital vượt ngưỡng 5%, trở thành cổ đông lớn', 'von', ('inv0426', 'vt0726')),
          ('2026-04-17', 'ĐHĐCĐ 2026: kế hoạch doanh thu 59.500 tỷ, LNTT 1.550 tỷ; Long Châu mở thêm 450 điểm bán', 'quan_tri', ('bpl0426', 'vnd0426')),
          ('2026-06-30', 'Hoàn tất phát hành hơn 8,5 triệu cổ phiếu trả cổ tức 2025 (tỷ lệ 20:1)', 'von', ('sb0726', 'bpl0726')),
          ('2026-07-15', 'Dragon Capital xuống 4,94%, không còn là cổ đông lớn', 'von', ('vt0726',)),
          ('2026-07-23', 'Dragon Capital trở lại 5,0849%', 'von', ('cafef0726',)),
          ('2026-08-07', 'Vốn điều lệ lên hơn 1.788 tỷ đồng', 'von', ('sb0826',)),
          ('2026-09', 'Dragon Capital xuống 4,9518%, lại rời nhóm cổ đông lớn', 'von', ('vnb0926',)),
          ('2026-10-06', 'Chủ tịch Nguyễn Bạch Điệp vào danh sách 100 phụ nữ quyền lực nhất châu Á của Fortune', 'khac', ('bpl1026ft',)),
          ('2026-10-29', 'KQKD 9 tháng: doanh thu 48.273 tỷ, LNTT 1.724 tỷ, vượt kế hoạch năm', 'ket_qua', B)):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='LNTT Q2/2026', cac_so=[('566 tỷ', 'Nhà Đầu tư', 'ndt0726'), ('598 tỷ', 'Shinhan Securities', 'ssv0826')], ket_luan='Dùng 566 tỷ: khớp 6T 1.038 tỷ trừ Q1 472 tỷ (Thời báo Tài chính).'),
                    dict(chi_tieu='Tỷ lệ FRT tại Long Châu', cac_so=[('75,97% (Q3/2026)', 'Vietcap qua Báo Pháp luật', 'bpl1126'), ('72%', 'Shinhan, bảng định giá', 'ssv0826')], ket_luan='Dùng 75,97% (mới hơn, có cơ cấu chi tiết); số 72% của Shinhan có thể đã tính trước pha loãng ESOP. Cần thuyết minh BCTC để xác nhận.'),
                    dict(chi_tieu='Hàng tồn kho 30/09/2026', cac_so=[('15.577 tỷ', 'DNSE', 'dnse1026'), ('khoảng 15.700 tỷ (giá gốc)', 'BBW', 'bbw1126')], ket_luan='Chênh lệch có thể là dự phòng giảm giá; dùng 15.577 tỷ (giá trị thuần).')]
h.d['chua_co'] = ['Danh sách cổ đông lớn sau đợt cổ tức cổ phiếu (tỷ lệ chính xác của CTCP FPT tại ngày chốt gần nhất).', 'Tổng nợ phải trả, vốn chủ sở hữu và tiền mặt tại 30/09/2026.', 'LNST cổ đông công ty mẹ 9T/2026.', 'Tỷ lệ sở hữu tại Long Châu theo thuyết minh BCTC; tên pháp lý các công ty con.', 'Thành viên HĐQT và Ban điều hành đầy đủ.']
h.save()

# TEN: Ngân hàng TMCP Nam Á
# NGANH: Ngân hàng
# ---------- NAB
h = Ho('NAB', 'Ngân hàng TMCP Nam Á', 'nab.json', phien_ban='2026-12-22'); F = Ho.F
h.src('zn1226', 'Znews — Nam A Bank hé lộ khối cổ phiếu lớn của Á hậu Dương Trương Thiên Lý', '18/12/2026', 'https://znews.vn/znews-post1704224.html')
h.src('zn1026', 'Znews — Ngân hàng đầu tiên báo lãi lớn sau 9 tháng', '03/10/2026', 'https://znews.vn/ngan-hang-dau-tien-bao-lai-lon-sau-9-thang-post1687095.html')
h.src('bpl1026', 'Báo Pháp luật — Nam A Bank bứt phá 9 tháng 2026: LNTT hơn 4.700 tỷ, tăng 25%, tổng tài sản tiệm cận 465.000 tỷ', '02/10/2026', 'https://doanhnhan.baophapluat.vn/nam-a-bank-nab-but-pha-9-thang-nam-2026-loi-nhuan-truoc-thue-dat-hon-4-700-ty-dong-tang-25-tong-tai-san-tiem-can-465-000-ty-dong.html')
h.src('vt1026', 'VietTimes — Nam A Bank đạt 80% kế hoạch lợi nhuận, ROE tiệm cận 20% sau 9 tháng 2026', '02/10/2026', 'https://viettimes.vn/nam-a-bank-dat-80-loi-nhuan-roe-tiem-can-20-trong-9-thang-dau-nam-2026-post206557.html')
h.src('bpl_rl', 'Báo Pháp luật — Nam A Bank huy động 1.320 tỷ đồng từ phát hành riêng lẻ, lợi nhuận 9 tháng tăng 25%', '24/10/2026', 'https://doanhnhan.baophapluat.vn/nam-a-bank-nab-huy-dong-1-320-ty-dong-tu-phat-hanh-rieng-le-loi-nhuan-9-thang-tang-truong-25.html')
h.src('bpl_tp', 'Báo Pháp luật — Nam A Bank huy động liên tiếp các lô trái phiếu, lợi nhuận 9 tháng vượt 4.700 tỷ', '14/10/2026', 'https://doanhnhan.baophapluat.vn/nam-a-bank-nab-huy-dong-lien-tiep-cac-lo-trai-phieu-loi-nhuan-9-thang-vuot-4-700-ty-dong.html')
h.src('ttt_ny', 'Thị trường Tài chính Tiền tệ — Nam A Bank được chấp thuận niêm yết bổ sung 100 triệu cổ phiếu', '19/11/2026', 'https://thitruongtaichinhtiente.vn/nam-a-bank-duoc-chap-thuan-niem-yet-bo-sung-100-trieu-co-phieu-87179.html')
h.src('nab_vk09', 'Nam A Bank — Văn kiện ĐHĐCĐ thường niên 2026: tờ trình và phương án tăng vốn điều lệ (phụ lục cổ đông lớn)', '27/02/2026', 'https://www.namabank.com.vn/Data/Sites/1/userfiles/34/2026/vankien09__27022026.pdf', 'Doanh nghiệp tự công bố')
h.src('bpl_dh', 'Báo Pháp luật — Nam A Bank tổ chức thành công ĐHĐCĐ 2026', '20/03/2026', 'https://doanhnhan.baophapluat.vn/nam-a-bank-nab-to-chuc-thanh-cong-dhdcd-2026-san-sang-cho-ky-nguyen-tang-truong-moi.html')
h.src('ttt_tgd', 'Thị trường Tài chính Tiền tệ — Nam A Bank bổ nhiệm ông Trần Khải Hoàn làm Tổng Giám đốc', '10/04/2026', 'https://thitruongtaichinhtiente.vn/nam-a-bank-bo-nhiem-ong-tran-khai-hoan-lam-tong-giam-doc-82039.html')
h.src('vnba1226', 'Hiệp hội Ngân hàng — Ông Võ Hoàng Hải giữ chức Phó Tổng Giám đốc thường trực Nam A Bank', '07/12/2026', 'https://vnba.org.vn/vi/ong-vo-hoang-hai-giu-chuc-pho-tong-giam-doc-thuong-truc-nam-a-bank-24569.htm')
h.src('ma0924', 'Mekong ASEAN — Những cổ đông cá nhân đang nắm giữ trên 1% vốn tại Nam A Bank (danh sách 22/08/2024)', '02/09/2024', 'https://mekongasean.vn/nhung-co-dong-ca-nhan-dang-nam-giu-tren-1-von-tai-nam-a-bank-32973.html')

h.d['gioi_thieu'] = 'Ngân hàng tư nhân cỡ vừa, cổ đông phân tán: cuối tháng 6/2026 có 25 cổ đông nắm từ 1% trở lên, cộng lại 71,72% vốn. Cổ đông tổ chức lớn nhất là Công ty TNHH Rồng Thái Bình Dương (khoảng 9%). Tổng tài sản 462.765 tỷ đồng tại 30/09/2026; lợi nhuận trước thuế 9 tháng tăng 25% nhờ chi phí dự phòng giảm mạnh.'
h.ent('nab', 'Ngân hàng TMCP Nam Á', 'ngan_hang', ma='NAB', san='HOSE', ngan='Nam A Bank', trungtam=True, mo_ta='Vốn điều lệ 21.588 tỷ đồng tại 30/09/2026; lên hơn 22.588 tỷ sau đợt chào bán riêng lẻ 100 triệu cổ phiếu (10/2026).')
h.ent('rtbd', 'Công ty TNHH Rồng Thái Bình Dương (Pacific Dragon)', 'holding', ngan='Rồng Thái Bình Dương')
h.ent('dttl', 'Dương Trương Thiên Lý', 'ca_nhan', vai='Cổ đông lớn')
h.ent('rongngoc', 'CTCP Rồng Ngọc', 'holding', ngan='Rồng Ngọc')
h.ent('aqc', 'Công ty TNHH Thiết kế và Thi công Nội thất AQC', 'cong_ty', ngan='AQC')
h.ent('hvsg', 'CTCP Hoàn Vũ Sài Gòn', 'holding', ngan='Hoàn Vũ Sài Gòn')
h.ent('kim', 'Công ty TNHH Quản lý Quỹ KIM Việt Nam', 'holding', ngan='KIM Việt Nam', nuoc_ngoai=True, mo_ta='Nhà đầu tư lớn nhất đợt chào bán riêng lẻ 10/2026.')
h.ent('tnpv', 'Trần Ngô Phúc Vũ', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tkh', 'Trần Khải Hoàn', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('amc', 'Công ty TNHH MTV Quản lý nợ và Khai thác tài sản Nam A Bank (AMC)', 'cong_ty', ngan='Nam A Bank AMC')
h.rel('rtbd', 'nab', 'so_huu', 9.092, '02/2026', ('nab_vk09',), ghi='Theo phụ lục cổ đông lớn trong phương án tăng vốn 2026; dự kiến còn 8,671% sau ESOP và 8,287% sau chào bán riêng lẻ. Danh sách 22/08/2024 ghi hơn 9,4%.')
h.rel('dttl', 'nab', 'so_huu', 2.936, '12/2026', ('zn1226',), 'trung_binh', 'Hơn 63,38 triệu cổ phiếu sở hữu trực tiếp; cùng người có liên quan (3,193%) là 6,129%. Báo không nêu ngày chốt danh sách.')
h.rel('rongngoc', 'nab', 'so_huu', 3.452, '15/09/2026', ('zn1226',), 'trung_binh', 'Theo công bố ngày 15/9 do Znews thuật lại.')
h.rel('aqc', 'nab', 'so_huu', 3.197, '15/09/2026', ('zn1226',), 'trung_binh', 'Theo công bố ngày 15/9 do Znews thuật lại.')
h.rel('hvsg', 'nab', 'so_huu', 2.819, '15/09/2026', ('zn1226',), 'trung_binh', 'Theo công bố ngày 15/9 do Znews thuật lại; danh sách 22/08/2024 ghi 3,067%.')
h.rel('kim', 'nab', 'so_huu', None, '10/2026', ('bpl_rl',), 'trung_binh', 'Mua 44,89 triệu cổ phiếu trong đợt chào bán riêng lẻ (khoảng 2% vốn sau tăng vốn, chưa có tỷ lệ công bố).')
h.rel('tnpv', 'nab', 'lanh_dao', ngay='20/03/2026', src=('nab_vk09', 'bpl_dh'), chuc='Chủ tịch HĐQT', ghi='HĐQT nhiệm kỳ IX (2026–2031) gồm 7 thành viên, 2 độc lập.')
h.rel('tkh', 'nab', 'lanh_dao', ngay='10/04/2026', src=('ttt_tgd', 'vnba1226'), chuc='Thành viên HĐQT kiêm Tổng Giám đốc', ghi='Quyền Tổng Giám đốc từ 03/2024; chính thức Tổng Giám đốc từ 10/04/2026 sau khi NHNN chấp thuận.')
h.rel('nab', 'amc', 'so_huu', None, '02/2026', ('nab_vk09',), 'trung_binh', 'Công ty con một thành viên; văn kiện không ghi tỷ lệ.')
h.d['kiem_soat'] = dict(nhom=[], ten_nhom='Không có cổ đông chi phối', chu_thich_co_dong='Tỷ lệ lấy từ nhiều thời điểm khác nhau (02/2026, 15/09/2026, 12/2026); chưa có danh sách cổ đông từ 1% đầy đủ mới nhất.', nguon_co_dong=['nab_vk09', 'zn1226'],
    ghi_chu='Cuối tháng 6/2026 có 25 cổ đông nắm từ 1% vốn trở lên, tổng 71,72% vốn (Thanh tra NHNN, Znews thuật lại). Sở hữu nước ngoài 1,527% đầu 2026, lên 4,068% sau đợt chào bán riêng lẻ.', nguon=['zn1226', 'nab_vk09', 'bpl_rl'])

tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 4757, 'tỷ đồng', '9T/2026', ('zn1226',), ghi='+25%; ≈77% kế hoạch năm'),
               F('Tổng tài sản', 462765, 'tỷ đồng', '30/09/2026', ('zn1226',), ghi='+11% so với đầu năm'),
               F('Cho vay khách hàng', 219114, 'tỷ đồng', '30/09/2026', ('zn1226',), ghi='Dư nợ tín dụng +10,8% từ đầu năm (bpl1026)'),
               F('Tỷ lệ nợ xấu', 1.5, '%', '30/09/2026', ('bpl1026', 'vt1026'), 'trung_binh', '"Quanh 1,5%", trước CIC; −1,1 điểm % so với cùng kỳ')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['chu_thich_quy'] = 'Q1, Q2 theo bảng của Znews 03/10/2026; Q3 theo BCTC do Znews thuật lại 18/12/2026.'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=1640, nguon=['zn1026']),
             dict(ky='Q2/2026', gia_tri=1516, nguon=['zn1026']),
             dict(ky='Q3/2026', gia_tri=1598, nguon=['zn1226'], ghi='+24%; xem đối chiếu')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 1598, 'tỷ đồng', 'Q3/2026', ('zn1226',), ghi='+24%'),
              F('Lợi nhuận trước thuế', 4757, 'tỷ đồng', '9T/2026', ('zn1226', 'bpl1026'), ghi='+25%'),
              F('Thu nhập lãi thuần', 6077, 'tỷ đồng', '9T/2026', ('zn1226',), ghi='−3%'),
              F('Lãi thuần từ dịch vụ', 1627, 'tỷ đồng', '9T/2026', ('zn1226',), ghi='Gấp 3,6 lần cùng kỳ'),
              F('Tỷ trọng thu nhập ngoài lãi', 26, '%', '9T/2026', ('bpl1026', 'vt1026'), ghi='Trên tổng thu nhập hoạt động; chi phí dự phòng rủi ro tín dụng giảm gần 79% (zn1226)'),
              F('ROE', 20, '%', '9T/2026', ('vt1026', 'bpl1026'), 'trung_binh', '"Gần 20%"'),
              F('Lợi nhuận trước thuế hợp nhất', 5254, 'tỷ đồng', 'Năm 2025', ('nab_vk09', 'bpl_dh')),
              F('Kế hoạch lợi nhuận trước thuế hợp nhất', 6200, 'tỷ đồng', 'Năm 2026', ('nab_vk09', 'bpl_dh'), ghi='+18%; ROAE kế hoạch 18,43%')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 207704, 'tỷ đồng', '30/09/2026', ('zn1226',)),
                 F('Tổng huy động (tiền gửi và giấy tờ có giá)', 254000, 'tỷ đồng', '30/09/2026', ('bpl1026', 'vt1026'), 'trung_binh', '"Gần 254.000 tỷ"; +gần 20% từ cuối 2025'),
                 F('Chứng khoán đầu tư', 48700, 'tỷ đồng', '30/09/2026', ('bpl1026', 'zn1026'), 'trung_binh', '"Gần 48.700 tỷ"; +21,5%; trái phiếu Chính phủ gần 32.600 tỷ'),
                 F('Tỷ lệ nợ nhóm 2', 0.6, '%', '30/09/2026', ('bpl1026', 'vt1026')),
                 F('Tỷ lệ an toàn vốn (CAR)', 11.3, '%', '30/09/2026', ('bpl1026', 'vt1026', 'ttt_ny'), ghi='+0,2 điểm % so với cuối 2025'),
                 F('Tỷ lệ nợ xấu', 2.15, '%', '31/12/2025', ('nab_vk09',), ghi='Kế hoạch 2026: không quá 2,5%'),
                 F('Tổng tài sản', 418333, 'tỷ đồng', '31/12/2025', ('nab_vk09', 'bpl_dh'), ghi='Kế hoạch 2026: 480.000 tỷ'),
                 F('Vốn điều lệ', 21588, 'tỷ đồng', '30/09/2026', ('zn1226', 'ttt_ny'), ghi='+26% so với cuối 2025 (17.157 tỷ); 2.158.822.282 cổ phiếu niêm yết sau ESOP'),
                 F('Vốn điều lệ sau chào bán riêng lẻ', 22588, 'tỷ đồng', '10/2026', ('bpl_rl',), 'trung_binh', '"Hơn 22.588 tỷ"; 100 triệu cổ phiếu giá 13.200 đồng')]
tc['tinh_ra'] = [F('LNTT 9T so với kế hoạch năm', 76.7, '%', '9T/2026', ('zn1226', 'nab_vk09'), cach='= 4.757 / 6.200'),
                 F('Cho vay khách hàng / tiền gửi khách hàng', 105.5, '%', '30/09/2026', ('zn1226',), cach='= 219.114 / 207.704 (không phải LDR theo quy định NHNN)')]
h.d['hoat_dong'] = [F('Trái phiếu phát hành năm 2026', 7, 'lô', '10/2026', ('bpl_tp',), ghi='4 lô có chi tiết cộng 1.494 tỷ, kỳ hạn 7 năm; trái phiếu vốn cấp 2 gần 4.150 tỷ (bpl1026)'),
                    F('Vốn quốc tế huy động', 350, 'triệu USD', '6T/2026', ('bpl1026', 'vt1026'), 'trung_binh', '"Gần 350 triệu USD"'),
                    F('Thành viên Ban điều hành', 10, 'người', '12/2026', ('vnba1226',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Thu nhập lãi thuần giảm', noi_dung='Thu nhập lãi thuần 9 tháng giảm 3%; tăng trưởng lợi nhuận đến chủ yếu từ dịch vụ và chi phí dự phòng giảm gần 79%.', nguon=['zn1226']),
                 dict(muc='Cho vay vượt tiền gửi', noi_dung='Cho vay khách hàng (219.114 tỷ) lớn hơn tiền gửi khách hàng (207.704 tỷ); ngân hàng dựa thêm vào giấy tờ có giá và vốn quốc tế.', nguon=['zn1226', 'bpl1026']),
                 dict(muc='Bộ đệm vốn', noi_dung='CAR 11,3%, cao hơn mức tối thiểu 8%; ngân hàng tăng vốn liên tục và phát hành trái phiếu vốn cấp 2.', nguon=['bpl1026', 'ttt_ny'])]
for a in (('2026-03-20', 'ĐHĐCĐ thường niên 2026 tại Đà Lạt: kế hoạch LNTT 6.200 tỷ, tăng vốn lên 22.588 tỷ, bầu HĐQT nhiệm kỳ 2026–2031', 'quan_tri', ('bpl_dh', 'nab_vk09')),
          ('2026-04-10', 'Ông Trần Khải Hoàn chính thức làm Tổng Giám đốc', 'quan_tri', ('ttt_tgd',)),
          ('2026-09-04', 'Phát hành lô trái phiếu NABL12606 100 tỷ, kỳ hạn 7 năm, lãi thả nổi 9,6%', 'von', ('bpl_tp',)),
          ('2026-10-01', 'Hoàn tất lô trái phiếu NABL12607 495 tỷ, kỳ hạn 7 năm, lãi 9,7%', 'von', ('bpl_tp',)),
          ('2026-10-02', 'Công bố KQKD 9 tháng: LNTT hơn 4.700 tỷ, +25%', 'ket_qua', ('bpl1026', 'vt1026')),
          ('2026-10', 'Chào bán riêng lẻ 100 triệu cổ phiếu giá 13.200 đồng cho 7 nhà đầu tư tổ chức, thu 1.320 tỷ', 'von', ('bpl_rl',)),
          ('2026-11-19', 'HOSE chấp thuận niêm yết bổ sung 100 triệu cổ phiếu ESOP', 'von', ('ttt_ny',)),
          ('2026-12-08', 'Bổ nhiệm ông Võ Hoàng Hải làm Phó Tổng Giám đốc thường trực', 'quan_tri', ('vnba1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [
    dict(chi_tieu='LNTT Q3/2026', cac_so=[('≈1.544 tỷ ("hơn 1.540 tỷ")', 'Znews 03/10, theo số sơ bộ', 'zn1026'), ('1.598 tỷ', 'Znews 18/12, theo BCTC', 'zn1226')],
         ket_luan='Dùng số BCTC (1.598 tỷ); 1.640 + 1.516 + 1.598 = 4.754, khớp gần với 9T 4.757.'),
    dict(chi_tieu='Tổng tài sản 30/09/2026', cac_so=[('"Tiệm cận 465.000 tỷ"', 'Báo Pháp luật, VietTimes', 'bpl1026'), ('462.765 tỷ', 'Znews theo BCTC', 'zn1226')],
         ket_luan='Dùng 462.765 tỷ theo BCTC.'),
    dict(chi_tieu='Tỷ lệ Rồng Thái Bình Dương', cac_so=[('Hơn 9,4% (22/08/2024)', 'Mekong ASEAN', 'ma0924'), ('9,092% (02/2026)', 'Văn kiện ĐHĐCĐ 2026', 'nab_vk09')],
         ket_luan='Dùng số doanh nghiệp công bố gần nhất; tỷ lệ bị pha loãng sau ESOP và chào bán riêng lẻ.')]
h.d['chua_co'] = ['Danh sách cổ đông từ 1% trở lên mới nhất do Nam A Bank công bố (sau chào bán riêng lẻ 10/2026), kèm ngày chốt.', 'Tỷ lệ CASA và tỷ lệ bao phủ nợ xấu tuyệt đối tại 30/09/2026.',
                  'Lợi nhuận sau thuế Q3 và 9T/2026.', 'Tỷ lệ sở hữu tại AMC Nam A Bank.', 'Tổng giá trị 7 lô trái phiếu phát hành năm 2026.']
h.save()

# TEN: Tổng Công ty Phát triển Đô thị Kinh Bắc – CTCP
# NGANH: Bất động sản khu công nghiệp
# ---------- KBC
h = Ho('KBC', 'Tổng Công ty Phát triển Đô thị Kinh Bắc – CTCP', 'kbc.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnb1026', 'VnBusiness — Kinh Bắc lãi gần 1.000 tỷ đồng trong quý III, nhưng hàng tồn kho và nợ vay tiếp tục phình to', '13/10/2026', 'https://vnbusiness.vn/kinh-bac-lai-gan-1000-ty-dong-trong-quy-iii-nhung-hang-ton-kho-va-no-vay-tiep-tuc-phinh-to.html')
h.src('bpl1026', 'Báo Pháp luật — Tổng Công ty Phát triển Đô thị Kinh Bắc (KBC) lợi nhuận quý III tăng gấp 3 lần nhờ bứt tốc bàn giao đất', '14/10/2026', 'https://doanhnhan.baophapluat.vn/tong-cong-ty-phat-trien-do-thi-kinh-bac-kbc-loi-nhuan-quy-iii-tang-gap-3-lan-nho-but-toc-ban-giao-dat.html')
h.src('tbtc1026', 'Thời báo Tài chính Việt Nam — Kinh Bắc lãi hơn 937 tỷ đồng trong quý III/2026, gấp 3 lần cùng kỳ', '14/10/2026', 'https://thoibaotaichinhvietnam.vn/kinh-bac-lai-hon-937-ty-dong-trong-quy-iii-2026-gap-3-lan-cung-ky-205326.html')
h.src('bpl_dh', 'Báo Pháp luật — ĐHĐCĐ Kinh Bắc (KBC) 2026 chốt mục tiêu lãi 3.000 tỷ đồng', '18/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-kinh-bac-kbc-2026-chot-muc-tieu-lai-3-000-ty-dong-don-luc-cho-dai-do-thi-ai-trang-cat-va-chien-luoc-nang-luong-sach.html')
h.src('bpl_dh2', 'Báo Pháp luật — ĐHĐCĐ 2026 Kinh Bắc (KBC) kiên quyết không định giá lại tài sản trên giấy, chốt phương án huy động vốn mới', '18/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-2026-kinh-bac-kbc-kien-quyet-khong-dinh-gia-lai-tai-san-tren-giay-chot-phuong-an-huy-dong-von-moi.html')
h.src('acbs0426', 'ACBS — Cập nhật nhanh KBC sau ĐHĐCĐ 2026', '20/04/2026', 'https://acbs.com.vn/acbsmedia/2026/04/KBC_2026-AGM-VN.pdf', 'Công ty chứng khoán')
h.src('acbs0326', 'ACBS — Báo cáo cập nhật KBC', '09/03/2026', 'https://acbs.com.vn/acbsmedia/2026/03/KBC_Cap-nhat_9.3.2026.pdf', 'Công ty chứng khoán')
h.src('shs0826', 'Chứng khoán Shinhan — Báo cáo KBC Q2/2026', '26/08/2026', 'https://shinhansec.com.vn/uploads/report/REPORT_KBC_-_Q2_2026_-VN__Official1.pdf', 'Công ty chứng khoán')
h.src('dsc0826', 'Chứng khoán DSC — Báo cáo KBC Q2/2026', '06/08/2026', 'https://extgw.dsc.com.vn/eback/uploads/BC_KBC_Q2_2026_20260807_1328_e0dfe8b1da.pdf', 'Công ty chứng khoán')
h.src('bpl0926', 'Báo Pháp luật — Kinh Bắc (KBC) huy động thành công 700 tỷ đồng, cổ đông lớn liên quan Chủ tịch gom thêm 10 triệu cổ phiếu', '04/09/2026', 'https://doanhnhan.baophapluat.vn/kinh-bac-kbc-huy-dong-thanh-cong-700-ty-dong-co-dong-lon-lien-quan-chu-tich-gom-them-10-trieu-co-phieu.html')
h.src('24h0926', '24HMoney — KBC vừa hút thành công 700 tỷ đồng trái phiếu, liền tất toán lô nghìn tỷ', '06/09/2026', 'https://24hmoney.vn/news/kbc-vua-hut-thanh-cong-700-ty-dong-trai-phieu-lien-tat-toan-lo-ngan-ty-c2a2828843.html')
h.src('nqs0726', 'Người Quan sát — Nhóm công ty liên quan ông Đặng Thành Tâm dồn dập gom cổ phiếu KBC', '24/07/2026', 'https://nguoiquansat.vn/nhom-cong-ty-lien-quan-ong-dang-thanh-tam-don-dap-gom-co-phieu-kbc-sap-co-them-thuong-vu-tram-ty-dong-306031.html')
h.src('vnb0626', 'VnBusiness — Cổ đông lớn nối nhau gia nhập Kinh Bắc, nhưng lợi nhuận vẫn chưa theo kịp kỳ vọng', '26/06/2026', 'https://vnbusiness.vn/co-dong-lon-noi-nhau-gia-nhap-kinh-bac-nhung-loi-nhuan-van-chua-theo-kip-ky-vong.html')
h.src('dnse0726', 'DNSE — VPBankS rời ghế cổ đông lớn Kinh Bắc', '03/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/vpbanks-roi-ghe-co-dong-lon-kinh-bac-35242705')
h.src('dnse0626', 'DNSE — Kinh Bắc có thêm công ty con sản xuất điện từ năng lượng tái tạo', '30/06/2026', 'https://www.dnse.com.vn/senses/tin-tuc/kinh-bac-co-them-cong-ty-con-san-xuat-dien-tu-nang-luong-tai-tao-35241773')
h.src('24h_hy', '24HMoney — Kinh Bắc lấn sân bóng đá, sở hữu doanh nghiệp quản lý CLB Hưng Yên', '08/09/2026', 'https://24hmoney.vn/news/kinh-bac-lan-san-bong-da-so-huu-doanh-nghiep-quan-ly-clb-hung-yen-c1a2829859.html')

h.d['gioi_thieu'] = 'Nhà phát triển khu công nghiệp lớn ở phía Bắc (Bắc Ninh, Bắc Giang, Hải Phòng, Hưng Yên) và có dự án ở Long An, kèm khu đô thị Tràng Cát (Hải Phòng) và dự án Khoái Châu (Hưng Yên). Chủ tịch Đặng Thành Tâm cùng các công ty liên quan nắm nhóm cổ phần lớn nhất. Từ năm 2025 công ty mở rộng quỹ đất nhanh bằng vốn vay; nợ vay tài chính khoảng 33.824 tỷ đồng tại 30/09/2026.'
h.ent('kbc', 'Tổng Công ty Phát triển Đô thị Kinh Bắc – CTCP', 'holding', ma='KBC', san='HOSE', nganh='Bất động sản khu công nghiệp, đô thị', ngan='Kinh Bắc', trungtam=True,
      mo_ta='941.754.759 cổ phiếu lưu hành (Shinhan, 08/2026).')
h.ent('dtt', 'Đặng Thành Tâm', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('qanh', 'Đặng Nguyễn Quỳnh Anh', 'ca_nhan', vai='Thành viên HĐQT')
h.ent('kthanh', 'Nguyễn Thị Kim Thanh', 'ca_nhan', vai='Thành viên HĐQT')
h.ent('tthuong', 'Nguyễn Thị Thu Hương', 'ca_nhan', vai='Tổng Giám đốc')
h.ent('pphieu', 'Phạm Phúc Hiếu', 'ca_nhan', vai='Phó TGĐ, Kế toán trưởng', an_vai=True)
h.ent('apsg', 'CTCP Phát triển Xanh Bền vững Châu Á Thái Bình Dương', 'holding', ngan='APSG Corp')
h.ent('vtt', 'CTCP Đầu tư Vinatex – Tân Tạo', 'holding', ngan='Vinatex – Tân Tạo')
h.ent('tuvan', 'CTCP Tư vấn và Đầu tư Phát triển Kinh Bắc', 'holding', ngan='Tư vấn Kinh Bắc')
h.ent('pvi', 'Nhóm quỹ do CTCP Quản lý quỹ PVI quản lý', 'holding', ngan='Nhóm quỹ PVI')
h.ent('vpbs', 'CTCP Chứng khoán VPBank', 'holding', ngan='VPBankS', ma='VPX')
for i, t, n in (('sbg', 'CTCP Khu công nghiệp Sài Gòn – Bắc Giang', 'Sài Gòn – Bắc Giang'),
                ('vungben', 'Công ty TNHH Năng lượng Tái tạo Vững Bền', 'NLTT Vững Bền'),
                ('langha', 'CTCP Đầu tư Láng Hạ', 'Láng Hạ'),
                ('hyg', 'Hưng Yen Group (HYG)', 'HYG'),
                ('kbchy', 'CTCP KBC Hưng Yên', 'KBC Hưng Yên'),
                ('shp', 'CTCP Khu công nghiệp Sài Gòn – Hải Phòng', 'Sài Gòn – Hải Phòng')):
    h.ent(i, t, 'cong_ty', ngan=n)

h.rel('apsg', 'kbc', 'so_huu', 10.25, '21/08/2026', ('bpl0926',), ghi='Mua thêm 10 triệu cp (29/07–21/08/2026), từ 86,55 lên 96,55 triệu cp. ACBS 04/2026 ghi 9,19%.')
h.rel('tuvan', 'kbc', 'so_huu', 7.05, '04/2026', ('acbs0426',), 'trung_binh', 'Shinhan 08/2026 ghi 6,61%; xem đối chiếu.')
h.rel('pvi', 'kbc', 'so_huu', 6.14, '06/2026', ('vnb0626',), 'trung_binh', 'Cả nhóm quỹ liên quan hơn 57,79 triệu cp; CTCP Quản lý quỹ PVI trực tiếp 0,83%.')
h.rel('dtt', 'kbc', 'so_huu', 5.5, '09/2026', ('bpl0926', 'acbs0426'), ghi='52,11 triệu cp; ACBS 04/2026 ghi 5,53%.')
h.rel('vtt', 'kbc', 'so_huu', 5.23, '07/2026', ('nqs0726', 'vnb0626'), ghi='Mua 10 triệu cp, từ hơn 39,2 lên hơn 49,2 triệu cp.')
h.rel('vpbs', 'kbc', 'so_huu', 4.77, '29/06/2026', ('dnse0726',), ghi='Bán 11,4 triệu cp, còn 44,99 triệu cp; không còn là cổ đông lớn.')
h.rel('qanh', 'kbc', 'so_huu', 1.46, '09/2026', ('bpl0926',), ghi='13,33 triệu cp.')
h.rel('kthanh', 'kbc', 'so_huu', 0.891, '11/06/2026', ('vnb0626',), ghi='Mua 8 triệu cp (14/01–11/06/2026), lên hơn 8,39 triệu cp.')
h.rel('dtt', 'kbc', 'lanh_dao', ngay='18/04/2026', src=('bpl_dh',), chuc='Chủ tịch HĐQT')
h.rel('tthuong', 'kbc', 'lanh_dao', ngay='18/04/2026', src=('bpl_dh',), chuc='Tổng Giám đốc')
h.rel('pphieu', 'kbc', 'lanh_dao', ngay='18/04/2026', src=('bpl_dh',), chuc='Phó Tổng Giám đốc kiêm Kế toán trưởng')
h.rel('qanh', 'kbc', 'lanh_dao', ngay='09/2026', src=('bpl0926',), chuc='Thành viên HĐQT')
h.rel('kthanh', 'kbc', 'lanh_dao', ngay='08/2026', src=('dsc0826',), tin='trung_binh', chuc='Thành viên HĐQT')
h.rel('dtt', 'apsg', 'lanh_dao', ngay='07/2026', src=('nqs0726', 'bpl0926'), chuc='Giám đốc, người đại diện theo pháp luật', ghi='Báo Pháp luật nêu ông là cổ đông kiểm soát APSG.')
h.rel('qanh', 'apsg', 'lanh_dao', ngay='07/2026', src=('nqs0726',), chuc='Thành viên HĐQT')
h.rel('dtt', 'vtt', 'lanh_dao', ngay='07/2026', src=('nqs0726', 'vnb0626'), chuc='Tổng Giám đốc', ghi='VnBusiness ghi Chủ tịch HĐQT kiêm TGĐ; Người Quan sát ghi bà Quỳnh Anh là Chủ tịch.')
h.rel('qanh', 'vtt', 'lanh_dao', ngay='07/2026', src=('nqs0726',), tin='trung_binh', chuc='Chủ tịch HĐQT')
h.rel('dtt', 'qanh', 'gia_dinh', ngay='09/2026', src=('bpl0926',), ghi='Con gái ông Đặng Thành Tâm.')
h.rel('kthanh', 'qanh', 'gia_dinh', ngay='06/2026', src=('vnb0626',), ghi='Mẹ của bà Quỳnh Anh và ông Đặng Nguyễn Nam Anh.')
h.rel('kbc', 'sbg', 'so_huu', 96.5, '03/2026', ('acbs0326',), 'trung_binh')
h.rel('sbg', 'vungben', 'so_huu', None, '06/2026', ('dnse0626',), ghi='Vốn điều lệ 2.935,2 tỷ; KBC sở hữu gián tiếp 95,46% qua SBG. SBG là nhà đầu tư dự án điện gió Vân Canh 1 (160 MW) và 2 (180 MW), Gia Lai.')
h.rel('kbc', 'langha', 'so_huu', 99, '03/2026', ('acbs0326',), 'trung_binh', 'Dự án Láng Hạ (Hà Nội) dừng thi công từ 2021.')
h.rel('kbc', 'hyg', 'so_huu', 98.69, '09/2026', ('24h_hy',), 'trung_binh', 'Tỷ lệ biểu quyết, không hẳn là tỷ lệ vốn.')
h.rel('hyg', 'kbchy', 'so_huu', None, '04/09/2026', ('24h_hy',), ghi='Thành lập 08/07/2026, quản lý CLB bóng đá Hưng Yên; KBC sở hữu gián tiếp 91,34%.')
h.rel('kbc', 'shp', 'so_huu', None, '09/2026', ('bpl0926',), ghi='Tỷ lệ chưa có; 13 triệu cp SHP từng dùng bảo đảm lô trái phiếu KBCH2426001.')
h.d['kiem_soat'] = dict(nhom=['dtt', 'apsg', 'vtt', 'qanh', 'kthanh'], ten_nhom='Ông Đặng Thành Tâm, gia đình và công ty liên quan',
    chu_thich_co_dong='Tổng hợp từ các thông báo giao dịch 06–09/2026 (ngày từng dòng ghi trên cạnh); không phải một danh sách chốt cùng ngày.', nguon_co_dong=['bpl0926', 'nqs0726', 'vnb0626', 'acbs0426', 'dnse0726'],
    ghi_chu='Nhóm năm cổ đông này cộng khoảng 23,3%. Chưa tính CTCP Tư vấn và Đầu tư Phát triển Kinh Bắc (7,05%) vì chưa có nguồn nêu quan hệ với ông Tâm. Shinhan cho biết cổ đông lớn chiếm khoảng 53%, cổ phiếu tự do 684 triệu.', nguon=['bpl0926', 'shs0826'])

tc = h.d['tai_chinh']
V = ('vnb1026',); B = ('bpl1026', 'tbtc1026')
tc['chinh'] = [F('Doanh thu thuần hợp nhất', 5112, 'tỷ đồng', '9T/2026', B, ghi='51% kế hoạch năm; tăng trưởng: xem đối chiếu'),
               F('Lợi nhuận sau thuế hợp nhất', 1197, 'tỷ đồng', '9T/2026', B + V, ghi='−23,4%; gần 40% kế hoạch 3.000 tỷ'),
               F('Tổng tài sản', 76674, 'tỷ đồng', '30/09/2026', B, ghi='+10% so với đầu năm'),
               F('Nợ vay tài chính', 33825, 'tỷ đồng', '30/09/2026', B, ghi='+5.200 tỷ so với đầu năm; 44% tổng tài sản')]
tc['quy'] = [dict(ky='Q4/2025', gia_tri=1648, nguon=['acbs0326'], ghi='+111%'),
             dict(ky='Q1/2026', gia_tri=1335.9, nguon=['dsc0826']),
             dict(ky='Q2/2026', gia_tri=588.7, nguon=['dsc0826'], ghi='DSC +2%, Shinhan +16% so cùng kỳ'),
             dict(ky='Q3/2026', gia_tri=3187, nguon=['bpl1026', 'tbtc1026', 'vnb1026'], ghi='+137%')]
tc['kqkd'] = [F('Doanh thu thuần', 3187, 'tỷ đồng', 'Q3/2026', B, ghi='+137%; bàn giao khoảng 55 ha đất KCN'),
              F('Lợi nhuận gộp', 1723, 'tỷ đồng', 'Q3/2026', B, ghi='+108%; biên gộp 54,1% (cùng kỳ 61,4%)'),
              F('Lợi nhuận trước thuế', 1220, 'tỷ đồng', 'Q3/2026', V, 'trung_binh', '"Hơn 1.220 tỷ"'),
              F('Lợi nhuận sau thuế', 937, 'tỷ đồng', 'Q3/2026', B + V, ghi='Gấp khoảng 3 lần cùng kỳ'),
              F('LNST cổ đông công ty mẹ', 911, 'tỷ đồng', 'Q3/2026', V, ghi='+196%'),
              F('Doanh thu thuần', 5112, 'tỷ đồng', '9T/2026', B, ghi='VnBusiness ghi 5.111 tỷ'),
              F('Chi phí tài chính', 925.6, 'tỷ đồng', '9T/2026', V, ghi='Gấp khoảng 2 lần cùng kỳ'),
              F('Trong đó chi phí lãi vay', 919, 'tỷ đồng', '9T/2026', V, ghi='+112%'),
              F('Lợi nhuận sau thuế', 1197, 'tỷ đồng', '9T/2026', B + V, ghi='−23,4%'),
              F('Lưu chuyển tiền thuần từ kinh doanh', -7267, 'tỷ đồng', '9T/2026', B + V, ghi='Cùng kỳ âm 15.216 tỷ'),
              F('Doanh thu kế hoạch hợp nhất', 10000, 'tỷ đồng', 'Năm 2026', ('bpl_dh', 'acbs0426'), ghi='+50% so với 2025'),
              F('Lợi nhuận sau thuế kế hoạch', 3000, 'tỷ đồng', 'Năm 2026', ('bpl_dh', 'acbs0426'), ghi='+36% so với 2025'),
              F('Cổ tức tiền mặt kế hoạch', 20, '%', 'Năm 2026', ('bpl_dh', 'bpl_dh2'), ghi='ACBS ghi 2.000 đồng/cp'),
              F('Doanh thu thuần', 6687, 'tỷ đồng', 'Năm 2025', ('acbs0326', 'shs0826'), ghi='+141%'),
              F('Lợi nhuận sau thuế', 2227, 'tỷ đồng', 'Năm 2025', ('shs0826', 'acbs0326'), ghi='Shinhan: cổ đông mẹ 2.147 tỷ; xem đối chiếu')]
tc['can_doi'] = [F('Tổng tài sản', 76674, 'tỷ đồng', '30/09/2026', B, ghi='VnBusiness ghi 76.673 tỷ'),
                 F('Hàng tồn kho', 35415, 'tỷ đồng', '30/09/2026', B + V, ghi='+8.342 tỷ (gần 31%) so với đầu năm; 46% tổng tài sản'),
                 F('Trong đó dự án Tràng Cát', 18354, 'tỷ đồng', '30/09/2026', ('tbtc1026',)),
                 F('Phải thu ngắn hạn', 13194, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Khoảng"; +12%'),
                 F('Tiền và tương đương tiền', 5144, 'tỷ đồng', '30/09/2026', V, ghi='−38% so với đầu năm'),
                 F('Tổng nợ phải trả', 48750, 'tỷ đồng', '30/09/2026', V, ghi='+gần 6.000 tỷ'),
                 F('Nợ vay tài chính', 33825, 'tỷ đồng', '30/09/2026', B, ghi='VnBusiness: khoảng 33.824 tỷ'),
                 F('Trong đó vay dài hạn', 30678, 'tỷ đồng', '30/09/2026', V),
                 F('Trong đó vay ngắn hạn', 3145, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Khoảng"')]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', cong_thuc='76.673 − 48.750', ket_qua=27923, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh', nguon=['vnb1026']),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu', cong_thuc='33.824 / 27.923', ket_qua=1.21, don_vi='lần', ky='30/09/2026', tin_cay='trung_binh', nguon=['vnb1026']),
                 dict(chi_tieu='Giá vốn hàng bán Q3/2026', cong_thuc='3.187 − 1.723', ket_qua=1464, don_vi='tỷ đồng', ky='Q3/2026', nguon=['bpl1026']),
                 dict(chi_tieu='LNST 6T/2026 suy ra', cong_thuc='1.197 − 937', ket_qua=260, don_vi='tỷ đồng', ky='6T/2026', nguon=['bpl1026']),
                 dict(chi_tieu='LNST cần thêm trong Q4/2026 để đạt kế hoạch', cong_thuc='3.000 − 1.197', ket_qua=1803, don_vi='tỷ đồng', ky='Q4/2026', nguon=['tbtc1026'])]
h.d['hoat_dong'] = [F('Diện tích đất KCN bàn giao', 55, 'ha', 'Q3/2026', ('tbtc1026',), 'trung_binh', '"Khoảng"; gấp 3,3 lần cùng kỳ'),
                    F('Hợp đồng/MOU thuê đất ký mới', 170, 'ha', '6T/2026', ('shs0826',), 'trung_binh', '"Hơn 170 ha"'),
                    F('Đất công nghiệp thương phẩm còn lại', 2845, 'ha', '31/12/2025', ('acbs0326',)),
                    F('Tổng diện tích đất công nghiệp', 6400, 'ha', '03/2026', ('acbs0326',), 'trung_binh', '"Hơn 6.400 ha"'),
                    F('Vốn đầu tư trực tiếp giải ngân', 19881, 'tỷ đồng', 'Năm 2025', ('bpl_dh',), 'trung_binh', '"Khoảng"; gấp khoảng 5 lần 2024')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Nợ vay tăng hơn 18.500 tỷ trong 2025 và thêm 5.200 tỷ trong 9 tháng 2026 để mở rộng quỹ đất; phần lớn là vay dài hạn.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do báo chí thuật lại.', nguon=['vnb1026', 'bpl1026'],
        dong=[['Tổng nợ vay tài chính', '33.825 tỷ', ['bpl1026', 'tbtc1026'], 'cao', False],
              ['Vay dài hạn', '30.678 tỷ', ['vnb1026'], 'cao', False],
              ['Vay ngắn hạn', 'khoảng 3.145 tỷ', ['vnb1026'], 'trung_binh', False],
              ['Nợ vay / vốn chủ sở hữu (tự tính)', 'khoảng 1,21 lần', ['vnb1026'], 'trung_binh', True],
              ['Chi phí lãi vay 9T/2026', '919 tỷ (+112%)', ['vnb1026'], 'cao', True],
              ['Tổng nợ vay 31/03/2026', '30.154,1 tỷ (dài hạn 27.108,1)', ['dsc0826'], 'cao', False],
              ['Tổng nợ vay 31/12/2025', '28.638 tỷ', ['acbs0326', 'shs0826'], 'cao', False]],
        ghi='Dư nợ trái phiếu sau 26/08/2026 có thể chỉ còn lô KBCL12601 (700 tỷ), nguồn chưa xác nhận trực tiếp.'),
    chu_thich_tp='Các lô trái phiếu riêng lẻ do báo chí nêu năm 2026.', nguon_tp=['bpl0926', '24h0926'],
    trai_phieu=[dict(ma='KBCH2426001', loai='Riêng lẻ, phát hành 08/2024', quy_mo=1000, lai='10,5%/năm cố định', dao_han='26/08/2026', bao_dam='13 triệu cổ phần CTCP KCN Sài Gòn – Hải Phòng', trang_thai='Đã tất toán 26/08/2026 (gốc 1.000 tỷ, lãi hơn 52 tỷ)', nguon=['24h0926', 'bpl0926']),
                dict(ma='KBCL12601', loai='Riêng lẻ, phát hành 20–25/08/2026', quy_mo=700, lai='12%/năm, kết hợp cố định và thả nổi', dao_han='3 năm (20/08/2029 theo 24HMoney)', bao_dam='Tài sản của công ty hoặc bên thứ ba', trang_thai='Đang lưu hành; dùng cơ cấu lại nợ', nguon=['bpl0926', '24h0926'])])
h.d['rui_ro'] = [dict(muc='Đòn bẩy và chi phí lãi', noi_dung='Nợ vay khoảng 33.824 tỷ, chi phí lãi vay 9 tháng tăng 112%; nợ ròng/EBITDA 2025 là 7 lần, cao hơn trung vị ngành.', nguon=['vnb1026', 'acbs0326', 'dsc0826']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Lưu chuyển tiền kinh doanh 9 tháng âm 7.267 tỷ; tiền mặt giảm khoảng 38% so với đầu năm.', nguon=['bpl1026', 'vnb1026']),
                 dict(muc='Tồn kho lớn và pháp lý dự án', noi_dung='Tồn kho 35.415 tỷ (46% tài sản), riêng Tràng Cát 18.354 tỷ; dự án Hưng Yên chỉ triển khai khi xong thủ tục pháp lý và giải phóng mặt bằng; dự án Láng Hạ dừng thi công từ 2021.', nguon=['tbtc1026', 'dsc0826', 'acbs0326']),
                 dict(muc='Lợi nhuận theo chu kỳ bàn giao', noi_dung='Kết quả phụ thuộc thời điểm ký và bàn giao đất KCN; lợi nhuận 2025 có phần lớn từ khoản một lần.', nguon=['dsc0826', 'acbs0326']),
                 dict(muc='FDI và thương mại', noi_dung='Điều tra theo Mục 301 của Mỹ và FDI chọn lọc hơn có thể làm chậm nhu cầu thuê đất.', nguon=['acbs0426', 'shs0826'])]
for a in (('2026-04-18', 'ĐHĐCĐ 2026: kế hoạch doanh thu 10.000 tỷ, LNST 3.000 tỷ, cổ tức tiền mặt 20%; dự kiến chào bán chứng khoán', 'quan_tri', ('bpl_dh', 'bpl_dh2')),
          ('2026-06', 'Lập Công ty TNHH Năng lượng Tái tạo Vững Bền, vốn 2.935,2 tỷ, qua SBG', 'mo_rong', ('dnse0626',)),
          ('2026-06-29', 'VPBankS bán 11,4 triệu cp, không còn là cổ đông lớn', 'co_dong', ('dnse0726',)),
          ('2026-07-08', 'Thành lập CTCP KBC Hưng Yên (quản lý CLB bóng đá Hưng Yên)', 'mo_rong', ('24h_hy',)),
          ('2026-08-21', 'APSG hoàn tất mua 10 triệu cp, nâng sở hữu lên 10,25%', 'co_dong', ('bpl0926',)),
          ('2026-08-25', 'Hoàn tất phát hành lô trái phiếu KBCL12601 trị giá 700 tỷ, lãi 12%', 'no', ('bpl0926', '24h0926')),
          ('2026-08-26', 'Tất toán lô trái phiếu KBCH2426001 trị giá 1.000 tỷ', 'no', ('24h0926',)),
          ('2026-10-13', 'KQKD Q3/2026: doanh thu 3.187 tỷ, LNST 937 tỷ, gấp 3 lần cùng kỳ', 'ket_qua', ('vnb1026', 'bpl1026'))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tăng trưởng doanh thu 9T/2026', cac_so=[('+25%', 'Báo Pháp luật, Thời báo Tài chính', 'bpl1026'), ('+4,2%', 'VnBusiness', 'vnb1026')],
                         ket_luan='Tự kiểm: 6T/2025 khoảng 3.565 tỷ (6T/2026 1.925 tỷ, −46%) cộng Q3/2025 khoảng 1.345 tỷ (3.187 tỷ, +137%) ra khoảng 4.910 tỷ, nên +4% hợp lý hơn. Cần BCTC để xác nhận.'),
                    dict(chi_tieu='Ngày đáo hạn lô KBCL12601', cac_so=[('20/08/2028', 'Báo Pháp luật', 'bpl0926'), ('20/08/2029', '24HMoney', '24h0926')],
                         ket_luan='Kỳ hạn 3 năm từ 20/08/2026 khớp với 2029.'),
                    dict(chi_tieu='LNST 2025: hợp nhất hay cổ đông mẹ', cac_so=[('2.227 tỷ hợp nhất; cổ đông mẹ 2.147 tỷ', 'Shinhan', 'shs0826'), ('2.227 tỷ cổ đông mẹ', 'ACBS 03/2026', 'acbs0326')],
                         ket_luan='Dùng cách ghi của Shinhan (2.227 tỷ là hợp nhất); cần BCTC kiểm toán 2025.'),
                    dict(chi_tieu='LNST 6T/2026', cac_so=[('khoảng 240 tỷ', 'DSC', 'dsc0826'), ('khoảng 269 tỷ', 'Shinhan', 'shs0826'), ('260 tỷ (9T − Q3)', 'Tự tính từ Báo Pháp luật', 'bpl1026')],
                         ket_luan='Chênh có thể do LNST hợp nhất và cổ đông mẹ; chưa có BCTC bán niên.'),
                    dict(chi_tieu='Cổ đông nắm 9,19%', cac_so=[('CTCP Phát triển Xanh Bền vững Châu Á Thái Bình Dương', 'ACBS 04/2026', 'acbs0426'), ('CTCP Đầu tư và Phát triển DTT', 'Shinhan 08/2026', 'shs0826')],
                         ket_luan='Cùng tỷ lệ 9,19% (86,55 triệu cp theo Người Quan sát); có thể là một pháp nhân dưới tên cũ/mới. Dùng tên APSG theo các thông báo giao dịch 07–09/2026.'),
                    dict(chi_tieu='Tỷ lệ CTCP Tư vấn và Đầu tư Phát triển Kinh Bắc', cac_so=[('7,05%', 'ACBS 04/2026', 'acbs0426'), ('6,61%', 'Shinhan 08/2026', 'shs0826')],
                         ket_luan='Chưa rõ có bán bớt hay khác cách tính; dùng 7,05% kèm độ tin cậy trung bình.')]
h.d['chua_co'] = ['Danh sách cổ đông lớn chốt cùng một ngày (BCTN 2025, báo cáo quản trị 2026).', 'LNTT, LNST cổ đông mẹ 9T/2026; vốn chủ sở hữu 30/09/2026 (hiện là số suy ra).', 'Tổng dư nợ trái phiếu đang lưu hành sau 26/08/2026.', 'Tỷ lệ sở hữu tại CTCP KCN Sài Gòn – Hải Phòng, Saigontel (SGT) và các công ty dự án Tràng Cát, Tràng Duệ, Khoái Châu từ thuyết minh BCTC.', 'Kết quả từng quý 2025 (Q1–Q3) cho biểu đồ.', 'Quan hệ giữa CTCP Tư vấn và Đầu tư Phát triển Kinh Bắc với nhóm ông Đặng Thành Tâm.']
h.save()

# TEN: Công ty Cổ phần Tập đoàn GELEX
# NGANH: Thiết bị điện, hạ tầng, vật liệu xây dựng
# ---------- GEX
h = Ho('GEX', 'Công ty Cổ phần Tập đoàn GELEX', 'gex.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Tập đoàn GELEX (GEX) báo lãi 9 tháng vượt mục tiêu cả năm nhờ mảng thiết bị điện và hạ tầng', '28/10/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-gelex-gex-bao-lai-9-thang-vuot-muc-tieu-ca-nam-nho-mang-thiet-bi-dien-va-ha-tang.html')
h.src('tbtc1026', 'Thời báo Tài chính Việt Nam — Kết thúc quý III, GELEX vượt 8,8% kế hoạch lợi nhuận năm 2026', '27/10/2026', 'https://thoibaotaichinhvietnam.vn/ket-thuc-quy-iii-gelex-vuot-8-8-ke-hoach-loi-nhuan-nam-2026-206016.html')
h.src('vnb1026', 'VnBusiness — Nghịch lý GELEX: Doanh thu tăng 42%, lãi cổ đông mẹ giảm 60%', '11/2026', 'https://vnbusiness.vn/nghich-ly-gelex-doanh-thu-tang-42-lai-co-dong-me-giam-60.html')
h.src('antd1126', 'An ninh Thủ đô — GELEX: Chi phí lãi vay tăng hơn 80%, rót thêm gần 15.000 tỷ vào 8 doanh nghiệp', '06/11/2026', 'https://anninhthudo.vn/gelex-chi-phi-lai-vay-tang-hon-80-rot-them-gan-15000-ty-vao-8-doanh-nghiep-post674720.antd')
h.src('bpl0726', 'Báo Pháp luật — GELEX (GEX) lãi 2.611 tỷ đồng sau 6 tháng, tiếp tục đầu tư cho chu kỳ tăng trưởng mới', '30/07/2026', 'https://doanhnhan.baophapluat.vn/gelex-gex-lai-2-611-ty-dong-sau-6-thang-tiep-tuc-dau-tu-cho-chu-ky-tang-truong-moi.html')
h.src('tcbs0826', 'TCBS — Báo cáo cập nhật KQKD Q2/2026 GEX', '12/08/2026', 'https://finance.vietstock.vn/downloadedoc/21572', 'Công ty chứng khoán')
h.src('kqq1', 'GELEX — Báo cáo kết quả kinh doanh Q1/2026', '05/2026', 'https://gelex.vn/wp-content/uploads/2026/05/Bao_cao_KQKD_Q1_2026XX1X.pdf', 'Doanh nghiệp tự công bố')
h.src('vne0426', 'VnExpress — Gelex lãi hơn 800 tỷ đồng quý I', '29/04/2026', 'https://vnexpress.net/gelex-lai-hon-800-ty-dong-quy-i-5068213.html')
h.src('abs0626', 'ABS — Ghi chú cập nhật GEX', '29/06/2026', 'https://www.abs.vn/wp-content/uploads/2026/06/GEX_260629_Note.pdf', 'Công ty chứng khoán')
h.src('bctn25', 'GELEX — Báo cáo thường niên 2025 (cơ cấu cổ đông 24/02/2026)', '2026', 'https://new.bsc.com.vn/News/NewsAttachedFile/1302243', 'Doanh nghiệp tự công bố')
h.src('kbsv0226', 'KBSV — Báo cáo lần đầu GEX', '13/02/2026', 'https://www.kbsec.com.vn/pic/Service/KBSV_Baocaolandau_GEX_20260213.pdf', 'Công ty chứng khoán')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ GELEX 2026: hướng tới doanh thu kỷ lục 44.712 tỷ đồng', '01/04/2026', 'https://doanhnhan.baophapluat.vn/dai-hoi-dong-co-dong-gelex-2026-san-sang-cho-mot-chu-ky-tang-truong-moi-huong-toi-doanh-thu-ky-luc-44-712-ty-dong.html')
h.src('ndt_ct', 'Nhà Đầu tư — Ông Nguyễn Văn Tuấn trở lại ghế Chủ tịch HĐQT GELEX', '02/04/2026', 'https://nhadautu.vn/ong-nguyen-van-tuan-tro-lai-ghe-chu-tich-hdqt-gelex-d103975.html')
h.src('ndt_tgd', 'Nhà Đầu tư — Chân dung tân Tổng Giám đốc GELEX', '02/04/2026', 'https://nhadautu.vn/chan-dung-tan-tong-giam-doc-gelex-d103991.html')
h.src('ndt_cm', 'Nhà Đầu tư — "Chương mới" của GELEX', '02/04/2026', 'https://nhadautu.vn/chuong-moi-cua-gelex-d103981.html')
h.src('ndt_ct2', 'Nhà Đầu tư — GELEX chốt quyền chia cổ tức và cổ phiếu thưởng cho cổ đông', '19/04/2026', 'https://nhadautu.vn/gelex-chot-quyen-chia-co-tuc-va-co-phieu-thuong-cho-co-dong-d104410.html')
h.src('vne1025', 'VnEconomy — Mẹ ruột Tổng giám đốc GEX đăng ký mua thêm 12 triệu cổ phiếu', '01/10/2025', 'https://vneconomy.vn/me-ruot-tong-giam-doc-gex-dang-ky-mua-them-12-trieu-co-phieu.htm')
h.src('bpl_tp', 'Báo Pháp luật — Tập đoàn GELEX (GEX) đã tất toán toàn bộ trái phiếu liên quan đến vi phạm công bố thông tin', '05/07/2026', 'https://doanhnhan.baophapluat.vn/tap-doan-gelex-gex-da-tat-toan-toan-bo-trai-phieu-lien-quan-den-vi-pham-cong-bo-thong-tin.md')
h.src('bpl_gel', 'Báo Pháp luật — Hạ tầng GELEX (GEL) lợi nhuận trước thuế 9 tháng vượt 52% kế hoạch năm', '31/10/2026', 'https://doanhnhan.baophapluat.vn/ha-tang-gelex-gel-loi-nhuan-truoc-thue-9-thang-vuot-52-ke-hoach-nam-dong-luc-tu-khu-cong-nghiep.html')
h.src('cafef_gee', 'CafeF — GELEX Electric vượt kế hoạch năm, lợi nhuận cốt lõi tăng 32%', '29/10/2026', 'https://cafef.vn/gelex-electric-vuot-ke-hoach-nam-loi-nhuan-cot-loi-tang-32-18826102907344609.chn')
h.src('tbtc0126', 'Thời báo Tài chính Việt Nam — GELEX lãi trước thuế 4.636 tỷ đồng năm 2025, cao nhất lịch sử hoạt động', '30/01/2026', 'https://thoibaotaichinhvietnam.vn/gelex-lai-truoc-thue-4636-ty-dong-nam-2025-cao-nhat-lich-su-hoat-dong-191594.html')

h.d['gioi_thieu'] = 'Tập đoàn đa ngành đặt tại Hà Nội, hai trụ cột là thiết bị điện (qua GELEX Electric – GEE, nắm CADIVI, THIBIDI…) và hạ tầng (qua Hạ tầng GELEX – GEL, nắm chi phối Viglacera, khu công nghiệp, nước sạch). Là cổ đông lớn nhất Eximbank (10%). Ông Nguyễn Văn Tuấn là cổ đông lớn nhất (23,63%) và trở lại ghế Chủ tịch HĐQT từ 04/2026.'
h.ent('gex', 'Công ty Cổ phần Tập đoàn GELEX', 'holding', ma='GEX', san='HOSE', nganh='Thiết bị điện, hạ tầng, vật liệu xây dựng', ngan='GELEX', trungtam=True,
      mo_ta='Vốn điều lệ 9.024 tỷ đồng cuối 2025 (902,4 triệu cổ phiếu); phương án phát hành 45% (cổ tức 25% + thưởng 20%) đưa vốn dự kiến lên 13.084 tỷ.')
h.ent('nvt', 'Nguyễn Văn Tuấn', 'ca_nhan', vai='Chủ tịch HĐQT (từ 01/04/2026), cổ đông lớn nhất')
h.ent('dtl', 'Đào Thị Lơ', 'ca_nhan', vai='Cổ đông; mẹ ruột ông Nguyễn Văn Tuấn')
h.ent('lta', 'Lê Tuấn Anh', 'ca_nhan', vai='Tổng Giám đốc (từ 04/2026); Chủ tịch Hạ tầng GELEX')
h.ent('dragon', 'Dragon Capital (nhóm quỹ)', 'holding', ngan='Dragon Capital', nuoc_ngoai=True)
h.ent('vix', 'CTCP Chứng khoán VIX', 'cong_ty', ma='VIX', ngan='Chứng khoán VIX')
for i, t, n, ma in (('gee', 'CTCP Điện lực GELEX', 'GELEX Electric', 'GEE'),
                    ('gel', 'CTCP Hạ tầng GELEX', 'Hạ tầng GELEX', 'GEL'),
                    ('vgc', 'Tổng Công ty Viglacera – CTCP', 'Viglacera', 'VGC'),
                    ('cav', 'CTCP Dây cáp điện Việt Nam', 'CADIVI', 'CAV'),
                    ('thi', 'CTCP Thiết bị điện (THIBIDI)', 'THIBIDI', 'THI'),
                    ('vcw', 'CTCP Đầu tư Nước sạch Sông Đà', 'Nước sạch Sông Đà', 'VCW'),
                    ('masterise', 'CTCP Hạ tầng Hàng không Masterise', 'Hạ tầng Hàng không Masterise (sân bay Gia Bình)', None)):
    k = dict(ngan=n)
    if ma: k.update(ma=ma)
    h.ent(i, t, 'cong_ty', **k)
h.ent('eib', 'Ngân hàng TMCP Xuất Nhập khẩu Việt Nam', 'ngan_hang', ma='EIB', ngan='Eximbank')

h.rel('nvt', 'gex', 'so_huu', 23.63, '24/02/2026', ('bctn25',), ghi='Danh sách cổ đông cập nhật 24/02/2026, tổng 902.398.948 cổ phiếu. KBSV ghi 23,8%.')
h.rel('dtl', 'gex', 'so_huu', 3.04, '01/10/2025', ('vne1025',), ghi='27.467.998 cổ phiếu; đăng ký mua thêm 12 triệu cổ phiếu (lên 4,374% nếu mua hết), chưa rõ kết quả.')
h.rel('dtl', 'nvt', 'gia_dinh', ngay='01/10/2025', src=('vne1025',), ghi='Mẹ ruột.')
h.rel('dragon', 'gex', 'so_huu', 6.1, '2025', ('kbsv0226',), 'trung_binh', 'Theo biểu đồ cơ cấu cổ đông của KBSV, không ghi ngày chốt.')
h.rel('vix', 'gex', 'so_huu', 3.5, '2025', ('kbsv0226',), 'trung_binh', 'Theo biểu đồ cơ cấu cổ đông của KBSV, không ghi ngày chốt.')
h.rel('nvt', 'gex', 'lanh_dao', ngay='01/04/2026', src=('ndt_ct', 'bpl0426'), chuc='Chủ tịch HĐQT')
h.rel('lta', 'gex', 'lanh_dao', ngay='04/2026', src=('ndt_tgd',), chuc='Tổng Giám đốc')
h.rel('lta', 'gel', 'lanh_dao', ngay='04/2026', src=('ndt_tgd',), chuc='Chủ tịch HĐQT')
h.rel('gex', 'gee', 'so_huu', 75.95, '2026', ('bctn25', 'tcbs0826'), ghi='Giảm từ 78,69% sau khi chuyển nhượng 10 triệu cổ phiếu.')
h.rel('gex', 'gel', 'so_huu', 70.21, '2026', ('bctn25',), ghi='Giảm từ 79,1% sau đợt IPO của GEL.')
h.rel('gel', 'vgc', 'so_huu', 50.21, '08/2026', ('tcbs0826', 'kbsv0226'), ghi='Sở hữu chi phối qua Hạ tầng GELEX (BCTN 2025 ghi 50,2%).')
h.rel('gee', 'cav', 'so_huu', None, '2026', ('kbsv0226', 'cafef_gee'), 'trung_binh', 'Công ty con của GELEX Electric; chưa có tỷ lệ trực tiếp đã công bố (bảng định giá KBSV ghi 74%).')
h.rel('gee', 'thi', 'so_huu', None, '2026', ('kbsv0226', 'cafef_gee'), 'trung_binh', 'Công ty con của GELEX Electric; chưa có tỷ lệ trực tiếp đã công bố (bảng định giá KBSV ghi 74%).')
h.rel('gex', 'vcw', 'so_huu', 62.5, '2025', ('kbsv0226',), 'trung_binh', 'KBSV ghi 62,5% (có chỗ ghi 62%); chưa rõ nắm trực tiếp hay qua GEL.')
h.rel('gex', 'eib', 'so_huu', 10, '2026', ('bctn25', 'kbsv0226'), ghi='Cổ đông lớn nhất Eximbank.')
h.rel('gel', 'masterise', 'so_huu', 20, '04/2026', ('ndt_cm', 'abs0626'), 'trung_binh', 'Góp 20% vốn công ty thực hiện dự án sân bay quốc tế Gia Bình; giá trị khoản đầu tư khoảng 8.088 tỷ tại 30/09/2026 (An ninh Thủ đô).')
h.d['kiem_soat'] = dict(nhom=['nvt', 'dtl'], ten_nhom='Ông Nguyễn Văn Tuấn và mẹ', chu_thich_co_dong='Ông Tuấn theo danh sách 24/02/2026; bà Lơ theo thông báo 01/10/2025. Chưa có danh sách sau đợt phát hành 45% (chốt quyền 06/05/2026).', nguon_co_dong=['bctn25', 'vne1025'],
    ghi_chu='Cổ đông lớn chiếm 23,63%, cổ đông nhỏ 76,37%; cá nhân 80,01%, tổ chức 19,99% (nước ngoài 7,77%) theo BCTN 2025. Nhà nước không nắm cổ phần.', nguon=['bctn25'])

tc = h.d['tai_chinh']
B = ('bpl1026', 'tbtc1026')
tc['chinh'] = [F('Doanh thu thuần hợp nhất', 39158, 'tỷ đồng', '9T/2026', B, ghi='+40,5%; 87,6% kế hoạch năm'),
               F('Lợi nhuận trước thuế hợp nhất', 3931, 'tỷ đồng', '9T/2026', B, ghi='+14,2%; vượt 8,8% kế hoạch năm'),
               F('Tổng tài sản', 83379, 'tỷ đồng', '30/09/2026', B, ghi='+13,4% so với đầu năm'),
               F('Nợ vay ngắn và dài hạn (kể cả thuê tài chính)', 33426, 'tỷ đồng', '30/09/2026', ('antd1126',), 'trung_binh', '"Khoảng"; tăng khoảng 4.700 tỷ so với đầu năm')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=10722, nguon=['kqq1', 'vne0426'], ghi='+35,4%'),
             dict(ky='Q2/2026', gia_tri=14480, nguon=['bpl0726', 'tcbs0826'], ghi='+43,1%'),
             dict(ky='Q3/2026', gia_tri=13957, nguon=['bpl1026', 'tbtc1026'], ghi='+41,8%')]
tc['kqkd'] = [F('Doanh thu thuần', 13957, 'tỷ đồng', 'Q3/2026', B, ghi='+41,8%'),
              F('Lợi nhuận gộp', 2778, 'tỷ đồng', 'Q3/2026', B, ghi='+51,6%; biên gộp 19,9% (cùng kỳ 18,6%)'),
              F('Chi phí tài chính', 1024, 'tỷ đồng', 'Q3/2026', ('vnb1026',)),
              F('Chi phí lãi vay', 588.6, 'tỷ đồng', 'Q3/2026', ('antd1126', 'vnb1026'), ghi='+82% (cùng kỳ khoảng 323,5 tỷ)'),
              F('Lợi nhuận trước thuế', 1316, 'tỷ đồng', 'Q3/2026', B, ghi='+5%'),
              F('Lợi nhuận sau thuế', 882, 'tỷ đồng', 'Q3/2026', ('antd1126',), 'trung_binh', '"Khoảng"; +13%'),
              F('LNST thuộc cổ đông công ty mẹ', 246, 'tỷ đồng', 'Q3/2026', ('antd1126',), 'trung_binh', '"Khoảng"; −60,5% (cùng kỳ khoảng 622 tỷ)'),
              F('Doanh thu thuần', 39158, 'tỷ đồng', '9T/2026', B, ghi='+40,5%'),
              F('Lợi nhuận trước thuế', 3931, 'tỷ đồng', '9T/2026', B, ghi='+14,2%'),
              F('Lợi nhuận sau thuế', 2817, 'tỷ đồng', '9T/2026', B, ghi='+16,7%'),
              F('Doanh thu thuần', 14480, 'tỷ đồng', 'Q2/2026', ('bpl0726', 'tcbs0826'), ghi='+43,1%'),
              F('Lợi nhuận trước thuế', 1805, 'tỷ đồng', 'Q2/2026', ('bpl0726', 'tcbs0826'), ghi='+16,8%'),
              F('LNST thuộc cổ đông công ty mẹ', 539, 'tỷ đồng', 'Q2/2026', ('tcbs0826',), ghi='−18%'),
              F('Doanh thu thuần', 10722, 'tỷ đồng', 'Q1/2026', ('kqq1', 'vne0426'), ghi='+35,4%'),
              F('Lợi nhuận trước thuế', 806, 'tỷ đồng', 'Q1/2026', ('kqq1', 'vne0426'), ghi='+24,9%'),
              F('LNST thuộc cổ đông công ty mẹ', 246, 'tỷ đồng', 'Q1/2026', ('abs0626',), ghi='+5,1%'),
              F('Lưu chuyển tiền thuần từ kinh doanh', -2857, 'tỷ đồng', 'Q1/2026', ('abs0626',)),
              F('Doanh thu thuần kế hoạch', 44712, 'tỷ đồng', 'Năm 2026', ('bpl0426',), ghi='+13,2%'),
              F('Lợi nhuận trước thuế kế hoạch', 3615, 'tỷ đồng', 'Năm 2026', ('bpl0426',), ghi='−21,8%'),
              F('Doanh thu thuần', 39519, 'tỷ đồng', 'Năm 2025', ('tbtc0126',), ghi='+17,1%'),
              F('Lợi nhuận trước thuế', 4636, 'tỷ đồng', 'Năm 2025', ('tbtc0126',), ghi='+28,3%; ĐHĐCĐ ghi 4.621 tỷ, xem đối chiếu')]
tc['mang'] = dict(ky='Q1/2026', ten_loi='Lãi gộp', chu_thich='Doanh thu và lãi gộp theo mảng, tỷ đồng; tăng là doanh thu so cùng kỳ.', nguon=['kqq1', 'vne0426'],
    ghi='Kỳ gần nhất có số theo mảng đã công bố. Q3/2026: GELEX Electric LNTT 9 tháng 2.718 tỷ; Hạ tầng GELEX LNTT 9 tháng 1.760 tỷ.',
    rows=[dict(mang='Thiết bị điện', doanh_thu=7061, lai_gop=1027, bien=14.5, tang=38.2),
          dict(mang='Vật liệu xây dựng', doanh_thu=2103, lai_gop=337, bien=16.1, tang=47.6),
          dict(mang='Khu công nghiệp và bất động sản', doanh_thu=1262, lai_gop=534, bien=42.3, tang=8.4),
          dict(mang='Hạ tầng tiện ích', doanh_thu=266, lai_gop=89, bien=33.5, tang=44.7)])
A = ('antd1126',)
tc['can_doi'] = [F('Tổng tài sản', 83379, 'tỷ đồng', '30/09/2026', B, ghi='+13,4% so với đầu năm'),
                 F('Đầu tư vào công ty liên doanh, liên kết', 17831, 'tỷ đồng', '30/09/2026', A, 'trung_binh', '"Khoảng"; đầu năm khoảng 2.947 tỷ. Lớn nhất: Hạ tầng Hàng không Masterise khoảng 8.088 tỷ, FIH Việt Nam 3.325 tỷ, BĐS Citynest 1.729 tỷ, Viglacera Đông Triều 1.291 tỷ, BĐS Landora 736 tỷ'),
                 F('Tiền và tương đương tiền', 3774, 'tỷ đồng', '30/09/2026', A, 'trung_binh', '"Khoảng"; đầu năm khoảng 8.617 tỷ (−56%)'),
                 F('Nợ vay ngắn hạn', 16163, 'tỷ đồng', '30/09/2026', A, 'trung_binh', '"Khoảng"'),
                 F('Nợ vay dài hạn', 17263, 'tỷ đồng', '30/09/2026', A, 'trung_binh', '"Khoảng"'),
                 F('Tổng tài sản', 85749, 'tỷ đồng', '30/06/2026', ('bpl0726',), ghi='+16,5% so với đầu năm'),
                 F('Vốn chủ sở hữu', 33937, 'tỷ đồng', '31/03/2026', ('kqq1',)),
                 F('Nợ phải trả', 53078, 'tỷ đồng', '31/03/2026', ('kqq1',), ghi='Ngắn hạn 26.440; dài hạn 26.638'),
                 F('Vốn chủ sở hữu', 30174, 'tỷ đồng', '31/12/2025', ('abs0626', 'kbsv0226')),
                 F('Tổng tài sản', 73557, 'tỷ đồng', '31/12/2025', ('tbtc0126',))]
tc['tinh_ra'] = [dict(chi_tieu='LNST thuộc cổ đông công ty mẹ 9T/2026', cong_thuc='Q1 (246) + Q2 (539) + Q3 (246)', ket_qua=1031, don_vi='tỷ đồng', ky='9T/2026', tin_cay='trung_binh', nguon=['abs0626', 'tcbs0826', 'antd1126']),
                 dict(chi_tieu='Lợi nhuận trước thuế 9T so với kế hoạch năm', cong_thuc='3.931 / 3.615', ket_qua=108.7, don_vi='%', ky='9T/2026', tin_cay='cao', nguon=['bpl1026', 'bpl0426']),
                 dict(chi_tieu='Phần LNST thuộc cổ đông thiểu số Q3/2026', cong_thuc='882 − 246', ket_qua=636, don_vi='tỷ đồng', ky='Q3/2026', tin_cay='trung_binh', nguon=['antd1126'])]
h.d['hoat_dong'] = [F('LNTT GELEX Electric (hợp nhất)', 2718, 'tỷ đồng', '9T/2026', ('cafef_gee',), ghi='100,5% kế hoạch năm; LNTT thiết bị điện cốt lõi hơn 2.717 tỷ, +32%'),
                    F('Doanh thu GELEX Electric', 26293, 'tỷ đồng', '9T/2026', ('cafef_gee',), ghi='+44,2%'),
                    F('LNTT Hạ tầng GELEX (hợp nhất)', 1760, 'tỷ đồng', '9T/2026', ('bpl_gel',), ghi='+30%; LNST cổ đông mẹ GEL chỉ khoảng 73 tỷ, −83%'),
                    F('Nợ vay tài chính Hạ tầng GELEX', 22600, 'tỷ đồng', '30/09/2026', ('bpl_gel',), 'trung_binh', 'Số tròn')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Nợ vay tăng mạnh trong 2026 để rót vốn vào các dự án hạ tầng (sân bay Gia Bình, bất động sản, khu công nghiệp); chi phí lãi vay quý 3 tăng hơn 80%.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do báo chí thuật lại, và báo cáo công ty chứng khoán cho các kỳ trước.', nguon=['antd1126', 'tcbs0826', 'abs0626'],
        dong=[['Tổng nợ vay và thuê tài chính', '33.426 tỷ', ['antd1126'], 'trung_binh', False],
              ['Vay ngắn hạn', '16.163 tỷ', ['antd1126'], 'trung_binh', False],
              ['Vay dài hạn', '17.263 tỷ', ['antd1126'], 'trung_binh', False],
              ['Chi phí lãi vay Q3/2026', '588,6 tỷ (+82%)', ['antd1126', 'vnb1026'], 'cao', True],
              ['Nợ vay 30/06/2026', '35.321 tỷ (đầu năm 28.837 tỷ); vay ròng/vốn chủ 0,52 lần', ['tcbs0826'], 'cao', False],
              ['Nợ vay 31/03/2026', '35.498 tỷ (ngắn hạn 13.904; dài hạn 21.594); nợ vay/vốn chủ 1,05 lần', ['abs0626', 'kqq1'], 'cao', False],
              ['Nợ vay/vốn chủ cuối 2025', '0,96 lần (cuối 2024: 0,71)', ['bctn25', 'abs0626'], 'cao', False]],
        ghi='Năm 2025 và đầu 2026 có hai khoản vay hợp vốn quốc tế 79 triệu USD và 200 triệu USD (BCTN 2025).'),
    chu_thich_tp='Chưa có số dư trái phiếu đang lưu hành. Tháng 07/2026 UBCKNN xử phạt về công bố thông tin sử dụng vốn trái phiếu riêng lẻ các kỳ trước; GELEX cho biết các lô liên quan đã tất toán.', nguon_tp=['bpl_tp'],
    trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Chi phí lãi vay và đòn bẩy', noi_dung='Nợ vay khoảng 33.400 tỷ; chi phí lãi vay quý 3 tăng khoảng 82%. Báo cáo thường niên tự nêu lợi nhuận 2026 chịu áp lực từ lãi vay và chi phí vận hành dự án mới.', nguon=['antd1126', 'bctn25']),
                 dict(muc='Lợi nhuận cổ đông mẹ giảm', noi_dung='LNST cổ đông công ty mẹ quý 3 giảm khoảng 60% dù doanh thu tăng 42%, phần lớn lợi nhuận thuộc cổ đông thiểu số tại GEE, GEL.', nguon=['antd1126', 'vnb1026']),
                 dict(muc='Dòng tiền và tiền mặt', noi_dung='Tiền mặt giảm khoảng 56% trong 9 tháng do rót gần 15.000 tỷ vào công ty liên doanh, liên kết; dòng tiền kinh doanh quý 1 âm 2.857 tỷ.', nguon=['antd1126', 'abs0626']),
                 dict(muc='Giá nguyên liệu', noi_dung='Giá đồng, nhôm, thép, PVC biến động ảnh hưởng biên lợi nhuận thiết bị điện.', nguon=['kbsv0226', 'abs0626']),
                 dict(muc='Thuế quan và khu công nghiệp', noi_dung='Chính sách thuế quan của Mỹ có thể ảnh hưởng mảng khu công nghiệp của Viglacera; mảng kính còn khó khăn.', nguon=['bctn25', 'abs0626']),
                 dict(muc='Tuân thủ công bố thông tin', noi_dung='Bị UBCKNN xử phạt hành chính về công bố thông tin sử dụng vốn trái phiếu riêng lẻ (07/2026).', nguon=['bpl_tp'])]
for a in (('2025-10-01', 'Bà Đào Thị Lơ (mẹ ông Nguyễn Văn Tuấn) đăng ký mua thêm 12 triệu cổ phiếu GEX', 'von', ('vne1025',)),
          ('2026-01-30', 'Công bố KQKD 2025: doanh thu 39.519 tỷ, LNTT 4.636 tỷ, cao nhất lịch sử', 'ket_qua', ('tbtc0126',)),
          ('2026-04-01', 'ĐHĐCĐ 2026: kế hoạch doanh thu 44.712 tỷ, LNTT 3.615 tỷ; bầu HĐQT 2026–2031; ông Nguyễn Văn Tuấn làm Chủ tịch HĐQT', 'quan_tri', ('bpl0426', 'ndt_ct')),
          ('2026-04', 'Bổ nhiệm ông Lê Tuấn Anh làm Tổng Giám đốc', 'quan_tri', ('ndt_tgd',)),
          ('2026-05-06', 'Chốt quyền nhận cổ tức 25% và cổ phiếu thưởng 20%, vốn dự kiến lên 13.084 tỷ', 'von', ('ndt_ct2',)),
          ('2026-07-03', 'Phản hồi quyết định xử phạt của UBCKNN về công bố thông tin trái phiếu', 'quan_tri', ('bpl_tp',)),
          ('2026-07-30', 'KQKD 6 tháng: doanh thu 25.202 tỷ, LNTT 2.611 tỷ (72,2% kế hoạch)', 'ket_qua', ('bpl0726',)),
          ('2026-10-27', 'KQKD 9 tháng: doanh thu 39.158 tỷ, LNTT 3.931 tỷ, vượt kế hoạch năm', 'ket_qua', B)):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Lợi nhuận trước thuế năm 2025', cac_so=[('4.636 tỷ', 'Thời báo Tài chính 30/01/2026 (BCTC vừa công bố)', 'tbtc0126'), ('4.621 tỷ', 'Báo Pháp luật thuật lại ĐHĐCĐ 01/04/2026', 'bpl0426')], ket_luan='Có thể do chênh giữa BCTC quý 4 và BCTC kiểm toán; cần BCTC kiểm toán 2025 để xác nhận.'),
                    dict(chi_tieu='Doanh thu thuần năm 2025', cac_so=[('39.519 tỷ', 'Thời báo Tài chính', 'tbtc0126'), ('39.513 tỷ', 'Báo Pháp luật (ĐHĐCĐ)', 'bpl0426')], ket_luan='Chênh nhỏ, có thể do số kiểm toán; giữ cả hai.'),
                    dict(chi_tieu='Tỷ lệ sở hữu của ông Nguyễn Văn Tuấn', cac_so=[('23,63%', 'BCTN 2025, danh sách 24/02/2026', 'bctn25'), ('23,8%', 'KBSV 13/02/2026', 'kbsv0226')], ket_luan='Dùng số BCTN (nguồn doanh nghiệp, có ngày chốt).')]
h.d['chua_co'] = ['Danh sách cổ đông lớn sau đợt phát hành 45% (05/2026) và tỷ lệ Dragon Capital, VIX có ngày chốt.', 'Vốn chủ sở hữu và LNST cổ đông mẹ 9T/2026 từ BCTC (hiện là số tự cộng).', 'Dư nợ trái phiếu đang lưu hành.', 'Tỷ lệ GELEX Electric nắm tại CADIVI, THIBIDI, EMIC, HEM.', 'Kết quả theo mảng Q3/2026.']
h.save()

# TEN: CTCP Chứng khoán Thành phố Hồ Chí Minh
# NGANH: Chứng khoán
# ---------- HCM
h = Ho('HCM', 'CTCP Chứng khoán Thành phố Hồ Chí Minh', 'hsc.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnf1026', 'VietnamFinance — Lợi nhuận quý III suy giảm, HSC còn cách xa mục tiêu năm 2026', '21/10/2026', 'https://vietnamfinance.vn/loi-nhuan-quy-iii-lao-doc-hsc-con-cach-xa-muc-tieu-nam-2026-d152364.html')
h.src('bpl1026', 'Báo Pháp luật — Chứng khoán HSC (HCM) giảm lãi quý 3, mảng cho vay ký quỹ giữ vai trò chủ lực', '21/10/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-hsc-hcm-giam-lai-quy-3-mang-cho-vay-ky-quy-giu-vai-tro-chu-luc.html')
h.src('bpl1126', 'Báo Pháp luật — Chứng khoán HSC (HCM) đổ thêm 2.700 tỷ vào cho vay margin, lợi nhuận quý 3 giảm sâu', '06/11/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-hsc-hcm-do-them-2-700-ty-dong-vao-cho-vay-margin-loi-nhuan-quy-3-bat-ngo-giam-sau.html')
h.src('cafef1126', 'CafeF — HSC đã giải ngân xong gần 2.700 tỷ huy động từ cổ phiếu', '06/11/2026', 'https://cafef.vn/hsc-da-giai-ngan-xong-gan-2700-ty-dong-huy-dong-tu-co-phieu-188261106154804445.chn')
h.src('bpl0826', 'Báo Pháp luật — Chứng khoán HSC (HCM) lãi bán niên tăng 35%, Tổng Giám đốc nhận lương 800 triệu mỗi tháng', '18/08/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-hsc-hcm-lai-ban-nien-tang-35-tong-giam-doc-nhan-luong-800-trieu-dong-moi-thang.html')
h.src('bpl0726', 'Báo Pháp luật — Lãi sau thuế quý II/2026 tăng 40%, Chứng khoán HSC (HCM) đẩy mạnh rót vốn vào cổ phiếu FPT', '21/07/2026', 'https://doanhnhan.baophapluat.vn/lai-sau-thue-quy-ii-2026-tang-40-chung-khoan-hsc-hcm-day-manh-rot-von-vao-co-phieu-fpt.html')
h.src('tttc0426', 'Thị trường Tài chính Tiền tệ — Quý I, HSC báo lãi 363 tỷ đồng, tăng 28% so với cùng kỳ', '20/04/2026', 'https://thitruongtaichinhtiente.vn/quy-i-hsc-bao-lai-363-ty-dong-tang-28-so-voi-cung-ky-nam-2025-82288.html')
h.src('hsc0426', 'HSC — HSC tổ chức thành công Đại hội cổ đông năm 2026', '23/04/2026', 'https://www.hsc.com.vn/en/hsc-to-chuc-thanh-cong-dai-hoi-co-dong-nam-2026', 'Doanh nghiệp tự công bố')
h.src('bpl0426', 'Báo Pháp luật — Chứng khoán HSC (HCM) chốt mục tiêu lãi 2.302 tỷ, tăng vốn và lập công ty con tại VIFC-HCMC', '04/04/2026', 'https://doanhnhan.baophapluat.vn/chung-khoan-hsc-hcm-chot-muc-tieu-lai-2-302-ty-dong-don-luc-tang-von-va-lap-cong-ty-con-tai-vifc-hcmc.html')
h.src('bctn25', 'HSC — Báo cáo thường niên năm 2025 (bản lưu Vietstock)', '03/04/2026', 'https://static2.vietstock.vn/vietstock/2026/4/3/20260403___hcm___bao_cao_thuong_nien_nam_2025.pdf', 'Doanh nghiệp tự công bố')
h.src('ma0626', 'Mekong ASEAN — Chuyển dịch sở hữu tại Chứng khoán HSC', '03/06/2026', 'https://mekongasean.vn/chuyen-dich-so-huu-tai-chung-khoan-hsc-55883.html')
h.src('vnb0626', 'VnBusiness — 224 triệu cổ phiếu HCM sang tay, dấu hiệu tái cơ cấu cổ đông trước đợt tăng vốn lớn?', '04/06/2026', 'https://vnbusiness.vn/224-trieu-co-phieu-hcm-sang-tay-dau-hieu-tai-co-cau-co-dong-truoc-dot-tang-von-lon.html')
h.src('sb0826', 'Stockbiz (theo Nhịp sống thị trường) — Dragon Capital dự chi hơn 850 tỷ mua thêm 85 triệu cổ phiếu HCM', '18/08/2026', 'https://stockbiz.vn/tin-tuc/hcm-dragon-capital-du-chi-hon-850-ty-dong-mua-them-85-trieu-co-phieu-hcm/41473390', 'Tổng hợp thị trường')
h.src('vne0826', 'VnEconomy — HFIC dự chi 304 tỷ mua cổ phiếu của HCM', '13/08/2026', 'https://vneconomy.vn/hifc-du-chi-304-ty-mua-co-phieu-esop-cua-hcm.htm')
h.src('dnse0926', 'DNSE (tổng hợp) — HSC hé lộ 9 nhà đầu tư trong đợt chào bán 200 triệu cổ phiếu riêng lẻ', '24/09/2026', 'https://www.dnse.com.vn/senses/tin-tuc/hsc-he-lo-9-nha-dau-tu-trong-dot-chao-ban-200-trieu-co-phieu-rieng-le-35287166', 'Tổng hợp thị trường')
h.src('dnse0926b', 'DNSE (tổng hợp) — Chứng khoán HSC huy động thêm 4.600 tỷ cho vay margin, ông Trần Quí Thanh góp 920 tỷ', '27/09/2026', 'https://www.dnse.com.vn/senses/tin-tuc/chung-khoan-hsc-huy-dong-them-4600-ty-cho-vay-margin-ong-tran-qui-thanh-gop-920-ty-35287317', 'Tổng hợp thị trường')
h.src('vt0926', 'VietTimes — Ông Trần Quí Thanh xuất hiện tại Chứng khoán HSC, dự kiến chi 920 tỷ mua cổ phiếu', '26/09/2026', 'https://viettimes.vn/ong-tran-qui-thanh-xuat-hien-tai-chung-khoan-hsc-du-kien-chi-920-ty-mua-co-phieu-post206289.html')
h.src('dnse1025', 'DNSE (tổng hợp) — Biến động cơ cấu cổ đông tại HSC sau đợt chào bán cổ phiếu', '04/10/2025', 'https://www.dnse.com.vn/senses/tin-tuc/bien-dong-co-cau-co-dong-tai-hsc-sau-dot-chao-ban-co-phieu-35137900', 'Tổng hợp thị trường')
h.src('tbtc1026', 'Thời báo Tài chính — Thị phần môi giới quý III: VPS giữ ngôi đầu, SSI và TCBS bám sát', '05/10/2026', 'https://thoibaotaichinhvietnam.vn/thi-phan-moi-gioi-quy-iii-vps-giu-ngoi-dau-ssi-va-tcbs-bam-sat-204889.html')

h.d['gioi_thieu'] = 'Một trong những công ty chứng khoán lâu đời nhất Việt Nam, đứng thứ 5 thị phần môi giới HOSE quý III/2026. Dragon Capital Markets Limited (cổ đông chiến lược) nắm khoảng 31,5% và HFIC (cổ đông Nhà nước của TP.HCM) khoảng 11%. Năm 2026 công ty tăng vốn mạnh để mở rộng cho vay ký quỹ, mảng đang tạo phần lớn doanh thu.'
h.ent('hcm', 'CTCP Chứng khoán Thành phố Hồ Chí Minh', 'cong_ty', ma='HCM', san='HOSE', nganh='Chứng khoán', ngan='HSC', trungtam=True, mo_ta='Vốn điều lệ 13.729 tỷ đồng (09/2026, sau chào bán 270 triệu cổ phiếu cho cổ đông và ESOP); cuối 2025 là 10.808 tỷ.')
h.ent('dcm', 'Dragon Capital Markets Limited', 'holding', ngan='Dragon Capital Markets', nuoc_ngoai=True, mo_ta='Thành viên nhóm Dragon Capital; cổ đông chiến lược có người đại diện trong HĐQT.')
h.ent('hfic', 'Công ty Đầu tư Tài chính Nhà nước TP.HCM (HFIC)', 'nha_nuoc', ngan='HFIC', mo_ta='Cổ đông Nhà nước có người đại diện trong HĐQT.')
h.ent('jny', 'Johan Nyvene', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('lam', 'Lê Anh Minh', 'ca_nhan', vai='Phó Chủ tịch HĐQT')
h.ent('thg', 'Trịnh Hoài Giang', 'ca_nhan', vai='Tổng Giám đốc')
h.rel('dcm', 'hcm', 'so_huu', 31.48, '25/03/2026', ('ma0626', 'vnb0626'), ghi='Hơn 340,2 triệu cổ phiếu theo danh sách chốt 25/03/2026. Đăng ký mua thêm khoảng 85 triệu cổ phiếu quyền mua 09/2026, dự kiến giữ 31,51% (Stockbiz 18/08/2026).')
h.rel('hfic', 'hcm', 'so_huu', 11.25, '25/03/2026', ('ma0626', 'vnb0626', 'vne0826', 'dnse0926'), ghi='121,6 triệu cổ phiếu; trước đợt chào bán 10/2025 là 16,88%. Đăng ký mua 30,4 triệu cổ phiếu quyền mua 2026 (≈152 triệu cp) và 23 triệu cổ phiếu riêng lẻ, dự kiến nắm 11,13% sau đợt riêng lẻ.')
h.rel('thg', 'hcm', 'so_huu', 0.56, '06/2026', ('bpl0826',), ghi='6 triệu cổ phiếu sở hữu trực tiếp.')
h.rel('jny', 'hcm', 'so_huu', 0.27, '06/2026', ('bpl0826',), 'trung_binh', 'Khoảng 2,9 triệu cổ phiếu.')
h.rel('jny', 'hcm', 'lanh_dao', ngay='04/2026', src=('ma0626', 'bctn25'), chuc='Chủ tịch HĐQT', ghi='Giữ chức từ 2021; HĐQT nhiệm kỳ 2026–2030 bầu tại ĐHĐCĐ 23/04/2026.')
h.rel('lam', 'hcm', 'lanh_dao', ngay='2025', src=('bctn25',), chuc='Phó Chủ tịch HĐQT', ghi='Theo báo cáo thường niên 2025; chưa có xác nhận chức danh trong nhiệm kỳ 2026–2030.')
h.rel('thg', 'hcm', 'lanh_dao', ngay='10/01/2025', src=('bctn25', 'hsc0426'), chuc='Tổng Giám đốc', ghi='Tái bổ nhiệm 10/01/2025.')
h.d['kiem_soat'] = dict(nhom=['dcm', 'hfic'], ten_nhom='Dragon Capital Markets và HFIC', chu_thich_co_dong='Danh sách chốt 25/03/2026.', nguon_co_dong=['ma0626', 'vnb0626'],
    ghi_chu='Hai cổ đông lớn cộng lại khoảng 42,7%. Đây là hai bên độc lập (cổ đông chiến lược nước ngoài và cổ đông Nhà nước), cùng có người đại diện trong HĐQT; nguồn không nêu thỏa thuận chung.', nguon=['bctn25'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu hoạt động', 3945.4, 'tỷ đồng', '9T/2026', ('bpl1126',), 'trung_binh', '"Gần 3.945,4 tỷ", +5,6%'),
               F('Lợi nhuận trước thuế', 1075, 'tỷ đồng', '9T/2026', ('vnf1026',), 'trung_binh', '"Khoảng", +4,6%; 46,7% kế hoạch'),
               F('Dư nợ cho vay ký quỹ', 29170, 'tỷ đồng', '30/09/2026', ('vnf1026', 'bpl1026'), 'trung_binh', '"Khoảng"; 67,8% tổng tài sản'),
               F('Thị phần môi giới HOSE', 6.1, '%', 'Q3/2026', ('tbtc1026',), ghi='Hạng 5')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=363, nguon=['tttc0426'], ghi='+28%'),
             dict(ky='Q2/2026', gia_tri=341, nguon=['bpl0826', 'tttc0426'], cach_tinh='= 6T (704) − Q1 (363)', tin_cay='trung_binh'),
             dict(ky='Q3/2026', gia_tri=371, nguon=['vnf1026'], ghi='−32,5%')]
tc['kqkd'] = [F('Doanh thu hoạt động', 1243.6, 'tỷ đồng', 'Q3/2026', ('bpl1126',), 'trung_binh', '"Gần 1.243,6 tỷ", −25,3%'),
              F('Lợi nhuận trước thuế', 371, 'tỷ đồng', 'Q3/2026', ('vnf1026',), ghi='−32,5%'),
              F('Lợi nhuận sau thuế', 297.2, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'bpl1026', 'vnf1026'), ghi='−32,5%; +9% so với Q2'),
              F('Doanh thu cho vay và phải thu', 757.7, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'vnf1026'), 'trung_binh', '+18,1%'),
              F('Chi phí đi vay', 508.1, 'tỷ đồng', 'Q3/2026', ('bpl1126', 'vnf1026'), ghi='Cùng kỳ ≈391,3 tỷ; +30%'),
              F('Doanh thu môi giới', 152, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), ghi='−70% (cùng kỳ 507 tỷ); lãi thuần môi giới ≈6,7 tỷ'),
              F('Lãi thuần tự doanh', 58, 'tỷ đồng', 'Q3/2026', ('bpl1026', 'bpl1126'), 'trung_binh', '−12%'),
              F('Lợi nhuận sau thuế', 861.1, 'tỷ đồng', '9T/2026', ('bpl1126', 'bpl1026', 'vnf1026'), ghi='Xấp xỉ cùng kỳ; 46,8% kế hoạch LNST'),
              F('Doanh thu cho vay', 2289, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+38%'),
              F('Lãi từ tài sản FVTPL', 746, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='−21%'),
              F('Doanh thu môi giới', 673, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='−26%'),
              F('Lợi nhuận trước thuế', 704, 'tỷ đồng', '6T/2026', ('bpl0826',), ghi='+35%; LNST 564 tỷ'),
              F('Doanh thu hoạt động', 1280, 'tỷ đồng', 'Q1/2026', ('tttc0426',), ghi='+48%'),
              F('Kế hoạch lợi nhuận trước thuế', 2302, 'tỷ đồng', 'Năm 2026', ('hsc0426', 'bpl0426'), ghi='+56%; doanh thu kế hoạch 6.570 tỷ (+50%); LNST kế hoạch 1.841 tỷ'),
              F('Lợi nhuận trước thuế', 1474, 'tỷ đồng', 'Năm 2025', ('bpl0426',), ghi='+14%; doanh thu 4.366 tỷ')]
tc['can_doi'] = [F('Tổng tài sản', 43044.4, 'tỷ đồng', '30/09/2026', ('bpl1126', 'vnf1026'), ghi='−7,4% từ đầu năm'),
                 F('Vốn chủ sở hữu', 14505, 'tỷ đồng', '30/09/2026', ('vnf1026',), 'trung_binh', 'Gần như không đổi; gần 2.919 tỷ tiền mua cổ phiếu chào bán còn ghi ở phải trả khác', cach='Khớp với tổng tài sản − nợ phải trả = 43.044,4 − 28.539,3 = 14.505,1'),
                 F('Nợ phải trả', 28539.3, 'tỷ đồng', '30/09/2026', ('bpl1126', 'vnf1026'), ghi='−10,7%'),
                 F('Tài sản FVTPL', 9363, 'tỷ đồng', '30/09/2026', ('vnf1026', 'bpl1026'), ghi='Cuối 2025 ≈13.766 tỷ; trong đó trái phiếu 8.162 tỷ'),
                 F('Tiền và tương đương tiền', 2134, 'tỷ đồng', '30/09/2026', ('vnf1026', 'bpl1026'), ghi='Cuối 2025: 1.329 tỷ'),
                 F('Đầu tư nắm giữ đến ngày đáo hạn', 2058, 'tỷ đồng', '30/09/2026', ('vnf1026',), 'trung_binh', 'Chủ yếu tiền gửi có kỳ hạn'),
                 F('Vốn điều lệ', 13729, 'tỷ đồng', '09/2026', ('dnse0926b',), ghi='Trước đợt riêng lẻ 200 triệu cp; cuối 2025: 10.808 tỷ'),
                 F('Tổng tài sản', 40467, 'tỷ đồng', '31/03/2026', ('tttc0426',), ghi='Vốn chủ sở hữu 14.402 tỷ')]
h.d['no_vay'] = dict(chu_thich='Nợ vay chủ yếu là vay ngắn hạn để tài trợ cho vay ký quỹ; các nguồn đã đọc không nêu trái phiếu do HSC phát hành.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo báo chí dẫn BCTC quý III/2026.', nguon=['bpl1026', 'vnf1026'],
                dong=[['Vay ngắn hạn', '22.456 tỷ', ['bpl1026', 'vnf1026']],
                      ['Vay ngắn hạn 30/06/2026', 'Khoảng 26.000 tỷ (cuối 2025 khoảng 30.000 tỷ)', ['bpl0726'], 'trung_binh'],
                      ['Tổng nợ phải trả', '28.539,3 tỷ', ['bpl1126', 'vnf1026']]]),
    trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Môi giới gần như hòa vốn', noi_dung='Doanh thu môi giới quý III giảm khoảng 70% theo thanh khoản thị trường, chi phí nghiệp vụ giảm chậm hơn; lãi thuần môi giới chỉ còn khoảng 7 tỷ.', nguon=['vnf1026', 'bpl1026']),
                 dict(muc='Chi phí vốn tăng', noi_dung='Chi phí đi vay quý III tăng 30% lên khoảng 508 tỷ, nhanh hơn mức tăng 18% của doanh thu cho vay, thu hẹp chênh lệch lãi.', nguon=['vnf1026', 'bpl1126']),
                 dict(muc='Tập trung vào cho vay ký quỹ', noi_dung='Dư nợ ký quỹ khoảng 29.170 tỷ, bằng 67,8% tổng tài sản.', nguon=['vnf1026']),
                 dict(muc='Áp lực kế hoạch năm', noi_dung='Sau 9 tháng mới đạt khoảng 46,7% kế hoạch LNTT; quý IV cần khoảng 1.227 tỷ, gấp hơn 3,3 lần quý III.', nguon=['vnf1026'])]
for a in (('2025-09-30', 'Kết thúc chào bán cho cổ đông, phân phối gần 360 triệu cổ phiếu; HFIC không mua, tỷ lệ giảm từ 16,88% xuống 11,25%', 'von', ('dnse1025',)),
          ('2026-03-25', 'Chốt danh sách cổ đông: Dragon Capital Markets 31,48%, HFIC 11,25%', 'co_dong', ('ma0626',)),
          ('2026-04-20', 'KQKD quý I: LNTT 363 tỷ, +28%', 'ket_qua', ('tttc0426',)),
          ('2026-04-23', 'ĐHĐCĐ 2026: kế hoạch LNTT 2.302 tỷ, tăng vốn khoảng 5.000 tỷ, bầu HĐQT 2026–2030, lập công ty con 100% vốn (dự kiến 800 tỷ) tại Trung tâm tài chính quốc tế TP.HCM', 'quan_tri', ('hsc0426', 'bpl0426')),
          ('2026-06-03', 'Gần 21 triệu cổ phiếu sang tay qua thỏa thuận; từ đầu quý II khoảng 224 triệu cổ phiếu (≈20,7% vốn) được thỏa thuận', 'co_dong', ('ma0626', 'vnb0626')),
          ('2026-07-17', 'Chốt danh sách quyền mua cổ phiếu tỷ lệ 4:1, giá 10.000 đồng', 'von', ('sb0826',)),
          ('2026-09-22', 'Hoàn tất bán gần 270 triệu cổ phiếu cho cổ đông, thu ròng khoảng 2.699,8 tỷ; HĐQT duyệt chào bán riêng lẻ 200 triệu cổ phiếu giá 23.000 đồng cho 9 nhà đầu tư', 'von', ('bpl1126', 'vt0926', 'dnse0926')),
          ('2026-10-21', 'KQKD 9 tháng: LNTT khoảng 1.075 tỷ, quý III giảm 32,5%', 'ket_qua', ('vnf1026', 'bpl1026')),
          ('2026-11-06', 'Báo cáo đã giải ngân xong tiền chào bán vào cho vay ký quỹ (30/09–30/10/2026)', 'von', ('cafef1126', 'bpl1126'))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tăng trưởng LNST quý II/2026', cac_so=[('hơn 40%', 'Báo Pháp luật 21/07/2026', 'bpl0726'), ('42%', 'Báo Pháp luật 18/08/2026', 'bpl0826')], ket_luan='Cùng số LNST 273 tỷ; khác cách làm tròn. Dùng 42% là số cụ thể hơn.'),
                    dict(chi_tieu='Kế hoạch doanh thu 2026', cac_so=[('6.570 tỷ', 'HSC (thông cáo ĐHĐCĐ)', 'hsc0426'), ('6.567 tỷ', 'Báo Pháp luật (tài liệu trước ĐHĐCĐ)', 'bpl0426')], ket_luan='Chênh do làm tròn; dùng số của HSC.')]
h.d['chua_co'] = ['Kết quả đợt chào bán riêng lẻ 200 triệu cổ phiếu (HFIC, ông Trần Quí Thanh và 7 cá nhân khác) và vốn điều lệ sau đợt này.', 'Danh sách cổ đông lớn sau các đợt phát hành 09/2026 (tỷ lệ chính thức của Dragon Capital Markets, HFIC).', 'Danh sách HĐQT nhiệm kỳ 2026–2030.', 'Tên và tình trạng thành lập công ty con tại Trung tâm tài chính quốc tế TP.HCM.', 'LNTT riêng quý II/2026 do công ty công bố (hiện là số tự tính).', 'Lưu chuyển tiền tệ 9T/2026.']
h.save()

# TEN: CTCP Tập đoàn Đầu tư Địa ốc No Va
# NGANH: Bất động sản
# ---------- NVL
h = Ho('NVL', 'CTCP Tập đoàn Đầu tư Địa ốc No Va', 'novaland.json', phien_ban='2026-12-22'); F = Ho.F
h.src('vnb1126', 'VnBusiness — Novaland còn hơn 72.400 tỷ đồng dư nợ vay tài chính, ai là chủ nợ lớn nhất?', '02/11/2026', 'https://vnbusiness.vn/novaland-con-hon-72400-ty-dong-du-no-vay-tai-chinh-ai-la-chu-no-lon-nhat.html')
h.src('vnf1126', 'VietnamFinance — Novaland từ lỗ nghìn tỷ sang lãi nghìn tỷ, vẫn còn hơn 5.200 tỷ đồng lãi vay quá hạn', '03/11/2026', 'https://vietnamfinance.vn/novaland-tu-lo-nghin-ty-sang-lai-nghin-ty-van-con-hon-5200-ty-dong-lai-vay-qua-han-d153119.html')
h.src('tttc1026', 'Thị trường Tài chính Tiền tệ — Novaland công bố kết quả kinh doanh quý III/2026', '30/10/2026', 'https://thitruongtaichinhtiente.vn/novaland-cong-bo-ket-qua-kinh-doanh-quy-iii-2026-86703.html')
h.src('24h1126', '24HMoney — Novaland (NVL) đang xoay xở thế nào với gần 15.000 tỷ đồng nợ quá hạn?', '11/11/2026', 'https://24hmoney.vn/news/novaland-nvl-dang-xoay-xo-the-nao-voi-gan-15-000-ty-dong-no-qua-han-c1a2857014.html', 'Tổng hợp thị trường')
h.src('24h1026', '24HMoney — NVL báo tin vui: lãi 9 tháng vượt 155% kế hoạch', '31/10/2026', 'https://24hmoney.vn/news/nvl-bao-tin-vui-lai-9-thang-vuot-155-ke-hoach-c1a2852481.html', 'Tổng hợp thị trường')
h.src('cafef1126', 'CafeF — Novaland phát thông báo nóng (gia hạn chào bán, chuyển đổi trái phiếu quốc tế)', '21/11/2026', 'https://cafef.vn/novaland-phat-thong-bao-nong-188261120230501543.chn')
h.src('bpl_cd', 'Báo Pháp luật — Novaland (NVL) phát hành cổ phiếu cao gấp 3,4 lần thị giá để chuyển đổi trái phiếu quốc tế, gia hạn đợt chào bán', '21/11/2026', 'https://doanhnhan.baophapluat.vn/novaland-nvl-phat-hanh-co-phieu-cao-gap-3-4-lan-thi-gia-de-chuyen-doi-trai-phieu-quoc-te-gia-han-dot-chao-ban-hon-800-trieu-co-phieu.html')
h.src('vt1126', 'VietTimes — Những chủ nợ của Novaland', '06/11/2026', 'https://viettimes.vn/nhung-chu-no-cua-novaland-post208021.html')
h.src('vt0926', 'VietTimes — Bức tranh tài chính của công ty con mà Novaland muốn giải cứu', '29/09/2026', 'https://viettimes.vn/buc-tranh-tai-chinh-cua-cong-ty-con-ma-novaland-muon-giai-cuu-post206412.html')
h.src('nqs0926', 'Người Quan sát — Chủ đầu tư dự án Saigon Royal Residence chậm trả trái phiếu hơn 900 tỷ đồng', '20/09/2026', 'https://nguoiquansat.vn/chu-dau-tu-du-an-saigon-royal-residence-ben-van-don-cham-tra-trai-phieu-hon-900-ty-dong-317409.html')
h.src('cafef0926', 'CafeF — Novaland bất ngờ được "giải cứu" đúng ngày quan trọng', '30/09/2026', 'https://cafef.vn/novaland-bat-ngo-duoc-giai-cuu-dung-ngay-quan-trong-188260930093253651.chn')
h.src('bpl0726', 'Báo Pháp luật — Lãi ròng Novaland (NVL) đạt gần 970 tỷ đồng trong quý II', '31/07/2026', 'https://doanhnhan.baophapluat.vn/lai-rong-novaland-nvl-dat-gan-970-ty-dong-trong-quy-ii-nho-suc-keo-tu-doanh-thu-tai-chinh.html')
h.src('bpl0707', 'Báo Pháp luật — Cổ đông Novaland (NVL) thông qua phương án phát hành 1,7 tỷ cổ phiếu, ưu tiên thanh toán nợ', '07/07/2026', 'https://doanhnhan.baophapluat.vn/co-dong-novaland-nvl-thong-qua-phuong-an-phat-hanh-1-7-ty-co-phieu-uu-tien-thanh-toan-no.html')
h.src('bpl0426', 'Báo Pháp luật — ĐHĐCĐ Novaland 2026: tân Chủ tịch Bùi Cao Nhật Quân nhậm chức, chốt bán 800 triệu cổ phiếu', '23/04/2026', 'https://doanhnhan.baophapluat.vn/dhdcd-novaland-nvl-2026-tan-chu-tich-bui-cao-nhat-quan-nham-chuc-chot-ban-800-trieu-co-phieu-va-don-luc-ban-giao-2-600-can-nha.html')
h.src('bdt0426', 'Báo Đầu tư — Novaland đặt mục tiêu năm nay lãi 1.852 tỷ đồng', '03/04/2026', 'https://baodautu.vn/novaland-dat-muc-tieu-nam-nay-lai-1852-ty-dong-d559449.html')
h.src('ndt0326', 'Nhà đầu tư — Chuyển động khối nợ vay hàng tỷ USD của Novaland (BCTC kiểm toán 2025)', '26/03/2026', 'https://nhadautu.vn/chuyen-dong-khoi-no-vay-hang-ty-usd-cua-novaland-d103823.html')
h.src('bpl1126', 'Báo Pháp luật — Novaland (NVL) tái cơ cấu sở hữu, tổ chức liên quan Chủ tịch gom mạnh 7 triệu cổ phiếu', '11/11/2026', 'https://doanhnhan.baophapluat.vn/novaland-nvl-tai-co-cau-so-huu-to-chuc-lien-quan-chu-tich-gom-manh-7-trieu-co-phieu.html')
h.src('nqs1126', 'Người Quan sát — Novaland: hơn 32,5 triệu cổ phiếu NVL đổi chủ, loạt giao dịch của lãnh đạo và người liên quan', '17/11/2026', 'https://nguoiquansat.vn/novaland-hon-32-5-trieu-co-phieu-nvl-doi-chu-loat-giao-dich-dang-chu-y-tu-lanh-dao-va-nguoi-lien-quan-328674.html')
h.src('vnb1026', 'VnBusiness — Gia đình ông Bùi Thành Nhơn về sát ngưỡng mất quyền phủ quyết tại Novaland', '13/10/2026', 'https://vnbusiness.vn/gia-dinh-ong-bui-thanh-nhon-ve-sat-nguong-mat-quyen-phu-quyet-tai-novaland.html')
h.src('kt0326', 'Kinh tế Chứng khoán — Áp lực margin chưa dứt, Novagroup bị bán giải chấp cổ phiếu NVL', '25/03/2026', 'https://kinhtechungkhoan.vn/ap-luc-margin-chua-dut-novagroup-bi-ban-giai-chap-co-phieu-nvl-1436327.html')
h.src('dnhn1124', 'Doanh nghiệp và Hội nhập — Novaland bổ nhiệm ông Dương Văn Bắc làm Tổng Giám đốc', '01/11/2024', 'https://doanhnghiephoinhap.vn/novaland-bo-nhiem-ong-duong-van-bac-lam-tong-giam-doc-86733.html')

h.d['gioi_thieu'] = 'Tập đoàn bất động sản tư nhân lớn tại TP.HCM, chủ các dự án Aqua City, NovaWorld Phan Thiet, NovaWorld Ho Tram, The Grand Manhattan. Gia đình nhà sáng lập Bùi Thành Nhơn cùng NovaGroup và Diamond Properties nắm khoảng 40% vốn. Đang tái cấu trúc khoảng 72.400 tỷ đồng nợ vay, trong đó gần 15.000 tỷ nợ gốc quá hạn; năm 2026 có lãi trở lại nhờ bàn giao dự án và thu nhập tài chính.'
h.ent('nvl', 'CTCP Tập đoàn Đầu tư Địa ốc No Va', 'holding', ma='NVL', san='HOSE', nganh='Bất động sản', ngan='Novaland', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 24.065,8 tỷ đồng, hơn 2,406 tỷ cổ phiếu sau đợt chuyển đổi trái phiếu quốc tế 11/2026.')
h.ent('novagroup', 'CTCP NovaGroup', 'holding', ngan='NovaGroup', mo_ta='Cổ đông lớn nhất, liên quan gia đình Chủ tịch.')
h.ent('diamond', 'CTCP Diamond Properties', 'holding', ngan='Diamond Properties', mo_ta='Ông Bùi Cao Nhật Quân là thành viên HĐQT.')
h.ent('btn', 'Bùi Thành Nhơn', 'ca_nhan', vai='Nhà sáng lập; Chủ tịch Ủy ban Chiến lược – ESG')
h.ent('bcnq', 'Bùi Cao Nhật Quân', 'ca_nhan', vai='Chủ tịch HĐQT (từ 04/2026)')
h.ent('ctns', 'Cao Thị Ngọc Sương', 'ca_nhan', vai='Cổ đông, mẹ Chủ tịch HĐQT')
h.ent('bcnqy', 'Bùi Cao Ngọc Quỳnh', 'ca_nhan', vai='Cổ đông, em gái Chủ tịch HĐQT', an_vai=True)
h.ent('dvb', 'Dương Văn Bắc', 'ca_nhan', vai='Tổng Giám đốc, thành viên HĐQT')
h.ent('ntd', 'Công ty TNHH No Va Thảo Điền', 'cong_ty', ngan='No Va Thảo Điền')
h.ent('nsr', 'Công ty TNHH Đầu tư Địa ốc Nova Saigon Royal', 'cong_ty', ngan='Nova Saigon Royal', mo_ta='Chủ đầu tư Saigon Royal Residence (34–35 Bến Vân Đồn).')

h.rel('novagroup', 'nvl', 'so_huu', 21.92, '30/10/2026', ('bpl1126',), ghi='Sau khi bị bán giải chấp 780.000 cp; đăng ký bán thêm 3,1 triệu cp đến 04/12/2026, còn hơn 524 triệu cp (gần 21,8%) nếu xong (Người Quan sát 17/11 ghi đã bán hơn 3,1 triệu cp ngày 5–6/11).')
h.rel('diamond', 'nvl', 'so_huu', 7.71, '30/10/2026', ('bpl1126', 'vnb1026'), ghi='Mua thỏa thuận 7 triệu cp, từ 178,44 lên 185,44 triệu cp.')
h.rel('ctns', 'nvl', 'so_huu', 2.15, '11/11/2026', ('bpl1126', 'nqs1126'), 'trung_binh', 'Hơn 51,8 triệu cp; sau đó bán gần 5,94 triệu trong 6,3 triệu cp đăng ký, ước còn khoảng 1,9%.')
h.rel('bcnqy', 'nvl', 'so_huu', 1.5, '17/11/2026', ('nqs1126',), 'trung_binh', 'Mua gần 27,72 triệu cp, từ 8,31 lên 36,03 triệu cp ("khoảng 1,5%").')
h.rel('dvb', 'nvl', 'so_huu', 0.215, '03/11/2026', ('bpl1126', 'nqs1126'), ghi='Bán hơn 10,6 triệu cp ngày 2–3/11/2026, còn gần 5,2 triệu cp.')
h.rel('bcnq', 'nvl', 'lanh_dao', ngay='23/04/2026', src=('bpl0426',), chuc='Chủ tịch HĐQT nhiệm kỳ 2026–2031')
h.rel('btn', 'nvl', 'lanh_dao', ngay='23/04/2026', src=('bpl0426',), chuc='Chủ tịch Ủy ban Chiến lược – ESG (thôi Chủ tịch HĐQT)')
h.rel('dvb', 'nvl', 'lanh_dao', ngay='11/2026', src=('dnhn1124', 'bpl1126'), chuc='Tổng Giám đốc (từ 11/2024), thành viên HĐQT')
h.rel('bcnq', 'diamond', 'lanh_dao', ngay='10/2026', src=('vnb1026', 'bpl1126'), chuc='Thành viên HĐQT')
h.rel('ctns', 'bcnq', 'gia_dinh', ngay='11/2026', src=('bpl1126',), tin='trung_binh', ghi='Mẹ – con, theo báo chí.')
h.rel('btn', 'bcnqy', 'gia_dinh', ngay='11/2026', src=('nqs1126',), tin='trung_binh', ghi='Cha – con gái, theo báo chí.')
h.rel('bcnq', 'bcnqy', 'gia_dinh', ngay='11/2026', src=('nqs1126',), tin='trung_binh', ghi='Anh – em gái, theo báo chí.')
h.rel('nvl', 'ntd', 'so_huu', 99.99, '09/2026', ('vt0926',), ghi='Dự kiến góp thêm 1.137 tỷ từ đợt chào bán để xử lý nợ quá hạn.')
h.rel('nvl', 'nsr', 'so_huu', None, '09/2026', ('nqs0926', 'cafef0926'), 'trung_binh', 'Công ty con; nguồn chưa nêu tỷ lệ. Dự kiến góp thêm hơn 916 tỷ từ đợt chào bán.')
h.d['kiem_soat'] = dict(nhom=['novagroup', 'diamond', 'ctns', 'bcnqy'], ten_nhom='Gia đình ông Bùi Thành Nhơn và tổ chức liên quan',
    chu_thich_co_dong='Tỷ lệ theo các báo cáo giao dịch cổ đông lớn, nội bộ từ 30/10 đến 17/11/2026.', nguon_co_dong=['bpl1126', 'nqs1126'],
    ghi_chu='VnBusiness (13/10/2026) ghi cả nhóm gia đình nắm khoảng 39,75%, sát ngưỡng 36% (quyền phủ quyết). Bốn cổ đông liệt kê cộng lại khoảng 33,3%; phần chênh là sở hữu trực tiếp của ông Nhơn, ông Quân và người liên quan khác mà nguồn không nêu riêng. Tỷ lệ sẽ thay đổi sau đợt chào bán 800,7 triệu cp (hạn nộp tiền 28/12/2026).', nguon=['vnb1026'])

tc = h.d['tai_chinh']
V = ('vnf1126',)
tc['chinh'] = [F('Doanh thu thuần hợp nhất', 10215, 'tỷ đồng', '9T/2026', ('vnf1126', '24h1026', 'cafef1126'), 'trung_binh', '"Hơn 10.215 tỷ"; tăng gần 90%'),
               F('Lợi nhuận sau thuế hợp nhất', 2874, 'tỷ đồng', '9T/2026', ('vnf1126', '24h1126', 'cafef1126'), 'trung_binh', '"Gần 2.874 tỷ"; cùng kỳ lỗ hơn 1.819 tỷ; khoảng 155% kế hoạch năm'),
               F('Tổng tài sản', 258814, 'tỷ đồng', '30/09/2026', ('vnf1126', 'tttc1026'), 'trung_binh', '"Khoảng/gần 258.815 tỷ"'),
               F('Tổng dư nợ vay tài chính', 72412.8, 'tỷ đồng', '30/09/2026', ('vnb1126', 'vt1126'), ghi='Khoảng 28% tổng tài sản; gốc quá hạn 14.975 tỷ')]
tc['quy'] = [dict(ky='Q1/2026', gia_tri=3587, nguon=['bpl0726'], cach_tinh='= 6T (5.096) − Q2 (1.509)', tin_cay='trung_binh'),
             dict(ky='Q2/2026', gia_tri=1509, nguon=['bpl0726'], ghi='−22%'),
             dict(ky='Q3/2026', gia_tri=5120.1, nguon=['vnb1126', 'tttc1026'], ghi='+204,2%')]
tc['ten_quy'] = 'Doanh thu thuần'
tc['kqkd'] = [F('Doanh thu thuần', 5120.1, 'tỷ đồng', 'Q3/2026', ('vnb1126', 'tttc1026'), ghi='+204,2%; chuyển nhượng BĐS hơn 5.038 tỷ, dịch vụ hơn 82 tỷ'),
              F('Lợi nhuận gộp', 1760, 'tỷ đồng', 'Q3/2026', V, 'trung_binh', '"Hơn 1.760 tỷ"; cùng kỳ 596 tỷ'),
              F('Doanh thu tài chính', 990, 'tỷ đồng', 'Q3/2026', V, 'trung_binh', '"Khoảng"; cùng kỳ 456 tỷ'),
              F('Chi phí tài chính', 789, 'tỷ đồng', 'Q3/2026', V, 'trung_binh', '"Gần"; cùng kỳ hơn 1.448 tỷ'),
              F('Lợi nhuận trước thuế', 1601, 'tỷ đồng', 'Q3/2026', V, 'trung_binh', '"Hơn 1.601 tỷ"'),
              F('Lợi nhuận sau thuế', 1102.3, 'tỷ đồng', 'Q3/2026', ('vnb1126', 'tttc1026'), ghi='Cùng kỳ lỗ 1.153,2 tỷ'),
              F('Doanh thu thuần', 1509, 'tỷ đồng', 'Q2/2026', ('bpl0726',), ghi='−22%'),
              F('Lợi nhuận sau thuế', 969, 'tỷ đồng', 'Q2/2026', ('bpl0726',), 'trung_binh', '"Gần 969 tỷ"; cùng kỳ lỗ 160 tỷ'),
              F('Doanh thu thuần', 10215, 'tỷ đồng', '9T/2026', ('vnf1126', '24h1026'), 'trung_binh', '"Hơn"; +gần 90%. Chuyển nhượng BĐS khoảng 9.831 tỷ'),
              F('Doanh thu tài chính', 3547, 'tỷ đồng', '9T/2026', V, 'trung_binh', '"Hơn"'),
              F('Chi phí tài chính', 2220, 'tỷ đồng', '9T/2026', V, 'trung_binh', '"Khoảng"; cùng kỳ hơn 3.217 tỷ'),
              F('Lợi nhuận sau thuế', 2874, 'tỷ đồng', '9T/2026', ('vnf1126', '24h1126'), 'trung_binh', '"Gần"; cùng kỳ lỗ hơn 1.819 tỷ'),
              F('Lưu chuyển tiền thuần từ kinh doanh', -5364, 'tỷ đồng', '9T/2026', ('vnf1126', 'cafef1126'), 'trung_binh', 'Cùng kỳ âm hơn 9.081 tỷ; bài ghi 5.363–5.364'),
              F('Lưu chuyển tiền thuần từ đầu tư', 5015, 'tỷ đồng', '9T/2026', V, 'trung_binh', '"Hơn"'),
              F('Lãi vay đã trả', 3740, 'tỷ đồng', '9T/2026', ('24h1126',), 'trung_binh'),
              F('Doanh thu thuần kế hoạch', 22715, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bdt0426'), ghi='Gấp 3,26 lần năm 2025'),
              F('Lợi nhuận sau thuế kế hoạch', 1852, 'tỷ đồng', 'Năm 2026', ('bpl0426', 'bdt0426')),
              F('Lợi nhuận sau thuế', 1861.4, 'tỷ đồng', 'Năm 2025', ('ndt0326',), 'trung_binh', 'Theo BCTC kiểm toán 2025 do báo thuật lại; năm 2024 lỗ 4.394,6 tỷ')]
tc['can_doi'] = [F('Tổng tài sản', 258814, 'tỷ đồng', '30/09/2026', ('vnf1126', 'tttc1026'), 'trung_binh', 'Tăng gần 8.907 tỷ so với đầu năm'),
                 F('Hàng tồn kho', 157246, 'tỷ đồng', '30/09/2026', ('tttc1026', 'vnf1126'), ghi='60,8% tổng tài sản; quỹ đất và BĐS đang xây chiếm 94,5%'),
                 F('Hàng tồn kho dùng làm tài sản bảo đảm', 67250, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Khoảng"; đầu năm 63.399 tỷ'),
                 F('Tiền và tương đương tiền', 3752, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Khoảng"; đầu năm 4.352 tỷ'),
                 F('Tổng nợ phải trả', 192485, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Hơn"; nợ ngắn hạn gần 99.850, dài hạn hơn 92.635'),
                 F('Người mua trả tiền trước ngắn hạn', 23446, 'tỷ đồng', '30/09/2026', V, ghi='Đầu năm 20.353 tỷ'),
                 F('Lãi vay và lãi hợp tác đầu tư phải trả ngắn hạn', 14398, 'tỷ đồng', '30/09/2026', V, 'trung_binh', '"Khoảng"; tăng gần 1.857 tỷ'),
                 F('Vay ngắn hạn', 29749.6, 'tỷ đồng', '30/09/2026', ('vnb1126',)),
                 F('Vay dài hạn', 42663.2, 'tỷ đồng', '30/09/2026', ('vnb1126',)),
                 F('Vốn chủ sở hữu', 65200, 'tỷ đồng', '30/06/2026', ('bpl0726',), 'trung_binh', '"Hơn 65.200 tỷ"')]
tc['tinh_ra'] = [dict(chi_tieu='Vốn chủ sở hữu suy ra', cong_thuc='258.814 − 192.485', ket_qua=66329, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh', ghi_chu='Gồm cả lợi ích cổ đông không kiểm soát.'),
                 dict(chi_tieu='Nợ vay / vốn chủ sở hữu', cong_thuc='72.412,8 / 66.329', ket_qua=1.09, don_vi='lần', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='Tỷ lệ hoàn thành kế hoạch LNST năm', cong_thuc='2.874 / 1.852', ket_qua=155.2, don_vi='%', ky='9T/2026'),
                 dict(chi_tieu='Vay dài hạn khác (ngoài ngân hàng và trái phiếu)', cong_thuc='42.663,2 − 24.930,4 − 9.565,1', ket_qua=8167.7, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh')]
h.d['hoat_dong'] = [F('Sản phẩm bàn giao', 1318, 'sản phẩm', '9T/2026', ('tttc1026', '24h1026')),
                    F('Sổ hồng đã cấp', 1387, 'giấy', '9T/2026', ('tttc1026', '24h1026')),
                    F('Kế hoạch bàn giao', 2600, 'sản phẩm', 'Năm 2026', ('bpl0426',), 'trung_binh', '"Hơn 2.600"'),
                    F('Kế hoạch cấp sổ hồng', 4300, 'giấy', 'Năm 2026', ('bpl0426',), 'trung_binh', '"Hơn 4.300"'),
                    F('Quỹ đất chưa khai thác', 2400, 'ha', '04/2026', ('bpl0426',), 'trung_binh', '"Hơn 2.400 ha"')]
h.d['no_vay'] = dict(tieu_de='Nợ vay, trái phiếu và tái cấu trúc', chu_thich='Dư nợ vay gần như không đổi trong năm 2026; gần 15.000 tỷ nợ gốc và 5.241 tỷ lãi quá hạn đang đàm phán gia hạn. Nguồn trả nợ chính là đợt chào bán 800,7 triệu cổ phiếu, hoán đổi nợ thành cổ phần và bán tài sản.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q3/2026 do báo chí thuật lại.', nguon=['vnb1126', 'vt1126', 'cafef1126', '24h1126'],
        dong=[['Tổng dư nợ vay tài chính', '72.412,8 tỷ', ['vnb1126', 'vt1126'], 'cao', False],
              ['Vay ngắn hạn', '29.749,6 tỷ (trái phiếu 12.503,4; bên thứ ba 9.259,3; ngân hàng 7.958,5)', ['vnb1126'], 'cao', False],
              ['Vay dài hạn', '42.663,2 tỷ (ngân hàng 24.930,4; trái phiếu 9.565,1)', ['vnb1126'], 'cao', False],
              ['Trái phiếu trong nước và quốc tế', 'khoảng 22.069 tỷ', ['cafef1126', 'vt1126'], 'trung_binh', False],
              ['Vay ngân hàng', 'khoảng 32.555 tỷ (MB hơn 9.900; VPBank hơn 8.900; TPBank 4.525; VietinBank 2.551; PVcomBank 2.407; MSB 1.843)', ['vt1126'], 'trung_binh', False],
              ['Nợ gốc vay và trái phiếu quá hạn', '14.975 tỷ (30/06/2026: 16.716 tỷ)', ['24h1126', 'cafef1126', 'vt0926'], 'cao', True],
              ['Lãi vay quá hạn', '5.241 tỷ', ['vnf1126', '24h1126', 'vt1126'], 'cao', True],
              ['Nợ gốc được đồng ý gia hạn', '2.884 tỷ', ['24h1126'], 'cao', False],
              ['Dư nợ vay 31/12/2025 (BCTC kiểm toán)', '67.390 tỷ; trái phiếu trong nước 25.041 tỷ; vay ngân hàng 27.181 tỷ', ['ndt0326'], 'trung_binh', False]],
        ghi='Hai cách cộng vay ngân hàng (VnBusiness 32.888,9 và VietTimes 32.555) lệch nhau; xem đối chiếu.'),
    chu_thich_tp='Các lô trái phiếu và khoản vay chuyển đổi do báo chí nêu năm 2026. Danh sách 13 lô trái phiếu sẽ trả bằng tiền chào bán chưa được công bố chi tiết.', nguon_tp=['bpl_cd', 'cafef1126', 'vt0926', 'nqs0926'],
    trai_phieu=[dict(ma='NVLD2126009', loai='Trái phiếu chuyển đổi quốc tế', quy_mo='300 triệu USD (1.500 TP × 200.000 USD); dư gốc 305,4 triệu USD cuối 2025 sau tái cấu trúc', lai='5,25%/năm',
                     dao_han='16/07/2028 (gia hạn)', bao_dam='—', trang_thai='Đang lưu hành; chuyển đổi dần sang cổ phiếu giá 34.000 đ/cp (tỷ giá cố định 24.960 đ/USD): 15 TP ngày 31/03/2026, 10 TP ngày 06/10/2026, 16 TP (3,79 triệu USD) ngày 16/11/2026',
                     nguon=['bpl_cd', 'cafef1126', 'ndt0326', 'bdt0426', 'bpl0426']),
                dict(ma='NTDCH2227001', loai='Riêng lẻ, No Va Thảo Điền phát hành 05/09/2022', quy_mo='2.300 tỷ', lai='—', dao_han='05/09/2027', bao_dam='—',
                     trang_thai='Chậm trả: đến 25/09/2026 còn nợ 1.020 tỷ gốc và hơn 86 tỷ lãi; đại diện trái chủ yêu cầu mua lại trước hạn', nguon=['vt0926']),
                dict(ma='NSRCH2223001', loai='Riêng lẻ, Nova Saigon Royal phát hành 17/03/2022', quy_mo='1.000 tỷ', lai='—', dao_han='17/09/2023 (gốc ban đầu)', bao_dam='—',
                     trang_thai='Chậm trả: hơn 916 tỷ gốc còn lại đến hạn 17/09/2026 chưa thu xếp được, đang đàm phán', nguon=['nqs0926']),
                dict(ma='—', loai='Khoản vay chuyển đổi (huy động 2025)', quy_mo='2.500 tỷ', lai='—', dao_han='3 năm', bao_dam='—', trang_thai='Đang lưu hành', nguon=['bdt0426'])])
h.d['rui_ro'] = [dict(muc='Nợ quá hạn', noi_dung='Gần 14.975 tỷ nợ gốc vay và trái phiếu cùng 5.241 tỷ lãi vay đã quá hạn tại 30/09/2026; mới có 2.884 tỷ được đồng ý gia hạn.', nguon=['24h1126', 'vnf1126']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Lưu chuyển tiền kinh doanh 9 tháng âm khoảng 5.364 tỷ; tiền mặt còn khoảng 3.752 tỷ.', nguon=['vnf1126']),
                 dict(muc='Phụ thuộc đợt chào bán', noi_dung='Kế hoạch trả gốc 13 lô trái phiếu dựa vào đợt chào bán 8.007 tỷ, đã hai lần gia hạn, hạn nộp tiền 28/12/2026.', nguon=['cafef1126', 'cafef0926']),
                 dict(muc='Khả năng hoạt động liên tục của công ty con', noi_dung='Kiểm toán No Va Thảo Điền nêu yếu tố không chắc chắn trọng yếu về khả năng hoạt động liên tục (BCTC 2025).', nguon=['vt0926']),
                 dict(muc='Lợi nhuận dựa vào thu nhập tài chính', noi_dung='Doanh thu tài chính 9 tháng hơn 3.547 tỷ, lớn hơn lợi nhuận sau thuế.', nguon=['vnf1126']),
                 dict(muc='Cổ đông lớn bị giải chấp', noi_dung='NovaGroup liên tục bị công ty chứng khoán bán giải chấp cổ phiếu cầm cố trong năm 2026.', nguon=['kt0326', 'bpl1126'])]
for a in (('2024-11-01', 'Bổ nhiệm ông Dương Văn Bắc làm Tổng Giám đốc thay ông Dennis Ng Teck Yow', 'quan_tri', ('dnhn1124',)),
          ('2025-07-30', 'Hoàn tất tái cấu trúc trái phiếu quốc tế, dư gốc lên 335,2 triệu USD', 'no', ('ndt0326',)),
          ('2026-03-20', 'NovaGroup bị bán giải chấp, còn 22,035% vốn', 'von', ('kt0326',)),
          ('2026-04-23', 'ĐHĐCĐ 2026: ông Bùi Cao Nhật Quân làm Chủ tịch HĐQT; kế hoạch doanh thu 22.715 tỷ, LNST 1.852 tỷ; gia hạn trái phiếu quốc tế đến 16/07/2028', 'quan_tri', ('bpl0426',)),
          ('2026-07-07', 'Cổ đông thông qua chào bán 800,7 triệu cp cho cổ đông hiện hữu, riêng lẻ tối đa 800 triệu cp và ESOP 111,7 triệu cp', 'von', ('bpl0707',)),
          ('2026-09-14', 'UBCK cấp giấy chứng nhận chào bán 800,7 triệu cp giá 10.000 đ', 'von', ('tttc1026',)),
          ('2026-09-17', 'Nova Saigon Royal chưa trả được hơn 916 tỷ gốc trái phiếu NSRCH2223001', 'no', ('nqs0926',)),
          ('2026-10-30', 'KQKD Q3/2026: doanh thu 5.120 tỷ, LNST 1.102 tỷ', 'ket_qua', ('tttc1026', 'vnb1126')),
          ('2026-10-30', 'Diamond Properties mua 7 triệu cp, nâng sở hữu lên 7,71%', 'von', ('bpl1126',)),
          ('2026-11-16', 'Chuyển đổi 16 trái phiếu quốc tế thành gần 2,78 triệu cp giá 34.000 đ', 'no', ('bpl_cd', 'cafef1126')),
          ('2026-11-20', 'Gia hạn lần hai đợt chào bán: hạn nộp tiền 28/12/2026; giấy chứng nhận chào bán gia hạn đến 11/01/2027', 'von', ('cafef1126',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Dư nợ vay đầu năm 2026', cac_so=[('67.390 tỷ (31/12/2025, BCTC kiểm toán)', 'Nhà đầu tư 26/03/2026', 'ndt0326'), ('72.412,8 tỷ, "giảm 0,21% so với đầu năm" (ngụ ý khoảng 72.565 tỷ đầu năm)', 'VnBusiness 02/11/2026', 'vnb1126')],
                         ket_luan='Lệch khoảng 5.000 tỷ, có thể do cách gộp vay bên thứ ba hoặc phân loại lại. Cần thuyết minh BCTC Q3/2026 để xác nhận.'),
                    dict(chi_tieu='Vay ngân hàng 30/09/2026', cac_so=[('32.888,9 tỷ (cộng 7.958,5 ngắn hạn + 24.930,4 dài hạn)', 'VnBusiness', 'vnb1126'), ('khoảng 32.555 tỷ', 'VietTimes', 'vt1126')],
                         ket_luan='Chênh khoảng 334 tỷ; dùng số chi tiết của VnBusiness trong cơ cấu, ghi cả hai.'),
                    dict(chi_tieu='Nợ gốc quá hạn', cac_so=[('16.716 tỷ (30/06/2026)', 'VietTimes', 'vt0926'), ('14.975 tỷ (30/09/2026)', '24HMoney, CafeF', '24h1126')],
                         ket_luan='Hai kỳ khác nhau; nợ quá hạn giảm khoảng 1.741 tỷ trong Q3.')]
h.d['chua_co'] = ['LNST thuộc cổ đông công ty mẹ Q3/2026 và 9T/2026.', 'Vốn chủ sở hữu 30/09/2026 (hiện là số suy ra).', 'Kết quả đợt chào bán 800,7 triệu cp (hạn nộp tiền 28/12/2026).',
                  'Danh sách 13 lô trái phiếu sẽ trả bằng tiền chào bán.', 'Dư gốc trái phiếu quốc tế NVLD2126009 sau các đợt chuyển đổi 2026.', 'Tỷ lệ sở hữu trực tiếp của ông Bùi Thành Nhơn và ông Bùi Cao Nhật Quân năm 2026.',
                  'Tỷ lệ sở hữu tại Nova Saigon Royal và các công ty con dự án khác (Aqua City, NovaWorld).']
h.save()

# TEN: CTCP Thành Thành Công – Biên Hòa
# NGANH: Mía đường, nông nghiệp
# ---------- SBT
h = Ho('SBT', 'CTCP Thành Thành Công – Biên Hòa', 'sbt.json', phien_ban='2026-12-22'); F = Ho.F
h.src('cf1126', 'CafeF — Doanh thu tăng trưởng trong quý I, AgriS củng cố nền tảng cho mục tiêu tăng trưởng đến niên độ 2030–2031', '03/11/2026', 'https://cafef.vn/doanh-thu-tang-truong-truong-trong-quy-i-agris-cung-co-nen-tang-cho-muc-tieu-tang-truong-den-nien-do-20302031-188261103095451745.chn')
h.src('vs1126', 'Vietstock — ĐHĐCĐ AgriS (SBT): Mở rộng hệ sinh thái nông nghiệp, mục tiêu tăng trưởng dài hạn', '03/11/2026', 'https://vietstock.vn/2026/11/dhdcd-agris-sbt-mo-rong-he-sinh-thai-nong-nghiep-muc-tieu-tang-truong-dai-han-737-1510716.htm')
h.src('tnck1126', 'Tin nhanh Chứng khoán — AgriS (SBT) đặt mục tiêu doanh thu 28.000 tỷ đồng trong niên độ 2026-2027', '04/11/2026', 'https://www.tinnhanhchungkhoan.vn/agris-sbt-dat-muc-tieu-doanh-thu-28000-ty-dong-trong-nien-do-2026-2027-post400752.html')
h.src('mka1226', 'Mekong ASEAN — AgriS huy động 1.000 tỷ đồng trái phiếu để trả nợ', '02/12/2026', 'https://mekongasean.vn/agris-huy-dong-1000-ty-dong-trai-phieu-de-tra-no-62479.html')
h.src('cf0826', 'CafeF — AgriS (SBT) vượt kế hoạch doanh thu, đẩy mạnh đầu tư cho chu kỳ tăng trưởng mới', '03/08/2026', 'https://cafef.vn/agris-sbt-vuot-ke-hoach-doanh-thu-day-manh-dau-tu-cho-chu-ky-tang-truong-moi-188260731214552884.chn')
h.src('vnb1126', 'VnBusiness — Lợi nhuận 846 tỷ đồng của AgriS đến từ đâu khi bán hàng không đủ trả lãi vay', '05/11/2026', 'https://vnbusiness.vn/loi-nhuan-846-ty-dong-cua-agris-den-tu-dau-khi-ban-hang-khong-du-tra-lai-vay.html')
h.src('bpl0526', 'Báo Pháp luật — Thành Thành Công – Biên Hòa (SBT) báo lãi quý 3 tăng 14%, mảng gạo lần đầu vượt nghìn tỷ', '07/05/2026', 'https://doanhnhan.baophapluat.vn/thanh-thanh-cong-bien-hoa-sbt-bao-lai-quy-3-tang-14-mang-gao-lan-dau-vuot-nghin-ty-dong.html')
h.src('bpl0126', 'Báo Pháp luật — AgriS (SBT) lãi bán niên xấp xỉ 400 tỷ đồng', '30/01/2026', 'https://doanhnhan.baophapluat.vn/agris-sbt-lai-ban-nien-xap-xi-400-ty-dong-mang-f-b-tang-truong-bang-lan.html')
h.src('nqs1226', 'Người Quan sát — Quỹ Singapore tạm lãi hơn 90% sau 2 năm đầu tư vào AgriS', '21/12/2026', 'https://nguoiquansat.vn/quy-singapore-tam-lai-hon-90-sau-2-nam-dau-tu-vao-agris-co-phieu-sbt-co-thuc-su-hap-dan-334447.html')
h.src('cf1226', 'CafeF — Hơn 5 năm đồng hành cùng AgriS, quỹ Singapore ghi nhận hiệu quả đầu tư nổi bật', '18/12/2026', 'https://cafef.vn/hon-5-nam-dong-hanh-cung-agris-quy-singapore-ghi-nhan-hieu-qua-dau-tu-noi-bat-188261217191109292.chn')
h.src('vs1126b', 'Vietstock — Bà Huỳnh Bích Ngọc và TTCI hoàn tất bán hơn 19 triệu cp SBT', '17/11/2026', 'https://vietstock.vn/2026/11/ba-huynh-bich-ngoc-va-ttci-hoan-tat-ban-hon-19-trieu-cp-sbt-tiep-noi-viec-chuyen-giao-tai-agris-739-1515298.htm')
h.src('cf1126b', 'CafeF — AgriS chuyển giao thế hệ, mở rộng nền tảng cổ đông và kết nối nguồn lực quốc tế', '17/11/2026', 'https://cafef.vn/agris-chuyen-giao-the-he-mo-rong-nen-tang-co-dong-va-ket-noi-nguon-luc-quoc-te-188261117113653719.chn')
h.src('bpl0926', 'Báo Pháp luật — Chủ tịch Đặng Huỳnh Ức My gom 11 triệu cổ phiếu AgriS (SBT), tái cấu trúc loạt công ty con', '28/09/2026', 'https://doanhnhan.baophapluat.vn/chu-tich-dang-huynh-uc-my-chi-lon-gom-11-trieu-co-phieu-agris-sbt-tai-cau-truc-loat-cong-ty-con.html')
h.src('bpl0926b', 'Báo Pháp luật — TTC AgriS (SBT): nhóm cổ đông lớn thoái hơn 200 triệu cổ phiếu, rót 99 tỷ lập công ty năng lượng', '04/09/2026', 'https://doanhnhan.baophapluat.vn/ttc-agris-sbt-nhom-co-dong-lon-thoai-hon-200-trieu-co-phieu-rot-99-ty-lap-cong-ty-nang-luong.html')
h.src('bpl0926c', 'Báo Pháp luật — Chủ tịch và Tổng Giám đốc AgriS (SBT) đồng loạt gom lượng lớn cổ phiếu', '01/09/2026', 'https://doanhnhan.baophapluat.vn/chu-tich-va-tong-giam-doc-agris-sbt-dong-loat-gom-luong-lon-co-phieu-von-hoa-ap-sat-22-000-ty-dong.html')
h.src('sb0626', 'Stockbiz (Nhịp sống thị trường) — Chủ tịch TTC AgriS Đặng Huỳnh Ức My gom thành công 42,76 triệu cổ phiếu SBT', '16/06/2026', 'https://stockbiz.vn/tin-tuc/sbt-chu-tich-ttc-agris-dang-huynh-uc-my-gom-thanh-cong-4276-trieu-co-phieu-sbt-nang-so-huu-len-gan-12/40464810', 'Tổng hợp thị trường')
h.src('vnf0926', 'VietnamFinance — Chủ tịch AgriS tăng sở hữu giữa cuộc dịch chuyển hơn 200 triệu cổ phiếu SBT', '11/09/2026', 'https://vietnamfinance.vn/chu-tich-agris-tang-so-huu-giua-cuoc-dich-chuyen-hon-200-trieu-co-phieu-sbt-d150411.html')
h.src('cf0926', 'CafeF — AgriS đang dần "rời xa" mái nhà Thành Thành Công?', '05/09/2026', 'https://cafef.vn/agris-dang-dan-roi-xa-mai-nha-thanh-thanh-cong-188260905103555522.chn')
h.src('cf0926b', 'CafeF — AgriS giảm sở hữu tại nhiều công ty con, công ty liên kết', '11/09/2026', 'https://cafef.vn/agris-giam-so-huu-tai-nhieu-cong-ty-con-cong-ty-lien-ket-188260911090441875.chn')
h.src('cf1026', 'CafeF — AgriS giảm sở hữu tại Điện Gia Lai', '02/10/2026', 'https://cafef.vn/agris-giam-so-huu-tai-dien-gia-lai-188261002093451962.chn')
h.src('bpl0626', 'Báo Pháp luật — AgriS (SBT) vừa hút về hơn 997,1 tỷ đồng qua kênh trái phiếu', '15/06/2026', 'https://doanhnhan.baophapluat.vn/agris-sbt-vua-hut-ve-hon-997-1-ty-dong-qua-kenh-trai-phieu.html')
h.src('dd0726', 'Diễn đàn Doanh nghiệp — SBT sẽ chuyển đổi cổ phiếu, tăng vốn điều lệ lên hơn 9.400 tỷ đồng', '27/07/2026', 'https://diendandoanhnghiep.vn/sbt-se-chuyen-doi-co-phieu-tang-von-dieu-le-len-hon-9-400-ty-dong-10182490.html')

h.d['gioi_thieu'] = 'AgriS (tên giao dịch mới của TTC AgriS) là doanh nghiệp mía đường lớn nhất Việt Nam, khoảng 46% thị phần đường trong nước, mở rộng sang gạo, chuối, dứa, dịch vụ nông nghiệp và thực phẩm – đồ uống. Niên độ tài chính chạy từ 01/07 đến 30/06. Năm 2026 nhóm gia đình sáng lập (TTC Group, bà Huỳnh Bích Ngọc) chuyển phần lớn cổ phần sang Chủ tịch Đặng Huỳnh Ức My và rút dần; quỹ Singapore LVF1 là cổ đông lớn nhất.'
h.ent('sbt', 'CTCP Thành Thành Công – Biên Hòa', 'holding', ma='SBT', san='HOSE', nganh='Mía đường, nông nghiệp, thực phẩm', ngan='AgriS', trungtam=True,
      mo_ta='Vốn điều lệ khoảng 9.410 tỷ đồng sau chuyển đổi cổ phần ưu đãi (07/2026); tiếp tục pha loãng do chuyển đổi trái phiếu và cổ tức cổ phiếu 6%.')
h.ent('uml', 'Đặng Huỳnh Ức My', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('tvc', 'Thái Văn Chuyện', 'ca_nhan', vai='Thành viên HĐQT, Tổng Giám đốc')
h.ent('hbn', 'Huỳnh Bích Ngọc', 'ca_nhan', vai='Thành viên HĐQT, nhà sáng lập', mo_ta='Mẹ của bà Ức My; Phó Chủ tịch Thường trực kiêm Tổng Giám đốc TTCI.')
h.ent('hmt', 'Hoàng Mạnh Tiến', 'ca_nhan', vai='Chủ tịch Ủy ban Quản trị rủi ro', an_vai=True)
h.ent('ttci', 'CTCP Đầu tư Thành Thành Công (TTCI)', 'holding', ngan='TTC Investment', mo_ta='Công ty cốt lõi của TTC Group.')
h.ent('lvf1', 'Legendary Venture Fund 1 (Nech Capital quản lý)', 'holding', ngan='LVF1', nuoc_ngoai=True, mo_ta='Quỹ Singapore, cổ đông lớn từ 11/2022.')
h.ent('gme', 'CTCP Green Mind Energy', 'cong_ty', ngan='Green Mind Energy', mo_ta='Vốn điều lệ 100 tỷ; điện sinh khối và điện mặt trời.')
h.ent('agl', 'Công ty TNHH MTV Phát triển nông nghiệp AgriS Gia Lai', 'cong_ty', ngan='AgriS Gia Lai', mo_ta='Dự kiến thành công ty con từ 10/2026 sau khi AgriS góp thêm vốn.')
h.ent('geg', 'CTCP Điện Gia Lai', 'cong_ty', ma='GEG', ngan='Điện Gia Lai')
h.ent('thv', 'CTCP Toàn Hải Vân', 'cong_ty', ngan='Toàn Hải Vân', mo_ta='Không còn là công ty liên kết từ 09/09/2026.')
h.ent('gfn', 'CTCP Đầu tư Growfin', 'cong_ty', ngan='Growfin', mo_ta='Không còn là công ty con gián tiếp từ 09/09/2026.')

h.rel('lvf1', 'sbt', 'so_huu', 15.3, '30/11/2026', ('cf1226', 'nqs1226'), ghi='146,5 triệu cổ phiếu; cổ đông lớn nhất.')
h.rel('uml', 'sbt', 'so_huu', 12.92, '21/09/2026', ('bpl0926',), ghi='Gần 120,8 triệu cổ phiếu sau khi mua 11 triệu cổ phiếu từ bà Ngọc (08–21/09/2026) và nhận cổ phiếu chuyển đổi trái phiếu SBT425026.')
h.rel('ttci', 'sbt', 'so_huu', 6.46, '12/11/2026', ('vs1126b', 'cf1126b'), ghi='Từ 18,26% (05/2026) xuống 15,2% (06/2026), rồi bán tiếp trong 09–11/2026.')
h.rel('hbn', 'sbt', 'so_huu', 1.28, '12/11/2026', ('vs1126b', 'cf1126b'), ghi='Hơn 11 triệu cổ phiếu; không còn là cổ đông lớn.')
h.rel('tvc', 'sbt', 'so_huu', 1.79, '09/2026', ('bpl0926c', 'bpl0926b'), 'trung_binh', 'Tỷ lệ dự kiến sau khi đăng ký mua 15,5 triệu cổ phiếu; chưa thấy báo cáo kết quả giao dịch.')
h.rel('hbn', 'uml', 'gia_dinh', ngay='2026', src=('sb0626', 'cf0926'), ghi='Mẹ – con')
h.rel('hbn', 'ttci', 'lanh_dao', ngay='2026', src=('sb0626', 'cf0926'), chuc='Tổng Giám đốc TTCI')
h.rel('uml', 'sbt', 'lanh_dao', ngay='17/11/2026', src=('cf1126b', 'vs1126b'), chuc='Chủ tịch HĐQT')
h.rel('tvc', 'sbt', 'lanh_dao', ngay='02/11/2026', src=('vs1126', 'bpl0926c'), chuc='Thành viên HĐQT, Tổng Giám đốc')
h.rel('hbn', 'sbt', 'lanh_dao', ngay='17/11/2026', src=('cf1126b',), chuc='Thành viên HĐQT')
h.rel('hmt', 'sbt', 'lanh_dao', ngay='02/11/2026', src=('vs1126',), chuc='Chủ tịch Ủy ban Quản trị rủi ro')
h.rel('sbt', 'gme', 'so_huu', 99, '09/2026', ('bpl0926b',), ghi='Góp 99 tỷ đồng.')
h.rel('sbt', 'agl', 'so_huu', None, '10/2026', ('bpl0926', 'cf1026'), 'trung_binh', 'Góp thêm vốn để thành công ty con; tỷ lệ chưa công bố trong nguồn đã đọc.')
h.rel('sbt', 'geg', 'so_huu', 6.85, '28/09/2026', ('cf1026',), ghi='Bán 8 triệu cổ phiếu, từ 8,98% xuống 6,85% (khoảng 25,8 triệu cổ phiếu).')
h.rel('sbt', 'thv', 'gop_von', None, '09/09/2026', ('cf0926b', 'bpl0926'), 'trung_binh', 'Tại 30/06/2026: 30,87% lợi ích, 39,88% biểu quyết, giá trị ghi sổ hơn 2.562 tỷ. Từ 09/09/2026 không còn là liên kết; tỷ lệ sau chưa công bố.')
h.rel('sbt', 'gfn', 'gop_von', None, '09/09/2026', ('cf0926b', 'bpl0926'), 'trung_binh', 'Tại 30/06/2026: 77,38% biểu quyết (gián tiếp). Từ 09/09/2026 không còn là công ty con; tỷ lệ sau chưa công bố.')
h.d['kiem_soat'] = dict(nhom=['uml', 'ttci', 'hbn'], ten_nhom='Gia đình sáng lập (bà Ức My, bà Ngọc, TTCI)', chu_thich_co_dong='Tỷ lệ ở các mốc khác nhau 09–11/2026; vốn điều lệ thay đổi liên tục do chuyển đổi.', nguon_co_dong=['cf1226', 'bpl0926', 'vs1126b', 'bpl0926c'],
    ghi_chu='Nhóm liên quan (gồm cả ông Đặng Huỳnh Thái Sơn) nắm 34,01% sau chuyển đổi trái phiếu 28/08/2026; sau đó TTCI và bà Ngọc bán phần lớn, nên tỷ lệ nhóm hiện thấp hơn nhiều. Khối ngoại gần 20% (cuối 07/2026).', nguon=['vnf0926', 'vs1126b', 'bpl0926c'])

tc = h.d['tai_chinh']
Q = ('cf1126', 'tnck1126')
tc['chinh'] = [F('Doanh thu thuần', 7616, 'tỷ đồng', 'Q1 NĐ 2026-2027 (07–09/2026)', Q + ('vs1126',), ghi='+42%; 27% kế hoạch niên độ'),
               F('Lợi nhuận trước thuế', 204, 'tỷ đồng', 'Q1 NĐ 2026-2027 (07–09/2026)', Q, 'trung_binh', '"Hơn 204 tỷ"; +0,45%'),
               F('Lợi nhuận sau thuế', 155.6, 'tỷ đồng', 'Q1 NĐ 2026-2027 (07–09/2026)', ('vs1126', 'mka1226'), ghi='−22,6%'),
               F('Tổng tài sản', 40802, 'tỷ đồng', '30/09/2026', ('mka1226',), ghi='+gần 8% so với 30/06/2026')]
tc['ten_quy'] = 'Doanh thu thuần'
tc['chu_thich_quy'] = 'Quý theo niên độ 01/07–30/06 (Q1 = 07–09).'
tc['quy'] = [dict(ky='Q1 NĐ25-26', gia_tri=5371, nguon=['bpl0126'], cach_tinh='= 6T NĐ (12.105) − Q2 (6.734)', tin_cay='trung_binh'),
             dict(ky='Q2 NĐ25-26', gia_tri=6734, nguon=['bpl0126']),
             dict(ky='Q3 NĐ25-26', gia_tri=8231, nguon=['bpl0526'], ghi='+13%'),
             dict(ky='Q4 NĐ25-26', gia_tri=6397, nguon=['tnck1126', 'bpl0526'], cach_tinh='= cả niên độ (26.733) − 9T NĐ (20.336)', tin_cay='trung_binh'),
             dict(ky='Q1 NĐ26-27', gia_tri=7616, nguon=['cf1126'], ghi='+42%')]
tc['kqkd'] = [F('Doanh thu thuần', 7616, 'tỷ đồng', 'Q1 NĐ 2026-2027', Q, ghi='+gần 42%'),
              F('Lợi nhuận thuần từ hoạt động kinh doanh', 196, 'tỷ đồng', 'Q1 NĐ 2026-2027', Q, 'trung_binh', '"Gần 196 tỷ"; +5,4%'),
              F('Lợi nhuận trước thuế', 204, 'tỷ đồng', 'Q1 NĐ 2026-2027', Q, 'trung_binh', '"Hơn 204 tỷ"; +0,45%'),
              F('Lợi nhuận sau thuế', 155.6, 'tỷ đồng', 'Q1 NĐ 2026-2027', ('vs1126', 'mka1226'), ghi='−22,6%'),
              F('Doanh thu thuần', 26733, 'tỷ đồng', 'NĐ 2025-2026', ('tnck1126', 'vnb1126'), ghi='101% kế hoạch; −6,1%. Xem đối chiếu'),
              F('Lợi nhuận gộp', 2673.9, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',), ghi='−10,4%'),
              F('Chi phí lãi vay', 1552.7, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',)),
              F('Doanh thu tài chính', 1482.4, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',)),
              F('Lãi từ công ty liên kết', 300.2, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',)),
              F('Lợi nhuận trước thuế', 911, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',), 'trung_binh', '96% kế hoạch; các nguồn lệch nhau, xem đối chiếu'),
              F('Lợi nhuận sau thuế', 846, 'tỷ đồng', 'NĐ 2025-2026', ('tnck1126', 'vnb1126'), 'trung_binh', '"Hơn 846 tỷ"; +1,43%'),
              F('LNST cổ đông công ty mẹ', 460, 'tỷ đồng', 'NĐ 2025-2026', ('vnb1126',), ghi='−43,7%'),
              F('Lợi nhuận gộp', 888, 'tỷ đồng', 'Q4 NĐ 2025-2026 (04–06/2026)', ('cf0826',), ghi='+55,8%; biên gộp 13,5%'),
              F('Lợi nhuận sau thuế', 228, 'tỷ đồng', 'Q4 NĐ 2025-2026 (04–06/2026)', ('cf0826',), 'trung_binh', '"Hơn 228 tỷ"; +48%'),
              F('Lợi nhuận sau thuế', 245, 'tỷ đồng', 'Q3 NĐ 2025-2026 (01–03/2026)', ('bpl0526',), ghi='+14%'),
              F('Lợi nhuận trước thuế', 205, 'tỷ đồng', 'Q2 NĐ 2025-2026 (10–12/2025)', ('bpl0126',)),
              F('Lợi nhuận sau thuế', 192, 'tỷ đồng', 'Q2 NĐ 2025-2026 (10–12/2025)', ('bpl0126',)),
              F('Doanh thu kế hoạch', 28000, 'tỷ đồng', 'NĐ 2026-2027', ('vs1126', 'tnck1126'), ghi='+5%'),
              F('Lợi nhuận trước thuế kế hoạch', 956, 'tỷ đồng', 'NĐ 2026-2027', ('vs1126', 'tnck1126'), ghi='+5%'),
              F('Mục tiêu doanh thu', 60000, 'tỷ đồng', 'NĐ 2030-2031', ('vs1126',), ghi='Mục tiêu dài hạn')]
tc['mang'] = dict(ky='Q1 NĐ 2026-2027', ten_loi='Lãi gộp', chu_thich='Nguồn chỉ nêu doanh thu từng mảng, chưa có lãi gộp.', nguon=['cf1126'], ghi='Số "hơn/gần" theo bài báo.',
    rows=[dict(mang='Đường', doanh_thu=6600, lai_gop=None, bien=None, tang=36.5),
          dict(mang='Nông sản (gạo, chuối, khác)', doanh_thu=583, lai_gop=None, bien=None, tang=None),
          dict(mang='Khác (dịch vụ nông nghiệp, F&B, điện, rỉ đường)', doanh_thu=400, lai_gop=None, bien=None, tang=9)])
tc['can_doi'] = [F('Tổng tài sản', 40802, 'tỷ đồng', '30/09/2026', ('mka1226',), ghi='+gần 8% so với 30/06/2026'),
                 F('Nợ phải trả', 28198, 'tỷ đồng', '30/09/2026', ('mka1226',)),
                 F('Vốn chủ sở hữu', 12604, 'tỷ đồng', '30/09/2026', ('mka1226',)),
                 F('Nợ tài chính ngắn hạn', 13971, 'tỷ đồng', '30/09/2026', ('mka1226',)),
                 F('Nợ tài chính dài hạn', 4599, 'tỷ đồng', '30/09/2026', ('mka1226',)),
                 F('Vay và nợ thuê tài chính', 17851.4, 'tỷ đồng', '30/06/2026', ('vnb1126',), ghi='+5,5%; gồm trái phiếu chuyển đổi'),
                 F('Phải trả ngân hàng do chiết khấu bộ chứng từ', 3976.8, 'tỷ đồng', '30/06/2026', ('vnb1126',), ghi='Không tính vào nợ vay'),
                 F('Tiền và tiền gửi ngắn hạn', 8306.2, 'tỷ đồng', '30/06/2026', ('vnb1126',), ghi='Một phần làm tài sản bảo đảm'),
                 F('Tổng tài sản', 38672, 'tỷ đồng', '31/03/2026', ('bpl0526',))]
tc['tinh_ra'] = [dict(chi_tieu='Tổng nợ tài chính', cong_thuc='13.971 + 4.599', ket_qua=18570, don_vi='tỷ đồng', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='Nợ phải trả / vốn chủ', cong_thuc='28.198 / 12.604', ket_qua=2.24, don_vi='lần', ky='30/09/2026', tin_cay='cao'),
                 dict(chi_tieu='Nợ tài chính / vốn chủ', cong_thuc='18.570 / 12.604', ket_qua=1.47, don_vi='lần', ky='30/09/2026', tin_cay='trung_binh'),
                 dict(chi_tieu='Tiến độ doanh thu so với kế hoạch NĐ 2026-2027', cong_thuc='7.616 / 28.000', ket_qua=27.2, don_vi='%', ky='Q1 NĐ 2026-2027', tin_cay='cao')]
h.d['hoat_dong'] = [F('Thị phần đường trong nước', 46, '%', '09/2026', ('cf0926',), 'trung_binh', 'Theo bài báo, không nêu kỳ đo'),
                    F('Vùng nguyên liệu', 80000, 'ha', '09/2026', ('cf0926',), 'trung_binh', '"Gần 80.000 ha"'),
                    F('Doanh thu mảng đường', 6600, 'tỷ đồng', 'Q1 NĐ 2026-2027', ('cf1126',), 'trung_binh', '"Hơn 6.600 tỷ"; +36,5%; sản lượng tiêu thụ +55%'),
                    F('Tỷ trọng nông sản ngoài đường trong doanh thu', 7.7, '%', 'Q1 NĐ 2026-2027', ('cf1126',), ghi='Cùng kỳ 2,7%'),
                    F('Doanh thu mảng gạo', 2600, 'tỷ đồng', 'NĐ 2025-2026', ('cf0826',), 'trung_binh', '"Hơn 2.600 tỷ"; sản lượng hơn 210 nghìn tấn'),
                    F('Tỷ trọng đường trong doanh thu', 81, '%', 'NĐ 2025-2026', ('cf0826',), 'trung_binh', '"Khoảng 81%"')]
h.d['no_vay'] = dict(tieu_de='Nợ vay và trái phiếu', chu_thich='Đòn bẩy cao: nợ tài chính khoảng 18.570 tỷ, phần lớn ngắn hạn; chi phí lãi vay niên độ 2025-2026 hơn 1.550 tỷ.',
    co_cau=dict(ky='30/09/2026', chu_thich='Theo BCTC hợp nhất Q1 NĐ 2026-2027 do báo chí thuật lại; số 30/06/2026 theo BCTC niên độ.', nguon=['mka1226', 'vnb1126'],
        dong=[['Nợ tài chính ngắn hạn, 30/09/2026', '13.971 tỷ', ['mka1226'], 'cao', True],
              ['Nợ tài chính dài hạn, 30/09/2026', '4.599 tỷ', ['mka1226'], 'cao', False],
              ['Vay và nợ thuê tài chính, 30/06/2026', '17.851,4 tỷ (+5,5%)', ['vnb1126'], 'cao', False],
              ['Phải trả ngân hàng (chiết khấu bộ chứng từ), 30/06/2026', '3.976,8 tỷ', ['vnb1126'], 'cao', False],
              ['Khoản vay hợp vốn 14 bên cho vay (ký 24/07/2026)', '195 triệu USD (hơn 5.000 tỷ), kỳ hạn 360 ngày', ['mka1226'], 'cao', True],
              ['Dư nợ gốc BVBank, 30/10/2026', 'khoảng 587,9 tỷ', ['mka1226'], 'trung_binh', False],
              ['Dư nợ gốc MB (CN TP.HCM), 30/10/2026', 'khoảng 829,1 tỷ', ['mka1226'], 'trung_binh', False]],
        ghi='Hai năm qua huy động hơn 400 triệu USD từ các định chế tài chính quốc tế (CafeF 09/2026).'),
    chu_thich_tp='Trái phiếu chuyển đổi đã phát hành ra công chúng và đợt trái phiếu thường mới được HĐQT duyệt 01/12/2026.', nguon_tp=['bpl0626', 'mka1226', 'vnf0926'],
    trai_phieu=[dict(ma='SBT426001', quy_mo='997,1 tỷ đồng (hơn 9,97 triệu trái phiếu)', lai='9,5%/năm cố định', dao_han='2 năm từ 06/2026', bao_dam='Không bảo đảm; chuyển đổi 30% sau 1 năm, phần còn lại khi đáo hạn', trang_thai='Đang lưu hành; chào bán xong 10/06/2026', nguon=['bpl0626']),
                dict(ma='SBT425026', quy_mo='chưa có số', lai='chưa có số', dao_han='chưa có số', bao_dam='Trái phiếu chuyển đổi chào bán ra công chúng', trang_thai='Đã chuyển đổi một phần ngày 28/08/2026 (1 trái phiếu : 5,9345 cổ phiếu)', nguon=['vnf0926', 'bpl0926']),
                dict(ma='SBTC12701', quy_mo='tối đa 600 tỷ đồng', lai='11,8%/năm 2 kỳ đầu; sau đó tham chiếu + 4,3%, sàn 11%', dao_han='4 năm', bao_dam='Không bảo đảm, không chuyển đổi', trang_thai='Dự kiến phát hành Q1–Q2/2027; trả nợ BVBank và MB', nguon=['mka1226']),
                dict(ma='SBTC12702', quy_mo='tối đa 400 tỷ đồng', lai='11,8%/năm 2 kỳ đầu; sau đó tham chiếu + 4,3%, sàn 11%', dao_han='4 năm', bao_dam='Không bảo đảm, không chuyển đổi', trang_thai='Dự kiến phát hành Q2–Q3/2027; trả một phần khoản vay hợp vốn', nguon=['mka1226'])])
h.d['rui_ro'] = [dict(muc='Đòn bẩy và nợ ngắn hạn', noi_dung='Nợ phải trả gấp 2,24 lần vốn chủ tại 30/09/2026; gần 14.000 tỷ nợ tài chính ngắn hạn và khoản vay hợp vốn 195 triệu USD kỳ hạn 360 ngày phải đảo nợ.', nguon=['mka1226']),
                 dict(muc='Lợi nhuận phụ thuộc hoạt động tài chính', noi_dung='Niên độ 2025-2026 lợi nhuận từ kinh doanh chính không đủ bù lãi vay; LNTT đến nhiều từ doanh thu tài chính, thoái vốn, cổ tức và lãi liên kết. Lãi phải thu tăng lên 803,2 tỷ.', nguon=['vnb1126']),
                 dict(muc='Dòng tiền kinh doanh âm', noi_dung='Dòng tiền kinh doanh hợp nhất âm 134,5 tỷ (năm thứ hai liên tiếp), công ty mẹ âm 2.514,1 tỷ trong niên độ 2025-2026.', nguon=['vnb1126']),
                 dict(muc='Giao dịch trả trước lớn', noi_dung='Trả trước 1.105 tỷ cho Hàm Luông và 400,4 tỷ cho AgriS Tây Ninh, đồng thời nhận ứng trước từ chính các đối tác này; báo cáo không giải thích.', nguon=['vnb1126']),
                 dict(muc='Pha loãng cổ phiếu', noi_dung='Phát hành cho người lao động, cổ tức cổ phiếu 6% và chuyển đổi trái phiếu, cổ phần ưu đãi làm tăng số cổ phiếu.', nguon=['vnb1126', 'dd0726']),
                 dict(muc='Lợi nhuận sau thuế quý giảm', noi_dung='Q1 NĐ 2026-2027 doanh thu tăng 42% nhưng LNST giảm 22,6%.', nguon=['vs1126'])]
for a in (('2026-06-10', 'Bà Ức My mua gần 42,8 triệu cổ phiếu từ bà Ngọc và TTCI, lên 11,89%; hoàn tất chào bán trái phiếu chuyển đổi SBT426001 (997,1 tỷ)', 'von', ('sb0626', 'bpl0626')),
          ('2026-07-24', 'Ký khoản vay hợp vốn 195 triệu USD với 14 bên cho vay', 'no_vay', ('mka1226',)),
          ('2026-07-30', 'Công bố KQKD niên độ 2025-2026: doanh thu 26.733 tỷ, LNST hơn 846 tỷ', 'ket_qua', ('cf0826', 'tnck1126')),
          ('2026-08-28', 'Chuyển đổi trái phiếu SBT425026 thành cổ phiếu', 'von', ('vnf0926',)),
          ('2026-09-09', 'Growfin thôi là công ty con gián tiếp, Toàn Hải Vân thôi là công ty liên kết', 'tai_cau_truc', ('cf0926b',)),
          ('2026-09-21', 'Bà Ức My hoàn tất mua 11 triệu cổ phiếu, lên 12,92%', 'von', ('bpl0926',)),
          ('2026-09-28', 'Bán 8 triệu cổ phiếu Điện Gia Lai (GEG), còn 6,85%', 'tai_cau_truc', ('cf1026',)),
          ('2026-10-30', 'Công bố KQKD Q1 NĐ 2026-2027: doanh thu 7.616 tỷ (+42%)', 'ket_qua', ('cf1126',)),
          ('2026-11-02', 'ĐHĐCĐ niên độ 2025-2026: kế hoạch doanh thu 28.000 tỷ, LNTT 956 tỷ; cổ tức cổ phiếu 6%; HĐQT lên 8 người', 'quan_tri', ('vs1126', 'tnck1126')),
          ('2026-11-12', 'Bà Ngọc còn 1,28% (thôi là cổ đông lớn); TTCI còn 6,46%', 'von', ('vs1126b',)),
          ('2026-12-01', 'HĐQT duyệt hồ sơ chào bán 1.000 tỷ trái phiếu ra công chúng để trả nợ', 'no_vay', ('mka1226',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Doanh thu và LNTT niên độ 2025-2026', cac_so=[('26.892 tỷ; LNTT gần 908 tỷ', 'CafeF 03/08/2026 (BCTC Q4)', 'cf0826'), ('26.733 tỷ; LNTT 956 tỷ', 'Tin nhanh Chứng khoán 04/11/2026', 'tnck1126'), ('26.733 tỷ; LNTT 911 tỷ', 'VnBusiness 05/11/2026 (BCTC kiểm toán)', 'vnb1126')],
                         ket_luan='Dùng 26.733 tỷ doanh thu (hai nguồn sau, có thể đã kiểm toán). LNTT: 911 tỷ (VnBusiness) và 956 tỷ (TNCK) lệch nhau; 956 tỷ trùng với kế hoạch NĐ 2026-2027 nên có thể nhầm. Cần BCTC kiểm toán gốc.'),
                    dict(chi_tieu='Tỷ lệ TTCI tại SBT', cac_so=[('15,2% (sau 10/06/2026)', 'Stockbiz', 'sb0626'), ('6,46% (sau 12/11/2026)', 'Vietstock', 'vs1126b')],
                         ket_luan='Dùng 6,46% mới nhất. TTCI đăng ký bán hết 137,7 triệu cổ phiếu (08–10/2026) nhưng thực tế chỉ bán một phần.')]
h.d['chua_co'] = ['Danh sách cổ đông lớn chính thức sau 30/11/2026 (tỷ lệ mới của bà Ức My sau cổ tức cổ phiếu 6%).', 'Kết quả giao dịch 15,5 triệu cổ phiếu của ông Thái Văn Chuyện.', 'Người mua phần cổ phiếu TTCI bán ra.', 'Tỷ lệ tại các công ty con mía đường (Biên Hòa – Ninh Hòa, Tây Ninh, Attapeu…) và AgriS Gia Lai.', 'Lãi gộp, chi phí tài chính, tiền mặt Q1 NĐ 2026-2027.', 'Quy mô và dư nợ trái phiếu SBT425026.', 'BCTC kiểm toán gốc niên độ 2025-2026 để chốt LNTT.']
h.save()
