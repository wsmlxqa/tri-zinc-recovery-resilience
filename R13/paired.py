from pathlib import Path
exec(Path('tests.py').read_text().split('def lp(')[0])
lat,lon=np.radians(pd.read_csv('sgeo.csv',index_col=0).loc[t.s].values.T)[:,:,None]
y,x=np.radians(pd.read_csv('rgeo.csv',index_col=0).reindex(v.index).values.T)
dist=12742*np.arcsin(np.sqrt(np.sin((lat-y)/2)**2+np.cos(lat)*np.cos(y)*np.sin((lon-x)/2)**2))
ok=a.T[cc]>0
print('missing receivers',np.isnan(y).sum(),len(y),'missing links',np.sum(ok&np.isnan(dist)))
dist=np.where(np.isnan(dist),np.nanmedian(np.where(ok,dist,np.nan),axis=1)[:,None],dist)
def run(order,cap,f,policy):
 own=cap*f;pool=cap.sum(1)*(1-f);rem=q.copy()
 for k,r in enumerate(order.T,1):
  if policy=='release' and k==2:pool+=own.sum(1);own[:]=0
  req=np.bincount(r*3+cc,rem,minlength=a.size).reshape(a.shape)
  take=np.minimum(req,own);own-=take
  L=req-take
  if policy=='equal':
   add=np.zeros_like(L)
   for _ in range(3):
    left=L-add
    add+=np.minimum(left,((pool-add.sum(1)).clip(0)/np.maximum((left>0).sum(1),1))[:,None])
  else:add=L*np.minimum(1,pool/np.maximum(L.sum(1),1e-20))[:,None]
  pool=(pool-add.sum(1)).clip(0)
  rem*=np.clip(1-((take+add)/np.maximum(req,1e-20))[r,cc],0,1)
  assert abs((q-rem).sum()+pool.sum()+own.sum()-cap.sum())<.01
  yield rem.copy()
rows=[]
for seed in range(1000):
 noise=np.random.default_rng(seed).gumbel(size=prior.shape)
 for mode,(B,G) in [('size',(1,3)),('fit',fit.x)]:
  score=np.where(ok,B*np.log1p(a.T[cc])+noise+prior*G,-np.inf)
  for alpha,km in [(1,0),(.75,0),(.5,0),(1,500),(1,1000)]:
   core=alpha==1 and km==0
   sc=score if not km else score-dist/km
   order=np.argsort(-sc,axis=1)[:,:8 if core else 4]
   assert np.isfinite(np.take_along_axis(sc,order,axis=1)).all()
   cap=a*a.sum(1)[:,None]**(alpha-1);cap*=.2*a.sum()/cap.sum()
   for policy,f in [('D',1),('P',0),('R50',.5)]+([('R30',.3),('R40',.4),('release',1),('equal',0)] if core else []):
    path=list(run(order,cap,f,policy))
    if policy=='D':ref=path
    for k,rem in enumerate(path,1):
     if k!=4 and policy not in ['D','P','R50']:continue
     loss=np.bincount(cc,rem-ref[k-1]).clip(0)/1000
     rows.append([seed,mode,alpha,km,policy,k,100*(1-rem.sum()/q.sum()),*loss,loss.sum(),int(loss.sum()>100)])
 if seed%100==0:print(seed,flush=True)
z=pd.DataFrame(rows,columns='seed mode alpha km policy k rate Cu Pb Zn loss tail'.split())
z.to_csv('paired13.csv',index=False)
