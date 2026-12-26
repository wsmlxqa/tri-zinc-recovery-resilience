"""Equal tuning budget per dimension for single-score alternatives."""
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import logsumexp
from scipy.spatial.distance import cdist
exec(Path("simulate.py").read_text().split("def validate")[0])
def matrix(y):
 s,r,d,f=network(y)
 v=pd.read_csv(P/f'{y+1}.csv').pivot(index='s',columns='r',values='m').reindex(index=s.index,columns=r.index).fillna(0).values
 i,j=np.where((v>0)&(f==0))
 def score(b,c):
  h=-b*np.log1p(d[i]/50)+c*np.log(f.sum(0));h[f[i]>0]=-np.inf
  return logsumexp(h,axis=1)-h[np.arange(len(i)),j]
 return score,s.index[i]
tr,_=matrix(2022);te,s=matrix(2023)
grid=[[(v,0) for v in np.arange(0,6.01,.25)],[(0,v) for v in np.arange(0,1.51,.05)],[(.75,.25)],[(0,0)]]
res=[]
for g in grid:
 b,c=min(g,key=lambda w:tr(*w).mean())
 loss=te(b,c)
 tb=pd.DataFrame({'delta':loss-te(.75,.25),'s':s}).groupby('s').delta.agg(['sum','size']).values
 rng=np.random.default_rng(75)
 draws=tb[rng.integers(len(tb),size=(5000,len(tb)))].sum(1)
 ci=np.quantile(draws[:,0]/draws[:,1],[.025,.975])
 res.append([b,c,tr(b,c).mean(),loss.mean(),*ci])
a=pd.DataFrame(res,columns=['b','c','train','test','delta_low','delta_high'])
print(a);a.to_csv(P/'tuned.csv',index=False)
