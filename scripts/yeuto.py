#!/usr/bin/env python3
"""Lấy lịch sử ngày của các yếu tố toàn cầu, ghi yeu-to/<tên>.csv ở nhánh lich-su. Mỗi ngày một lần.

Chạy: python3 scripts/yeuto.py <thư mục lịch sử>
"""
import csv, datetime as dt, json, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import get, parse_vn

YH = {"VIX": "^VIX", "DXY": "DX-Y.NYB", "US10Y": "^TNX", "US3M": "^IRX", "SP500": "^GSPC", "USDVND": "VND=X", "USDJPY": "JPY=X", "N225": "^N225", "EEM": "EEM", "BRENT": "BZ=F", "VANG": "GC=F", "HYG": "HYG", "MOVE": "^MOVE", "DONG_KL": "HG=F", "USDCNY": "CNY=X", "HSI": "^HSI"}


def doc(p):
    try:
        with open(p, encoding="utf-8", newline="") as f:
            return {r["ngay"]: r["gia_tri"] for r in csv.DictReader(f)}
    except OSError:
        return {}


def ghi(p, d):
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["ngay", "gia_tri"])
        w.writerows(sorted(d.items()))


def yahoo(s, tu):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(s)}?period1={tu}&period2={int(time.time())}&interval=1d"
    r = json.loads(get(u))["chart"]["result"][0]
    g = r["meta"].get("gmtoffset", 0)
    return {dt.datetime.fromtimestamp(t + g, dt.timezone.utc).strftime("%Y-%m-%d"): f"{c:.6g}" for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c}


def vnindex(tu):
    r = json.loads(get(f"https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date&size=6000&q=code:VNINDEX~date:gte:{tu}"))["data"]
    return {x["date"]: f"{x['close']:.6g}" for x in r if x.get("close")}


def main():
    h = sys.argv[1] + "/yeu-to"
    os.makedirs(h, exist_ok=True)
    nay = dt.datetime.now(dt.timezone.utc)
    moc = f"{h}/lan-cuoi.txt"
    thieu = [t for t in YH if not os.path.exists(f"{h}/{t}.csv")]
    if not thieu and os.path.exists(moc) and open(moc).read().strip() == nay.strftime("%Y-%m-%d") and "--ep" not in sys.argv:
        return print("yếu tố: hôm nay đã lấy")
    loi = 0
    for ten in [*YH, "VNINDEX", "VN_NGOAI"]:
        p = f"{h}/{ten}.csv"
        d = doc(p)
        try:
            gan = (nay - dt.timedelta(days=20)).strftime("%Y-%m-%d")
            if ten == "VNINDEX":
                n = vnindex(gan if d else "2010-01-01")
            elif ten == "VN_NGOAI":
                n = {k: str(round(v)) for k, v in parse_vn(get("https://api-finfo.vndirect.com.vn/v4/foreigns?sort=tradingDate&size=9999&q=code:STOCK_HOSE,STOCK_HNX,STOCK_UPCOM~tradingDate:gte:" + (gan if d else "2010-01-01")))}
            else:
                n = yahoo(YH[ten], int(time.time()) - 20 * 86400 if d else 1104537600)
            if len(n) < 5:
                raise RuntimeError(f"chỉ có {len(n)} dòng")
            d.update(n)
            ghi(p, d)
            print(ten, len(d), min(d), max(d), d[max(d)])
        except Exception as e:
            loi += 1
            print("LỖI", ten, str(e)[:200])
        time.sleep(1)
    if loi < 3:
        open(moc, "w").write(nay.strftime("%Y-%m-%d"))


if __name__ == "__main__":
    main()
