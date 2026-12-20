#!/usr/bin/env python3
"""Gộp mọi thứ đã lấy thành một tệp gọn cho mục Tổng quan: <live>/tongquan.json.

Chạy: python3 scripts/tongquan.py <thư mục live> <thư mục lịch sử>
Độ khác thường z = thay đổi 5 phiên gần nhất / độ lệch chuẩn của thay đổi 5 phiên trong 3 năm trước đó; z63 tính tương tự cho 63 phiên (khoảng 3 tháng).
"""
import csv, datetime as dt, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import load, save

# tên tệp, kiểu thay đổi: l = phần trăm, h = hiệu số (lợi suất, VIX)
CH = {"VNINDEX": "l", "USDVND": "l", "DXY": "l", "US10Y": "h", "VIX": "h", "MOVE": "h", "SP500": "l", "HYG": "l", "BRENT": "l", "VANG": "l", "DONG_KL": "l", "USDCNY": "l", "USDJPY": "l", "N225": "l", "HSI": "l", "EEM": "l"}


def doc(p):
    with open(p, encoding="utf-8", newline="") as f:
        return sorted((r["ngay"], float(r["gia_tri"])) for r in csv.DictReader(f) if dt.date.fromisoformat(r["ngay"]).weekday() < 5)


def doi(a, b, k):
    return (b / a - 1) * 100 if k == "l" else b - a


def chuoi(s, k):
    v = [x for _, x in s]
    d5 = [doi(v[i - 5], v[i], k) for i in range(5, len(v))]
    nen = d5[-756:-5]
    m = sum(nen) / len(nen)
    sd = math.sqrt(sum((x - m) ** 2 for x in nen) / (len(nen) - 1))
    d63 = [doi(v[i - 63], v[i], k) for i in range(63, len(v))]
    n63 = d63[-819:-63]
    m63 = sum(n63) / len(n63)
    s63 = math.sqrt(sum((x - m63) ** 2 for x in n63) / (len(n63) - 1))
    nam = v[-252:]
    cuoi = s[-1][0]
    dau = [x for n, x in s if n < cuoi[:4] + "-01-01"]
    buoc = v[-120::2]
    return {"n": cuoi, "v": v[-1], "d5": round(d5[-1], 3), "d63": round(doi(v[-64], v[-1], k), 3), "dn": round(doi(dau[-1], v[-1], k), 3), "z": round(d5[-1] / sd, 2), "z63": round(d63[-1] / s63, 2),
            "pv": round(sum(x <= v[-1] for x in nam) / len(nam) * 100), "s": [float(f"{x:.5g}") for x in buoc]}


def main():
    live, h = sys.argv[1:3]
    cu = load(f"{live}/tongquan.json")
    S, loi = dict(cu.get("s", {})), []
    for t, k in CH.items():
        try:
            S[t] = chuoi(doc(f"{h}/yeu-to/{t}.csv"), k)
        except Exception as e:
            loi.append(f"{t}: {e}")
    f = doc(f"{h}/yeu-to/VN_NGOAI.csv")
    v = [x / 1e9 for _, x in f]
    r20 = [sum(v[i - 20:i]) for i in range(20, len(v) + 1)]
    ngoai = {"n": f[-1][0], "t20": round(r20[-1]), "pv": round(sum(x <= r20[-1] for x in r20[-756:]) / len(r20[-756:]) * 100), "nam": round(sum(x / 1e9 for n, x in f if n[:4] == f[-1][0][:4]))}
    vm = load(f"{live}/vimo.json")
    B = {}
    for c, x in vm.get("b", {}).items():
        doi_ = [p for p in x[:-1]]
        truoc = doi_[-2][1] if len(doi_) > 1 else None
        B[c] = {"v": x[-1][1], "n": x[-1][0], "truoc": truoc, "doi": doi_[-1][0] if truoc is not None else None}
    M = {}
    m = vm.get("m", {})
    for k in ("CPI", "CPI_LOI"):
        d = dict(m.get(k, []))
        if d:
            def yoy(t):
                a = f"{int(t[:4]) - 1}{t[4:]}"
                return round((d[t] / d[a] - 1) * 100, 1) if a in d else None
            t = max(d)
            M[k] = {"ky": t, "v": yoy(t), "s": [[q, yoy(q)] for q in sorted(d)[-13:] if yoy(q) is not None]}
    if m.get("THAT_NGHIEP"):
        M["THAT_NGHIEP"] = {"ky": m["THAT_NGHIEP"][-1][0], "v": m["THAT_NGHIEP"][-1][1], "truoc": m["THAT_NGHIEP"][-2][1]}
    if len(m.get("VIEC_LAM", [])) > 1:
        M["VIEC_LAM"] = {"ky": m["VIEC_LAM"][-1][0], "v": round(m["VIEC_LAM"][-1][1] - m["VIEC_LAM"][-2][1])}
    K = {k: x[-1] for k, x in vm.get("k", {}).items() if x}
    out = {"t": int(dt.datetime.now(dt.timezone.utc).timestamp()), "s": S, "ngoai": ngoai, "b": B, "m": M, "k": K, "err": loi}
    save(f"{live}/tongquan.json", out)
    print("tổng quan:", len(S), "chuỗi;", sorted(((abs(x["z"]), k) for k, x in S.items()), reverse=True)[:4], M, K, loi)


if __name__ == "__main__":
    main()
