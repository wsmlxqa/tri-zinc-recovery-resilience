import pandas as pd,numpy as np
from scipy.optimize import linprog
d=pd.read_csv('2024.csv')
x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
h=x.sum(axis=1).nlargest(3).index
t=d[d.r.isin(h)].groupby(['s','c']).m.sum().reset_index()
v=x.drop(h); a=v.values;q=t.m.values;cc=v.columns.get_indexer(t.c);Q=np.bincount(cc,q)
V=a.sum(1)*.2
A=np.vstack((np.repeat(np.eye(len(v)),3,axis=1),np.tile(np.eye(3),len(v))))
lp=linprog(-np.ones(a.size),A_ub=A,b_ub=np.r_[V,Q],bounds=[(0,None if i>0 else 0) for i in a.ravel()])
print('pool bound, feasible',sum(V)/sum(q),-lp.fun/sum(q))
seen=set(zip(d.s,d.c,d.r))
prior=np.array([[(s,c,r) in seen for r in v.index] for s,c in zip(t.s,t.c)])
out=[]
for seed in range(100):
 score=np.where(a.T[cc]>0,np.log1p(a.T[cc])+np.random.default_rng(seed).gumbel(size=prior.shape)+prior*3,-np.inf)
 order=(-score).argsort(axis=1)
 for pol,f in [('Dedicated',1),('Pool',0),('Reserve',.5)]:
  own=a*.2*f;pool=V*(1-f);rem=q.copy()
  for j in range(4):
   r=order[:,j]
   req=np.bincount(r*3+cc,rem,minlength=a.size).reshape(a.shape)
   take=np.minimum(req,own);own-=take
   l=req-take
   add=l*np.minimum(1,pool/np.maximum(l.sum(1),1e-20))[:,None]
   pool=(pool-add.sum(1)).clip(0)
   rem*=np.clip(1-((take+add)/np.maximum(req,1e-20))[r,cc],0,1)
  if f==1:ref=rem.copy()
  out.append([seed,pol,1-rem.sum()/q.sum(),np.bincount(cc,rem-ref).clip(0).sum(),(rem-ref).clip(0).sum(),*((np.bincount(cc,(rem-ref).clip(0))))])
z=pd.DataFrame(out,columns='seed policy rate B facility Cu Pb Zn'.split())
p=pd.read_csv('runs.csv').query('year==2024 and rank==4 and b==.2 and k==4').merge(z,on=['seed','policy'])
assert len(p)==300 and np.allclose(p.rate,p.total) and np.allclose(p.B,p.loss,atol=.001)
print(z.groupby('policy').mean().to_string());z.to_csv('audit.csv',index=False)
