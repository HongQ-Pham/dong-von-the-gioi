"""Đọc báo cáo tài chính gốc (PDF) của doanh nghiệp, bóc báo cáo lưu chuyển tiền tệ và kết quả kinh doanh,
kiểm tra cân đối rồi ghi data/bctc/<MÃ>-<kỳ>.json.

Nguồn: data/bctc/nguon.json (url PDF lấy nguyên văn từ trang quan hệ cổ đông).
PDF có lớp chữ thì đọc bằng pdftotext. PDF scan thì nhận dạng chữ (OCR) bằng tesseract tiếng Việt, đọc các trang
chính 3 lần với độ phân giải và bố cục khác nhau, tự xoay trang in ngang.

Vì OCR hay nhầm chữ số (bản VIC: "1" in đậm thành "4"), số chỉ được coi là đúng khi nằm trong phương trình cân đối
kế toán đúng (các dòng con cộng lại bằng dòng tổng, kinh doanh + đầu tư + tài chính = lưu chuyển trong kỳ...).
Khi phương trình lệch, bộ giải thử (1) số của các lần đọc khác, (2) sửa đúng 1 chữ số của 1 dòng, rồi chọn tổ hợp làm
nhiều phương trình đúng nhất. Mọi chỗ sửa được ghi lại trong "sua_ocr". Bảng nào còn lệch thì trang_thai = "lech"
và trang web không hiện bảng đó.

Cần: poppler-utils, tesseract-ocr, tesseract-ocr-vie, imagemagick.
Chạy: python3 scripts/bctc.py [--ma VIC] [--van-ban thư_mục_lưu_chữ_OCR]
"""
import itertools, json, os, re, subprocess, sys, tempfile, unicodedata, urllib.request
from collections import Counter

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
RA = os.path.join(GOC, 'data', 'bctc')

# ---------------------------------------------------------------- bảng mã
# Lưu chuyển tiền tệ, phương pháp gián tiếp (B03-DN, B03a-DN): mã số -> khóa
LCT = {'01': 'ln_truoc_thue', '02': 'khau_hao', '03': 'du_phong', '04': 'chenh_lech_tg_chua_th', '05': 'lai_lo_dau_tu',
       '06': 'chi_phi_lai_vay', '07': 'dieu_chinh_khac', '08': 'ln_truoc_von_luu_dong', '09': 'phai_thu',
       '10': 'hang_ton_kho', '11': 'phai_tra', '12': 'chi_phi_tra_truoc', '13': 'chung_khoan_kd',
       '14': 'lai_vay_da_tra', '15': 'thue_da_nop', '16': 'thu_khac_kd', '17': 'chi_khac_kd', '20': 'kinh_doanh',
       '21': 'mua_tscd', '22': 'ban_tscd', '23': 'cho_vay_mua_ccn', '24': 'thu_hoi_cho_vay', '25': 'dau_tu_gop_von',
       '26': 'thu_hoi_dau_tu', '27': 'lai_co_tuc_nhan', '30': 'dau_tu', '31': 'phat_hanh_cp', '32': 'mua_lai_cp',
       '33': 'vay_moi', '34': 'tra_no_goc', '35': 'tra_no_thue_tc', '36': 'co_tuc_da_tra', '40': 'tai_chinh',
       '50': 'thay_doi_tien', '60': 'tien_dau_ky', '61': 'chenh_lech_ty_gia', '70': 'tien_cuoi_ky'}
# Dòng quan trọng mà mã số hay bị đọc sai: nhận theo nhãn (không dấu, viết hoa)
LCT_NHAN = [('LUU CHUYEN TIEN THUAN TU HOAT DONG KINH', 'kinh_doanh'), ('LUU CHUYEN TIEN THUAN TU HOAT DONG DAU TU', 'dau_tu'),
            ('LUU CHUYEN TIEN THUAN TU HOAT DONG TAI CHINH', 'tai_chinh'), ('LUU CHUYEN TIEN THUAN TRONG KY', 'thay_doi_tien'),
            ('TUONG DUONG TIEN DAU KY', 'tien_dau_ky'), ('TUONG DUONG TIEN CUOI KY', 'tien_cuoi_ky'),
            ('LOI NHUAN TRUOC THUE', 'ln_truoc_thue')]
# Kết quả kinh doanh: mã số khác nhau giữa mẫu cũ (TT200/202) và mẫu mới (TT99/2025), nên nhận theo nhãn.
# Thứ tự quan trọng: nhãn cụ thể đứng trước.
KQ_NHAN = [('GIAM TRU', 'giam_tru'), ('DOANH THU THUAN', 'doanh_thu_thuan'),
           ('DOANH THU BAN HANG', 'doanh_thu_ban_hang'), ('GIA VON', 'gia_von'), ('GOP', 'lai_gop'),
           ('BAT DONG SAN DAU TU', 'lai_bds_dau_tu'), ('DOANH THU HOAT DONG TAI CHINH', 'doanh_thu_tai_chinh'),
           ('DOANH THU TAI CHINH', 'doanh_thu_tai_chinh'), ('TRONG DO', 'chi_phi_lai_vay'),
           ('CHI PHI LAI VAY', 'chi_phi_lai_vay'), ('CHI PHI TAI CHINH', 'chi_phi_tai_chinh'),
           ('BAN HANG', 'chi_phi_ban_hang'), ('QUAN LY', 'chi_phi_quan_ly'), ('LIEN KET', 'lai_lo_lien_ket'),
           ('LOI NHUAN THUAN', 'lai_thuan_hdkd'), ('THU NHAP KHAC', 'thu_nhap_khac'), ('CHI PHI KHAC', 'chi_phi_khac'),
           ('LAI KHAC', 'loi_nhuan_khac'), ('LOI NHUAN KHAC', 'loi_nhuan_khac'), ('TRUOC THUE', 'ln_truoc_thue'),
           ('HIEN HANH', 'thue_hien_hanh'), ('HOAN LAI', 'thue_hoan_lai'), ('CONG TY ME', 'ln_co_dong_me'),
           ('KHONG KIEM SOAT', 'ln_khong_kiem_soat'), ('SAU THUE', 'ln_sau_thue')]


def pt_lct():
    """Phương trình cân đối của lưu chuyển tiền: (tên, [(khóa, dấu)], khóa tổng). Dấu 0 = cộng như in."""
    k = lambda *ma: [(LCT[m], 0) for m in ma]
    return [
        ('Lợi nhuận trước thuế + các khoản điều chỉnh = lợi nhuận trước thay đổi vốn lưu động',
         k('01', '02', '03', '04', '05', '06', '07'), 'ln_truoc_von_luu_dong'),
        ('Các dòng hoạt động kinh doanh cộng lại = dòng tiền kinh doanh',
         k('08', '09', '10', '11', '12', '13', '14', '15', '16', '17'), 'kinh_doanh'),
        ('Các dòng hoạt động đầu tư cộng lại = dòng tiền đầu tư', k('21', '22', '23', '24', '25', '26', '27'), 'dau_tu'),
        ('Các dòng hoạt động tài chính cộng lại = dòng tiền tài chính', k('31', '32', '33', '34', '35', '36'), 'tai_chinh'),
        ('Kinh doanh + đầu tư + tài chính = lưu chuyển tiền trong kỳ', k('20', '30', '40'), 'thay_doi_tien'),
        ('Tiền đầu kỳ + lưu chuyển trong kỳ + tỷ giá = tiền cuối kỳ', k('60', '50', '61'), 'tien_cuoi_ky'),
    ]


def pt_kq():
    """Chi phí có nơi in số dương, có nơi in trong ngoặc. Dấu -1 = trừ trị tuyệt đối; 2 = trừ như in
    (thuế hoãn lại có thể âm); 0 = cộng như in (lãi/lỗ có thể âm)."""
    return [
        ('Doanh thu − giảm trừ = doanh thu thuần', [('doanh_thu_ban_hang', 0), ('giam_tru', -1)], 'doanh_thu_thuan'),
        ('Doanh thu thuần − giá vốn = lợi nhuận gộp', [('doanh_thu_thuan', 0), ('gia_von', -1)], 'lai_gop'),
        ('Lợi nhuận gộp + tài chính − bán hàng − quản lý + liên kết = lợi nhuận thuần kinh doanh',
         [('lai_gop', 0), ('lai_bds_dau_tu', 0), ('doanh_thu_tai_chinh', 0), ('chi_phi_tai_chinh', -1),
          ('chi_phi_ban_hang', -1), ('chi_phi_quan_ly', -1), ('lai_lo_lien_ket', 0)], 'lai_thuan_hdkd'),
        ('Thu nhập khác − chi phí khác = lợi nhuận khác', [('thu_nhap_khac', 0), ('chi_phi_khac', -1)], 'loi_nhuan_khac'),
        ('Lợi nhuận thuần kinh doanh + lợi nhuận khác = lợi nhuận trước thuế',
         [('lai_thuan_hdkd', 0), ('loi_nhuan_khac', 0)], 'ln_truoc_thue'),
        ('Lợi nhuận trước thuế − thuế = lợi nhuận sau thuế',
         [('ln_truoc_thue', 0), ('thue_hien_hanh', -1), ('thue_hoan_lai', 2)], 'ln_sau_thue'),
        ('Cổ đông công ty mẹ + cổ đông không kiểm soát = lợi nhuận sau thuế',
         [('ln_co_dong_me', 0), ('ln_khong_kiem_soat', 0)], 'ln_sau_thue'),
    ]


# ---------------------------------------------------------------- đọc PDF
def khong_dau(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').upper()


def tai(url, dich):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Capveyn data bot)'})
    with urllib.request.urlopen(req, timeout=120) as r, open(dich, 'wb') as f:
        f.write(r.read())


def chay(*lenh):
    return subprocess.run(lenh, capture_output=True, text=True).stdout


def ti_le_chu(t):
    """Tỷ lệ token trông như chữ/số thật. Trang in ngang bị đọc dọc sẽ ra toàn ký hiệu."""
    tk = t.split()
    return sum(bool(re.fullmatch(r'[\w.,()%/-]+', x)) for x in tk) / max(1, len(tk))


def ocr(png, psm='6'):
    t = chay('tesseract', png, '-', '-l', 'vie', '--psm', psm)
    if ti_le_chu(t) < 0.8:  # có thể là trang in ngang: hỏi tesseract hướng xoay rồi đọc lại
        m = re.search(r'Rotate: (\d+)', chay('tesseract', png, '-', '--psm', '0'))
        if m and m[1] != '0':
            xoay = png[:-4] + f'-xoay{m[1]}.png'
            subprocess.run(['convert', png, '-rotate', m[1], xoay], check=True)
            t2 = chay('tesseract', xoay, '-', '-l', 'vie', '--psm', psm)
            if ti_le_chu(t2) > ti_le_chu(t):
                return t2
    return t


def anh(pdf, d, dpi, trang=None):
    """Kết xuất PDF thành ảnh xám; trang = chỉ số 0-based, None = tất cả."""
    lenh = ['pdftoppm', '-r', str(dpi), '-gray', '-png']
    if trang is not None:
        lenh += ['-f', str(trang + 1), '-l', str(trang + 1)]
    subprocess.run(lenh + [pdf, os.path.join(d, 'p')], check=True)
    return sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith('.png') and 'xoay' not in f)


def chu_tung_trang(pdf, d):
    trang = chay('pdftotext', '-layout', pdf, '-').split('\f')
    if sum(len(t.strip()) for t in trang) > 2000:
        return trang, 'pdftotext'
    return [ocr(a) for a in anh(pdf, d, 300)], 'ocr'


# ---------------------------------------------------------------- bóc số
TOK = re.compile(r'\(?\d[\d.,]*\d\)?|(?<![\w.])-(?![\w.])')
MA_DAU = re.compile(r'^[\W_]*(?:[^\W\d]{1,2}[\W_]+)?(\d{1,3})\b(?![.,]\d)(?!\s*tháng)')


def so(t):
    """'(1.234.567)' -> -1234567 ; '-' -> 0"""
    t = t.strip()
    if t in ('-', ''):
        return 0
    v = int(re.sub(r'\D', '', t) or 0)
    return -v if t.startswith('(') or t.startswith('-') else v


def so_trong(dong, so_cot=2):
    """Các số trong dòng. Gạch '-' (= 0) chỉ tính khi số thật không đủ so_cot, vì OCR hay sinh gạch rác.
    Bỏ số thuyết minh ("28.1", "46") và năm ("2026")."""
    dong = re.sub(r'(\d[.,]\d{3}) (\d{3})(?![\d.,])', r'\1.\2', dong)  # "22.743 718" -> "22.743.718"
    out = []
    for t in TOK.findall(dong):
        d = re.sub(r'\D', '', t)
        if t == '-' or (('.' in t or ',' in t) and len(d) >= 4) or len(d) >= 6:
            out.append(t)
    that = [t for t in out if t != '-']
    return [so(t) for t in (that if len(that) >= so_cot else out)]


def boc(trang_list, loai, so_cot=2):
    """{khóa: [so_cot số cuối dòng]}. loai = 'lct' (theo mã số, vài dòng theo nhãn) hoặc 'kq' (theo nhãn).
    Nhãn dài xuống dòng: gom tối đa 3 dòng sau cho đến khi đủ số. Dòng có gạch '-' thì mọi cách xếp
    cột được giữ trong '_alt' làm ứng viên, vì OCR có thể làm mất gạch ở cột khác."""
    kq = {}
    for t in trang_list:
        dong = [d.strip() for d in t.splitlines()]
        i = 0
        while i < len(dong):
            m = MA_DAU.match(dong[i])
            kd = khong_dau(dong[i])
            if loai == 'kq':
                khoa = next((v for k, v in KQ_NHAN if k in kd), None) if m else None
            else:
                khoa = next((v for k, v in LCT_NHAN if k in kd), None)
                if not khoa and m:
                    ma = m[1].zfill(2)
                    ma = ma if ma in LCT or len(ma) < 3 else ma[:2]  # "144" = "14" + rác
                    khoa = LCT.get(ma)
            if not khoa:
                i += 1; continue
            phan = dong[i][m.end():] if m else dong[i]
            j = i
            while len(so_trong(phan, so_cot)) < so_cot and j + 1 < len(dong) and j - i < 3 and not MA_DAU.match(dong[j + 1]):
                j += 1; phan += ' ' + dong[j]
                if loai == 'kq' and khoa in ('doanh_thu_ban_hang',):
                    khoa = next((v for k, v in KQ_NHAN if k in khong_dau(phan)), khoa)
            sos = so_trong(phan, so_cot)
            if len(sos) >= so_cot and khoa not in kq:
                kq[khoa] = sos[-so_cot:]
                thuc = [x for x in sos if x != 0]
                if thuc and len(thuc) < so_cot:
                    pa = set(itertools.permutations(thuc + [0] * (so_cot - len(thuc))))
                    kq.setdefault('_alt', {})[khoa] = [list(x) for x in pa]
            i = j + 1
    return kq


# ---------------------------------------------------------------- giải phương trình cân đối
NHAM = {frozenset(p) for p in ('14', '17', '38', '56', '58', '68', '08', '06', '89', '35', '01', '27')}
DUNG_SAI = 5  # đơn vị báo cáo; chênh vài đơn vị là do làm tròn


def _cong(x, dau):
    return x if dau == 0 else (-abs(x) if dau == -1 else -x)


def _hieu(g, trai, phai):
    return sum(_cong(g[k], d) for k, d in trai if k in g) - g[phai]


def _sua_1_so(v, can):
    """Phạt nếu can khác v đúng 1 chữ số (cùng dấu, cùng độ dài); None nếu không phải."""
    a, b = str(abs(v)), str(abs(can))
    if (v < 0) != (can < 0) and v and can or len(a) != len(b):
        return None
    khac = [(x, y) for x, y in zip(a, b) if x != y]
    if len(khac) != 1:
        return None
    return 1.0 if frozenset(khac[0]) in NHAM else 3.0


def giai(ban_doc, pt, cot):
    """ban_doc: các lần đọc {khóa: [cột...]}. Trả về (giá trị, kết quả từng phương trình, khóa xác nhận, sửa)."""
    ung = {}  # khóa -> {giá trị: điểm}
    for b in ban_doc:
        for k, v in b.items():
            if k != '_alt' and len(v) >= abs(cot):
                ung.setdefault(k, Counter())[v[cot]] += 1
        for k, pas in b.get('_alt', {}).items():
            for v in pas:
                ung.setdefault(k, Counter())[v[cot]] += 0.4
    phat = {}  # (khóa, giá trị đã sửa) -> điểm phạt

    def nghiem(trai, phai):
        """Các cách gán làm phương trình đúng: từ ứng viên sẵn có, cộng tối đa 1 lần sửa 1 chữ số."""
        khoa = [k for k, _ in trai if k in ung] + [phai]
        if phai not in ung or len(khoa) < 2:
            return []
        dau = dict(trai)
        out = []
        ds = [sorted(ung[k], key=lambda v: -ung[k][v])[:4] for k in khoa]
        for tohop in itertools.islice(itertools.product(*ds), 5000):
            g = dict(zip(khoa, tohop))
            h = _hieu(g, trai, phai)
            if abs(h) <= DUNG_SAI:
                out.append(g); continue
            for k in khoa:
                v = g[k]
                if ung[k][v] <= 0:  # đã là số sửa: không sửa chồng lần nữa
                    continue
                if k == phai:
                    can = v + h
                elif dau[k] == 0:
                    can = v - h
                elif dau[k] == 2:
                    can = v + h
                else:  # trừ trị tuyệt đối
                    can = (abs(v) + h) * (-1 if v < 0 else 1)
                p = _sua_1_so(v, can)
                if p is not None:
                    g2 = dict(g); g2[k] = can
                    phat[(k, can)] = min(p, phat.get((k, can), 9))
                    out.append(g2)
        return out

    def diem(g):
        return sum(ung.get(k, {}).get(v, 0) - phat.get((k, v), 0) for k, v in g.items())

    # vòng 1 sinh nghiệm từ số đọc được; giá trị đã sửa được thêm vào ứng viên (điểm 0) cho vòng 2
    for vong in range(2):
        tap = [sorted(nghiem(trai, phai), key=lambda g: -diem(g))[:25] for _, trai, phai in pt]
        if vong == 0:
            for (k, v) in list(phat):
                ung.setdefault(k, Counter())[v] += 0
    # tìm tổ hợp nghiệm nhất quán (khóa chung cùng giá trị) làm nhiều phương trình đúng nhất
    tot = [(-1, 0), {}]
    dem = [0]

    def dfs(i, gan, so_dung):
        dem[0] += 1
        if dem[0] > 300000:
            return
        if so_dung + (len(pt) - i) < tot[0][0]:
            return
        if i == len(pt):
            d = (so_dung, diem(gan))
            if d > tot[0]:
                tot[0], tot[1] = d, dict(gan)
            return
        for g in tap[i]:
            if all(gan.get(k, v) == v for k, v in g.items()):
                moi = dict(gan); moi.update(g)
                dfs(i + 1, moi, so_dung + 1)
        dfs(i + 1, gan, so_dung)

    dfs(0, {}, 0)
    gt = {k: c.most_common(1)[0][0] for k, c in ung.items() if c and max(c.values()) > 0}
    gt.update(tot[1])
    sua = {k: v for k, v in tot[1].items() if (k, v) in phat and ung[k][v] == 0}
    kq, xac_nhan = [], set()
    for ten, trai, phai in pt:
        co = [k for k, _ in trai if k in gt]
        if phai not in gt or not co:
            kq.append((ten, None, None)); continue
        h = _hieu(gt, trai, phai)
        kq.append((ten, abs(h) <= DUNG_SAI, h))
        if abs(h) <= DUNG_SAI:
            xac_nhan |= set(co) | {phai}
    goc = {k: next((x for x in sorted(ung[k], key=lambda x: -ung[k][x]) if ung[k][x] > 0 and _sua_1_so(x, v) is not None),
                   None) for k, v in sua.items()}
    return gt, kq, xac_nhan, {k: (goc[k], v) for k, v in sua.items()}


# ---------------------------------------------------------------- xử lý 1 báo cáo
def xu_ly(bc, thu_muc_chu=None):
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, 'bc.pdf')
        tai(bc['url'], pdf)
        trang, cach = chu_tung_trang(pdf, d)
        p_lct = [i for i in range(len(trang)) if 'LUU CHUYEN TIEN' in khong_dau(trang[i]) and len(boc([trang[i]], 'lct')) >= 4]
        p_kq = [i for i in range(len(trang)) if 'KET QUA' in khong_dau(trang[i]) and len(boc([trang[i]], 'kq')) >= 6]
        p_kq = p_kq[:1]  # trang đầu tiên là báo cáo; các trang sau là thuyết minh
        so_cot_kq = 4 if len(boc([trang[i] for i in p_kq], 'kq', 4)) >= 0.6 * len(boc([trang[i] for i in p_kq], 'kq', 2)) else 2
        chu = {i: [trang[i]] for i in p_lct + p_kq}
        if cach == 'ocr':  # đọc lại các trang chính 2 lần nữa để đối chiếu
            for dpi, psm in ((400, '6'), (400, '4')):
                for i in p_lct + p_kq:
                    dd = os.path.join(d, f'{dpi}-{psm}-{i}'); os.makedirs(dd)
                    chu[i].append(ocr(anh(pdf, dd, dpi, i)[0], psm))
    n = len(next(iter(chu.values()), [None]))
    ban_lct = [boc([chu[i][j] for i in p_lct], 'lct') for j in range(n)]
    ban_kq = [boc([chu[i][j] for i in p_kq], 'kq', so_cot_kq) for j in range(n)]
    if thu_muc_chu:
        os.makedirs(thu_muc_chu, exist_ok=True)
        ten = f"{bc['ma']}-{bc['ky'].replace('/', '-')}"
        open(os.path.join(thu_muc_chu, ten + '.txt'), 'w').write('\n\f\n'.join(trang))
        for i, ds in chu.items():
            for j, t in enumerate(ds):
                open(os.path.join(thu_muc_chu, f"{ten}-trang{i}-ban{j}.txt"), 'w').write(t)
    return tong_hop(bc, cach, n, p_lct, p_kq, ban_lct, ban_kq)


def tong_hop(bc, cach, n, p_lct, p_kq, ban_lct, ban_kq):
    ket, kiem_tra, sua_ocr = {}, [], []
    for bang, ban, pt in (('luu_chuyen_tien', ban_lct, pt_lct()), ('kqkd', ban_kq, pt_kq())):
        cot = {}
        for c, nhan in ((-2, 'ky_nay'), (-1, 'ky_truoc')):
            gt, kq, xn, sua = giai(ban, pt, c)
            cot[nhan] = (gt, xn)
            kiem_tra += [{'bang': bang, 'cot': nhan, 'quy_tac': a, 'dat': b, 'chenh': h} for a, b, h in kq]
            sua_ocr += [{'bang': bang, 'cot': nhan, 'khoa': k, 'doc_duoc': a, 'sua_thanh': b} for k, (a, b) in sua.items()]
        khoa = sorted(set(cot['ky_nay'][0]) | set(cot['ky_truoc'][0]))
        ket[bang] = {k: {'ky_nay': cot['ky_nay'][0].get(k), 'ky_truoc': cot['ky_truoc'][0].get(k),
                         'xac_nhan': k in cot['ky_nay'][1] and k in cot['ky_truoc'][1]} for k in khoa}
    a1 = ket['luu_chuyen_tien'].get('ln_truoc_thue', {}).get('ky_nay')
    a2 = ket['kqkd'].get('ln_truoc_thue', {}).get('ky_nay')
    kiem_tra.append({'bang': 'cheo', 'cot': 'ky_nay', 'quy_tac': 'LNTT ở lưu chuyển tiền = LNTT ở kết quả kinh doanh',
                     'dat': None if None in (a1, a2) else abs(a1 - a2) <= DUNG_SAI,
                     'chenh': None if None in (a1, a2) else a1 - a2})
    trang_thai = {}
    for bang in ('luu_chuyen_tien', 'kqkd'):
        ds = [c for c in kiem_tra if c['bang'] == bang]
        trang_thai[bang] = 'khop' if ds and all(c['dat'] is not False for c in ds) and sum(bool(c['dat']) for c in ds) >= 0.7 * len(ds) else 'lech'
    return {
        'ma': bc['ma'], 'ky': bc['ky'], 'loai': bc['loai'], 'don_vi': bc.get('don_vi', 'triệu đồng'),
        'nguon': {'url': bc['url'], 'trang_ir': bc.get('trang_ir'), 'ngay_cong_bo': bc.get('ngay_cong_bo')},
        'cach_doc': cach, 'so_lan_doc': n, 'trang_lct': p_lct, 'trang_kqkd': p_kq,
        **ket, 'kiem_tra': kiem_tra, 'sua_ocr': sua_ocr, 'trang_thai': trang_thai,
        'ghi_chu': 'ky_nay/ky_truoc: hai cột lũy kế của báo cáo. xac_nhan = dòng nằm trong phương trình cân đối đúng ở cả '
                   'hai cột. sua_ocr = chữ số đã sửa vì OCR đọc nhầm, mỗi chỗ đều làm một phương trình cân đối đúng. '
                   'Bảng có trang_thai "lech" thì chưa được hiện lên trang.',
    }


def in_ket_qua(r):
    print(f"{r['ma']} {r['ky']}: {r['cach_doc']} x{r['so_lan_doc']}, trang LCT {r['trang_lct']}, KQKD {r['trang_kqkd']}, {r['trang_thai']}")
    for c in r['kiem_tra']:
        print('   ', 'ĐẠT ' if c['dat'] else ('THIẾU' if c['dat'] is None else 'LỆCH'), c['bang'], c['cot'], c['quy_tac'], c['chenh'] or '')
    for s in r['sua_ocr']:
        print('    SỬA', s['bang'], s['cot'], s['khoa'], s['doc_duoc'], '→', s['sua_thanh'])
    for b in ('luu_chuyen_tien', 'kqkd'):
        for k, v in r[b].items():
            print('     ', b, k, v['ky_nay'], v['ky_truoc'], '✓' if v['xac_nhan'] else '?')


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
            print(f"{bc['ma']} {bc['ky']}: LỖI {e!r}"); loi += 1; continue
        json.dump(r, open(os.path.join(RA, f"{bc['ma']}-{bc['ky'].replace('/', '-')}.json"), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        in_ket_qua(r)
    sys.exit(1 if loi else 0)
