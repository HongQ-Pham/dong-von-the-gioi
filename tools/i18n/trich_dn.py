"""Liệt kê chuỗi tiếng Việt cần dịch trong hồ sơ doanh nghiệp (data/dn/*.json) mà tools/i18n/dn.tsv chưa có.
Bỏ qua: URL, mã, tên cá nhân (giữ nguyên), khóa kỹ thuật.
Chạy: python3 tools/i18n/trich_dn.py [tệp_ra]   -> in số chuỗi còn thiếu, ghi danh sách có đánh số."""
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


def doc_tsv():
    p = os.path.join(D, 'dn.tsv'); m = {}
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            if '\t' in line and not line.startswith('#'):
                a, b = line.rstrip('\n').split('\t', 1); m[' '.join(a.split())] = b
    return m


if __name__ == '__main__':
    da = doc_tsv(); seen = []; S = set()
    teps = [c['tep'] for c in json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))['cong_ty'] if c.get('tep')]
    for t in ['danh-sach.json'] + teps:
        d = json.load(open(os.path.join(ROOT, 'data/dn', t)))
        giu = ten_ca_nhan(d) if t != 'danh-sach.json' else set()
        for s in chuoi(d, giu):
            if s not in S and s not in da:
                S.add(s); seen.append(s)
    print(len(seen), 'chuỗi thiếu,', sum(map(len, seen)), 'ký tự')
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w').write('\n'.join(f'{i}\t{s}' for i, s in enumerate(seen)))
