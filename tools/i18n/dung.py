"""Dựng các gói từ điển tiếng Anh cho i18n.js.

Nguồn (sửa ở đây, không sửa i18n/*.json bằng tay):
  tools/i18n/mau.py          mẫu regex cho chuỗi có số, ngày (đơn vị, ngày tháng, thứ...)
  tools/i18n/ui.tsv          giao diện: index, bảng giá, hồ sơ DN, phương pháp   -> i18n/en.json
  tools/i18n/du-lieu.tsv     nội dung dữ liệu (hồ sơ DN, tin, nguồn...)          -> i18n/en-du-lieu.json
  tools/i18n/dia-danh.tsv    địa danh, nước, thành phố                           -> i18n/en-dia-danh.json
  tools/i18n/dong-von.tsv    bảng Dòng vốn trên index (+ mau_dong_von.py)        -> i18n/en-dong-von.json
  tools/i18n/dn/<tệp>.tsv    hồ sơ doanh nghiệp data/dn/<tệp>.json, mỗi hồ sơ một tệp -> i18n/dn/<tệp>.json (một gói mỗi hồ sơ,
  tools/i18n/dn.tsv          chuỗi hồ sơ dùng chung nhiều hồ sơ, danh-sach.json   -> các gói trên + i18n/dn/_chung.json
                             i18n.js tự tải khi trang đọc data/dn/<tệp> ở chế độ EN)
Mỗi dòng TSV: <tiếng Việt>\t<tiếng Anh>. Dòng bắt đầu bằng # là ghi chú.
Chạy: python3 tools/i18n/dung.py
"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
sys.path.insert(0, D)
from mau import PAT
from mau_dong_von import PAT_DV, PAT_DAU


def doc(ten):
    p = os.path.join(D, ten); out = {}
    if not os.path.exists(p):
        return out
    for i, line in enumerate(open(p, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'):
            continue
        if '\t' not in line:
            raise SystemExit(f'{ten}:{i}: thiếu TAB: {line[:60]}')
        vi, en = line.split('\t', 1)
        vi = ' '.join(vi.split()); en = en.strip()
        if vi in out and out[vi] != en:
            print(f'cảnh báo {ten}:{i}: trùng khóa khác nghĩa: {vi[:50]}')
        out[vi] = en
    return out


def ghi(ten, obj):
    p = os.path.join(ROOT, 'i18n', ten)
    json.dump(obj, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(ten, len(obj.get('dict', {})), 'câu,', len(obj.get('pat', [])), 'mẫu,', os.path.getsize(p) // 1024, 'KB')


def ghi_goi(p, d):
    """Mỗi chuỗi một dòng, xếp theo khóa: hai PR thêm chuỗi khác nhau thì git tự gộp được, không xung đột."""
    with open(p, 'w', encoding='utf-8') as f:
        f.write('{"dict":{\n')
        f.write(',\n'.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False) for k, v in sorted(d.items())))
        f.write('\n}}\n')


def ghi_dn():
    from trich_dn import chuoi, ten_ca_nhan, doc_tsv, doc_chung
    os.makedirs(os.path.join(ROOT, 'i18n', 'dn'), exist_ok=True)
    teps = [c['tep'] for c in json.load(open(os.path.join(ROOT, 'data/dn/danh-sach.json')))['cong_ty'] if c.get('tep')]
    thieu = 0
    m = doc_tsv()   # tra trong mọi tệp: hồ sơ mới dùng lại chuỗi đã dịch ở hồ sơ khác vẫn có bản dịch
    for t in ['danh-sach.json'] + teps:
        d = json.load(open(os.path.join(ROOT, 'data/dn', t)))
        giu = ten_ca_nhan(d) if t != 'danh-sach.json' else set()
        out = {n: n for n in sorted(giu)}   # tên người giữ nguyên, để bộ dịch không coi là thiếu
        for s in chuoi(d, giu):
            if s in m:
                out[s] = m[s]
            else:
                thieu += 1
        ghi_goi(os.path.join(ROOT, 'i18n', 'dn', t), out)
    # Chỉ lấy từ dn.tsv (chuỗi dùng chung), không lấy từ tệp riêng của hồ sơ: thêm hồ sơ mới không làm đổi tệp này,
    # nên hai PR hồ sơ không xung đột ở đây. Mỗi gói hồ sơ đã có đủ chuỗi riêng của nó.
    chung = {k: v for k, v in doc_chung().items() if len(k) <= 40}
    ghi_goi(os.path.join(ROOT, 'i18n', 'dn', '_chung.json'), chung)
    print('i18n/dn/:', len(teps) + 1, 'gói,', thieu, 'chuỗi chưa dịch (chạy tools/i18n/trich_dn.py để xem)')
    return thieu


def thieu_nam():
    """Sự kiện lịch sử (data/nam.json, bảng Lịch sử) phải có bản tiếng Anh trong du-lieu.tsv."""
    import re
    vi = re.compile(r'[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹàáèéìíòóùúýãĩõũ]', re.I)
    m = doc('du-lieu.tsv'); d = json.load(open(os.path.join(ROOT, 'data/nam.json')))
    thieu = sorted({' '.join(x.split()) for L in d.get('e', {}).values() for e in L for x in e
                    if isinstance(x, str) and vi.search(x) and ' '.join(x.split()) not in m})
    print('data/nam.json:', len(thieu), 'sự kiện chưa có bản tiếng Anh trong tools/i18n/du-lieu.tsv')
    for x in thieu[:30]:
        print('   ', x)
    return len(thieu)


if __name__ == '__main__':
    ghi('en.json', dict(dict=doc('ui.tsv'), pat=PAT))
    ghi('en-du-lieu.json', dict(dict=doc('du-lieu.tsv')))
    ghi('en-dia-danh.json', dict(dict=doc('dia-danh.tsv')))
    ghi('en-dong-von.json', dict(dict=doc('dong-von.tsv'), pat_dau=PAT_DAU, pat=PAT_DV))
    t = ghi_dn() + thieu_nam()
    if t and '--chat' in sys.argv:
        raise SystemExit(1)
