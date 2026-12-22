// Quét chế độ tiếng Anh bằng Playwright: mở từng trang với ?lang=en, đợi trang vẽ xong,
// rồi đọc DVLang.missing (các chuỗi tiếng Việt chưa dịch được). Còn chuỗi sót hoặc lỗi JavaScript thì thoát mã 1.
// Chạy: python3 -m http.server 8765 & node tools/i18n/quet_en.js [http://localhost:8765]
// Trang quét: index, danh mục doanh nghiệp, phuong-phap và mọi hồ sơ có "tep" trong data/dn/danh-sach.json.
// Không quét bang-gia.html (giá trực tiếp từ nguồn ngoài, kết quả đổi theo phiên).
// Ngoại lệ đã biết: tools/i18n/quet_en_bo_qua.txt, mỗi dòng một chuỗi (dòng bắt đầu bằng # là ghi chú).
// Giới hạn: chỉ thấy phần đang hiện khi tải trang; các bảng phải bấm mới mở (Lịch sử, Tin tức...) không được quét.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const GOC=process.argv[2]||'http://localhost:8765';const CHO=+(process.env.CHO||7000);const SONG_SONG=+(process.env.SONG_SONG||4);
const root=path.join(__dirname,'..','..');
const ds=JSON.parse(fs.readFileSync(path.join(root,'data/dn/danh-sach.json'),'utf8'));
const trang=['index.html','doanh-nghiep.html','phuong-phap.html',...(ds.cong_ty||[]).filter(c=>c.tep).map(c=>'doanh-nghiep.html?ma='+encodeURIComponent(c.ma))]
 .map(u=>u+(u.includes('?')?'&':'?')+'lang=en');
const boQuaTep=path.join(__dirname,'quet_en_bo_qua.txt');
const boQua=new Set(fs.existsSync(boQuaTep)?fs.readFileSync(boQuaTep,'utf8').split('\n').map(s=>s.trim()).filter(s=>s&&!s.startsWith('#')):[]);
(async()=>{
 const b=await chromium.launch();const kq={};let i=0;
 async function tho(){for(;;){const u=trang[i++];if(!u)return;const p=await b.newPage({viewport:{width:1440,height:900}});const loi=[];
  p.on('pageerror',e=>loi.push(e.message));
  try{await p.goto(GOC+'/'+u,{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(CHO);
   const m=await p.evaluate(async()=>{if(!window.DVLang)return ['(không có DVLang)'];DVLang.missing.clear();DVLang.sweep();await new Promise(r=>setTimeout(r,1500));DVLang.missing.clear();DVLang.sweep();return [...DVLang.missing]});
   kq[u]={sot:m.filter(s=>!boQua.has(s)),loi};
  }catch(e){kq[u]={sot:[],loi:['Không mở được trang: '+e.message]}}
  await p.close()}}
 await Promise.all(Array.from({length:SONG_SONG},tho));await b.close();
 let hong=0;
 for(const u of trang){const r=kq[u];const n=r.sot.length+r.loi.length;console.log((n?'✗ ':'✓ ')+u+(n?`: ${r.sot.length} chuỗi sót, ${r.loi.length} lỗi JS`:''));
  for(const s of r.sot.slice(0,30))console.log('    sót: '+s);for(const s of r.loi.slice(0,5))console.log('    lỗi: '+s);if(n)hong++}
 console.log(`\n${trang.length} trang, ${hong} trang có vấn đề.`);
 if(hong){console.log('::error::Chế độ tiếng Anh còn chuỗi tiếng Việt hoặc lỗi JavaScript. Thêm bản dịch vào tools/i18n/ (ui.tsv, mau.py, dn/<tệp>.tsv...) rồi chạy python3 tools/i18n/dung.py. Chuỗi không thể dịch (tên riêng) thì ghi vào tools/i18n/quet_en_bo_qua.txt.');process.exit(1)}
})();
