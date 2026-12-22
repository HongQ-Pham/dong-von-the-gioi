"""Đưa số đã đối chiếu từ data/bctc/<MÃ>-<kỳ>.json vào hồ sơ data/dn/<tệp>.json (khóa luu_chuyen_tien, thac_nuoc)
cho sơ đồ Sankey dòng tiền và thác nước lợi nhuận (Issue #59).

Chỉ dùng bảng có trang_thai "khop" và chỉ cột kỳ này (ky_nay). Cột kỳ trước không đưa lên: OCR có thể nhầm
cùng một chữ số ở cả dòng con lẫn dòng tổng, khi đó phương trình vẫn đúng mà số sai (bản VIC: 9T/2025 đọc
167.930 thành 467.930). Số kỳ trước lấy từ báo cáo của chính kỳ đó.

Đơn vị trên hồ sơ: tỷ đồng, làm tròn. Dòng "Khác" = phần còn lại để tổng các dòng con đúng bằng dòng tổng.
Chạy: python3 scripts/bctc_vao_dn.py
"""
import glob, json, os

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HE_SO = {'triệu đồng': 1000, 'đồng': 10 ** 9}

NHOM = {
    'kinh_doanh': [('ln_truoc_von_luu_dong', 'Lợi nhuận trước thay đổi vốn lưu động'), ('phai_thu', 'Khoản phải thu'),
                   ('hang_ton_kho', 'Hàng tồn kho'), ('phai_tra', 'Khoản phải trả'),
                   ('lai_vay_da_tra', 'Lãi vay đã trả'), ('thue_da_nop', 'Thuế thu nhập đã nộp')],
    'dau_tu': [('mua_tscd', 'Mua sắm, xây dựng tài sản dài hạn'), ('ban_tscd', 'Thanh lý tài sản dài hạn'),
               ('cho_vay_mua_ccn', 'Cho vay, mua công cụ nợ'), ('thu_hoi_cho_vay', 'Thu hồi cho vay'),
               ('dau_tu_gop_von', 'Góp vốn vào đơn vị khác'), ('thu_hoi_dau_tu', 'Thu hồi vốn góp'),
               ('lai_co_tuc_nhan', 'Lãi, cổ tức nhận được')],
    'tai_chinh': [('phat_hanh_cp', 'Phát hành cổ phiếu, nhận vốn góp'), ('mua_lai_cp', 'Mua lại cổ phiếu, trả vốn góp'),
                  ('vay_moi', 'Vay mới'), ('tra_no_goc', 'Trả nợ gốc vay'), ('tra_no_thue_tc', 'Trả nợ thuê tài chính'),
                  ('co_tuc_da_tra', 'Cổ tức, lợi nhuận đã trả')],
}


def ty(v, hs):
    return round(v / hs) if v is not None else None


def chuyen(r):
    hs = HE_SO[r['don_vi']]
    nguon = f"bctc-{r['ma'].lower()}-{r['ky'].replace('/', '-').lower()}"
    out = {}
    if r['trang_thai']['luu_chuyen_tien'] == 'khop':
        L = {k: v['ky_nay'] for k, v in r['luu_chuyen_tien'].items()}
        lct = {'ky': r['ky'], 'don_vi': 'tỷ đồng', 'nguon': [nguon]}
        for k in ('tien_dau_ky', 'kinh_doanh', 'dau_tu', 'tai_chinh', 'chenh_lech_ty_gia', 'tien_cuoi_ky'):
            lct[k] = ty(L.get(k, 0), hs)
        # làm tròn từng dòng có thể lệch 1-2 tỷ: dồn phần lệch vào chênh lệch tỷ giá? Không: báo cáo làm tròn riêng,
        # nên giữ số làm tròn và để tiền cuối kỳ = tổng (lệch ≤ 2 tỷ so với báo cáo được ghi chú).
        tong = lct['tien_dau_ky'] + lct['kinh_doanh'] + lct['dau_tu'] + lct['tai_chinh'] + lct['chenh_lech_ty_gia']
        if tong != lct['tien_cuoi_ky']:
            lct['ghi_chu'] = f"Làm tròn đến tỷ đồng nên tổng lệch {tong - lct['tien_cuoi_ky']} tỷ so với tiền cuối kỳ"
        ct = {}
        for nhom, ds in NHOM.items():
            dong = [[nhan, ty(L[k], hs)] for k, nhan in ds if L.get(k)]
            con = lct[nhom] - sum(v for _, v in dong)
            if abs(con) <= 2 and dong:  # lệch do làm tròn: dồn vào dòng lớn nhất
                max(dong, key=lambda x: abs(x[1]))[1] += con
            elif con:
                dong.append(['Khác', con])
            ct[nhom] = sorted(dong, key=lambda x: -abs(x[1]))
        lct['chi_tiet'] = ct
        out['luu_chuyen_tien'] = lct
    if r['trang_thai']['kqkd'] == 'khop':
        K = {k: (v['ky_nay'] or 0) for k, v in r['kqkd'].items()}
        dtt = ty(K['doanh_thu_thuan'], hs)
        buoc = [['Doanh thu thuần', dtt], ['Giá vốn', -ty(abs(K['gia_von']), hs)],
                ['Chi phí bán hàng và quản lý', -ty(abs(K.get('chi_phi_ban_hang', 0)) + abs(K.get('chi_phi_quan_ly', 0)), hs)],
                ['Tài chính, liên doanh liên kết', ty(K.get('doanh_thu_tai_chinh', 0) - abs(K.get('chi_phi_tai_chinh', 0))
                                                     + K.get('lai_lo_lien_ket', 0) + K.get('lai_bds_dau_tu', 0), hs)],
                ['Lợi nhuận khác', ty(K.get('loi_nhuan_khac', 0), hs)],
                ['Thuế', -ty(abs(K.get('thue_hien_hanh', 0)) + K.get('thue_hoan_lai', 0), hs)]]
        lnst = ty(K['ln_sau_thue'], hs)
        # dồn lệch làm tròn (≤ 2 tỷ) vào bước tài chính để thác nước khép đúng lợi nhuận sau thuế
        buoc[3][1] += lnst - sum(v for _, v in buoc)
        buoc.append(['Lợi nhuận sau thuế', lnst])
        out['thac_nuoc'] = {'ky': r['ky'], 'don_vi': 'tỷ đồng', 'nguon': [nguon], 'buoc': buoc,
                            'co_dong_me': ty(K.get('ln_co_dong_me'), hs)}
    src = {nguon: {'ten': f"{r['ma']} — Báo cáo tài chính {'hợp nhất' if r['loai'] == 'hop_nhat' else 'riêng'} {r['ky']}",
                   'ngay': '/'.join(reversed(r['nguon']['ngay_cong_bo'].split('-'))) if r['nguon'].get('ngay_cong_bo') else '',
                   'url': r['nguon']['url'], 'loai': 'Công bố thông tin chính thức'}}
    return out, src


if __name__ == '__main__':
    ds = json.load(open(os.path.join(GOC, 'data/dn/danh-sach.json')))['cong_ty']
    tep = {c['ma']: c.get('tep') for c in ds}
    for f in sorted(glob.glob(os.path.join(GOC, 'data/bctc/*-*.json'))):
        r = json.load(open(f))
        if 'trang_thai' not in r or not tep.get(r['ma']):
            continue
        out, src = chuyen(r)
        if not out:
            print(r['ma'], r['ky'], 'chưa khớp, bỏ qua'); continue
        p = os.path.join(GOC, 'data/dn', tep[r['ma']] if tep[r['ma']].endswith('.json') else tep[r['ma']] + '.json')
        d = json.load(open(p))
        d.update(out); d['nguon'].update(src)
        json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(r['ma'], r['ky'], '->', os.path.basename(p), list(out))
