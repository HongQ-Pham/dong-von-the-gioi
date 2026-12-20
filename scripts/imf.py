"""Đọc API SDMX của IMF: imf(bộ số, khóa, tham số) -> [(thuộc tính, [(kỳ, giá trị)…])]"""
import re, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (compatible; dia-cau-dong-von/1.0)", "Accept": "*/*"}


def get(u, t=240):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t) as r:
                return r.read()
        except Exception as e:
            loi = e
            time.sleep(4)
    raise RuntimeError(str(loi)[:150])


def imf(bo, khoa, q):
    b = get(f"https://api.imf.org/external/sdmx/2.1/data/IMF.STA,{bo}/{khoa}?{q}").decode()
    out = []
    for m in re.finditer(r"<Series ([^>]*)>(.*?)</Series>", b, re.S):
        o = [(x, float(y)) for x, y in re.findall(r'TIME_PERIOD="([^"]+)" OBS_VALUE="([-\d.eE+]+)"', m[2])]
        if o:
            out.append((dict(re.findall(r'(\w+)="([^"]*)"', m[1])), sorted(o)))
    if not out:
        raise RuntimeError(f"{bo}: rỗng")
    return out
