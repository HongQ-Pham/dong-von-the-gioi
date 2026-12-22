/* Bản đồ doanh nghiệp — khuôn chung. Đọc data/dn/danh-sach.json và data/dn/<ma>.json */
(async function(){
const $=s=>document.querySelector(s);
const isEn=()=>!!(window.DVLang&&DVLang.isEn());
const nfVi=new Intl.NumberFormat('vi-VN',{maximumFractionDigits:2});
const nfEn=new Intl.NumberFormat('en-US',{maximumFractionDigits:2});
const nf={format:v=>(isEn()?nfEn:nfVi).format(v)};
const fmt=(v,d)=>v==null?'—':(isEn()?nfEn:nfVi).format(d!=null?+v.toFixed(d):v);
const fmtKy=s=>{
 if(!s||!isEn())return String(s??'');
 return String(s)
  .replace(/\b(\d+)T\s*NĐ\s*(\d{2}-\d{2})\b/g,'$1M FY$2')
  .replace(/\b(\d+)T\s*NĐ\b/g,'$1M FY')
  .replace(/\bNĐ\s*(\d{2}-\d{2})\b/g,'FY$1')
  .replace(/\bNĐ\b/g,'FY')
  .replace(/\b(\d+)T\/(\d{4})\b/g,'$1M/$2')
  .replace(/\b(\d+)T\b/g,'$1M')
  .replace(/\bNăm\s+(\d{4})\b/gi,'FY $1');
};
const fmtNumStr=s=>{
 if(!s||!isEn())return String(s??'');
 return String(s)
  .replace(/(\d)\.(\d{3})(?=\.\d{3}|\b|[^\d])/g,'$1,$2')
  .replace(/(\d)\.(\d{3})(?=\.\d{3}|\b|[^\d])/g,'$1,$2')
  .replace(/(\d),(\d{1,2})(%|\s*lần|\b)/g,'$1.$2$3');
};
const fmtNote=s=>{
 if(!s||!isEn())return String(s??'');
 const str=String(s);
 return fmtNumStr(fmtKy(str));
};
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const hide=(sel,yes=true)=>{const el=typeof sel==='string'?$(sel):sel;if(el)el.classList.toggle('hide',yes)};
const getJ=async u=>{if(window.DN_INLINE&&window.DN_INLINE[u])return window.DN_INLINE[u];const r=await fetch(u,{cache:'no-cache'});if(!r.ok)throw new Error(r.status);return r.json()};

let META={},LIST=[],QUAL=null;
try{META=await getJ('data/dn/danh-sach.json');LIST=META.cong_ty||[]}catch(e){}
try{const rq=await fetch('data/chat-luong-dn.json',{cache:'no-cache'});if(rq.ok)QUAL=await rq.json()}catch(e){}
const normTxt=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
const fmtIso=s=>{if(!s||!/^\d{4}-\d{2}-\d{2}/.test(s))return '';const p=s.slice(0,10).split('-');return `${p[2]}/${p[1]}/${p[0]}`};
const isStale=s=>{if(!s)return false;const t=Date.parse(s);return Number.isFinite(t)&&(Date.now()-t)>365*86400e3};
const covHave=QUAL?.do_phu?.co_ho_so??LIST.filter(c=>c.tep).length;
const covTotal=QUAL?.do_phu?.tong??LIST.length;
const covPct=covTotal?Math.round(covHave*100/covTotal):0;

const rawMa=(new URLSearchParams(location.search).get('ma')||'').trim().toUpperCase();
if(!rawMa&&$('#dir-view')){
 hide('#prof-view',true);hide('#secnav',true);hide('#dir-view',false);
 let stF='all',roF='all',indF='all';
 const ros=[...new Set(LIST.map(c=>c.ro).filter(Boolean))];
 const inds=[...new Set(LIST.map(c=>c.nganh).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'vi'));
 const hasNoInd=LIST.some(c=>!c.nganh);
 const renderCov=()=>{
  const en=isEn();
  document.title=en?'HOSE Listed Companies Directory — Capveyn':'Danh mục doanh nghiệp niêm yết HOSE — Capveyn';
  if($('#dir-cov-lbl'))$('#dir-cov-lbl').textContent=en?'Profile coverage':'Độ phủ hồ sơ';
  if($('#dir-cov-num'))$('#dir-cov-num').textContent=en?`${covHave}/${covTotal} profiles (${covPct}%)`:`Đã có ${covHave}/${covTotal} hồ sơ (${covPct}%)`;
  if($('#dir-cov-fill'))$('#dir-cov-fill').style.width=covPct+'%';
  if($('#dir-cov-sub'))$('#dir-cov-sub').textContent=en?`Updated ${fmtIso(META.cap_nhat)||META.cap_nhat||''} · Expanding daily across HOSE`:`Cập nhật ${fmtIso(META.cap_nhat)||META.cap_nhat||''} · Bổ sung hồ sơ mới hằng ngày`;
  const roWrap=$('#dir-ro');
  if(roWrap){
   roWrap.innerHTML=[['all',en?'All indices':'Mọi rổ'],...ros.map(r=>[r,r==='VN30'?'VN30':(en?'Top 100 HOSE':'Top 100 HOSE')])].map(([v,lbl])=>`<button type="button" data-ro="${esc(v)}" aria-pressed="${roF===v}">${esc(lbl)}</button>`).join('');
   roWrap.onclick=e=>{const b=e.target.closest('button');if(!b)return;roF=b.dataset.ro;roWrap.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.ro===roF));renderRows()};
  }
  const indSel=$('#dir-ind');
  if(indSel){
   const cur=indF;
   indSel.innerHTML=`<option value="all">${en?'All sectors':'Mọi ngành'}</option>`+inds.map(x=>`<option value="${esc(x)}">${esc(x)}</option>`).join('')+(hasNoInd?`<option value="__none">${en?'Unclassified':'Chưa phân ngành'}</option>`:'');
   indSel.value=cur;
  }
 };
 const renderRows=()=>{
  const en=isEn(),q=normTxt($('#dir-q')?.value.trim()||'');
  const rows=LIST.filter(c=>{
   if(stF==='ready'&&!c.tep)return false;
   if(stF==='pending'&&c.tep)return false;
   if(roF!=='all'&&c.ro!==roF)return false;
   if(indF==='__none'&&c.nganh)return false;
   if(indF!=='all'&&indF!=='__none'&&c.nganh!==indF)return false;
   if(q&&!normTxt([c.ma,c.ten,c.nganh,c.ro].join(' ')).includes(q))return false;
   return true;
  });
  if($('#dir-count'))$('#dir-count').textContent=en?`Showing ${rows.length} / ${LIST.length} companies`:`Hiển thị ${rows.length} / ${LIST.length} doanh nghiệp`;
  const tb=$('#dir-tb');if(!tb)return;
  if(!rows.length){tb.innerHTML=`<tr><td colspan="5" class="dir-empty">${en?'No matching companies found.':'Không tìm thấy doanh nghiệp phù hợp với bộ lọc.'}</td></tr>`;return}
  tb.innerHTML=rows.map(c=>{
   const ok=!!c.tep;
   const qm=QUAL?.ho_so?.[c.ma];
   const ownDt=qm?.so_huu_moi_nhat?fmtIso(qm.so_huu_moi_nhat):'';
   const stale=qm?.so_huu_moi_nhat&&isStale(qm.so_huu_moi_nhat);
   const roShort=c.ro==='VN30'?'VN30':'Top 100';
   const indTxt=c.nganh||(en?'—':'—');
   const stBadge=ok?`<span class="st-badge st-ok">${en?'Complete':'Đầy đủ'}</span>`:`<span class="st-badge st-wait">${en?'In progress':'Đang thu thập'}</span>`;
   const subMeta=[c.nganh||'',roShort,ownDt?(en?`Own: ${ownDt}`:`Sở hữu: ${ownDt}`):''].filter(Boolean).join(' · ');
   const tmpTag=c.ten_tam?`<span class="tmp-tag">${en?'Temp name':'Tên tạm'}</span>`:'';
   const staleDot=stale?` <span title="${en?'Ownership disclosure older than 1 year':'Số liệu sở hữu cũ hơn 1 năm'}" style="color:var(--risk)">●</span>`:'';
   return `<tr class="${ok?'ready':'pending'}"${ok?` data-ma="${esc(c.ma)}"`:''}>
    <td>${ok?`<a class="dir-code" href="?ma=${esc(c.ma)}">${esc(c.ma)}</a>`:`<span class="dir-code dim">${esc(c.ma)}</span>`}</td>
    <td><span class="dir-name">${esc(c.ten)}${tmpTag}${staleDot}</span><span class="dir-subm">${esc(subMeta)}</span></td>
    <td class="col-ind">${esc(indTxt)}</td>
    <td class="col-ro"><span class="ro-tag${c.ro==='VN30'?' vn30':''}">${esc(roShort)}</span></td>
    <td>${stBadge}</td>
   </tr>`;
  }).join('');
  tb.querySelectorAll('tr.ready').forEach(tr=>tr.onclick=e=>{if(!e.target.closest('a'))location.search='?ma='+encodeURIComponent(tr.dataset.ma)});
 };
 $('#dir-q')?.addEventListener('input',renderRows);
 $('#dir-ind')?.addEventListener('change',e=>{indF=e.target.value;renderRows()});
 $('#dir-st')?.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;stF=b.dataset.st;$('#dir-st').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.st===stF));renderRows()});
 renderCov();renderRows();
 addEventListener('dv:lang',()=>{renderCov();renderRows()});
 if($('#foot'))$('#foot').innerHTML=`Capveyn · Danh mục doanh nghiệp HOSE · cập nhật ${esc(fmtIso(META.cap_nhat)||META.cap_nhat||'')}. Đã có ${covHave}/${covTotal} hồ sơ. Dữ liệu: <a href="data/dn/danh-sach.json">danh-sach.json</a>.`;
 return;
}

const want=rawMa||'VIC';
const foundInList=LIST.find(c=>c.ma===want);
const item=(foundInList&&foundInList.tep)?foundInList:(!foundInList?(LIST.find(c=>c.ma==='VIC')||{ma:'VIC',tep:'vingroup.json'}):null);
if($('#prof-cov'))$('#prof-cov').textContent=`Đã có ${covHave}/${covTotal} hồ sơ`;
if(!item){
 hide('#secnav',true);
 $('#nm').textContent=`${foundInList.ma} — ${foundInList.ten}`;
 $('#tk').textContent=foundInList.ro||'HOSE';
 $('#lede').textContent='Hồ sơ doanh nghiệp này đang được thu thập từ báo cáo công bố công khai.';
 $('#kpis').innerHTML='';
 $('#warn').innerHTML=`<a class="back-dir" href="doanh-nghiep.html">← Quay lại Danh mục toàn HOSE</a>`;
 document.querySelectorAll('#prof-view section').forEach(s=>hide(s,true));
 return;
}
let D;
try{D=await getJ('data/dn/'+item.tep)}
catch(e){$('#nm').textContent='Không tải được dữ liệu';$('#insp').innerHTML='<p>Mở trang qua máy chủ web (ví dụ <code>python -m http.server</code>), không mở trực tiếp tệp.</p>';return}

const S=D.nguon, E=new Map(D.thuc_the.map(e=>[e.id,e]));
const C=D.thuc_the.find(e=>e.trungtam)||D.thuc_the[0], CID=C.id;
const short=k=>{const s=S[k];if(!s)return k;return s.ten.split(' — ')[0]+' '+s.ngay.replace(/^truy cập /,'')};
const chip=k=>S[k]?`<a class="src" href="${esc(S[k].url)}" target="_blank" rel="noopener" title="${esc(S[k].ten+' · '+S[k].ngay+' · '+S[k].loai)}">${esc(short(k))}</a>`:'';
const chips=a=>(a||[]).map(chip).join('');
const tin=t=>t==='trung_binh'?'<span class="chk" title="Độ tin cậy trung bình: cần đối chiếu văn bản gốc"></span>':'';
const label=e=>e.ngan||e.ten;
const TC=D.tai_chinh||{};

/* ---- độ mới số liệu sở hữu từ data/chat-luong-dn.json (nếu có) ---- */
(function(){
 const qInfo=QUAL?.ho_so?.[D.ma||item.ma];
 const ownIso=qInfo?.so_huu_moi_nhat||'';
 const finIso=qInfo?.tai_chinh_moi_nhat||'';
 const fp=$('#prof-fresh');if(!fp||!ownIso)return;
 const stale=isStale(ownIso);
 const ownTxt=fmtIso(ownIso)||ownIso;
 const finTxt=finIso?fmtIso(finIso):'';
 fp.classList.remove('hide');
 fp.classList.toggle('stale',stale);
 fp.textContent=(stale?'⚠ ':'')+`Số liệu sở hữu tại ${ownTxt}`+(finTxt?` · BCTC ${finTxt}`:'');
 if(stale)fp.title='Số liệu sở hữu cũ hơn 1 năm (một số ngân hàng không còn công bố danh sách cổ đông trên 1% từ 07/2024).';
})();

/* ---- đầu trang ---- */
document.title=(C.ngan||D.ten)+' — Capveyn';
$('#nm').textContent=D.ten;$('#tk').textContent=(D.san||C.san||'')+': '+(D.ma||C.ma||'');
$('#lede').textContent=D.gioi_thieu||C.mo_ta||'';
$('#ksh').textContent='Ai kiểm soát '+(C.ngan||D.ten);$('#shh').textContent='Cổ đông lớn của '+(D.ma||C.ma);
const renderKpis=()=>{
 $('#kpis').innerHTML=(TC.chinh||[]).map(f=>`<div class="kpi"><div class="l">${esc(f.chi_tieu)}, ${esc(fmtKy(f.ky))}</div><div class="v">${fmt(f.gia_tri)}<small>${esc(f.don_vi)}</small></div><div class="m">${esc(fmtNote(f.ghi_chu))}${chips(f.nguon)}</div></div>`).join('');
};
renderKpis();
addEventListener('dv:lang',renderKpis);
$('#warn').textContent=(D.luu_y||'')+' Dữ liệu cập nhật '+D.phien_ban.split('-').reverse().join('/')+'. Chấm vàng: độ tin cậy trung bình, cần đối chiếu văn bản gốc.';

/* ---- sở hữu tính xuyên ---- */
const own=D.quan_he.filter(r=>r.loai==='so_huu'&&r.ty_le!=null);
const outO=d3.group(own,r=>r.tu), inO=d3.group(own,r=>r.den);
function lookThrough(src){const res=new Map();
 (function go(n,w,seen){for(const r of outO.get(n)||[]){if(seen.has(r.den))continue;const v=w*r.ty_le/100;res.set(r.den,(res.get(r.den)||0)+v);go(r.den,v,new Set([...seen,r.den]))}})(src,1,new Set([src]));return res}
function owners(t){const res=[];for(const e of D.thuc_the)if(e.loai==='ca_nhan'||e.loai==='nha_nuoc'){const v=lookThrough(e.id).get(t);if(v>1e-4)res.push([e,v])}return res.sort((a,b)=>b[1]-a[1])}
function pathsUp(t){const set=new Set();(function up(n,seen){for(const r of inO.get(n)||[]){if(seen.has(r.tu))continue;set.add(r);up(r.tu,new Set([...seen,r.tu]))}})(t,new Set([t]));return set}
const cyc=new Set();for(const r of own){if(own.some(q=>q.tu===r.den&&q.den===r.tu))cyc.add(r)}

/* ---- xếp tầng tự động ---- */
const isTop=e=>e.loai==='ca_nhan'||e.loai==='nha_nuoc';
const ownsC=new Set(D.quan_he.filter(r=>r.den===CID&&(r.loai==='so_huu'||r.loai==='gop_von')).map(r=>r.tu));
const ROW=7, ORD={0:[],1:[],2:[CID]};
const pctTo=id=>{const r=D.quan_he.find(r=>r.tu===CID&&r.den===id&&r.loai==='so_huu');return r?(r.ty_le??50):-1};
const tops=D.thuc_the.filter(e=>isTop(e)&&e.id!==CID), mids=D.thuc_the.filter(e=>!isTop(e)&&e.id!==CID&&(ownsC.has(e.id)||pctTo(e.id)<0));
const rest=D.thuc_the.filter(e=>!isTop(e)&&e.id!==CID&&!mids.includes(e)).sort((a,b)=>pctTo(b.id)-pctTo(a.id));
// cá nhân: người nắm nhiều nhất ở giữa
const topW=e=>{let s=0;for(const r of D.quan_he)if(r.tu===e.id&&r.ty_le)s+=r.ty_le;return s};
const mid=a=>{const s=[...a].sort((x,y)=>topW(y)-topW(x)),o=[];s.forEach((e,i)=>i%2?o.push(e):o.unshift(e));return o.map(e=>e.id)};
const ownsAny=e=>D.quan_he.some(r=>r.tu===e.id&&(r.loai==='so_huu'||r.loai==='gop_von'));
const tO=tops.filter(ownsAny),tL=tops.filter(e=>!ownsAny(e));
if(tops.length>ROW&&tL.length){ORD[-1]=mid(tL);ORD[0]=mid(tO)}else ORD[0]=mid(tops);ORD[1]=mid(mids);
for(const k of [-1,0])if(ORD[k]&&ORD[k].length>ROW){const a=ORD[k];ORD[k-2]=a.filter((x,i)=>i%2);ORD[k]=a.filter((x,i)=>!(i%2))}
for(let i=0;i<rest.length;i+=ROW)ORD[3+i/ROW]=rest.slice(i,i+ROW).map(e=>e.id);
for(const k of Object.keys(ORD))if(!ORD[k].length)delete ORD[k];
const rows=Object.keys(ORD).map(Number).sort((a,b)=>a-b);
const LAY=new Map();for(const k of rows)for(const id of ORD[k])LAY.set(id,k);
const maxK=Math.max(1,...rows.map(k=>ORD[k].length));
const VW=Math.max(1100,(maxK-1)*185+240),ROWY=new Map(rows.map((k,i)=>[k,70+i*155]));

/* ---- đồ thị ---- */
const color=e=>e.loai==='ca_nhan'?'var(--person)':e.loai==='nha_nuoc'?'var(--risk)':e.loai==='ngan_hang'?'var(--bank)':(e.loai==='holding'||e.trungtam)?'var(--gold)':e.san?'var(--listed)':'var(--unlisted)';
const nodes=D.thuc_the.map(e=>({...e,L:LAY.get(e.id)??3,r:e.trungtam?24:e.loai==='ca_nhan'?8:(e.loai==='holding'||e.loai==='nha_nuoc')?15:e.san?13:10}));
const NI=new Map(nodes.map(n=>[n.id,n]));
const tx=n=>{const a=ORD[n.L]||[],i=a.indexOf(n.id),k=a.length;if(k<=1)return n.L===1||n.L<0?VW*.6:VW/2;if(n.L===1&&k===2)return VW*(i?.72:.28);return 110+(VW-220)*(i/(k-1))};
nodes.forEach(n=>{n.x=tx(n);n.y=ROWY.get(n.L)});
const links=D.quan_he.map((r,i)=>({...r,i,source:r.tu,target:r.den,t:r.loai==='bao_dam'?'kinh_doanh':r.loai==='gop_von'?'so_huu':r.loai}));
const G=$('#graph'),W=()=>G.clientWidth,H=()=>G.clientHeight;
const svg=d3.select(G).append('svg').attr('role','img').attr('aria-label','Bản đồ sở hữu và quan hệ của '+D.ten);
const defs=svg.append('defs');
[['a','#7d9cc9'],['ag','#e6b35a'],['ar','#f2876e'],['at','#5fd0b5']].forEach(([id,c])=>defs.append('marker').attr('id',id).attr('viewBox','0 -4 8 8').attr('refX',8).attr('markerUnits','userSpaceOnUse').attr('markerWidth',9).attr('markerHeight',9).attr('orient','auto').append('path').attr('d','M0,-4L8,0L0,4').attr('fill',c));
const gz=svg.append('g');
const zoom=d3.zoom().scaleExtent([.2,3]).on('zoom',ev=>gz.attr('transform',ev.transform));svg.call(zoom).on('dblclick.zoom',null);
const isC=l=>cyc.has(D.quan_he[l.i]);
const ew=l=>l.loai==='so_huu'&&l.ty_le!=null?1+Math.sqrt(l.ty_le)*.55:1.2;
const ec=l=>isC(l)?'#f2876e':l.t==='so_huu'?'#7d9cc9':l.t==='lanh_dao'?'#e6b35a':l.t==='gia_dinh'?'#d9c9a6':'#5fd0b5';
const em=l=>isC(l)?'ar':l.t==='so_huu'?'a':l.t==='lanh_dao'?'ag':l.t==='gia_dinh'?null:'at';
const link=gz.append('g').selectAll('path').data(links).join('path').attr('class','link')
 .attr('stroke',ec).attr('stroke-width',ew).attr('stroke-opacity',l=>l.t==='so_huu'?.75:.55)
 .attr('stroke-dasharray',l=>l.t==='lanh_dao'?'5 4':l.t==='gia_dinh'?'1.5 4':l.ty_le==null&&l.t==='so_huu'?'3 3':null)
 .attr('marker-end',l=>em(l)?`url(#${em(l)})`:null);
link.append('title').text(l=>`${label(E.get(l.tu))} → ${label(E.get(l.den))}: ${l.ty_le!=null?fmt(l.ty_le)+'%':l.chuc||l.ty_le_chu||l.loai}${l.ngay?' ('+l.ngay+')':''}`);
const lbl=gz.append('g').selectAll('text').data(links.filter(l=>l.loai==='so_huu'&&(l.ty_le!=null||l.ty_le_chu))).join('text').attr('class','lbl').attr('text-anchor','middle')
 .text(l=>l.ty_le!=null?fmt(l.ty_le,1)+'%':l.ty_le_chu);
const node=gz.append('g').selectAll('g').data(nodes).join('g').attr('class','node').attr('tabindex',0).attr('role','button').attr('aria-label',n=>n.ten)
 .on('click',(ev,n)=>select(n.id)).on('keydown',(ev,n)=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();select(n.id)}});
node.append('circle').attr('class','ring').attr('r',n=>n.r+5);
node.append('circle').attr('r',n=>n.r).attr('fill',n=>n.loai==='ca_nhan'?color(n):'#0b1829').attr('stroke',color).attr('stroke-width',n=>n.trungtam?3:2);
node.filter(n=>n.trungtam).append('text').attr('text-anchor','middle').attr('dy','.35em').style('font-weight',700).style('fill','var(--gold)').style('stroke-width','0').style('font-size',n=>(n.ma||'').length>3?'10px':'12px').text(n=>n.ma||'');
node.append('text').attr('text-anchor','middle').attr('dy',n=>n.r+14).text(n=>label(n));
node.filter(n=>n.ma&&!n.trungtam).append('text').attr('class','sub').attr('text-anchor','middle').attr('dy',n=>n.r+27).text(n=>n.san+': '+n.ma);
const subVai=s=>{const a=s.split(';')[0].split(',')[0].split(' kiêm')[0].replace(' '+(C.ngan||''),'').replace('HĐQT ','').trim();return a.length<=28?a:a.slice(0,28).replace(/\s+\S*$/,'')+'…'};
node.filter(n=>n.loai==='ca_nhan'&&n.vai&&!n.an_vai).append('text').attr('class','sub').attr('text-anchor','middle').attr('dy',n=>n.r+27).text(n=>subVai(n.vai));

const sim=d3.forceSimulation(nodes)
 .force('link',d3.forceLink(links).id(n=>n.id).strength(.02))
 .force('charge',d3.forceManyBody().strength(-120).distanceMax(160))
 .force('y',d3.forceY(n=>ROWY.get(n.L)).strength(1))
 .force('x',d3.forceX(tx).strength(1))
 .force('col',d3.forceCollide(n=>Math.max(n.r+26,Math.min(72,label(n).length*3.2+16))));
node.call(d3.drag().on('start',(ev,n)=>{if(!ev.active)sim.alphaTarget(.2).restart();n.fx=n.x;n.fy=n.y})
 .on('drag',(ev,n)=>{n.fx=ev.x;n.fy=ev.y}).on('end',(ev,n)=>{if(!ev.active)sim.alphaTarget(0);n.fx=null;n.fy=null}));
function edge(l){const s=l.source,t=l.target,dx=t.x-s.x,dy=t.y-s.y,d=Math.hypot(dx,dy)||1,ux=dx/d,uy=dy/d;
 const x1=s.x+ux*(s.r+2),y1=s.y+uy*(s.r+2),x2=t.x-ux*(t.r+5),y2=t.y-uy*(t.r+5);
 const bend=isC(l)?0.22:(l.t==='so_huu'?0:0.12);const mx=(x1+x2)/2-uy*d*bend,my=(y1+y2)/2+ux*d*bend;
 l._m=[mx*.5+(x1+x2)/4,my*.5+(y1+y2)/4];return `M${x1},${y1}Q${mx},${my} ${x2},${y2}`}
sim.on('tick',()=>{link.attr('d',edge);lbl.attr('x',l=>l._m?l._m[0]:0).attr('y',l=>l._m?l._m[1]-3:0);node.attr('transform',n=>`translate(${n.x},${n.y})`)});
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function fit(dur=600){const xs=nodes.map(n=>n.x),ys=nodes.map(n=>n.y);const x0=d3.min(xs)-95,x1=d3.max(xs)+95,y0=d3.min(ys)-52,y1=d3.max(ys)+68;
 const k=Math.max(.22,Math.min(1.5,.94/Math.max((x1-x0)/W(),(y1-y0)/H())));svg.transition().duration(rm?0:dur).call(zoom.transform,d3.zoomIdentity.translate(W()/2-k*(x0+x1)/2,H()/2-k*(y0+y1)/2).scale(k))}
sim.on('end.fit',()=>fit());setTimeout(()=>fit(0),900);
$('#zin').onclick=()=>svg.transition().call(zoom.scaleBy,1.3);$('#zout').onclick=()=>svg.transition().call(zoom.scaleBy,1/1.3);$('#zfit').onclick=()=>fit();
const on=new Set(['so_huu','lanh_dao','gia_dinh','kinh_doanh']);
document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{const t=b.dataset.t;on.has(t)?on.delete(t):on.add(t);b.setAttribute('aria-pressed',on.has(t));
 link.classed('hide',l=>!on.has(l.t));lbl.classed('hide',l=>!on.has('so_huu'))});
addEventListener('resize',()=>fit(0));

/* ---- bảng chi tiết ---- */
const kindTxt=e=>e.loai==='ca_nhan'?'Cá nhân':e.loai==='nha_nuoc'?'Cơ quan đại diện vốn nhà nước':e.loai==='ngan_hang'?'Ngân hàng'+(e.san?' niêm yết '+e.san:''):e.loai==='holding'?'Công ty đầu tư':(e.san?'Niêm yết '+e.san:'Chưa niêm yết')+(e.nganh?' · '+e.nganh:'');
function rowRel(r,other,pctTxt){const o=E.get(other);return `<li><span class="n"><button data-go="${o.id}">${esc(label(o))}</button>${tin(r.tin_cay)}<span class="d">${esc(r.ngay)}${r.ghi_chu?' · '+esc(r.ghi_chu):''}${chips(r.nguon)}</span>${r.ty_le!=null?`<div class="bar"><i style="width:${Math.min(100,r.ty_le)}%"></i></div>`:''}</span><span class="p">${pctTxt}</span></li>`}
function select(id){
 const e=E.get(id);if(!e)return;
 node.classed('sel',n=>n.id===id);
 const up=pathsUp(id),near=new Set([id]);D.quan_he.forEach(r=>{if(r.tu===id)near.add(r.den);if(r.den===id)near.add(r.tu)});up.forEach(r=>{near.add(r.tu);near.add(r.den)});
 const hot=l=>l.tu===id||l.den===id||up.has(D.quan_he[l.i]);
 node.classed('dim',n=>!near.has(n.id));link.classed('dim',l=>!hot(l)).classed('path',l=>up.has(D.quan_he[l.i]));lbl.classed('dim',l=>!hot(l));
 const rin=D.quan_he.filter(r=>r.den===id&&(r.loai==='so_huu'||r.loai==='gop_von')).sort((a,b)=>(b.ty_le||0)-(a.ty_le||0));
 const rout=D.quan_he.filter(r=>r.tu===id&&(r.loai==='so_huu'||r.loai==='gop_von')).sort((a,b)=>(b.ty_le||0)-(a.ty_le||0));
 const roles=D.quan_he.filter(r=>(r.tu===id||r.den===id)&&['lanh_dao','gia_dinh','kinh_doanh','bao_dam'].includes(r.loai));
 const pct=r=>r.ty_le!=null?fmt(r.ty_le)+'%':(r.ty_le_chu||'chưa rõ %');
 let h=`<h3>${esc(e.ten)}</h3><div class="kind">${esc(kindTxt(e))}${e.ma?' · '+esc(e.san+': '+e.ma):''}</div>`;
 if(e.vai)h+=`<p class="desc">${esc(e.vai)}</p>`;if(e.mo_ta)h+=`<p class="desc">${esc(e.mo_ta)}</p>`;
 const link2=LIST.find(c=>c.ma===e.ma&&c.tep&&e.ma!==D.ma);if(link2)h+=`<p class="desc"><a href="?ma=${esc(e.ma)}">Mở hồ sơ ${esc(e.ma)}</a></p>`;
 if(!isTop(e)){const ow=owners(id).slice(0,5);if(ow.length)h+=`<h4>Chủ sở hữu cuối cùng, tính xuyên<span class="calc">tự tính</span></h4><ul class="rows">${ow.map(([p,v])=>`<li><span class="n"><button data-go="${p.id}">${esc(p.ten)}</button><div class="bar"><i style="width:${Math.min(100,v*100)}%"></i></div></span><span class="p">${fmt(v*100,2)}%</span></li>`).join('')}</ul><p class="note">Nhân tỷ lệ qua các lớp; bỏ qua vòng sở hữu chéo và những đường chưa có tỷ lệ.</p>`}
 else{const lt=[...lookThrough(id)].filter(([k,v])=>v>=.0005&&rout.every(r=>r.den!==k)).sort((a,b)=>b[1]-a[1]).slice(0,6);
  if(lt.length)h+=`<h4>Lợi ích gián tiếp, tính xuyên<span class="calc">tự tính</span></h4><ul class="rows">${lt.map(([k,v])=>`<li><span class="n"><button data-go="${k}">${esc(label(E.get(k)))}</button></span><span class="p">${fmt(v*100,2)}%</span></li>`).join('')}</ul>`}
 if(rin.length)h+=`<h4>Được sở hữu bởi</h4><ul class="rows">${rin.map(r=>rowRel(r,r.tu,pct(r))).join('')}</ul>`;
 if(rout.length)h+=`<h4>Nắm cổ phần tại</h4><ul class="rows">${rout.map(r=>rowRel(r,r.den,pct(r))).join('')}</ul>`;
 if(roles.length)h+=`<h4>Lãnh đạo, gia đình, kinh doanh</h4><ul class="rows">${roles.map(r=>rowRel(r,r.tu===id?r.den:r.tu,esc(r.chuc||''))).join('')}</ul>`;
 const cy=[...cyc].filter(r=>r.tu===id);if(cy.length)h+=`<p class="note">Sở hữu chéo: ${cy.map(r=>`${esc(label(E.get(r.tu)))} nắm ${fmt(r.ty_le)}% ${esc(label(E.get(r.den)))}`).join('; ')} và ngược lại (đường màu san hô).</p>`;
 if(!rin.length&&!rout.length&&!roles.length)h+='<p class="note">Chưa có quan hệ nào có nguồn.</p>';
 $('#insp').innerHTML=h;$('#insp').querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>select(b.dataset.go));
}
select(CID);

/* ---- tìm kiếm: trong hồ sơ và giữa các công ty ---- */
const fq=$('#fq'),fl=$('#fl');let act=-1,list=[];
const norm=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
function renderList(){const q=norm(fq.value.trim());if(!q){fl.classList.remove('on');return}
 const a=D.thuc_the.filter(e=>norm([e.ten,e.ngan,e.ma,e.nganh].join(' ')).includes(q)).slice(0,6).map(e=>({k:'e',e}));
 const b=LIST.filter(c=>c.ma!==D.ma&&norm([c.ma,c.ten,c.nganh].join(' ')).includes(q)).slice(0,6).map(c=>({k:'c',c}));
 list=[...a,...b];act=list.length?0:-1;
 fl.innerHTML=list.length?list.map((x,i)=>x.k==='e'?`<li role="option" id="o${i}" aria-selected="${i===act}" data-i="${i}"><span>${esc(x.e.ten)}</span><small>${esc(x.e.ma||kindTxt(x.e).split(' · ')[0])}</small></li>`
  :`<li role="option" id="o${i}" aria-selected="${i===act}" data-i="${i}"><span>${esc(x.c.ma)} · ${esc(x.c.ten)}</span><small>${x.c.tep?'Mở hồ sơ':'Đang thu thập'}</small></li>`).join('')
  :`<li class="none">Chưa có. Đã có ${covHave}/${covTotal} hồ sơ (${covPct}%); các mã còn lại đang được bổ sung dần.</li>`;
 fl.classList.add('on')}
function pick(i){const x=list[i];if(!x)return;fq.value='';fl.classList.remove('on');
 if(x.k==='c'){if(x.c.tep)location.search='?ma='+x.c.ma;return}
 select(x.e.id);document.getElementById('ban-do').scrollIntoView();const n=NI.get(x.e.id);svg.transition().duration(500).call(zoom.translateTo,n.x,n.y)}
fq.addEventListener('input',renderList);
fq.addEventListener('keydown',ev=>{if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){ev.preventDefault();if(!list.length)return;act=(act+(ev.key==='ArrowDown'?1:-1)+list.length)%list.length;
 fl.querySelectorAll('li').forEach((li,i)=>li.setAttribute('aria-selected',i===act));fq.setAttribute('aria-activedescendant','o'+act)}
 else if(ev.key==='Enter'){pick(act)}else if(ev.key==='Escape'){fl.classList.remove('on')}});
fl.addEventListener('mousedown',ev=>{const li=ev.target.closest('[data-i]');if(li){ev.preventDefault();pick(+li.dataset.i)}});
fq.addEventListener('blur',()=>setTimeout(()=>fl.classList.remove('on'),120));
addEventListener('keydown',ev=>{if(ev.key==='/'&&!ev.ctrlKey&&!ev.metaKey&&!ev.altKey&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName||'')){ev.preventDefault();fq.focus();fq.select()}});

/* ---- cổ đông và tính xuyên ---- */
const shs=D.quan_he.filter(r=>r.den===CID&&r.loai==='so_huu');
const K=D.kiem_soat||{};
$('#shcap').innerHTML=esc(K.chu_thich_co_dong||'Theo công bố gần nhất.')+chips(K.nguon_co_dong);
(function(){const rows=[...shs.filter(r=>r.ty_le!=null).sort((a,b)=>b.ty_le-a.ty_le)];const known=d3.sum(rows,r=>r.ty_le);
 const data=[...rows.map(r=>({n:label(E.get(r.tu)),v:r.ty_le,c:E.get(r.tu).loai==='ca_nhan'?'#f1e3c4':E.get(r.tu).loai==='nha_nuoc'?'#f2876e':cyc.has(r)?'#f2876e':E.get(r.tu).nuoc_ngoai?'#c99bff':'#e6b35a'})),{n:'Cổ đông khác',v:+(100-known).toFixed(2),c:'#2a4066'}];
 const mx=Math.max(45,d3.max(data,d=>d.v)),w=560,bh=26,h=data.length*(bh+10);const x=d3.scaleLinear([0,mx],[0,w-230]);
 const s=d3.select('#shchart').append('svg').attr('class','ch').attr('viewBox',`0 0 ${w} ${h}`).attr('width','100%').attr('role','img').attr('aria-label','Tỷ lệ sở hữu các cổ đông lớn');
 const g=s.selectAll('g').data(data).join('g').attr('transform',(d,i)=>`translate(0,${i*(bh+10)})`);
 g.append('text').attr('x',0).attr('y',bh/2+4).text(d=>d.n.length>22?d.n.slice(0,21)+'…':d.n).style('fill','var(--ink)').style('font-size','13px');
 g.append('rect').attr('x',165).attr('y',4).attr('height',bh-8).attr('rx',2).attr('width',d=>Math.max(2,x(d.v))).attr('fill',d=>d.c);
 g.append('text').attr('class','vt').attr('x',d=>171+x(d.v)).attr('y',bh/2+4).text(d=>fmt(d.v)+'%');
 shs.filter(r=>r.ty_le==null).forEach(ve=>d3.select('#shchart').append('p').attr('class','note').html(`${esc(label(E.get(ve.tu)))} cũng nắm cổ phiếu nhưng chưa có tỷ lệ mới nhất; nằm trong "Cổ đông khác".${chips(ve.nguon)}`));
})();
(function(){const ow=owners(CID);const direct=id=>(shs.find(r=>r.tu===id)||{}).ty_le||0;
 if(!ow.length){$('#ubo').innerHTML='<p class="note">Không có cá nhân hay cơ quan nhà nước nào trong dữ liệu nắm cổ phần đủ lớn để tính xuyên.</p>';return}
 let h='<table><thead><tr><th>Người hoặc cơ quan</th><th class="r">Trực tiếp</th><th class="r">Tính xuyên</th></tr></thead><tbody>';
 h+=ow.map(([p,v])=>`<tr><td>${esc(p.ten)}</td><td class="r">${direct(p.id)?fmt(direct(p.id))+'%':'—'}</td><td class="r"><b>${fmt(v*100,2)}%</b></td></tr>`).join('');
 if(K.nhom&&K.nhom.length>1){const tot=d3.sum(ow.filter(([p])=>K.nhom.includes(p.id)),d=>d[1]);h+=`<tr><td><b>${esc(K.ten_nhom||'Nhóm')}</b></td><td class="r">${fmt(d3.sum(K.nhom,direct),2)}%</td><td class="r"><b style="color:var(--gold)">${fmt(tot*100,1)}%</b></td></tr>`}
 h+='</tbody></table>';if(K.ghi_chu)h+=`<p class="note">${esc(K.ghi_chu)}${chips(K.nguon)}</p>`;$('#ubo').innerHTML=h})();

/* ---- tài chính ---- */
(function(){const q=TC.quy||[];if(!q.length){hide($('#revq').parentElement);return}
 const drawRevq=()=>{
  const en=isEn();
  $('#revq').innerHTML='';
  $('#revcap').innerHTML=esc(TC.chu_thich_quy||(en?'Consolidated financial statements, VND bn.':'Báo cáo tài chính hợp nhất, tỷ đồng.'));
  $('#revq').parentElement.querySelector('h3').textContent=en?((TC.ten_quy&&!/doanh thu thuần/i.test(TC.ten_quy)?TC.ten_quy:'Net revenue')+' by quarter'):((TC.ten_quy||'Doanh thu thuần')+' theo quý');
  const w=640,h=280,m={t:24,r:10,b:44,l:56};const ymax=d3.max(q,d=>d.gia_tri)*1.12;
  const x=d3.scaleBand(q.map(d=>fmtKy(d.ky)),[m.l,w-m.r]).padding(.28),y=d3.scaleLinear([0,ymax],[h-m.b,m.t]).nice();
  const s=d3.select('#revq').append('svg').attr('class','ch').attr('viewBox',`0 0 ${w} ${h}`).attr('width','100%').attr('role','img').attr('aria-label',(TC.ten_quy||'Doanh thu thuần')+' theo quý');
  s.append('g').selectAll('line').data(y.ticks(4)).join('line').attr('x1',m.l).attr('x2',w-m.r).attr('y1',y).attr('y2',y).attr('stroke','var(--line)');
  s.append('g').selectAll('text').data(y.ticks(4)).join('text').attr('x',m.l-8).attr('y',d=>y(d)+4).attr('text-anchor','end').text(d=>d>=1e4?nf.format(d/1000)+'k':nf.format(d));
  const lastY=q[q.length-1].ky.slice(-4);
  const b=s.append('g').selectAll('g').data(q).join('g');
  b.append('rect').attr('x',d=>x(fmtKy(d.ky))).attr('width',x.bandwidth()).attr('y',d=>y(d.gia_tri)).attr('height',d=>y(0)-y(d.gia_tri)).attr('rx',2)
   .attr('fill',d=>d.ky.endsWith(lastY)?'var(--gold)':'#756d63').attr('stroke',d=>d.so_quy?'var(--mute)':null).attr('stroke-dasharray',d=>d.so_quy?'4 3':null).attr('fill-opacity',d=>d.so_quy?.38:d.tin_cay==='trung_binh'?.65:1);
  b.append('text').attr('class','vt').attr('x',d=>x(fmtKy(d.ky))+x.bandwidth()/2).attr('y',d=>y(d.gia_tri)-6).attr('text-anchor','middle').text(d=>nf.format(d.gia_tri));
  b.append('text').attr('x',d=>x(fmtKy(d.ky))+x.bandwidth()/2).attr('y',h-m.b+18).attr('text-anchor','middle').text(d=>fmtKy(d.ky));
  b.append('title').text(d=>fmtKy(d.ky)+': '+nf.format(d.gia_tri)+(en?' bn':' tỷ')+(d.cach_tinh?' · '+(en?'calc: ':'tính: ')+fmtNote(d.cach_tinh):'')+(d.ghi?' · '+fmtNote(d.ghi):''));
  d3.select('#revq').append('p').attr('class','note').html(q.map(d=>`${esc(fmtKy(d.ky))}${d.cach_tinh?`<span class="calc">${en?'computed':'tự tính'}</span>`:''}${chips(d.nguon)}`).join(' · ')+q.filter(d=>d.cach_tinh).map(d=>`<br>${esc(fmtKy(d.ky))} ${esc(fmtNote(d.cach_tinh))}.`).join(''));
 };
 drawRevq();addEventListener('dv:lang',drawRevq)})();
(function(){const g=d3.group(TC.kqkd||[],f=>f.ky);if(!g.size){hide($('#kq').parentElement);return}
 $('#kq').parentElement.querySelector('.cap').textContent=[...g.keys()].map(fmtKy).join(', ')+'.';
 let h='<table class="wide"><thead><tr><th>Chỉ tiêu</th><th class="r">Giá trị</th><th>Ghi chú</th></tr></thead><tbody>';
 for(const [k,fs] of g){h+=`<tr><td colspan="3" style="color:var(--gold);font-weight:600;padding-top:12px">${esc(fmtKy(k))}</td></tr>`+fs.map(f=>`<tr><td>${esc(f.chi_tieu)}${tin(f.tin_cay)}</td><td class="r"><b>${fmt(f.gia_tri)}</b>${f.don_vi&&f.don_vi!=='tỷ đồng'?' '+esc(f.don_vi):''}</td><td style="font-size:12.5px;color:var(--mute)">${esc(fmtNote(f.ghi_chu))}${chips(f.nguon)}</td></tr>`).join('')}
 $('#kq').innerHTML=h+'</tbody></table>'})();
(function(){const M=TC.mang;if(!M||!M.rows||!M.rows.length){hide('#segcard');return}
 const drawSeg=()=>{
  const en=isEn(), TL=M.ten_loi||'Lãi gộp';
  const tlEn=/gộp/i.test(TL)?'gross profit':/trước thuế/i.test(TL)?'pre-tax profit':/sau thuế/i.test(TL)?'net profit':TL;
  $('#seg').innerHTML='';
  $('#segh').textContent=en
   ?('Revenue'+(M.rows.some(v=>v.lai_gop!=null)?' and '+tlEn:'')+' by segment, '+fmtKy(M.ky))
   :('Doanh thu'+(M.rows.some(v=>v.lai_gop!=null)?' và '+TL.toLowerCase():'')+' theo mảng, '+M.ky);
  $('#segcap').textContent=fmtNote(M.chu_thich||'');
  const d=M.rows,w=640,rh=40,h=d.length*rh+40,m={l:200,r:70};
  const lo=Math.min(0,d3.min(d,v=>v.lai_gop??0))*1.15,hi=d3.max(d,v=>Math.max(v.doanh_thu,v.lai_gop??0));
  const x=d3.scaleLinear([lo,hi],[m.l+10,w-m.r]);
  const s=d3.select('#seg').append('svg').attr('class','ch').attr('viewBox',`0 0 ${w} ${h}`).attr('width','100%').attr('role','img').attr('aria-label',en?'Revenue by segment':'Doanh thu theo mảng');
  s.append('line').attr('x1',x(0)).attr('x2',x(0)).attr('y1',4).attr('y2',h-30).attr('stroke','var(--line-hi)');
  const g=s.selectAll('g.r').data(d).join('g').attr('transform',(v,i)=>`translate(0,${i*rh+6})`);
  const segLabel=v=>{
   const raw=String(v.mang||'');
   if(!en)return raw;
   const mm=raw.match(/^(.+?),\s*((?:\d+T|Q\d|Năm|NĐ)[^,]*)$/i);
   return mm?`${mm[1]}, ${fmtKy(mm[2])}`:fmtKy(raw);
  };
  g.append('text').attr('x',0).attr('y',15).style('fill','var(--ink)').style('font-size','12.5px').each(function(v){
   const raw=String(v.mang||''), el=d3.select(this);
   const mm=en&&raw.match(/^(.+?),\s*((?:\d+T|Q\d|Năm|NĐ)[^,]*)$/i);
   if(mm){el.append('tspan').text(mm[1]);el.append('tspan').text(', '+fmtKy(mm[2]))}
   else el.text(segLabel(v));
  });
  g.append('text').attr('x',0).attr('y',29).text(v=>[
   v.tang!=null?(v.tang>=0?'+':'')+nf.format(v.tang)+(en?'% revenue':'% doanh thu'):'',
   v.bien!=null?(en?'margin ':'biên ')+nf.format(v.bien)+'%':'',
   v.ty_trong!=null?nf.format(v.ty_trong)+(en?'% of total':'% tổng'):''
  ].filter(Boolean).join(' · ')).style('font-size','11px');
  g.append('rect').attr('x',x(0)).attr('y',4).attr('height',11).attr('width',v=>x(v.doanh_thu)-x(0)).attr('fill','var(--gold)');
  g.append('rect').attr('x',v=>v.lai_gop<0?x(v.lai_gop):x(0)).attr('y',18).attr('height',11).attr('width',v=>v.lai_gop==null?0:Math.abs(x(v.lai_gop)-x(0))).attr('fill',v=>v.lai_gop<0?'var(--risk)':'var(--up)');
  g.append('text').attr('class','vt').attr('x',v=>x(v.doanh_thu)+5).attr('y',14).text(v=>nf.format(v.doanh_thu));
  g.filter(v=>v.lai_gop!=null).append('text').attr('x',v=>v.lai_gop<0?x(0)+5:x(v.lai_gop)+5).attr('y',28).text(v=>nf.format(v.lai_gop)).style('fill',v=>v.lai_gop<0?'var(--risk)':'var(--up)');
  s.append('g').attr('transform',`translate(${m.l},${h-12})`).html(`<rect width="10" height="8" fill="var(--gold)"/><text x="14" y="8">${en?'Revenue':'Doanh thu'}</text>`+(d.some(v=>v.lai_gop!=null)?`<rect x="90" width="10" height="8" fill="var(--up)"/><text x="104" y="8">${esc(en?tlEn[0].toUpperCase()+tlEn.slice(1):TL)}</text>`+(d.some(v=>v.lai_gop<0)?`<rect x="190" width="10" height="8" fill="var(--risk)"/><text x="204" y="8">${en?'Loss':'Lỗ'}</text>`:''):''));
  d3.select('#seg').append('p').attr('class','note').html((en?'Source':'Nguồn')+chips(M.nguon)+'. '+esc(fmtNote(M.ghi||'')));
 };
 drawSeg();addEventListener('dv:lang',drawSeg)})();
(function(){const B=TC.can_doi_bd;
 if(B){$('#bsh').textContent='Bảng cân đối tại '+B.ky;
  const A=B.tong;const eq=B.phan.find(p=>/vốn chủ/i.test(p[0]));$('#bscap').textContent=eq?`Vốn chủ sở hữu chiếm ${nf.format(+(eq[1]/A*100).toFixed(1))}% tổng tài sản.`:'';
  const pal=['#f2876e','#c99b6b','#6b5a7a','#6fb6ff','#58cdb0'];const w=520,h=200,y=d3.scaleLinear([0,A],[0,150]);
  const s=d3.select('#bs').append('svg').attr('class','ch').attr('viewBox',`0 0 ${w} ${h}`).attr('width','100%').attr('role','img').attr('aria-label','Bảng cân đối '+B.ky);
  s.append('rect').attr('x',20).attr('y',10).attr('width',90).attr('height',150).attr('fill','#3f5f8f');
  s.append('text').attr('class','vt').attr('x',65).attr('y',184).attr('text-anchor','middle').text('Tài sản');s.append('text').attr('x',65).attr('y',198).attr('text-anchor','middle').text(nf.format(A));
  let yy=10;B.phan.forEach(([n,v],i)=>{const c=/vốn chủ/i.test(n)?'#58cdb0':pal[i%4];s.append('rect').attr('x',150).attr('y',yy).attr('width',90).attr('height',y(v)).attr('fill',c);
   if(y(v)>=9)s.append('text').attr('x',250).attr('y',yy+y(v)/2+4).html(`<tspan style="fill:var(--ink)">${esc(n)}</tspan> ${nf.format(v)} · ${nf.format(+(v/A*100).toFixed(1))}%`);yy+=y(v)});
  s.append('text').attr('class','vt').attr('x',195).attr('y',184).attr('text-anchor','middle').text('Nguồn vốn');
  d3.select('#bs').append('p').attr('class','note').html(esc(B.ghi||'')+chips(B.nguon))}
 else{$('#bsh').textContent='Bảng cân đối'}
 const tr=TC.tinh_ra||[],cd=(TC.can_doi||[]).filter(x=>!x.an_trong_bang);
 if(!B&&!tr.length&&!cd.length){hide($('#bs').parentElement);return}
 $('#calc').innerHTML='<table style="margin-top:6px"><tbody>'+tr.map(c=>`<tr><td>${esc(c.chi_tieu)}<span class="calc">tự tính</span><div style="font-size:12px;color:var(--faint)">${esc(c.cong_thuc)} · ${esc(c.ky)}</div></td><td class="r"><b>${fmt(c.ket_qua)} ${esc(c.don_vi)}</b></td></tr>`).join('')+
  cd.map(x=>`<tr><td>${esc(x.chi_tieu)}, ${esc(x.ky)}${tin(x.tin_cay)}<div style="font-size:12px;color:var(--faint)">${esc(x.ghi_chu)}${chips(x.nguon)}</div></td><td class="r"><b>${fmt(x.gia_tri)}${x.don_vi&&x.don_vi!=='tỷ đồng'?' '+esc(x.don_vi):''}</b></td></tr>`).join('')+'</tbody></table>'})();
if((D.hoat_dong||[]).length)$('#ops').innerHTML='<div class="ref" style="grid-template-columns:repeat(auto-fit,minmax(200px,1fr));border-top:0">'+D.hoat_dong.map(f=>`<div><span>${esc(f.chi_tieu)}, ${esc(f.ky)}</span><b style="font-size:22px">${fmt(f.gia_tri)} <small style="font-size:13px;color:var(--mute);font-weight:500">${esc(f.don_vi)}</small></b><p style="font-size:12.5px;color:var(--mute)">${esc(f.ghi_chu)}${tin(f.tin_cay)}${chips(f.nguon)}</p></div>`).join('')+'</div>';else hide('#opscard');

/* ---- nợ ---- */
(function(){const N=D.no_vay;if(!N){hide('#no-vay');hide(document.querySelector('#secnav a[href="#no-vay"]'));return}
 if(N.tieu_de)document.querySelector('#no-vay h2').textContent=N.tieu_de;if(N.chu_thich)$('#nvcap').textContent=N.chu_thich;
 const c=N.co_cau;
 if(c){$('#debtcap').innerHTML=esc(c.chu_thich||`Tổng ${nf.format(c.tong)} tỷ tại ${c.ky}`)+chips(c.nguon);
  const pal=['#f2876e','#e6b35a','#c99b6b','#6fb6ff','#c99bff','#5f7393'];
  const stack=(t,arr,cols)=>!arr?'':`<div style="margin:12px 0 4px;font-size:12.5px;color:var(--mute)">${t}</div><div style="display:flex;height:22px;border-radius:3px;overflow:hidden">${arr.map(([n,v],i)=>`<i title="${esc(n)} ${nf.format(v)}%" style="width:${v}%;background:${cols[i%cols.length]}"></i>`).join('')}</div><div style="display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12.5px;margin-top:6px">${arr.map(([n,v],i)=>`<span><b style="display:inline-block;width:8px;height:8px;background:${cols[i%cols.length]};margin-right:5px"></b>${esc(n)} ${nf.format(v)}%</span>`).join('')}</div>`;
  let h=stack(c.ten_loai||('Theo loại, '+c.ky),c.loai,pal)+stack('Theo tiền tệ',c.tien_te,['#3f5f8f','#6fb6ff','#5f7393'])+stack('Theo lãi suất',c.lai,['#58cdb0','#e6b35a']);
  h+='<table style="margin-top:14px"><tbody>'+(c.dong||[]).map(r=>`<tr><td>${esc(r[0])}${r[3]?tin(r[3]):''}${r[2]?chips(r[2]):''}</td><td class="r"><b${r[4]?' class="neg"':''}>${esc(r[1])}</b></td></tr>`).join('')+'</tbody></table>';
  if(c.ghi)h+=`<p class="note">${esc(c.ghi)}</p>`;$('#debt').innerHTML=h}else hide('#debtcard');
 const B=N.trai_phieu||[];if(!B.length){hide('#bondcard');return}
 const live=B.filter(b=>b.trang_thai.startsWith('Đang')).length;
 $('#bondcap').innerHTML=esc(N.chu_thich_tp||`${B.length} lô có công bố: ${live} đang lưu hành, ${B.length-live} đã đáo hạn hoặc tất toán.`)+chips(N.nguon_tp);
 $('#bonds').innerHTML='<table class="wide"><thead><tr><th>Mã</th><th>Quy mô</th><th>Lãi suất</th><th>Đáo hạn</th><th>Bảo đảm</th><th>Trạng thái</th></tr></thead><tbody>'+
  B.map(b=>`<tr><td><b>${esc(b.ma)}</b><div style="font-size:12px;color:var(--faint)">${esc(b.loai)}${b.ky_han&&b.ky_han!=='—'?' · '+esc(b.ky_han):''}</div></td><td>${esc(b.quy_mo)}</td><td>${esc(b.lai)}</td><td>${esc(b.dao_han)}</td><td>${esc(b.bao_dam)}</td><td style="${b.trang_thai.startsWith('Đang')?'':'color:var(--mute)'}">${esc(b.trang_thai)}${chips(b.nguon)}</td></tr>`).join('')+'</tbody></table>'})();

/* ---- rủi ro, sự kiện, đối chiếu, nguồn ---- */
$('#risk').innerHTML=(D.rui_ro||[]).map(r=>`<div><b>${esc(r.muc)}</b><p>${esc(r.noi_dung)}${chips(r.nguon)}</p></div>`).join('')||'<div><p>Chưa có.</p></div>';
(function(){const L={tat_ca:'Tất cả',ket_qua:'Kết quả',no:'Nợ, trái phiếu',von:'Vốn, cổ phần',quan_tri:'Quản trị',mo_rong:'Mở rộng',tai_cau_truc:'Tái cấu trúc',thoai_von:'Thoái vốn',lich_su:'Lịch sử',phap_ly:'Pháp lý'};
 const ev=[...(D.su_kien||[])].sort((a,b)=>b.ngay.localeCompare(a.ngay));let cur='tat_ca';const dt=s=>s.split('-').reverse().join('/');
 const draw=()=>{$('#tl').innerHTML=ev.filter(e=>cur==='tat_ca'||e.loai===cur).map(e=>`<li data-l="${e.loai}"><time datetime="${e.ngay}">${dt(e.ngay)} · ${esc(L[e.loai]||e.loai)}</time>${esc(e.noi_dung)}${chips(e.nguon)}</li>`).join('')};
 const types=['tat_ca',...new Set(ev.map(e=>e.loai))];
 $('#tfil').innerHTML=types.map(t=>`<button data-t="${t}" aria-pressed="${t===cur}">${L[t]||t}</button>`).join('');
 $('#tfil').onclick=e=>{const b=e.target.closest('button');if(!b)return;cur=b.dataset.t;$('#tfil').querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.t===cur));draw()};draw()})();
$('#dc').innerHTML=(D.doi_chieu||[]).map(d=>`<div class="dc"><h3>${esc(d.chi_tieu)}</h3><ul>${d.cac_so.map(([v,w,k])=>`<li><b>${esc(v)}</b> — ${esc(w)}${chip(k)}</li>`).join('')}</ul><p>${esc(d.ket_luan)}</p></div>`).join('')||'<p class="note">Chưa phát hiện nguồn nào lệch nhau trong các số đã thu thập.</p>';
$('#gap').innerHTML=(D.chua_co||[]).map(x=>`<li>${esc(x)}</li>`).join('');
(function(){const ks=Object.keys(S);const by=d3.rollup(ks,v=>v.length,k=>S[k].loai);
 $('#srccap').textContent=`${ks.length} nguồn: `+[...by].sort((a,b)=>b[1]-a[1]).map(([k,v])=>`${v} ${k.toLowerCase()}`).join(', ')+'.';
 $('#srcl').innerHTML=ks.map(k=>`<li><a href="${esc(S[k].url)}" target="_blank" rel="noopener">${esc(S[k].ten)}</a><small>${esc(S[k].ngay)} · ${esc(S[k].loai)}</small></li>`).join('')})();
const others=LIST.filter(c=>c.tep&&c.ma!==D.ma);
$('#foot').innerHTML='Bản đồ doanh nghiệp · '+esc(D.ten)+' · cập nhật '+esc(D.phien_ban.split('-').reverse().join('/'))+'. Chỉ dùng thông tin đã công bố công khai; không phải khuyến nghị đầu tư. Dữ liệu: <a href="data/dn/'+esc(item.tep)+'">'+esc(item.tep)+'</a> · <a href="docs/cau-truc-du-lieu.md">cấu trúc dữ liệu</a>'+(others.length?'<br>Hồ sơ khác: '+others.map(c=>`<a href="?ma=${c.ma}">${c.ma}</a>`).join(' · '):'');

/* ---- Báo cáo trong 60 giây (Issue #59) ---- */
(function(){
 const root=$('#tom-tat-60s');if(!root)return;
 const LCT=D.luu_chuyen_tien||null, WF=D.thac_nuoc||null;
 const signed=(v,d=0)=>v==null?'—':(v>0?'+':v<0?'−':'')+fmt(Math.abs(v),d);
 const parseDelta=s=>{
  if(!s)return null;
  const m=String(s).match(/([+\-−]\s*\d+(?:[.,]\d+)?\s*%)/);
  if(m){const t=m[1].replace(/\s+/g,'');return{txt:t,up:!t.startsWith('-')&&!t.startsWith('−')}}
  const m2=String(s).match(/(tăng|giảm)\s+(\d+(?:[.,]\d+)?\s*%)/i);
  if(m2){const up=/tăng/i.test(m2[1]);return{txt:(up?'+':'−')+m2[2],up}}
  const m3=String(s).match(/gấp\s+(\d+(?:[.,]\d+)?)\s*lần/i);
  if(m3)return{txt:'×'+m3[1],up:true};
  return null;
 };
 const findKpi=(re,fb)=>{
  const all=[...(TC.chinh||[]),...(TC.kqkd||[])];
  return all.find(f=>re.test(f.chi_tieu||''))||fb||null;
 };
 const yoyFromQuy=()=>{
  const q=TC.quy||[];if(q.length<5)return null;
  const last=q[q.length-1], m=String(last.ky||'').match(/^(Q\d)\/(\d{4})$/);
  if(!m)return null;
  const prev=q.find(x=>x.ky===`${m[1]}/${+m[2]-1}`);
  if(!prev||!prev.gia_tri)return null;
  const p=(last.gia_tri-prev.gia_tri)/Math.abs(prev.gia_tri)*100;
  return{txt:`${p>=0?'+':'−'}${fmt(Math.abs(p),1)}% svck`,up:p>=0};
 };

 /* Danh sách cảnh khả dụng (ẩn cảnh Sankey/Thác nước nếu hồ sơ chưa có khóa) */
 const scenes=[{id:'nums',label:'Ba con số'}];
 if(LCT)scenes.push({id:'sankey',label:'Tiền đến & đi'});
 if(WF&&WF.buoc&&WF.buoc.length)scenes.push({id:'waterfall',label:'Thác nước lợi nhuận'});
 scenes.push({id:'own',label:'Ai sở hữu'});
 scenes.push({id:'risk',label:'Điều cần để ý'});

 const perSceneMs=Math.round(60000/scenes.length);
 let idx=0, staticMode=rm, playing=!rm, timer=null, tStart=0, rafProg=0, activeDet='dau_tu';
 if(LCT&&LCT.chi_tiet){
  const cats=['kinh_doanh','dau_tu','tai_chinh'].filter(k=>LCT.chi_tiet[k]?.length);
  if(cats.length){
   cats.sort((a,b)=>Math.abs(LCT[b]||0)-Math.abs(LCT[a]||0));
   activeDet=cats[0];
  }
 }

 root.innerHTML=`<div class="s60-wrap${staticMode?' s60-static':''}" id="s60-wrap">
  <div class="s60-prog" id="s60-prog">${scenes.map((sc,i)=>`<div class="s60-seg" data-i="${i}" title="${esc(sc.label)}"><i></i></div>`).join('')}</div>
  <div class="s60-head">
   <div class="s60-title"><span class="s60-badge">60s</span><h2>Báo cáo trong 60 giây · ${esc(C.ngan||D.ma||D.ten)}</h2></div>
   <div class="s60-ctrl">
    <button type="button" id="s60-prev" aria-label="Cảnh trước">← Trước</button>
    <button type="button" class="pri" id="s60-play">${playing?'⏸ Tạm dừng':'▶ Tự chạy'}</button>
    <button type="button" id="s60-next" aria-label="Cảnh sau">Sau →</button>
    <button type="button" id="s60-static" aria-pressed="${staticMode}" title="Bật/tắt chế độ xem tĩnh">${staticMode?'Chế độ tĩnh':'Xem tĩnh'}</button>
   </div>
  </div>
  <div class="s60-tabs" id="s60-tabs" role="tablist" aria-label="Các cảnh báo cáo 60 giây">${scenes.map((sc,i)=>`<button type="button" class="s60-tab" role="tab" data-i="${i}" aria-selected="${i===0}"><b>${i+1}</b><span>${esc(sc.label)}</span></button>`).join('')}</div>
  <div class="s60-stage" id="s60-stage" aria-live="polite"></div>
 </div>`;

 const wrap=$('#s60-wrap'),stage=$('#s60-stage'),playBtn=$('#s60-play'),staticBtn=$('#s60-static');
 const segs=[...root.querySelectorAll('.s60-seg')],tabs=[...root.querySelectorAll('.s60-tab')];

 function animateCount(el,target,dec){
  if(staticMode||target==null||!Number.isFinite(target)){el.textContent=fmt(target,dec);return}
  const t0=performance.now(),dur=720;
  function step(now){
   const p=Math.min(1,(now-t0)/dur),e=1-Math.pow(1-p,3);
   el.textContent=fmt(target*e,dec);
   if(p<1)requestAnimationFrame(step);
   else el.textContent=fmt(target,dec);
  }
  requestAnimationFrame(step);
 }

 function renderNums(){
  const revStep=WF?.buoc?.[0];
  const patStep=WF?.buoc?.[WF.buoc.length-1];
  const kRev=findKpi(/doanh thu|thu nhập lãi/i,(TC.chinh||[])[0]);
  const kPat=findKpi(/lợi nhuận sau thuế|lãi ròng|lnst/i,(TC.chinh||[])[1]);
  const kCf=findKpi(/dòng tiền|lưu chuyển|vốn chủ|tổng tài sản/i,(TC.chinh||[])[2]);
  const cards=[];
  if(revStep){
   cards.push({l:`${revStep[0]} (${WF.ky})`,v:revStep[1],u:WF.don_vi||'tỷ đồng',delta:parseDelta(kRev?.ghi_chu)||yoyFromQuy(),sub:kRev?.ghi_chu||'',src:WF.nguon});
  }else if(kRev){
   cards.push({l:`${kRev.chi_tieu} (${kRev.ky})`,v:kRev.gia_tri,u:kRev.don_vi||'tỷ đồng',delta:parseDelta(kRev.ghi_chu)||yoyFromQuy(),sub:kRev.ghi_chu||'',src:kRev.nguon});
  }
  if(patStep){
   const meTxt=WF.co_dong_me!=null?`Cổ đông công ty mẹ: ${fmt(WF.co_dong_me)} ${WF.don_vi||'tỷ đồng'}`:(kPat?.ghi_chu||'');
   cards.push({l:`${patStep[0]} (${WF.ky})`,v:patStep[1],u:WF.don_vi||'tỷ đồng',delta:parseDelta(kPat?.ghi_chu),sub:meTxt,src:WF.nguon});
  }else if(kPat){
   cards.push({l:`${kPat.chi_tieu} (${kPat.ky})`,v:kPat.gia_tri,u:kPat.don_vi||'tỷ đồng',delta:parseDelta(kPat.ghi_chu),sub:kPat.ghi_chu||'',src:kPat.nguon});
  }
  if(LCT){
   const dlt=LCT.kinh_doanh>=0?{txt:'Dương',up:true}:{txt:'Âm',up:false};
   cards.push({l:`Dòng tiền kinh doanh (${LCT.ky})`,v:LCT.kinh_doanh,u:LCT.don_vi||'tỷ đồng',delta:dlt,sub:`Tiền cuối kỳ: ${fmt(LCT.tien_cuoi_ky)} ${LCT.don_vi||'tỷ đồng'}`,src:LCT.nguon});
  }else if(kCf){
   cards.push({l:`${kCf.chi_tieu} (${kCf.ky})`,v:kCf.gia_tri,u:kCf.don_vi||'tỷ đồng',delta:parseDelta(kCf.ghi_chu),sub:kCf.ghi_chu||'',src:kCf.nguon});
  }
  const en=isEn();
  const leadNums=en
   ?`<b>Three core numbers</b> capturing scale, profitability, and operating cash flow for ${esc(D.ten)} in the latest disclosed period.`
   :`<b>Ba con số cốt lõi</b> phản ánh quy mô hoạt động, khả năng sinh lời và dòng tiền thực của ${esc(D.ten)} trong kỳ công bố gần nhất.`;
  stage.innerHTML=`<div class="s60-scene">
   <p class="s60-lead">${leadNums}</p>
   <div class="s60-kpis">${cards.map((c,i)=>`<div class="s60-kpi">
    <div class="kl">${esc(c.l)}</div>
    <div class="kv"><span data-cnt="${i}">${fmt(c.v)}</span><small>${esc(c.u)}</small></div>
    <div class="kd">${c.delta?`<span class="s60-delta ${c.delta.up?'up':'dn'}">${c.delta.up?'▲':'▼'} ${esc(c.delta.txt)}</span>`:''}${c.sub?`<span>${esc(c.sub)}</span>`:''}${chips(c.src)}</div>
   </div>`).join('')}</div>
   <div class="s60-foot"><span>${en?'Every figure links to its primary public filing.':'Mọi con số đều gắn nguồn công bố bấm được.'}</span><a class="s60-jump" href="#tai-chinh">${en?'See full financials ↓':'Xem chi tiết tài chính ↓'}</a></div>
  </div>`;
  cards.forEach((c,i)=>{const el=stage.querySelector(`[data-cnt="${i}"]`);if(el)animateCount(el,c.v,Number.isInteger(c.v)?0:1)});
 }

 function renderSankey(){
  const en=isEn(), u=en&&(LCT.don_vi==='tỷ đồng'||!LCT.don_vi)?'VND bn':(LCT.don_vi||'tỷ đồng');
  const rawFlows=[
   {k:'kinh_doanh',n:en?'Operating':'Kinh doanh',v:LCT.kinh_doanh||0},
   {k:'dau_tu',n:en?'Investing':'Đầu tư',v:LCT.dau_tu||0},
   {k:'tai_chinh',n:en?'Financing':'Tài chính',v:LCT.tai_chinh||0},
   {k:'ty_gia',n:en?'FX impact':'Chênh lệch tỷ giá',v:LCT.chenh_lech_ty_gia||0}
  ].filter(f=>Math.abs(f.v)>0);

  const leftItems=[{k:'dau_ky',n:en?'Opening cash':'Tiền đầu kỳ',v:Math.max(0,LCT.tien_dau_ky||0),col:'var(--gold)'}];
  const rightItems=[];
  rawFlows.forEach(f=>{
   if(f.v>=0)leftItems.push({k:f.k,n:f.n,v:f.v,col:'var(--up)'});
   else rightItems.push({k:f.k,n:f.n,v:Math.abs(f.v),col:'var(--risk)'});
  });
  rightItems.push({k:'cuoi_ky',n:en?'Ending cash':'Tiền cuối kỳ',v:Math.max(0,LCT.tien_cuoi_ky||0),col:'var(--gold)'});

  const pool=Math.max(d3.sum(leftItems,d=>d.v),d3.sum(rightItems,d=>d.v),1);
  const W=760,H=296,barW=16,lx=195,cx=372,rx=550,topY=24,poolH=230,gap=14;

  const layoutSide=(items)=>{
   const avail=poolH-(items.length-1)*gap;
   let y=topY;
   return items.map(it=>{
    const h=Math.max(16,(it.v/pool)*avail);
    const o={...it,y,h};y+=h+gap;return o;
   });
  };
  const L=layoutSide(leftItems), R=layoutSide(rightItems);
  const cTop=topY, cH=poolH;
  let cyL=cTop, cyR=cTop;
  const ribPath=(x0,y0,h0,x1,y1,h1)=>{
   const mx=(x0+x1)/2;
   return `M${x0},${y0} C${mx},${y0} ${mx},${y1} ${x1},${y1} L${x1},${y1+h1} C${mx},${y1+h1} ${mx},${y0+h0} ${x0},${y0+h0} Z`;
  };
  const leftRibs=L.map(it=>{
   const ch=(it.v/pool)*cH;const p=ribPath(lx+barW,it.y,it.h,cx,cyL,ch);cyL+=ch;return{...it,p};
  });
  const rightRibs=R.map(it=>{
   const ch=(it.v/pool)*cH;const p=ribPath(cx+barW,cyR,ch,rx,it.y,it.h);cyR+=ch;return{...it,p};
  });

  const diffEnd=(LCT.tien_cuoi_ky||0)-(LCT.tien_dau_ky||0);
  const leadTxt=en
   ?`Period <b>${esc(LCT.ky)}</b>: investing cash flow <b>${signed(LCT.dau_tu)} ${esc(u)}</b>, operating <b>${signed(LCT.kinh_doanh)}</b>, financing <b>${signed(LCT.tai_chinh)}</b>. Ending cash ${diffEnd<0?'fell':'rose'} from <b>${fmt(LCT.tien_dau_ky)}</b> to <b>${fmt(LCT.tien_cuoi_ky)} ${esc(u)}</b>.`
   :`Kỳ <b>${esc(LCT.ky)}</b>: dòng tiền đầu tư <b>${signed(LCT.dau_tu)} ${esc(u)}</b>, kinh doanh <b>${signed(LCT.kinh_doanh)}</b>, tài chính <b>${signed(LCT.tai_chinh)}</b>. Tiền cuối kỳ ${diffEnd<0?'giảm':'tăng'} từ <b>${fmt(LCT.tien_dau_ky)}</b> ${diffEnd<0?'xuống':'lên'} <b>${fmt(LCT.tien_cuoi_ky)} ${esc(u)}</b>.`;

  const detCats=[
   {k:'kinh_doanh',n:en?'Operating':'Kinh doanh',v:LCT.kinh_doanh},
   {k:'dau_tu',n:en?'Investing':'Đầu tư',v:LCT.dau_tu},
   {k:'tai_chinh',n:en?'Financing':'Tài chính',v:LCT.tai_chinh}
  ].filter(c=>LCT.chi_tiet?.[c.k]?.length);

  stage.innerHTML=`<div class="s60-scene">
   <p class="s60-lead">${leadTxt}</p>
   <div class="s60-svg-box">
    <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Sơ đồ Sankey lưu chuyển tiền tệ ${esc(LCT.ky)}">
     <text x="${lx+barW}" y="14" text-anchor="end" style="fill:var(--mute);font-size:11px;font-weight:600">${en?'CASH INFLOWS':'NGUỒN TIỀN VÀO'}</text>
     <text x="${cx+barW/2}" y="14" text-anchor="middle" style="fill:var(--mute);font-size:11px;font-weight:600">${en?'CASH POOL':'QUỸ TIỀN'} (${fmt(pool)})</text>
     <text x="${rx}" y="14" text-anchor="start" style="fill:var(--mute);font-size:11px;font-weight:600">${en?'USES & ENDING CASH':'TIỀN ĐI ĐÂU &amp; CUỐI KỲ'}</text>
     ${leftRibs.map(r=>`<path d="${r.p}" fill="${r.col}" fill-opacity=".28" stroke="${r.col}" stroke-opacity=".45" stroke-width="1" data-cat="${esc(r.k)}" style="cursor:${LCT.chi_tiet?.[r.k]?'pointer':'default'}"><title>${esc(r.n)}: ${fmt(r.v)} ${esc(u)}</title></path>`).join('')}
     ${rightRibs.map(r=>`<path d="${r.p}" fill="${r.col}" fill-opacity=".28" stroke="${r.col}" stroke-opacity=".45" stroke-width="1" data-cat="${esc(r.k)}" style="cursor:${LCT.chi_tiet?.[r.k]?'pointer':'default'}"><title>${esc(r.n)}: ${r.k==='cuoi_ky'?fmt(r.v):'−'+fmt(r.v)} ${esc(u)}</title></path>`).join('')}
     ${L.map(r=>`<rect x="${lx}" y="${r.y}" width="${barW}" height="${r.h}" rx="3" fill="${r.col}"/><text x="${lx-8}" y="${r.y+r.h/2-2}" text-anchor="end" style="fill:var(--ink);font-size:12.5px;font-weight:600">${esc(r.n)}</text><text x="${lx-8}" y="${r.y+r.h/2+12}" text-anchor="end" style="fill:${r.col};font-family:var(--mono);font-size:11.5px;font-weight:600">${r.k==='dau_ky'?fmt(r.v):'+'+fmt(r.v)}</text>`).join('')}
     <rect x="${cx}" y="${cTop}" width="${barW}" height="${cH}" rx="4" fill="var(--ink)" fill-opacity=".85"/>
     ${R.map(r=>`<rect x="${rx}" y="${r.y}" width="${barW}" height="${r.h}" rx="3" fill="${r.col}"/><text x="${rx+barW+8}" y="${r.y+r.h/2-2}" text-anchor="start" style="fill:var(--ink);font-size:12.5px;font-weight:600">${esc(r.n)}</text><text x="${rx+barW+8}" y="${r.y+r.h/2+12}" text-anchor="start" style="fill:${r.col};font-family:var(--mono);font-size:11.5px;font-weight:600">${r.k==='cuoi_ky'?fmt(r.v):'−'+fmt(r.v)}</text>`).join('')}
    </svg>
   </div>
   ${detCats.length?`<div class="s60-sankey-ribs" id="s60-rib-btns">${detCats.map(c=>`<button type="button" class="s60-rib-btn" data-cat="${c.k}" aria-pressed="${c.k===activeDet}"><span>${esc(c.n)}</span><span style="font-family:var(--mono);color:${c.v>=0?'var(--up)':'var(--risk)'}">${signed(c.v)}</span></button>`).join('')}</div><div class="s60-det" id="s60-det"></div>`:''}
   <div class="s60-foot"><span>${en?`Unit: ${esc(u)} · Click any flow to inspect breakdown.`:`Đơn vị: ${esc(u)} · Bấm từng dòng để xem chi tiết cấu phần.`}${chips(LCT.nguon)}</span><span>${en?'Balanced: opening + 3 flows = closing':'Cân đối: đầu kỳ + 3 dòng = cuối kỳ'}</span></div>
  </div>`;

  const renderDet=cat=>{
   const rows=LCT.chi_tiet?.[cat];if(!rows||!rows.length)return;
   activeDet=cat;
   stage.querySelectorAll('.s60-rib-btn').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cat===cat));
   const mx=Math.max(1,...rows.map(r=>Math.abs(r[1])));
   const box=$('#s60-det');if(!box)return;
   box.innerHTML=rows.map(([nm,val])=>{
    const pct=Math.max(3,Math.round(Math.abs(val)/mx*100));
    const pos=val>=0;
    return `<div class="s60-det-row"><span class="s60-det-lbl" title="${esc(nm)}">${esc(nm)}</span><span class="s60-det-val ${pos?'pos':'neg'}">${signed(val)}</span><div class="s60-det-trk"><div class="s60-det-bar" style="width:${pct}%;background:${pos?'var(--up)':'var(--risk)'}"></div></div></div>`;
   }).join('');
  };
  if(detCats.length){
   renderDet(activeDet);
   stage.querySelectorAll('[data-cat]').forEach(el=>el.addEventListener('click',()=>{
    const c=el.dataset.cat;if(LCT.chi_tiet?.[c]){pause();renderDet(c)}
   }));
  }
 }

 function renderWaterfall(){
  const en=isEn(), u=en&&(WF.don_vi==='tỷ đồng'||!WF.don_vi)?'VND bn':(WF.don_vi||'tỷ đồng'), steps=WF.buoc||[];
  const items=[];let run=0;
  steps.forEach(([name,val],i)=>{
   const isFirst=i===0,isLast=i===steps.length-1;
   let y0,y1;
   if(isFirst||isLast){y0=0;y1=val;if(isFirst)run=val}
   else{y0=run;y1=run+val;run=y1}
   const col=(isFirst||isLast)?'var(--gold)':(val>=0?'var(--up)':'var(--risk)');
   items.push({name,val,y0,y1,col,isTotal:isFirst||isLast});
  });
  const lo=Math.min(0,...items.flatMap(d=>[d.y0,d.y1]))*1.08;
  const hi=Math.max(1,...items.flatMap(d=>[d.y0,d.y1]))*1.14;
  const W=760,H=300,m={t:30,r:18,b:62,l:58};
  const x=d3.scaleBand(items.map((_,i)=>i),[m.l,W-m.r]).padding(.26);
  const y=d3.scaleLinear([lo,hi],[H-m.b,m.t]).nice();
  const shortLbl=s=>{
   const map={'Chi phí bán hàng và quản lý':en?['SG&A','expenses']:['Chi phí BH','& quản lý'],'Tài chính, liên doanh liên kết':en?['Finance &','associates']:['Tài chính,','LDLK'],'Doanh thu, chi phí tài chính':en?['Net','finance']:['Tài chính','thuần'],'Lợi nhuận sau thuế':en?['Net','profit']:['LN sau thuế'],'Doanh thu thuần':en?['Net','revenue']:['Doanh thu','thuần'],'Giá vốn':en?['COGS']:['Giá vốn'],'Lợi nhuận khác':en?['Other','profit']:['LN khác'],'Thuế':en?['Tax']:['Thuế'],'Dự phòng rủi ro':en?['Risk','provisions']:['Dự phòng','rủi ro']};
   if(map[s])return map[s];
   const words=s.split(' ');if(words.length<=2)return[s];
   const mid=Math.ceil(words.length/2);return[words.slice(0,mid).join(' '),words.slice(mid).join(' ')];
  };
  const rev=steps[0]?.[1]||0, pat=steps[steps.length-1]?.[1]||0;
  const margin=rev?((pat/rev)*100):null;

  let conns='';
  for(let i=0;i<items.length-1;i++){
   const a=items[i],b=items[i+1];
   const yConn=y(a.y1);
   conns+=`<line x1="${x(i)+x.bandwidth()}" x2="${x(i+1)}" y1="${yConn}" y2="${yConn}" stroke="var(--line-hi)" stroke-dasharray="3 3"/>`;
  }

  const wfLead=en
   ?`<b>From revenue to net profit (${esc(WF.ky)}):</b> each step adds or deducts before closing at <b>${fmt(pat)} ${esc(u)}</b> net profit.`
   :`<b>Từ doanh thu xuống lợi nhuận (${esc(WF.ky)}):</b> mỗi bậc cho thấy phần cộng thêm hoặc khấu trừ trước khi khép về <b>${esc(steps[steps.length-1]?.[0]||'Lợi nhuận sau thuế')} ${fmt(pat)} ${esc(u)}</b>.`;

  stage.innerHTML=`<div class="s60-scene">
   <p class="s60-lead">${wfLead}</p>
   <div class="s60-svg-box">
    <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Biểu đồ thác nước lợi nhuận ${esc(WF.ky)}">
     ${y.ticks(4).map(tk=>`<line x1="${m.l}" x2="${W-m.r}" y1="${y(tk)}" y2="${y(tk)}" stroke="var(--line)"/><text x="${m.l-8}" y="${y(tk)+4}" text-anchor="end" style="fill:var(--mute);font-family:var(--mono);font-size:11px">${tk>=1e4||tk<=-1e4?fmt(tk/1000,0)+'k':fmt(tk,0)}</text>`).join('')}
     <line x1="${m.l}" x2="${W-m.r}" y1="${y(0)}" y2="${y(0)}" stroke="var(--line-hi)" stroke-width="1.2"/>
     ${conns}
     ${items.map((d,i)=>{
      const top=y(Math.max(d.y0,d.y1)),bot=y(Math.min(d.y0,d.y1)),bh=Math.max(3,bot-top);
      const valTxt=d.isTotal?fmt(d.val):signed(d.val);
      const lines=shortLbl(d.name);
      return `<g class="s60-wf-bar"><rect x="${x(i)}" y="${top}" width="${x.bandwidth()}" height="${bh}" rx="3" fill="${d.col}"><title>${esc(d.name)}: ${valTxt} ${esc(u)}</title></rect>
       <text x="${x(i)+x.bandwidth()/2}" y="${top-7}" text-anchor="middle" style="fill:${d.isTotal?'var(--ink)':d.col};font-family:var(--mono);font-size:11.5px;font-weight:700">${valTxt}</text>
       <text x="${x(i)+x.bandwidth()/2}" y="${H-m.b+17}" text-anchor="middle" style="fill:var(--mute);font-size:11px">${lines.map((ln,li)=>`<tspan x="${x(i)+x.bandwidth()/2}" dy="${li?13:0}">${esc(ln)}</tspan>`).join('')}</text></g>`;
     }).join('')}
    </svg>
   </div>
   <div class="s60-wf-list">${items.map(d=>`<div class="s60-wf-li"><span>${esc(d.name)}</span><b style="color:${d.isTotal?'var(--ink)':d.col}">${d.isTotal?fmt(d.val):signed(d.val)}</b></div>`).join('')}</div>
   <div class="s60-wf-meta">
    ${margin!=null?`<span>${en?'Net profit margin:':'Biên lợi nhuận ròng:'} <b>${fmt(margin,1)}%</b></span>`:''}
    ${WF.co_dong_me!=null?`<span>${en?'Parent shareholders:':'Cổ đông công ty mẹ:'} <b>${fmt(WF.co_dong_me)} ${esc(u)}</b></span>`:''}
    <span>${en?'Unit:':'Đơn vị:'} ${esc(u)}${chips(WF.nguon)}</span>
   </div>
  </div>`;
 }

 function renderOwn(){
  const en=isEn();
  const ubo=owners(CID).slice(0,5);
  const direct=[...shs.filter(r=>r.ty_le!=null)].sort((a,b)=>b.ty_le-a.ty_le).slice(0,5);
  const subs=[...(outO.get(CID)||[])].filter(r=>r.ty_le!=null).sort((a,b)=>b.ty_le-a.ty_le).slice(0,5);
  const ownLead=en
   ?`<b>Layered ownership chain:</b> from ultimate beneficial owners through direct shareholders to key subsidiaries of ${esc(C.ngan||D.ten)}.`
   :`<b>Chuỗi sở hữu theo lớp:</b> đi từ chủ sở hữu hưởng lợi cuối cùng, qua các cổ đông lớn trực tiếp đến những công ty con trọng yếu của ${esc(C.ngan||D.ten)}.`;
  stage.innerHTML=`<div class="s60-scene">
   <p class="s60-lead">${ownLead}</p>
   <div class="s60-layers">
    <div class="s60-layer"><h4>${en?'Layer 1 · Ultimate Look-Through':'Lớp 1 · Tính xuyên cuối cùng'}</h4>${ubo.length?`<ul class="s60-ol">${ubo.map(([p,v])=>`<li><div class="top-r"><span>${esc(label(p))}</span><b>${fmt(v*100,2)}%</b></div><div class="obar"><i style="width:${Math.min(100,v*100)}%"></i></div></li>`).join('')}</ul>`:`<p class="note">${en?'No individual or state entity large enough for look-through.':'Chưa có cá nhân/nhà nước đủ lớn để tính xuyên.'}</p>`}</div>
    <div class="s60-layer"><h4>${en?'Layer 2 · Direct Shareholders':'Lớp 2 · Cổ đông trực tiếp'}</h4>${direct.length?`<ul class="s60-ol">${direct.map(r=>`<li><div class="top-r"><span>${esc(label(E.get(r.tu)))}</span><b>${fmt(r.ty_le,2)}%</b></div><div class="obar"><i style="width:${Math.min(100,r.ty_le)}%"></i></div><div>${chips(r.nguon)}</div></li>`).join('')}</ul>`:`<p class="note">${en?'No major shareholder list available.':'Chưa có danh sách cổ đông lớn.'}</p>`}</div>
    <div class="s60-layer"><h4>${en?'Layer 3 · Key Subsidiaries & Associates':'Lớp 3 · Công ty con &amp; liên kết'}</h4>${subs.length?`<ul class="s60-ol">${subs.map(r=>`<li><div class="top-r"><span>${esc(label(E.get(r.den)))}</span><b>${fmt(r.ty_le,1)}%</b></div><div class="obar"><i style="width:${Math.min(100,r.ty_le)}%"></i></div><div>${chips(r.nguon)}</div></li>`).join('')}</ul>`:`<p class="note">${en?'No key subsidiaries with disclosed stakes.':'Chưa có công ty con trọng yếu công bố tỷ lệ.'}</p>`}</div>
   </div>
   <div class="s60-foot"><span>${esc(K.ghi_chu||(en?'Look-through multiplies stakes across intermediate holdings.':'Nhân tỷ lệ qua từng lớp công ty trung gian.'))}${chips(K.nguon)}</span><a class="s60-jump" href="#ban-do">${en?'Open interactive ownership map ↓':'Mở bản đồ quan hệ tương tác ↓'}</a></div>
  </div>`;
 }

 function renderRisk(){
  const en=isEn(), cards=[];
  (D.rui_ro||[]).slice(0,3).forEach(r=>cards.push({cls:'',tag:en?'Disclosed risks':'Rủi ro nêu trong nguồn',title:r.muc,body:r.noi_dung,src:r.nguon}));
  const N=D.no_vay;
  if(N){
   const liveBonds=(N.trai_phieu||[]).filter(b=>String(b.trang_thai||'').startsWith('Đang'));
   const dSummary=N.co_cau?.chu_thich||(N.co_cau?.tong?`Tổng nợ vay ${fmt(N.co_cau.tong)} tỷ tại ${N.co_cau.ky}.`:'');
   const bSummary=liveBonds.length?`${liveBonds.length} lô trái phiếu đang lưu hành (đáo hạn gần nhất: ${liveBonds[0].dao_han||'—'}).`:'';
   if(dSummary||bSummary)cards.push({cls:'debt',tag:en?'Debt & maturities':'Nợ vay & đáo hạn',title:en?'Debt & bond structure':'Cơ cấu nợ vay và trái phiếu',body:[dSummary,bSummary].filter(Boolean).join(' '),src:N.co_cau?.nguon||N.nguon_tp});
  }
  (D.doi_chieu||[]).slice(0,2).forEach(d=>cards.push({cls:'diff',tag:en?'Source discrepancy':'Đối chiếu nguồn lệch',title:d.chi_tieu,body:d.ket_luan,src:(d.cac_so||[]).map(x=>x[2]).filter(Boolean)}));
  stage.innerHTML=`<div class="s60-scene">
   <p class="s60-lead">${en?'<b>Key points to watch before deciding:</b> disclosed risks, debt maturities, and figures that differ across filings.':'<b>Điều cần để ý trước khi ra quyết định:</b> tổng hợp các rủi ro được nêu, áp lực nợ đáo hạn và những con số khác nhau giữa các nguồn.'}</p>
   <div class="s60-risks">${cards.length?cards.map(c=>`<div class="s60-rcard ${c.cls}"><span class="rt">${esc(c.tag)}</span><h4>${esc(c.title)}</h4><p>${esc(c.body)}${chips(c.src)}</p></div>`).join(''):`<p class="note">${en?'No risk flags or source discrepancies recorded.':'Chưa ghi nhận cảnh báo rủi ro hoặc số liệu lệch nguồn.'}</p>`}</div>
   <div class="s60-foot"><span>${en?'Not investment advice · Verify original filings via source chips.':'Không phải khuyến nghị đầu tư · Đối chiếu văn bản gốc qua chấm nguồn.'}</span><a class="s60-jump" href="#rui-ro">${en?'See all risks & reconciliations ↓':'Xem đầy đủ rủi ro &amp; đối chiếu ↓'}</a></div>
  </div>`;
 }

 function updateChrome(){
  const en=isEn();
  tabs.forEach((t,i)=>t.setAttribute('aria-selected',i===idx));
  segs.forEach((s,i)=>{
   s.classList.toggle('done',i<idx);
   const bar=s.querySelector('i');
   if(bar)bar.style.width=i<idx?'100%':(i===idx&&staticMode?'100%':'0%');
  });
  $('#s60-prev').textContent=en?'← Prev':'← Trước';
  $('#s60-next').textContent=en?'Next →':'Sau →';
  playBtn.textContent=playing?(en?'⏸ Pause':'⏸ Tạm dừng'):(en?'▶ Auto-play':'▶ Tự chạy');
  staticBtn.setAttribute('aria-pressed',staticMode);
  staticBtn.textContent=staticMode?(en?'Static mode':'Chế độ tĩnh'):(en?'Static view':'Xem tĩnh');
  wrap.classList.toggle('s60-static',staticMode);
 }

 function tickProg(){
  if(!playing||staticMode)return;
  const p=Math.min(100,((performance.now()-tStart)/perSceneMs)*100);
  const bar=segs[idx]?.querySelector('i');if(bar)bar.style.width=p.toFixed(1)+'%';
  if(p<100)rafProg=requestAnimationFrame(tickProg);
 }

 function schedule(){
  clearTimeout(timer);cancelAnimationFrame(rafProg);
  if(!playing||staticMode)return;
  tStart=performance.now();
  rafProg=requestAnimationFrame(tickProg);
  timer=setTimeout(()=>{idx=(idx+1)%scenes.length;show(idx,true)},perSceneMs);
 }

 function pause(){playing=false;clearTimeout(timer);cancelAnimationFrame(rafProg);updateChrome()}
 function play(){staticMode=false;playing=true;updateChrome();schedule()}

 function show(i,keepPlay){
  idx=(i+scenes.length)%scenes.length;
  if(!keepPlay)pause();else updateChrome();
  const id=scenes[idx].id;
  if(id==='nums')renderNums();
  else if(id==='sankey')renderSankey();
  else if(id==='waterfall')renderWaterfall();
  else if(id==='own')renderOwn();
  else renderRisk();
  if(playing&&!staticMode)schedule();
 }

 $('#s60-prev').onclick=()=>show(idx-1,false);
 $('#s60-next').onclick=()=>show(idx+1,false);
 playBtn.onclick=()=>playing?pause():play();
 staticBtn.onclick=()=>{staticMode=!staticMode;if(staticMode)pause();updateChrome();show(idx,false)};
 tabs.forEach(t=>t.onclick=()=>show(+t.dataset.i,false));
 segs.forEach(s=>s.onclick=()=>show(+s.dataset.i,false));
 root.addEventListener('keydown',e=>{
  if(e.key==='ArrowRight'){e.preventDefault();show(idx+1,false)}
  else if(e.key==='ArrowLeft'){e.preventDefault();show(idx-1,false)}
 });
 addEventListener('dv:lang',()=>{updateChrome();show(idx,false)});
 const openBtn=$('#open-60s');
 if(openBtn)openBtn.onclick=()=>{root.scrollIntoView({behavior:staticMode?'auto':'smooth',block:'start'});show(0,true);if(!staticMode)play()};
 show(0,playing);
})();

const secs=[...document.querySelectorAll('main section')],nav=[...document.querySelectorAll('#secnav a')];
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)nav.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))})},{rootMargin:'-40% 0px -55% 0px'});secs.forEach(s=>io.observe(s));
})();
