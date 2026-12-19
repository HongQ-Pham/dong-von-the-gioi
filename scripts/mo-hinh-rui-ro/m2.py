import json,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
W='/home/claude/web/data/';mc=json.load(open(W+'macro.json'))['c'];B=json.load(open(W+'cap_bank.json'));F=json.load(open(W+'countries.json'))['f'];A=[x['a'] for x in F]
K={int(y):{int(k):v for k,v in (e.get('t') or {}).items()} for y,e in B.items()}
g=lambda i,k,y:(mc.get(str(i),{}).get(k) or [None]*47)[y-1980] if 0<=y-1980<len((mc.get(str(i),{}).get(k) or [])) else None
R=[]
for i in {i for y in K for i in K[y]}:
    for y in range(1983,2026):
        c=[K.get(y-j,{}).get(i) for j in range(4)];n=K.get(y+1,{}).get(i)
        gdp=g(i,'y',y)
        if not c[0] or not gdp or c[0]<200:continue
        f=lambda k,yy=y:g(i,k,yy)
        R.append(dict(i=i,a=A[i],y=y,ev=None if not n else int(n<c[0]*.85),chg=None if not n else n/c[0]-1,
          g1=np.log(c[0]/c[1]) if c[1] else None,g3=np.log(c[0]/c[3]) if c[3] else None,lev=np.log(c[0]/gdp/1000),pc=np.log(f('p')) if f('p') else None,
          gr=f('g'),inf=np.arcsinh((f('i') or 0)/5) if f('i') is not None else None,debt=f('d'),fis=f('b'),ca=f('c'),size=np.log(gdp),resv=f('r')))
D=pd.DataFrame(R);D['y']=D.y.astype(int)
for c in D.columns[3:]:D[c]=pd.to_numeric(D[c])
if __name__=='__main__':
    E=D.dropna(subset=['ev']);print(len(D),len(E),E.ev.mean());print(E.groupby('y').ev.agg(['mean','size']).round(2).T.to_string())
    print(D[D.a=='VNM'].tail(14).round(2).to_string())
