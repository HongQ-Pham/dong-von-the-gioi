from dnlib import Ho
h = Ho('MBB', 'Ngân hàng TMCP Quân đội', 'mb.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl0826', 'Báo Pháp luật — Lợi nhuận MBBank vượt 20.000 tỷ bán niên 2026', '01/08/2026', 'https://doanhnhan.baophapluat.vn/loi-nhuan-mbbank-mbb-vuot-20-000-ty-dong-ban-nien-2026-tin-dung-tang-truong-13.html')
h.src('acbs0826', 'ACBS — Cập nhật MBB', '10/08/2026', 'https://acbs.com.vn/acbsmedia/2026/08/MBB_cap-nhat_ACBS_10.08.2026-VN.pdf', 'Công ty chứng khoán')
h.src('vnb0226', 'VnBusiness — MB còn 11 cổ đông sở hữu trên 1% vốn điều lệ', '06/02/2026', 'https://vnbusiness.vn/mb-con-11-co-dong-so-huu-tren-1-von-dieu-le.html')
h.src('bpl_vtl', 'Báo Pháp luật — Viettel chi hơn 1.184 tỷ mua 118,4 triệu cổ phiếu MBB', '21/08/2026', 'https://doanhnhan.baophapluat.vn/viettel-chi-hon-1-184-ty-dong-mua-118-4-trieu-co-phieu-mbb-giu-vung-14-7-von-tai-mb.html')
h.src('ma_ceo', 'Mekong ASEAN — Ông Phạm Như Ánh làm Tổng giám đốc MB', '', 'https://mekongasean.vn/ong-pham-nhu-anh-lam-tong-giam-doc-mb-15267.html')
h.src('vnba_ct', 'Hiệp hội Ngân hàng — Ông Lưu Trung Thái làm Chủ tịch HĐQT MB', '', 'https://vnba.org.vn/vi/ong-luu-trung-thai-lam-chu-tich-hdqt-mb-10229.htm')

h.d['gioi_thieu'] = 'Ngân hàng do khối doanh nghiệp quân đội và nhà nước nắm nhóm cổ phần lớn nhất (Viettel, SCIC, Trực thăng Việt Nam, Tân Cảng Sài Gòn). Room ngoại gần kín. Tín dụng tăng nhanh nhưng nợ xấu và tỷ trọng cho vay bất động sản cũng tăng trong 2026.'
h.ent('mbb', 'Ngân hàng TMCP Quân đội', 'ngan_hang', ma='MBB', san='HOSE', ngan='MB', trungtam=True, mo_ta='Khoảng 8.055 triệu cổ phiếu lưu hành (08/2026), trước đợt chào bán 805,5 triệu cổ phiếu cho cổ đông hiện hữu.')
h.ent('viettel', 'Tập đoàn Công nghiệp – Viễn thông Quân đội (Viettel)', 'nha_nuoc', ngan='Viettel')
h.ent('scic', 'Tổng Công ty Đầu tư và Kinh doanh vốn Nhà nước (SCIC)', 'nha_nuoc', ngan='SCIC')
h.ent('vnh', 'Tổng Công ty Trực thăng Việt Nam', 'nha_nuoc', ngan='Trực thăng VN')
h.ent('tcsg', 'Tổng Công ty Tân Cảng Sài Gòn', 'nha_nuoc', ngan='Tân Cảng SG')
h.ent('vcb', 'Ngân hàng TMCP Ngoại thương Việt Nam', 'ngan_hang', ma='VCB', ngan='Vietcombank')
h.ent('pyn', 'PYN Elite Fund', 'holding', ngan='PYN Elite', nuoc_ngoai=True)
h.ent('ltt', 'Lưu Trung Thái', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('pna', 'Phạm Như Ánh', 'ca_nhan', vai='Tổng Giám đốc')
A = ('acbs0826',)
h.rel('viettel', 'mbb', 'so_huu', 18.4, '08/2026', A, 'trung_binh', 'ACBS ghi 18,4%; danh sách 10/2024 ghi 14,7% (780 triệu cổ phiếu). Viettel mua thêm 118,4 triệu cổ phiếu trong đợt chào bán 25/08–07/09/2026.')
h.rel('scic', 'mbb', 'so_huu', 9.8, '08/2026', A + ('vnb0226',), ghi='9,83% theo danh sách 10/2024.')
h.rel('vnh', 'mbb', 'so_huu', 7.0, '08/2026', A, 'trung_binh', 'Danh sách 10/2024 ghi 8,43%.')
h.rel('tcsg', 'mbb', 'so_huu', 6.2, '08/2026', A, 'trung_binh', 'Danh sách 10/2024 ghi 7,1%.')
h.rel('vcb', 'mbb', 'so_huu', 3.8, '08/2026', A)
h.rel('pyn', 'mbb', 'so_huu', 1.02, '12/2025', ('vnb0226',))
h.rel('ltt', 'mbb', 'lanh_dao', src=('vnba_ct',), chuc='Chủ tịch HĐQT', tin='trung_binh', ghi='Chưa đối chiếu với báo cáo thường niên 2025.')
h.rel('pna', 'mbb', 'lanh_dao', src=('ma_ceo',), chuc='Tổng Giám đốc', tin='trung_binh', ghi='Chưa đối chiếu với báo cáo thường niên 2025.')
h.d['kiem_soat'] = dict(nhom=['viettel', 'scic', 'vnh', 'tcsg'], ten_nhom='Khối doanh nghiệp quân đội và nhà nước', chu_thich_co_dong='Tỷ lệ theo ACBS 08/2026.', nguon_co_dong=['acbs0826'],
    ghi_chu='Bốn cổ đông nhà nước và quân đội cộng lại khoảng 41%. Room ngoại còn khoảng 1% (08/2026). Tháng 01/2026 MB có 11 cổ đông trên 1% vốn.', nguon=['acbs0826', 'vnb0226'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế', 20188, 'tỷ đồng', '6T/2026', ('bpl0826',), ghi='+27%'),
               F('Tổng tài sản', 1733013, 'tỷ đồng', '30/06/2026', ('acbs0826', 'bpl0826'), ghi='+7% từ đầu năm'),
               F('Dư nợ tín dụng', 1260000, 'tỷ đồng', '30/06/2026', ('bpl0826',), ghi='+13% từ đầu năm; khoảng 1,26 triệu tỷ'),
               F('Tỷ lệ nợ xấu', 1.45, '%', '30/06/2026', ('bpl0826',), ghi='Từ 1,29% đầu năm')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = [dict(ky='Q1/2026', gia_tri=9628, nguon=['bpl0826'], cach_tinh='= 6T (20.188) − Q2 (≈10.560)', tin_cay='trung_binh'), dict(ky='Q2/2026', gia_tri=10560, nguon=['bpl0826'], ghi='+41%')]
tc['kqkd'] = [F('Lợi nhuận trước thuế', 10560, 'tỷ đồng', 'Q2/2026', ('bpl0826',), ghi='+41%'),
              F('Lợi nhuận trước thuế', 20188, 'tỷ đồng', '6T/2026', ('bpl0826',), ghi='+27%'),
              F('NIM', 4.23, '%', 'Q2/2026', ('acbs0826',), ghi='+36 điểm cơ bản so với Q1'),
              F('Lợi nhuận trước thuế dự báo (ACBS)', 42407, 'tỷ đồng', 'Năm 2026', ('acbs0826',), 'trung_binh', 'Dự báo của công ty chứng khoán, không phải kế hoạch ngân hàng.')]
tc['can_doi'] = [F('Tiền gửi khách hàng', 963815, 'tỷ đồng', '30/06/2026', ('bpl0826',), ghi='+5% từ đầu năm'),
                 F('Tổng huy động', 1150000, 'tỷ đồng', '30/06/2026', ('bpl0826',), ghi='+8%'),
                 F('Nợ xấu', 17797, 'tỷ đồng', '30/06/2026', ('bpl0826',), ghi='+27% từ đầu năm')]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Cho vay bất động sản', noi_dung='Cho vay doanh nghiệp bất động sản và xây dựng tăng 76,6% so với cùng kỳ, lên 17,1% dư nợ.', nguon=['acbs0826']),
                 dict(muc='Nợ xấu tăng', noi_dung='Nợ xấu tăng 27% trong 6 tháng; ACBS dự báo chi phí dự phòng 2026 khoảng 20.135 tỷ (2025: 13.744 tỷ).', nguon=['bpl0826', 'acbs0826']),
                 dict(muc='Room ngoại gần kín', noi_dung='Room cho nhà đầu tư nước ngoài còn khoảng 1%.', nguon=['acbs0826'])]
for a in (('2026-01-28', 'Công bố danh sách 11 cổ đông sở hữu trên 1% vốn', 'von', ('vnb0226',)),
          ('2026-08-01', 'KQKD 6 tháng: LNTT 20.188 tỷ, +27%', 'ket_qua', ('bpl0826',)),
          ('2026-08-25', 'Chào bán 805,5 triệu cổ phiếu cho cổ đông hiện hữu (tỷ lệ 10:1, giá 10.000 đồng), đến 07/09/2026', 'von', ('bpl_vtl',))):
    h.ev(*a)
h.d['doi_chieu'] = [dict(chi_tieu='Tỷ lệ sở hữu của Viettel', cac_so=[('14,7%', 'Danh sách cổ đông 10/2024 (VnBusiness)', 'vnb0226'), ('18,4%', 'ACBS 08/2026', 'acbs0826')], ket_luan='Hai mốc thời gian khác nhau; cần danh sách cổ đông sau đợt chào bán 09/2026.'),
                    dict(chi_tieu='Tỷ lệ nợ xấu 30/06/2026', cac_so=[('1,45%', 'Báo Pháp luật', 'bpl0826'), ('1,4–1,5%', 'ACBS', 'acbs0826')], ket_luan='Chênh do làm tròn; dùng 1,45%.')]
h.d['chua_co'] = ['Kết quả kinh doanh quý III/2026 (chưa tìm được bài công bố đáng tin).', 'Tỷ lệ sở hữu tại công ty con (MBS, MIC, MB Ageas Life, Mcredit, MB Campuchia).', 'Danh sách HĐQT đầy đủ nhiệm kỳ hiện tại.', 'Cổ đông lớn sau đợt chào bán 09/2026.']
h.save()
