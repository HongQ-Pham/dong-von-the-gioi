import urllib.request,time,re,io,gzip,json,concurrent.futures as c
import pandas as pd
I="https://api.imf.org/external/sdmx/2.1/data/IMF.STA,"
B="https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/"
def get(u,t=240):
    e=None
    for i in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (compatible; dia-cau-dong-von/1.0)","Accept":"*/*"}),timeout=t) as r:return r.read()
        except Exception as x:e=x;time.sleep(3)
    raise RuntimeError(str(e)+(e.read()[:200].decode('utf8','replace') if hasattr(e,'read') else ''))
def imf(flow,key,q):
    b=get(f"{I}{flow}/{key}?{q}").decode();out=[]
    for m in re.finditer(r'<Series ([^>]*)>(.*?)</Series>',b,re.S):
        a=dict(re.findall(r'(\w+)="([^"]*)"',m[1]));o=[(x,float(y)) for x,y in re.findall(r'TIME_PERIOD="([^"]+)" OBS_VALUE="([-\d.eE+]+)"',m[2])]
        if o:out.append((a,o))
    return len(b),out
def show(n,f):
    t=time.time()
    try:r=f();print('@@',n,round(time.time()-t,1),'s |',str(r)[:1500],flush=True)
    except Exception as e:print('@@',n,'ERR',str(e)[:300],flush=True)
show('bopnet',lambda:[(a['BOP_ACCOUNTING_ENTRY'],a['INDICATOR'],round(o[-1][1]/1e6)) for a,o in imf('BOP','VNM....Q','startPeriod=2026-Q2')[1] if a['INDICATOR'] in('D_F','P_F','CAB','G','R_F','EO','CA','O_F') or 'NET' in a['BOP_ACCOUNTING_ENTRY']])
show('qnT',lambda:sorted({(a['INDICATOR'],a['PRICE_TYPE'],a['S_ADJUSTMENT'],a['TYPE_OF_TRANSFORMATION']) for a,_ in imf('QNEA','USA+IDN+PHL+MYS+SGP.B1GQ....Q','startPeriod=2026-Q1')[1]}))
show('qnall',lambda:(lambda o:(len(o),len({a['COUNTRY'] for a,_ in o}),sorted({x[-1][0] for _,x in o})[-4:]))(imf('QNEA','.B1GQ.Q..XDC.Q','startPeriod=2024-Q1')[1]))
def lbs():
    b=get('https://stats.bis.org/api/v1/data/WS_LBS_D_PUB/Q.S.C.A.TO1.A.5J.A..A..N?startPeriod=2026-Q2&format=csv');open('out/lbs.csv.gz','wb').write(gzip.compress(b));return len(b),b.count(b'\n')
show('lbs',lbs)
def lbst():
    b=get('https://stats.bis.org/api/v1/data/WS_LBS_D_PUB/Q.S.C.A.TO1.A.5J.A.5A.A..N?startPeriod=2023-Q4&format=csv');open('out/lbst.csv.gz','wb').write(gzip.compress(b));return len(b),b.count(b'\n')
show('lbst',lbst)
def arr():
    h=get('https://www.imf.org/external/np/fin/tad/countrylist.aspx').decode('utf8','replace');m=dict(re.findall(r'memberKey1=(\d+)[^"]*"[^>]*>([^<]+)',h));return len(m),list(m.items())[:5],re.findall(r'href="([^"]*memberKey[^"]*)"',h)[:3],len(h)
show('arrlist',arr)
def ev():
    L=[x.rstrip('\n').split('|') for x in open('scripts/sukien.txt')]
    P={}
    def f(u):
        try:return u,re.sub(r'<[^>]+>','',__import__('html').unescape(get(u,40).decode('utf8','replace')))
        except Exception as e:return u,'ERR '+str(e)[:80]
    with c.ThreadPoolExecutor(4) as p:P=dict(p.map(f,{x[3] for x in L}))
    r=[]
    for y,n,t,u,k in L:
        b=P[u].replace('\xa0',' ');r.append([y,n,t,u,k,'ERR' if b.startswith('ERR') else int(k.lower() in b.lower()),int(y in b),b[:60] if b.startswith('ERR') else ''])
    json.dump(r,open('out/ev.json','w'),ensure_ascii=False);return [x[0]+' '+x[3][-50:]+' '+str(x[5:]) for x in r if x[5]!=1 or x[6]!=1]
show('ev',ev)
