/* Sở thích đọc của người dùng: vĩ mô hay vi mô.
   Chỉ lưu trong trình duyệt của người dùng (localStorage, khóa "cv.so-thich"). Không gửi đi đâu, không có máy chủ.
   Mỗi lượt xem/bấm ghi một dòng [giây, hướng, nhóm, trọng số]. Điểm giảm một nửa sau 14 ngày.
   hướng: "vimo" = vĩ mô (địa cầu, lịch sử, tin cơ quan, số liệu nước), "vimc" = vi mô (hồ sơ doanh nghiệp, bảng giá).
   API: CVSoThich.ghi(huong, nhom, w), .diem(), .goiY(), .xoa(), .tat(bool), .dangTat()
   Sự kiện "cv:so-thich" bắn ra mỗi khi dữ liệu đổi. */
(function(){
 const K='cv.so-thich',KT='cv.so-thich.tat',MAX=400,NUA=14*86400,NGUONG=8,TROI=0.6;
 const doc=()=>{try{const v=JSON.parse(localStorage.getItem(K)||'[]');return Array.isArray(v)?v:[]}catch(e){return []}};
 const dangTat=()=>{try{return localStorage.getItem(KT)==='1'}catch(e){return false}};
 const bao=()=>{try{window.dispatchEvent(new Event('cv:so-thich'))}catch(e){}};
 let cuoi='';
 function ghi(huong,nhom,w){
  if(dangTat()||(huong!=='vimo'&&huong!=='vimc'))return;
  const now=Math.floor(Date.now()/1e3),khoa=huong+'|'+(nhom||'');
  if(khoa===cuoi.split('@')[0]&&now-(+cuoi.split('@')[1]||0)<5)return; // bỏ bấm lặp trong 5 giây
  cuoi=khoa+'@'+now;
  const L=doc();L.push([now,huong,String(nhom||'').slice(0,24),+(w||1)]);
  try{localStorage.setItem(K,JSON.stringify(L.slice(-MAX)))}catch(e){}
  bao();
 }
 function diem(){
  const now=Date.now()/1e3,o={vimo:0,vimc:0,nhom:{vimo:{},vimc:{}},luot:0};
  for(const [t,h,n,w] of doc()){if(!o.nhom[h])continue;const d=w*Math.pow(.5,Math.max(0,now-t)/NUA);o[h]+=d;o.luot+=d;if(n)o.nhom[h][n]=(o.nhom[h][n]||0)+d}
  return o;
 }
 /* goiY(): {huong:'vimo'|'vimc'|null, ty_le: phần vĩ mô 0..1, nhom: nhóm vĩ mô xếp theo điểm, ma: mã doanh nghiệp xếp theo điểm, du: đủ dữ liệu chưa} */
 function goiY(){
  const d=diem(),tong=d.vimo+d.vimc,du=d.luot>=NGUONG,ty=tong?d.vimo/tong:.5;
  const xep=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]).map(x=>x[0]);
  return {huong:!du?null:ty>=TROI?'vimo':1-ty>=TROI?'vimc':null,ty_le:ty,nhom:xep(d.nhom.vimo),ma:xep(d.nhom.vimc).filter(m=>/^[A-Z0-9]{3,5}$/.test(m)),du};
 }
 function xoa(){try{localStorage.removeItem(K)}catch(e){}bao()}
 function tat(on){try{on?localStorage.setItem(KT,'1'):localStorage.removeItem(KT)}catch(e){}if(on)xoa();else bao()}
 window.CVSoThich={ghi,diem,goiY,xoa,tat,dangTat};
 const EN={dict:{'Đang tắt. Không ghi gì.':'Off. Nothing is recorded.','Chưa có dữ liệu.':'No data yet.','Bảng giá':'Price board','Tất cả hồ sơ':'All profiles',
  'Xóa dữ liệu sở thích':'Clear reading-preference data','Không ghi sở thích đọc':'Do not record reading preferences','Sở thích đọc trên máy này:':'Reading preferences on this device:',
  'Gợi ý theo sở thích đọc':'Suggestions based on what you read',
  'Trang ghi lại bạn hay xem phần vĩ mô (địa cầu, lịch sử, tin của các cơ quan, số liệu từng nước) hay phần vi mô (hồ sơ doanh nghiệp, bảng giá), rồi xếp tin và gợi ý nội dung theo đó. Cần khoảng 8 lượt xem trở lên và một phía chiếm từ 60% mới bắt đầu gợi ý.':'The site records whether you mostly read the macro sections (globe, history, official releases, country data) or the micro sections (company profiles, price board), and orders news and suggestions accordingly. Suggestions start after about 8 views, once one side reaches 60%.',
  'Dữ liệu chỉ nằm trong trình duyệt trên máy này (localStorage, khóa':'The data stays only in the browser on this device (localStorage, key',
  '). Không gửi lên máy chủ nào, không có tài khoản, không dùng cookie.':'). Nothing is sent to any server; no account, no cookies.',
  'Mỗi lượt chỉ lưu thời điểm, loại (vĩ mô hoặc vi mô), nhóm tin hoặc mã doanh nghiệp. Lượt cũ giảm một nửa sau 14 ngày; giữ tối đa 400 lượt.':'Each view stores only the time, the type (macro or micro) and the news group or ticker. Older views count half after 14 days; at most 400 are kept.',
  'Gợi ý chỉ là thứ tự hiển thị, không phải khuyến nghị đầu tư.':'Suggestions only change the display order; they are not investment advice.'},
  pat:[['^Tiêu đề gốc: (.+)$','Original title: $1'],['^(\\d+)% vĩ mô, (\\d+)% vi mô( \\(chưa đủ để gợi ý\\))?\\.$','$1% macro, $2% micro$3.'],[' \\(chưa đủ để gợi ý\\)',' (not enough to suggest yet)'],
   ['^Dành cho bạn: tin xếp theo nhóm bạn hay đọc \\((.+)\\)\\.$','For you: news ordered by the groups you read most ($1).'],
   ['^Dành cho bạn: bạn hay xem doanh nghiệp\\.$','For you: you mostly read company profiles.'],['^Dành cho bạn: bạn hay xem doanh nghiệp\\. Hồ sơ bạn xem gần đây:$','For you: you mostly read company profiles. Recently viewed:']]};
 (function nap(){if(window.DVLang&&DVLang.addDict)DVLang.addDict(EN);else setTimeout(nap,50)})();

 /* Ghi tự động theo trang. Trang chủ ghi ở index.html (từng bảng); ở đây ghi các trang vi mô. */
 const p=location.pathname.split('/').pop()||'index.html';
 const ma=(new URLSearchParams(location.search).get('ma')||'').trim().toUpperCase();
 if(/^doanh-nghiep/.test(p))ghi('vimc',/^[A-Z0-9]{3,5}$/.test(ma)?ma:'danh-muc',ma?2:1);
 else if(/^bang-gia/.test(p))ghi('vimc','bang-gia',1);
 /* Bấm vào phần tử có data-st="vimo:nhom" hoặc "vimc:MA" thì ghi thêm. */
 document.addEventListener('click',e=>{const el=e.target.closest&&e.target.closest('[data-st]');if(!el)return;const [h,n]=el.dataset.st.split(':');ghi(h,n,2)},true);

 /* Nút trên trang Phương pháp: <button data-st-xoa>, <input type=checkbox data-st-tat>, <span data-st-tom> */
 function veNut(){
  const g=goiY(),d=diem();
  for(const s of document.querySelectorAll('[data-st-tom]'))s.textContent=dangTat()?'Đang tắt. Không ghi gì.':
   d.luot<.5?'Chưa có dữ liệu.':`${Math.round(g.ty_le*100)}% vĩ mô, ${100-Math.round(g.ty_le*100)}% vi mô${g.du?'':' (chưa đủ để gợi ý)'}.`;
  for(const c of document.querySelectorAll('[data-st-tat]'))c.checked=dangTat();
 }
 function gan(){
  for(const b of document.querySelectorAll('[data-st-xoa]'))b.onclick=()=>xoa();
  for(const c of document.querySelectorAll('[data-st-tat]'))c.onchange=()=>tat(c.checked);
  veNut();
 }
 window.addEventListener('cv:so-thich',veNut);
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',gan);else gan();
})();
