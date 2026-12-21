# Thư viện dựng hồ sơ doanh nghiệp: data/dn/<tep>.json theo docs/cau-truc-du-lieu.md
import json, os
import os.path as _p; ROOT = _p.join(_p.dirname(_p.abspath(__file__)), '..', '..', 'data', 'dn') + '/'

class Ho:
    def __init__(s, ma, ten, tep, san='HOSE', phien_ban='2026-12-21'):
        s.d = dict(phien_ban=phien_ban, ten=ten, ma=ma, san=san, luu_y='Chỉ dùng thông tin đã công bố công khai. Không phải khuyến nghị đầu tư.',
                   nguon={}, thuc_the=[], quan_he=[], tai_chinh=dict(chinh=[], quy=[], kqkd=[], can_doi=[], tinh_ra=[]),
                   hoat_dong=[], su_kien=[], doi_chieu=[], chua_co=[], rui_ro=[])
        s.tep = tep
    def src(s, k, ten, ngay, url, loai='Báo chí'):
        s.d['nguon'][k] = dict(ten=ten, ngay=ngay, url=url, loai=loai)
    def ent(s, i, ten, loai, **k):
        s.d['thuc_the'].append(dict(id=i, ten=ten, loai=loai, **k))
    def rel(s, a, b, loai, ty=None, ngay='', src=(), tin='cao', ghi='', **k):
        s.d['quan_he'].append(dict(tu=a, den=b, loai=loai, ty_le=ty, ngay=ngay, nguon=list(src), tin_cay=tin, ghi_chu=ghi, **k))
    @staticmethod
    def F(chi_tieu, gia_tri, don_vi, ky, src, tin='cao', ghi='', cach=''):
        return dict(chi_tieu=chi_tieu, gia_tri=gia_tri, don_vi=don_vi, ky=ky, nguon=list(src), tin_cay=tin, ghi_chu=ghi, cach_tinh=cach)
    def ev(s, ngay, nd, loai, src):
        s.d['su_kien'].append(dict(ngay=ngay, noi_dung=nd, loai=loai, nguon=list(src)))
    def save(s):
        d = s.d; S = d['nguon']; ids = {e['id'] for e in d['thuc_the']}
        assert sum(1 for e in d['thuc_the'] if e.get('trungtam')) == 1
        for r in d['quan_he']:
            assert r['tu'] in ids and r['den'] in ids, r
        def walk(o, path=''):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ('nguon', 'nguon_co_dong', 'nguon_tp') and isinstance(v, list):
                        for x in v: assert x in S, (path, x)
                    else: walk(v, path + '/' + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    if isinstance(v, list) and len(v) >= 3 and isinstance(v[2], (list, tuple)):  # dòng [tên, giá trị, nguồn]
                        for x in v[2]: assert x in S, (path, x)
                    walk(v, path)
        walk(d)
        for dc in d['doi_chieu']:
            for _, _, k in dc['cac_so']: assert k in S, k
        used = set(json.dumps(d, ensure_ascii=False).count('"%s"' % k) > 1 for k in S)
        json.dump(d, open(ROOT + s.tep, 'w'), ensure_ascii=False, indent=1)
        L = json.load(open(ROOT + 'danh-sach.json'))
        for c in L['cong_ty']:
            if c['ma'] == d['ma']: c['tep'] = s.tep
        json.dump(L, open(ROOT + 'danh-sach.json', 'w'), ensure_ascii=False, indent=1)
        print(d['ma'], 'ok', len(d['thuc_the']), 'thực thể', len(d['quan_he']), 'quan hệ', len(S), 'nguồn')
