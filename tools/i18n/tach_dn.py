"""Chuyển chuỗi của tools/i18n/dn.tsv chỉ dùng ở MỘT hồ sơ sang tools/i18n/dn/<tệp>.tsv của hồ sơ đó.
Chạy lại bao nhiêu lần cũng được. Dùng khi gộp một nhánh cũ (còn thêm dòng vào cuối dn.tsv), hoặc khi dn.tsv xung đột:
lấy hợp hai bên của dn.tsv, xóa các dòng <<<<<<< ======= >>>>>>>, rồi chạy tệp này và python3 tools/i18n/dung.py --chat.
Chạy: python3 tools/i18n/tach_dn.py"""
import collections, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
sys.path.insert(0, D)
from trich_dn import chuoi, ten_ca_nhan, tsv_rieng

if __name__ == '__main__':
    p = os.path.join(D, 'dn.tsv')
    lines = open(p, encoding='utf-8').read().splitlines(True)
    teps = [c['tep'] for c in json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))['cong_ty'] if c.get('tep')]
    dung = collections.defaultdict(set)
    ds = json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))
    for s in chuoi(ds, set()):
        dung[s].add('danh-sach.json')
    for t in teps:
        d = json.load(open(os.path.join(ROOT, 'data/dn', t)))
        for s in chuoi(d, ten_ca_nhan(d)):
            dung[s].add(t)
    giu, chuyen = [], collections.defaultdict(list)
    for l in lines:
        if '\t' not in l or l.startswith('#'):
            giu.append(l); continue
        k = ' '.join(l.split('\t', 1)[0].split()); u = dung.get(k, set())
        if len(u) == 1 and 'danh-sach.json' not in u:
            chuyen[next(iter(u))].append(l if l.endswith('\n') else l + '\n')
        else:
            giu.append(l)
    os.makedirs(os.path.join(D, 'dn'), exist_ok=True)
    for t, L in chuyen.items():
        f = tsv_rieng(t)
        cu = open(f, encoding='utf-8').read() if os.path.exists(f) else f'# Bản tiếng Anh riêng của hồ sơ data/dn/{t}. Chuỗi dùng ở nhiều hồ sơ để ở tools/i18n/dn.tsv.\n'
        co = {x.split('\t', 1)[0] for x in cu.splitlines() if '\t' in x}
        if cu and not cu.endswith('\n'):
            cu += '\n'
        open(f, 'w', encoding='utf-8').write(cu + ''.join(x for x in L if x.split('\t', 1)[0] not in co))
    open(p, 'w', encoding='utf-8').write(''.join(giu))
    print('chuyển', sum(map(len, chuyen.values())), 'dòng sang', len(chuyen), 'tệp riêng; dn.tsv còn', sum(1 for l in giu if '\t' in l and not l.startswith('#')), 'dòng')
