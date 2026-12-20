#!/usr/bin/env python3
"""Lấy giá thị trường và dòng vốn công bố hằng ngày, ghi market.json và flows.json.

Chạy:  python3 scripts/update.py <thư mục live> [thư mục lịch sử]
Thư mục lịch sử giữ mọi kỳ từng lấy được (dong-von.csv) và mọi lần giá đổi (gia/<ngày>.csv).
Chỉ dùng thư viện chuẩn. Nguồn nào lỗi thì giữ số cũ của nguồn đó, không bao giờ điền số đoán.
"""
import csv, datetime as dt, io, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; dia-cau-dong-von/1.0)"}
SYMS = ("^GSPC ^IXIC ^GSPTSE ^BVSP ^MXX ^MERV ^FTSE ^GDAXI ^FCHI FTSEMIB.MI ^IBEX ^SSMI ^AEX ^OMX WIG20.WA XU100.IS "
        "^TA125.TA ^TASI.SR ^CASE30 ^J203.JO ^BSESN ^VNINDEX.VN ^SET.BK ^KLSE ^STI ^JKSE PSEI.PS 000001.SS ^HSI ^TWII ^KS11 ^N225 ^AXJO ^NZ50 "
        "DX-Y.NYB VND=X EURUSD=X GBPUSD=X JPY=X CNY=X KRW=X TWD=X INR=X THB=X IDR=X MYR=X SGD=X HKD=X "
        "^IRX ^FVX ^TNX ^TYX ^VIX GC=F SI=F HG=F BZ=F CL=F NG=F KC=F ZR=F BTC-USD ETH-USD").split()
KEEP = 96      # số điểm lịch sử mỗi mã (96 lần x 30 phút = 2 ngày)
DAYS = 260     # số phiên gửi cho trang; lịch sử đầy đủ nằm ở nhánh lich-su
LUI = 12       # mỗi lượt lấp thêm chừng này ngày cũ
TU = "2025-01-01"


T0 = time.time()


def get(url, tries=2):
    if time.time() - T0 > 360:       # quá 6 phút: dừng hỏi, ghi lại những gì đã có
        raise RuntimeError("hết giờ của lượt này")
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                return r.read()
        except Exception as e:
            err = e
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"{url[:90]}: {err}")


def load(p):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save(p, d):
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, p)


def num(x):
    return float(str(x).replace(",", ""))


# ---------- giá ----------
def parse_spark(raw):
    """mã -> [giá, thay đổi %, thay đổi tuyệt đối, giờ của giá]"""
    out = {}
    for s, q in json.loads(raw).items():
        p, ts = q.get("fulldayPrice"), q.get("timestamp") or []
        if not p or p <= 0 or not ts:
            continue
        pct = q.get("fulldayChangePercent")
        if pct is None or abs(pct) > 60:
            continue
        out[s] = [p, pct, q.get("fulldayChange") or 0, ts[-1]]
    return out


def market(old):
    q, err = dict(old.get("q", {})), []
    ok = 0
    for i in range(0, len(SYMS), 15):
        part = SYMS[i:i + 15]
        u = "https://query1.finance.yahoo.com/v8/finance/spark?range=1d&interval=1d&symbols=" + urllib.parse.quote(",".join(part), safe=",")
        try:
            new = parse_spark(get(u))
        except Exception as e:
            err.append(str(e)[:160])
            continue
        ok += len(new)
        q.update(new)
        time.sleep(1)
    h = old.get("h", {})
    if ok:
        for s, v in q.items():
            a = h.get(s, [])
            if not a or a[-1][0] != v[3] or a[-1][1] != v[0]:
                a = a + [[v[3], v[0]]]
            h[s] = a[-KEEP:]
    return {"t": int(time.time()) if ok else old.get("t", 0), "try": int(time.time()), "n": ok, "err": err, "q": q, "h": h}


# ---------- dòng vốn ----------
def merge(old, new):
    d = {a: b for a, b in old}
    d.update(dict(new))
    return sorted([k, v] for k, v in d.items())


def parse_vn(raw):
    d = {}
    for r in json.loads(raw)["data"]:
        d.setdefault(r["tradingDate"], {})[r["floor"]] = r["netVal"]
    return [[k, sum(v.values())] for k, v in d.items() if "HOSE" in v]


def parse_tw(raw):
    j = json.loads(raw)
    if j.get("stat") != "OK":
        return []
    for r in j["data"]:
        if r[0].startswith("Foreign Investors"):
            s = j["date"]
            return [[f"{s[:4]}-{s[4:6]}-{s[6:]}", num(r[3])]]
    return []


def parse_hk(raw):
    txt = raw.decode("utf-8", "replace")
    net, day, n = 0.0, None, 0
    for m in json.loads(re.sub(r"^\s*tabData\s*=\s*", "", txt).strip().rstrip(";")):
        if "Southbound" not in m["market"] or not m.get("tradingDay"):
            continue
        t = m["content"][0]["table"]
        v = dict(zip(t["schema"][0], [x["td"][0][0] for x in t["tr"]]))
        net += (num(v["Buy Turnover"]) - num(v["Sell Turnover"])) * 1e6
        day, n = m["date"], n + 1
    return [[day, net]] if n == 2 else []


def parse_jp(raw):
    """Bộ Tài chính Nhật: 22 cột số mỗi tuần, đơn vị 100 triệu yên. Cột 11 = người Nhật mua ròng chứng khoán nước ngoài, cột 22 = người nước ngoài mua ròng chứng khoán Nhật."""
    out, inn = [], []
    for enc in ("cp932", "utf-8-sig"):
        try:
            txt = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    year = None
    for row in csv.reader(io.StringIO(txt)):
        lab = "".join(c for c in row if re.search(r"[年月日]", c)) or (row[0] if row else "")
        nums = []
        for c in row:
            c = c.strip()
            if re.fullmatch(r"-?[\d,]+", c):
                nums.append(num(c))
        if len(nums) != 22:
            continue
        lab = unicodedata.normalize("NFKC", lab).replace(" ", "")      # "2026．12．6～12．12" -> dấu chấm thường
        y = re.findall(r"(\d{4})[年.\/]", lab)
        lab = re.sub(r"\d{4}[年.\/]", "", lab)
        md = re.findall(r"(\d{1,2})[月.\/](\d{1,2})", lab)
        if y:
            year = int(y[-1])
        if not md or not year:
            continue
        mo, da = map(int, md[-1])
        yy = year + (1 if len(y) < 2 and len(md) > 1 and int(md[0][0]) == 12 and mo == 1 else 0)
        # kiểm tra phép cộng: tổng = dài hạn + ngắn hạn, sai là cột đã đổi chỗ
        if abs(nums[2] + nums[5] - nums[6]) > 3 or abs(nums[6] + nums[9] - nums[10]) > 3 or abs(nums[17] + nums[20] - nums[21]) > 3:
            continue
        k = f"{yy}-{mo:02d}-{da:02d}"
        out.append([k, nums[10] * 1e8])
        inn.append([k, nums[21] * 1e8])
    return inn, out


def flows(old, fx):
    f = {k: old.get(k, []) for k in ("VNM", "TWN", "HKG", "JPNin", "JPNout")}
    err, seen, lui = [], old.get("nghi", {}), old.get("lui", {})
    today = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)
    days = [(today - dt.timedelta(days=i)) for i in range(9)]
    days = [d for d in days if d.weekday() < 5]

    def run(name, fn):
        try:
            fn()
        except Exception as e:
            err.append(f"{name}: {str(e)[:140]}")

    def vn():
        a = (today - dt.timedelta(days=60)).strftime("%Y-%m-%d") if len(f["VNM"]) > 200 else "2022-01-01"
        f["VNM"] = merge(f["VNM"], parse_vn(get("https://api-finfo.vndirect.com.vn/v4/foreigns?sort=tradingDate&size=5000&q=code:STOCK_HOSE,STOCK_HNX,STOCK_UPCOM~tradingDate:gte:" + a)))

    def back(key, url, parse):
        """Lấp dần các phiên cũ, mỗi lượt vài ngày, cho tới mốc TU."""
        d = dt.date.fromisoformat(lui.get(key) or (f[key][0][0] if f[key] else today.strftime("%Y-%m-%d")))
        for _ in range(LUI):
            d -= dt.timedelta(days=1)
            while d.weekday() > 4:
                d -= dt.timedelta(days=1)
            if d.isoformat() < TU:
                break
            try:
                f[key] = merge(f[key], parse(get(url.format(d.strftime("%Y%m%d")), 1)))
            except Exception as e:
                if "hết giờ" in str(e):
                    break
            lui[key] = d.isoformat()
            time.sleep(2)

    def perday(key, url, parse, hour):
        have = {d for d, _ in f[key]}
        skip = set(seen.get(key, []))
        for d in days:
            k = d.strftime("%Y-%m-%d")
            if k in have or k in skip or (d.date() == today.date() and today.hour < hour):
                continue
            got = parse(get(url.format(d.strftime("%Y%m%d")), 2))
            if got:
                f[key] = merge(f[key], got)
            elif (today - d).days >= 2:
                skip.add(k)          # ngày nghỉ, không hỏi lại
            time.sleep(3)
        seen[key] = sorted(skip)[-20:]

    def hkday():
        have = {d for d, _ in f["HKG"]}
        skip = set(seen.get("HKG", []))
        for d in days:
            k = d.strftime("%Y-%m-%d")
            if k in have or k in skip or (d.date() == today.date() and today.hour < 17):
                continue
            try:
                got = parse_hk(get(f"https://www.hkex.com.hk/eng/csm/DailyStat/data_tab_daily_{d:%Y%m%d}e.js", 1))
            except Exception as e:
                if "404" not in str(e):      # lỗi mạng: lượt sau hỏi lại, đừng coi là ngày nghỉ
                    err.append(f"HKEX {k}: {str(e)[:100]}")
                    continue
                got = []
            if got:
                f["HKG"] = merge(f["HKG"], got)
            elif (today - d).days >= 3:
                skip.add(k)
            time.sleep(2)
        seen["HKG"] = sorted(skip)[-20:]

    def jp():
        a, b = parse_jp(get("https://www.mof.go.jp/policy/international_policy/reference/itn_transactions_in_securities/week.csv"))
        if not a:
            raise RuntimeError("không đọc được bảng tuần")
        f["JPNin"], f["JPNout"] = merge(f["JPNin"], a), merge(f["JPNout"], b)

    run("VNDirect", vn)
    run("TWSE", lambda: perday("TWN", "https://www.twse.com.tw/rwd/en/fund/BFI82U?response=json&type=day&dayDate={}", parse_tw, 16))
    run("HKEX", hkday)
    run("MOF", jp)
    back("TWN", "https://www.twse.com.tw/rwd/en/fund/BFI82U?response=json&type=day&dayDate={}", parse_tw)
    back("HKG", "https://www.hkex.com.hk/eng/csm/DailyStat/data_tab_daily_{}e.js", parse_hk)
    r = dict(old.get("fx", {}))
    for c, s in (("VNM", "VND=X"), ("TWN", "TWD=X"), ("HKG", "HKD=X"), ("JPN", "JPY=X")):
        if s in fx:
            r[c] = fx[s][0]
    return {"t": int(time.time()), "err": err, "fx": r, "nghi": seen, "lui": lui, **f}


# ---------- lịch sử vĩnh viễn ----------
CHUOI = {"VNM": ("VN_khoi_ngoai_rong", "VND", "VNDirect"), "TWN": ("TW_khoi_ngoai_rong", "TWD", "TWSE"),
         "HKG": ("HK_von_dai_luc_rong", "HKD", "HKEX"), "JPNin": ("JP_nuoc_ngoai_mua_rong_tuan", "JPY", "MOF Nhat Ban"),
         "JPNout": ("JP_mua_rong_nuoc_ngoai_tuan", "JPY", "MOF Nhat Ban")}


def history(h, f, m, old):
    os.makedirs(f"{h}/gia", exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    stamp, p, rows = now.strftime("%Y-%m-%dT%H:%MZ"), f"{h}/dong-von.csv", {}
    if os.path.exists(p):
        with open(p, encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                rows[r["chuoi"], r["ky"]] = r
    n = 0
    for k, (ten, dv, src) in CHUOI.items():
        for ky, v in f[k]:
            v, cu = str(round(v)), rows.get((ten, ky))
            if not cu or cu["gia_tri_rong"] != v:      # số mới, hoặc nguồn đã sửa số cũ
                rows[ten, ky] = {"chuoi": ten, "ky": ky, "gia_tri_rong": v, "don_vi": dv, "nguon": src, "lay_luc": stamp, "da_sua": str(int(cu["da_sua"]) + 1) if cu else "0"}
                n += 1
    with open(p, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, ["chuoi", "ky", "gia_tri_rong", "don_vi", "nguon", "lay_luc", "da_sua"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows[k] for k in sorted(rows))
    q, g = f"{h}/gia/{now:%Y-%m-%d}.csv", []
    for s, v in m["q"].items():
        o = old.get("q", {}).get(s)
        if not o or o[0] != v[0] or o[3] != v[3]:
            g.append([stamp, s, v[0], v[1], dt.datetime.fromtimestamp(v[3], dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")])
    if g:
        moi = not os.path.exists(q)
        with open(q, "a", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            if moi:
                w.writerow(["lay_luc", "ma", "gia", "thay_doi_pct", "gio_cua_gia"])
            w.writerows(g)
    print(f"lịch sử: {len(rows)} dòng dòng vốn (+{n}), {len(g)} giá đổi")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "live"
    os.makedirs(out, exist_ok=True)
    cu = load(f"{out}/market.json")
    cu_q = {"q": dict(cu.get("q", {}))}
    m = market(cu)
    save(f"{out}/market.json", m)
    f = flows(load(f"{out}/flows.json"), m["q"])
    if len(sys.argv) > 2:
        history(sys.argv[2], f, m, cu_q)
    for k in CHUOI:
        f[k] = f[k][-DAYS:]
    save(f"{out}/flows.json", f)
    print(f"giá: {m['n']}/{len(SYMS)} mã;", "; ".join(f"{k} {f[k][-1][0] if f[k] else '-'}" for k in ("VNM", "TWN", "HKG", "JPNin")))
    for e in m["err"] + f["err"]:
        print("LỖI", e)
    if not m["n"] and len(f["err"]) == 4:
        sys.exit(1)      # mọi nguồn đều hỏng: để GitHub báo email


if __name__ == "__main__":
    main()
