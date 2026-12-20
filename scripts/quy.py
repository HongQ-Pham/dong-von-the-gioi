#!/usr/bin/env python3
"""Số tháng và quý mới nhất của từng nước: <live>/quy.json. Mỗi giờ xem có số mới một lần.

Nguồn: IMF (CPI, IL, ITG, ER, BOP, QNEA) và BIS (LBS, TC, SPP). Không có số nào được đoán.
Chạy: python3 scripts/quy.py <thư mục live>
"""
import csv, datetime as dt, io, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imf import get, imf
from thegioi import ISO
from update import load, save

TEN = {"cpi": "IMF, từ cơ quan thống kê từng nước", "res": "IMF, dự trữ ngoại hối không kể vàng", "xk": "IMF, thương mại hàng hóa", "nk": "IMF, thương mại hàng hóa", "fx": "IMF", "ca": "IMF, cán cân thanh toán",
       "fdi": "IMF, cán cân thanh toán", "por": "IMF, cán cân thanh toán", "gdp": "IMF, tài khoản quốc gia theo quý", "bank": "BIS, ngân hàng của 49 nơi báo cáo", "tc": "BIS", "nha": "BIS"}


def ky(p):
    return p.replace("-M", "-")


def nhan():
    n = dt.date.today().year
    m, q = f"startPeriod={n - 2}-01", f"startPeriod={n - 3}-Q1"

    def lay(bo, khoa, tham, chia=1, giu=13, dau=None, ma="COUNTRY"):
        def f():
            d = {}
            for a, o in imf(bo, khoa, tham):
                if dau and not all(a.get(k) == v for k, v in dau.items()):
                    continue
                c = a[ma]
                if len(c) != 3 or not c.isalpha():
                    continue
                v = [[ky(x), float(f"{y / chia:.5g}")] for x, y in o][-giu:]
                if c not in d or v[-1][0] > d[c][-1][0]:
                    d[c] = v
            return d
        return f

    def gdp():
        d = {}
        for a, o in imf("QNEA", ".B1GQ.Q..XDC.Q", q):
            o = dict(o)
            s = [[t, round((o[t] / o[f"{int(t[:4]) - 1}{t[4:]}"] - 1) * 100, 2)] for t in sorted(o) if o.get(f"{int(t[:4]) - 1}{t[4:]}")]
            if not s or abs(s[-1][1]) > 60:
                continue
            c = a["COUNTRY"]
            # ưu tiên số chưa điều chỉnh mùa vụ vì đang so cùng kỳ
            if c not in d or s[-1][0] > d[c][0][-1][0] or s[-1][0] == d[c][0][-1][0] and a["S_ADJUSTMENT"] == "NSA":
                d[c] = (s[-9:], a["S_ADJUSTMENT"])
        return {c: v[0] for c, v in d.items()}

    def bis(u, cot, chia=1, giu=9):
        def f():
            d = {}
            for x in csv.DictReader(io.StringIO(get("https://stats.bis.org/api/v1/data/" + u + f"?startPeriod={n - 2}-Q1&format=csv").decode("utf-8-sig"))):
                c = ISO.get(x[cot]) or ISO2.get(x[cot])
                if c and x["OBS_VALUE"] not in ("", "NaN"):
                    d.setdefault(c, {})[x["TIME_PERIOD"]] = float(f"{float(x['OBS_VALUE']) / chia:.5g}")
            return {c: [list(p) for p in sorted(s.items())][-giu:] for c, s in d.items()}
        return f
    return [("cpi", lay("CPI", ".CPI._T.YOY_PCH_PA_PT.M", m)), ("res", lay("IL", ".RXF11_REVS.USD.M", m, 1e9)), ("xk", lay("ITG", ".XG.FOB_USD.M", m, 1e9)), ("nk", lay("ITG", ".MG.CIF_USD.M", m, 1e9)),
            ("fx", lay("ER", ".XDC_USD.PA_RT.M", m)), ("ca", lay("BOP", ".NETCD_T.CAB.USD.Q", q, 1e9, 9)), ("fdi", lay("BOP", ".L_NIL_T.D_F.USD.Q", q, 1e9, 9)), ("por", lay("BOP", ".L_NIL_T.P_F.USD.Q", q, 1e9, 9)),
            ("gdp", gdp), ("bank", bis("WS_LBS_D_PUB/Q.S.C.A.TO1.A.5J.A.5A.A..N", "L_CP_COUNTRY", 1000)), ("tc", bis("WS_TC/Q..P.A.M.770.A", "BORROWERS_CTY")), ("nha", bis("WS_SPP/Q..R.771", "REF_AREA"))]


def main():
    p = f"{sys.argv[1]}/quy.json"
    d = load(p)
    if time.time() - d.get("t", 0) < 3300 and "--ep" not in sys.argv:
        return print("quý: vừa lấy")
    c, loi = d.setdefault("c", {}), []
    nay = dt.date.today().strftime("%Y-%m")
    for k, f in nhan():
        try:
            r = f()
            if len(r) < 20:
                raise RuntimeError(f"chỉ {len(r)} nước")
            for a, s in r.items():
                s = [x for x in s if x[0] <= nay or "Q" in x[0]]
                cu = c.setdefault(a, {}).get(k)
                if s and (not cu or s[-1][0] >= cu[-1][0]):
                    c[a][k] = s
            print("quý:", k, len(r), "nước; mới nhất", max(s[-1][0] for s in r.values()), "; VNM", (r.get("VNM") or [None])[-1])
        except Exception as e:
            loi.append(f"{k}: {str(e)[:120]}")
            print("LỖI", loi[-1])
        time.sleep(.5)
    d.update(t=int(time.time()), ng=TEN, err=loi)
    save(p, d)


ISO2 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "iso2.json")))
if __name__ == "__main__":
    main()
