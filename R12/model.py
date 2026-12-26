import pandas as pd,numpy as np
out=[]
for y in range(2022,2026):
 d=pd.read_csv(f'{y}.csv')
 x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
 h=x.sum(axis=1).nlargest(3).index
 u=x.gt(0).sum(axis=1)
 print(y,d.s.nunique(),len(x),sum(u==3),sum(u>=2),x.values.sum()/1e6,x[u==3].values.sum()/x.values.sum(),x.loc[h[0]].values)
 e=set(zip(d.s,d.c,d.r))
 if y>2022:
  print('repeat',len(e&prev),len(e),len(prev),d[[k in prev for k in zip(d.s,d.c,d.r)]].m.sum()/d.m.sum())
 prev=e
 for rank,hub in enumerate(list(h)+[list(h)],1):
  t=d[d.r.isin(hub if rank==4 else [hub])].groupby(['s','c']).m.sum().reset_index()
  v=x.drop(hub)
  a=v.values
  q=t.m.values
  cc=v.columns.get_indexer(t.c)
  base=np.bincount(cc,q,minlength=3)
  if min(base)==0:continue
  seen=set(zip(d.s,d.c,d.r))
  prior=np.array([[(s,c,r) in seen for r in v.index] for s,c in zip(t.s,t.c)])
  for seed in range(100):
   rng=np.random.default_rng(seed)
   score=np.where(a.T[cc]>0,np.log1p(a.T[cc])+rng.gumbel(size=prior.shape)+prior*3,-np.inf)
   order=(-score).argsort(axis=1)
   for k,b in [(4,.2),(1,.2),(8,.2),(4,.1),(4,.4)] if rank in (1,4) else [(4,.2)]:
    for policy in ['Dedicated','Pool','Reserve','Zn first']:
     frac={'Dedicated':1,'Reserve':.5}.get(policy,0)
     own=a*b*frac
     pool=a.sum(axis=1)*b*(1-frac)
     rem=q.astype(float)
     for j in range(k):
      r=order[:,j]
      ids=r*3+cc
      req=np.bincount(ids,rem,minlength=a.size).reshape(a.shape)
      take=np.minimum(req,own);own-=take
      left=req-take
      extra=np.zeros_like(a)
      if policy=='Zn first':
       extra[:,2]=np.minimum(left[:,2],pool);pool-=extra[:,2];left[:,2]=0
      add=left*np.minimum(1,pool/np.maximum(left.sum(axis=1),1e-20))[:,None]
      pool-=add.sum(axis=1);pool=pool.clip(0)
      rem*=np.clip(1-((take+extra+add)/np.maximum(req,1e-20))[r,cc],0,1)
     assert rem.min()>-1e-5 and abs((q-rem).sum()+pool.sum()+own.sum()-a.sum()*b)<.01,(policy,rem.min(),(q-rem).sum(),pool.sum(),own.sum(),a.sum()*b)
     rate=1-np.bincount(cc,rem,minlength=3)/base
     if policy=='Dedicated':ref=rate.copy()
     out.append([y,rank,seed,k,b,policy,*rate,1-rem.sum()/q.sum(),rate.min(),np.maximum(0,0 if policy=='Dedicated' else ref-rate)@base if policy!='Dedicated' else 0])
p=pd.DataFrame(out,columns='year rank seed k b policy Cu Pb Zn total worst loss'.split())
p.to_csv('runs.csv',index=False)
p.groupby(['year','rank','k','b','policy']).mean().drop(columns='seed').to_csv('means.csv')



