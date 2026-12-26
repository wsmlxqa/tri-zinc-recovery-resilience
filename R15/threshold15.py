from pathlib import Path
exec(Path("paired.py").read_text().split("rows=[]")[0])
out=[]
cap=a*.2
for seed in range(6000):
 noise=np.random.default_rng(seed).gumbel(size=prior.shape)
 sc=np.where(ok,beta*np.log1p(a.T[cc])+noise+prior*gamma,-np.inf)
 order=np.argsort(-sc,axis=1)[:,:4]
 def final(rule,f):return list(run(order,cap,f,rule))[-1]
 ref=final("D",1)
 for rule,f in [('release',1),('R50',.5)]:
  delta=np.bincount(cc,final(rule,f)-ref).clip(0)*.00045359237
  out.append([seed,rule,*delta,delta.sum()])
d=pd.DataFrame(out,columns=['seed','policy','Cu_t','Pb_t','Zn_t','loss_t'])
orig=pd.read_csv('paired13.csv').query("mode=='fit' and alpha==1 and km==0 and k==4")
u=d.merge(orig,on=['seed','policy'])
assert len(u)==2000 and np.allclose(u.loss_t,u.loss*.45359237,rtol=0,atol=1e-6)
d.to_csv('loss15.csv',index=False)
summ=[]
for name,l,h in [('main',0,1000),('replication',1000,6000)]:
 v=d[(d.seed>=l)&(d.seed<h)].pivot(index='seed',columns='policy',values='loss_t')
 for level in ['mean',45.359237,100.,150.,226.796185]:
  g=v if level=='mean' else v.gt(level).astype(float)*100
  diff=g.release-g.R50
  summ.append([name,len(g),level,g.release.mean(),g.R50.mean(),diff.mean(),diff.mean()-1.96*diff.sem(),diff.mean()+1.96*diff.sem()])
r=pd.DataFrame(summ,columns='block n threshold_t timed fixed difference low high'.split())
r.to_csv('threshold15.csv',index=False)
print(r.round(3).to_string(index=False))
