import urllib.request,time,concurrent.futures as c,json
t=int(time.time())
U={
'vnd_dchart':f'https://dchart-api.vndirect.com.vn/dchart/history?resolution=1&symbol=VNINDEX&from={t-4*86400}&to={t}',
'vnd_finfo':'https://api-finfo.vndirect.com.vn/v4/vnmarket_prices?sort=date&size=4&q=code:VNINDEX',
'vps_index':'https://bgapidatafeed.vps.com.vn/getlistindexdetail/10,11,12,02,03',
'vps_stock':'https://bgapidatafeed.vps.com.vn/getliststockdata/FPT,VCB,HPG',
'vps_hist':f'https://histdatafeed.vps.com.vn/tradingview/history?symbol=VNINDEX&resolution=1&from={t-4*86400}&to={t}',
'ssi_index':'https://iboard-query.ssi.com.vn/exchange-index/multiple?indexIds=VNINDEX,VN30,HNXIndex,HNXUpcomIndex',
'ssi_group':'https://iboard-query.ssi.com.vn/stock/group/VN30',
'ssi_hist':f'https://iboard-api.ssi.com.vn/statistics/charts/history?resolution=1&symbol=VNINDEX&from={t-4*86400}&to={t}',
'dnse':f'https://services.entrade.com.vn/chart-api/v2/ohlcs/index?from={t-4*86400}&to={t}&symbol=VNINDEX&resolution=1',
'dnse_stk':f'https://services.entrade.com.vn/chart-api/v2/ohlcs/stock?from={t-4*86400}&to={t}&symbol=FPT&resolution=1',
'tcbs':'https://apipubaws.tcbs.com.vn/stock-insight/v1/stock/second-tc-price?tickers=FPT,VCB',
'cafef':'https://banggia.cafef.vn/stockhandler.ashx?index=true',
'cnbc':'https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?symbols=.SPX|XAU=|@LCO.1&requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json',
'yahoo':'https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?interval=1m&range=1d',
'binance':'https://api.binance.com/api/v3/ticker/24hr?symbols=%5B%22BTCUSDT%22,%22PAXGUSDT%22%5D',
'binance_vision':'https://data-api.binance.vision/api/v3/ticker/24hr?symbols=%5B%22BTCUSDT%22%5D',
'coinbase':'https://api.exchange.coinbase.com/products/BTC-USD/stats',
'kraken':'https://api.kraken.com/0/public/Ticker?pair=XBTUSD',
'goldapi':'https://api.gold-api.com/price/XAU',
'swissq':'https://forex-data-feed.swissquote.com/public-quotes/bboquotes/instrument/XAU/USD',
'swissq_oil':'https://forex-data-feed.swissquote.com/public-quotes/bboquotes/instrument/XBR/USD',
'swissq_eur':'https://forex-data-feed.swissquote.com/public-quotes/bboquotes/instrument/EUR/USD',
'stooq':'https://stooq.com/q/l/?s=^spx&f=sd2t2ohlc&e=json',
'hyper':'POST https://api.hyperliquid.xyz/info',
'tv_scan':'POST https://scanner.tradingview.com/global/scan',
}
def f(kv):
    k,u=kv;H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36','Origin':'https://hongq-pham.github.io','Referer':'https://hongq-pham.github.io/'};d=None
    if u[:4]=='POST':
        u=u[5:];H['Content-Type']='application/json';d=json.dumps({'type':'metaAndAssetCtxs','dex':'xyz'} if 'hyper' in u else {'symbols':{'tickers':['HOSE:VNINDEX','SP:SPX','TVC:UKOIL','TVC:GOLD'],'query':{'types':[]}},'columns':['close','change','update_mode']}).encode()
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,data=d,headers=H),timeout=25);b=r.read().decode('utf8','replace')
        return k,r.status,'CORS='+str(r.headers.get('access-control-allow-origin')),'cache='+str(r.headers.get('cache-control')),len(b),(b[:260]+' … '+b[-160:]) if len(b)>420 else b
    except Exception as e:
        h=getattr(e,'headers',None);return k,'LỖI',str(e)[:90],'CORS='+str(h.get('access-control-allow-origin') if h else None)
with c.ThreadPoolExecutor(8) as p:
    for r in p.map(f,U.items()):print('@@',*r)
