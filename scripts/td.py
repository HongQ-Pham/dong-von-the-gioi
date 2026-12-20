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
def gmd():
    for f in('GMD_2026_09.csv','GMD.csv','GMD_2026_06.csv','GMD_2026_09.dta'):
        try:
            b=get(B+f);d=pd.read_csv(io.BytesIO(b),low_memory=False) if f.endswith('csv') else pd.read_stata(io.BytesIO(b));d.to_csv('out/gmd.csv.gz',index=False);v=d[d.ISO3=='VNM']
            return f,len(b),d.shape,list(d.columns),v.iloc[-3:].to_dict('records')[0]
        except Exception as e:print('  ',f,str(e)[:150])
show('gmd',gmd)
def s(flow,key,q,cols):
    def g():
        n,o=imf(flow,key,q);cs={a['COUNTRY'] for a,_ in o};v=[(a.get(cols),x[-1]) for a,x in o if a['COUNTRY']=='VNM'];return n,len(o),'nước',len(cs),'VNM',v[:12],'mới nhất',sorted({x[-1][0] for a,x in o})[-3:]
    return g
show('cpiA',s('CPI','.CPI._T.YOY_PCH_PA_PT.A','startPeriod=1940','INDEX_TYPE'))
show('cpiM',s('CPI','.CPI._T.YOY_PCH_PA_PT.M','startPeriod=2024-01','INDEX_TYPE'))
show('qnea',s('QNEA','VNM+THA+USA.B1GQ....Q','startPeriod=2025-Q1','TYPE_OF_TRANSFORMATION'))
show('qneaV',lambda:[(a['INDICATOR'],a['PRICE_TYPE'],a['S_ADJUSTMENT'],a['TYPE_OF_TRANSFORMATION'],o[-1]) for a,o in imf('QNEA','VNM.....Q','startPeriod=2025-Q1')[1]][:12])
show('il',lambda:[(a['INDICATOR'],a['UNIT'],o[-1]) for a,o in imf('IL','VNM...M','startPeriod=2026-01')[1]])
show('ilall',s('IL','.RXF11_REVS.USD.M','startPeriod=2024-01','INDICATOR'))
show('itgM',s('ITG','...M','startPeriod=2024-01','INDICATOR'))
show('itgA',s('ITG','...A','startPeriod=1945','INDICATOR'))
show('erA',s('ER','.XDC_USD.PA_RT.A','startPeriod=1940','INDICATOR'))
show('erM',s('ER','.XDC_USD.PA_RT.M','startPeriod=2024-01','INDICATOR'))
show('bopV',lambda:[(a['BOP_ACCOUNTING_ENTRY'],a['INDICATOR'],o[-1]) for a,o in imf('BOP','VNM....Q','startPeriod=2026-Q1')[1]])
show('mfsir',lambda:[(a,o[-1]) for a,o in imf('MFS_IR','VNM..M','startPeriod=2026-06')[1]][:8])
def pink():
    h=get('https://www.worldbank.org/en/research/commodity-markets').decode('utf8','replace');u=[x for x in re.findall(r'href="([^"]+\.xlsx)"',h)];a=[x for x in u if 'Annual' in x][0];b=get(a);x=pd.read_excel(io.BytesIO(b),sheet_name=None,header=None);k=[n for n in x if 'Nominal' in n][0];x[k].to_csv('out/pink.csv',index=False,header=False);return u,list(x),x[k].iloc[:8,:8].values.tolist(),x[k].iloc[-1,:8].tolist()
show('pink',pink)
def jst():
    h=get('https://www.macrohistory.net/database/').decode('utf8','replace');u='https://www.macrohistory.net'+re.search(r'(/app/download/[^"]+JSTdatasetR6\.xlsx[^"]*)',h)[1];d=pd.read_excel(io.BytesIO(get(u)));d.to_csv('out/jst.csv.gz',index=False);return d.shape,list(d.columns)
show('jst',jst)
def keep(n,u):
    def g():
        b=get(u);open('out/'+n,'wb').write(b);return len(b)
    return g
show('cbpol',lambda:open('out/cbpol.csv.gz','wb').write(gzip.compress(get('https://stats.bis.org/api/v1/data/WS_CBPOL/M.?startPeriod=1880&format=csv'))))
show('arr',keep('arr.html','https://www.imf.org/external/np/fin/tad/extarr11.aspx?memberKey1=ZZZZ&date1key=2026-11-30'))
show('mem',keep('mem.html','https://www.imf.org/external/np/sec/memdir/memdate.htm'))
show('wto',keep('wto.html','https://www.wto.org/english/thewto_e/whatis_e/tif_e/org6_e.htm'))
show('arrV',keep('arrV.html','https://www.imf.org/external/np/fin/tad/extarr2.aspx?memberKey1=1040&date1key=2026-11-30'))
