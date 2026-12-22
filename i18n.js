/* Bộ ngôn ngữ dùng chung VI / EN cho Dòng vốn thế giới (Issue #45) */
(function(){
 const KEY='dv_lang';
 const DICT={
  vi:{
   'brand.html':'Capveyn',
   'brand.sub':'Bên trong mọi dòng vốn',
   'nav.flows':'Dòng vốn',
   'nav.companies':'Doanh nghiệp',
   'nav.markets':'Bảng giá',
   'nav.history':'Lịch sử kinh tế',
   'nav.news':'Tin tức',
   'nav.methods':'Phương pháp',
   'nav.settings':'Cài đặt',
   'theme.toIvory':'☀ Sáng',
   'theme.toObsidian':'☾ Tối',
   'search.index':'Tìm doanh nghiệp, mã giá, quốc gia, thành phố…',
   'search.markets':'Tìm mã giá, doanh nghiệp, quốc gia, thành phố…',
   'search.company':'Tìm doanh nghiệp, mã giá, quốc gia…',
   'fs.enter':'Toàn màn hình',
   'fs.exit':'Thoát trình chiếu',
   'fbar.show':'Hiện bảng số liệu',
   'fbar.hide':'Thu gọn bảng',
   'fbar.analytics':'Phân tích ▾',
   'fbar.macro':'Tổng quan vĩ mô',
   'fbar.daily':'Thị trường hằng ngày',
   'fbar.world':'Kinh tế thế giới',
   'fbar.models':'Mô hình rủi ro',
   'set.title':'Cài đặt',
   'set.home':'Về Việt Nam',
   'set.spin':'Tự xoay',
   'set.fullTitle':'Chế độ trình bày đầy đủ',
   'set.fullDesc':'Hiện thêm biểu tượng công trình, thành phố, tên biển/núi, tọa độ con trỏ và gợi ý phóng to.',
   'set.clock':'Đồng hồ',
   'set.clock1':'Hiện giờ của',
   'set.clock2':'Thêm đồng hồ thứ hai',
   'set.light':'Ánh sáng địa cầu',
   'set.lightReal':'Theo mặt trời thật, đúng giờ này',
   'set.lightNight':'Luôn ban đêm',
   'set.lightDay':'Luôn ban ngày',
   'set.lightTry':'Xem thử ánh sáng lúc khác trong ngày',
   'set.lightNow':'Về giờ hiện tại',
   'set.base':'Ảnh nền',
   'set.baseNe':'Địa hình tự nhiên (rất chi tiết)',
   'set.baseSat':'Ảnh vệ tinh (4K)',
   'set.layers':'Lớp vẽ',
   'set.borders':'Biên giới quốc gia',
   'set.admin1':'Tỉnh, bang (phóng gần)',
   'set.coast':'Đường bờ biển',
   'set.rivers':'Sông lớn',
   'set.lakes':'Hồ lớn',
   'set.grid':'Kinh tuyến, vĩ tuyến',
   'set.labels':'Tên địa danh',
   'set.must':'Các thành phố lớn',
   'set.ico':'Biểu tượng công trình nổi tiếng',
   'set.hd':'Bản đồ chi tiết khi phóng gần',
   'set.st':'Đường phố, tên tòa nhà khi phóng sát',
   'set.move':'Đường bay, tàu biển khi phóng gần',
   'set.lights':'Đèn thành phố ban đêm',
   'set.clouds':'Mây (từ ảnh vệ tinh)',
   'set.atmo':'Quầng khí quyển',
   'set.anim':'Chuyển động trên địa cầu',
   'set.speed':'Tốc độ hạt dòng vốn',
   'set.lang':'Ngôn ngữ / Language',
   'set.tint':'Màu quốc gia khi xem lịch sử',
   'set.note':'Bấm hai lần để phóng tới. Kéo để xoay. Cuộn để phóng to. Hai ngón tay trên điện thoại. Nhấn F để trình chiếu toàn màn hình.',
   'dn.sec.map':'Bản đồ quan hệ',
   'dn.sec.ctrl':'Ai kiểm soát',
   'dn.sec.fin':'Tài chính',
   'dn.sec.debt':'Nợ và trái phiếu',
   'dn.sec.ev':'Dòng sự kiện',
   'dn.sec.risk':'Rủi ro',
   'dn.sec.gap':'Chưa công bố',
   'dn.sec.src':'Nguồn',
   'dn.h.map':'Bản đồ sở hữu và quan hệ',
   'dn.h.ctrl':'Ai thực sự kiểm soát',
   'dn.h.fin':'Tài chính hợp nhất',
   'dn.h.debt':'Nợ vay và trái phiếu',
   'dn.h.ev':'Dòng sự kiện',
   'dn.h.risk':'Những điểm rủi ro cần theo dõi',
   'dn.h.gap':'Những gì chưa công bố hoặc chưa đối chiếu',
   'dn.h.src':'Nguồn công bố',
   'dn.dir.title':'Danh mục doanh nghiệp niêm yết HOSE',
   'dn.dir.sub':'Bản đồ sở hữu, tài chính và nguồn công bố mở rộng dần từ VN30 ra toàn sàn HOSE.',
   'dn.dir.back':'← Danh mục toàn HOSE',
   'dn.dir.search':'Lọc nhanh mã, tên doanh nghiệp, ngành…',
   'dn.dir.all':'Tất cả',
   'dn.dir.ready':'Đầy đủ',
   'dn.dir.pending':'Đang thu thập',
   'dn.dir.allInd':'Mọi ngành',
   'dn.dir.colCode':'Mã',
   'dn.dir.colName':'Doanh nghiệp',
   'dn.dir.colInd':'Ngành',
   'dn.dir.colBasket':'Rổ',
   'dn.dir.colStatus':'Trạng thái',
   'pp.eyebrow':'Tài liệu chuyên môn · Minh bạch kiểm định',
   'pp.title':'Phương pháp và độ chính xác của ba mô hình',
   'pp.lede':'Trang này dành cho người dùng chuyên môn: mỗi mô hình làm gì, học từ số nào, chấm ngoài mẫu ra sao, và nên tin đến mức nào. Số liệu lấy từ data/model_risk.json (cập nhật 18/12/2026). Đây không phải khuyến nghị đầu tư.',
   'pp.quick':'Kết luận nhanh',
   'pp.m1':'Mô hình 1: Vòng quay rủi ro toàn cầu',
   'pp.m2':'Mô hình 2: Áp lực lên Việt Nam khi có cú sốc ngoài',
   'pp.m3':'Mô hình 3: Dự báo tuần tới của VN-Index',
   'pp.gap':'Còn thiếu',
   'pp.openModel':'Mở Mô hình rủi ro trên địa cầu →',
   'pp.backFlows':'Quay về Dòng vốn',
   'pp.viewMd':'Xem bản Markdown gốc'
  },
  en:{
   'brand.html':'Capveyn',
   'brand.sub':'Inside every flow',
   'nav.flows':'Capital Flows',
   'nav.companies':'Companies',
   'nav.markets':'Markets',
   'nav.history':'History',
   'nav.news':'News',
   'nav.methods':'Methodology',
   'nav.settings':'Settings',
   'theme.toIvory':'☀ Light',
   'theme.toObsidian':'☾ Dark',
   'search.index':'Search companies, tickers, countries, cities…',
   'search.markets':'Search tickers, companies, countries, cities…',
   'search.company':'Search companies, tickers, countries…',
   'fs.enter':'Fullscreen',
   'fs.exit':'Exit Presentation',
   'fbar.show':'Show Data Table',
   'fbar.hide':'Hide Table',
   'fbar.analytics':'Analytics ▾',
   'fbar.macro':'Macro Overview',
   'fbar.daily':'Daily Markets',
   'fbar.world':'World Economy',
   'fbar.models':'Risk Models',
   'set.title':'Settings',
   'set.home':'Focus Vietnam',
   'set.spin':'Auto-Rotate',
   'set.fullTitle':'Full Presentation Mode',
   'set.fullDesc':'Show landmark icons, cities, seas/peaks, cursor coordinates, and zoom hints.',
   'set.clock':'World Clocks',
   'set.clock1':'Primary timezone',
   'set.clock2':'Secondary clock',
   'set.light':'Globe Lighting',
   'set.lightReal':'Real-time sunlight',
   'set.lightNight':'Always night',
   'set.lightDay':'Always daylight',
   'set.lightTry':'Preview lighting at another hour',
   'set.lightNow':'Reset to current time',
   'set.base':'Base Map',
   'set.baseNe':'Natural Earth relief (detailed)',
   'set.baseSat':'Satellite imagery (4K)',
   'set.layers':'Map Layers',
   'set.borders':'Country borders',
   'set.admin1':'Provinces / states (zoomed in)',
   'set.coast':'Coastlines',
   'set.rivers':'Major rivers',
   'set.lakes':'Major lakes',
   'set.grid':'Latitude & longitude grid',
   'set.labels':'Place labels',
   'set.must':'Major cities',
   'set.ico':'Landmark icons',
   'set.hd':'High-res tiles when zoomed in',
   'set.st':'Streets & buildings at close zoom',
   'set.move':'Flight & shipping routes',
   'set.lights':'Nighttime city lights',
   'set.clouds':'Cloud cover (satellite)',
   'set.atmo':'Atmosphere glow',
   'set.anim':'Globe animations',
   'set.speed':'Capital flow particle speed',
   'set.lang':'Language / Ngôn ngữ',
   'set.tint':'Country shading in History mode',
   'set.note':'Double-click to zoom in. Drag to rotate. Scroll to zoom. Pinch on mobile. Press F for presentation mode.',
   'dn.sec.map':'Ownership Map',
   'dn.sec.ctrl':'Control',
   'dn.sec.fin':'Financials',
   'dn.sec.debt':'Debt & Bonds',
   'dn.sec.ev':'Timeline',
   'dn.sec.risk':'Risks',
   'dn.sec.gap':'Undisclosed',
   'dn.sec.src':'Sources',
   'dn.h.map':'Ownership & Relationship Map',
   'dn.h.ctrl':'Who Holds Effective Control',
   'dn.h.fin':'Consolidated Financials',
   'dn.h.debt':'Debt & Corporate Bonds',
   'dn.h.ev':'Key Events Timeline',
   'dn.h.risk':'Key Risk Factors to Watch',
   'dn.h.gap':'Undisclosed or Unverified Items',
   'dn.h.src':'Primary Disclosures & Sources',
   'dn.dir.title':'HOSE Listed Companies Directory',
   'dn.dir.sub':'Ownership maps, consolidated financials, and primary disclosures expanding from VN30 across HOSE.',
   'dn.dir.back':'← All HOSE Companies',
   'dn.dir.search':'Filter by ticker, company name, or sector…',
   'dn.dir.all':'All',
   'dn.dir.ready':'Complete',
   'dn.dir.pending':'In Progress',
   'dn.dir.allInd':'All sectors',
   'dn.dir.colCode':'Ticker',
   'dn.dir.colName':'Company',
   'dn.dir.colInd':'Sector',
   'dn.dir.colBasket':'Index',
   'dn.dir.colStatus':'Profile',
   'pp.eyebrow':'Technical Documentation · Out-of-Sample Audit',
   'pp.title':'Methodology & Accuracy of the Three Quantitative Models',
   'pp.lede':'For institutional & technical readers: what each model estimates, input series, out-of-sample accuracy, and how much weight to give it. Figures from data/model_risk.json (updated 18 Dec 2026). Informational only — not investment advice.',
   'pp.quick':'Executive Summary',
   'pp.m1':'Model 1: Global Risk Cycle',
   'pp.m2':'Model 2: External Shock Pressure on Vietnam',
   'pp.m3':'Model 3: Next-Week VN-Index Direction',
   'pp.gap':'Remaining Gaps',
   'pp.openModel':'Open Risk Models on 3D Globe →',
   'pp.backFlows':'Back to Capital Flows',
   'pp.viewMd':'View Raw Markdown'
  }
 };

 function readLang(){
  try{
   const q=new URLSearchParams(location.search).get('lang');
   if(q==='en'||q==='vi'){localStorage.setItem(KEY,q);return q}
   const s=localStorage.getItem(KEY);
   if(s==='en'||s==='vi')return s;
   const opt=JSON.parse(localStorage.getItem('globe.opt')||'null');
   if(opt&&(opt.lang==='en'||opt.lang==='vi'))return opt.lang;
  }catch(e){}
  return 'vi';
 }
 let cur=readLang();
 document.documentElement.lang=cur;

 function t(k,fb){
  return (DICT[cur]&&DICT[cur][k])||(DICT.vi&&DICT.vi[k])||fb||k;
 }
 function applyDom(root=document){
  document.documentElement.lang=cur;
  for(const el of root.querySelectorAll('[data-i18n]')){
   const v=t(el.dataset.i18n);if(v!=null)el.textContent=v;
  }
  for(const el of root.querySelectorAll('[data-i18n-html]')){
   const v=t(el.dataset.i18nHtml);if(v!=null)el.innerHTML=v;
  }
  for(const el of root.querySelectorAll('[data-i18n-ph]')){
   const v=t(el.dataset.i18nPh);if(v!=null)el.setAttribute('placeholder',v);
  }
  for(const el of root.querySelectorAll('[data-i18n-aria]')){
   const v=t(el.dataset.i18nAria);if(v!=null)el.setAttribute('aria-label',v);
  }
  for(const b of root.querySelectorAll('#lang-btn,[data-lang-tog]')){
   b.setAttribute('aria-pressed',String(cur==='en'));
   b.innerHTML=cur==='en'?'<span>VI</span> · <b>EN</b>':'<b>VI</b> · <span>EN</span>';
   b.title=cur==='en'?'Switch to Vietnamese (Tiếng Việt)':'Switch to English';
  }
 }

 /* ===== Bộ dịch nội dung (EN) =====
  Dịch mọi chữ tiếng Việt còn lại trên trang khi ở chế độ EN, kể cả phần do JS vẽ ra sau:
  1) tra nguyên câu trong từ điển (i18n/en.json + các gói dữ liệu),
  2) áp mẫu regex (ngày tháng, đơn vị, cụm lặp),
  3) tách theo dấu phân cách (" · ", " — ", ": ", "; ") rồi tra từng đoạn.
  Giữ bản gốc để chuyển lại VI không cần tải lại trang. Chuỗi chưa có bản dịch ghi vào DVLang.missing. */
 const VI_RE=/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹàáèéìíòóùúýãĩõũ]/i;
 const CVC=new Map();
 const VN_ONLY=/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i;
 // Tên riêng nước ngoài có dấu (San José, São Paulo, Timișoara) giữ nguyên, không coi là thiếu bản dịch
 const isName=x=>!VN_ONLY.test(x)&&(/[șțçñüöäøåłćęńśźżčřšžőű]/i.test(x)||(x.match(/(^|[\s(])\p{Lu}/gu)||[]).length>=2);
 const EN={}; const PAT=[]; const missing=new Set();
 const ORIG=new WeakMap(), SET=new WeakMap(), AORIG=new WeakMap();
 const ATTRS=['title','placeholder','aria-label','alt'];
 const SKIP=new Set(['SCRIPT','STYLE','TEXTAREA','NOSCRIPT','CODE','PRE']);
 const PACKS=['i18n/en.json','i18n/en-dong-von.json'];           // tải ngay khi vào EN
 const LAZY=['i18n/en-du-lieu.json','i18n/en-dia-danh.json']; // tải khi gặp chuỗi chưa có
 let lazyState=0, loading=null, busy=false;
 const norm=s=>s.replace(/\s+/g,' ').trim();
 const numConv=v=>v.replace(/\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+/g,m=>m.replace(/\./g,'\u0001').replace(/,/g,'.').replace(/\u0001/g,','));
 const KEPT=new Set(["Côte d'Ivoire",'São Tomé and Príncipe','Curaçao','Réunion','Türkiye','Union Générale','Đổi Mới','Shōwa','pengő','Atlântico']), NAME_RE=/^\p{Lu}\p{L}*(?: \p{Lu}\p{L}*){0,4}$/u;
 function mkRep(rep){return function(){const g=[].slice.call(arguments,1,-2);return rep.replace(/\$(=?)(\d)/g,(_,raw,i)=>{const v=g[i-1]||'';if(raw)return v;if(!VI_RE.test(v))return numConv(v);const t=trCore(v);if((t==null||t===v)&&NAME_RE.test(v))KEPT.add(v);return t??v})}}
 function unName(x){for(const n of KEPT)if(x.includes(n))x=x.split(n).join('');return x}
 function addDict(o){if(!o)return;if(o.dict||o.pat||o.pat_dau){Object.assign(EN,o.dict||{});for(const[r,f]of(o.pat_dau||[]).slice().reverse())PAT.unshift([new RegExp(r,'gu'),mkRep(f),1]);for(const[r,f]of(o.pat||[]))PAT.push([new RegExp(r,'gu'),mkRep(f)])}else Object.assign(EN,o);FORM=null;CVC.clear();if(cur==='en')sweep()}
 function addPat(re,rep){PAT.push([re,typeof rep==='string'?mkRep(rep):rep])}
 // dn.js (fmtNote) đổi số và kỳ sang kiểu Anh TRƯỚC khi chuỗi tới bộ dịch: "+3,5%; 5.000 tỷ, 9T/2026" -> "+3.5%; 5,000 tỷ, 9M/2026".
 // Từ điển giữ khóa gốc tiếng Việt, nên lập thêm chỉ mục theo dạng đã đổi. Giữ đúng các phép thay của fmtKy + fmtNumStr trong dn.js.
 const dnForm=s=>s.replace(/\b(\d+)T\s*NĐ\s*(\d{2}-\d{2})\b/g,'$1M FY$2').replace(/\b(\d+)T\s*NĐ\b/g,'$1M FY').replace(/\bNĐ\s*(\d{2}-\d{2})\b/g,'FY$1').replace(/\bNĐ\b/g,'FY')
  .replace(/\b(\d+)T\/(\d{4})\b/g,'$1M/$2').replace(/\b(\d+)T\b/g,'$1M').replace(/\bNăm\s+(\d{4})\b/gi,'FY $1')
  .replace(/(\d)\.(\d{3})(?=\.\d{3}|\b|[^\d])/g,'$1,$2').replace(/(\d)\.(\d{3})(?=\.\d{3}|\b|[^\d])/g,'$1,$2').replace(/(\d),(\d{1,2})(%|\s*lần|\b)/g,'$1.$2$3');
 let FORM=null;
 function look(k){const e=EN[k];if(e!=null)return e;if(!/\d/.test(k))return null;
  if(!FORM){FORM=new Map();for(const kk in EN)if(/\d/.test(kk)){const f=dnForm(kk);if(f!==kk&&!FORM.has(f))FORM.set(f,EN[kk]);if(/^= /.test(f))FORM.set(f.slice(2),EN[kk].replace(/^=\s*/,''))}}
  const f=FORM.get(k);return f!=null?f:null}
 const SEPS=[' · ',' — ',' – ',' → ',' ← ','; ',': ',' | ',' / ',' = ',', ',' và '];
 function trCore(k,d=0){
  if(d>6)return null;
  let e=look(k); if(e!=null)return e;
  if(isName(k))return k;
  if(KEPT.size&&!VI_RE.test(unName(k)))return k;   // chỉ còn dấu trong tên riêng đã biết (Côte d'Ivoire…)
  if(k.length>4&&k.endsWith('…')){const pre=k.slice(0,-1);for(const kk in EN)if(kk.startsWith(pre)){const v=EN[kk];return v.length>pre.length+2?v.slice(0,pre.length+2).trimEnd()+'…':v}}
  const m=k.match(/^(.*?)([.:;,!?…]+)$/); if(m&&m[1]){e=look(m[1]);if(e!=null)return e+m[2]}
  let x=k; for(const[re,f,dau]of PAT){re.lastIndex=0;const x0=x;x=x.replace(re,f);if(dau&&x!==x0&&!VI_RE.test(x))break}   // mẫu pat_dau dịch xong cả câu thì dừng, để mẫu chung không đổi số lần nữa
  if(!VI_RE.test(x)||(x!==k&&!VN_ONLY.test(unName(x))))return x;
  if(x!==k){e=look(x); if(e!=null)return e}
  for(const y of (x===k?[k]:[k,x])){const pm=y.match(/^(.*\S)\s*\(([^()]*)\)([.:;,]?)$/)||y.match(/^([^()]*\S)\s*\(([^()]*\([^()]*\)[^()]*)\)([.:;,]?)$/);   // "X (Y)", "X (Y (Z))"
  if(pm){const a=VI_RE.test(pm[1])?trCore(pm[1],d+1):pm[1],b=VI_RE.test(pm[2])?trCore(pm[2],d+1):numConv(pm[2]);if(a!=null&&b!=null)return a+' ('+b+')'+pm[3]}}
  if(m&&m[1]){const t2=trCore(m[1],d+1);if(t2!=null)return t2+m[2]}
  for(const y of (x===k?[k]:[k,x]))for(const sep of SEPS){
   if(y.includes(sep)){const out=y.split(sep).map(p=>{const q=p.trim();if(!q)return p;if(!VI_RE.test(q))return p.replace(q,numConv(q));const t2=trCore(q,d+1);return t2==null?null:p.replace(q,t2)});if(out.every(v=>v!=null))return out.join(sep===' và '?' and ':sep)}
  }
  const ss=k.split(/(?<=[.!?…"])\s+(?=[A-ZÀ-ỸĐ"(])/u);   // tách theo câu
  if(ss.length>1){const out=ss.map(q=>VI_RE.test(q)?trCore(q,d+1):numConv(q));if(out.every(v=>v!=null))return out.join(' ')}
  return null;
 }
 function trStr(s){
  const k=norm(s); if(!k||!VI_RE.test(k))return null;
  const e=trCore(k); if(e==null){missing.add(k);if(!lazyState)loadLazy();return null}
  const lead=s.match(/^\s*/)[0], tail=s.match(/\s*$/)[0]; return lead+e+tail;
 }
 function doText(n){
  const v=n.nodeValue;
  if(SET.get(n)!==v){ORIG.set(n,v)}               // JS đã ghi nội dung mới -> đó là bản gốc mới
  const o=ORIG.get(n); if(o==null)return;
  if(cur==='en'){const t2=trStr(o); const nv=t2==null?o:t2; if(nv!==v){n.nodeValue=nv} SET.set(n,nv)}
  else if(v!==o){n.nodeValue=o;SET.set(n,o)}
 }
 function doAttrs(el){
  let rec=AORIG.get(el);
  for(const a of ATTRS){const v=el.getAttribute(a);if(v==null)continue;
   if(!rec){rec={};AORIG.set(el,rec)}
   if(!rec[a]||(rec[a].set!==v))rec[a]={o:v,set:v};
   const o=rec[a].o;
   if(cur==='en'){const t2=trStr(o);const nv=t2==null?o:t2;if(nv!==v)el.setAttribute(a,nv);rec[a].set=nv}
   else if(v!==o){el.setAttribute(a,o);rec[a].set=o}}
 }
 function walk(root){
  if(!root)return;
  if(root.nodeType===3){const p=root.parentElement;if(p&&!SKIP.has(p.tagName)&&!p.closest('[data-no-tr]'))doText(root);return}
  if(root.nodeType!==1&&root.nodeType!==9&&root.nodeType!==11)return;
  if(root.nodeType===1){if(SKIP.has(root.tagName)||root.hasAttribute('data-no-tr'))return;doAttrs(root)}
  const w=document.createTreeWalker(root,NodeFilter.SHOW_ELEMENT|NodeFilter.SHOW_TEXT,{acceptNode:n=>{
   if(n.nodeType===1)return(SKIP.has(n.tagName)||n.hasAttribute('data-no-tr'))?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;
   return NodeFilter.FILTER_ACCEPT}});
  let n;while(n=w.nextNode()){if(n.nodeType===3)doText(n);else doAttrs(n)}
 }
 function sweep(){if(!document.body)return;busy=true;try{walk(document.body);const tt=document.title;if(cur==='en'&&VI_RE.test(tt)){const t2=trStr(tt);if(t2)document.title=t2}}finally{busy=false}}
 let q=new Set(),qT=0;
 function flush(){qT=0;busy=true;try{for(const n of q)if(n.isConnected)walk(n)}finally{busy=false;q.clear()}}
 const mo=new MutationObserver(ms=>{if(busy)return;for(const m of ms){
  if(m.type==='characterData')q.add(m.target);
  else if(m.type==='attributes')q.add(m.target);
  else for(const n of m.addedNodes)q.add(n)}
  if(q.size&&!qT)qT=requestAnimationFrame(flush)});
 function getJ(u){return fetch(u,{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null)}
 function loadPacks(){if(loading)return loading;loading=Promise.all(PACKS.map(getJ)).then(a=>{a.forEach(addDict)});return loading}
 function loadLazy(){lazyState=1;Promise.all(LAZY.map(getJ)).then(a=>{a.forEach(addDict);lazyState=2;if(cur==='en'){missing.clear();sweep()}})}

 /* Gói dịch đi kèm dữ liệu: khi trang tải data/X.json (trong danh sách dưới), ở chế độ EN tự tải data/X.en.json
    (do script dựng dữ liệu ghi ra, dạng {"dict":{vi:en}}). Người dùng tiếng Việt không tải thêm gì. */
 const SIB_RE=/(?:^|\/)(?:data|live)\/(?:ket-luan|phuong-phap|von-ngoai|countries|dn\/[\w-]+|von-ngoai\/[\w-]+)\.json(?:\?|$)/;
 const sibSeen=new Set(), sibDone=new Set();
 const ofetch=window.fetch?window.fetch.bind(window):null;
 function sibUrl(b){const m=b.match(/^(.*?)(?:data|live)\/dn\/([\w-]+\.json)$/);return m?m[1]+'i18n/dn/'+m[2]:b.replace(/\.json$/,'.en.json')}
 function sibLoad(base){if(sibDone.has(base)||!ofetch)return;sibDone.add(base);const u=sibUrl(base);if(/i18n\/dn\/[\w-]+\.json$/.test(u)&&!/_chung/.test(u))sibLoad(u.replace(/[\w-]+\.json$/,'_chung.json'));ofetch(/_chung\.json$/.test(base)?base:u,{cache:'no-cache'}).then(r=>r.ok?r.json():null).then(j=>{if(j)addDict(j)}).catch(()=>{})}
 if(ofetch)window.fetch=function(u,o){try{const s=typeof u==='string'?u:(u&&u.url)||'';if(SIB_RE.test(s)&&!/\.en\.json/.test(s)){const base=s.split('?')[0];sibSeen.add(base);if(cur==='en')sibLoad(base)}}catch(e){}return ofetch(u,o)};

 // chữ vẽ lên canvas (ảnh chia sẻ, nhãn) không nằm trong DOM: dịch ngay lúc vẽ
 if(window.CanvasRenderingContext2D){for(const fn of ['fillText','strokeText']){const o=CanvasRenderingContext2D.prototype[fn];CanvasRenderingContext2D.prototype[fn]=function(t,...a){if(cur==='en'&&typeof t==='string'&&(VI_RE.test(t)||/\d[.,]\d/.test(t))){let r=CVC.get(t);if(r===undefined){r=VI_RE.test(t)?trCore(t.replace(/\s+/g,' ').trim()):null;if(r==null)r=VI_RE.test(t)||/[a-z]{3,}/i.test(t)?t:numConv(t);if(CVC.size>5000)CVC.clear();CVC.set(t,r)}t=r}return o.call(this,t,...a)}}}
 function startTr(){
  if(cur==='en'){loadPacks().then(sweep);for(const b of sibSeen)sibLoad(b);sweep()}
  else sweep();
  if(!startTr.on&&document.body){mo.observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATTRS});startTr.on=1}
 }

 function set(lang){
  const next=lang==='en'?'en':'vi';
  cur=next;
  try{
   localStorage.setItem(KEY,next);
   const raw=localStorage.getItem('globe.opt');
   if(raw){const o=JSON.parse(raw);o.lang=next;localStorage.setItem('globe.opt',JSON.stringify(o))}
  }catch(e){}
  applyDom();
  window.dispatchEvent(new CustomEvent('dv:lang',{detail:{lang:next}}));
  startTr();
 }
 function toggle(){set(cur==='en'?'vi':'en')}

 window.DVLang={get:()=>cur,isEn:()=>cur==='en',t,set,toggle,applyDom,addDict,addPat,tr:s=>{const r=trStr(s);return r==null?s:r},missing,sweep,ready:()=>loading||Promise.resolve()};
 document.addEventListener('DOMContentLoaded',()=>{
  applyDom();
  for(const b of document.querySelectorAll('#lang-btn,[data-lang-tog]'))b.addEventListener('click',toggle);
  startTr();
 });
})();
/* Nạp so-thich.js (sở thích đọc vĩ mô / vi mô, chỉ lưu trên máy người dùng) cho mọi trang có i18n.js,
   để không phải sửa thẻ <script> của từng trang. */
(function(){if(window.CVSoThich||document.querySelector('script[src$="so-thich.js"]'))return;const me=document.currentScript,s=document.createElement('script');s.src=(me&&me.src?me.src.replace(/i18n\.js(\?.*)?$/,''):'')+'so-thich.js';s.defer=true;document.head.appendChild(s)})();
