import json,sys,time,statistics as st,concurrent.futures as c
sys.path.insert(0,'scripts')
from imf import get
L=lambda f:json.load(open('d/'+f+'.json'))
A=[x['a'] for x in L('countries')['f']];mac=L('macro');T=L('cap_totals');H=L('history');N=json.load(open('out/nam.json'))
def P(*a):print('@@',*a,flush=True)
def dm(k):return json.loads(get(f'https://www.imf.org/external/datamapper/api/v1/{k}'))['values'][k]
def wb(k):
    o={}
    for pg in range(1,9):
        r=json.loads(get(f'https://api.worldbank.org/v2/country/all/indicator/{k}?format=json&per_page=20000&page={pg}&date=1960:2026'))
        for x in r[1] or []:
            if x['value'] is not None:o.setdefault(x['countryiso3code'],{})[int(x['date'])]=x['value']
        if pg>=r[0]['pages']:break
    return o
def ss(ten,ta,ng,nguong,tuong=True,ys=range(1980,2027),val=lambda v:v):
    """ta(a,y) so với ng[a][y]; tuong: lệch tương đối hay điểm"""
    n=0;bad=[];d=[]
    for a in ng:
        for y in ys:
            v=ng[a].get(y) if y in ng[a] else ng[a].get(str(y));t=ta(a,y)
            if v is None or t is None:continue
            v=val(v);n+=1;e=abs(t/v-1) if tuong and v else abs(t-v);d.append(e)
            if e>nguong:bad.append((round(e,3),a,y,t,round(v,3)))
    bad.sort(reverse=True);P(ten,'so',n,'điểm; lệch quá ngưỡng',len(bad),f'({len(bad)/max(n,1):.1%})','trung vị',round(st.median(d),4) if d else None,'| nặng:',bad[:6],'| VN/lớn:',[b for b in bad if b[1] in('VNM','USA','CHN','JPN','DEU','GBR','IND','KOR','THA','IDN')][:8])
ix={a:str(i) for i,a in enumerate(A)}
def M(k):
    def f(a,y):
        s=mac['c'].get(ix.get(a,''),{}).get(k);i=y-mac['y0'];return s[i] if s and 0<=i<len(s) else None
    return f
def Na(k):
    def f(a,y):
        s=N['c'].get(a,{}).get(k);i=y-s[0]+1 if s else 0;return s[i] if s and 1<=i<len(s) else None
    return f
try:
    for k,w,ng,tu in(('y','NGDPD',.02,1),('g','NGDP_RPCH',.3,0),('i','PCPIPCH',.3,0),('u','LUR',.3,0),('d','GGXWDG_NGDP',1.5,0),('c','BCA_NGDPD',.5,0),('p','NGDPDPC',.02,1)):ss('A macro '+k+' vs IMF',M(k),dm(w),ng,bool(tu))
except Exception as e:P('A lỗi',e)
for k,w,ng,tu,v in(('gdp','NY.GDP.MKTP.CD',.05,1,lambda v:v/1e9),('g','NY.GDP.MKTP.KD.ZG',1,0,float),('inf','FP.CPI.TOTL.ZG',1,0,float),('un','SL.UEM.TOTL.ZS',1.5,0,float),('ca','BN.CAB.XOKA.GD.ZS',1.5,0,float),('xk','NE.EXP.GNFS.CD',.1,1,lambda v:v/1e9),('fx','PA.NUS.FCRF',.05,1,float),('pc','NY.GDP.PCAP.KD',.07,1,float)):
    try:ss('B năm '+k+' vs World Bank',Na(k),wb(w),ng,bool(tu),range(1960,2026),v)
    except Exception as e:P('B',k,'lỗi',e)
def tot(k,j):
    def f(a,y):
        s=T.get(ix.get(a,''),{}).get(k)
        if not s:return None
        r=s.get(str(y)) if isinstance(s,dict) else None
        if isinstance(s,list):
            for x in s:
                if isinstance(x,list) and x and x[0]==y:r=x;break
        return (r[j] if isinstance(r,list) and len(r)>j else r) if r is not None else None
    return f
P('cap_totals VNM',str(T[ix['VNM']])[:900])
P('history VNM p cuối',H['c']['VNM']['p'][-6:],'k',H['c']['VNM']['k'][-6:])
try:
    ss('E dân số vs World Bank',lambda a,y:(H['c'].get(a,{}).get('p') or [None]*147)[y-1880],wb('SP.POP.TOTL'),.04,True,range(1960,2026),lambda v:v/1e6)
    ss('E điện/người vs World Bank',lambda a,y:(H['c'].get(a,{}).get('k') or [None]*147)[y-1880] if (H['c'].get(a,{}).get('s') or 'x'*147)[y-1880] in 'mac' else None,wb('EG.USE.ELEC.KH.PC'),.2,True,range(1971,2024))
except Exception as e:P('E lỗi',e)
for k in('BX.KLT.DINV.CD.WD','BX.TRF.PWKR.CD.DT'):
    w=wb(k);P(k,'VNM',{y:round(v/1e9,2) for y,v in w['VNM'].items() if y>2018},'IND',{y:round(v/1e9,1) for y,v in w['IND'].items() if y>2021})
