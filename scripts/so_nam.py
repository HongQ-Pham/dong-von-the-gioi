#!/usr/bin/env python3
"""Dựng data/nam.json: số từng năm 1880 đến nay của mọi nước, cùng sự kiện. Chạy nửa tháng một lần.

Cần: pip install pandas openpyxl. Chạy: python3 scripts/so_nam.py <tệp ra> [tệp khoản vay IMF]
Nguồn: Global Macro Database (số năm, khủng hoảng), BIS (lãi suất chính sách), IMF (xuất nhập khẩu, tỷ giá, ngày gia nhập, khoản vay), Ngân hàng Thế giới (giá hàng hóa), Yahoo (chỉ số chứng khoán).
"""
import collections, csv, datetime as dt, gzip, html, io, json, os, re, sys, time, urllib.parse
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from imf import get, imf
from thegioi import ISO
D = os.path.dirname(os.path.abspath(__file__))
Y0, NAY = 1880, dt.date.today().year
CS = {"USA": "^GSPC", "JPN": "^N225", "HKG": "^HSI", "GBR": "^FTSE", "DEU": "^GDAXI", "FRA": "^FCHI", "KOR": "^KS11", "CHN": "000001.SS", "IND": "^BSESN", "TWN": "^TWII", "SGP": "^STI", "IDN": "^JKSE", "MYS": "^KLSE", "THA": "^SET.BK", "PHL": "PSEI.PS", "BRA": "^BVSP", "MEX": "^MXX", "AUS": "^AXJO", "CAN": "^GSPTSE", "CHE": "^SSMI", "TUR": "XU100.IS", "ARG": "^MERV", "ESP": "^IBEX", "NLD": "^AEX", "ISR": "^TA125.TA", "NZL": "^NZ50"}


def gon(v):
    return None if v is None or pd.isna(v) else float(f"{v:.4g}")


def gmd():
    ph = [x["versions"] for x in csv.DictReader(io.StringIO(get("https://raw.githubusercontent.com/KMueller-Lab/Global-Macro-Database/refs/heads/main/data/helpers/versions.csv").decode()))]
    for v in sorted(ph, reverse=True)[:3]:
        try:
            return v, pd.read_csv(io.BytesIO(get(f"https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/GMD_{v}.csv")), low_memory=False)
        except Exception as e:
            print("GMD", v, e)
    raise RuntimeError("không tải được GMD")


def main():
    phien, g = gmd()
    g = g[(g.year >= Y0 - 1) & (g.year <= NAY)].rename(columns={"ISO3": "a"})
    C = collections.defaultdict(lambda: collections.defaultdict(dict))
    for a, x in g.groupby("a"):
        x = x.set_index("year").sort_index()
        gr = (x.rGDP / x.rGDP.shift(1) - 1) * 100
        gr[x.index.to_series().diff() != 1] = None
        cot = {"gdp": x.nGDP_USD / 1e3, "g": gr, "inf": x.infl, "un": x.unemp, "cb": x.cbrate, "lt": x.ltrate, "debt": x.govdebt_GDP, "def": x.govdef_GDP, "ca": x.CA_GDP, "xk": x.exports_USD / 1e3, "nk": x.imports_USD / 1e3, "fx": x.USDfx, "inv": x.inv_GDP}
        for k, s in cot.items():
            for y, v in s.items():
                v = gon(v)
                if v is None or y < Y0 or k == "g" and abs(v) > 60 or k in ("gdp", "pc", "fx") and v <= 0:
                    continue
                C[a][k][int(y)] = v
    # số của cơ quan quốc tế đứng trước số của nhà nghiên cứu: Ngân hàng Thế giới (từ 1960), rồi IMF (từ 1980), còn lại là GMD
    NG = collections.defaultdict(lambda: collections.defaultdict(dict))
    LECH = collections.defaultdict(lambda: collections.defaultdict(set))
    for a in C:
        for k in C[a]:
            NG[a][k] = {y: "G" for y in C[a][k]}

    def de(k, so, ma, nguong, tuong):
        n = 0
        for a, x in so.items():
            if a not in C:
                continue
            for y, v in x.items():
                v = gon(v)
                if v is None or not Y0 <= y <= NAY or k == "g" and abs(v) > 150:
                    continue
                cu = C[a][k].get(y)
                if cu is not None and v and (abs(cu / v - 1) if tuong else abs(cu - v)) > nguong:
                    LECH[a][k].add(y)
                C[a][k][y] = v
                NG[a][k][y] = ma
                n += 1
        print("  ", ma, k, n)

    def wb(k):
        o = {}
        for pg in range(1, 12):
            r = json.loads(get(f"https://api.worldbank.org/v2/country/all/indicator/{k}?format=json&per_page=20000&page={pg}&date=1960:{NAY}"))
            for x in r[1] or []:
                if x["value"] is not None:
                    o.setdefault(x["countryiso3code"], {})[int(x["date"])] = x["value"]
            if pg >= r[0]["pages"]:
                return o

    def weo(k):
        return {a: {int(y): v for y, v in x.items()} for a, x in json.loads(get(f"https://www.imf.org/external/datamapper/api/v1/{k}"))["values"][k].items()}
    nhan = lambda d, c: {a: {y: v * c for y, v in x.items()} for a, x in d.items()}
    C2 = wb("NY.GDP.PCAP.CD")
    for a in C:
        C[a]["pc"], NG[a]["pc"] = {}, {}
    for k, w, ng, tu in (("gdp", "NGDPD", .1, 1), ("pc", "NGDPDPC", .1, 1), ("g", "NGDP_RPCH", 1, 0), ("inf", "PCPIPCH", 1.5, 0), ("un", "LUR", 2, 0), ("debt", "GGXWDG_NGDP", 5, 0), ("ca", "BCA_NGDPD", 2, 0)):
        de(k, weo(w), "I", ng, tu)
    for k, w, c, ng, tu in (("gdp", "NY.GDP.MKTP.CD", 1e-9, .1, 1), ("g", "NY.GDP.MKTP.KD.ZG", 1, 1, 0), ("inf", "FP.CPI.TOTL.ZG", 1, 1.5, 0), ("ca", "BN.CAB.XOKA.GD.ZS", 1, 2, 0), ("xk", "NE.EXP.GNFS.CD", 1e-9, .12, 1), ("nk", "NE.IMP.GNFS.CD", 1e-9, .12, 1), ("fx", "PA.NUS.FCRF", 1, .1, 1)):
        de(k, nhan(wb(w), c), "W", ng, tu)
    de("pc", C2, "W", .1, 1)
    for a in "AUT BEL HRV CYP EST FIN FRA DEU GRC IRL ITA LVA LTU LUX MLT NLD PRT SVK SVN ESP".split():
        for y in [y for y in C[a]["fx"] if y < 1999]:
            del C[a]["fx"][y]
    # lãi suất chính sách cuối năm: BIS thay GMD khi có
    cb = collections.defaultdict(dict)
    for x in csv.DictReader(io.StringIO(get("https://stats.bis.org/api/v1/data/WS_CBPOL/M.?startPeriod=1880&format=csv").decode("utf-8-sig"))):
        a = ISO.get(x["REF_AREA"])
        if a and x["OBS_VALUE"] not in ("", "NaN"):
            if x["OBS_VALUE"] not in (None, "", "NaN"):
                cb[a][x["TIME_PERIOD"]] = float(x["OBS_VALUE"])
    for a, s in cb.items():
        n = {}
        for t in sorted(s):
            n[int(t[:4])] = s[t]
        for y, v in n.items():
            C[a]["cb"][y] = gon(v)
            NG[a]["cb"][y] = "B"
    C["VNM"]["cb"].update({2022: 6.0, 2023: 4.5, 2024: 4.5, 2025: 4.5, 2026: 4.5})      # tái cấp vốn, Ngân hàng Nhà nước
    for y in range(2022, 2027):
        NG["VNM"]["cb"][y] = "N"
    # tỷ giá bình quân năm đang chạy và năm trước: IMF
    try:
        for q, o in imf("ER", ".XDC_USD.PA_RT.M", f"startPeriod={NAY}-01"):
            o = [v for t, v in o if t[:4] == str(NAY) and t <= dt.date.today().strftime("%Y-M%m")]
            if o:
                C[q["COUNTRY"]]["fx"][NAY] = gon(sum(o) / len(o))
                NG[q["COUNTRY"]]["fx"][NAY] = "I"
    except Exception as e:
        print("LỖI tỷ giá", e)
    # chứng khoán: thay đổi từ cuối năm trước đến cuối năm (năm nay: đến nay)
    for a, m in CS.items():
        try:
            r = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(m)}?period1=-1600000000&period2={int(time.time())}&interval=1mo", 60))["chart"]["result"][0]
            n = {}
            for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
                if c:
                    n[(dt.datetime(1970, 1, 1) + dt.timedelta(seconds=t + 43200)).year] = c
            for y in n:
                if y - 1 in n:
                    C[a]["ck"][y] = gon((n[y] / n[y - 1] - 1) * 100)
        except Exception as e:
            print("LỖI", m, str(e)[:80])
        time.sleep(.3)
    try:
        n = {}
        for y in range(2000, NAY + 1):          # phiên cuối của từng năm
            tu, den = (f"{y}-01-01", f"{y}-12-31") if y == NAY else (f"{y}-12-10", f"{y}-12-31")
            r = json.loads(get(f"https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date:desc&size=1&q=code:VNINDEX~date:gte:{tu}~date:lte:{den}"))["data"]
            if r and r[0].get("close"):
                n[y] = (r[0]["date"], r[0]["close"])
            time.sleep(.4)
        print("VN-Index cuối năm", {y: v[1] for y, v in n.items()})
        for y in n:
            if y - 1 in n and n[y - 1][0][5:] > "12-20":
                C["VNM"]["ck"][y] = gon((n[y][1] / n[y - 1][1] - 1) * 100)
    except Exception as e:
        print("LỖI VN-Index", e)
    # giá hàng hóa thế giới
    H = {}
    try:
        L = re.findall(r'href="([^"]+Historical-Data-(Annual|Monthly)\.xlsx)"', get("https://www.worldbank.org/en/research/commodity-markets").decode("utf8", "replace"))
        L = {b: a for a, b in L}
        TEN = {"dau": "Crude oil, average", "vang": "Gold", "gao": "Rice, Thai 5%", "ca_phe": "Coffee, Robusta", "dong": "Copper", "lua_mi": "Wheat, US HRW"}
        for lo in ("Annual", "Monthly"):
            x = pd.read_excel(io.BytesIO(get(L[lo])), sheet_name=None, header=None)
            x = x[next(n for n in x if "Prices" in n and ("Nominal" in n or lo == "Monthly"))]
            i = next(i for i in range(12) if any("Crude oil, average" in str(v) for v in x.iloc[i]))
            for k, t in TEN.items():
                j = next(j for j, v in enumerate(x.iloc[i]) if str(v).strip().startswith(t))
                th = []
                for _, r in x.iloc[i + 1:].iterrows():
                    try:
                        v = float(r[j])
                    except (TypeError, ValueError):
                        continue
                    if lo == "Annual" and re.fullmatch(r"\d{4}(\.0)?", str(r[0])):
                        H.setdefault(k, {})[int(float(r[0]))] = gon(v)
                    elif lo == "Monthly" and str(r[0]).startswith(str(NAY)):
                        th.append(v)
                if th:
                    H[k][NAY] = gon(sum(th) / len(th))
                    H.setdefault("thang", len(th))
    except Exception as e:
        print("LỖI hàng hóa", repr(e)[:200])

    # sự kiện: [năm, loại, chữ, nguồn]; loại K khủng hoảng, I khoản vay IMF, G gia nhập, S mốc lịch sử
    E = collections.defaultdict(list)
    for cot, ten in (("BankingCrisis", "nh"), ("CurrencyCrisis", "tt"), ("SovDebtCrisis", "no")):
        for a, y in g[g[cot] == 1][["a", "year"]].values:
            if y >= Y0:
                E[a].append([int(y), "K", ten])
    m = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "|", re.sub(r"<script.*?</script>", "", get("https://www.imf.org/external/np/sec/memdir/memdate.htm").decode("utf8", "replace"), flags=re.S)))
    TEN3 = json.load(open(D + "/ten_imf.json"))
    thieu = []
    tok = [t.strip().strip("()").strip() for t in m.split("|")]
    tok = [t for t in tok if t and not re.fullmatch(r"[\d\s/*]{1,4}", t)]
    for truoc, ng in zip(tok, tok[1:]):
        if not re.fullmatch(r"(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}", ng):
            continue
        ten = truoc
        a = TEN3.get(re.sub(r"\s*\(.*", "", html.unescape(ten)).strip().lower())
        if a:
            E[a].append([int(ng[-4:]), "G", dt.datetime.strptime(ng, "%B %d, %Y").strftime("%d/%m")])
        else:
            thieu.append(ten)
    print("IMF chưa khớp tên:", thieu)
    if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
        for a, L in json.load(open(sys.argv[2])).items():
            for y, loai, sdr in L:
                E[a].append([y, "I", loai, sdr])
    for r in open(D + "/sukien.txt", encoding="utf-8"):
        y, ns, chu, u, _ = r.rstrip("\n").split("|")
        for a in ns.split(","):
            E[a].append([int(y), "S", chu, u])
    # dự báo của GMD cho năm đang chạy không dùng: dễ lệch xa số đã công bố
    for a in C:
        for k in C[a]:
            for y in [y for y in C[a][k] if y >= NAY and NG[a][k].get(y) == "G"]:
                del C[a][k][y]
    out = {"y0": Y0, "nay": NAY, "gmd": phien, "ngay": dt.date.today().isoformat(), "c": {}, "h": {k: v for k, v in H.items()}, "s": {}, "l": {}, "e": {a: sorted(v, key=lambda x: (x[0], "SKIG".index(x[1]))) for a, v in E.items()}}
    for a, x in C.items():
        o = {}
        for k, s in x.items():
            if s:
                b, e = min(s), max(s)
                o[k] = [b] + [s.get(y) for y in range(b, e + 1)]
                out["s"].setdefault(a, {})[k] = "".join((NG[a][k].get(y) or "Y") if s.get(y) is not None else "-" for y in range(b, e + 1))
                if LECH[a][k]:
                    out["l"].setdefault(a, {})[k] = sorted(LECH[a][k])
        out["c"][a] = o
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print("số năm:", len(out["c"]), "nước", os.path.getsize(sys.argv[1]) // 1024, "KB; sự kiện", sum(map(len, out["e"].values())), {k: (min(v), max(v)) for k, v in H.items() if isinstance(v, dict)}, "VNM", {k: (v[0], v[0] + len(v) - 2) for k, v in out["c"]["VNM"].items()})


if __name__ == "__main__":
    main()
