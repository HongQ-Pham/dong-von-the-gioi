#!/usr/bin/env python3
"""Mô hình dòng vốn khối ngoại ở chứng khoán Việt Nam theo tuần. Chỉ dùng thư viện chuẩn.

Chạy: python3 scripts/mohinh.py <thư mục live> <thư mục lịch sử>
- Học từ quán tính (tuần trước, trung bình 4 tuần trước). Mọi điểm chấm đều ngoài mẫu: tuần t chỉ dùng số đến tuần t-1.
- Thử thêm VIX, USD, lãi suất Mỹ 10 năm, S&P 500, USD/VND cùng tuần để xem yếu tố toàn cầu có giải thích thêm không.
- Dự báo tuần tới được ghi vào du-bao.csv trước khi tuần đó có kết quả, không sửa lại, rồi tự chấm khi có số.
"""
import csv, datetime as dt, json, math, os, sys

BAT_DAU = 104      # số tuần học tối thiểu trước khi chấm
YT = [("VIX", "log"), ("DXY", "log"), ("US10Y", "hieu"), ("SP500", "log"), ("USDVND", "log")]


def doc(p):
    with open(p, encoding="utf-8", newline="") as f:
        return {dt.date.fromisoformat(r["ngay"]): float(r["gia_tri"]) for r in csv.DictReader(f)}


def thu6(d):
    return d + dt.timedelta(days=(4 - d.weekday()) % 7)


def giai(A, b):
    n = len(b)
    M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                k = M[r][i] / M[i][i]
                for c in range(i, n + 1):
                    M[r][c] -= k * M[i][c]
    return [M[i][n] / M[i][i] for i in range(n)]


def ols(X, y):
    n = len(X[0])
    XX = [[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)]
    return giai(XX, [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]), XX


def ngoai_mau(X, y):
    """Dự báo cho từng tuần t chỉ bằng số trước t. Trả [(t, dự báo, trung bình quá khứ)]"""
    out = []
    for t in range(BAT_DAU, len(y)):
        b, _ = ols(X[:t], y[:t])
        out.append((t, sum(p * q for p, q in zip(b, X[t])), sum(y[:t]) / t))
    return out


def r2(P, y):
    return 1 - sum((y[t] - p) ** 2 for t, p, _ in P) / sum((y[t] - m) ** 2 for t, _, m in P)


def phan_vi(v, q):
    v = sorted(v)
    k = q * (len(v) - 1)
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)


def t_ben(X, y):
    """Hệ số và t vững với phương sai thay đổi (HC1)"""
    b, XX = ols(X, y)
    n, k = len(X), len(b)
    e = [v - sum(p * q for p, q in zip(b, r)) for r, v in zip(X, y)]
    inv = [giai(XX, [1.0 if i == j else 0.0 for i in range(k)]) for j in range(k)]
    S = [[sum(r[i] * r[j] * u * u for r, u in zip(X, e)) for j in range(k)] for i in range(k)]
    V = [sum(inv[c][i] * S[i][j] * inv[c][j] for i in range(k) for j in range(k)) * n / (n - k) for c in range(k)]
    return b, [p / math.sqrt(v) for p, v in zip(b, V)]


def chuan(c):
    m = sum(c) / len(c)
    s = math.sqrt(sum((x - m) ** 2 for x in c) / (len(c) - 1))
    return [(x - m) / s for x in c]


def chay(h, nay):
    flow = doc(f"{h}/yeu-to/VN_NGOAI.csv")
    W, phien = {}, {}
    for d, v in flow.items():
        W[thu6(d)] = W.get(thu6(d), 0) + v
        phien[thu6(d)] = phien.get(thu6(d), 0) + 1
    cuoi = max(flow)
    tuan = sorted(w for w in W if w <= cuoi or w < nay.date())       # chỉ tuần đã đủ phiên
    F = [W[w] for w in tuan]
    n = len(F)
    sc = [None] * (n + 1)                                            # thước đo: trung bình độ lớn 52 tuần TRƯỚC đó
    for i in range(26, n + 1):
        a = F[max(0, i - 52):i]
        sc[i] = sum(map(abs, a)) / len(a)
    z = [max(-5, min(5, F[i] / sc[i])) if sc[i] else None for i in range(n)]
    i0 = 30
    I = list(range(i0, n))
    X = [[1.0, z[i - 1], sum(z[i - 4:i]) / 4] for i in I]
    y = [z[i] for i in I]
    P = ngoai_mau(X, y)
    err = [y[t] - p for t, p, _ in P]

    G = {}
    for ten, _ in [*YT, ("VNINDEX", "")]:
        s = doc(f"{h}/yeu-to/{ten}.csv")
        G[ten], ds = [], sorted(s)
        j, v = 0, None
        for w in tuan:
            while j < len(ds) and ds[j] <= w:
                v = s[ds[j]]
                j += 1
            G[ten].append(v)
    dl = {ten: [(math.log(G[ten][i] / G[ten][i - 1]) if k == "log" else G[ten][i] - G[ten][i - 1]) * 100 for i in I] for ten, k in YT}
    Z = [chuan(dl[t]) for t, _ in YT]
    XF = [a + [c[r] for c in Z] for r, a in enumerate(X)]
    PF = ngoai_mau(XF, y)
    bf, tf = t_ben([[1.0] + [q[r] for q in (chuan([a[1] for a in X]), chuan([a[2] for a in X]), *Z)] for r in range(len(y))], y)
    # tiền ngoại tuần này có báo trước VN-Index tuần sau không
    vi = [math.log(G["VNINDEX"][i + 1] / G["VNINDEX"][i]) * 100 for i in I[:-1]]
    _, tv = t_ben([[1.0, a] for a in chuan(y[:-1])], vi)
    vc = [math.log(G["VNINDEX"][i] / G["VNINDEX"][i - 1]) * 100 for i in I]
    _, tc = t_ben([[1.0, a] for a in chuan(y)], vc)

    # chấm khoảng 80% và xác suất bán ròng: mỗi tuần chỉ dùng sai số đã biết trước đó
    trong = ban = nen = m = 0
    ve = []
    for k, (t, p, _) in enumerate(P):
        i = I[t]
        lo, hi, ps = None, None, None
        if k >= 52:
            e = err[:k]
            lo, hi = p + phan_vi(e, .1), p + phan_vi(e, .9)
            ps = sum(p + u < 0 for u in e) / len(e)
            b0 = sum(v < 0 for v in y[:t]) / t
            o = 1 if y[t] < 0 else 0
            trong += lo <= y[t] <= hi
            ban += (ps - o) ** 2
            nen += (b0 - o) ** 2
            m += 1
        ve.append([tuan[i].isoformat(), round(F[i] / 1e9), round(p * sc[i] / 1e9), *(round(q * sc[i] / 1e9) if q is not None else None for q in (lo, hi))])
    b, _ = ols(X, y)
    x1 = [1.0, z[-1], sum(z[-4:]) / 4]
    p = sum(u * v for u, v in zip(b, x1))
    tt = {"tuan": (tuan[-1] + dt.timedelta(days=7)).isoformat(), "giua": round(p * sc[n] / 1e9), "thap": round((p + phan_vi(err, .1)) * sc[n] / 1e9),
          "cao": round((p + phan_vi(err, .9)) * sc[n] / 1e9), "xs_ban": round(sum(p + u < 0 for u in err) / len(err), 3)}
    dau = sum((q < 0) == (y[t] < 0) for t, q, _ in P) / len(P)
    am = sum(y[t] < 0 for t, _, _ in P) / len(P)
    return {"den": cuoi.isoformat(), "n": len(y), "cham": len(P), "r2": round(r2(P, y), 3), "r2_yt": round(r2(PF, y), 3), "dau": round(dau, 3), "dau_nen": round(max(am, 1 - am), 3),
            "phu80": round(trong / m, 3), "brier": round(ban / m, 4), "brier_nen": round(nen / m, 4),
            "yt": [[t, round(bf[3 + k], 3), round(tf[3 + k], 2)] for k, (t, _) in enumerate(YT)], "t_chiso_sau": round(tv[1], 2), "t_chiso_cung": round(tc[1], 2),
            "ve": ve[-30:], "toi": tt}


def so_cai(h, r, nay):
    """Ghi dự báo trước khi có kết quả; không bao giờ sửa dự báo cũ, chỉ điền kết quả."""
    p = f"{h}/du-bao.csv"
    cot = ["tuan_ket_thuc", "ghi_luc", "du_bao_ty_dong", "thap_80", "cao_80", "xs_ban_rong", "thuc_te_ty_dong", "trong_khoang"]
    L = []
    if os.path.exists(p):
        with open(p, encoding="utf-8", newline="") as f:
            L = list(csv.DictReader(f))
    t = r["toi"]
    if not any(x["tuan_ket_thuc"] == t["tuan"] for x in L):
        L.append(dict(zip(cot, [t["tuan"], nay.strftime("%Y-%m-%dT%H:%MZ"), t["giua"], t["thap"], t["cao"], t["xs_ban"], "", ""])))
    that = {v[0]: v[1] for v in r["ve"]}
    for x in L:
        if x["thuc_te_ty_dong"] == "" and x["tuan_ket_thuc"] in that:
            v = that[x["tuan_ket_thuc"]]
            x["thuc_te_ty_dong"], x["trong_khoang"] = v, int(int(x["thap_80"]) <= v <= int(x["cao_80"]))
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, cot, lineterminator="\n")
        w.writeheader()
        w.writerows(L)
    return [list(x.values()) for x in L[-12:]]


def main():
    live, h = sys.argv[1:3]
    nay = dt.datetime.now(dt.timezone.utc)
    r = chay(h, nay)
    r["so_cai"] = so_cai(h, r, nay)
    r["t"] = int(nay.timestamp())
    with open(f"{live}/model.json", "w", encoding="utf-8") as f:
        json.dump(r, f, ensure_ascii=False, separators=(",", ":"))
    print("mô hình:", {k: v for k, v in r.items() if k not in ("ve", "so_cai")})


if __name__ == "__main__":
    main()
