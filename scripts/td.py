import urllib.request,re,html,concurrent.futures as c
L=[x.rstrip('\n').split('|') for x in open('scripts/sukien.txt',encoding='utf8') if x.strip() and x[0]!='#']
def f(r):
    u=next((x for x in r if x.startswith('http')),None)
    try:t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/126'}),timeout=40).read().decode('utf8','replace')
    except Exception as e:return ['LỖI',str(e)[:60]]
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)).lower();k=r[-1].lower();return [k in t,r[0] in t or any(x in t for x in r if re.fullmatch(r'\d{4}',x))]
with c.ThreadPoolExecutor(6) as p:R=list(p.map(f,L))
print('@@',len(L),'đạt',sum(x==[True,True] for x in R))
for r,x in zip(L,R):
    if x!=[True,True]:print('@@',x,r)
