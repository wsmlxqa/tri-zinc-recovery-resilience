"""Run from project root. Load in lb; distance in km."""
import numpy as np,pandas as pd
from scipy.spatial.distance import cdist
from scipy.special import logsumexp
from pathlib import Path
P=Path('data')
def network(y):
    a=pd.read_csv(P/f'{y}.csv')
    s=a.groupby('s')[['lat','lon']].median()
    r=a.groupby('r')[['x','y']].median()
    def xyz(frame):
        b,l=np.radians(frame.values.T)
        return np.c_[np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)]
    d=12742*np.arcsin(cdist(xyz(s),xyz(r))/2)
    f=a.pivot(index='s',columns='r',values='m').fillna(0).values
    return s,r,d,f
def validate(y,coef=None):
    s,r,d,f=network(y); m=f.sum(0)
    nxt=pd.read_csv(P/f'{y+1}.csv')
    v=nxt.pivot(index='s',columns='r',values='m').reindex(index=s.index,columns=r.index).fillna(0).values
    i,j=np.where((v>0)&(f==0))
    x=-np.log1p(d[i]/50);z=np.log(m)
    def loss(b):
        h=b[0]*x+b[1]*z;h[f[i]>0]=-np.inf
        return np.mean(logsumexp(h,axis=1)-h[np.arange(len(i)),j])
    if coef is None:
        coef=min([(u,w) for u in np.arange(0,6.01,.25) for w in np.arange(0,1.51,.05)],key=loss)
    print('new',y,len(i),len(set(i)),len(nxt),coef)
    for name,b in [('distance',(1,0)),('size',(0,1)),('fit',coef)]:
        h=b[0]*x+b[1]*z;h[f[i]>0]=-np.inf
        rank=1+(h>h[np.arange(len(i)),j,None]).sum(1)
        tests.append([y+1,name,len(i),len(set(i)),len(nxt),*[(rank<=k).sum() for k in [1,5,15]],loss(b)])
    return coef
tests=[];coef=validate(2022);validate(2023,coef)
pd.DataFrame(tests,columns='year method eligible senders all_edges hit1 hit5 hit15 logloss'.split()).to_csv(P/'validation.csv',index=False)
out=[]
for y in [2022,2023,2024]:
    s,r,d,f=network(y);m=f.sum(0)
    print(y,len(s),len(r),m.max()/m.sum(),(m/m.sum()@ (m/m.sum())),(f*d).sum()/m.sum())
    for target in [1,2,3]:
        j=np.argsort(-m)[target-1]; ids=np.where(f[:,j]>0)[0];q=f[ids,j];D=d[ids]
        for seed in range(1,51):
            rng=np.random.default_rng(seed)
            orders=[rng.permutation(len(q)) for _ in range(15)]
            for mode,a in [("volume",.1),("volume",.25),("volume",.5),("equal",.25),("root",.25),("restricted",.25)]:
                for policy,score in [('Local',-D),('Scale',np.broadcast_to(m,D.shape)),('Hybrid',coef[1]*np.log(m)-coef[0]*np.log1p(D/50)),('Live',-D)]:
                    cap=m**{"equal":0,"root":.5}.get(mode,1);cap[j]=0;cap*=a*(m.sum()-m[j])/cap.sum()
                    left=q.copy();work=0.
                    # Live refreshes spare-space information before each round
                    choices=np.argsort(-score,axis=1)
                    if mode=="restricted":
                        # random half of links eligible per seed, shared across rules
                        ok=np.random.default_rng(10000+seed).random(D.shape)<.5
                        ok[:,j]=True
                        choices=np.argsort(-np.where(ok,score,-np.inf),axis=1)
                    for step,order in enumerate(orders):
                        if policy=='Live':
                            mask=cap[choices]>1e-7
                            if mode=="restricted":mask &= np.take_along_axis(ok,choices,axis=1)
                            idx=choices[np.arange(len(q)),mask.argmax(1)]
                        else:
                            idx=choices[np.arange(len(q)),step+(np.argmax(choices==j,axis=1)<=step)]
                        for i in order:
                            k=idx[i]
                            if mode=="restricted" and not ok[i,k]:continue
                            b=min(cap[k],left[i])
                            work+=b*D[i,k];cap[k]-=b;left[i]-=b
                        if step in (0,4,14):
                            b=q.sum()-left.sum()
                            assert abs(b-(a*(m.sum()-m[j])-cap.sum()))<.01 and left.min()>=0
                            out.append([mode,y,target,seed,a,policy,step+1,q.sum(),b/q.sum(),work/b if b>0 else np.nan,work/q.sum(),(left<1e-6).mean(),min(1,a*(m.sum()-m[j])/m[j])])
o=pd.DataFrame(out,columns='mode year rank seed slack rule rounds displaced served km work complete bound'.split())
o.to_csv(P/'runs.csv.gz',index=False)
g=o.groupby(['mode','year','rank','slack','rounds','rule']).agg({'served':['mean','std','min','max'],'km':'mean','work':'mean','complete':'mean','bound':'mean'})
g.to_csv(P/'summary.csv');print(g.loc['volume',2023,1,.25].round(3).to_string())


