import urllib.request,time,json,re,concurrent.futures as c
n=int(time.time());Y="https://query1.finance.yahoo.com/v8/finance/chart/"
U={'y_'+s:Y+urllib.request.quote(s)+'?range=5d&interval=1d' for s in('BZ=F','CL=F','GC=F','DX-Y.NYB','VND=X','EURUSD=X','^DJI','^NDX','^RUT','HG=F','BTC-USD','^VNINDEX.VN','THB=X')}
U.update(stooq="https://stooq.com/q/l/?s=^spx+^dji+^ndq+^nkx+^hsi+^dax+^ukx+xauusd+eurusd+usdjpy+usdvnd+cb.f+cl.f+gc.f+dx.f+10yusy.b&f=sd2t2ohlcvp&h&e=csv",
cnbc="https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols=.SPX%7C.DJI%7C.IXIC%7C.N225%7C.HSI%7C.FTSE%7C.GDAXI%7C.FCHI%7C.SSEC%7C.KS11%7C.STI%7C.VIX%7C.DXY%7CUS10Y%7CEUR%3D%7CJPY%3D%7CVND%3D%7CXAU%3D%7C%40LCO.1%7C%40CL.1%7C%40GC.1%7CBTC.CB%3D%7CCNY%3D%7CKRW%3D&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json",
vnd1=f"https://dchart-api.vndirect.com.vn/dchart/history?resolution=1&symbol=VNINDEX&from={n-4*86400}&to={n}",vnd2=f"https://dchart-api.vndirect.com.vn/dchart/history?resolution=D&symbol=VN30&from={n-9*86400}&to={n}",
vndm="https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date&size=8&q=code:VNINDEX,VN30,HNX,UPCOM~date:gte:2026-12-16",
sjc="https://sjc.com.vn/GoldPrice/Services/PriceService.ashx",sjcx="https://sjc.com.vn/xml/tygiavang.xml",pnj="https://edge-api.pnj.io/ecom-frontend/v1/get-gold-price?zone=00",
inv="https://www.investing.com/indices/vn",nasdaqapi="https://api.nasdaq.com/api/quote/SPX/info?assetclass=index",ecbsdw="https://data-api.ecb.europa.eu/service/data/EXR/D.USD+JPY+GBP+CNY.EUR.SP00.A?lastNObservations=2&format=csvdata",lbma="https://prices.lbma.org.uk/json/gold_pm.json",eia="https://www.eia.gov/dnav/pet/hist_xls/RBRTEd.xls",
coingecko="https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true&include_last_updated_at=true",coinbase="https://api.exchange.coinbase.com/products/BTC-USD/stats")
def f(k):
    try:
        with urllib.request.urlopen(urllib.request.Request(U[k],headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36","Accept":"*/*"}),timeout=30) as r:return k,r.status,r.read().decode('utf8','replace')
    except Exception as e:return k,'ERR',str(e)[:200]
with c.ThreadPoolExecutor(4) as p:
    for k,s,b in p.map(f,U):
        if k.startswith('y_') and s==200:
            r=json.loads(b)['chart']['result'][0];m=r['meta'];b=str({x:m.get(x) for x in('shortName','regularMarketPrice','regularMarketTime','chartPreviousClose','previousClose','regularMarketDayHigh')})+str([round(x,3) if x else x for x in r['indicators']['quote'][0]['close']])+str([time.strftime('%d',time.gmtime(t)) for t in r['timestamp']])
        if k=='cnbc' and s==200:
            j=json.loads(b);b=' ; '.join(f"{x.get('symbol')} {x.get('shortName') or x.get('name')} {x.get('last')} {x.get('change_pct')} {x.get('last_time')}" for x in j['FormattedQuoteResult']['FormattedQuote'])
        if k=='lbma' and s==200:b=b[-200:]
        if k=='vnd1' and s==200:j=json.loads(b);b=str([(x,j[x][-2:]) for x in j if isinstance(j[x],list) and j[x]])
        print('@@',k,s,'|',re.sub(r'\s+',' ',b)[:2600],flush=True)
