"""Dựng chỉ mục tìm kiếm chung cho cả website: data/tim-kiem.json

Chạy lại mỗi khi thêm hồ sơ doanh nghiệp, thêm mã vào bảng giá hay đổi danh sách quốc gia/thành phố:
    python3 scripts/tim_kiem.py

Mỗi mục là một mảng gọn: [loai, ten, phu, khoa_tim, dich]
  loai : trang | cong_ty | nguoi | ma | quoc_gia | thanh_pho
  ten  : tên hiển thị
  phu  : dòng phụ (mã, ngành, sàn, quốc gia…)
  khoa_tim : các tên gọi khác để tìm (tiếng Anh, mã, tên ngắn), cách nhau bằng " | "
  dich : nơi đến. Chuỗi bắt đầu bằng "url:" là đường dẫn; "dia:lon,lat,zoom" là bay tới điểm trên địa cầu;
         "lenh:<ten>" là bật một tính năng trên địa cầu (ví dụ lenh:dong-von).
"""
import json, os, re, subprocess, datetime as dt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(ROOT, *a)
out = []
def add(loai, ten, phu, khoa, dich):
    out.append([loai, ten, phu, ' | '.join(k for k in khoa if k), dich])

# 1) Trang và tính năng
for ten, phu, khoa, dich in (
    ('Dòng vốn thế giới', 'Địa cầu: dòng vốn giữa các nước', ['dong von', 'capital flow', 'FDI', 'dòng tiền', 'địa cầu'], 'lenh:dong-von'),
    ('Bảng giá trực tiếp', 'Cổ phiếu, chỉ số, vàng, tiền tệ, tiền mã hóa', ['bang gia', 'gia', 'price board', 'chứng khoán'], 'url:bang-gia.html'),
    ('Bản đồ doanh nghiệp', 'Sở hữu, lãnh đạo, tài chính, nợ vay', ['doanh nghiep', 'cong ty', 'company map', 'cổ đông'], 'url:doanh-nghiep.html'),
    ('Lịch sử kinh tế 1880–2026', 'Số liệu từng nước theo năm', ['lich su', 'history', 'năm'], 'lenh:lich-su'),
    ('Tin tức', 'Tin thị trường mới', ['tin', 'news'], 'lenh:tin-tuc'),
    ('Mô hình rủi ro', 'Thử sốc rút vốn, xác suất rút vốn', ['mo hinh', 'model', 'stress test'], 'lenh:mo-hinh'),
    ('Thị trường', 'Chỉ số chính trên địa cầu', ['thi truong', 'market'], 'lenh:thi-truong'),
):
    add('trang', ten, phu, khoa, dich)

TEN_NGAN = {'VIC': 'Vingroup', 'TCX': 'Chứng khoán Kỹ Thương (TCBS)', 'MBB': 'MB (Ngân hàng Quân đội)', 'VIB': 'VIB', 'SHB': 'SHB', 'ACB': 'ACB (Ngân hàng Á Châu)', 'FPT': 'FPT', 'DGC': 'Hóa chất Đức Giang', 'VJC': 'Vietjet', 'VNM': 'Vinamilk', 'VPB': 'VPBank'}
# 3) Mã trên bảng giá (đọc thẳng khai báo D, NV, NH trong bang-gia.html bằng node)
h = open(P('bang-gia.html'), encoding='utf8').read()
def grab(name):
    i = h.index(f'const {name}=')
    j = h.index('};', i) + 2
    return h[i:j]
js = h[h.index('const D='):h.index('const NV=')] + grab('NV') + 'const NH=' + h[h.index('const NH=') + 9:h.index('};', h.index('const NH=')) + 1] + ';' + \
     'process.stdout.write(JSON.stringify({D,NV,NH}))'
res = subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True)
B = json.loads(res.stdout)
# 2) Công ty VN30 và các thực thể trong hồ sơ
ds = json.load(open(P('data', 'dn', 'danh-sach.json')))
for c in ds['cong_ty']:
    dich = f"url:doanh-nghiep.html?ma={c['ma']}" if c.get('tep') else f"url:bang-gia.html?ma=v:{c['ma']}"
    ngan = TEN_NGAN.get(c['ma']) or B['NV'].get(c['ma']) or c['ten']
    add('cong_ty', ngan, f"{c['ma']} · {c['ten']}" + ('' if c.get('tep') else ' · hồ sơ đang thu thập'), [c['ma'], c['ten'], c['nganh']], dich)
seen_nguoi = {}
for c in ds['cong_ty']:
    if not c.get('tep'):
        continue
    d = json.load(open(P('data', 'dn', c['tep'])))
    for e in d['thuc_the']:
        if e.get('trungtam'):
            continue
        if e['loai'] == 'ca_nhan':
            k = e['ten']
            seen_nguoi.setdefault(k, []).append((c['ma'], e.get('vai', '')))
        elif e.get('ma') and any(x['ma'] == e['ma'] for x in ds['cong_ty']):
            continue  # đã có ở danh sách VN30
        else:
            add('lien_quan', e['ten'], (f"{e.get('san', '')}: {e['ma']} · " if e.get('ma') else '') + f"liên quan {c['ma']}",
                [e.get('ngan', ''), e.get('ma', '')], f"url:doanh-nghiep.html?ma={c['ma']}#ban-do")
for ten, ls in seen_nguoi.items():
    ma0, vai = ls[0]
    add('nguoi', ten, ' · '.join(f"{m}" for m, _ in ls) + (f" · {vai.split(';')[0]}" if vai else ''), [], f"url:doanh-nghiep.html?ma={ma0}#ban-do")

LOAI = {'i': 'Chỉ số Việt Nam', 'b': 'Tiền mã hóa', 'm': 'Giá', 'c': 'Thị trường thế giới'}
for k, (ten, phu, _) in B['D'].items():
    add('ma', ten, (phu + ' · ' if phu else '') + LOAI.get(k[0], ''), [k[2:].lstrip('.@^'), k], f"url:bang-gia.html?ma={k}")
vn = set(B['NV'])
for _, (_, lst) in B['NH'].items():
    vn.update(lst)
for m in sorted(vn):
    if any(c['ma'] == m for c in ds['cong_ty']):
        continue  # VN30 đã có mục công ty
    add('ma', m, (B['NV'].get(m) or 'Cổ phiếu') + ' · HOSE/HNX', [m], f"url:bang-gia.html?ma=v:{m}")

# 4) Quốc gia và thành phố
for x in json.load(open(P('data', 'countries.json')))['f']:
    alias = {'USA': ['Mỹ', 'US'], 'GBR': ['Anh', 'UK'], 'KOR': ['Nam Hàn'], 'PRK': ['Bắc Hàn'], 'ARE': ['UAE'], 'RUS': ['Nga'], 'TWN': ['Đài Loan']}.get(x['a'], [])
    add('quoc_gia', x['v'], 'Quốc gia', [x['n'], x['a']] + alias, f"dia:{x['lx']:.3f},{x['ly']:.3f},4")
cities = json.load(open(P('data', 'places.json')))['cities']
for r in sorted(cities, key=lambda r: -r[6])[:800] + [r for r in cities if r[4] == 'Vietnam' and r[6] < 300000]:
    lon, lat, en, vi, nuoc = r[0], r[1], r[2], r[3], r[4]
    alias = {'Ho Chi Minh City': ['TP HCM', 'TPHCM', 'HCM', 'Sài Gòn', 'Saigon'], 'Hanoi': ['HN', 'Thủ đô'], 'Da Nang': ['DN']}.get(en, [])
    add('thanh_pho', vi or en, f"Thành phố · {nuoc}", [en] + alias, f"dia:{lon:.3f},{lat:.3f},7")

# bỏ trùng (cùng loại + tên + đích)
uniq, seen = [], set()
for x in out:
    k = (x[0], x[1], x[4])
    if k not in seen:
        seen.add(k); uniq.append(x)
doc = dict(phien_ban=dt.date.today().isoformat(), cot=['loai', 'ten', 'phu', 'khoa_tim', 'dich'], muc=uniq)
json.dump(doc, open(P('data', 'tim-kiem.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(uniq), 'mục', dict(Counter(x[0] for x in uniq)), os.path.getsize(P('data', 'tim-kiem.json')) // 1024, 'KB')
