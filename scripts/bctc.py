"""Đọc báo cáo tài chính gốc (PDF) của doanh nghiệp, bóc báo cáo lưu chuyển tiền tệ và kết quả kinh doanh,
kiểm tra cân đối rồi ghi data/bctc/<MÃ>-<kỳ>.json.

Nguồn: data/bctc/nguon.json (url PDF lấy nguyên văn từ trang quan hệ cổ đông).
PDF có lớp chữ thì đọc bằng pdftotext; PDF scan thì nhận dạng chữ bằng tesseract (tiếng Việt).
Mỗi dòng lấy theo "mã số" chuẩn của mẫu B03-DN (lưu chuyển tiền, gián tiếp) và B02-DN (kết quả kinh doanh).
Số không qua kiểm tra cân đối vẫn ghi ra nhưng trang_thai = "lech", trang web không được hiện.

Cần: poppler-utils (pdftotext, pdftoppm), tesseract-ocr, tesseract-ocr-vie.
Chạy: python3 scripts/bctc.py [--ma VIC] [--van-ban thư_mục_lưu_chữ_OCR]
"""
import json, os, re, subprocess, sys, tempfile, unicodedata, urllib.request

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RA = os.path.join(GOC, 'data', 'bctc')

# Mẫu B03-DN (gián tiếp): mã số -> khóa
LCT = {'01': 'ln_truoc_thue', '20': 'kinh_doanh', '21': 'mua_tscd', '22': 'ban_tscd', '23': 'cho_vay_mua_ccn',
       '24': 'thu_hoi_cho_vay', '25': 'dau_tu_gop_von', '26': 'thu_hoi_dau_tu', '27': 'lai_co_tuc_nhan',
       '30': 'dau_tu', '31': 'phat_hanh_cp', '32': 'mua_lai_cp', '33': 'vay_moi', '34': 'tra_no_goc',
       '35': 'tra_no_thue_tc', '36': 'co_tuc_da_tra', '40': 'tai_chinh', '50': 'thay_doi_tien',
       '60': 'tien_dau_ky', '61': 'chenh_lech_ty_gia', '70': 'tien_cuoi_ky'}
# Mẫu B02-DN
KQ = {'01': 'doanh_thu_ban_hang', '02': 'giam_tru', '10': 'doanh_thu_thuan', '11': 'gia_von', '20': 'lai_gop',
      '21': 'doanh_thu_tai_chinh', '22': 'chi_phi_tai_chinh', '23': 'chi_phi_lai_vay', '24': 'lai_lo_lien_ket',
      '25': 'chi_phi_ban_hang', '26': 'chi_phi_quan_ly', '30': 'lai_thuan_hdkd', '31': 'thu_nhap_khac',
      '32': 'chi_phi_khac', '40': 'loi_nhuan_khac', '50': 'ln_truoc_thue', '51': 'thue_hien_hanh',
      '52': 'thue_hoan_lai', '60': 'ln_sau_thue', '61': 'ln_co_dong_me', '62': 'ln_khong_kiem_soat'}

SO = r'\(?-?\d{1,3}(?:[.,\s]\d{3})+\)?|\(?-?\d{1,3}\)?|-'


def khong_dau(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').upper()


def so(t):
    """'(1.234.567)' -> -1234567 ; '-' -> 0"""
    t = t.strip()
    if t in ('-', ''):
        return 0
    am = t.startswith('(') or t.startswith('-')
    v = int(re.sub(r'\D', '', t) or 0)
    return -v if am else v


def tai(url, dich):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Capveyn data bot)'})
    with urllib.request.urlopen(req, timeout=120) as r, open(dich, 'wb') as f:
        f.write(r.read())


def chu_tung_trang(pdf):
    """Trả về list chữ theo trang. Có lớp chữ thì dùng; không thì OCR."""
    out = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    trang = out.split('\f')
    if sum(len(t.strip()) for t in trang) > 2000:
        return trang, 'pdftotext'
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdftoppm', '-r', '300', '-gray', '-png', pdf, os.path.join(d, 'p')], check=True)
        anh = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        trang = []
        for a in anh:
            r = subprocess.run(['tesseract', os.path.join(d, a), '-', '-l', 'vie', '--psm', '6'],
                               capture_output=True, text=True)
            trang.append(r.stdout)
    return trang, 'ocr'


def tim_trang(trang, *tu):
    return [i for i, t in enumerate(trang) if all(k in khong_dau(t) for k in tu)]


DONG = re.compile(rf'^(?P<nhan>.*?)\s(?P<ma>\d{{2}})\s+(?:[\dA-Z]{{1,3}}(?:\.\d{{1,2}})?\s+)?(?P<a>{SO})\s+(?P<b>{SO})\s*$')


def boc(trang_list, bang):
    """Lấy {khóa: [kỳ này, kỳ trước]} theo mã số; mã xuất hiện nhiều lần lấy lần đầu."""
    kq = {}
    for t in trang_list:
        for dong in t.splitlines():
            m = DONG.match(dong.strip())
            if not m or m['ma'] not in bang:
                continue
            k = bang[m['ma']]
            if k not in kq:
                kq[k] = [so(m['a']), so(m['b'])]
    return kq


def kiem(lct, kq):
    """Kiểm tra cân đối. Trả về list (tên, đạt, chênh)."""
    out = []
    g = lambda d, k: d.get(k, [None])[0]
    def ck(ten, trai, phai):
        if None in trai or phai is None:
            out.append((ten, None, None)); return
        ch = sum(trai) - phai
        out.append((ten, abs(ch) <= max(2, abs(phai) * 1e-6), ch))
    ck('kinh_doanh + dau_tu + tai_chinh = thay_doi_tien', [g(lct, 'kinh_doanh'), g(lct, 'dau_tu'), g(lct, 'tai_chinh')], g(lct, 'thay_doi_tien'))
    ck('thay_doi_tien + tien_dau_ky + chenh_lech_ty_gia = tien_cuoi_ky', [g(lct, 'thay_doi_tien'), g(lct, 'tien_dau_ky'), lct.get('chenh_lech_ty_gia', [0])[0]], g(lct, 'tien_cuoi_ky'))
    ck('ln_truoc_thue (KQKD) = ln_truoc_thue (LCT)', [g(kq, 'ln_truoc_thue')], g(lct, 'ln_truoc_thue'))
    if 'gia_von' in kq:
        ck('doanh_thu_thuan + gia_von = lai_gop', [g(kq, 'doanh_thu_thuan'), -abs(g(kq, 'gia_von'))], g(kq, 'lai_gop'))
    ck('ln_truoc_thue + thue = ln_sau_thue', [g(kq, 'ln_truoc_thue'), -abs(kq.get('thue_hien_hanh', [0])[0]), -kq.get('thue_hoan_lai', [0])[0]], g(kq, 'ln_sau_thue'))
    return out


def xu_ly(bc, thu_muc_chu=None):
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, 'bc.pdf')
        tai(bc['url'], pdf)
        trang, cach = chu_tung_trang(pdf)
    if thu_muc_chu:
        os.makedirs(thu_muc_chu, exist_ok=True)
        open(os.path.join(thu_muc_chu, f"{bc['ma']}-{bc['ky'].replace('/', '-')}.txt"), 'w').write('\n\f\n'.join(trang))
    p_lct = tim_trang(trang, 'LUU CHUYEN TIEN')
    p_kq = tim_trang(trang, 'KET QUA HOAT DONG KINH DOANH')
    lct = boc([trang[i] for i in p_lct], LCT)
    kq = boc([trang[i] for i in p_kq], KQ)
    ck = kiem(lct, kq)
    dat = [c for c in ck if c[1] is not None]
    trang_thai = 'khop' if dat and all(c[1] for c in dat) and len(dat) >= 3 else 'lech'
    return {
        'ma': bc['ma'], 'ky': bc['ky'], 'loai': bc['loai'], 'don_vi': 'đồng',
        'nguon': {'url': bc['url'], 'trang_ir': bc.get('trang_ir'), 'ngay_cong_bo': bc.get('ngay_cong_bo')},
        'cach_doc': cach, 'trang_lct': p_lct, 'trang_kqkd': p_kq,
        'luu_chuyen_tien': lct, 'kqkd': kq,
        'kiem_tra': [{'quy_tac': a, 'dat': b, 'chenh': c} for a, b, c in ck],
        'trang_thai': trang_thai,
        'ghi_chu': 'Mỗi khóa là [kỳ này, kỳ trước] theo mã số mẫu B02-DN, B03-DN. trang_thai "lech" thì chưa được hiện lên trang.',
    }


if __name__ == '__main__':
    a = sys.argv[1:]
    chi = a[a.index('--ma') + 1] if '--ma' in a else None
    chu = a[a.index('--van-ban') + 1] if '--van-ban' in a else None
    ds = json.load(open(os.path.join(RA, 'nguon.json')))['bao_cao']
    loi = 0
    for bc in ds:
        if chi and bc['ma'] != chi:
            continue
        try:
            r = xu_ly(bc, chu)
        except Exception as e:  # mạng, PDF hỏng: báo và đi tiếp
            print(f"{bc['ma']} {bc['ky']}: LỖI {e}"); loi += 1; continue
        ten = f"{bc['ma']}-{bc['ky'].replace('/', '-')}.json"
        json.dump(r, open(os.path.join(RA, ten), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f"{bc['ma']} {bc['ky']}: {r['cach_doc']}, LCT {len(r['luu_chuyen_tien'])} dòng (trang {r['trang_lct']}), "
              f"KQKD {len(r['kqkd'])} dòng (trang {r['trang_kqkd']}), {r['trang_thai']}")
        for c in r['kiem_tra']:
            print('   ', 'ĐẠT ' if c['dat'] else ('THIẾU' if c['dat'] is None else 'LỆCH'), c['quy_tac'], c['chenh'] or '')
    sys.exit(1 if loi else 0)
