import urllib.request,time,re,concurrent.futures as c
I="https://api.imf.org/external/sdmx/2.1/"
U=dict(gmd1="https://www.globalmacrodata.com/GMD_2026_09.csv",gmd2="https://www.globalmacrodata.com/GMD_2026_06.csv",gmd3="https://www.globalmacrodata.com/GMD_2026_03.csv",gmd4="https://www.globalmacrodata.com/GMD_2025_12.csv",gmd5="https://www.globalmacrodata.com/GMD_2025_09.csv",gmdv="https://raw.githubusercontent.com/KMueller-Lab/Global-Macro-Database/refs/heads/main/data/helpers/versions.csv",gmdsite="https://www.globalmacrodata.com/data.html",gmdhome="https://www.globalmacrodata.com/",
gmdapi="https://api.github.com/repos/KMueller-Lab/Global-Macro-Database/contents",
jst="https://www.macrohistory.net/database/",
imf_flows=I+"dataflow/IMF.STA",imf_qnea=I+"datastructure/IMF.STA/DSD_QNEA",
qnea=I+"data/IMF.STA,QNEA/VNM....Q?startPeriod=2025-Q1",qnea2=I+"data/IMF.STA,QNEA/THA.B1GQ...Q?startPeriod=2025-Q1",
il=I+"data/IMF.STA,IL/VNM...M?startPeriod=2026-01",il2=I+"data/IMF.STA,IL/THA...M?startPeriod=2026-06",
itg=I+"data/IMF.STA,ITG/VNM...M?startPeriod=2026-06",cpi=I+"data/IMF.STA,CPI/VNM.CPI._T.YOY_PCH_PA_PT.M?startPeriod=2026-01",mfsir=I+"data/IMF.STA,MFS_IR/VNM...M?startPeriod=2026-06",er=I+"data/IMF.STA,ER/VNM...M?startPeriod=2026-06",bop=I+"data/IMF.STA,BOP/VNM....Q?startPeriod=2026-Q1",
lbs="https://stats.bis.org/api/v1/data/WS_LBS_D_PUB/Q.S.C.A.TO1.A.5J.A..A.VN.N?startPeriod=2025-Q4&format=csv",lbs0="https://stats.bis.org/api/v1/data/WS_LBS_D_PUB/Q.S.C.A.TO1.A.5J.A.5A.A.VN.N?startPeriod=2025-Q4&format=csv",
cbpol="https://stats.bis.org/api/v1/data/WS_CBPOL/M.?startPeriod=1880&format=csv",xru="https://stats.bis.org/api/v1/data/WS_XRU/A...A?startPeriod=1880&format=csv",tc="https://stats.bis.org/api/v1/data/WS_TC/Q..P.A.M.770.A?startPeriod=2025-Q3&format=csv",spp="https://stats.bis.org/api/v1/data/WS_SPP/Q..R.771?startPeriod=2026-Q1&format=csv",dsr="https://stats.bis.org/api/v1/data/WS_CREDIT_GAP/Q....?startPeriod=2026-Q1&format=csv",
arr="https://www.imf.org/external/np/fin/tad/extarr11.aspx?memberKey1=ZZZZ&date1key=2026-11-30",mem="https://www.imf.org/external/np/sec/memdir/memdate.htm",wto="https://www.wto.org/english/thewto_e/whatis_e/tif_e/org6_e.htm",
wbdb="https://api.worldbank.org/v2/country/VNM/indicator/NY.GDP.MKTP.KD.ZG?format=json&per_page=3",wbgem="https://api.worldbank.org/v2/sources?format=json&per_page=100",wbres="https://api.worldbank.org/v2/country/VNM/indicator/TOTRESV?source=15&format=json&per_page=3&date=2026M01:2026M12",
weo="https://www.imf.org/external/datamapper/api/v1/NGDPD/VNM",cdis="https://api.imf.org/external/sdmx/2.1/data/IMF.STA,DIP/VNM...A?startPeriod=2024",
vndmac="https://api-finfo.vndirect.com.vn/v4/macro_indicators?size=5",lv="https://www.imf.org/-/media/Files/Publications/WP/2018/datasets/wp18206.ashx")
def f(k):
    t=time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(U[k],headers={"User-Agent":"Mozilla/5.0 (compatible; dia-cau-dong-von/1.0)","Accept":"*/*"}),timeout=90) as r:
            b=r.read(3000000);return k,r.status,len(b),round(time.time()-t,1),b.decode('utf8','replace'),r.headers.get('content-length')
    except Exception as e:return k,'ERR',0,round(time.time()-t,1),str(e)+(e.read()[:300].decode('utf8','replace') if hasattr(e,'read') else ''),''
with c.ThreadPoolExecutor(6) as p:
    for k,s,n,t,b,cl in p.map(f,U):
        x=re.sub(r'\s+',' ',b)
        if k=='imf_flows':x=' '.join(re.findall(r'<\w*:?Dataflow [^>]*\bid="(\w+)"',b))
        if k=='imf_qnea':x=' '.join(re.findall(r'<\w*:?(?:Time)?Dimension [^>]*\bid="(\w+)"[^>]*position="(\d+)"',b) and [a for a,_ in re.findall(r'Dimension [^>]*?id="(\w+)"()',b)])+x[:200]
        if k in('gmdhome','gmdsite','jst'):x=' '.join(re.findall(r'(?:href|src)="([^"]*(?:csv|xlsx|dta|GMD|download)[^"]*)"',b))[:900]+' || '+x[:100]
        if k in('qnea','qnea2','il','il2','itg','cpi','mfsir','er','bop','cdis'):x=' '.join(re.findall(r'<Series[^>]*>',b)[:6])+' N='+str(b.count('<Series'))+' last:'+' '.join(re.findall(r'<Obs[^>]*>',b)[-2:])
        print('@@',k,s,n,cl,t,'|',x[:1100])
