import pandas as pd,numpy as np
from network_stats import read
expanded=False
def prepare(y):
 d=pd.read_csv('expanded.csv') if expanded and y==2024 else read(y);x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
 return d,x,set(zip(d.s,d.c,d.r))
d,x,seen=prepare(2024);h=x.sum(axis=1).nlargest(3).index
v=x.drop(h);a=v.values
t=d[d.r.isin(h)].groupby(['s','c']).m.sum().reset_index()
q=t.m.values;cc=v.columns.get_indexer(t.c)
prior=np.array([[(s,c,r) in seen for r in v.index] for s,c in zip(t.s,t.c)])
groups=[g.index.values for _,g in t.groupby('s') if len(g)>1]
def lp(order):
 n=len(q);m=order.size
 z=coo_matrix((np.ones(2*m),(np.r_[np.repeat(np.arange(n),4),n+order.ravel()],np.tile(np.arange(m),2))),shape=(n+len(v),m))
 r=linprog(-np.ones(m),A_ub=z,b_ub=np.r_[q,a.sum(1)*.2])
 assert r.success
 return -r.fun/q.sum()
def path(order,Q,capacity,f):
 own=capacity*f;pool=capacity.sum(1)*(1-f);rem=Q.copy()
 for r in order.T:
  req=np.bincount(r*3+cc,rem,minlength=a.size).reshape(a.shape)
  take=np.minimum(req,own);own-=take
  L=req-take
  add=L*np.minimum(1,pool/np.maximum(L.sum(1),1e-20))[:,None]
  pool=(pool-add.sum(1)).clip(0)
  rem*=np.clip(1-((take+add)/np.maximum(req,1e-20))[r,cc],0,1)
  assert abs((Q-rem).sum()+pool.sum()+own.sum()-capacity.sum())<.01
  yield rem.copy(),sum(own.sum(1)+pool<1e-6)
import matplotlib.pyplot as plt
out=[]
for seed in range(100):
 sc=np.where(a.T[cc]>0,np.log1p(a.T[cc])+np.random.default_rng(seed).gumbel(size=prior.shape)+3*prior,-np.inf)
 order=np.argsort(-sc,axis=1)[:,:8]
 for b in [.1,.15,.2,.25,.3,.35,.4]:
  for k,((r,_),(s,_)) in enumerate(zip(path(order,q,a*b,1),path(order,q,a*b,0)),1):
   out.append([seed,b,k,100*(r-s).sum()/q.sum(),np.bincount(cc,s-r).clip(0).sum()/1000])
df=pd.DataFrame(out,columns=['seed','b','k','gain','loss'])
df.to_csv('surface.csv',index=False)
base=pd.read_csv('runs.csv').query('year==2024 and rank==4 and policy=="Pool"')
z=df.merge(base,on=['seed','k','b'])
assert len(z)==500 and np.allclose(z.loss_x*1000,z.loss_y,atol=.001)
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':7,'pdf.fonttype':42})
f,axs=plt.subplots(1,2,figsize=(6.25,2.45),layout='constrained')
for ax,name,title,cmap in zip(axs,['gain','loss'],['a   总承接率增益（百分点）','b   平均分类损失（千磅）'],['GnBu','OrRd']):
 v=df.pivot_table(index='b',columns='k',values=name).values
 ax.pcolormesh(v,cmap=cmap,edgecolors='white',lw=.65,vmin=0)
 for (i,j),n in np.ndenumerate(v):ax.text(j+.5,i+.5,f'{n:.2f}' if name=='gain' else f'{n:.0f}',ha='center',va='center',color='white' if n>v.max()*.61 else '#102936',fontsize=6.7)
 ax.set(xticks=np.arange(8)+.5,xticklabels=range(1,9),yticks=np.arange(7)+.5,yticklabels=[f'{j}%' for j in range(10,41,5)],xlabel='联系次数',ylabel='备用比例')
 ax.set_title(title,loc='left',color='#163853',fontsize=8.6,fontweight='bold')
 ax.tick_params(length=0)
 for sp in ax.spines.values():sp.set_visible(False)
 print(name,v[:,3],v[2])
f.savefig('surface.pdf');f.savefig('surface.png',dpi=320)
