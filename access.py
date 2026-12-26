"""Conditional opportunity and decentralized matching. Units: shares of displaced mass."""
from pathlib import Path
exec(Path('simulate.py').read_text().split('def validate')[0])
import networkx as nx
def optimum(E,q,c):
 G=nx.DiGraph()
 for i,v in enumerate(q):G.add_edge('s',int(i),capacity=float(v))
 for j in np.flatnonzero(E.any(0)):G.add_edge(10000+int(j),'t',capacity=float(c[j]))
 for i,j in zip(*np.where(E)):G.add_edge(int(i),10000+int(j),capacity=2.)
 if 't' not in G:return 0.
 return nx.maximum_flow_value(G,'s','t',flow_func=nx.algorithms.flow.dinitz)
assert abs(optimum(np.array([[1,1],[1,0]]),[.5,.5],[.5,.5])-1)<1e-9
out=[]
for yr in [2022,2023,2024]:
 s,r,d,f=network(yr);m=f.sum(0);h=m.argmax();ids=np.where(f[:,h]>0)[0]
 q=f[ids,h]/m[h];D=d[ids];U=min(1,.25*(m.sum()-m[h])/m[h])
 for mode in ['equal','volume']+(['history'] if yr==2024 else []):
  c=np.ones_like(m) if mode=='equal' else m.copy()
  if mode=='history':
   past=pd.concat([pd.read_csv(P/f'{t}.csv').groupby('r').m.sum() for t in (2022,2023)],axis=1).max(axis=1).reindex(r.index).fillna(0).values
   c=np.maximum(0,past-m)
  c[h]=0;c*=U/c.sum()
  for radius in [250,500,1000,2000,6000]:
   E=(D<=radius)&(c>0)
   F=optimum(E,q,c)
   for rule in ['Local','Hybrid','Scale']:
    score={'Local':-D,'Hybrid':.25*np.log(m)-.75*np.log1p(D/50),'Scale':np.broadcast_to(m,D.shape)}[rule]
    rank=np.argsort(-np.where(E,score,-np.inf),axis=1)
    for k in [3,8,15]:
     L=np.zeros_like(E);np.put_along_axis(L,rank[:,:k],True,axis=1);L &= E
     H=optimum(L,q,c)
     for delay in [1,4,16]:
      for seed in range(1,31):
       rng=np.random.default_rng(seed)
       u=q.copy();b=c.copy();todo=L.copy();waste=0;work=0
       for t in range(k):
        if t%delay==0:todo[:,b<1e-12]=False
        dest=np.where(todo,score,-np.inf).argmax(1)
        for i in rng.permutation(len(q)):
         j=dest[i]
         if u[i]<1e-12 or not todo[i,j]:continue
         todo[i,j]=False
         a=min(u[i],b[j]);waste+=int(a<1e-12);work+=a*D[i,j]
         b[j]-=a;u[i]-=a
       R=1-u.sum()
       assert U+1e-8>=F and F+1e-8>=H and H+1e-8>=R and abs(U-b.sum()-R)<1e-8
       out.append([yr,mode,radius,rule,k,delay,seed,U,F,H,R,waste,work,(u<1e-10).mean()])
 pd.DataFrame(out,columns='year mode radius rule k refresh seed U F H R failed work complete'.split()).to_csv(P/'access.csv.gz',index=False)
 print(yr,flush=True)
