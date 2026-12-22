"""Đọc báo cáo tài chính gốc (PDF) của doanh nghiệp, bóc báo cáo lưu chuyển tiền tệ và kết quả kinh doanh,
kiểm tra cân đối rồi ghi data/bctc/<MÃ>-<kỳ>.json.

Nguồn: data/bctc/nguon.json (url PDF lấy nguyên văn từ trang quan hệ cổ đông).
PDF có lớp chữ thì đọc bằng pdftotext; PDF scan thì nhận dạng chữ bằng tesseract (tiếng Việt).
Mỗi dòng lấy theo "mã số" chuẩn của mẫu B03-DN (lưu chuyển tiền, gián tiếp) và B02-DN (kết quả kinh doanh).
Số không qua kiểm tra cân đối vẫn ghi ra nhưng trang_thai = "lech", trang web không được hiện.

Cần: poppler-utils (pdftotext, pdftoppm), tesseract-ocr, tesseract-ocr-vie.
Chạy: python3 scripts/bctc.py [--ma VIC] [--van-ban thư_mục_lưu_chữ_OCR]
"""
import itertools, json, os, re, subprocess, sys, tempfile, unicodedata, urllib.request

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RA = os.path.join(GOC, 'data', 'bctc')

# Mẫu B03-DN (gián tiếp): mã số -> khóa
LCT = {'01': 'ln_truoc_thue', '02': 'khau_hao', '03': 'du_phong', '04': 'chenh_lech_tg_chua_th', '05': 'lai_lo_dau_tu',
       '06': 'chi_phi_lai_vay', '07': 'dieu_chinh_khac', '08': 'ln_truoc_von_luu_dong', '09': 'phai_thu',
       '10': 'hang_ton_kho', '11': 'phai_tra', '12': 'chi_phi_tra_truoc', '13': 'chung_khoan_kd', '14': 'lai_vay_da_tra',
       '15': 'thue_da_nop', '16': 'thu_khac_kd', '17': 'chi_khac_kd', '20': 'kinh_doanh', '21': 'mua_tscd', '22': 'ban_tscd', '23': 'cho_vay_mua_ccn',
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


def chay(*lenh):
    return subprocess.run(lenh, capture_output=True, text=True).stdout


def ti_le_chu(t):
    """Tỷ lệ token là chữ/số thật; trang xoay ngang đọc nhầm sẽ ra toàn ký hiệu."""
    tk = t.split()
    return sum(bool(re.fullmatch(r'[\w.,()%/-]+', x)) for x in tk) / max(1, len(tk))


def ocr(png, psm='6'):
    t = chay('tesseract', png, '-', '-l', 'vie', '--psm', psm)
    if ti_le_chu(t) < 0.8:  # có thể trang in ngang: hỏi tesseract hướng xoay rồi đọc lại
        m = re.search(r'Rotate: (\d+)', chay('tesseract', png, '-', '--psm', '0'))
        if m and m[1] != '0':
            xoay = png[:-4] + f'-r{m[1]}.png'
            subprocess.run(['convert', png, '-rotate', m[1], xoay], check=True)
            t2 = chay('tesseract', xoay, '-', '-l', 'vie', '--psm', psm)
            if ti_le_chu(t2) > ti_le_chu(t):
                return t2
    return t


def anh(pdf, d, dpi, trang=None):
    """Kết xuất trang PDF thành ảnh xám. trang: list chỉ số (0-based) hoặc None = tất cả."""
    tt = trang if trang is not None else [None]
    out = []
    for i in tt:
        tien_to = os.path.join(d, f'r{dpi}-' + ('all' if i is None else str(i)))
        lenh = ['pdftoppm', '-r', str(dpi), '-gray', '-png']
        if i is not None:
            lenh += ['-f', str(i + 1), '-l', str(i + 1)]
        subprocess.run(lenh + [pdf, tien_to], check=True)
    for f in sorted(os.listdir(d)):
        if f.startswith(f'r{dpi}-') and f.endswith('.png') and '-r' not in f[len(f'r{dpi}-'):]:
            out.append(os.path.join(d, f))
    return out


def chu_tung_trang(pdf, d):
    """Trả về (list chữ theo trang, cách đọc). Có lớp chữ thì dùng; không thì OCR 300 dpi."""
    out = chay('pdftotext', '-layout', pdf, '-')
    trang = out.split('\f')
    if sum(len(t.strip()) for t in trang) > 2000:
        return trang, 'pdftotext'
    return [ocr(a) for a in anh(pdf, d, 300)], 'ocr'


def tim_trang(trang, *tu):
    return [i for i, t in enumerate(trang) if all(k in khong_dau(t) for k in tu)]


# Số trên bản OCR: "1.234.567", "(1.234.567)", đôi khi dính ký tự rác ("2.885.174I.", "(828.829746|").
TOK = re.compile(r'\(?\d[\d.,]*\d\)?|(?<![\w.])-(?![\w.])')
MA_DAU = re.compile(r'^[\W_]*(?:[^\W\d]{1,2}[\W_]+)?(\d{1,3})\b(?![.,]\d)(?!\s*tháng)')


def so_trong(dong, so_cot=2):
    """Các số trong dòng. Dấu '-' (= 0) chỉ tính khi số thật không đủ so_cot, vì OCR hay sinh gạch rác."""
    dong = re.sub(r'(\d[.,]\d{3}) (\d{3})(?![\d.,])', r'\1.\2', dong)  # "22.743 718" -> "22.743.718"
    out = []
    for t in TOK.findall(dong):
        d = re.sub(r'\D', '', t)
        if t == '-' or (('.' in t or ',' in t) and len(d) >= 4) or len(d) >= 6:
            out.append(t)
    that = [t for t in out if t != '-']
    return [so(t) for t in (that if len(that) >= so_cot else out)]


# Dòng quan trọng mà mã số hay bị OCR đọc sai: nhận theo nhãn (không dấu, viết hoa)
NHAN = {'LOI NHUAN TRUOC THUE': '01', 'LUU CHUYEN TIEN THUAN TU HOAT DONG KINH': '20',
        'LUU CHUYEN TIEN THUAN TU HOAT DONG DAU TU': '30', 'LUU CHUYEN TIEN THUAN TU HOAT DONG TAI CHINH': '40',
        'LUU CHUYEN TIEN THUAN TRONG KY': '50', 'TIEN VA TUONG DUONG TIEN DAU KY': '60',
        'TIEN VA TUONG DUONG TIEN CUOI KY': '70'}


def boc(trang_list, bang, so_cot=2):
    """Lấy {khóa: [các cột số]} theo mã số đầu dòng. Nhãn dài có thể xuống dòng: gom các dòng tiếp
    theo cho đến khi gặp số. Lấy so_cot số cuối cùng của dòng (bỏ cột thuyết minh)."""
    kq = {}
    for t in trang_list:
        dong = [d.strip() for d in t.splitlines()]
        i = 0
        while i < len(dong):
            m = MA_DAU.match(dong[i])
            kd = khong_dau(dong[i])
            theo_nhan = next((v for k, v in NHAN.items() if k in kd), None) if bang is LCT else None
            if not m and not theo_nhan:
                i += 1; continue
            ma = theo_nhan or m[1].zfill(2)
            if len(ma) == 3 and ma not in bang:  # "144" = "14" + rác
                ma = ma[:2]
            phan = dong[i][m.end():] if m else dong[i]
            j = i
            # nhãn xuống dòng: dòng sau không bắt đầu bằng mã khác
            while len(so_trong(phan, so_cot)) < so_cot and j + 1 < len(dong) and j - i < 3 and not MA_DAU.match(dong[j + 1]):
                j += 1; phan += ' ' + dong[j]
            sos = so_trong(phan, so_cot)
            if ma in bang and len(sos) >= so_cot and bang[ma] not in kq:
                kq[bang[ma]] = sos[-so_cot:]
                thuc = [x for x in sos if x != 0]
                if len(thuc) < so_cot and thuc:
                    # có gạch "-" (= 0): OCR có thể làm mất gạch ở cột khác, nên giữ mọi cách xếp làm ứng viên
                    pa = set(itertools.permutations(thuc + [0] * (so_cot - len(thuc))))
                    kq.setdefault('_alt', {})[bang[ma]] = [list(x) for x in pa]
            i = j + 1
    return kq


import itertools
from collections import Counter

L = {v: k for k, v in LCT.items()}  # khóa -> mã


def _lct_pt():
    """Các phương trình cân đối của báo cáo lưu chuyển tiền (mẫu gián tiếp)."""
    k = lambda *ma: [LCT[m] for m in ma]
    return [
        ('Lợi nhuận trước thuế + điều chỉnh = lợi nhuận trước thay đổi vốn lưu động', k('01', '02', '03', '04', '05', '06', '07'), 'ln_truoc_von_luu_dong'),
        ('Các dòng hoạt động kinh doanh cộng lại = dòng tiền kinh doanh', k('08', '09', '10', '11', '12', '13', '14', '15', '16', '17'), 'kinh_doanh'),
        ('Các dòng hoạt động đầu tư cộng lại = dòng tiền đầu tư', k('21', '22', '23', '24', '25', '26', '27'), 'dau_tu'),
        ('Các dòng hoạt động tài chính cộng lại = dòng tiền tài chính', k('31', '32', '33', '34', '35', '36'), 'tai_chinh'),
        ('Kinh doanh + đầu tư + tài chính = lưu chuyển tiền trong kỳ', ['kinh_doanh', 'dau_tu', 'tai_chinh'], 'thay_doi_tien'),
        ('Tiền đầu kỳ + lưu chuyển trong kỳ + tỷ giá = tiền cuối kỳ', ['tien_dau_ky', 'thay_doi_tien', 'chenh_lech_ty_gia'], 'tien_cuoi_ky'),
    ]


def _kq_pt():
    """Phương trình của kết quả kinh doanh. Chi phí có nơi in số dương, có nơi in trong ngoặc:
    dấu -1 nghĩa là trừ trị tuyệt đối."""
    return [
        ('Doanh thu − giảm trừ = doanh thu thuần', [('doanh_thu_ban_hang', 1), ('giam_tru', -1)], 'doanh_thu_thuan'),
        ('Doanh thu thuần − giá vốn = lãi gộp', [('doanh_thu_thuan', 1), ('gia_von', -1)], 'lai_gop'),
        ('Lãi gộp + tài chính − bán hàng − quản lý = lãi thuần kinh doanh',
         [('lai_gop', 1), ('doanh_thu_tai_chinh', 1), ('chi_phi_tai_chinh', -1), ('lai_lo_lien_ket', 0),
          ('chi_phi_ban_hang', -1), ('chi_phi_quan_ly', -1)], 'lai_thuan_hdkd'),
        ('Thu nhập khác − chi phí khác = lợi nhuận khác', [('thu_nhap_khac', 1), ('chi_phi_khac', -1)], 'loi_nhuan_khac'),
        ('Lãi thuần kinh doanh + lợi nhuận khác = lợi nhuận trước thuế', [('lai_thuan_hdkd', 1), ('loi_nhuan_khac', 0)], 'ln_truoc_thue'),
        ('Lợi nhuận trước thuế − thuế = lợi nhuận sau thuế', [('ln_truoc_thue', 1), ('thue_hien_hanh', -1), ('thue_hoan_lai', 2)], 'ln_sau_thue'),
        ('Cổ đông công ty mẹ + không kiểm soát = lợi nhuận sau thuế', [('ln_co_dong_me', 0), ('ln_khong_kiem_soat', 0)], 'ln_sau_thue'),
    ]


def _cong(x, dau):
    # 1: cộng như in; 0: cộng như in (có thể âm); -1: trừ trị tuyệt đối; 2: chi phí có thể âm (hoãn lại): trừ như in
    return x if dau in (0, 1) else (-abs(x) if dau == -1 else -x)


def khop(trai, phai):
    return abs(trai - phai) <= 5  # làm tròn đơn vị: vài đơn vị là chênh do làm tròn


def giai(ban_doc, pt, cot, co_dau=False):
    """ban_doc: list các bản đọc {khóa: [cột...]}. Mỗi khóa có thể có nhiều ứng viên khác nhau giữa các bản.
    Chọn tổ hợp ứng viên làm các phương trình cân đối đúng, ưu tiên ứng viên được nhiều bản đọc đồng ý.
    Trả về (giá trị, danh sách kết quả kiểm tra, tập khóa đã được xác nhận)."""
    ung = {}
    for b in ban_doc:
        for k, v in b.items():
            if k != '_alt' and len(v) >= abs(cot):
                ung.setdefault(k, Counter())[v[cot]] += 1
        for k, pas in b.get('_alt', {}).items():
            for v in pas:
                ung.setdefault(k, Counter())[v[cot]] += 0.4
    gt = {k: c.most_common(1)[0][0] for k, c in ung.items()}
    def tinh(g, hang):
        return sum(_cong(g[k], d) for k, d in hang if k in g)

    def danh_gia(g):
        out = []
        for ten, trai, phai in pt:
            hang = [(t if co_dau else (t, 0)) for t in trai]
            co = [k for k, _ in hang if k in g]
            if phai not in g or not co:
                out.append((ten, None, None, set()))
            else:
                ch = tinh(g, hang) - g[phai]
                out.append((ten, khop(ch + g[phai], g[phai]), ch, set(co) | {phai}))
        return out

    def so_dat(g):
        return sum(1 for x in danh_gia(g) if x[1])

    # 1) thử ứng viên từ các bản đọc khác cho từng phương trình chưa khớp
    for _ in range(2):
        for ten, trai, phai in pt:
            hang = [(t if co_dau else (t, 0)) for t in trai]
            co = [k for k, _ in hang if k in gt]
            if phai not in gt or not co or khop(tinh(gt, hang), gt[phai]):
                continue
            mo = [k for k in co + [phai] if len(ung[k]) > 1]
            tot = None
            if mo and len(mo) <= 8:
                for tohop in itertools.islice(itertools.product(*[list(ung[k]) for k in mo]), 20000):
                    g = dict(gt); g.update(zip(mo, tohop))
                    if khop(tinh(g, hang), g[phai]):
                        diem = (so_dat(g), sum(ung[k][v] for k, v in zip(mo, tohop)))
                        if tot is None or diem > tot[0]:
                            tot = (diem, dict(zip(mo, tohop)))
            if tot and tot[0][0] >= so_dat(gt):
                gt.update(tot[1])
    # 2) OCR hay đọc nhầm đúng 1 chữ số (1↔4, 3↔8...). Nếu phương trình lệch mà chỉ có DUY NHẤT một cách
    #    sửa 1 chữ số của 1 dòng làm nó khớp, và không làm hỏng phương trình nào đang khớp, thì sửa và ghi lại.
    sua = {}
    for _ in range(4):
        doi = False
        truoc = so_dat(gt)
        for ten, dat, ch, khoa in danh_gia(gt):
            if dat is not False:
                continue
            cach = []
            for k in khoa:
                v = gt[k]; chu_so = str(abs(v))
                for vt in range(len(chu_so)):
                    for c in '0123456789':
                        if c == chu_so[vt] or (vt == 0 and c == '0'):
                            continue
                        moi = int(chu_so[:vt] + c + chu_so[vt + 1:]) * (-1 if v < 0 else 1)
                        g = dict(gt); g[k] = moi
                        if so_dat(g) > truoc and all(x[1] is not False or not (x[3] & khoa) for x in danh_gia(g) if x[0] == ten):
                            cach.append((k, moi))
            if len(cach) == 1:
                k, moi = cach[0]
                sua[k] = (gt[k], moi); gt[k] = moi; doi = True
                break
        if not doi:
            break
    kq = [(a, b, c) for a, b, c, _ in danh_gia(gt)]
    xac_nhan = set().union(*[x[3] for x in danh_gia(gt) if x[1]]) if any(x[1] for x in danh_gia(gt)) else set()
    giai.sua = sua
    return gt, kq, xac_nhan


def xu_ly(bc, thu_muc_chu=None):
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, 'bc.pdf')
        tai(bc['url'], pdf)
        trang, cach = chu_tung_trang(pdf, d)
        p_lct = [i for i in tim_trang(trang, 'LUU CHUYEN TIEN') if len(boc([trang[i]], LCT)) >= 4]
        p_kq = [i for i in tim_trang(trang, 'KET QUA') if len(boc([trang[i]], KQ, 2)) >= 4]
        if not p_kq:  # trang in ngang có khi mất tiêu đề: lấy các trang ngay trước báo cáo lưu chuyển tiền
            p_kq = [i for i in range(max(0, (p_lct or [0])[0] - 3), (p_lct or [0])[0]) if len(boc([trang[i]], KQ, 2)) >= 4]
        ban_lct, ban_kq = [boc([trang[i] for i in p_lct], LCT)], []
        so_cot_kq = 4 if len(boc([trang[i] for i in p_kq], KQ, 4)) >= len(boc([trang[i] for i in p_kq], KQ, 2)) * 0.6 else 2
        ban_kq.append(boc([trang[i] for i in p_kq], KQ, so_cot_kq))
        chu = {i: [trang[i]] for i in p_lct + p_kq}
        if cach == 'ocr':  # đọc lại các trang chính thêm 2 lần với độ phân giải/bố cục khác để đối chiếu
            for dpi, psm in ((400, '6'), (400, '4')):
                dd = os.path.join(d, f'{dpi}{psm}'); os.makedirs(dd)
                for i in p_lct + p_kq:
                    chu[i].append(ocr(anh(pdf, dd, dpi, [i])[-1], psm))
                    for f in os.listdir(dd):
                        os.remove(os.path.join(dd, f))
                ban_lct.append(boc([chu[i][-1] for i in p_lct], LCT))
                ban_kq.append(boc([chu[i][-1] for i in p_kq], KQ, so_cot_kq))
    if thu_muc_chu:
        os.makedirs(thu_muc_chu, exist_ok=True)
        open(os.path.join(thu_muc_chu, f"{bc['ma']}-{bc['ky'].replace('/', '-')}.txt"), 'w').write('\n\f\n'.join(trang))
        for i, ds in chu.items():
            for j, t in enumerate(ds):
                open(os.path.join(thu_muc_chu, f"{bc['ma']}-trang{i}-ban{j}.txt"), 'w').write(t)
    ket = {}
    kiem_tra = []
    for ten_bang, ban, pt, cots, co_dau in (('luu_chuyen_tien', ban_lct, _lct_pt(), (-2, -1), False),
                                            ('kqkd', ban_kq, _kq_pt(), (-2, -1), True)):
        cot_gt = []
        for c, nhan in zip(cots, ('ky_nay', 'ky_truoc')):
            gt, kq, xn = giai(ban, pt, c, co_dau)
            for k, (cu, moi) in giai.sua.items():
                kiem_tra.append({'bang': ten_bang, 'cot': nhan, 'quy_tac': f'Sửa 1 chữ số OCR ở {k}: {cu} → {moi}', 'dat': True, 'chenh': 0})
            cot_gt.append((gt, xn))
            kiem_tra += [{'bang': ten_bang, 'cot': nhan, 'quy_tac': a, 'dat': b2, 'chenh': c2} for a, b2, c2 in kq]
        khoa = sorted(set(cot_gt[0][0]) | set(cot_gt[1][0]))
        ket[ten_bang] = {k: {'ky_nay': cot_gt[0][0].get(k), 'ky_truoc': cot_gt[1][0].get(k),
                             'xac_nhan': k in cot_gt[0][1] and k in cot_gt[1][1]} for k in khoa}
    # Lợi nhuận trước thuế phải giống nhau ở hai bảng
    a1 = ket['luu_chuyen_tien'].get('ln_truoc_thue', {}).get('ky_nay')
    a2 = ket['kqkd'].get('ln_truoc_thue', {}).get('ky_nay')
    kiem_tra.append({'bang': 'chéo', 'cot': 'ky_nay', 'quy_tac': 'LNTT bảng lưu chuyển tiền = LNTT bảng kết quả kinh doanh',
                     'dat': None if None in (a1, a2) else khop(a1, a2), 'chenh': None if None in (a1, a2) else a1 - a2})
    chinh = [c for c in kiem_tra if c['bang'] == 'luu_chuyen_tien' and c['cot'] == 'ky_nay' and 'cuối kỳ' in c['quy_tac'] or 'lưu chuyển tiền trong kỳ' in c['quy_tac'] and c['cot'] == 'ky_nay']
    lct_dat = all(c['dat'] for c in kiem_tra if c['bang'] == 'luu_chuyen_tien' and c['cot'] == 'ky_nay' and c['dat'] is not None) and all(c['dat'] for c in chinh)
    kq_dat = all(c['dat'] for c in kiem_tra if c['bang'] == 'kqkd' and c['cot'] == 'ky_nay' and c['dat'] is not None) and any(c['dat'] for c in kiem_tra if c['bang'] == 'kqkd')
    return {
        'ma': bc['ma'], 'ky': bc['ky'], 'loai': bc['loai'], 'don_vi': bc.get('don_vi', 'triệu đồng'),
        'nguon': {'url': bc['url'], 'trang_ir': bc.get('trang_ir'), 'ngay_cong_bo': bc.get('ngay_cong_bo')},
        'cach_doc': cach, 'so_ban_doc': len(ban_lct), 'trang_lct': p_lct, 'trang_kqkd': p_kq,
        **ket, 'kiem_tra': kiem_tra,
        'trang_thai': {'luu_chuyen_tien': 'khop' if lct_dat else 'lech', 'kqkd': 'khop' if kq_dat else 'lech'},
        'ghi_chu': 'Khóa theo mã số mẫu B02-DN, B03-DN. xac_nhan = dòng nằm trong ít nhất một phương trình cân đối đúng. '
                   'trang_thai "lech" thì bảng đó chưa được hiện lên trang.',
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
        print(f"{bc['ma']} {bc['ky']}: {r['cach_doc']} x{r['so_ban_doc']}, LCT {len(r['luu_chuyen_tien'])} dòng (trang {r['trang_lct']}), "
              f"KQKD {len(r['kqkd'])} dòng (trang {r['trang_kqkd']}), {r['trang_thai']}")
        for c in r['kiem_tra']:
            print('   ', 'ĐẠT ' if c['dat'] else ('THIẾU' if c['dat'] is None else 'LỆCH'), c['bang'], c['cot'], c['quy_tac'], c['chenh'] or '')
        for b in ('luu_chuyen_tien', 'kqkd'):
            for k, v in r[b].items():
                print('     ', b, k, v['ky_nay'], v['ky_truoc'], '✓' if v['xac_nhan'] else '?')
    sys.exit(1 if loi else 0)
