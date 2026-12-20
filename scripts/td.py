import re,urllib.request,time,json
def g(p):
    return urllib.request.urlopen(urllib.request.Request(f'https://nmquan.vn/data/chi-so/vn-index/lich-su?trang={p}',headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf8','replace')
def rows(p):
    h=g(p);h=re.sub(r'<(script|style)[\s\S]*?</\1>','',h);o=[]
    for r in re.findall(r'<tr[\s\S]*?</tr>',h):
        c=[re.sub(r'<[^>]+>|\s+',' ',x).strip() for x in re.findall(r'<t[dh][\s\S]*?</t[dh]>',r)];o.append(c)
    return o
D={}
def key(c):
    m=re.search(r'(\d{1,2})[-/](\d{1,2})[-/](\d{4})',c[0]) if c else None;return f'{m[3]}-{int(m[2]):02}-{int(m[1]):02}' if m else None
r=rows(1);print('@@',r[:3],flush=True)
P={}
def load(p):
    if p not in P:
        P[p]=[(key(c),c) for c in rows(p) if key(c)];time.sleep(1)
        for k,c in P[p]:D[k]=c
    return P[p]
for y in range(2000,2018):
    lo,hi=1,215
    while lo<hi:
        m=(lo+hi)//2;x=load(m)
        if x and min(k for k,_ in x)<=f'{y}-12-31':hi=m
        else:lo=m+1
    load(lo);k=max(k for k in D if k.startswith(str(y)));print('@@',k,D[k][:6],flush=True)
