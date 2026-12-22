#!/usr/bin/env python3
"""Room ngoại theo mã cho các công ty HOSE trong data/von-ngoai/ma-room.json (sao từ data/dn/danh-sach.json): <live>/room-ngoai.json.

Chạy riêng: python3 scripts/room_ngoai.py <thư mục live> [<thư mục data>]
von_ngoai.py gọi lay() mỗi lượt; room chỉ đổi theo phiên nên chỉ hỏi lại sau 15:30 giờ Việt Nam
nếu tệp cũ chưa có phiên hôm nay, hoặc khi chưa có tệp.

Nguồn: Sở Giao dịch Chứng khoán TP.HCM, trang "Nước ngoài" của từng mã trên hsx.vn
(api.hsx.vn/mk/api/v1/market/securities/foreign/<mã>).
  totalRoom   = số cổ phiếu tối đa nhà đầu tư nước ngoài được nắm
  currentRoom = số cổ phiếu còn được mua
Chỉ giữ hai trường này. Cùng phản hồi có giá trị mua bán của khối ngoại theo mã:
đó là dữ liệu có phí của sở, không lưu và không hiển thị (xem chua_co NGOAI_THEO_MA).
"""
import datetime as dt, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from update import get, load, save

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.hsx.vn/mk/api/v1/market/securities/foreign/{}?pageSize=1"
NGUON = "HOSE (hsx.vn, trang Nước ngoài của từng mã)"


def gio_vn():
    return dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)


def can_lay(cu, bay_gio):
    if not cu.get("ma"):
        return True
    hom_nay = bay_gio.date().isoformat()
    if cu.get("phien") == hom_nay or cu.get("lay_luc", 0) > bay_gio.timestamp() - 3 * 3600:
        return False            # đã có phiên hôm nay, hoặc vừa hỏi trong 3 giờ qua (ngày nghỉ, sở công bố muộn)
    if bay_gio.weekday() >= 5 or (bay_gio.hour, bay_gio.minute) < (15, 30):
        # cuối tuần hoặc chưa hết phiên: chỉ hỏi lại nếu tệp cũ đã quá 1 ngày
        return cu.get("lay_luc", 0) < bay_gio.timestamp() - 86400
    return True


def doc_ma(ma):
    d = json.loads(get(API.format(ma)))
    l = (d.get("data") or {}).get("list") or []
    if not l:
        return None
    x = l[0]
    tong, con = x.get("totalRoom"), x.get("currentRoom")
    if not tong or con is None or tong <= 0 or con < 0 or con > tong:
        return {"bo_qua": f"HOSE trả room tổng {tong}, còn {con}: không hợp lệ, không hiển thị"}
    phien = dt.datetime.fromtimestamp(x["reportDate"], dt.timezone.utc).date().isoformat()
    return {
        "phien": phien,
        "room_tong": int(tong),
        "room_con": int(con),
        "da_dung_pct": round((tong - con) / tong * 100, 2),
    }


def tep_cu(p):
    """Tệp của lượt trước. Workflow không chép room-ngoai.json từ nhánh live sang, nên tự đọc."""
    cu = load(p)
    if cu:
        return cu
    try:
        subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", "live"], check=True, timeout=60, capture_output=True)
        r = subprocess.run(["git", "show", "FETCH_HEAD:room-ngoai.json"], check=True, timeout=30, capture_output=True)
        cu = json.loads(r.stdout)
        save(p, cu)
        return cu
    except Exception:
        return {}


def lay(live, data, ep=False):
    p = f"{live}/room-ngoai.json"
    cu = tep_cu(p)
    bay_gio = gio_vn()
    if not ep and not can_lay(cu, bay_gio):
        return cu
    with open(os.path.join(data, "von-ngoai", "ma-room.json"), encoding="utf-8") as f:
        ds = [{"ma": m} for m in json.load(f)["ma"]]
    def mot(c):
        try:
            return c["ma"], doc_ma(c["ma"]), None
        except Exception as e:
            return c["ma"], None, str(e)[:80]
    ma, loi, bo_qua = {}, [], {}
    with ThreadPoolExecutor(6) as ex:
        for m, r, e in ex.map(mot, ds):
            if e:
                loi.append(f"{m}: {e}")
            elif r and "bo_qua" in r:
                bo_qua[m] = r["bo_qua"]
            elif r:
                ma[m] = r
    if not ma:
        print("room ngoại: không lấy được mã nào;", "; ".join(loi[:3]))
        return cu
    phien = max(v["phien"] for v in ma.values())
    out = {
        "t": int(bay_gio.timestamp()),
        "lay_luc": int(bay_gio.timestamp()),
        "phien": phien,
        "nguon": NGUON,
        "ghi_chu": "room_tong: số cổ phiếu tối đa khối ngoại được nắm; room_con: số còn được mua; da_dung_pct = (room_tong - room_con) / room_tong.",
        "ma": ma,
    }
    if bo_qua:
        out["bo_qua"] = bo_qua
    if loi:
        out["loi"] = loi[:10]
    save(p, out)
    print(f"room ngoại: {len(ma)}/{len(ds)} mã, phiên {phien}")
    return out


def tom_tat(r):
    """Gọn cho von-ngoai.json: số mã gần hết room (dùng >= 95%)."""
    ma = r.get("ma") or {}
    if not ma:
        return None
    gan_het = sorted((k for k, v in ma.items() if v["da_dung_pct"] >= 95), key=lambda k: -ma[k]["da_dung_pct"])
    return {
        "phien": r.get("phien"),
        "so_ma": len(ma),
        "gan_het_room": gan_het,
        "tep": "room-ngoai.json",
        "nguon": r.get("nguon", NGUON),
    }


if __name__ == "__main__":
    lay(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(GOC, "data"), ep=True)
