#!/usr/bin/env python3
"""Bảng vốn ngoại hằng ngày cho màn hình đầu: <live>/von-ngoai.json.

Chạy: python3 scripts/von_ngoai.py <thư mục live> [<thư mục data>]
Dùng số đã lấy ở các bước trước (flows.json, tongquan.json), lịch tĩnh data/von-ngoai/lich-chi-so.json
và room ngoại theo mã (room_ngoai.py, chỉ hỏi HOSE mỗi phiên một lần, ghi <live>/room-ngoai.json).
Chỉ số chưa có nguồn thì ghi rõ "chưa có số" kèm lý do, không ước đoán.
"""
import datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import load, save
import room_ngoai

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Chỉ số trong đặc tả mà kho chưa có nguồn. Giao diện hiện đúng lý do, không hiện số cũ.
CHUA_CO = {
    "TY_GIA_TRUNG_TAM": "Trang sbv.gov.vn chặn truy cập tự động (tường lửa trả 403, kiểm 22/12/2026), nên chưa có bước lấy tỷ giá trung tâm. USD/VND đang hiện là giá thị trường (Yahoo).",
    "LS_LIEN_NGAN_HANG": "Trang sbv.gov.vn chặn truy cập tự động (tường lửa trả 403, kiểm 22/12/2026), nên chưa có bước lấy lãi suất liên ngân hàng.",
    "OMO": "Trang sbv.gov.vn chặn truy cập tự động (tường lửa trả 403, kiểm 22/12/2026), nên chưa có bước lấy kết quả thị trường mở và tín phiếu.",
    "ETF": "Chưa có bước lấy số chứng chỉ quỹ lưu hành của các ETF ngoại.",
    "NGOAI_THEO_MA": "Số khối ngoại theo từng mã là dữ liệu có phí của sở giao dịch; cần hợp đồng trước khi hiển thị.",
    "ROOM": "Chưa lấy được room ngoại theo mã từ HOSE ở lượt này.",
}


def chuoi_phien(v):
    """Số phiên liên tiếp cùng chiều mua hoặc bán ròng, tính đến phiên gần nhất."""
    if not v:
        return 0, None
    chieu = v[-1] > 0
    n = 0
    for x in reversed(v):
        if (x > 0) != chieu or x == 0:
            break
        n += 1
    return n, ("mua" if chieu else "ban")


def ty(x):
    """Đồng sang tỷ đồng, làm tròn."""
    return round(x / 1e9)


def so_vn(x):
    return f"{abs(x):,}".replace(",", ".")


def khoi_ngoai(flows, tq):
    s = [(n, x) for n, x in flows.get("VNM", []) if x is not None]
    if len(s) < 21:
        return {"chua_co": "Chưa đủ 21 phiên số khối ngoại."}
    v = [x for _, x in s]
    n, chieu = chuoi_phien(v)
    cuoi = s[-1][0]
    nam = [x for d, x in s if d[:4] == cuoi[:4]]
    o = {
        "phien": cuoi,
        "rong_ty": ty(v[-1]),
        "chuoi": n,
        "chieu": chieu,
        "t5_ty": ty(sum(v[-5:])),
        "t20_ty": ty(sum(v[-20:])),
        "tu_dau_nam_ty": ty(sum(nam)),
        "pham_vi": "HOSE, HNX và UPCoM gộp",
        "nguon": "VNDirect tổng hợp từ ba sở (api-finfo.vndirect.com.vn)",
    }
    ng = tq.get("ngoai") or {}
    if ng.get("n") == cuoi and "pv" in ng:
        o["t20_phan_vi_3_nam"] = ng["pv"]      # tongquan.py tính trên lịch sử dài hơn
    return o


def dot_ftse(lich, hom_nay):
    for d in lich.get("ftse", {}).get("dot", []):
        if d["ky"] > hom_nay[:7]:
            return d
    return None


def ket_luan(kn, tq, dot):
    cau = []
    if "rong_ty" in kn:
        c = "mua" if kn["rong_ty"] > 0 else "bán"
        if kn["chuoi"] >= 2:
            cau.append(f"Khối ngoại {c} ròng phiên thứ {kn['chuoi']} liên tiếp, phiên {kn['phien'][8:]}/{kn['phien'][5:7]} {so_vn(kn['rong_ty'])} tỷ đồng.")
        else:
            cau.append(f"Khối ngoại {c} ròng {so_vn(kn['rong_ty'])} tỷ đồng phiên {kn['phien'][8:]}/{kn['phien'][5:7]}.")
        t = kn["t20_ty"]
        cau.append(f"Lũy kế 20 phiên {'mua' if t > 0 else 'bán'} ròng {so_vn(t)} tỷ đồng.")
    u = (tq.get("s") or {}).get("USDVND")
    if u and u.get("d5") is not None:
        pct = f"{abs(u['d5']):.2f}".replace(".", ",")
        cau.append(f"USD/VND thị trường {'tăng' if u['d5'] > 0 else 'giảm'} {pct}% trong 5 phiên.")
    if dot:
        cau.append(f"Đợt FTSE kế tiếp: tháng {int(dot['ky'][5:])}/{dot['ky'][:4]}, tăng {dot['ty_trong_pct']}% tỷ trọng, ước khoảng {dot['uoc_tinh_trieu_usd']} triệu USD (ước tính của KIS).")
    return " ".join(cau)


def main():
    live = sys.argv[1]
    data = sys.argv[2] if len(sys.argv) > 2 else os.path.join(GOC, "data")
    flows, tq = load(f"{live}/flows.json"), load(f"{live}/tongquan.json")
    with open(os.path.join(data, "von-ngoai", "lich-chi-so.json"), encoding="utf-8") as f:
        lich = json.load(f)
    hom_nay = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).date().isoformat()
    kn = khoi_ngoai(flows, tq)
    dot = dot_ftse(lich, hom_nay)
    S = tq.get("s") or {}
    try:
        room = room_ngoai.tom_tat(room_ngoai.lay(live, data))
    except Exception as e:
        print("room ngoại lỗi:", str(e)[:120])
        room = None
    chua_co = {k: v for k, v in CHUA_CO.items() if not (k == "ROOM" and room)}
    thi_truong = {k: {x: S[k].get(x) for x in ("n", "v", "d5", "pv")} | {"nguon": "Yahoo Finance"} for k in ("USDVND", "DXY", "US10Y") if k in S}
    out = {
        "t": int(dt.datetime.now(dt.timezone.utc).timestamp()),
        "khoi_ngoai": kn,
        "thi_truong": thi_truong,
        "ftse_ke_tiep": dot,
        "room": room,
        "ket_luan": ket_luan(kn, tq, dot),
        "chua_co": chua_co,
    }
    save(f"{live}/von-ngoai.json", out)
    print("vốn ngoại:", out["ket_luan"])


if __name__ == "__main__":
    main()
