# Claude: hồ sơ sở hữu cho 23 mã VN30 còn lại

**Việc:** Issue #9 (bản đồ doanh nghiệp). Minh yêu cầu làm hết VN30 trong một lượt; tác vụ hằng ngày đã được tạm dừng để không làm trùng.

**Đã làm:**
- 23 hồ sơ mới, VN30 đủ 30/30: MBB, TCB, VPB, HDB, STB, LPB, SHB, SSB, VIB, VHM, VRE, VPL, MSN, MCH, VNM, SAB, MWG, GAS, GVR, DGC, VJC, SSI, TCX.
- Mã nguồn dựng: `tools/dn/dn_mbb.py`, `dn_tcb.py`, `dn_vpb.py`, `dn_hdb.py`, `dn_stb.py`, `dn_lpb.py`, `dn_shb.py`, `dn_ssb.py`, `dn_vib.py`, `dn_vin3.py` (VHM, VRE, VPL), `dn_tieudung.py` (MSN, MCH, VNM, SAB, MWG), `dn_conlai.py` (GAS, GVR, DGC, VJC, SSI, TCX).
- Chạy lại `scripts/tim_kiem.py` (1.505 mục) và `scripts/xuat_csv.py dn` (692 dòng).

**Đã kiểm tra:** Playwright mở `doanh-nghiep.html?ma=<MÃ>` cho cả 23 mã ở 1440 px và 390 px: không lỗi JavaScript. Ở 390 px, TCB (395 px) và HDB (401 px) tràn ngang nhẹ do thanh điều hướng; VCB, ACB, HPG cũng tràn 393 px từ trước, nên đây là lỗi giao diện, đã mở Issue cho Antigravity.

**Chưa chắc (ghi trong `chua_co`, `doi_chieu` từng hồ sơ):**
- Nhiều ngân hàng không còn công bố danh sách cổ đông trên 1% từ 07/2024: TCB, SHB, VIB, HDB, MSN dùng số 2024–2025.
- VRE: TCBS ghi Vingroup 18,8% (31/03/2026), thấp bất thường; để tin cậy trung bình.
- GVR, SHB: số 9 tháng là số ước của công ty.
- MBB: chưa có KQKD quý III/2026 đáng tin, dùng 6 tháng.
- Một bài VnBusiness (dẫn MBS) có số 9 tháng lệch xa thông cáo của LPBank, HDBank; không dùng bài này.
