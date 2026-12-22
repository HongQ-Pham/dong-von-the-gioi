"""Kiểm tra chất lượng hồ sơ doanh nghiệp data/dn/*.json.

Chạy: python3 scripts/kiem_tra_dn.py [--json tệp_ra] [--chat]
  --chat : thoát mã 1 nếu có LỖI (dùng trong CI). CẢNH BÁO không làm hỏng CI.

LỖI   = vi phạm quy tắc dữ liệu (số không nguồn, nguồn không URL, sở hữu >100%, tham chiếu hỏng).
CẢNH BÁO = hạn chế cần biết (dữ liệu cũ, thiếu ngày, tin cậy trung bình, thiếu lãnh đạo...).
"""
import json, os, re, sys, glob
from datetime import date

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DN = os.path.join(ROOT, 'data', 'dn')
HOM_NAY = date.today()
CU_NGAY = 365      # nguồn sở hữu cũ hơn số ngày này -> cảnh báo
NUOC_NGOAI_URL = re.compile(r'^https?://[^\s]+$')


def ngay(s):
    """'29/09/2026', '09/2026', '2026', 'Q3/2026', '31/03/2026' -> date (cuối kỳ) hoặc None."""
    if not s or not isinstance(s, str):
        return None
    m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', s)
    if m:
        try:
            return date(int(m[3]), int(m[2]), int(m[1]))
        except ValueError:
            return None
    m = re.search(r'Q([1-4])/(\d{4})', s)
    if m:
        return date(int(m[2]), int(m[1]) * 3, 28)
    m = re.search(r'(\d{1,2})T/(\d{4})', s)
    if m:
        return date(int(m[2]), min(int(m[1]), 12), 28)
    m = re.search(r'(?<!\d)(\d{1,2})/(\d{4})', s)
    if m and 1 <= int(m[1]) <= 12:
        return date(int(m[2]), int(m[1]), 28)
    m = re.search(r'(20\d\d)', s)
    if m:
        return date(int(m[1]), 12, 31)
    return None


def kiem_tra(path):
    d = json.load(open(path))
    loi, cb = [], []
    S = d.get('nguon', {})
    # 1. Nguồn
    for k, v in S.items():
        if not NUOC_NGOAI_URL.match(v.get('url') or ''):
            loi.append(f'nguồn {k} không có URL hợp lệ')
        if not ngay(v.get('ngay')):
            cb.append(f'nguồn {k} không có ngày công bố')
    used = json.dumps({k: v for k, v in d.items() if k != 'nguon'}, ensure_ascii=False)
    for k in S:
        if f'"{k}"' not in used:
            cb.append(f'nguồn {k} khai báo nhưng không dùng')
    # 2. Quan hệ sở hữu
    ids = {e['id']: e for e in d.get('thuc_the', [])}
    tong = {}
    ngay_sh = []
    for r in d.get('quan_he', []):
        if not r.get('nguon'):
            loi.append(f'quan hệ {r["tu"]}→{r["den"]} không có nguồn')
        if r.get('loai') == 'so_huu':
            ty = r.get('ty_le')
            if ty is not None:
                if not (0 <= ty <= 100):  # 0 = đã thoái hết vốn, giữ để ghi lịch sử
                    loi.append(f'tỷ lệ {r["tu"]}→{r["den"]} = {ty} ngoài [0,100]')
                tong[r['den']] = tong.get(r['den'], 0) + ty
            dt = ngay(r.get('ngay'))
            if not dt:
                cb.append(f'sở hữu {r["tu"]}→{r["den"]} không ghi ngày số liệu')
            else:
                ngay_sh.append(dt)
    for den, t in tong.items():
        if t > 100.05:
            loi.append(f'tổng sở hữu vào {den} = {t:.2f}% > 100%')
    tt = next((e for e in d.get('thuc_the', []) if e.get('trungtam')), None)
    ma = d.get('ma')
    if tt:
        sh_tt = [r for r in d['quan_he'] if r['den'] == tt['id'] and r['loai'] == 'so_huu']
        if not sh_tt:
            cb.append('chưa có cổ đông lớn nào của công ty trung tâm')
        ld = [r for r in d['quan_he'] if r['loai'] == 'lanh_dao']
        if not ld:
            cb.append('chưa có lãnh đạo')
    moi_nhat_sh = max(ngay_sh) if ngay_sh else None
    if moi_nhat_sh and (HOM_NAY - moi_nhat_sh).days > CU_NGAY:
        cb.append(f'số liệu sở hữu mới nhất là {moi_nhat_sh:%d/%m/%Y}, cũ hơn {CU_NGAY} ngày')
    # 3. Tài chính: số không nguồn
    tc = d.get('tai_chinh', {})
    ky_tc = []
    for nhom in ('chinh', 'kqkd', 'can_doi', 'tinh_ra', 'quy'):
        for x in tc.get(nhom, []) or []:
            if isinstance(x, dict) and x.get('gia_tri') is not None and not x.get('nguon'):
                loi.append(f'tài chính/{nhom}: "{x.get("chi_tieu", x.get("ky"))}" có số nhưng không có nguồn')
            if isinstance(x, dict) and x.get('ky'):
                dt = ngay(x['ky'])
                if dt:
                    ky_tc.append(dt)
    if not tc.get('chinh') and not tc.get('kqkd'):
        cb.append('chưa có số liệu tài chính')
    moi_nhat_tc = max(ky_tc) if ky_tc else None
    if moi_nhat_tc and (HOM_NAY - moi_nhat_tc).days > 240:
        cb.append(f'kỳ tài chính mới nhất {moi_nhat_tc:%m/%Y} đã quá 8 tháng')
    # 3b. Dòng tiền và thác nước lợi nhuận (Issue #59): phải có nguồn đã khai báo và cộng khớp (±2 tỷ do làm tròn)
    lc = d.get('luu_chuyen_tien')
    if lc:
        if not lc.get('nguon') or any(n not in S for n in lc['nguon']):
            loi.append('luu_chuyen_tien: thiếu nguồn hoặc nguồn chưa khai báo')
        tong = sum(lc.get(k) or 0 for k in ('tien_dau_ky', 'kinh_doanh', 'dau_tu', 'tai_chinh', 'chenh_lech_ty_gia'))
        if abs(tong - (lc.get('tien_cuoi_ky') or 0)) > 2:
            loi.append(f'luu_chuyen_tien: đầu kỳ + kinh doanh + đầu tư + tài chính + tỷ giá = {tong}, khác cuối kỳ {lc.get("tien_cuoi_ky")}')
        for nhom, dong in (lc.get('chi_tiet') or {}).items():
            if abs(sum(v for _, v in dong) - (lc.get(nhom) or 0)) > 2:
                loi.append(f'luu_chuyen_tien: chi tiết {nhom} cộng lại khác dòng tổng {lc.get(nhom)}')
    tn = d.get('thac_nuoc')
    if tn:
        if not tn.get('nguon') or any(n not in S for n in tn['nguon']):
            loi.append('thac_nuoc: thiếu nguồn hoặc nguồn chưa khai báo')
        b = tn.get('buoc') or []
        if len(b) >= 2 and abs(sum(v for _, v in b[:-1]) - b[-1][1]) > 2:
            loi.append(f'thac_nuoc: các bước cộng lại {sum(v for _, v in b[:-1])}, khác bước cuối {b[-1][1]}')
    # 4. Độ tin cậy
    tb = sum(1 for r in d.get('quan_he', []) if r.get('tin_cay') != 'cao')
    if tb:
        cb.append(f'{tb} quan hệ có độ tin cậy dưới "cao"')
    return dict(ma=ma, tep=os.path.basename(path), loi=loi, canh_bao=cb,
                so_nguon=len(S), so_quan_he=len(d.get('quan_he', [])),
                so_huu_moi_nhat=moi_nhat_sh.isoformat() if moi_nhat_sh else None,
                tai_chinh_moi_nhat=moi_nhat_tc.isoformat() if moi_nhat_tc else None,
                chua_co=len(d.get('chua_co', [])))


def main():
    L = json.load(open(os.path.join(DN, 'danh-sach.json')))
    teps = [c['tep'] for c in L['cong_ty'] if c.get('tep')]
    kq = [kiem_tra(os.path.join(DN, t)) for t in teps]
    # Tham chiếu hỏng trong danh-sach
    loi_ds = [f'{c["ma"]}: tệp {c["tep"]} không tồn tại' for c in L['cong_ty']
              if c.get('tep') and not os.path.exists(os.path.join(DN, c['tep']))]
    tong_loi = sum(len(r['loi']) for r in kq) + len(loi_ds)
    for r in kq:
        if r['loi'] or r['canh_bao']:
            print(f"\n{r['ma']} ({r['tep']}): {len(r['loi'])} lỗi, {len(r['canh_bao'])} cảnh báo")
            for x in r['loi']:
                print('  LỖI      ', x)
            for x in r['canh_bao']:
                print('  cảnh báo ', x)
    for x in loi_ds:
        print('LỖI', x)
    co = len(teps); tong = len(L['cong_ty'])
    print(f'\nĐộ phủ: {co}/{tong} mã có hồ sơ. Tổng {tong_loi} lỗi, '
          f'{sum(len(r["canh_bao"]) for r in kq)} cảnh báo.')
    if '--ghi' in sys.argv:
        # Tệp công khai cho giao diện: độ mới của dữ liệu từng hồ sơ
        out = {r['ma']: dict(so_huu_moi_nhat=r['so_huu_moi_nhat'], tai_chinh_moi_nhat=r['tai_chinh_moi_nhat'],
                             so_nguon=r['so_nguon'], so_canh_bao=len(r['canh_bao']), canh_bao=r['canh_bao'])
               for r in kq}
        json.dump(dict(cap_nhat=HOM_NAY.isoformat(), do_phu=dict(co_ho_so=co, tong=tong), ho_so=out),
                  open(os.path.join(ROOT, 'data', 'chat-luong-dn.json'), 'w'), ensure_ascii=False, indent=1)
    if '--json' in sys.argv:
        out = sys.argv[sys.argv.index('--json') + 1]
        json.dump(dict(ngay=HOM_NAY.isoformat(), do_phu=[co, tong], ho_so=kq, loi_danh_sach=loi_ds),
                  open(out, 'w'), ensure_ascii=False, indent=1)
    if '--chat' in sys.argv and tong_loi:
        sys.exit(1)


if __name__ == '__main__':
    main()
