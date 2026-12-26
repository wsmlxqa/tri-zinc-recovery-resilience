import pandas as pd,numpy as np,networkx as nx,itertools
from pathlib import Path
def read(y):
 d=pd.read_csv(f'{y}.csv').groupby(['s','r','c'],as_index=False).m.sum()
 assert d.m.gt(0).all()
 return d
def graph(t):
 g=nx.Graph()
 g.add_edges_from(zip('S'+t.s,'R'+t.r))
 return g
def metrics():
 stats=[];cross=[];ranks=[]
 for y in range(2022,2026):
  d=read(y)
  tabs={c:d[d.c==c] for c in ['Cu','Pb','Zn']}
  tabs['All']=d.groupby(['s','r'],as_index=False).m.sum()
  for c,t in tabs.items():
   s=t.s.nunique();r=t.r.nunique()
   w=t.groupby('r').m.sum()/t.m.sum()
   links=t.groupby('s').r.nunique()
   g=graph(t);cc=list(nx.connected_components(g))
   stats.append([y,c,s,r,len(t),100*len(t)/s/r,100*(links==1).mean(),100*t[t.s.isin(links[links==1].index)].m.sum()/t.m.sum(),100*w.nlargest(3).sum(),(w**2).sum(),len(cc),100*max(map(len,cc))/(s+r),t.m.sum()/1e6])
   for j,f in w.items():ranks.append([y,c,j,f,(w>f).sum()+1,(t.r==j).sum()])
  for a,b in itertools.combinations(['Cu','Pb','Zn'],2):
   u,v=tabs[a],tabs[b]
   row=[y,a,b]
   for z in ['s','r','sr']:
    l,r=[set(zip(t.s,t.r)) if z=='sr' else set(t[z]) for t in [u,v]]
    row.extend([len(l&r),len(l|r),len(l&r)/len(l|r)])
   x=[t.groupby('r').m.sum()/t.m.sum() for t in [u,v]]
   cross.append(row+[pd.concat(x,axis=1).fillna(0).min(axis=1).sum()])
 for f,m,keys in [('stats',stats,'year layer S R E density single singleMass CR3 HHI components largest Mlb'),('overlap',cross,'year A B nS uS js nR uR jr nE uE je weighted'),('hubs',ranks,'year layer r share rank degree')]:
  df=pd.DataFrame(m,columns=keys.split());df.to_csv(f+'.csv',index=False)
  if f!='hubs':print(df.round(4).to_string(index=False))
if __name__=='__main__':metrics()
