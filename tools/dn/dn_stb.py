from dnlib import Ho
h = Ho('STB', 'Ngân hàng TMCP Sài Gòn Thương Tín', 'sacombank.json', phien_ban='2026-12-22'); F = Ho.F
h.src('bpl1026', 'Báo Pháp luật — Sacombank: tài sản vượt 1 triệu tỷ, lợi nhuận 9 tháng gần 5.900 tỷ', '28/10/2026', 'https://doanhnhan.baophapluat.vn/sacombank-stb-tai-san-vuot-moc-1-trieu-ty-dong-loi-nhuan-9-thang-dat-gan-5-900-ty-dong.html')
h.src('dnse1225', 'DNSE — Chủ tịch Dương Công Minh và người liên quan nắm bao nhiêu cổ phiếu Sacombank', '26/12/2025', 'https://www.dnse.com.vn/senses/tin-tuc/chu-tich-duong-cong-minh-va-nguoi-lien-quan-nam-bao-nhieu-co-phieu-sacombank-35174201', 'Tổng hợp thị trường')
h.src('ndt0426', 'Nhà Đầu tư — Tổng giám đốc Nguyễn Đức Thụy ứng cử vào HĐQT Sacombank', '21/04/2026', 'https://nhadautu.vn/tong-giam-doc-nguyen-duc-thuy-ung-cu-vao-hdqt-sacombank-co-phieu-stb-tang-manh-d104460.html')
h.src('vb_giam', 'Vietbao — Thấy gì từ đà giảm lợi nhuận của Sacombank', '11/2026', 'https://vietbao.vn/thay-gi-tu-da-giam-loi-nhuan-cua-sacombank-614047.html')
h.d['gioi_thieu'] = 'Ngân hàng đang hoàn tất đề án tái cơ cấu sau sáp nhập Phương Nam (2015), gồm xử lý khối cổ phần bị thu giữ liên quan ông Trầm Bê. Năm 2026 lợi nhuận giảm mạnh vì giảm lãi suất cho vay và trích lập; ông Nguyễn Đức Thụy (cựu Chủ tịch LPBank) làm Tổng Giám đốc từ 03/2026.'
h.ent('stb', 'Ngân hàng TMCP Sài Gòn Thương Tín', 'ngan_hang', ma='STB', san='HOSE', ngan='Sacombank', trungtam=True)
h.ent('dcm', 'Dương Công Minh', 'ca_nhan', vai='Chủ tịch HĐQT')
h.ent('dtl', 'Dương Thị Liêm', 'ca_nhan', vai='Em gái ông Dương Công Minh; cổ đông', an_vai=True)
h.ent('ndt', 'Nguyễn Đức Thụy', 'ca_nhan', vai='Tổng Giám đốc (từ 03/03/2026)')
h.ent('pyn', 'PYN Elite Fund', 'holding', ngan='PYN Elite', nuoc_ngoai=True)
D = ('dnse1225',)
h.rel('dcm', 'stb', 'so_huu', 3.32, '10/2025', D, ghi='Hơn 62,57 triệu cổ phiếu.')
h.rel('dtl', 'stb', 'so_huu', 0.63, '06/2025', D, ghi='Khoảng 11,9 triệu cổ phiếu.')
h.rel('dtl', 'dcm', 'gia_dinh', src=D, chuc='Em gái')
h.rel('pyn', 'stb', 'so_huu', 4.86, '09/12/2025', D, ghi='Bán 4 triệu cổ phiếu ngày 09/12/2025, từ 5,07%.')
h.rel('dcm', 'stb', 'lanh_dao', ngay='04/2026', src=('ndt0426',), chuc='Chủ tịch HĐQT')
h.rel('ndt', 'stb', 'lanh_dao', ngay='03/03/2026', src=('ndt0426',), chuc='Tổng Giám đốc; ứng cử HĐQT tại ĐHĐCĐ 2026')
h.d['kiem_soat'] = dict(nhom=['dcm', 'dtl'], ten_nhom='Ông Dương Công Minh và người liên quan', chu_thich_co_dong='Theo danh sách cổ đông trên 1% đầu 10/2025 và báo cáo quản trị bán niên 2025.', nguon_co_dong=['dnse1225'],
    ghi_chu='Nhóm Chủ tịch chỉ nắm khoảng 3,95% công khai. Cơ cấu sở hữu thực phụ thuộc vào khối cổ phần bị thu giữ đang được xử lý theo đề án tái cơ cấu; chưa có số công khai sau đấu giá.', nguon=['dnse1225'])
tc = h.d['tai_chinh']
tc['chinh'] = [F('Lợi nhuận trước thuế hợp nhất', 5893, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='≈73% kế hoạch năm'),
               F('Tổng tài sản', 1060000, 'tỷ đồng', '30/09/2026', ('bpl1026',), 'trung_binh', '"Gần 1,06 triệu tỷ"; +15,3%'),
               F('Cho vay khách hàng', 700346, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+11,8%'),
               F('Tiền gửi khách hàng', 775422, 'tỷ đồng', '30/09/2026', ('bpl1026',), ghi='+25,4%')]
tc['ten_quy'] = 'Lợi nhuận trước thuế'
tc['quy'] = []
tc['kqkd'] = [F('Thu nhập lãi thuần', 17517, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='−17,8% do giảm lãi suất cho vay'),
              F('Lãi thuần dịch vụ', 8206, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='≈3,5 lần cùng kỳ'),
              F('Chi phí hoạt động', 9053, 'tỷ đồng', '9T/2026', ('bpl1026',), ghi='−19,3%; CIR 32,6%'),
              F('Dự phòng lũy kế', 12848, 'tỷ đồng', '30/09/2026', ('bpl1026',)),
              F('Lợi nhuận trước thuế hợp nhất', 5893, 'tỷ đồng', '9T/2026', ('bpl1026',))]
h.d['no_vay'] = None
h.d['rui_ro'] = [dict(muc='Tái cơ cấu chưa xong', noi_dung='Đề án tái cơ cấu sau sáp nhập chưa hoàn tất; lợi nhuận 2026 giảm mạnh do trích lập và giảm biên cho vay.', nguon=['bpl1026', 'vb_giam'])]
for a in (('2025-12-09', 'PYN Elite bán 4 triệu cổ phiếu STB, còn 4,86%', 'von', D),
          ('2026-03-03', 'NHNN chấp thuận ông Nguyễn Đức Thụy làm Tổng Giám đốc', 'quan_tri', ('ndt0426',)),
          ('2026-04-21', 'Tài liệu ĐHĐCĐ: đề cử ông Nguyễn Đức Thụy vào HĐQT', 'quan_tri', ('ndt0426',)),
          ('2026-10-28', 'KQKD 9 tháng: LNTT 5.893 tỷ; tổng tài sản vượt 1 triệu tỷ', 'ket_qua', ('bpl1026',))):
    h.ev(*a)
h.d['chua_co'] = ['Tỷ lệ nợ xấu 30/09/2026.', 'Kết quả bầu HĐQT tại ĐHĐCĐ 2026.', 'Tình trạng khối 32,5% cổ phần bị thu giữ liên quan ông Trầm Bê.', 'Tỷ lệ sở hữu tại công ty con (SBS, Sacombank Leasing...).', 'Lợi nhuận từng quý 2026.']
h.save()
