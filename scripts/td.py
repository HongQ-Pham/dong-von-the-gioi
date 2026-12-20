import urllib.request,json,time
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36','Origin':'https://hongq-pham.github.io'}
def g(n,u,k=420):
    t=time.time()
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25);b=r.read().decode('utf8','replace');i=b.find('FPT');print('@@',n,'CORS',r.headers.get('access-control-allow-origin'),len(b),round(time.time()-t,2),b[:k].replace('\n',' '),'|| FPT:',b[max(0,i-60):i+330] if i>=0 else '',flush=True)
    except Exception as e:print('@@',n,'LỖI',str(e)[:80],flush=True)
for c in(1,2,9):g(f'cafef{c}',f'https://banggia.cafef.vn/stockhandler.ashx?center={c}',250)
g('cafef_vn30','https://banggia.cafef.vn/stockhandler.ashx?center=8',250)
g('vnd_stock','https://api-finfo.vndirect.com.vn/v4/stock_prices?sort=date&q=code:FPT,VCB,HPG~date:gte:2026-12-18&size=3')
g('vnd_snap','https://api-finfo.vndirect.com.vn/v4/stock_intraday_latest?q=code:FPT&size=1')
g('vnd_idx','https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date&size=4&q=code:VNINDEX,VN30,HNX,UPCOM~date:gte:2026-12-18')
g('bn_time','https://data-api.binance.vision/api/v3/time')
g('kraken','https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD,SOLUSD,XRPUSD,XDGUSD,ADAUSD,LINKUSD',300)
for a in('XAU','XAG','HG','XPT','XPD'):g('gold-'+a,'https://api.gold-api.com/price/'+a,180)
g('fx_er','https://open.er-api.com/v6/latest/USD',200)
g('kbs','https://kbbuddywts.kbsec.com.vn/iis-server/investment/stocks/FPT/data_day',200)
g('tv','https://scanner.tradingview.com/symbol?symbol=SP:SPX&fields=close,change,change_abs,high,low,update_mode',300)
g('tv2','https://scanner.tradingview.com/symbol?symbol=HOSE:FPT&fields=close,change,change_abs,high,low,update_mode',300)
