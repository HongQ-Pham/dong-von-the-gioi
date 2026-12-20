#!/usr/bin/env python3
"""Kinh tế thế giới từ nguồn chính thức: <live>/thegioi.json.

Chạy: python3 scripts/thegioi.py <thư mục live>
Mỗi lượt: lãi suất Fed New York, tỷ giá tham chiếu ECB và Vietcombank, tin của các ngân hàng trung ương và cơ quan thống kê.
Mỗi giờ một lần: lạm phát (BIS), thất nghiệp, lợi suất 10 năm, GDP quý, chỉ báo sớm (OECD).
Nguồn lỗi thì giữ số cũ kèm kỳ cũ. Không có số nào được đoán.
"""
import csv, datetime as dt, email.utils, html, io, json, os, re, sys, time, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import UA, load, save

ISO = dict(x.split(":") for x in ("US:USA XM:EUR EA20:EUR EA21:EUR EA:EUR JP:JPN CN:CHN GB:GBR DE:DEU FR:FRA IT:ITA ES:ESP NL:NLD CA:CAN KR:KOR AU:AUS NZ:NZL IN:IND ID:IDN BR:BRA MX:MEX ZA:ZAF TR:TUR "
      "SA:SAU RU:RUS AR:ARG CH:CHE SE:SWE NO:NOR DK:DNK PL:POL CZ:CZE HU:HUN RO:ROU BG:BGR HR:HRV TH:THA MY:MYS PH:PHL SG:SGP HK:HKG TW:TWN VN:VNM IL:ISR CL:CHL CO:COL PE:PER AT:AUT BE:BEL FI:FIN IE:IRL PT:PRT GR:GRC "
      "IS:ISL LU:LUX SK:SVK SI:SVN LT:LTU LV:LVA EE:EST CR:CRI RS:SRB MK:MKD DZ:DZA MA:MAR AE:ARE KW:KWT EG:EGY NG:NGA PK:PAK BD:BGD").split())
OE = "https://sdmx.oecd.org/public/rest/data/"
CO = [  # khóa, đường dẫn, tên nguồn
    ("cpi", "https://stats.bis.org/api/v1/data/WS_LONG_CPI/M..771?startPeriod={m14}&format=csv", "BIS, từ cơ quan thống kê từng nước"),
    ("cpi", OE + "OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/.M.N.CPI.PA._T.N.GY?startPeriod={m14}&format=csvfile", "OECD"),
    ("une", OE + "OECD.SDD.TPS,DSD_LFS@DF_IALFS_UNE_M,1.0/..._Z.Y._T.Y_GE15..M?startPeriod={m14}&format=csvfile", "OECD"),
    ("y10", OE + "OECD.SDD.STES,DSD_STES@DF_FINMARK,4.0/.M.IRLT.PA.....?startPeriod={m14}&format=csvfile", "OECD"),
    ("cli", OE + "OECD.SDD.STES,DSD_STES@DF_CLI,4.1/.M.LI...AA...H?startPeriod={m14}&format=csvfile", "OECD"),
    ("gdp", OE + "OECD.SDD.NAD,DSD_NAMAIN1@DF_QNA,1.1/Q.Y..S1..B1GQ......GY.?startPeriod={q8}&format=csvfile", "OECD"),
]
TIN = [  # mã, tên, quốc gia, đường dẫn
    ("FED", "Cục Dự trữ Liên bang Mỹ", "USA", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("ECB", "Ngân hàng Trung ương châu Âu", "EUR", "https://www.ecb.europa.eu/rss/press.html"),
    ("BOE", "Ngân hàng Anh", "GBR", "https://www.bankofengland.co.uk/rss/news"),
    ("BOJ", "Ngân hàng Nhật Bản", "JPN", "https://www.boj.or.jp/en/rss/whatsnew.xml"),
    ("BOK", "Ngân hàng Hàn Quốc", "KOR", "https://www.bok.or.kr/eng/bbs/E0000634/news.rss?menuNo=400069"),
    ("BOC", "Ngân hàng Canada", "CAN", "https://www.bankofcanada.ca/content_type/press-releases/feed/"),
    ("RBA", "Ngân hàng Dự trữ Úc", "AUS", "https://www.rba.gov.au/rss/rss-cb-media-releases.xml"),
    ("BIS", "Ngân hàng Thanh toán Quốc tế", "", "https://www.bis.org/doclist/all_pressrels.rss"),
    ("BEA", "Cục Phân tích Kinh tế Mỹ", "USA", "https://apps.bea.gov/rss/rss.xml"),
    ("NBS", "Cục Thống kê Trung Quốc", "CHN", "https://www.stats.gov.cn/english/PressRelease/rss.xml"),
    ("EST", "Eurostat", "EUR", "https://ec.europa.eu/eurostat/en/search?p_p_id=estatsearchportlet_WAR_estatsearchportlet&p_p_lifecycle=2&p_p_resource_id=atom&_estatsearchportlet_WAR_estatsearchportlet_collection=CAT_EURNEW"),
    ("WTO", "Tổ chức Thương mại Thế giới", "", "https://www.wto.org/library/rss/latest_news_e.xml"),
    ("EIA", "Cơ quan Thông tin Năng lượng Mỹ", "USA", "https://www.eia.gov/rss/press_rss.xml"),
    ("NSO", "Cục Thống kê Việt Nam", "VNM", "https://www.nso.gov.vn/feed/"),
]
NHOM = [  # nhóm đầu tiên khớp thắng
    ("ls", r"policy rate|bank rate|interest rate|fomc|monetary policy|money market operations|official cash|cash rate|key ecb|basic loan rate|base rate|lãi suất|chính sách tiền tệ"),
    ("gia", r"inflation|consumer price|producer price|\bcpi\b|\bppi\b|\bpce\b|price index|import price|sale prices|lạm phát|giá tiêu dùng|chỉ số giá"),
    ("vl", r"employment|unemployment|labou?r market|\bwages?\b|payroll|\bjobs?\b|việc làm|thất nghiệp|lao động"),
    ("tt", r"\bgdp\b|gross domestic|economic growth|industrial production|retail sales|personal income|purchasing managers|national economy|business survey|economic projections|economic outlook|value-added of industrial|tình hình kinh tế|tăng trưởng|sản xuất công nghiệp"),
    ("tm", r"\btrade\b|exports?|imports?|tariff|dut(y|ies)|balance of payments|current account|international transactions|international investment|foreign direct|xuất khẩu|nhập khẩu|đầu tư nước ngoài"),
    ("nl", r"crude oil|petroleum|natural gas|energy outlook|electricity"),
    ("ts", r"financial stability|capital requirement|stress test|basel|liquidity|bank lending|credit|loans?|monetary aggregates|monetary and liquidity|stablecoin|swap line|foreign exchange|financial accounts|tín dụng|ngoại hối"),
]
BO = re.compile(r"research paper|\(reference\)|dates for|trade policy review|commits |imes dps|giai đoạn|means of production|industrial loans|compliant with|cryptoasset|in addition to decisions|exchange of letters|current account balances|enforcement|appoint|auction|former employee|termination of|finalists|governor.s challenge|banknote|exhibition|museum|vacanc|recruit|meeting calendar|schedule of|ký kết|đảng ủy|đảng bộ|hội nghị|hội thảo|chào mừng|thi đua|by state|by county|application by|approval of|tham dự|đồng chí|đoàn công tác|công đoàn", re.I)


def get(u, gioi=None, cho=40):
    for i in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={**UA, "Accept": "*/*"}), timeout=cho) as r:
                return r.read(gioi) if gioi else r.read()
        except Exception as e:
            loi = e
            time.sleep(4)
    raise RuntimeError(str(loi)[:120])


def chi_so(u):
    nay = dt.date.today()
    m = nay.replace(day=1) - dt.timedelta(days=430)
    r = csv.DictReader(io.StringIO(get(u.format(m14=m.strftime("%Y-%m"), q8=f"{nay.year - 2}-Q1")).decode("utf-8-sig")))
    d = {}
    for x in r:
        a = x["REF_AREA"]
        a = ISO.get(a, a if len(a) == 3 else None)
        if not a or a.startswith("G") and a in ("G20", "G7M") or x.get("OBS_VALUE") in ("", "NaN", None):
            continue
        d.setdefault(a, {})[x["TIME_PERIOD"]] = round(float(x["OBS_VALUE"]), 2)
    if len(d) < 5:
        raise RuntimeError(f"chỉ {len(d)} nước")
    return d


def ngay(s):
    s = (s or "").strip()
    try:
        return email.utils.parsedate_to_datetime(s).astimezone(dt.timezone.utc)
    except Exception:
        pass
    for k in (s.replace("Z", "+00:00"), s[:19], s[:10]):
        try:
            t = dt.datetime.fromisoformat(k)
            return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
        except ValueError:
            continue
    return None


def tin(ma, ten, nuoc, u):
    raw = get(u, 400000, 30).decode("utf-8", "replace")
    sach = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", s or "", flags=re.S)))).strip()
    nay = dt.datetime.now(dt.timezone.utc)
    out = []
    for it in re.findall(r"<(?:item|entry)[\s>].*?</(?:item|entry)>", raw, re.S):
        g = lambda *t: next((m.group(1) for k in t if (m := re.search(rf"<{k}(?:\s[^>]*)?>(.*?)</{k}>", it, re.S))), "")
        td = sach(sach(g("title")))
        lk = sach(g("link")) or (re.search(r'<link[^>]*href="([^"]+)"', it) or [0, ""])[1] or sach(g("guid", "id"))
        d = ngay(sach(g("pubDate", "dc:date", "published", "updated")))
        if not td or not lk.startswith("http") or not d or BO.search(td) or not dt.timedelta(days=-1) < nay - d < dt.timedelta(days=21):
            continue
        nh = next((k for k, r in NHOM if re.search(r, td, re.I)), None)
        if nh:
            out.append([int(min(d, nay).timestamp()), ma, nh, td[:220], html.unescape(lk)])
    return out


def main():
    p = f"{sys.argv[1]}/thegioi.json"
    d = load(p)
    nay = int(time.time())
    loi = []
    c, src = d.setdefault("c", {}), d.setdefault("src", {})
    with ThreadPoolExecutor(6) as pool:
        viec = {}
        if nay - d.get("tm", 0) > 3300 or "--ep" in sys.argv:
            viec = {i: pool.submit(chi_so, x[1]) for i, x in enumerate(CO)}
        tins = {x[0]: pool.submit(tin, *x) for x in TIN}
        ny, ecb, vcb = (pool.submit(get, u) for u in ("https://markets.newyorkfed.org/api/rates/all/latest.json", "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml",
                                                   "https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx"))
        for i, f in viec.items():
            k, _, ng = CO[i]
            try:
                n = 0
                for a, s in f.result().items():
                    v = sorted(s.items())[-13 if k != "gdp" else -6:]
                    cu = c.setdefault(a, {}).get(k)
                    if not cu or v[-1][0] >= cu["s"][-1][0] and (k != "cpi" or ng != "OECD" or v[-1][0] > cu["s"][-1][0]):
                        c[a][k] = {"s": [list(x) for x in v], "ng": ng}
                        n += 1
                src[f"{k}:{ng[:4]}"] = nay
                print("số:", k, ng[:4], n, "nước")
            except Exception as e:
                loi.append(f"{k} {ng[:4]}: {str(e)[:120]}")
        if viec:
            d["tm"] = nay
        T = {x[4]: x for x in d.get("tin", []) if nay - x[0] < 21 * 86400}
        ok = []
        for ma, f in tins.items():
            try:
                r = f.result()
                ok.append(ma)
                for x in r:
                    T[x[4]] = x
                print("tin:", ma, len(r))
            except Exception as e:
                loi.append(f"tin {ma}: {str(e)[:120]}")
        dem, L = {}, []
        for x in sorted(T.values(), reverse=True):       # mỗi cơ quan tối đa 8 tin để không ai lấn át
            dem[x[1]] = dem.get(x[1], 0) + 1
            if dem[x[1]] <= 8:
                L.append(x)
        d["tin"], d["cq"], d["tin_ok"] = L[:70], {x[0]: [x[1], x[2]] for x in TIN}, ok
        try:
            for x in json.loads(ny.result())["refRates"]:
                if x["type"] in ("EFFR", "SOFR"):
                    d.setdefault("ny", {})[x["type"]] = [x["effectiveDate"], x["percentRate"], x.get("targetRateFrom"), x.get("targetRateTo")]
        except Exception as e:
            loi.append(f"Fed New York: {str(e)[:100]}")
        try:
            x = ecb.result().decode()
            d["ecb"] = {"n": re.search(r"time='([\d-]+)'", x)[1], "r": {a: float(b) for a, b in re.findall(r"currency='(\w+)' rate='([\d.]+)'", x)}}
        except Exception as e:
            loi.append(f"ECB: {str(e)[:100]}")
        try:
            x = vcb.result().decode("utf-8", "replace")
            m = re.search(r'CurrencyCode="USD"[^>]*Buy="([\d.,]+)"[^>]*Transfer="([\d.,]+)"[^>]*Sell="([\d.,]+)"', x)
            d["vcb"] = [re.search(r"<DateTime>(.*?)</DateTime>", x)[1], *(float(v.replace(",", "")) for v in m.groups())]
        except Exception as e:
            loi.append(f"Vietcombank: {str(e)[:100]}")

    # đối chiếu giá Yahoo (không chính thức) với số chính thức
    q = load(f"{sys.argv[1]}/market.json").get("q", {})
    vm = load(f"{sys.argv[1]}/vimo.json").get("k", {}).get("DN", [])
    dc = {}

    def so(ma, chinh, ng, n, nguong, hieu=False):
        if ma in q and chinh:
            l = q[ma][0] - chinh if hieu else (q[ma][0] / chinh - 1) * 100
            dc[ma] = [round(chinh, 4), ng, n, round(l, 3), int(abs(l) <= nguong)]
    if d.get("ecb"):
        r, n = d["ecb"]["r"], d["ecb"]["n"]
        so("EURUSD=X", r.get("USD"), "ECB", n, 1.5)
        so("GBPUSD=X", r["USD"] / r["GBP"], "ECB", n, 1.5)
        for a in ("JPY", "CNY", "KRW", "INR", "THB", "IDR", "MYR", "SGD", "HKD"):
            if a in r:
                so(a + "=X", r[a] / r["USD"], "ECB", n, 1.5)
    if d.get("vcb"):
        so("VND=X", (d["vcb"][2] + d["vcb"][3]) / 2, "Vietcombank", d["vcb"][0], 1.5)
    if vm:
        so("^TNX", vm[-1][3], "Bộ Tài chính Mỹ", vm[-1][0], .12, True)
        so("^FVX", vm[-1][2], "Bộ Tài chính Mỹ", vm[-1][0], .12, True)
    d["dc"], d["t"], d["err"] = dc, nay, loi
    save(p, d)
    print("thế giới:", len(c), "nước;", len(d["tin"]), "tin; đối chiếu", sum(x[4] for x in dc.values()), "/", len(dc), dc)
    for e in loi:
        print("LỖI", e)


if __name__ == "__main__":
    main()
