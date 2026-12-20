import urllib.request,urllib.parse,json,time
H={'User-Agent':'Mozilla/5.0 Chrome/131','Origin':'https://hongq-pham.github.io'}
def g(n,u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25);b=r.read().decode();j=json.loads(b);B=j['barData']['priceBars'] if 'barData' in j else j.get('t') if isinstance(j,dict) else j;print('@@',n,'CORS',r.headers.get('access-control-allow-origin'),len(b),len(B),str(B[:1])[:170],str(B[-1:])[:170],flush=True)
    except Exception as e:print('@@',n,'LỖI',str(e)[:90],flush=True)
for s in('.SPX','@LCO.1','EUR=','US10Y','.N225','XAU='):
    for t in('1D','5D','1M','3M','1Y','5Y') if s in('.SPX','@LCO.1') else('1D','1M','1Y'):g(s+t,f'https://ts-api.cnbc.com/harmony/app/charts/{t}.json?symbol='+urllib.parse.quote(s))
n=int(time.time())
for s in('VN30','HNX','UPCOM','FPT'):
    for r,d in((1,4),(5,8),('D',400)):g(f'vnd {s}{r}',f'https://dchart-api.vndirect.com.vn/dchart/history?resolution={r}&symbol={s}&from={n-d*86400}&to={n}')
for s in['BTC','ETH','BNB','SOL','XRP','DOGE','ADA','TRX','AVAX','LINK','DOT','LTC','BCH','TON','SUI','PAXG','HYPE','NEAR','UNI','XLM']:
    try:
        x=json.loads(urllib.request.urlopen(f'https://data-api.binance.vision/api/v3/ticker/24hr?symbol={s}USDT').read());print('@@',s,x['lastPrice'],x['quoteVolume'],time.time()*1000-x['closeTime'])
    except Exception as e:print('@@',s,e)
