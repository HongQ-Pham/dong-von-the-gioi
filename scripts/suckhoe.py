#!/usr/bin/env python3
"""Thử từng nguồn giá mỗi lượt; hỏng 3 lượt liền thì mở một Issue trong kho, sống lại thì đóng.

Chạy: python3 scripts/suckhoe.py <thư mục live>   (cần GH_TOKEN để mở và đóng Issue)
"""
import json, os, subprocess, sys, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36", "Origin": "https://hongq-pham.github.io"}
NG = {
    "VPS": ("cổ phiếu Việt Nam", "https://bgapidatafeed.vps.com.vn/getlistindexdetail/10", lambda j: j[0]["cIndex"] > 0),
    "CafeF": ("dự phòng cổ phiếu Việt Nam", "https://banggia.cafef.vn/stockhandler.ashx?center=1", lambda j: len(j) > 200 and "l" in j[0]),
    "VNDirect": ("biểu đồ Việt Nam", "https://dchart-api.vndirect.com.vn/dchart/history?resolution=D&symbol=VNINDEX&from=%d&to=%d" % (time.time() - 20 * 86400, time.time()), lambda j: len(j["c"]) > 3),
    "CNBC": ("chỉ số, hàng hóa, ngoại tệ", "https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&symbols=.SPX", lambda j: j["FormattedQuoteResult"]["FormattedQuote"][0]["last"]),
    "CNBC biểu đồ": ("biểu đồ thế giới", "https://ts-api.cnbc.com/harmony/app/charts/1M.json?symbol=.SPX", lambda j: len(j["barData"]["priceBars"]) > 10),
    "gold-api.com": ("dự phòng vàng, bạc", "https://api.gold-api.com/price/XAU", lambda j: j["price"] > 0),
    "Binance": ("tiền mã hóa", "https://data-api.binance.vision/api/v3/ticker/24hr?symbol=BTCUSDT", lambda j: float(j["lastPrice"]) > 0),
    "Coinbase": ("dự phòng tiền mã hóa", "https://api.exchange.coinbase.com/products/BTC-USD/stats", lambda j: float(j["last"]) > 0),
}


def thu(u, ok):
    for i in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20) as r:
                if r.headers.get("access-control-allow-origin") is None:
                    return "không còn cho trình duyệt nối thẳng"
                if not ok(json.loads(r.read().decode("utf8", "replace"))):
                    return "trả về dữ liệu lạ"
                return ""
        except Exception as e:
            loi = f"{type(e).__name__}: {str(e)[:80]}"
            time.sleep(4)
    return loi


def gh(*a):
    return subprocess.run(["gh", *a, "--repo", os.environ["GITHUB_REPOSITORY"]], capture_output=True, text=True, timeout=40)


def main():
    p = f"{sys.argv[1]}/suc-khoe.json"
    cu = json.load(open(p)) if os.path.exists(p) else {"n": {}}
    n = {}
    for k, (vai, u, ok) in NG.items():
        loi = thu(u, ok)
        n[k] = {"vai": vai, "loi": loi, "lan": cu["n"].get(k, {}).get("lan", 0) + 1 if loi else 0, "issue": cu["n"].get(k, {}).get("issue")}
        if not os.environ.get("GH_TOKEN"):
            continue
        if n[k]["lan"] >= 3 and not n[k]["issue"]:
            r = gh("issue", "create", "--title", f"Nguồn giá hỏng: {k}", "--body", f"{k} ({vai}) không dùng được trong {n[k]['lan']} lượt kiểm liên tiếp.\n\nLỗi: `{loi}`\n\nTrang đã tự chuyển sang nguồn dự phòng nếu có. Issue này tự đóng khi nguồn sống lại.")
            n[k]["issue"] = r.stdout.strip() or None
        elif not loi and n[k]["issue"]:
            if gh("issue", "close", n[k]["issue"].rsplit("/", 1)[-1], "--comment", "Nguồn đã hoạt động trở lại.").returncode == 0:
                n[k]["issue"] = None
    json.dump({"t": int(time.time()), "n": n}, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
    print("sức khỏe nguồn:", {k: v["loi"] or "tốt" for k, v in n.items()})


if __name__ == "__main__":
    main()
