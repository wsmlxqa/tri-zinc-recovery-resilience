import sys
expanded="--expanded" in sys.argv
from network_stats import read
import pandas as pd,numpy as np
from scipy.optimize import minimize,linprog
from scipy.special import softmax,logsumexp
from scipy.sparse import coo_matrix
def prepare(y):
 d=pd.read_csv('expanded.csv') if expanded and y==2024 else read(y);x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
 return d,x,set(zip(d.s,d.c,d.r))
def features(y):
 d,x,seen=prepare(y-1);t=read(y)
 t=t.loc[t.groupby(['s','c']).m.idxmax()]
 idx=x.index.get_indexer(t.r);cc=x.columns.get_indexer(t.c)
 A=x.values.T[cc];ok=(idx>=0)&(A[np.arange(len(t)),idx]>0)
 X=np.stack([np.log1p(A),np.array([[(s,c,r) in seen for r in x.index] for s,c in zip(t.s,t.c)])],axis=2)
 return X,A>0,idx,ok
X,mask,idx,ok=features(2023)
def fun(b):
 sc=np.where(mask[ok],X[ok]@b,-np.inf)
 return (logsumexp(sc,axis=1)-sc[np.arange(ok.sum()),idx[ok]]).mean()
fit=minimize(fun,[1.,3.],method='BFGS',tol=1e-6)
beta,gamma=fit.x
print('fit',fit.success,fit.x)
for y in [2023,2024,2025]:
 X,mask,idx,ok=features(y)
 print(y,len(idx),sum(ok),[np.mean((np.argsort(-np.where(mask,X@b,-np.inf))[:,:4]==idx[:,None]).any(1)&ok) for b in [[1,0],[1,3],fit.x]])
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
out=[]
print(h,len(x),len(t));
for seed in range(100):
 noise=np.random.default_rng(seed).gumbel(size=prior.shape)
 for case in ['base'] if expanded else ['base','fit','elig','avg','sync','equal','lowPb','highPb','flatSize']:
  B,G=fit.x if case=='fit' else [1,3]
  sc=np.where(a.T[cc]>0,B*np.log1p(a.T[cc])+noise+prior*G,-np.inf)
  if case in ['elig','avg','sync']:
   for ii in groups:
    allok=np.isfinite(sc[ii]).all(0)
    sc[np.ix_(ii,~allok)]=-np.inf
    if case in ['avg','sync']:
     sc[ii]=np.mean(sc[ii]-noise[ii],axis=0)+ (noise[ii[0]] if case=='sync' else noise[ii])
  order=np.argsort(-sc,axis=1)[:,:8]
  assert np.isfinite(np.take_along_axis(sc,order,axis=1)).all()
  cap=a*.2
  if case in ['equal','flatSize']:
   if case=='equal':cap=cap/cap.sum(1)[:,None]*cap.sum()/len(cap)
   else:cap=(a>0)*(cap.sum(0)/(a>0).sum(0))
  Q=q.copy()
  if case in ['lowPb','highPb']:
   w=.03 if case=='lowPb' else .35
   Q[cc==1]*=w*Q.sum()/Q[cc==1].sum()
   Q[cc==2]*=(q.sum()-Q[cc!=2].sum())/Q[cc==2].sum()
  opt=lp(order[:,:4]) if case=='base' else np.nan
  for f in (np.arange(10,-1,-1)/10 if case=='base' else [1,.5,0]):
   rows=list(path(order if case=='base' else order[:,:4],Q,cap,f))
   if f==1:ref=rows
   for k,(rem,empty) in enumerate(rows,1):
    if case!='base' and k!=4:continue
    delta=rem-ref[k-1][0]
    losses=np.bincount(cc,delta).clip(0)
    out.append([case,seed,k,f,1-rem.sum()/Q.sum(),losses.sum(),*losses,delta.clip(0).sum(),empty,opt])
p=pd.DataFrame(out,columns='case seed k f rate loss Cu Pb Zn site empty lp4'.split())
p.to_csv('extra.csv' if expanded else 'tests.csv',index=False)
m=p.query('k==4').groupby(['case','f']).mean(numeric_only=True)
print(m[['rate','loss','Pb','lp4']].round(5).to_string())
print('gain loss',p.query('k==4 and f==0').groupby('case').loss.apply(lambda x:sum(x>1e5)))

