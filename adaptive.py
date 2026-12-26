"""Repeated orders and learning; no inference of actual contracts."""
from pathlib import Path
exec(Path("simulate.py").read_text().split('def validate')[0])
def run(year):
 s,r,d,f=network(year);m=f.sum(0);h=m.argmax();ids=np.where(f[:,h]>0)[0]
 q=f[ids,h]/m[h];D=d[ids];n=len(ids);row=np.arange(n)
 old=pd.read_csv(P/f'{year-1}.csv').pivot(index='s',columns='r',values='m').reindex(index=s.index,columns=r.index).fillna(0).values
 tie=(old[ids]>0)&(f[ids]>0);tie[:,h]=False
 print(year,n,tie.any(1).sum(),tie.sum())
 E=(D<=1000);E[:,h]=False
 base=np.where(E,.25*np.log(m)-.75*np.log1p(D/50),-np.inf)
 print('in radius',np.sum(tie&E))
 for g in [0,1]:
  cap=m**g;cap[h]=0;cap=cap/cap.sum()*.25*(m.sum()-m[h])/m[h]
  for seed in range(30):
   rng=np.random.default_rng(seed)
   order=[[rng.permutation(n) for _ in range(3)] for t in range(12)]
   for L,T,B in [(i,j,k) for i in [0,1] for j in [0,1] for k in [0,1]]:
    for gain in ([.5,1,2] if L or B else [1]):
     private=np.zeros_like(D);rep=np.zeros_like(m);last=None
     for t in range(12):
      score=base+1.5*T*tie+gain*(L*private+B*rep)
      choice=np.argsort(-score,axis=1)[:,:3]
      b=cap.copy();u=q.copy();nr=np.zeros_like(m);z=np.zeros_like(m)
      first=choice[:,0]
      share=np.bincount(first[E[row,first]],minlength=len(m))
      overlap=(share*(share-1)).sum()/(n*(n-1))
      for k in range(3):
       for i in order[t][k]:
        j=choice[i,k]
        if not E[i,j] or u[i]<1e-12:continue
        x=min(b[j],u[i]);signal=2*x/u[i]-1;u[i]-=x;b[j]-=x
        private[i,j]=.5*private[i,j]+.5*signal
        nr[j]+=1;z[j]+=signal
      rep[nr>0]=.5*rep[nr>0]+.5*z[nr>0]/nr[nr>0]
      assert abs(1-u.sum()-cap.sum()+b.sum())<1e-9
      yield [year,g,seed,L,T,B,gain,t+1,1-u.sum(),(u<1e-10).mean(),overlap,0 if last is None else np.mean(first!=last)]
      last=first
a=pd.DataFrame([v for yr in [2023,2024] for v in run(yr)],columns='year g seed learn tie broadcast gain period served complete overlap switch'.split())
a.to_csv(P/'adaptive.csv.gz',index=False)
a.query('period>=9').groupby(['year','g','learn','tie','broadcast','gain'])[['served','complete','overlap','switch']].mean().to_csv(P/'adaptive_summary.csv')
