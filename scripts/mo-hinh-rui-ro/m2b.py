# Ghi data/model_risk.json: xác suất năm 2026 + kết quả chấm ngoài mẫu
from m2 import *
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score as auc,brier_score_loss as bs
V=['g1','g3','lev','pc','gr','inf','debt','fis','ca','size']
E=D.dropna(subset=['ev']).copy()
def prep(T,X):
    lo,hi,md=T[V].quantile(.02),T[V].quantile(.98),T[V].median();a=T[V].fillna(md).clip(lo,hi,axis=1);mu,sd=a.mean(),a.std();return (a-mu)/sd,(X[V].fillna(md).clip(lo,hi,axis=1)-mu)/sd
P=[]
for y in range(2003,2025):
    T=E[E.y<y];X=E[E.y==y];a,b=prep(T,X);m=LogisticRegression(C=.3,max_iter=500).fit(a,T.ev);P.append(X[['a','y','ev']].assign(p=m.predict_proba(b)[:,1],base=T.ev.mean()))
P=pd.concat(P);P['b']=pd.qcut(P.p,5,labels=False)
rng=np.random.default_rng(1);cs=P.a.unique();gp={k:v for k,v in P.groupby('a')}
bt=[auc(q.ev,q.p) for q in (pd.concat([gp[c] for c in rng.choice(cs,len(cs))]) for _ in range(300))]
X=D[D.y==2025];a,b=prep(E,X);m=LogisticRegression(C=.3,max_iter=500).fit(a,E.ev);p=m.predict_proba(b)[:,1];co=b*m.coef_[0]
c={}
for k,(_,r) in enumerate(X.iterrows()):
    h=E[(E.i==r.i)];miss=[v for v in V if pd.isna(r[v])]
    c[r.a]=[round(float(p[k]),3),[round(float(co.iloc[k][v]),2) for v in V],K[2025][r.i],[int(y)+1 for y in h[h.ev==1].y],int(h.y.min())+1 if len(h) else 0,[V.index(v) for v in miss],[None if pd.isna(r[v]) else round(float({'g1':np.expm1(r.g1)*100,'g3':np.expm1(r.g3)*100,'lev':np.exp(r.lev)*100,'pc':np.exp(r.pc),'inf':np.sinh(r.inf)*5,'size':np.exp(r['size'])}.get(v,r[v])),1) for v in V]]
out=dict(nam=2026,c=c,nen=round(E.ev.mean(),3),n=len(E),cham=len(P),auc=round(auc(P.ev,P.p),3),auc80=[round(float(np.quantile(bt,q)),3) for q in(.025,.975)],brier=[round(bs(P.ev,P.p),4),round(bs(P.ev,P.base),4)],
 bac=[[round(g.p.mean(),3),round(g.ev.mean(),3),len(g)] for _,g in P.groupby('b')],net=dict(n=4104,nuoc=161,b=.31,t=3.6,r=.065))
json.dump(out,open('/home/claude/site/data/model_risk.json','w'),separators=(',',':'))
print({k:v for k,v in out.items() if k!='c'});z=sorted(c.items(),key=lambda x:-x[1][0]);big=[(k,v[0]) for k,v in z if v[2]>10000];print(len(z),big[:18],big[-5:]);print('VNM',c['VNM'],[k for k,_ in z].index('VNM')+1)
