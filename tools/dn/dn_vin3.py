# Ba công ty con niêm yết của Vingroup: VHM, VRE, VPL
from dnlib import Ho
TCBS = ('tcbs0926', 'TCBS — Báo cáo phân tích lần đầu VIC (cơ cấu sở hữu công ty con tại 31/03/2026)', '29/09/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/09/20260929_VIC_Initiation_Report.pdf', 'Công ty chứng khoán')
def vic(h):
    h.src(*TCBS)
    h.ent('vic', 'Tập đoàn Vingroup – CTCP', 'holding', ma='VIC', ngan='Vingroup')
    h.ent('pnv', 'Phạm Nhật Vượng', 'ca_nhan', vai='Chủ tịch HĐQT Vingroup; người sáng lập')
    h.rel('pnv', 'vic', 'lanh_dao', src=('tcbs0926',), chuc='Chủ tịch HĐQT Vingroup')

# ---------- VHM
h = Ho('VHM', 'CTCP Vinhomes', 'vinhomes.json', phien_ban='2026-12-22'); F = Ho.F; vic(h)
h.src('bpl1026', 'Báo Pháp luật — Vinhomes: lợi nhuận 9 tháng vượt 75.000 tỷ, gấp gần 5 lần', '30/10/2026', 'https://doanhnhan.baophapluat.vn/vinhomes-vhm-loi-nhuan-9-thang-vuot-75-000-ty-dong-gap-gan-5-lan-cung-ky.html')
h.src('cafef1226', 'CafeF — Vinhomes lên kế hoạch phát hành 9.000 tỷ trái phiếu', '12/2026', 'https://cafef.vn/vinhomes-len-ke-hoach-phat-hanh-9000-ty-dong-trai-phieu-188261214115711942.chn')
h.src('vb_cc', 'Vietbao — Vinhomes lập công ty con gần 3.700 tỷ để kinh doanh bất động sản', '12/2026', 'https://vietbao.vn/vinhomes-lap-cong-ty-con-gan-3700-ty-de-kinh-doanh-bat-dong-san-617628.html')
h.d['gioi_thieu'] = 'Nhà phát triển bất động sản nhà ở lớn nhất Việt Nam, công ty con của Vingroup (73,5%). Năm 2026 lợi nhuận tăng gần 5 lần nhờ bàn giao các đại dự án; doanh số đã bán chưa ghi nhận 185.600 tỷ.'
h.ent('vhm', 'CTCP Vinhomes', 'cong_ty', ma='VHM', san='HOSE', nganh='Bất động sản nhà ở, khu đô thị', ngan='Vinhomes', trungtam=True)
h.rel('vic', 'vhm', 'so_huu', 73.5, '31/03/2026', ('tcbs0926',))
h.d['kiem_soat'] = dict(nhom=['vic'], ten_nhom='Tập đoàn Vingroup', chu_thich_co_dong='Theo TCBS, tại 31/03/2026.', nguon_co_dong=['tcbs0926'],
    ghi_chu='Vingroup nắm 73,5%; ông Phạm Nhật Vượng kiểm soát Vingroup. Xem hồ sơ VIC để biết chuỗi sở hữu phía trên.', nguon=['tcbs0926'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần hợp nhất', 202586, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+302%'),
               F('Lợi nhuận sau thuế hợp nhất', 75059, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+390%; vượt kế hoạch lợi nhuận năm'),
               F('Tổng tài sản', 1339199, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+69% từ đầu năm'),
               F('Doanh số chưa ghi nhận', 185600, 'tỷ đồng', '30/09/2026', ('bpl1026',))]
tc['quy'] = [dict(ky='6T/2026', gia_tri=117222, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (202.586) − Q3 (85.364)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=85364, nguon=['bpl1026'], ghi='+420%')]
tc['kqkd'] = [F('Doanh thu thuần', 85364, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+420%'),
              F('Lợi nhuận gộp', 51490, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Biên gộp 60,3%'),
              F('Lợi nhuận sau thuế', 23021, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+419%'),
              F('Doanh thu gồm hợp tác kinh doanh và bán buôn', 232593, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='≈82% kế hoạch năm'),
              F('Lợi nhuận sau thuế', 75059, 'tỷ đồng', '9T/2026', ('bpl1026',))]
tc['can_doi'] = [F('Vốn chủ sở hữu', 307792, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+24%')]
h.d['hoat_dong'] = [F('Doanh số bán hàng', 219600, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+35%'), F('Doanh số bán hàng', 71500, 'tỷ đồng', 'Q3/2026', ('bpl1026',))]
h.d['no_vay'] = dict(chu_thich='Nợ vay chủ yếu là trái phiếu và vay ngân hàng, 99% bằng VND.', co_cau=dict(ky='30/09/2026', chu_thich='Theo công bố KQKD.', nguon=['bpl1026'],
    dong=[['Nợ vay / tổng tài sản', '0,18 lần', ['bpl1026']], ['Khả năng trả lãi (EBIT/lãi vay)', '11,3 lần', ['bpl1026']], ['Kế hoạch trái phiếu mới', '9.000 tỷ (12/2026)', ['cafef1226']]]), trai_phieu=[])
h.d['rui_ro'] = [dict(muc='Tổng tài sản phình nhanh', noi_dung='Tổng tài sản tăng 69% trong 9 tháng, phần lớn là hàng tồn kho và phải thu dự án.', nguon=['bpl1026']),
                 dict(muc='Giao dịch với hệ sinh thái Vingroup', noi_dung='Doanh thu có phần hợp tác kinh doanh và bán buôn; cần thuyết minh bên liên quan để đánh giá.', nguon=['bpl1026'])]
for a in (('2026-10-30', 'KQKD 9 tháng: LNST 75.059 tỷ, gấp gần 5 lần', 'ket_qua', ('bpl1026',)), ('2026-12', 'Kế hoạch phát hành 9.000 tỷ trái phiếu; lập công ty con gần 3.700 tỷ', 'von', ('cafef1226', 'vb_cc'))):
    h.ev(*a)
h.d['chua_co'] = ['Lợi nhuận sau thuế thuộc cổ đông công ty mẹ.', 'Kế hoạch 2026 bằng số tuyệt đối.', 'Cổ đông khác ngoài Vingroup (khối ngoại, quỹ).', 'Chủ tịch HĐQT, Tổng Giám đốc 2026.', 'Danh sách trái phiếu đang lưu hành.']
h.save()

# ---------- VRE
h = Ho('VRE', 'CTCP Vincom Retail', 'vincom-retail.json', phien_ban='2026-12-22'); F = Ho.F; vic(h)
h.src('bpl1026', 'Báo Pháp luật — Vincom Retail báo lãi 9 tháng 4.737 tỷ, hoàn thành 88% chỉ tiêu 2026', '30/10/2026', 'https://doanhnhan.baophapluat.vn/vincom-retail-vre-bao-lai-9-thang-dat-4-737-ty-dong-hoan-thanh-88-chi-tieu-nam-2026.html')
h.src('tcbs_vre', 'TCBS — Báo cáo phân tích chi tiết VRE', '06/2026', 'https://www.tcbs.com.vn/wp-content/uploads/2026/06/VRE_Bao_cao_phan_tich_chi_tiet_EN.pdf', 'Công ty chứng khoán')
h.d['gioi_thieu'] = 'Chủ sở hữu và vận hành chuỗi trung tâm thương mại Vincom, doanh thu cho thuê chiếm hơn 96%. Lợi nhuận ổn định, tăng 25% trong 9 tháng 2026.'
h.ent('vre', 'CTCP Vincom Retail', 'cong_ty', ma='VRE', san='HOSE', nganh='Cho thuê trung tâm thương mại', ngan='Vincom Retail', trungtam=True)
h.rel('vic', 'vre', 'so_huu', 18.8, '31/03/2026', ('tcbs0926',), 'trung_binh', 'Theo bảng công ty con trong báo cáo TCBS về VIC; chưa đối chiếu được với danh sách cổ đông của VRE. Tỷ lệ này thấp hơn nhiều so với các năm trước, có thể chỉ tính sở hữu trực tiếp.')
h.d['kiem_soat'] = dict(nhom=['vic'], ten_nhom='Tập đoàn Vingroup', chu_thich_co_dong='Theo TCBS, tại 31/03/2026.', nguon_co_dong=['tcbs0926'],
    ghi_chu='Cần đối chiếu tỷ lệ Vingroup (trực tiếp và gián tiếp) với báo cáo quản trị VRE.', nguon=['tcbs0926'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu thuần', 7041, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+7,9%; 72% kế hoạch'),
               F('Lợi nhuận sau thuế', 4737, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+25,1%; 88% kế hoạch'),
               F('Doanh thu cho thuê và dịch vụ', 2285, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='Hơn 96% doanh thu'),
               F('Lượt khách trung tâm thương mại', 171.1, 'triệu lượt', '9T/2026', ('bpl1026',), ghi='+8,5%')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=4667, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (7.041) − Q3 (2.374)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=2374, nguon=['bpl1026'], ghi='+5,5%')]
tc['kqkd'] = [F('Doanh thu thuần', 2374, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+5,5%'), F('Lợi nhuận sau thuế', 1522, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+10,6%'),
              F('Doanh thu thuần', 7041, 'tỷ đồng', '9T/2026', ('bpl1026',)), F('Lợi nhuận sau thuế', 4737, 'tỷ đồng', '9T/2026', ('bpl1026',))]
tc['tinh_ra'] = [dict(chi_tieu='Biên lợi nhuận ròng 9 tháng', cong_thuc='4.737 / 7.041', ket_qua=67.3, don_vi='%', ky='9T/2026')]
h.d['hoat_dong'] = [F('Lượt khách trung tâm thương mại', 171.1, 'triệu lượt', '9T/2026', ('bpl1026',), ghi='+8,5%'), F('Lượt khách khối phố thương mại', 20.4, 'triệu lượt', '9T/2026', ('bpl1026',), ghi='+14,5%')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Phụ thuộc hệ sinh thái', noi_dung='Mặt bằng mới chủ yếu nằm trong các đại dự án của Vinhomes.', nguon=['bpl1026'])]
h.ev('2026-10-30', 'KQKD 9 tháng: LNST 4.737 tỷ, đạt 88% kế hoạch', 'ket_qua', ('bpl1026',))
h.d['chua_co'] = ['Tỷ lệ sở hữu của Vingroup đối chiếu từ báo cáo quản trị VRE.', 'Tổng tài sản, số trung tâm thương mại, tỷ lệ lấp đầy.', 'Lãnh đạo 2026.']
h.save()

# ---------- VPL
h = Ho('VPL', 'CTCP Vinpearl', 'vinpearl.json', phien_ban='2026-12-22'); F = Ho.F; vic(h)
h.src('bpl1026', 'Báo Pháp luật — Vinpearl: lợi nhuận 9 tháng tăng gấp 6,6 lần', '30/10/2026', 'https://doanhnhan.baophapluat.vn/vinpearl-vpl-loi-nhuan-9-thang-tang-gap-6-6-lan-he-lo-sieu-quan-the-du-lich-tai-can-gio.html')
h.src('bpl_ceo', 'Báo Pháp luật — Vinpearl miễn nhiệm Tổng Giám đốc Đặng Thanh Thủy', '2026', 'https://doanhnhan.baophapluat.vn/vinpearl-mien-nhiem-tong-giam-doc-dang-thanh-thuy-lai-9-thang-dat-hon-400-ty-dong.html')
h.src('cfl_ny', 'CafeLand — Cổ phiếu Vinpearl tăng trần phiên đầu tiên, vốn hóa tiệm cận 6 tỷ USD', '2025', 'https://cafeland.vn/tin-tuc/co-phieu-vinpearl-tang-tran-phien-giao-dich-dau-tien-von-hoa-tiem-can-6-ty-usd-138223.html')
h.d['gioi_thieu'] = 'Chuỗi khách sạn, nghỉ dưỡng, vui chơi (VinWonders) và golf của Vingroup, niêm yết trên HOSE. Vingroup nắm 85,6%. Lợi nhuận 9 tháng 2026 gấp 6,6 lần, đạt 94% kế hoạch năm.'
h.ent('vpl', 'CTCP Vinpearl', 'cong_ty', ma='VPL', san='HOSE', nganh='Khách sạn, nghỉ dưỡng, vui chơi, golf', ngan='Vinpearl', trungtam=True)
h.rel('vic', 'vpl', 'so_huu', 85.6, '31/03/2026', ('tcbs0926',))
h.d['kiem_soat'] = dict(nhom=['vic'], ten_nhom='Tập đoàn Vingroup', chu_thich_co_dong='Theo TCBS, tại 31/03/2026.', nguon_co_dong=['tcbs0926'], ghi_chu='Tỷ lệ tự do chuyển nhượng thấp (dưới 15%).', nguon=['tcbs0926'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Doanh thu', 10686, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+19%'),
               F('Lợi nhuận sau thuế', 2829, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='Gấp 6,6 lần; 94% kế hoạch năm'),
               F('Tổng tài sản', 129009, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+49% từ cuối 2025'),
               F('Vốn chủ sở hữu', 46010, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+26%')]
tc['quy'] = [dict(ky='6T/2026', gia_tri=6794, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (10.686) − Q3 (3.892)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=3892, nguon=['bpl1026'], ghi='+26%')]
tc['kqkd'] = [F('Doanh thu', 3892, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+26%'), F('Lợi nhuận sau thuế', 649, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+283%'),
              F('Doanh thu', 10686, 'tỷ đồng', '9T/2026', ('bpl1026',)), F('Lợi nhuận sau thuế', 2829, 'tỷ đồng', '9T/2026', ('bpl1026',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Tài sản tăng nhanh', noi_dung='Tổng tài sản tăng 49% trong 9 tháng, gắn với dự án quần thể du lịch Cần Giờ.', nguon=['bpl1026'])]
for a in (('2026', 'Miễn nhiệm Tổng Giám đốc Đặng Thanh Thủy', 'quan_tri', ('bpl_ceo',)), ('2026-10-30', 'KQKD 9 tháng: LNST 2.829 tỷ, gấp 6,6 lần', 'ket_qua', ('bpl1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Nợ vay, trái phiếu.', 'Công ty con và tỷ lệ.', 'Tổng Giám đốc mới; Chủ tịch HĐQT.', 'Ngày chào sàn chính xác.']
h.save()
