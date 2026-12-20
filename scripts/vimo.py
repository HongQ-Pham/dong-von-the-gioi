#!/usr/bin/env python3
"""Lấy chỉ số vĩ mô và tài chính toàn cầu từ nguồn gốc (BLS, Bộ Tài chính Mỹ, BIS), ghi <live>/vimo.json. Vài giờ một lần.

Chạy: python3 scripts/vimo.py <thư mục live>
Nguồn nào lỗi thì giữ số cũ kèm ngày cũ, không điền số đoán.
"""
import csv, datetime as dt, io, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import get, load, save

BLS = {"CPI": "CUUR0000SA0", "CPI_LOI": "CUUR0000SA0L1E", "THAT_NGHIEP": "LNS14000000", "VIEC_LAM": "CES0000000001"}
BIS = ["US", "XM", "JP", "CN", "GB", "KR", "IN", "ID", "TH", "MY", "PH", "AU", "CH", "BR", "HK", "CA", "NZ", "SE", "NO", "DK", "PL", "CZ", "HU", "RO", "TR", "ZA", "MX", "CL", "CO", "PE", "IL", "SA", "RU", "AR"]


def bls(k):
    """Cục Thống kê Lao động Mỹ: chỉ số theo tháng, 3 năm gần nhất"""
    r = json.loads(get(f"https://api.bls.gov/publicAPI/v1/timeseries/data/{BLS[k]}"))
    if not r.get("Results"):
        raise RuntimeError(str(r.get("message"))[:100])
    v = [[f"{x['year']}-{x['period'][1:]}", float(x["value"])] for x in r["Results"]["series"][0]["data"] if x["period"] != "M13" and x["value"] not in ("-", "")]
    return sorted(v)


def kho_bac(k):
    """Bộ Tài chính Mỹ: đường cong lợi suất danh nghĩa (DN) và thực (TT) theo ngày"""
    loai = {"DN": "daily_treasury_yield_curve", "TT": "daily_treasury_real_yield_curve"}[k]
    out = []
    for y in (dt.date.today().year - 1, dt.date.today().year):
        u = f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type={loai}&field_tdr_date_value={y}&page&_format=csv"
        for x in csv.DictReader(io.StringIO(get(u).decode())):
            m, d, n = x["Date"].split("/")
            c = {a.strip().upper(): b for a, b in x.items() if a}
            lay = (lambda *t: next((float(c[i]) for i in t if c.get(i)), None))
            out.append([f"{n}-{m}-{d}", lay("2 YR"), lay("5 YR"), lay("10 YR"), lay("3 MO")])
    return sorted(out)[-300:]


def bis(c):
    t = (dt.date.today() - dt.timedelta(days=1100)).isoformat()
    r = csv.DictReader(io.StringIO(get(f"https://stats.bis.org/api/v1/data/WS_CBPOL/D.{c}?startPeriod={t}&format=csv").decode()))
    v = [[x["TIME_PERIOD"], float(x["OBS_VALUE"])] for x in r if x.get("OBS_VALUE") not in ("", "NaN", None)]
    v.sort()
    return [p for i, p in enumerate(v) if i == 0 or p[1] != v[i - 1][1]] + [v[-1]]      # chỉ giữ lần đổi và ngày mới nhất


def main():
    p = f"{sys.argv[1]}/vimo.json"
    d = load(p)
    du = all(x in d.get(k, {}) for k, L in (("m", BLS), ("k", ["DN", "TT"]), ("b", BIS)) for x in L)
    if d.get("t", 0) > time.time() - (3300 if du else 300) and "--ep" not in sys.argv:
        return print("vĩ mô: vừa lấy")
    d.setdefault("m", {})
    d.setdefault("k", {})
    d.pop("f", None)
    d.setdefault("b", {})
    loi = []
    for k, L, h in (("m", BLS, bls), ("k", ["DN", "TT"], kho_bac), ("b", BIS, bis)):
        hong = 0
        for s in L:
            if hong >= 3:
                break
            try:
                v = h(s)
                if not v:
                    raise RuntimeError("rỗng")
                d[k][s] = v
                print(k, s, len(v), v[-1])
            except Exception as e:
                hong += 1
                loi.append(f"{s}: {str(e)[:120]}")
                print("LỖI", loi[-1])
            time.sleep(.3)
    d["t"], d["err"] = int(time.time()), loi
    save(p, d)


if __name__ == "__main__":
    main()
