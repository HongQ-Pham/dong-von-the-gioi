# Kiểm định mạng lưới: nếu bên cho vay j rút ở MỌI NƯỚC KHÁC, nước i vay nhiều của j có thật sự bị rút không? (bỏ chính i ra khi đo j)
import json,numpy as np,pandas as pd
W='/home/claude/web/data/';B=json.load(open(W+'cap_bank.json'));F=json.load(open(W+'countries.json'))['f'];A=[x['a'] for x in F]
M={}
for y,e in B.items():
    l=e['l'];M[int(y)]={(l[k],l[k+1]):l[k+2] for k in range(0,len(l),4)}
R=[]
for y in range(1990,2026):
    P,Q=M.get(y-1),M.get(y)
    if not P or not Q:continue
    both=[k for k in P if k in Q];so={};
    for (o,i) in both:a=so.setdefault(o,[0,0]);a[0]+=P[o,i];a[1]+=Q[o,i]
    rec={}
    for (o,i) in both:rec.setdefault(i,[]).append(o)
    for i,os in rec.items():
        tp=sum(P[o,i] for o in os);tq=sum(Q[o,i] for o in os)
        if len(os)<4 or tp<500:continue
        z=0;w=0
        for o in os:
            a,b=so[o][0]-P[o,i],so[o][1]-Q[o,i]
            if a>0 and b>0:z+=P[o,i]/tp*np.clip(b/a-1,-.6,1);w+=P[o,i]/tp
        if w>.8:R.append((y,A[i],z/w,np.clip(tq/tp-1,-.8,1.5),tp))
D=pd.DataFrame(R,columns=['y','a','z','g','tp'])
d=D.copy();d[['z','g']]-=d.groupby('y')[['z','g']].transform('mean');b=(d.z*d.g).sum()/(d.z**2).sum();e=d.g-b*d.z
G=pd.DataFrame({'a':d.a,'s':d.z*e}).groupby('a').s.sum();se=np.sqrt((G**2).sum())/(d.z**2).sum()
print(len(D),D.a.nunique(),'gộp r',round(np.corrcoef(D.z,D.g)[0,1],3),'trong năm: hệ số',round(b,2),'t cụm',round(b/se,1),'r',round(np.corrcoef(d.z,d.g)[0,1],3))
for y in(2008,2009,2011,2012,2015,2020,2022):q=D[D.y==y];print(y,len(q),round(q.z.mean(),3),round(q.g.mean(),3),'r',round(np.corrcoef(q.z,q.g)[0,1],2))
t=D.groupby('y')[['z','g']].mean();print('theo năm r',round(np.corrcoef(t.z,t.g)[0,1],2));print(D[D.a=='VNM'].round(3).tail(20).to_string())
# bậc thang: 1/5 nước bị phơi nhiễm nặng nhất và nhẹ nhất mỗi năm
D['q']=D.groupby('y').z.transform(lambda s:pd.qcut(s,5,labels=False));print(D.groupby('q')[['z','g']].mean().round(3).T.to_string(),D.assign(x=D.g<-.15).groupby('q').x.mean().round(3).to_dict())
