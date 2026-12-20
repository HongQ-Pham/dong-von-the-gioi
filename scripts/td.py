import subprocess
B='https://quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?requestMethod=itv&noform=1&partnerId=2&fund=1&exthrs=1&output=json&symbols=.SPX%7CXAU%3D'
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
def t(n,u,*h):
    o=subprocess.run(['curl','-s','-D','-','-o','/tmp/o','-m','20','-A',UA,u]+sum([['-H',x] for x in h],[]),capture_output=True,text=True).stdout;b=open('/tmp/o').read()[:90];print('@@',n,[l for l in o.split('\n') if l[:4]=='HTTP' or 'access-control' in l.lower() or 'content-type' in l.lower() or 'vary' in l.lower()],b.replace('\n',' '))
G='Origin: https://hongq-pham.github.io'
t('thường',B);t('origin',B,G,'Referer: https://hongq-pham.github.io/','Sec-Fetch-Mode: cors','Sec-Fetch-Site: cross-site','Sec-Fetch-Dest: empty','Cache-Control: no-cache','Pragma: no-cache')
t('không cache',B,G);t('quote2',B.replace('symbolType/symbol','symbolType/issue'),G)
t('jsonp',B.replace('output=json','output=jsonp&callback=cb'),G)
t('gdsapi','https://gdsapi.cnbc.com/market-mover/groupMover/SP500/CHANGE_PCT/BOTH/12.json',G)
t('ts','https://ts-api.cnbc.com/harmony/app/charts/1D.json?symbol=.SPX',G,'Sec-Fetch-Mode: cors','Sec-Fetch-Site: cross-site')
