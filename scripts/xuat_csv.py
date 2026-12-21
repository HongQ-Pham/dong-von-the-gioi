#!/usr/bin/env python3
"""Xuất số liệu ra CSV để dân chuyên tải về hoặc kéo thẳng vào Excel (Data > From Web).

Chạy:
  python3 scripts/xuat_csv.py dn               # hồ sơ doanh nghiệp -> data/csv/dn/<ma>-tai-chinh.csv, <ma>-so-huu.csv
  python3 scripts/xuat_csv.py live <thư mục>   # số trên nhánh live -> <thư mục>/csv/khoi-ngoai-ngay.csv, von-ngoai.csv

Quy ước: UTF-8 có BOM (Excel tiếng Việt đọc đúng dấu), dấu phẩy phân cách, số dùng dấu chấm thập phân,
mỗi dòng có cột nguồn và kỳ. Ô trống nghĩa là chưa có số, không phải số 0.
"""
import csv, glob, json, os, sys

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ghi(p, cot, dong):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(cot)
        w.writerows(dong)
    return len(dong)


def ten_nguon(N, ids):
    return " | ".join(N[i]["ten"] for i in ids if i in N), " | ".join(N[i]["url"] for i in ids if i in N)


def dn():
    out = os.path.join(GOC, "data", "csv", "dn")
    tong = 0
    for p in sorted(glob.glob(os.path.join(GOC, "data", "dn", "*.json"))):
        if p.endswith("danh-sach.json"):
            continue
        d = json.load(open(p, encoding="utf-8"))
        ma, N = d.get("ma", os.path.basename(p)[:-5]).lower(), d.get("nguon", {})
        ten = {e["id"]: e["ten"] for e in d.get("thuc_the", [])}
        tc = d.get("tai_chinh", {})
        dong = []
        for nhom in ("chinh", "kqkd", "can_doi", "tinh_ra"):
            for r in tc.get(nhom) or []:
                if not isinstance(r, dict) or "chi_tieu" not in r:
                    continue
                tn, url = ten_nguon(N, r.get("nguon", []))
                dong.append([d["ma"], nhom, r["chi_tieu"], r.get("gia_tri"), r.get("don_vi", ""), r.get("ky", ""),
                             r.get("tin_cay", ""), r.get("ghi_chu", ""), r.get("cach_tinh", ""), tn, url])
        for r in tc.get("quy") or []:
            tn, url = ten_nguon(N, r.get("nguon", []))
            dong.append([d["ma"], "quy", tc.get("ten_quy", "LNST theo quý"), r.get("gia_tri"), "tỷ đồng", r.get("ky", ""),
                         "", "", r.get("cach_tinh", ""), tn, url])
        tong += ghi(os.path.join(out, f"{ma}-tai-chinh.csv"),
                    ["ma", "nhom", "chi_tieu", "gia_tri", "don_vi", "ky", "tin_cay", "ghi_chu", "cach_tinh", "nguon", "url_nguon"], dong)
        dong = []
        for r in d.get("quan_he", []):
            if r.get("loai") not in ("so_huu", "lanh_dao"):
                continue
            tn, url = ten_nguon(N, r.get("nguon", []))
            dong.append([d["ma"], r["loai"], ten.get(r["tu"], r["tu"]), ten.get(r["den"], r["den"]), r.get("ty_le"),
                         r.get("chuc", ""), r.get("ngay", ""), r.get("tin_cay", ""), r.get("ghi_chu", ""), tn, url])
        tong += ghi(os.path.join(out, f"{ma}-so-huu.csv"),
                    ["ma", "loai", "tu", "den", "ty_le_pct", "chuc_vu", "ngay", "tin_cay", "ghi_chu", "nguon", "url_nguon"], dong)
    print("csv dn:", tong, "dòng")


def live(thu_muc):
    def doc(t):
        try:
            return json.load(open(os.path.join(thu_muc, t), encoding="utf-8"))
        except (OSError, ValueError):
            return {}
    f, v = doc("flows.json"), doc("von-ngoai.json")
    n = ghi(os.path.join(thu_muc, "csv", "khoi-ngoai-ngay.csv"),
            ["ngay", "rong_ty_dong", "pham_vi", "nguon"],
            [[d, round(x / 1e9, 2), "HOSE+HNX+UPCoM", "VNDirect tổng hợp từ ba sở"] for d, x in f.get("VNM", []) if x is not None])
    dong = []
    kn = v.get("khoi_ngoai") or {}
    for k, ten in (("rong_ty", "Khối ngoại ròng phiên gần nhất"), ("t5_ty", "Lũy kế 5 phiên"), ("t20_ty", "Lũy kế 20 phiên"),
                   ("tu_dau_nam_ty", "Từ đầu năm"), ("t20_phan_vi_3_nam", "Phân vị 3 năm của lũy kế 20 phiên")):
        if k in kn:
            dong.append([ten, kn[k], "%" if "phan_vi" in k else "tỷ đồng", kn.get("phien", ""), kn.get("nguon", "")])
    for k, x in (v.get("thi_truong") or {}).items():
        dong.append([k, x.get("v"), "", x.get("n", ""), x.get("nguon", "")])
    for k, ly_do in (v.get("chua_co") or {}).items():
        dong.append([k, "", "", "", "chưa có số: " + ly_do])
    n += ghi(os.path.join(thu_muc, "csv", "von-ngoai.csv"), ["chi_so", "gia_tri", "don_vi", "ky", "nguon"], dong)
    print("csv live:", n, "dòng")


if __name__ == "__main__":
    if sys.argv[1:2] == ["dn"]:
        dn()
    elif sys.argv[1:2] == ["live"] and len(sys.argv) > 2:
        live(sys.argv[2])
    else:
        sys.exit(__doc__)
