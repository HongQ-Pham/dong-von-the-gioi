"""Câu kết luận tự động cho bảng dòng vốn từng nước: data/ket-luan.json

Mỗi nước, mỗi loại vốn, mỗi chiều (vào/ra) có 1–3 câu ngắn trả lời "điều đáng chú ý là gì".
Chỉ dùng số đã có trong data/cap_*.json, data/cap_totals.json; không thêm số mới.
Chạy lại sau khi cập nhật dữ liệu dòng vốn:  python3 scripts/ket_luan.py
"""
import json, os, datetime as dt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
P = lambda *a: os.path.join(ROOT, 'data', *a)
F = json.load(open(P('countries.json')))['f']
NGAN = {'GBR': 'Anh', 'ARE': 'UAE', 'KOR': 'Hàn Quốc', 'PRK': 'Triều Tiên'}
TEN = [NGAN.get(x['a'], x['v']) for x in F]
ISO = [x['a'] for x in F]
NGAN_EN = {'GBR': 'UK', 'ARE': 'UAE', 'KOR': 'South Korea', 'PRK': 'North Korea', 'USA': 'the US'}
TEN_EN = [NGAN_EN.get(x['a'], x['n']) for x in F]
EN = {}  # câu tiếng Việt -> câu tiếng Anh, ghi ra data/ket-luan.en.json cho i18n.js
LOAI_EN = {'fdi': ('FDI', 'stock'), 'eq': ('equity investment', 'stock'), 'bond': ('bond investment', 'stock'),
           'bank': ('bank credit', 'outstanding'), 'gov': ('government lending', 'outstanding'), 'rem': ('remittances', 'sent in')}
LY_DO_EN = {
    'fdi': 'many investing countries (e.g. Singapore) do not report FDI by recipient country to the IMF',
    'bank': 'BIS keeps confidential the names of some countries whose banks lend',
    'gov': 'the World Bank pools joint lenders and does not split out each country',
}

LOAI = {  # tên, cách nói số, nguồn cặp nước, nguồn tổng
    'fdi': ('vốn FDI', 'đang nắm giữ', 'IMF (CDIS)', 'UNCTAD'),
    'eq': ('vốn cổ phiếu', 'đang nắm giữ', 'IMF (CPIS)', None),
    'bond': ('vốn trái phiếu', 'đang nắm giữ', 'IMF (CPIS)', None),
    'bank': ('tín dụng ngân hàng', 'dư nợ', 'BIS', 'BIS'),
    'gov': ('vốn chính phủ cho vay', 'dư nợ', 'World Bank', 'World Bank'),
    'rem': ('kiều hối', 'chuyển trong', 'World Bank', None),
}
LY_DO = {  # vì sao có phần chưa phân bổ theo nước
    'fdi': 'nhiều nước đầu tư (ví dụ Singapore) không báo cáo FDI theo từng nước nhận cho IMF',
    'bank': 'BIS giữ kín tên một số nước có ngân hàng cho vay',
    'gov': 'World Bank gộp các bên cho vay chung, không tách tên từng nước',
}


def usd(m):  # m: triệu USD
    a = abs(m)
    if a >= 1000:
        s = f"{m / 1000:,.1f} tỷ USD"
    else:
        s = f"{m:,.0f} triệu USD"
    return s.replace(',', '#').replace('.', ',').replace('#', '.')


def usd_en(m):
    a = abs(m)
    return f"USD {m / 1000:,.1f} billion" if a >= 1000 else f"USD {m:,.0f} million"


def pct_en(x):
    return (f"{x:.0f}" if x >= 10 else f"{x:.1f}") + '%'


def pct(x):
    return (f"{x:.0f}" if x >= 10 else f"{x:.1f}").replace('.', ',') + '%'


def doc(loai):
    p = P(f'cap_{loai}.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def cap_nuoc(nam_dl):
    """{(o,i): v} cho một năm"""
    l = nam_dl.get('l', [])
    return {(l[k], l[k + 1]): l[k + 2] for k in range(0, len(l), 4)}


out = {}
dem = 0
TOT = json.load(open(P('cap_totals.json')))
for loai, (ten_loai, cach, ng_cap, ng_tong) in LOAI.items():
    D = doc(loai)
    if not D:
        continue
    nam = max(D, key=int)
    cur = cap_nuoc(D[nam])
    cu = cap_nuoc(D[str(int(nam) - 5)]) if str(int(nam) - 5) in D else {}
    tongs = {int(k): v for k, v in (D[nam].get('t') or {}).items()}
    for chieu, vi_tri in (('vao', 1), ('ra', 0)):
        theo_nuoc = {}
        for (o, i), v in cur.items():
            me, kia = (i, o) if vi_tri == 1 else (o, i)
            theo_nuoc.setdefault(me, []).append((kia, v))
        for me, ds in theo_nuoc.items():
            ds.sort(key=lambda x: -x[1])
            s = sum(v for _, v in ds)
            tong_i = (D[nam].get('i' if chieu == 'vao' else 'o') or {}).get(str(me))
            if tong_i:
                s = tong_i[0]  # cùng cách cộng với giao diện địa cầu
            if s <= 0 or len(ds) < 1:
                continue
            pub = tongs.get(me) if chieu == 'vao' and ng_tong else None
            tot = max(s, pub or 0)
            cau = []; en = []
            ky = f'năm {nam}' if loai == 'rem' else f'cuối {nam}' if int(nam) < dt.date.today().year else f'kỳ mới nhất năm {nam}'
            dau = f"{ten_loai[0].upper() + ten_loai[1:]} {'vào' if chieu == 'vao' else 'từ'} {TEN[me]} {'' if chieu == 'vao' else 'ra nước ngoài '}{cach} {ky}: {usd(tot)}".replace('  ', ' ')
            dau += f" (tổng theo {ng_tong})." if pub and pub >= s else f" (cộng từ {len(ds)} cặp nước, {ng_cap})."
            ln, cn = LOAI_EN[loai]
            ky_en = f'in {nam}' if loai == 'rem' else f'at end-{nam}' if int(nam) < dt.date.today().year else f'latest period of {nam}'
            if loai == 'rem':
                d_en = f"{ln[0].upper() + ln[1:]} {'into' if chieu == 'vao' else 'from'} {TEN_EN[me]}{'' if chieu == 'vao' else ' abroad'} sent {ky_en}: {usd_en(tot)}"
            else:
                d_en = f"{ln[0].upper() + ln[1:]} {'in' if chieu == 'vao' else 'from'} {TEN_EN[me]}{'' if chieu == 'vao' else ' abroad'}, {cn} {ky_en}: {usd_en(tot)}"
            d_en += f" ({ng_tong} total)." if pub and pub >= s else f" (summed from {len(ds)} country pairs, {ng_cap})."
            cau.append(dau); en.append(d_en)
            k1, v1 = ds[0]
            top3 = sum(v for _, v in ds[:3])
            tang = ''; tang_en = ''
            key = (k1, me) if chieu == 'vao' else (me, k1)
            if cu.get(key):  # so với 5 năm trước, chỉ khi có số cùng cặp
                g = v1 / cu[key] - 1
                if abs(g) >= .1:
                    tang = f", {'tăng' if g > 0 else 'giảm'} {pct(abs(g) * 100)} so với {int(nam) - 5}"
                    tang_en = f", {'up' if g > 0 else 'down'} {pct_en(abs(g) * 100)} from {int(nam) - 5}"
            c2 = f"Lớn nhất là {TEN[k1]} ({pct(v1 / tot * 100)}{tang})"
            c2e = f"Largest is {TEN_EN[k1]} ({pct_en(v1 / tot * 100)}{tang_en})"
            if len(ds) >= 3:
                c2 += f"; ba {'nguồn' if chieu == 'vao' else 'nơi nhận'} đầu chiếm {pct(top3 / tot * 100)}"
                c2e += f"; the top three {'sources' if chieu == 'vao' else 'destinations'} account for {pct_en(top3 / tot * 100)}"
            cau.append(c2 + '.'); en.append(c2e + '.')
            if pub and pub - s > pub * .1:
                cau.append(f"{pct((pub - s) / pub * 100)} chưa phân bổ được theo nước vì {LY_DO.get(loai, 'thiếu báo cáo song phương')}; đây không phải vốn không rõ nguồn gốc.")
                en.append(f"{pct_en((pub - s) / pub * 100)} cannot be allocated by country because {LY_DO_EN.get(loai, 'bilateral reporting is missing')}; this is not capital of unknown origin.")
            # dòng FDI ròng trong năm (UNCTAD), so với trung bình 3 năm trước
            if loai == 'fdi' and str(me) in TOT:
                arr = TOT[str(me)].get('i' if chieu == 'vao' else 'o') or []
                n0 = min(int(nam), 2025) - 1990
                if 3 <= n0 < len(arr) and arr[n0] is not None and all(arr[n0 - j] is not None for j in (1, 2, 3)):
                    tb = sum(arr[n0 - j] for j in (1, 2, 3)) / 3
                    v0, chi = arr[n0], ('vào' if chieu == 'vao' else 'ra')
                    if v0 < 0:
                        cau.append(f"Năm {1990 + n0} FDI bị rút ròng {usd(-v0)} ({'vốn ra nhiều hơn vào' if chieu == 'vao' else 'vốn hồi hương nhiều hơn đi'}), theo UNCTAD.")
                        en.append(f"In {1990 + n0} FDI saw a net withdrawal of {usd_en(-v0)} ({'more capital left than came in' if chieu == 'vao' else 'more capital was repatriated than went out'}), per UNCTAD.")
                    elif tb >= 50:
                        g = v0 / tb - 1
                        xu = 'cao hơn' if g > .1 else 'thấp hơn' if g < -.1 else 'gần bằng'
                        cau.append(f"Dòng FDI ròng {chi} năm {1990 + n0}: {usd(v0)}, {xu} trung bình 3 năm trước ({usd(tb)}) theo UNCTAD.")
                        xe = 'above' if g > .1 else 'below' if g < -.1 else 'close to'
                        en.append(f"Net FDI {'inflow' if chieu == 'vao' else 'outflow'} in {1990 + n0}: {usd_en(v0)}, {xe} the previous 3-year average ({usd_en(tb)}), per UNCTAD.")
                    elif v0 >= 50:
                        cau.append(f"Dòng FDI ròng {chi} năm {1990 + n0}: {usd(v0)} theo UNCTAD.")
                        en.append(f"Net FDI {'inflow' if chieu == 'vao' else 'outflow'} in {1990 + n0}: {usd_en(v0)}, per UNCTAD.")
            assert len(cau) == len(en)
            EN.update(zip(cau, en))
            out.setdefault(ISO[me], {}).setdefault(loai, {})[chieu] = {'nam': int(nam), 'cau': cau}
            dem += 1

doc_out = dict(phien_ban=dt.date.today().isoformat(),
               ghi_chu='Câu tự sinh từ data/cap_*.json và data/cap_totals.json theo quy tắc cố định trong scripts/ket_luan.py; không thêm số ngoài dữ liệu đã có.',
               nhan_chua_phan_bo={k: 'Chưa phân bổ theo nước' for k in LY_DO}, ly_do_chua_phan_bo=LY_DO, nuoc=out)
json.dump(doc_out, open(P('ket-luan.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
EN['Chưa phân bổ theo nước'] = 'Not allocated by country'
for k, v in LY_DO.items():
    EN[v] = LY_DO_EN[k]
json.dump(dict(dict=EN), open(P('ket-luan.en.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(dem, 'đoạn kết luận cho', len(out), 'nước;', os.path.getsize(P('ket-luan.json')) // 1024, 'KB')
for loai in ('fdi', 'bank', 'eq'):
    v = out.get('VNM', {}).get(loai, {}).get('vao')
    if v:
        print('VNM', loai, '→', ' '.join(v['cau']))
