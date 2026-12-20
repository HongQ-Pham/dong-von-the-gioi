import re,json,time,sys,concurrent.futures as c,subprocess
sys.path.insert(0,'scripts')
from imf import get
# khoản vay IMF: một lần, từng nước
def f(k):
    try:h=get(f'https://www.imf.org/external/np/fin/tad/extarr2.aspx?memberKey1={k}&date1key=2026-11-30',60).decode('utf8','replace')
    except Exception as e:return k,None,str(e)[:50]
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','|',re.sub(r'<script.*?</script>','',h,flags=re.S))).replace('&nbsp;',' ');t=re.sub(r'(\| ?)+','|',t)
    n=re.search(r'<title>\s*(.*?)\s*</title>',h,re.S);return k,(n[1] if n else ''),t[t.find('TSV tips'):][:6000]
t0=time.time()
with c.ThreadPoolExecutor(8) as p:R=list(p.map(f,range(5,1110,5)))
json.dump(R,open('out/imfvay.json','w'));print('@@ vay',round(time.time()-t0),'s',sum(1 for x in R if x[1] and 'Arrangement' in x[2]),[x[1] for x in R if x[1]][:6],[x for x in R if not x[1]][:3],flush=True)
