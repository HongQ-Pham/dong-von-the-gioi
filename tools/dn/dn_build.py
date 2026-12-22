# Dựng data/dn/vingroup.json — mọi con số có nguồn, kỳ, độ tin cậy.
import json, os
import os.path as _p; OUT = _p.join(_p.dirname(_p.abspath(__file__)), '..', '..', 'data', 'dn', 'vingroup.json')

S = {  # nguồn
 'tcbs0926': ('TCBS — Báo cáo phân tích lần đầu VIC', '29/09/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/09/20260929_VIC_Initiation_Report.pdf', 'Công ty chứng khoán'),
 'tcbs1126': ('TCBS — Cập nhật KQKD Q3/2026 VIC', '16/11/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/11/20261116_VIC_Bao_cao_cap_nhat_KQKD_Q3_2026.pdf', 'Công ty chứng khoán'),
 'vcci0226': ('VCCI — Doanh thu thuần hợp nhất 2025 của Vingroup', '03/02/2026', 'https://www.vcci.com.vn/tin-tuc/doanh-thu-thuan-hop-nhat-nam-2025-cua-vingroup-dat-332770-ty-dong-tang-76', 'Báo chí'),
 'tbtc0126': ('Thời báo Tài chính — Vingroup lãi 11.146 tỷ năm 2025', '30/01/2026', 'https://thoibaotaichinhvietnam.vn/vingroup-lai-sau-thue-11146-ty-dong-dat-111-ke-hoach-nam-2025-191675.html', 'Báo chí'),
 'mka0126': ('Mekong ASEAN — Vingroup lập kỷ lục doanh thu', '01/2026', 'https://mekongasean.vn/vingroup-lap-ky-luc-doanh-thu-va-cu-a-de-da-nh-cho-nam-2026-51439.html', 'Báo chí'),
 'vnx0726': ('VnExpress — Vingroup lãi lớn quý II/2026', '07/2026', 'https://vnexpress.net/vingroup-lai-lon-5103671.html', 'Báo chí'),
 'vt0925': ('VietTimes — Vingroup 6 tháng 2025', '09/2025', 'https://viettimes.vn/vingroup-muon-huy-dong-3500-ty-tu-trai-phieu-de-co-cau-lai-no-post190001.html', 'Báo chí'),
 'vb1126': ('Vietbao — Vingroup lãi 43.700 tỷ sau 9 tháng', '11/2026', 'https://vietbao.vn/vingroup-bao-lai-43700-ty-dong-sau-9-thang-gap-gan-6-lan-cung-ky-613800.html', 'Báo chí'),
 'rfa0826': ('RFA — Chủ nợ của Vingroup là ai?', '21/08/2026', 'https://www.rfa.org/vietnamese/trong-nuoc/2026/08/21/vingroup-chu-no-ngan-hang/', 'Báo chí'),
 'nhdt0226': ('Nhà Đầu tư — Năm 2025 thắng lớn của Vingroup', '01/02/2026', 'https://nhadautu.vn/nam-2025-thang-lon-cua-vingroup-d102705.html', 'Báo chí'),
 'cafef1226': ('CafeF — Vinhomes lên kế hoạch phát hành 9.000 tỷ trái phiếu', '14/12/2026', 'https://cafef.vn/vinhomes-len-ke-hoach-phat-hanh-9000-ty-dong-trai-phieu-188261214115711942.chn', 'Báo chí'),
 'vnx_vs': ('VnExpress International — VinSpeed tăng vốn', '2025', 'https://e.vnexpress.net/news/business/companies/vietnam-s-richest-man-pham-nhat-vuong-hikes-capital-of-railroad-company-vinspeed-by-150-4915079.html', 'Báo chí'),
 'inv_vs': ('The Investor — ông Vượng chuyển thêm cổ phiếu VIC cho VinEnergo, VinSpeed', '2025', 'https://theinvestor.vn/vietnamese-billionaire-pham-nhat-vuong-transfers-more-vingroup-shares-to-vinenergo-vinspeed-d16068.html', 'Báo chí'),
 'vnb_vs': ('VnBusiness — VinSpeed thành lập 6/5/2025, vốn 6.000 tỷ', '2025', 'https://vnbusiness.vn/ong-pham-nhat-vuong-chuyen-hon-48-trieu-co-phieu-vic-sang-vinspeed-gia-tri-gan-11000-ty-dong.html', 'Báo chí'),
 'fa_ve': ('FireAnt — giao dịch cổ phiếu VIC của ông Vượng với VinSpeed, VinEnergo', '12/06/2025', 'https://static.fireant.vn/Upload/AttachedFiles/Dieu-VIC-20250612.pdf', 'Tổng hợp thị trường'),
 'vg_dh': ('Vingroup — Công bố thông tin ĐHĐCĐ 2026 (hồ sơ ứng viên HĐQT 11/04/2026)', '04/2026', 'https://vingroup.net/quan-he-co-dong/cong-bo-thong-tin/dai-hoi-dong-co-dong', 'Doanh nghiệp tự công bố'),
 'vs_agm': ('Vietstock — Vingroup đặt mục tiêu lãi 25.000 tỷ năm 2026', '04/2026', 'https://vietstock.vn/2026/04/vingroup-dat-muc-tieu-lai-sau-thue-25000-ty-dong-nam-2026-737-1421540.htm', 'Báo chí'),
 'cfl_agm': ('CafeLand — Vingroup nâng mục tiêu lợi nhuận 2026 thêm 10.000 tỷ', '04/2026', 'https://cafeland.vn/tin-tuc/vingroup-bat-ngo-nang-muc-tieu-loi-nhuan-2026-them-10000-ty-tiet-lo-vinfast-da-co-lai-tai-thi-truong-viet-nam-150830.html', 'Báo chí'),
 'dnse_ceo': ('DNSE — Vingroup thông báo về vị trí Tổng giám đốc', '10/07/2026', 'https://www.dnse.com.vn/senses/tin-tuc/vingroup-thong-bao-ve-vi-tri-tong-giam-doc-35245334', 'Báo chí'),
 'nqs_ceo': ('Người Quan sát — Vingroup thông báo về vị trí Tổng Giám đốc', '10/07/2026', 'https://nguoiquansat.vn/vingroup-thong-bao-ve-vi-tri-tong-giam-doc-303228.html', 'Báo chí'),
 'vbao_hd': ('Vietbao — thù lao HĐQT Vingroup', '09/2026', 'https://vietbao.vn/ty-phu-pham-nhat-vuong-nhan-luong-0-dong-o-ca-vingroup-va-vinhomes-587804.html', 'Báo chí'),
 'mka_vf': ('Mekong ASEAN — Phạm Nhật Quân Anh làm Chủ tịch HĐQT VinFast', '25/05/2026', 'https://mekongasean.vn/con-trai-ty-phu-pham-nhat-vuong-lam-chu-tich-hdqt-vinfast-55562.html', 'Báo chí'),
 'vtt_ma': ('VietTimes — con gái ông Vượng lần đầu giữ vị trí quản trị', '08/2026', 'https://viettimes.vn/con-gai-ong-pham-nhat-vuong-lan-dau-giu-vi-tri-quan-tri-tai-he-sinh-thai-vingroup-post204166.html', 'Báo chí'),
 'vcci_lpb': ('VCCI — Tỷ phú Phạm Nhật Vượng mua gần 5% vốn LPBank', '23/06/2026', 'https://www.vcci.com.vn/news/ty-phu-pham-nhat-vuong-mua-gan-5-von-lpbank', 'Báo chí'),
 'tl_lpb': ('The Leader — Vợ chồng ông Vượng nắm gần 10% vốn LPBank', '27/07/2026', 'https://theleader.vn/vo-chong-ty-phu-pham-nhat-vuong-nam-gan-10-von-lpbank-d47027.html', 'Báo chí'),
 'vtt_vm': ('VietTimes — VinMotion vốn 1.000 tỷ, Vingroup góp 51%', '2025', 'https://viettimes.vn/he-lo-ty-le-so-huu-cua-gia-dinh-ong-pham-nhat-vuong-tai-vinspeed-post185472.html', 'Báo chí'),
 'cafef_vf': ('CafeF — VinFast huy động 14.000 tỷ trái phiếu; chia tách VinFast 6/2026', '01/09/2026', 'https://cafef.vn/vinfast-huy-dong-14000-ty-dong-trai-phieu-188260901080557382.chn', 'Báo chí'),
 'cafef_usd': ('CafeF — Vingroup phát hành 350 triệu USD trái phiếu quốc tế', '23/04/2026', 'https://cafef.vn/vingroup-phat-hanh-350-trieu-usd-trai-phieu-quoc-te-188260423222828032.chn', 'Báo chí'),
 'vcci_bond': ('VCCI (số liệu MBS) — trái phiếu doanh nghiệp tháng 4/2026', '05/2026', 'https://www.vcci.com.vn/news/ngan-hang-va-vinhomes-tiep-tuc-thong-linh-thi-truong-trai-phieu-thang-5', 'Báo chí'),
 'inv_krw': ('Investing.com — lô trái phiếu 230 tỷ won, lãi 8%', '24/10/2026', 'https://vn.investing.com/news/company-news/vingroup-cong-bo-lo-trai-phieu-230-ty-won-tai-han-quoc-lai-suat-8-2743604', 'Báo chí'),
 'vtt_krw': ('VietTimes — Vingroup phát hành thành công 230 tỷ won', '10/2026', 'https://viettimes.vn/vingroup-hut-ve-thanh-cong-230-ty-won-trai-phieu-han-quoc-post207500.html', 'Báo chí'),
 'vg_h1': ('Vingroup — Thông báo lãi suất kỳ 6 trái phiếu VICH2326001', '04/03/2026', 'https://vingroup.net/quan-he-co-dong/bai-viet/4836/thong-bao-lai-suat-ky-tinh-lai-6-cua-trai-phieu-vich2326001-ma-chung-khoan-vic123029', 'Doanh nghiệp tự công bố'),
 'vsd_h1': ('VSDC — VIC123029: trả lãi kỳ 6 và gốc', '30/07/2026', 'https://vsd.vn/en/ad/198756', 'Cơ quan lưu ký'),
 'vsd_h2': ('VSDC — VIC124003 (VICH2326002)', '2026', 'https://vsd.vn/vi/s-detail/39925', 'Cơ quan lưu ký'),
 'vsd_h3': ('VSDC — VIC124005 (VICH2326003)', '2026', 'https://vsdc.vn/vi/s-detail/40285', 'Cơ quan lưu ký'),
 'dnse_cgif': ('DNSE — Vingroup trả gần 1.100 tỷ gốc, lãi trái phiếu', '02/2026', 'https://www.dnse.com.vn/senses/tin-tuc/vingroup-thanh-toan-gan-1100-ty-dong-goc-lai-trai-phieu-35195395', 'Báo chí'),
 'bpl_h24': ('Báo Pháp luật — Vingroup tất toán VICH2426001/002/004', '05/2026', 'https://doanhnhan.baophapluat.vn/vingroup-vic-tat-toan-hang-ngan-ty-dong-trai-phieu-lan-san-mang-thiet-bi-y-te-cong-nghe-cao.html', 'Báo chí'),
 'ndt_h24': ('Người Đưa tin — Vingroup tiếp tục chi nghìn tỷ trả nợ trái phiếu', '14/05/2026', 'https://www.nguoiduatin.vn/vingroup-tiep-tuc-chi-nghin-ty-tra-no-trai-phieu-204260514150920372.htm', 'Báo chí'),
 'wiki': ('Wikipedia — Vingroup (mốc lịch sử)', 'truy cập 12/2026', 'https://en.wikipedia.org/wiki/Vingroup', 'Bách khoa mở — chỉ dùng cho mốc lịch sử'),
 'vg_ar25': ('Vingroup — Báo cáo thường niên 2025, chương 1–6 (HĐQT tr. 78–79)', '07/05/2026', 'https://ircdn.vingroup.net/storage/Uploads/0_Bao%20cao%20thuong%20nien/2025/ENG%20Vingroup%20AR25_Chap%201-6_260507.pdf', 'Doanh nghiệp tự công bố'),
 'tn_vftp': ('TechNode Global — VinFast Auto Ltd bán toàn bộ 10,369% VinFast Trading and Production', '07/09/2026', 'https://technode.global/2026/09/07/vinfasts-vietnam-factory-arm-becomes-fully-domestically-owned-after-singapore-parent-exits/', 'Báo chí'),
 'vnb_vsf': ('VnBusiness — VinSpeed thành cổ đông lớn thứ 2 tại Vingroup', '2025', 'https://vnbusiness.vn/vinspeed-vuot-chu-tich-pham-nhat-vuong-tro-thanh-co-dong-lon-thu-2-tai-vingroup.html', 'Báo chí'),
}

# ---------- thực thể ----------
E = []
def ent(i, ten, loai, **k): E.append(dict(id=i, ten=ten, loai=loai, **k))
ent('vic', 'Tập đoàn Vingroup – CTCP', 'cong_ty', ma='VIC', san='HOSE', nganh='Tập đoàn đa ngành (holding)', ngan='Vingroup', trungtam=True,
    mo_ta='Công ty mẹ của hệ sinh thái: bất động sản, công nghiệp (VinFast, VinMetal), nghỉ dưỡng, y tế, giáo dục, hạ tầng mới (VinSpeed, VinEnergo).')
ent('vig', 'CTCP Tập đoàn Đầu tư Việt Nam', 'holding', ngan='VIG', nganh='Công ty đầu tư (nắm cổ phần)', mo_ta='Cổ đông lớn nhất của Vingroup; do gia đình ông Phạm Nhật Vượng kiểm soát.')
ent('pnv', 'Phạm Nhật Vượng', 'ca_nhan', vai='Chủ tịch HĐQT Vingroup; người sáng lập')
ent('pth', 'Phạm Thu Hương', 'ca_nhan', vai='Phó Chủ tịch HĐQT Vingroup')
ent('ptha', 'Phạm Thúy Hằng', 'ca_nhan', vai='Phó Chủ tịch HĐQT Vingroup')
ent('nvq', 'Nguyễn Việt Quang', 'ca_nhan', vai='Phó Chủ tịch HĐQT kiêm Tổng Giám đốc Vingroup')
ent('ndl', 'Nguyễn Diệu Linh', 'ca_nhan', vai='Phó Chủ tịch HĐQT kiêm người phát ngôn Vingroup')
ent('adil', 'Adil Ahmad', 'ca_nhan', vai='Thành viên HĐQT độc lập Vingroup', an_vai=True)
ent('rdi', 'Ronaldo Dy-Liacco Ibasco', 'ca_nhan', vai='Thành viên HĐQT độc lập Vingroup', an_vai=True)
ent('cmj', 'Chin Michael Jaewuk', 'ca_nhan', vai='Thành viên HĐQT độc lập Vingroup', an_vai=True)
ent('lttt', 'Lê Thị Thu Thủy', 'ca_nhan', vai='Phó Chủ tịch Vingroup (theo báo chí 05/2026); không có trong danh sách HĐQT của BCTN 2025')
ent('pnqa', 'Phạm Nhật Quân Anh', 'ca_nhan', vai='Chủ tịch HĐQT VinFast từ 23/05/2026', an_vai=True)
ent('pnmh', 'Phạm Nhật Minh Hoàng', 'ca_nhan', vai='Cổ đông sáng lập VinSpeed', an_vai=True)
ent('pnma', 'Phạm Nhật Minh Anh', 'ca_nhan', vai='Thành viên HĐQT Vin New Horizon', an_vai=True)
ent('vhm', 'CTCP Vinhomes', 'cong_ty', ma='VHM', san='HOSE', nganh='Bất động sản nhà ở, khu đô thị', ngan='Vinhomes')
ent('vpl', 'CTCP Vinpearl', 'cong_ty', ma='VPL', san='HOSE', nganh='Khách sạn, nghỉ dưỡng, vui chơi, golf', ngan='Vinpearl')
ent('vre', 'CTCP Vincom Retail', 'cong_ty', ma='VRE', san='HOSE', nganh='Cho thuê trung tâm thương mại', ngan='Vincom Retail')
ent('vfs', 'VinFast Auto Ltd.', 'cong_ty', ma='VFS', san='NASDAQ', nganh='Ô tô điện, xe máy điện, xe buýt điện', ngan='VinFast')
ent('vinmetal', 'VinMetal', 'cong_ty', nganh='Thép', ngan='VinMetal')
ent('gsm', 'Green SM (GSM)', 'cong_ty', nganh='Taxi điện, gọi xe', ngan='Xanh SM')
ent('vinspeed', 'CTCP Đầu tư và Phát triển Đường sắt cao tốc VinSpeed', 'cong_ty', nganh='Đường sắt tốc độ cao', ngan='VinSpeed')
ent('vinenergo', 'CTCP Năng lượng VinEnergo', 'cong_ty', nganh='Điện mặt trời, gió, hydro xanh, pin lưu trữ', ngan='VinEnergo')
ent('vefac', 'VEFAC (Trung tâm Hội chợ Triển lãm Việt Nam)', 'cong_ty', ma='VEF', san='UPCoM', nganh='Trung tâm triển lãm, quản lý sân vận động', ngan='VEFAC')
ent('vnh', 'Vin New Horizon', 'cong_ty', nganh='Nhà ở cho người cao tuổi', ngan='Vin New Horizon')
ent('ytgd', 'Vinmec · Vinschool · VinUni', 'cong_ty', nganh='Bệnh viện, phổ thông, đại học (hoạt động phi lợi nhuận)', ngan='Y tế – Giáo dục')
ent('vinbus', 'VinBus', 'cong_ty', nganh='Xe buýt điện phi lợi nhuận', ngan='VinBus')
ent('vculture', 'V-Culture', 'cong_ty', nganh='Văn hóa', ngan='V-Culture')
ent('vinmotion', 'VinMotion', 'cong_ty', nganh='Người máy đa năng', ngan='VinMotion')
ent('lpb', 'Ngân hàng TMCP Lộc Phát Việt Nam', 'ngan_hang', ma='LPB', san='HOSE', nganh='Ngân hàng', ngan='LPBank')

# ---------- quan hệ ----------
R = []
def rel(a, b, loai, ty=None, ngay='', src=(), tin='cao', ghi='', **k):
    R.append(dict(tu=a, den=b, loai=loai, ty_le=ty, ngay=ngay, nguon=list(src), tin_cay=tin, ghi_chu=ghi, **k))
T1 = ('tcbs0926',)
# cổ đông của VIC
rel('vig', 'vic', 'so_huu', 32.59, 'CBTT gần nhất trước 29/09/2026', T1)
rel('vinspeed', 'vic', 'so_huu', 10.79, 'CBTT gần nhất trước 29/09/2026', T1, ghi='Sở hữu chéo: Vingroup cũng nắm 10% VinSpeed.')
rel('pnv', 'vic', 'so_huu', 9.10, 'CBTT gần nhất trước 29/09/2026', T1)
rel('pth', 'vic', 'so_huu', 4.43, 'CBTT gần nhất trước 29/09/2026', T1)
rel('ptha', 'vic', 'so_huu', 2.96, 'CBTT gần nhất trước 29/09/2026', T1)
rel('vinenergo', 'vic', 'so_huu', None, '2025', ('fa_ve', 'inv_vs'), 'trung_binh',
    'Nhận cổ phiếu VIC do ông Vượng chuyển nhượng để góp vốn (2025). Tỷ lệ hiện tại chưa xác minh từ nguồn mới nhất.')
# cổ đông VIG
for p, t in (('pnv', 94.80), ('pth', 2.63), ('ptha', 2.57)):
    rel(p, 'vig', 'so_huu', t, 'hồ sơ ứng viên HĐQT, 04/2026', ('vg_dh',), 'trung_binh', 'Cần đối chiếu lại với văn bản gốc trong hồ sơ ĐHĐCĐ.')
# cổ đông VinSpeed
rel('pnv', 'vinspeed', 'so_huu', 51, 'khi thành lập 05/2025', ('vnx_vs', 'vnb_vs'))
rel('vig', 'vinspeed', 'so_huu', 35, 'khi thành lập 05/2025', ('vnx_vs',))
rel('vic', 'vinspeed', 'so_huu', 10, '31/03/2026', T1, ghi='Không hợp nhất.')
rel('pnqa', 'vinspeed', 'so_huu', 0.5, 'khi thành lập 05/2025', ('vnb_vsf',), 'trung_binh', 'Nguồn khác ghi 1% mỗi người, hoặc bà Phạm Thúy Hằng 3% — xem mục Đối chiếu.')
rel('pnmh', 'vinspeed', 'so_huu', 0.5, 'khi thành lập 05/2025', ('vnb_vsf',), 'trung_binh', 'Như trên.')
# VIC → công ty con / liên kết (TCBS, 31/03/2026)
for b, t, g in (('vhm', 73.5, 'Hợp nhất.'), ('vpl', 85.6, 'Hợp nhất.'), ('vre', 18.8, 'Công ty liên kết, không hợp nhất.'),
                ('vfs', 50.7, 'Hợp nhất. VinFast niêm yết Nasdaq.'), ('vinmetal', 98.0, ''), ('gsm', 5.0, ''),
                ('vinenergo', 19.0, 'Không hợp nhất.'), ('vefac', 85.0, ''), ('vnh', 65.0, ''), ('vinbus', 100, ''), ('vculture', 10.0, '')):
    rel('vic', b, 'so_huu', t, '31/03/2026', T1, ghi=g)
rel('vic', 'ytgd', 'so_huu', None, '31/03/2026', T1, ghi='Báo cáo chỉ ghi khoảng 61,4–100% cho nhóm này.', ty_le_chu='61,4–100%')
rel('vic', 'vinmotion', 'so_huu', 51, 'khi thành lập', ('vtt_vm',), 'trung_binh')
# LPBank
rel('pnv', 'lpb', 'so_huu', 4.894, '23/06/2026', ('vcci_lpb',))
rel('pth', 'lpb', 'so_huu', 4.97, '27/07/2026', ('tl_lpb',))
rel('pnv', 'gsm', 'gop_von', None, '06/2026', ('vcci_lpb',), 'trung_binh', 'Nguồn nói ông Vượng có góp vốn vào GSM; không nêu tỷ lệ.')
# lãnh đạo
rel('pnv', 'vic', 'lanh_dao', ngay='hiện tại', src=('vbao_hd',), chuc='Chủ tịch HĐQT')
rel('nvq', 'vic', 'lanh_dao', ngay='nhiệm kỳ 2026–2031, từ 10/07/2026', src=('dnse_ceo', 'nqs_ceo'), chuc='Phó Chủ tịch kiêm Tổng Giám đốc')
rel('pth', 'vic', 'lanh_dao', ngay='2026', src=('vbao_hd', 'vg_ar25'), chuc='Phó Chủ tịch HĐQT')
rel('ptha', 'vic', 'lanh_dao', ngay='2026', src=('vbao_hd', 'vg_ar25'), chuc='Phó Chủ tịch HĐQT')
rel('ndl', 'vic', 'lanh_dao', ngay='BCTN 2025, công bố 07/05/2026', src=('vg_ar25',), chuc='Phó Chủ tịch HĐQT, người phát ngôn')
for _i in ('adil', 'rdi', 'cmj'):
    rel(_i, 'vic', 'lanh_dao', ngay='BCTN 2025, công bố 07/05/2026', src=('vg_ar25',), chuc='Thành viên HĐQT độc lập')
rel('lttt', 'vic', 'lanh_dao', ngay='05/2026', src=('mka_vf',), tin='trung_binh', chuc='Phó Chủ tịch',
    ghi='BCTN 2025 (07/05/2026) liệt kê 8 thành viên HĐQT, không có tên bà Thủy. Chức danh có thể thuộc ban điều hành hoặc VinFast; cần đối chiếu văn bản gốc.')
rel('pnqa', 'vfs', 'lanh_dao', ngay='từ 23/05/2026', src=('mka_vf',), chuc='Chủ tịch HĐQT')
rel('pnv', 'vinspeed', 'lanh_dao', ngay='2025', src=('vnb_vsf',), tin='trung_binh', chuc='Tổng giám đốc, đại diện pháp luật (theo nguồn)')
rel('pnma', 'vnh', 'lanh_dao', ngay='BCQT 6T/2026', src=('vtt_ma',), chuc='Thành viên HĐQT')
# gia đình (chỉ những gì báo chí ghi rõ)
rel('pth', 'pnv', 'gia_dinh', ngay='', src=('tl_lpb',), chuc='Vợ')
rel('pnqa', 'pnv', 'gia_dinh', ngay='', src=('vnx_vs',), chuc='Con trai')
rel('pnmh', 'pnv', 'gia_dinh', ngay='', src=('vnx_vs',), chuc='Con trai')
rel('pnma', 'pnv', 'gia_dinh', ngay='', src=('vtt_ma',), chuc='Con gái')
# kinh doanh
rel('gsm', 'vfs', 'kinh_doanh', ngay='2025–2026', src=T1, chuc='Khách mua xe ổn định của VinFast')
rel('vic', 'vpl', 'bao_dam', ngay='16/04/2026', src=('cafef_usd',), chuc='Cổ phiếu VPL là quyền chọn nhận của trái phiếu 350 triệu USD')
rel('vic', 'vhm', 'bao_dam', ngay='10/2026', src=('inv_krw',), chuc='Cổ phiếu VHM/VPL làm tài sản bảo đảm trái phiếu 230 tỷ won')

def F(chi_tieu, gia_tri, don_vi, ky, src, tin='cao', ghi='', cach=''):
    return dict(chi_tieu=chi_tieu, gia_tri=gia_tri, don_vi=don_vi, ky=ky, nguon=list(src), tin_cay=tin, ghi_chu=ghi, cach_tinh=cach)

tai_chinh = {
 'chinh': [
  F('Doanh thu thuần', 372499, 'tỷ đồng', '9T/2026', ('tcbs1126', 'vb1126'), ghi='Gấp 2,2 lần cùng kỳ'),
  F('Lợi nhuận sau thuế', 43665, 'tỷ đồng', '9T/2026', ('tcbs1126', 'vb1126'), ghi='Đạt 125% kế hoạch năm'),
  F('Tổng tài sản', 1619000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('Tổng nợ vay', 390000, 'tỷ đồng', '30/09/2026', ('tcbs1126',), ghi='Lãi bình quân 11,0%, kỳ hạn bình quân 3,0 năm'),
 ],
 'quy': [  # doanh thu thuần theo quý
  dict(ky='6T/2025', gia_tri=130476, so_quy=2, nguon=['vt0925'], ghi='Báo chỉ nêu tổng 6 tháng'),
  dict(ky='Q3/2025', gia_tri=39135, nguon=['vcci0226', 'vt0925'], cach_tinh='= cả năm 2025 (332.770) − 6T/2025 (130.476) − Q4/2025 (163.159)', tin_cay='trung_binh'),
  dict(ky='Q4/2025', gia_tri=163159, nguon=['vcci0226']),
  dict(ky='Q1/2026', gia_tri=104352, nguon=['tcbs1126']),
  dict(ky='Q2/2026', gia_tri=117936, nguon=['tcbs1126', 'vnx0726']),
  dict(ky='Q3/2026', gia_tri=150579, nguon=['tcbs1126']),
 ],
 'kqkd': [
  F('Doanh thu thuần', 150579, 'tỷ đồng', 'Q3/2026', ('tcbs1126',), ghi='+285% so với Q3/2025'),
  F('Lãi gộp', 49447, 'tỷ đồng', 'Q3/2026', ('tcbs1126',), ghi='Biên gộp 32,8%'),
  F('Lợi nhuận trước thuế', 29936, 'tỷ đồng', 'Q3/2026', ('tcbs1126',)),
  F('LNST cổ đông công ty mẹ', 22354, 'tỷ đồng', 'Q3/2026', ('tcbs1126',), ghi='Q3/2025: 640'),
  F('Lợi nhuận trước thuế', 64336, 'tỷ đồng', '9T/2026', ('tcbs1126',), ghi='+324%'),
  F('LNST cổ đông công ty mẹ', 38342, 'tỷ đồng', '9T/2026', ('tcbs1126',), ghi='+474%'),
  F('EBITDA điều chỉnh', 114303, 'tỷ đồng', '9T/2026', ('tcbs1126',), ghi='+82,6%'),
  F('Doanh thu tài chính (bán buôn, hợp tác KD)', 31197, 'tỷ đồng', '9T/2026', ('tcbs1126',), ghi='TCBS xếp vào rủi ro chất lượng lợi nhuận'),
  F('Doanh thu thuần', 332770, 'tỷ đồng', 'Năm 2025', ('vcci0226',), ghi='+76%; số CBTT, xem Đối chiếu'),
  F('Lợi nhuận trước thuế', 26300, 'tỷ đồng', 'Năm 2025', ('tbtc0126',)),
  F('Lợi nhuận sau thuế', 11146, 'tỷ đồng', 'Năm 2025', ('tbtc0126',), ghi='+111%'),
 ],
 'mang_rows': [  # TCBS 16/11/2026
  dict(mang='Bất động sản (Vinhomes)', doanh_thu=232600, lai_gop=137710, bien=61.0, tang=234, nguon=['tcbs1126']),
  dict(mang='Công nghiệp (VinFast)', doanh_thu=97884, lai_gop=-41123, bien=-25.6, tang=93, nguon=['tcbs1126']),
  dict(mang='Nghỉ dưỡng (Vinpearl)', doanh_thu=10746, lai_gop=5856, bien=54.5, tang=28, nguon=['tcbs1126'], ghi='Lãi gộp điều chỉnh'),
  dict(mang='Giáo dục', doanh_thu=5163, lai_gop=None, bien=None, tang=12, nguon=['tcbs1126']),
  dict(mang='Y tế (Vinmec)', doanh_thu=4689, lai_gop=None, bien=None, tang=22, nguon=['tcbs1126']),
 ],
 'can_doi': [
  F('Tổng tài sản', 1619000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('Vốn chủ sở hữu', 236000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('Tổng nợ phải trả', 1383000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('  trong đó người mua trả trước', 183000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('Tổng nợ vay', 390000, 'tỷ đồng', '30/09/2026', ('tcbs1126',)),
  F('Nợ ròng / EBITDA', 2.2, 'lần', '30/09/2026', ('tcbs1126',), ghi='Theo cách tính công ty; TCBS chuẩn hóa: 7,1 lần (06/2026)'),
  F('Tổng nợ phải trả', 1230000, 'tỷ đồng', '30/06/2026', ('rfa0826',), 'trung_binh', 'Báo ghi "gần 1.230.000"'),
  F('Tổng tài sản', 1120000, 'tỷ đồng', '31/12/2025', ('tbtc0126',)),
 ],
 'tinh_ra': [  # chỉ tiêu tự tính, công thức minh bạch
  dict(chi_tieu='Nợ phải trả / Vốn chủ sở hữu', cong_thuc='1.383.000 / 236.000', ket_qua=5.86, don_vi='lần', ky='30/09/2026'),
  dict(chi_tieu='Vốn chủ sở hữu / Tổng tài sản', cong_thuc='236.000 / 1.619.000', ket_qua=14.6, don_vi='%', ky='30/09/2026'),
  dict(chi_tieu='Nợ vay / Vốn chủ sở hữu', cong_thuc='390.000 / 236.000', ket_qua=1.65, don_vi='lần', ky='30/09/2026'),
  dict(chi_tieu='Tăng tổng tài sản trong 9 tháng', cong_thuc='1.619.000 / 1.120.000 − 1', ket_qua=44.6, don_vi='%', ky='31/12/2025 → 30/09/2026'),
 ],
}

no_vay = {
 'co_cau_0626': dict(ky='30/06/2026', nguon=['tcbs0926'], tong=355810, ngan_han=135759, dai_han=220051,
   loai=[('Trái phiếu trong nước', 30.8), ('Vay hợp vốn', 28.6), ('Hạn mức ngân hàng quay vòng', 22.2), ('Vay dài hạn ngân hàng', 11.7), ('Trái phiếu hoán đổi', 2.9), ('Khác', 3.8)],
   tien_te=[('VND', 81.9), ('USD', 16.7), ('Khác', 1.4)], lai=[('Cố định', 49), ('Thả nổi', 51)],
   dao_han_12t=137577, ghi='Trong 137.577 tỷ đáo hạn 12 tháng có 79.635 tỷ là hạn mức quay vòng. Mỗi 1 điểm % lãi suất tăng ≈ +1.800 tỷ chi phí lãi/năm (TCBS).'),
 'co_cau_0926': dict(ky='30/09/2026', nguon=['tcbs1126'], tong=390000, lai_bq=11.0, ky_han_bq=3.0, vnd=83, trai_phieu_trong_nuoc=38),
 'du_no_trai_phieu': F('Dư nợ trái phiếu', 120000, 'tỷ đồng', '05/2026', ('ndt_h24',), 'trung_binh', 'Báo ghi "hơn 120.000 tỷ"'),
 'trai_phieu': [
  dict(ma='KRW 230 tỷ won', loai='Quốc tế, riêng lẻ tại Hàn Quốc', quy_mo='230 tỷ won (≈4.500 tỷ đồng)', lai='8%/năm cố định', ky_han='3 năm', phat_hanh='CBTT 24/10/2026', dao_han='≈10/2029 (tính: 3 năm)', bao_dam='Cổ phiếu VHM và/hoặc VPL', trang_thai='Đang lưu hành', nguon=['inv_krw', 'vtt_krw']),
  dict(ma='VICD2328003', loai='Quốc tế, niêm yết Vienna MTF', quy_mo='350 triệu USD (1.750 TP × 200.000 USD)', lai='5,5%/năm (số liệu MBS)', ky_han='5 năm', phat_hanh='16/04/2026', dao_han='16/04/2031', bao_dam='Quyền chọn nhận cổ phiếu VPL', trang_thai='Đang lưu hành', nguon=['cafef_usd', 'vcci_bond']),
  dict(ma='VICH2326002 (VIC124003)', loai='Ra công chúng, niêm yết HNX', quy_mo='—', lai='—', ky_han='—', phat_hanh='24/01/2024 (suy từ lịch trả lãi)', dao_han='—', bao_dam='—', trang_thai='Đang lưu hành; đã trả lãi kỳ 5 (24/07/2026)', nguon=['vsd_h2']),
  dict(ma='VICH2326003 (VIC124005)', loai='Ra công chúng, niêm yết HNX', quy_mo='2.000 tỷ (20 triệu TP × 100.000 đ)', lai='15% hai kỳ đầu, sau đó 4,5% + lãi tham chiếu', ky_han='—', phat_hanh='—', dao_han='—', bao_dam='—', trang_thai='Đang lưu hành', nguon=['vsd_h3']),
  dict(ma='VICH2326001 (VIC123029)', loai='Ra công chúng, niêm yết HNX', quy_mo='—', lai='9,7%/năm (kỳ 6)', ky_han='—', phat_hanh='—', dao_han='14/09/2026', bao_dam='—', trang_thai='Đã trả gốc 14/09/2026', nguon=['vg_h1', 'vsd_h1']),
  dict(ma='VICH2426004', loai='Riêng lẻ', quy_mo='2.000 tỷ', lai='12,5%/năm', ky_han='24 tháng', phat_hanh='13/05/2024', dao_han='13/05/2026', bao_dam='—', trang_thai='Đã tất toán', nguon=['ndt_h24']),
  dict(ma='VICH2426003', loai='Riêng lẻ', quy_mo='2.000 tỷ', lai='—', ky_han='24 tháng', phat_hanh='05/2024', dao_han='07/05/2026', bao_dam='—', trang_thai='Đã tất toán', nguon=['ndt_h24']),
  dict(ma='VICH2426001, VICH2426002', loai='Riêng lẻ', quy_mo='2 × 2.000 tỷ', lai='12,5%/năm', ky_han='24 tháng', phat_hanh='04/2024', dao_han='10/04 và 17/04/2026', bao_dam='—', trang_thai='Đã tất toán', nguon=['cafef_usd', 'bpl_h24']),
  dict(ma='VICGIFB1626002', loai='Bảo lãnh bởi CGIF', quy_mo='1.050 tỷ', lai='8,5%/năm', ky_han='10 năm', phat_hanh='—', dao_han='23/02/2026', bao_dam='Bảo lãnh CGIF', trang_thai='Đã tất toán', nguon=['dnse_cgif']),
 ],
}

su_kien = [
 ('1993-08-08', 'Thành lập Technocom tại Ukraine (mì Mivina)', 'lich_su', ('wiki',)),
 ('2007', 'Niêm yết trên HOSE (mã VIC)', 'von', ('wiki',)),
 ('2010-02', 'Bán nhà máy Technocom và thương hiệu Mivina cho Nestlé', 'thoai_von', ('wiki',)),
 ('2017-09', 'Khởi công nhà máy ô tô VinFast', 'mo_rong', ('wiki',)),
 ('2018-05', 'Niêm yết 10% Vinhomes trên HOSE', 'von', ('wiki',)),
 ('2019-05', 'SK Group mua 6,1% cổ phần với 1 tỷ USD', 'von', ('wiki',)),
 ('2023-08', 'VinFast niêm yết', 'von', ('wiki',)),
 ('2025-05-06', 'Thành lập VinSpeed, vốn 6.000 tỷ đồng', 'mo_rong', ('vnb_vs',)),
 ('2025-11', 'Công bố ba công ty văn hóa: V-Culture Talents, V-Film Cinema, V-Spirit', 'mo_rong', ('wiki',)),
 ('2026-01-30', 'Công bố KQKD 2025: doanh thu 332.770 tỷ, LNST 11.146 tỷ', 'ket_qua', ('tbtc0126', 'vcci0226')),
 ('2026-02-23', 'Tất toán trái phiếu VICGIFB1626002 (1.050 tỷ)', 'no', ('dnse_cgif',)),
 ('2026-04-16', 'Phát hành 350 triệu USD trái phiếu quốc tế VICD2328003', 'no', ('cafef_usd',)),
 ('2026-04', 'ĐHĐCĐ thường niên: bầu HĐQT nhiệm kỳ 2026–2031 (8 thành viên); nâng kế hoạch lợi nhuận 2026', 'quan_tri', ('vs_agm', 'cfl_agm')),
 ('2026-05-13', 'Tất toán VICH2426004 (2.000 tỷ, lãi 12,5%)', 'no', ('ndt_h24',)),
 ('2026-05-23', 'Phạm Nhật Quân Anh làm Chủ tịch HĐQT VinFast', 'quan_tri', ('mka_vf',)),
 ('2026-06', 'Chia tách VinFast, lập công ty con VinFast Việt Nam', 'tai_cau_truc', ('cafef_vf',)),
 ('2026-06-23', 'Ông Phạm Nhật Vượng nắm 4,894% LPBank', 'von', ('vcci_lpb',)),
 ('2026-06-30', 'VinFast Auto Ltd hoàn tất bán toàn bộ 10,369% VinFast Trading and Production cho nhóm nhà đầu tư trong nước, giá 530 triệu USD', 'tai_cau_truc', ('tn_vftp',)),
 ('2026-07-10', 'Tái bổ nhiệm Tổng Giám đốc Nguyễn Việt Quang, nhiệm kỳ 2026–2031', 'quan_tri', ('dnse_ceo',)),
 ('2026-07-27', 'Bà Phạm Thu Hương nắm 4,97% LPBank; nhóm liên quan ≈9,86%', 'von', ('tl_lpb',)),
 ('2026-09-14', 'Trả gốc trái phiếu ra công chúng VICH2326001', 'no', ('vsd_h1',)),
 ('2026-10-24', 'Công bố trái phiếu 230 tỷ won, lãi 8%, bảo đảm bằng cổ phiếu VHM/VPL', 'no', ('inv_krw',)),
 ('2026-10-31', 'KQKD Q3/2026: doanh thu 150.579 tỷ, LNST 22.760 tỷ; 9T vượt kế hoạch năm', 'ket_qua', ('tcbs1126',)),
]
su_kien = [dict(ngay=a, noi_dung=b, loai=c, nguon=list(d)) for a, b, c, d in su_kien]

doi_chieu = [
 dict(chi_tieu='Doanh thu thuần 2025', cac_so=[('332.770 tỷ', 'BCTC Q4/2025 công bố 30/01/2026', 'vcci0226'), ('331.838 tỷ', 'BCTC kiểm toán (TCBS dẫn)', 'tcbs0926'), ('332.808 tỷ', 'Mekong ASEAN', 'mka0126')], ket_luan='Ưu tiên số kiểm toán 331.838 tỷ; số 332.770 là số trước kiểm toán.'),
 dict(chi_tieu='Doanh thu Q4/2025', cac_so=[('163.159 tỷ', 'VCCI', 'vcci0226'), ('163.173 tỷ', 'Mekong ASEAN', 'mka0126')], ket_luan='Chênh 14 tỷ; cần đối chiếu bảng KQKD gốc.'),
 dict(chi_tieu='LNST cổ đông mẹ 9T/2026', cac_so=[('38.342 tỷ', 'Số 9T (TCBS)', 'tcbs1126'), ('39.633 tỷ', 'Cộng 3 quý: 7.276 + 10.003 + 22.354', 'tcbs1126')], ket_luan='Chính TCBS ghi nhận độ lệch; có thể do điều chỉnh hồi tố.'),
 dict(chi_tieu='LNST 6T/2026', cac_so=[('20.375 tỷ', 'VnExpress', 'vnx0726'), ('43.665 − 22.760 = 20.905 tỷ', 'Tính ngược từ 9T và Q3 (TCBS)', 'tcbs1126')], ket_luan='Lệch 530 tỷ — dấu hiệu số quý trước đã được điều chỉnh.'),
 dict(chi_tieu='Phó Chủ tịch Vingroup', cac_so=[('có bà Lê Thị Thu Thủy', 'Mekong ASEAN 25/05/2026', 'mka_vf'), ('4 Phó Chủ tịch HĐQT: Phạm Thúy Hằng, Phạm Thu Hương, Nguyễn Diệu Linh, Nguyễn Việt Quang', 'BCTN 2025, tr. 78', 'vg_ar25')], ket_luan='Ưu tiên BCTN cho danh sách HĐQT; chức danh của bà Thủy cần văn bản gốc.'),
 dict(chi_tieu='Cổ đông nhỏ của VinSpeed', cac_so=[('mỗi con trai 0,5%', 'VnBusiness', 'vnb_vsf'), ('mỗi con trai 1%', 'VnExpress International', 'vnx_vs'), ('bà Phạm Thúy Hằng 3%', 'The Investor (sau tăng vốn)', 'inv_vs')], ket_luan='Cơ cấu có thể đã đổi sau các lần tăng vốn; cần đăng ký doanh nghiệp mới nhất.'),
]

chua_co = [
 'Danh sách đầy đủ công ty con, liên kết kèm tỷ lệ trong thuyết minh BCTC Q3/2026 (hiện dùng bảng TCBS, ngày 31/03/2026).',
 'Giao dịch với bên liên quan (mua bán, cho vay, bảo lãnh giữa VIC – VIG – VinFast – VinSpeed) từ thuyết minh BCTC.',
 'Tỷ lệ của VIG tại VinFast và cấu trúc quyền biểu quyết của VinFast: cần mục 7 (Major Shareholders) trong 20-F năm 2025 nộp SEC ngày 30/04/2026.',
 'Nghị quyết ĐHĐCĐ 23/04/2026 gốc để xác nhận 8 thành viên HĐQT nhiệm kỳ 2026–2031 (hiện lấy theo BCTN 2025 công bố 07/05/2026).',
 'Quy mô, lãi suất, ngày đáo hạn đầy đủ của từng lô trái phiếu trong nước đang lưu hành (dữ liệu HNX).',
 'Ngân hàng cho vay và tài sản bảo đảm theo từng khoản vay.',
 'Nhà cung cấp và khách hàng lớn: doanh nghiệp Việt Nam hầu như không công bố.',
]

dn = dict(
  phien_ban='2026-12-21', ten='Tập đoàn Vingroup – CTCP', ma='VIC', san='HOSE', trung_tam='vic',
  gioi_thieu='Công ty mẹ của 20 đơn vị trong bản đồ này: bất động sản, ô tô điện, thép, nghỉ dưỡng, y tế, giáo dục, đường sắt tốc độ cao và năng lượng. Gia đình người sáng lập kiểm soát qua ba lớp sở hữu.',
  kiem_soat=dict(nhom=['pnv','pth','ptha','pnqa','pnmh','pnma'], ten_nhom='Gia đình người sáng lập', chu_thich_co_dong='Theo công bố gần nhất trước 29/09/2026.', nguon_co_dong=['tcbs0926'],
    ghi_chu='Cách tính cho ông Vượng: trực tiếp 9,10% + qua VIG 94,8% × 32,59% + qua VinSpeed (51% trực tiếp và 35% qua VIG) × 10,79%. Bỏ qua vòng VIC → VinSpeed → VIC. VinEnergo chưa tính vì thiếu tỷ lệ. Cơ cấu VIG từ hồ sơ ĐHĐCĐ 04/2026, cơ cấu VinSpeed lúc thành lập.', nguon=['vg_dh','vnx_vs']),
  luu_y='Bản xem trước. Chỉ dùng thông tin đã công bố công khai. Không phải khuyến nghị đầu tư.',
  nguon={k: dict(ten=v[0], ngay=v[1], url=v[2], loai=v[3]) for k, v in S.items()},
  thuc_the=E, quan_he=R, tai_chinh=tai_chinh, no_vay=no_vay, su_kien=su_kien, doi_chieu=doi_chieu, chua_co=chua_co,
  hoat_dong=[
   F('Ô tô VinFast bàn giao', 177697, 'xe', '9T/2026', ('tcbs1126',), ghi='+71%, thị phần ≈36%'),
   F('Xe máy điện bàn giao', 710584, 'xe', '9T/2026', ('tcbs1126',), ghi='+203%, thị phần ≈26%'),
   F('Đêm phòng Vinpearl bán ra', 2.24, 'triệu đêm', '9T/2026', ('tcbs1126',), ghi='+20%'),
   F('Dòng tiền kinh doanh Vinhomes', 181070, 'tỷ đồng', '9T/2026', ('cafef1226',)),
   F('Doanh số BĐS chưa ghi nhận', 186400, 'tỷ đồng', '31/12/2025', ('tbtc0126',)),
  ],
  rui_ro=[
   dict(muc='Áp lực đáo hạn', noi_dung='137.577 tỷ nợ vay (38%) đáo hạn trong 12 tháng tính từ 30/06/2026.', nguon=['tcbs0926']),
   dict(muc='Lỗ của mảng công nghiệp', noi_dung='VinFast lỗ gộp 41.123 tỷ trong 9T/2026; biên gộp −25,6% (cùng kỳ −38,5%).', nguon=['tcbs1126']),
   dict(muc='Chất lượng lợi nhuận', noi_dung='31.197 tỷ doanh thu tài chính 9T/2026 đến từ bán buôn và hợp tác kinh doanh; lợi nhuận phụ thuộc tiến độ bàn giao BĐS.', nguon=['tcbs1126']),
   dict(muc='Đòn bẩy', noi_dung='Nợ ròng/EBITDA 2,7 lần theo cách tính công ty nhưng 7,1 lần theo cách chuẩn hóa của TCBS (06/2026).', nguon=['tcbs0926']),
   dict(muc='Tập trung quyền kiểm soát', noi_dung='Quyết định đầu tư lớn phụ thuộc người sáng lập; sở hữu chéo VIC ↔ VinSpeed.', nguon=['tcbs0926']),
   dict(muc='Định giá', noi_dung='P/B 10,5 lần so với trung bình 2,6 lần giai đoạn 2020–2024 (tại 29/09/2026).', nguon=['tcbs0926']),
  ],
)
tc=dn['tai_chinh']
tc['chu_thich_quy']='Năm 2025 báo chí chỉ nêu gộp 6 tháng đầu, nên cột đầu là hai quý.'
tc['mang']=dict(ky='9 tháng 2026', chu_thich='Bất động sản gánh lợi nhuận; công nghiệp vẫn lỗ gộp.', nguon=['tcbs1126'], ghi='Thương mại dịch vụ và khách sạn riêng lẻ không có trong nguồn.', rows=tc.pop('mang_rows'))
tc['can_doi_bd']=dict(ky='30/09/2026', tong=1619000, phan=[['Nợ vay',390000],['Người mua trả trước',183000],['Nợ phải trả khác',1383000-390000-183000],['Vốn chủ sở hữu',236000]], nguon=['tcbs1126'], ghi='"Nợ phải trả khác" = tổng nợ phải trả − nợ vay − người mua trả trước, tự tính.')
for f in tc['can_doi']:
    if f['ky']=='30/09/2026' and f['don_vi']!='lần': f['an_trong_bang']=True
nv=dn['no_vay'];a=nv.pop('co_cau_0626');b=nv.pop('co_cau_0926');d=nv.pop('du_no_trai_phieu')
nv['co_cau']=dict(ky=a['ky'], chu_thich=f"Tổng nợ vay 355.810 tỷ tại {a['ky']}; 390.000 tỷ tại {b['ky']}.", nguon=['tcbs0926','tcbs1126'], loai=a['loai'], tien_te=a['tien_te'], lai=a['lai'], ghi=a['ghi'],
  dong=[[f"Ngắn hạn / dài hạn, {a['ky']}", '135.759 / 220.051'], ['Đáo hạn trong 12 tháng', '137.577', None, None, True],
        [f"Lãi bình quân, kỳ hạn bình quân, {b['ky']}", '11% · 3 năm'], [f"Trái phiếu trong nước / nợ vay, {b['ky']}", '38%'],
        [f"Dư nợ trái phiếu, {d['ky']}", '> 120.000', d['nguon'], 'trung_binh']])
nv['chu_thich_tp']='9 lô có công bố: 4 đang lưu hành, 5 đã đáo hạn hoặc tất toán trong năm 2026. Năm 2025 tập đoàn phát hành 11 lô trong nước, lãi 11–12,5%.'
nv['nguon_tp']=['dnse_cgif']
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(dn, open(OUT, 'w'), ensure_ascii=False, indent=1)
# kiểm tra toàn vẹn
ids = {e['id'] for e in E}
for r in R:
    assert r['tu'] in ids and r['den'] in ids, r
    for s in r['nguon']: assert s in S, s
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'nguon' and isinstance(v, list):
                for s in v: assert s in S, s
            else: walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(dn)
print('ok', len(E), 'thực thể', len(R), 'quan hệ', len(S), 'nguồn', os.path.getsize(OUT), 'byte')
