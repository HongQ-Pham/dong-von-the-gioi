/* Giá chạy trực tiếp: trình duyệt của người xem nối thẳng tới VPS, CNBC, Binance (dự phòng Coinbase). Không qua máy chủ nào của trang.
   Song.want(['v:FPT','c:.SPX','b:BTC']) để chọn mã; Song.on(f) để nghe; Song.q[mã]={p,d,pc,o,h,l,v,r,t,live,tre} */
(function(){
const q={},L=new Set(),W={v:new Set(),i:new Set(),c:new Set(),b:new Set()},st={v:{},c:{},b:{}};
const IDX={VNINDEX:'10',VN30:'11',VNXALL:'12',HNX:'02',UPCOM:'03'},IDR=Object.fromEntries(Object.entries(IDX).map(a=>a.reverse()));
const num=s=>{if(s==null||s==='')return null;const v=parseFloat(String(s).replace(/[,%+]/g,''));return isFinite(v)?v:null};
const vn=()=>{const d=new Date(Date.now()+252e5);return {w:d.getUTCDay(),m:d.getUTCHours()*60+d.getUTCMinutes()}};
const openVN=()=>{const x=vn();return x.w>0&&x.w<6&&x.m>=525&&x.m<=910};
// nghỉ cuối tuần của thị trường thế giới: từ 5 giờ sáng thứ Bảy đến 4 giờ sáng thứ Hai, giờ Việt Nam
const openTG=()=>{const x=vn();return !(x.w===0||x.w===6&&x.m>=330||x.w===1&&x.m<240)};
let pend=new Set(),raf=0;
function put(k,n){const o=q[k];if(o&&n.t&&o.t&&n.t<o.t-1000&&o.src===n.src)return;n.dir=o&&o.p!==n.p?Math.sign(n.p-o.p):0;if(o&&n.dir===0&&o.t===n.t&&o.v===n.v&&o.pc===n.pc)return;q[k]=Object.assign({},o,n,{g:Date.now()});pend.add(k);if(!raf)raf=setTimeout(()=>{raf=0;const s=pend;pend=new Set();for(const f of L)try{f(s)}catch(e){console.error(e)}},120)}
const ok=(n)=>{st[n]={ok:Date.now(),err:0}},bad=(n,e)=>{const s=st[n];s.err=(s.err||0)+1;s.msg=String(e).slice(0,80);for(const f of L)try{f(new Set())}catch(_){}};
async function J(u){const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);try{const r=await fetch(u,{signal:c.signal,cache:'no-store'});if(!r.ok)throw Error('HTTP '+r.status);return await r.json()}finally{clearTimeout(t)}}
/* Việt Nam */
const gioVN=s=>{const m=/^(\d\d):(\d\d):(\d\d)/.exec(s||'');if(!m)return null;const d=new Date(Date.now()+252e5);d.setUTCHours(+m[1],+m[2],+m[3],0);let t=d.getTime()-252e5;while(t>Date.now()+6e4||[0,6].includes(new Date(t+252e5).getUTCDay()))t-=864e5;return t};
async function vps(){const jobs=[];if(W.i.size)jobs.push(J('https://bgapidatafeed.vps.com.vn/getlistindexdetail/'+[...W.i].map(k=>IDX[k]).filter(Boolean).join(',')).then(a=>{for(const x of a||[]){if(!x||!x.cIndex)continue;const k=IDR[x.mc],g=(x.ot||'').split('|'),d=x.cIndex-x.oIndex;put('i:'+k,{p:x.cIndex,r:x.oIndex,d,pc:x.oIndex?d/x.oIndex*100:null,v:x.vol,gt:x.value,up:+g[3]||0,dn:+g[4]||0,eq:+g[5]||0,t:gioVN(x.time),src:'VPS',live:openVN()})}}));
 const S=[...W.v];for(let i=0;i<S.length;i+=60)jobs.push(J('https://bgapidatafeed.vps.com.vn/getliststockdata/'+S.slice(i,i+60).join(',')).then(a=>{for(const x of a||[]){if(!x||!x.sym)continue;const r=+x.r,p=+x.lastPrice||r,d=p-r;put('v:'+x.sym,{p,r,d,pc:r?d/r*100:null,h:+x.highPrice||null,l:+x.lowPrice||null,o:+x.openPrice||null,c:+x.c,f:+x.f,v:(+x.lot||0)*10,nn:(+x.fBVol||0)-(+x.fSVolume||0),cho:!+x.lastPrice,b:[x.g1,x.g2,x.g3].map(y=>(y||'').split('|').slice(0,2).map(Number)),s:[x.g4,x.g5,x.g6].map(y=>(y||'').split('|').slice(0,2).map(Number)),src:'VPS',live:openVN()})}}));
 await Promise.all(jobs);if(jobs.length)ok('v')}
/* thế giới */
const tC=s=>{if(!s)return [null,0];if(s.length===10)return [Date.parse(s+'T21:00:00Z'),1];const m=/^(.{19}).*?([+-]\d\d):?(\d\d)$/.exec(s);return [m?Date.parse(m[1]+m[2]+':'+m[3]):Date.parse(s),0]};
async function cnbc(){const S=[...W.c],jobs=[];for(let i=0;i<S.length;i+=30)jobs.push(J('https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&symbols='+encodeURIComponent(S.slice(i,i+30).join('|'))).then(j=>{let a=j.FormattedQuoteResult.FormattedQuote;if(!Array.isArray(a))a=[a];for(const x of a){const p=num(x.last);if(p==null)continue;const r=num(x.previous_day_closing);let [t,ng]=tC(x.last_time);const we=t?new Date(t).getUTCDay():1;if(ng&&(we===6||we===0))t-=(we===6?1:2)*864e5;const d=r!=null&&r!==p?p-r:null;put('c:'+x.symbol,{p,r,d:d==null&&openTG()?0:d,pc:d==null?openTG()?0:null:d/r*100,o:num(x.open)||null,h:num(x.high)||null,l:num(x.low)||null,v:num(x.volume),yh:num(x.yrhiprice),yl:num(x.yrloprice),t,ng,tre:x.realTime!=='true',live:!ng&&Date.now()-t<(x.realTime==='true'?6e5:27e5),src:'CNBC',ten:x.name})}}));
 await Promise.all(jobs);if(jobs.length)ok('c')}
/* CNBC từ chối máy này thì vàng, bạc lấy từ gold-api.com; phần còn lại dùng số 30 phút của trang */
async function kimLoai(){if((st.c.err||0)<2||document.hidden)return;for(const [k,a] of [['c:XAU=','XAU'],['c:XAG=','XAG']])if(W.c.has(k.slice(2)))try{const x=await J('https://api.gold-api.com/price/'+a),r=q[k]&&q[k].r||null,t=Date.parse(x.updatedAt);put(k,{p:x.price,r,d:r?x.price-r:null,pc:r?(x.price/r-1)*100:null,t,ng:0,live:openTG()&&Date.now()-t<3e5,tre:false,src:'gold-api.com'})}catch(e){}}
setInterval(kimLoai,15e3);
/* tiền mã hóa */
let ws=null,wsK='',wsLast=0,cb=false;const CBASE=new Set('BTC ETH SOL XRP DOGE ADA AVAX LINK DOT LTC BCH SUI NEAR UNI XLM'.split(' '));
function bIn(k,p,o,h,l,v,t,src){if(p>0)put('b:'+k,{p,r:o,d:p-o,pc:o?(p/o-1)*100:null,o,h,l,v,t,live:true,src});wsLast=Date.now();ok('b')}
function sock(){const K=[...W.b].sort().join();if(!K||document.hidden){if(ws){ws.onclose=null;ws.close();ws=null;wsK=''}return}
 if(ws&&wsK===K&&Date.now()-wsLast<15e3)return;if(ws){ws.onclose=null;try{ws.close()}catch(e){}if(wsK===K&&Date.now()-wsLast>=15e3)cb=!cb}wsK=K;wsLast=Date.now();
 try{if(!cb){ws=new WebSocket('wss://data-stream.binance.vision/stream?streams='+K.split(',').map(k=>k.toLowerCase()+'usdt@ticker').join('/'));ws.onmessage=e=>{const x=JSON.parse(e.data).data;if(x&&x.s)bIn(x.s.replace(/USDT$/,''),+x.c,+x.o,+x.h,+x.l,+x.q,x.E,'Binance')}}
 else{ws=new WebSocket('wss://ws-feed.exchange.coinbase.com');ws.onopen=()=>ws.send(JSON.stringify({type:'subscribe',product_ids:K.split(',').filter(k=>CBASE.has(k)).map(k=>k+'-USD'),channels:['ticker']}));const lt={};ws.onmessage=e=>{const x=JSON.parse(e.data);if(x.type!=='ticker')return;const k=x.product_id.slice(0,-4),n=Date.now();if(n-(lt[k]||0)<500)return;lt[k]=n;bIn(k,+x.price,+x.open_24h,+x.high_24h,+x.low_24h,x.volume_24h*x.price,Date.parse(x.time),'Coinbase')}}
 ws.onclose=()=>{ws=null;wsK='';cb=!cb;bad('b','đứt kết nối');setTimeout(sock,2500)}}catch(e){cb=!cb;bad('b',e)}}
/* nhịp: nhanh khi thị trường mở và trang đang được nhìn; chậm khi đóng; lỗi thì giãn dần */
const T={v:{f:vps,n:0,w:()=>W.v.size+W.i.size,fast:()=>openVN()?3e3:12e4},c:{f:cnbc,n:0,w:()=>W.c.size,fast:()=>openTG()?5e3:12e4}};
async function tick(){if(document.hidden)return;for(const k in T){const x=T[k];if(x.run||!x.w()||Date.now()<x.n)continue;x.run=true;x.f().catch(e=>bad(k,e)).finally(()=>{x.run=false;const e=st[k].err||0;x.n=Date.now()+(e===1||e===2?3e3:e?Math.min(12e4,x.fast()*2**e):x.fast())})}}
setInterval(tick,500);setInterval(sock,2000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden){T.v.n=T.c.n=0;tick()}sock()});
window.Song={q,st,Y:{"^GSPC": ".SPX", "^DJI": ".DJI", "^IXIC": ".IXIC", "^NDX": ".NDX", "^RUT": ".RUT", "^GSPTSE": ".GSPTSE", "^BVSP": ".BVSP", "^MXX": ".MXX", "^FTSE": ".FTSE", "^GDAXI": ".GDAXI", "^FCHI": ".FCHI", "FTSEMIB.MI": ".FTMIB", "^IBEX": ".IBEX", "^SSMI": ".SSMI", "^AEX": ".AEX", "^BSESN": ".BSESN", "^SET.BK": ".SETI", "^KLSE": ".KLSE", "^STI": ".STI", "^JKSE": ".JKSE", "PSEI.PS": ".PSI", "000001.SS": ".SSEC", "^HSI": ".HSI", "^TWII": ".TWII", "^KS11": ".KS11", "^N225": ".N225", "^AXJO": ".AXJO", "^NZ50": ".NZ50", "XU100.IS": ".XU100", "^TASI.SR": ".TASI", "^VIX": ".VIX", "DX-Y.NYB": ".DXY", "^IRX": "US3M", "^FVX": "US5Y", "^TNX": "US10Y", "^TYX": "US30Y", "US2Y": "US2Y", "EURUSD=X": "EUR=", "GBPUSD=X": "GBP=", "JPY=X": "JPY=", "CNY=X": "CNY=", "KRW=X": "KRW=", "TWD=X": "TWD=", "INR=X": "INR=", "THB=X": "THB=", "IDR=X": "IDR=", "MYR=X": "MYR=", "SGD=X": "SGD=", "HKD=X": "HKD=", "VND=X": "VND=", "GC=F": "@GC.1", "SI=F": "@SI.1", "HG=F": "@HG.1", "BZ=F": "@LCO.1", "CL=F": "@CL.1", "NG=F": "@NG.1", "KC=F": "@KC.1", "ZR=F": "@RR.1", "XAU": "XAU="},openVN,openTG,on:f=>L.add(f),off:f=>L.delete(f),now(){T.v.n=T.c.n=0;tick();sock()},
 want(keys,add){if(!add)for(const s of Object.values(W))s.clear();for(const k of keys){const s=W[k[0]];if(s)s.add(k.slice(2))}T.v.n=T.c.n=0;tick();sock()},
 /* nến cho biểu đồ: [giây, mở, cao, thấp, đóng, khối lượng] */
 async nen(k,r){const a=k.slice(2),now=Math.floor(Date.now()/1e3);
  if(k[0]==='b'){const [i,n]={'1D':['5m',288],'5D':['30m',240],'1M':['4h',186],'3M':['12h',180],'1Y':['1d',365],'5Y':['1w',260]}[r];return (await J(`https://data-api.binance.vision/api/v3/klines?symbol=${a}USDT&interval=${i}&limit=${n}`)).map(x=>[x[0]/1e3,+x[1],+x[2],+x[3],+x[4],+x[7]])}
  if(k[0]==='v'||k[0]==='i'){const [i,d]={'1D':['1',6],'5D':['5',10],'1M':['D',32],'3M':['D',93],'1Y':['D',366],'5Y':['D',1830]}[r],j=await J(`https://dchart-api.vndirect.com.vn/dchart/history?resolution=${i}&symbol=${a}&from=${now-d*86400}&to=${now}`);let B=(j.t||[]).map((t,x)=>[t,j.o[x],j.h[x],j.l[x],j.c[x],j.v[x]]);if(r==='1D'&&B.length){const ng=t=>Math.floor((t+25200)/86400),z=ng(B[B.length-1][0]);B=B.filter(x=>ng(x[0])===z)}if(r==='5D'){const s=[...new Set(B.map(x=>Math.floor((x[0]+25200)/86400)))].slice(-5);B=B.filter(x=>s.includes(Math.floor((x[0]+25200)/86400)))}return B}
  const f={'1D':'1D','5D':'5D','1M':'1M','3M':'1M','1Y':'1Y','5Y':'5Y'}[r],cut={'1M':32,'3M':93,'1Y':366,'5Y':1830}[r],j=await J(`https://ts-api.cnbc.com/harmony/app/charts/${f}.json?symbol=${encodeURIComponent(a)}`);
  let B=(j.barData&&j.barData.priceBars||[]).map(x=>[Math.floor(x.tradeTimeinMills/1e3),+x.open,+x.high,+x.low,+x.close,+x.volume||0]).filter(x=>x[4]>0);
  // CNBC chèn vạch phẳng lẻ loi sau giờ đóng cửa: bỏ
  while(!cut&&B.length>2&&B[B.length-1][0]-B[B.length-2][0]>10800)B.pop();if(cut)B=B.filter(x=>x[0]>now-cut*86400);return B.sort((x,y)=>x[0]-y[0]).filter((x,i,A)=>!i||x[0]>A[i-1][0])}};
})();
