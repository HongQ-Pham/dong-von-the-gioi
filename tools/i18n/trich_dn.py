"""Liệt kê chuỗi tiếng Việt cần dịch trong hồ sơ doanh nghiệp (data/dn/*.json) mà từ điển chưa có.
Từ điển: tools/i18n/dn/<tệp>.tsv (riêng từng hồ sơ, ví dụ data/dn/fpt.json -> tools/i18n/dn/fpt.tsv)
         + tools/i18n/dn.tsv (chuỗi dùng chung nhiều hồ sơ và danh-sach.json).
Hồ sơ mới chỉ ghi vào tệp riêng của mình, nên các PR hồ sơ chạy song song không sửa chung một tệp và không xung đột.
Bỏ qua: URL, mã, tên cá nhân (giữ nguyên), khóa kỹ thuật.
Chạy: python3 tools/i18n/trich_dn.py [tệp_ra]   -> in số chuỗi còn thiếu theo từng hồ sơ; tệp_ra ghi dạng
      <tệp tsv cần thêm>TAB<chuỗi>, mỗi chuỗi một dòng."""
import json, os, re, sys, glob
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
VI = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹàáèéìíòóùúýãĩõũ]', re.I)
BO_KHOA = {'url', 'id', 'tu', 'den', 'loai', 'ma', 'san', 'tep', 'tin_cay', 'nguon', 'nguon_co_dong', 'nguon_tp', 'nhom', 'phien_ban', 'thu_tu'}


def ten_ca_nhan(d):
    return {' '.join(e['ten'].split()) for e in d.get('thuc_the', []) if e.get('loai') == 'ca_nhan'}


def chuoi(d, giu):
    out = []
    def w(o, k=''):
        if isinstance(o, dict):
            for kk, v in o.items():
                if kk in BO_KHOA and kk != 'loai':
                    continue
                if kk == 'loai' and isinstance(v, str) and re.fullmatch(r'[a-z_]+', v):
                    continue
                w(v, kk)
        elif isinstance(o, list):
            for v in o: w(v, k)
        elif isinstance(o, str):
            s = ' '.join(o.split())
            if VI.search(s) and s not in giu and not s.startswith('http'):
                out.append(s)
    w(d)
    for v in (d.get('nguon') or {}).values() if isinstance(d.get('nguon'), dict) else []:
        t = ' '.join(str(v.get('ten', '')).split())
        # "Tên báo — tiêu đề": dịch riêng từng phần, i18n.js tự ghép theo dấu —
        for q in (t.split(' — ', 1) if ' — ' in t else [t]):
            if VI.search(q):
                out.append(q)
    return out


def _doc(p, m):
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            if '\t' in line and not line.startswith('#'):
                a, b = line.rstrip('\n').split('\t', 1); m[' '.join(a.split())] = b.strip()
    return m


def tsv_rieng(tep):
    """data/dn/fpt.json -> tools/i18n/dn/fpt.tsv"""
    return os.path.join(D, 'dn', tep[:-5] + '.tsv')


def doc_chung():
    return _doc(os.path.join(D, 'dn.tsv'), {})


def doc_tsv(tep=None):
    """Không có tep: gộp mọi tệp (dùng để tra). Có tep: dn.tsv + tệp riêng của hồ sơ đó."""
    m = doc_chung()
    for p in ([tsv_rieng(tep)] if tep else sorted(glob.glob(os.path.join(D, 'dn', '*.tsv')))):
        _doc(p, m)
    return m


if __name__ == '__main__':
    seen = []; S = set(); theo = {}
    teps = [c['tep'] for c in json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))['cong_ty'] if c.get('tep')]
    rel = lambda p: os.path.relpath(p, ROOT)
    viec = []
    # danh-sach.json: chuỗi của từng công ty ghi vào tệp riêng của công ty đó (nếu có hồ sơ), phần còn lại vào dn.tsv
    ds = json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))
    for c in ds.get('cong_ty', []):
        viec.append((rel(tsv_rieng(c['tep']) if c.get('tep') else os.path.join(D, 'dn.tsv')), c, set(), doc_tsv()))
    viec.append((rel(os.path.join(D, 'dn.tsv')), {k: v for k, v in ds.items() if k != 'cong_ty'}, set(), doc_tsv()))
    for t in teps:
        d = json.load(open(os.path.join(ROOT, 'data/dn', t)))
        viec.append((rel(tsv_rieng(t)), d, ten_ca_nhan(d), doc_tsv()))
    for dich, d, giu, da in viec:
        for s in chuoi(d, giu):
            if (dich, s) not in S and s not in da:
                S.add((dich, s)); seen.append((dich, s)); theo[dich] = theo.get(dich, 0) + 1
    print(len(seen), 'chuỗi thiếu,', sum(len(s) for _, s in seen), 'ký tự')
    for f, n in sorted(theo.items()):
        print('  ', f, n)
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write('\n'.join(f'{f}\t{s}' for f, s in seen))
