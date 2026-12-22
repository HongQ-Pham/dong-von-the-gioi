"""Kiểm tra link nguồn của mọi hồ sơ data/dn/*.json (chạy hằng tuần trên GitHub Actions).

Ghi báo cáo Markdown ra tệp chỉ định (mặc định /tmp/link.md). In 'CHET=<số>' ở dòng cuối.
Chỉ coi là link chết khi máy chủ trả 404 hoặc 410. 401/403/429/lỗi mạng ghi là "không kiểm được"
vì nhiều trang báo chặn máy chủ GitHub, không có nghĩa link hỏng.
"""
import json, os, sys, urllib.request, urllib.error, concurrent.futures as cf

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'dn')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36'


def thu(url):
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(url, method=method, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if method == 'HEAD' and e.code in (403, 405, 400, 501):
                continue
            return e.code
        except Exception as e:  # noqa: BLE001
            if method == 'HEAD':
                continue
            return type(e).__name__
    return 'không rõ'


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/link.md'
    L = json.load(open(os.path.join(ROOT, 'danh-sach.json')))
    links = {}
    for c in L['cong_ty']:
        if not c.get('tep'):
            continue
        d = json.load(open(os.path.join(ROOT, c['tep'])))
        for k, v in d.get('nguon', {}).items():
            links.setdefault(v.get('url', ''), []).append(f"{c['ma']}:{k}")
    with cf.ThreadPoolExecutor(8) as ex:
        kq = dict(zip(links, ex.map(thu, links)))
    chet = {u: s for u, s in kq.items() if s in (404, 410)}
    ko = {u: s for u, s in kq.items() if not (isinstance(s, int) and s < 400) and u not in chet}
    with open(out, 'w') as f:
        f.write(f'Đã thử {len(kq)} link nguồn trong {sum(1 for c in L["cong_ty"] if c.get("tep"))} hồ sơ.\n\n')
        f.write(f'### Link chết (404/410): {len(chet)}\n')
        for u, s in sorted(chet.items()):
            f.write(f'- `{s}` {u} — dùng ở {", ".join(links[u])}\n')
        f.write(f'\n### Không kiểm được (máy chủ chặn hoặc lỗi mạng, cần mở bằng trình duyệt): {len(ko)}\n')
        for u, s in sorted(ko.items()):
            f.write(f'- `{s}` {u} — {", ".join(links[u])}\n')
    print(f'CHET={len(chet)}')


if __name__ == '__main__':
    main()
