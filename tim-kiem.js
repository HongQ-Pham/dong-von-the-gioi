/* Bộ tìm kiếm chung cho cả website (logic, không có giao diện).
   Dữ liệu: data/tim-kiem.json (dựng bằng scripts/tim_kiem.py) + data/dn/danh-sach.json (đọc lúc chạy để biết hồ sơ mới).

   Cách dùng:
     await TimKiem.tai();
     const kq = TimKiem.tim('vin', {gioi_han: 8});   // [{loai, nhom, ten, phu, dich, diem}]
     TimKiem.mo(kq[0], {dia: (lon,lat,zoom)=>…, lenh: (ten)=>…});  // mở kết quả
     TimKiem.goi_y()   // gợi ý khi ô tìm còn trống
     TimKiem.nhom      // tên hiển thị của từng loại

   Quy ước "dich":
     url:<đường dẫn>          → chuyển trang
     dia:<lon>,<lat>,<zoom>  → bay tới điểm trên địa cầu (ngoài trang địa cầu thì mở index.html#dia=…)
     lenh:<tên>              → bật tính năng trên địa cầu (ngoài trang địa cầu thì mở index.html#lenh=…)
*/
(function () {
  const base = (() => {
    const s = document.currentScript && document.currentScript.src;
    return s ? s.slice(0, s.lastIndexOf('/') + 1) : '';
  })();
  const NHOM = { trang: 'Trang và tính năng', cong_ty: 'Doanh nghiệp', lien_quan: 'Công ty liên quan', nguoi: 'Người trong hồ sơ', ma: 'Mã giá', quoc_gia: 'Quốc gia', thanh_pho: 'Thành phố' };
  const THUONG = { trang: 9, cong_ty: 12, lien_quan: 3, quoc_gia: 6, ma: 5, nguoi: 4, thanh_pho: 0 };
  const bo = s => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase().trim();
  let MUC = null, dangTai = null;

  async function tai() {
    if (MUC) return MUC;
    if (dangTai) return dangTai;
    dangTai = (async () => {
      const r = await fetch(base + 'data/tim-kiem.json', { cache: 'no-cache' });
      if (!r.ok) throw new Error('Không tải được data/tim-kiem.json (' + r.status + ')');
      const d = await r.json();
      let coHoSo = null;
      try {
        const ds = await (await fetch(base + 'data/dn/danh-sach.json', { cache: 'no-cache' })).json();
        coHoSo = new Set(ds.cong_ty.filter(c => c.tep).map(c => c.ma));
      } catch (e) { /* không có danh sách thì dùng chỉ mục như đã dựng */ }
      MUC = d.muc.map(([loai, ten, phu, khoa, dich], i) => {
        // hồ sơ mới thêm sau khi dựng chỉ mục: chuyển đích sang trang hồ sơ
        if (coHoSo && loai === 'cong_ty' && /^url:bang-gia\.html\?ma=v:/.test(dich)) {
          const ma = dich.split('v:')[1];
          if (coHoSo.has(ma)) { dich = 'url:doanh-nghiep.html?ma=' + ma; phu = phu.replace(' · hồ sơ đang thu thập', ''); }
        }
        const keys = String(khoa || '').split('|').map(bo).filter(Boolean);
        return { i, loai, nhom: NHOM[loai] || loai, ten, phu, dich, _ten: bo(ten), _khoa: keys, _phu: bo(phu) };
      });
      return MUC;
    })();
    return dangTai;
  }

  function diem(m, q, toks) {
    let s = 0;
    if (m._khoa.includes(q)) s = 100;
    else if (m._ten === q) s = 95;
    else if (m._ten.startsWith(q)) s = 80;
    else if (m._khoa.some(k => k.startsWith(q))) s = 72;
    else if (m._ten.split(/[\s\-–·,()]+/).some(w => w.startsWith(q))) s = 65;
    else {
      const all = m._ten + ' ' + m._khoa.join(' ') + ' ' + m._phu;
      if (toks.length > 1 && toks.every(t => all.includes(t))) s = 50;
      else if (m._ten.includes(q) || m._khoa.some(k => k.includes(q))) s = 35;
      else if (q.length >= 3 && m._phu.includes(q)) s = 20;
    }
    if (!s) return 0;
    return s + (THUONG[m.loai] || 0) + (m.loai === 'cong_ty' && m.dich.startsWith('url:doanh-nghiep') ? 2 : 0) - Math.min(m.i, 2000) / 2000; // thứ tự trong chỉ mục: thành phố đông dân đứng trước
  }

  function tim(cau, { gioi_han = 8, loai = null } = {}) {
    if (!MUC) return [];
    const q = bo(cau);
    if (!q) return goi_y();
    const toks = q.split(/\s+/).filter(Boolean);
    const kq = [];
    for (const m of MUC) {
      if (loai && m.loai !== loai) continue;
      const d = diem(m, q, toks);
      if (d) kq.push({ ...m, diem: d });
    }
    kq.sort((a, b) => b.diem - a.diem);
    return kq.slice(0, gioi_han).map(({ _ten, _khoa, _phu, i, ...x }) => x);
  }

  function goi_y() {
    if (!MUC) return [];
    const pick = (loai, n) => MUC.filter(m => m.loai === loai).slice(0, n);
    return [...pick('trang', 3), ...MUC.filter(m => m.loai === 'cong_ty' && m.dich.startsWith('url:doanh-nghiep')).slice(0, 4), ...MUC.filter(m => m.ten === 'VN-Index' || m.ten === 'Việt Nam')]
      .map(({ _ten, _khoa, _phu, i, ...x }) => ({ ...x, diem: 0 }));
  }

  function mo(kq, xu_ly = {}) {
    if (!kq) return;
    const [kieu, ...r] = kq.dich.split(':');
    const gt = r.join(':');
    if (kieu === 'url') { location.href = base + gt; return; }
    if (kieu === 'dia') {
      const [lon, lat, z] = gt.split(',').map(Number);
      if (xu_ly.dia) return xu_ly.dia(lon, lat, z, kq);
      location.href = base + 'index.html#dia=' + gt;
      return;
    }
    if (kieu === 'lenh') {
      if (xu_ly.lenh) return xu_ly.lenh(gt, kq);
      location.href = base + 'index.html#lenh=' + gt;
    }
  }

  window.TimKiem = { tai, tim, goi_y, mo, nhom: NHOM, bo_dau: bo };
})();
