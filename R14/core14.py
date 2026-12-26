from pathlib import Path
exec(Path('tests.py').read_text().split('def lp(')[0])
rows=[]
base=np.bincount(cc,q)
for seed in range(1000):
 noise=np.random.default_rng(seed).gumbel(size=prior.shape)
 for mode,(B,G) in [('size',(1,3)),('fit',fit.x)]:
  sc=np.where(a.T[cc]>0,B*np.log1p(a.T[cc])+noise+prior*G,-np.inf)
  order=np.argsort(-sc,axis=1)[:,:8]
  for policy,f in [('Dedicated',1),('Pool',0),('Reserve',.5),('Zn first',0)]+([(str(i),i/10) for i in range(1,10) if i!=5] if mode=='size' else []):
   own=.2*a*f;pool=.2*a.sum(1)*(1-f);rem=q.copy()
   if policy=='Dedicated':ref=[]
   for k,r in enumerate(order.T,1):
    req=np.bincount(r*3+cc,rem,minlength=a.size).reshape(a.shape)
    take=np.minimum(req,own);own-=take
    L=req-take
    extra=np.zeros_like(L)
    if policy=='Zn first':
     extra[:,2]=np.minimum(L[:,2],pool);pool-=extra[:,2];L[:,2]=0
    add=L*np.minimum(1,pool/np.maximum(L.sum(1),1e-20))[:,None]
    pool=(pool-add.sum(1)).clip(0)
    rem*=np.clip(1-((take+add+extra)/np.maximum(req,1e-20))[r,cc],0,1)
    assert abs((q-rem).sum()+pool.sum()+own.sum()-.2*a.sum())<.01
    if policy=='Dedicated':ref.append(rem.copy())
    delta=rem-ref[k-1];loss=np.bincount(cc,delta).clip(0)
    rows.append([mode,seed,k,policy,f,*(1-np.bincount(cc,rem)/base),1-rem.sum()/q.sum(),loss.sum(),*loss,delta.clip(0).sum(),sum(own.sum(1)+pool<1e-6)])
p=pd.DataFrame(rows,columns='mode seed k policy f Cu Pb Zn total loss c l z site empty'.split())
p.to_csv('core14.csv',index=False)
