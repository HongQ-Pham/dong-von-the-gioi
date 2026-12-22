from dnlib import Ho
h = Ho('LPB', 'Ngân hàng TMCP Lộc Phát Việt Nam', 'lpbank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — LPBank báo lãi hơn 10.400 tỷ, tín dụng và huy động tăng trên 23%', '21/10/2026', 'https://doanhnhan.baophapluat.vn/lpbank-lpb-bao-lai-hon-10-400-ty-dong-tang-truong-tin-dung-va-huy-dong-dat-tren-23.html')
h.src('vt0726', 'VietTimes — Ông Phạm Nhật Vượng và bà Phạm Thu Hương nắm gần 10% vốn LPBank', '27/07/2026', 'https://viettimes.vn/ong-pham-nhat-vuong-va-ba-pham-thu-huong-nam-gan-10-von-lpbank-post203588.html')
h.src('ndt0426', 'Nhà Đầu tư — Ông Nguyễn Đức Thụy ứng cử HĐQT Sacombank (từng là Chủ tịch LPBank)', '21/04/2026', 'https://nhadautu.vn/tong-giam-doc-nguyen-duc-thuy-ung-cu-vao-hdqt-sacombank-co-phieu-stb-tang-manh-d104460.html')
h.src('vb_tt', 'Vietbao — Hơn 306 triệu cổ phiếu LPBank giao dịch thỏa thuận, sắp đón cổ đông lớn mới?', '12/2026', 'https://vietbao.vn/hon-306-trieu-co-phieu-lpbank-giao-dich-thoa-thuan-ngan-hang-sap-don-co-dong-lon-moi-615732.html')
h.d['gioi_thieu'] = 'Ngân hàng tư nhân, trước là Ngân hàng Bưu điện Liên Việt. Tổng Công ty Bưu điện Việt Nam là cổ đông tổ chức lớn. Từ 06/2026 vợ chồng ông Phạm Nhật Vượng (Vingroup) thành cổ đông, nắm gần 10%.'
h.ent('lpb', 'Ngân hàng TMCP Lộc Phát Việt Nam', 'ngan_hang', ma='LPB', san='HOSE', ngan='LPBank', trungtam=True)
h.ent('pnv', 'Phạm Nhật Vượng', 'ca_nhan', vai='Cổ đông; Chủ tịch Vingroup')
h.ent('pth', 'Phạm Thu Hương', 'ca_nhan', vai='Cổ đông; vợ ông Phạm Nhật Vượng')
h.ent('vnpost', 'Tổng Công ty Bưu điện Việt Nam', 'nha_nuoc', ngan='VNPost')
h.ent('ndt', 'Nguyễn Đức Thụy', 'ca_nhan', vai='Cựu Chủ tịch HĐQT (2022–2025); nay là Tổng Giám đốc Sacombank')
V = ('vt0726',)
h.rel('pth', 'lpb', 'so_huu', 4.965, '07/2026', V, ghi='Hơn 148 triệu cổ phiếu.')
h.rel('pnv', 'lpb', 'so_huu', 4.894, '23/06/2026', V, ghi='146,2 triệu cổ phiếu; xuất hiện lần đầu trong danh sách cập nhật 23/06/2026.')
h.rel('pth', 'pnv', 'gia_dinh', src=V, chuc='Vợ')
h.rel('vnpost', 'lpb', 'so_huu', 6.537, '07/2026', V, ghi='Hơn 195,2 triệu cổ phiếu.')
h.rel('ndt', 'lpb', 'lanh_dao', ngay='2022–2025', src=V + ('ndt0426',), chuc='Cựu Chủ tịch HĐQT', tin='trung_binh')
h.d['kiem_soat'] = dict(nhom=['pnv', 'pth'], ten_nhom='Vợ chồng ông Phạm Nhật Vượng', chu_thich_co_dong='Danh sách cổ đông trên 1% cập nhật 07/2026.', nguon_co_dong=['vt0726'],
    ghi_chu='Vợ chồng ông Vượng nắm gần 9,86%, lớn hơn Bưu điện Việt Nam (6,54%). Cuối 12/2026 có hơn 306 triệu cổ phiếu giao dịch thỏa thuận, báo chí đặt câu hỏi về cổ đông lớn mới.', nguon=['vt0726', 'vb_tt'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 10421, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='+gần 9%; ≈70% kế hoạch 14.982 tỷ'),
               F('Tổng tài sản', 694183, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+29% so với cùng kỳ'),
               F('Cho vay khách hàng', 481570, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+23% từ đầu năm'),
               F('Tỷ lệ nợ xấu', 1.87, '%', '30/09/2026', ('bpl1026',))]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='6T/2026', gia_tri=5973, so_quy=2, nguon=['bpl1026'], cach_tinh='= 9T (10.421) − Q3 (4.448)', tin_cay='trung_binh'), dict(ky='Q3/2026', gia_tri=4448, nguon=['bpl1026'], ghi='+29%')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 4448, 'tỷ đồng', 'Q3/2026', ('bpl1026',), ghi='+29%'),
              F('Lợi nhuận trước thuế', 10421, 'tỷ đồng', '9T/2026', ('bpl1026',)),
              F('Lợi nhuận trước thuế kế hoạch', 14982, 'tỷ đồng', 'Năm 2026', ('bpl1026',))]
tc['can_doi'] = [F('Huy động thị trường 1', 520976, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+30% từ đầu năm')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Thay đổi cổ đông lớn', noi_dung='Nhóm cổ đông mới (gia đình ông Phạm Nhật Vượng) và các giao dịch thỏa thuận lớn cuối 2026 có thể thay đổi quyền kiểm soát.', nguon=['vt0726', 'vb_tt'])]
for a in (('2026-06-23', 'Ông Phạm Nhật Vượng xuất hiện trong danh sách cổ đông trên 1% (4,894%)', 'von', V),
          ('2026-10-21', 'KQKD 9 tháng: LNTT 10.421 tỷ, đạt 70% kế hoạch', 'ket_qua', ('bpl1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Chủ tịch HĐQT và Tổng Giám đốc hiện tại (sau khi ông Nguyễn Đức Thụy rời LPBank).', 'Bên mua 306 triệu cổ phiếu thỏa thuận 12/2026.', 'Danh sách đầy đủ cổ đông trên 1%.']
h.save()
