#!/usr/bin/env python3
"""Kiểm từng giá của Yahoo bằng nguồn thứ hai và sửa chỗ lệch; thêm giá Việt Nam. Gọi sau update.py.

Chạy: python3 scripts/gia.py <thư mục live>
Ghi vào market.json: q[mã] = [giá, % đổi, số đổi, giờ], x[mã] = [nguồn, giá nguồn kia, lệch %]
Nguồn: 2 = Yahoo và CNBC khớp; C = hai bên lệch, dùng CNBC; Y = chỉ có Yahoo; V = VNDirect; B = Vietcombank; S = Coinbase; P = PNJ
"""
import datetime as dt, json, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import load, save

CN = {"^GSPC": ".SPX", "^DJI": ".DJI", "^IXIC": ".IXIC", "^NDX": ".NDX", "^RUT": ".RUT", "^GSPTSE": ".GSPTSE", "^BVSP": ".BVSP", "^MXX": ".MXX", "^FTSE": ".FTSE", "^GDAXI": ".GDAXI", "^FCHI": ".FCHI", "FTSEMIB.MI": ".FTMIB", "^IBEX": ".IBEX",
      "^SSMI": ".SSMI", "^AEX": ".AEX", "^BSESN": ".BSESN", "^SET.BK": ".SETI", "^KLSE": ".KLSE", "^STI": ".STI", "^JKSE": ".JKSE", "PSEI.PS": ".PSI", "000001.SS": ".SSEC", "^HSI": ".HSI", "^TWII": ".TWII", "^KS11": ".KS11", "^N225": ".N225", "^AXJO": ".AXJO", "^NZ50": ".NZ50",
      "XU100.IS": ".XU100", "^TASI.SR": ".TASI", "^VIX": ".VIX", "DX-Y.NYB": ".DXY", "^IRX": "US3M", "^FVX": "US5Y", "^TNX": "US10Y", "^TYX": "US30Y", "US2Y": "US2Y", "EURUSD=X": "EUR=", "GBPUSD=X": "GBP=", "JPY=X": "JPY=", "CNY=X": "CNY=", "KRW=X": "KRW=", "TWD=X": "TWD=",
      "INR=X": "INR=", "THB=X": "THB=", "IDR=X": "IDR=", "MYR=X": "MYR=", "SGD=X": "SGD=", "HKD=X": "HKD=", "VND=X": "VND=", "GC=F": "@GC.1", "SI=F": "@SI.1", "HG=F": "@HG.1", "BZ=F": "@LCO.1", "CL=F": "@CL.1", "NG=F": "@NG.1", "KC=F": "@KC.1", "ZR=F": "@RR.1", "XAU": "XAU="}
LAI = {"^IRX", "^FVX", "^TNX", "^TYX", "US2Y"}
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36", "Accept": "*/*"}


def get(u):
    for i in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
                return r.read().decode("utf8", "replace")
        except Exception as e:
            loi = e
            time.sleep(3)
    raise RuntimeError(str(loi)[:120])


def so(v):
    try:
        return float(str(v).replace(",", "").replace("%", "").replace("+", ""))
    except ValueError:
        return None


def gio(s):
    s = re.sub(r"\.\d+", "", s or "")
    m = re.match(r"(\d{4}-\d\d-\d\d)(T\d\d:\d\d:\d\d)?([+-]\d{4})?", s)
    if not m:
        return None
    t = dt.datetime.strptime(m[1] + (m[2] or "T21:00:00") + (m[3] or "+0000"), "%Y-%m-%dT%H:%M:%S%z")
    return int(t.timestamp())


def cnbc():
    out = {}
    L = list(CN.values())
    for i in range(0, len(L), 25):
        u = "https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols=" + urllib.parse.quote("|".join(L[i:i + 25])) + "&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=0&output=json"
        for x in json.loads(get(u))["FormattedQuoteResult"]["FormattedQuote"]:
            p, tr = so(x.get("last")), so(x.get("previous_day_closing"))
            if p:
                out[x["symbol"]] = (p, tr, so(x.get("change_pct")), gio(x.get("last_time")))
        time.sleep(1)
    return out


def main():
    p = f"{sys.argv[1]}/market.json"
    m = load(p)
    q, X, loi = m["q"], {}, []
    nay = int(time.time())
    try:
        C = cnbc()
    except Exception as e:
        C = {}
        loi.append(f"CNBC: {e}")
    for s in q:
        X[s] = ["Y", None, None]
    for s, k in CN.items():
        if k not in C:
            continue
        g, truoc, pct, t = C[k]
        if truoc and pct is None or truoc and s in LAI:
            pct = (g / truoc - 1) * 100
        y = q.get(s)
        if y and nay - y[3] < 12 * 86400:
            lech = (y[0] - g) if s in LAI else (y[0] / g - 1) * 100
            if abs(lech) <= (.03 if s in LAI else .5):
                # giá khớp: giữ giá Yahoo, nhưng phần trăm tính từ giá đóng cửa hôm trước của CNBC
                if truoc and truoc != g and abs(y[0] / truoc - 1) < .3:
                    y[1], y[2] = round((y[0] / truoc - 1) * 100, 3), round(y[0] - truoc, 5)
                X[s] = ["2", g, round(lech, 3)]
                continue
            if (t or 0) < y[3] - 4 * 86400:
                X[s] = ["Y", g, round(lech, 3)]
                continue
        else:
            lech = None
        if not truoc or truoc == g:        # cuối tuần CNBC đặt lại giá hôm trước bằng giá chốt: không còn biết mức đổi
            q[s] = [g, y[1] if y else None, y[2] if y else None, t or nay]
        else:
            q[s] = [g, round(pct if pct is not None else (g / truoc - 1) * 100, 3), round(g - truoc, 5), t or nay]
        X[s] = ["C", y[0] if y else None, None if lech is None else round(lech, 3)]
    # chứng khoán Việt Nam: VNDirect phân phối lại số của HOSE, HNX
    try:
        tu = (dt.date.today() - dt.timedelta(days=12)).isoformat()
        r = json.loads(get(f"https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date&size=40&q=code:VNINDEX,VN30,HNX,UPCOM~date:gte:{tu}"))["data"]
        for c, s in (("VNINDEX", "^VNINDEX.VN"), ("VN30", "VN30"), ("HNX", "HNX"), ("UPCOM", "UPCOM")):
            x = max((a for a in r if a["code"] == c and a.get("close")), key=lambda a: a["date"])
            t = int(dt.datetime.strptime(f"{x['date']} {x.get('time') or '15:00:00'} +0700", "%Y-%m-%d %H:%M:%S %z").timestamp())
            y = q.get(s)
            X[s] = ["V", y[0] if y else None, round((y[0] / x["close"] - 1) * 100, 3) if y else None]
            q[s] = [round(x["close"], 2), round(x["pctChange"], 3), round(x["change"], 2), t]
    except Exception as e:
        loi.append(f"VNDirect: {str(e)[:100]}")
    # USD ở Vietcombank: so với ngày niêm yết trước
    try:
        x = get("https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx")
        a = re.search(r'CurrencyCode="USD"[^>]*Buy="([\d.,]+)"[^>]*Transfer="([\d.,]+)"[^>]*Sell="([\d.,]+)"', x)
        mua, ban = so(a[2]), so(a[3])
        vn = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%Y-%m-%d")
        h = m.setdefault("vcb", {})
        h[vn] = [mua, ban]
        for k in sorted(h)[:-12]:
            del h[k]
        khac = [h[k][1] for k in sorted(h) if k < vn and h[k][1] != ban]
        tr = khac[-1] if khac else None
        q["VCB"] = [ban, round((ban / tr - 1) * 100, 3) if tr else None, ban - tr if tr else None, nay]
        X["VCB"] = ["B", mua, None]
    except Exception as e:
        loi.append(f"Vietcombank: {str(e)[:100]}")
    for s, k in (("BTC-USD", "BTC-USD"), ("ETH-USD", "ETH-USD")):
        try:
            x = json.loads(get(f"https://api.exchange.coinbase.com/products/{k}/stats"))
            g, o = float(x["last"]), float(x["open"])
            y = q.get(s)
            X[s] = ["S", y[0] if y else None, round((y[0] / g - 1) * 100, 3) if y else None]
            q[s] = [round(g, 2), round((g / o - 1) * 100, 3), round(g - o, 2), nay]
        except Exception as e:
            loi.append(f"Coinbase {k}: {str(e)[:80]}")
    try:
        x = next(a for a in json.loads(get("https://edge-api.pnj.io/ecom-frontend/v1/get-gold-price?zone=00"))["data"] if a["masp"] == "SJC")
        ban, mua = x["giaban"] / 100, x["giamua"] / 100        # nghìn đồng một chỉ -> triệu đồng một lượng
        tr = m.get("sjc", [None, None, ban])
        vn = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).strftime("%Y-%m-%d")
        if tr[0] != vn:
            tr = [vn, None, tr[1] or tr[2]]
        tr[1] = ban
        m["sjc"] = tr
        q["SJC"] = [ban, round((ban / tr[2] - 1) * 100, 3) if tr[2] != ban else None, round(ban - tr[2], 2) if tr[2] != ban else None, nay]
        X["SJC"] = ["P", mua, None]
    except Exception as e:
        loi.append(f"PNJ: {str(e)[:100]}")
    # cuối tuần không có phiên: giờ ghi rơi vào thứ Bảy, Chủ nhật thì đưa về giờ chốt thứ Sáu
    for s in q:
        d = dt.datetime.fromtimestamp(q[s][3], dt.timezone.utc)
        if X.get(s, ["Y"])[0] == "C" and d.weekday() >= 5:
            q[s][3] = int((d - dt.timedelta(days=d.weekday() - 4)).replace(hour=16, minute=0).timestamp())
    m["x"], m["err2"] = X, loi
    save(p, m)
    d = {}
    for v in X.values():
        d[v[0]] = d.get(v[0], 0) + 1
    print("kiểm giá:", d, "lệch phải sửa:", {s: (v[1], q[s][0]) for s, v in X.items() if v[0] == "C" and v[1]}, "thiếu ở CNBC:", [s for s, k in CN.items() if k not in C], loi)


if __name__ == "__main__":
    main()
