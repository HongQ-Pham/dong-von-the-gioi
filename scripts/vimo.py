#!/usr/bin/env python3
"""Lấy chỉ số vĩ mô và tài chính toàn cầu từ nguồn gốc (FRED, BIS), ghi <live>/vimo.json. Vài giờ một lần.

Chạy: python3 scripts/vimo.py <thư mục live>
Nguồn nào lỗi thì giữ số cũ kèm ngày cũ, không điền số đoán.
"""
import csv, datetime as dt, io, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import get, load, save

FRED = ["DFEDTARU", "DFEDTARL", "CPIAUCSL", "CPILFESL", "UNRATE", "PAYEMS", "T10Y2Y", "T10Y3M", "DFII10", "BAMLH0A0HYM2", "BAMLEMCBPIOAS", "WALCL", "DTWEXBGS", "DGS10", "NFCI", "STLFSI4"]
BIS = ["US", "XM", "JP", "CN", "GB", "KR", "IN", "ID", "TH", "MY", "PH", "AU", "CH", "BR", "HK"]


def fred(s):
    t = (dt.date.today() - dt.timedelta(days=1900)).isoformat()
    r = list(csv.reader(io.StringIO(get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd={t}").decode())))
    return [[a, float(b)] for a, b in r[1:] if b not in ("", ".")]


def bis(c):
    t = (dt.date.today() - dt.timedelta(days=1100)).isoformat()
    r = csv.DictReader(io.StringIO(get(f"https://stats.bis.org/api/v1/data/WS_CBPOL/D.{c}?startPeriod={t}&format=csv").decode()))
    v = [[x["TIME_PERIOD"], float(x["OBS_VALUE"])] for x in r if x.get("OBS_VALUE") not in ("", "NaN", None)]
    v.sort()
    return [p for i, p in enumerate(v) if i == 0 or p[1] != v[i - 1][1]] + [v[-1]]      # chỉ giữ lần đổi và ngày mới nhất


def main():
    p = f"{sys.argv[1]}/vimo.json"
    d = load(p)
    if d.get("t", 0) > time.time() - 10000 and "--ep" not in sys.argv:
        return print("vĩ mô: vừa lấy")
    d.setdefault("f", {})
    d.setdefault("b", {})
    loi = []
    for k, L, h in (("f", FRED, fred), ("b", BIS, bis)):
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
            time.sleep(.5)
    d["t"], d["err"] = int(time.time()), loi
    save(p, d)


if __name__ == "__main__":
    main()
