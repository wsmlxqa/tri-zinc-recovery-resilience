import pandas as pd,numpy as np
from pathlib import Path
exec(Path('simulate.py').read_text().split('def validate')[0])
out=[]
for y in [2022,2023]:
 s,r,d,f=network(y)
 v=pd.read_csv(P/f'{y+1}.csv')
 a=v.pivot(index='s',columns='r',values='m').fillna(0)
 for i,u in enumerate(s.index):
  if u not in a.index:continue
  j=f[i].argmax()
  if a.loc[u].get(r.index[j],0)>0:continue
  dest=a.loc[u].idxmax()
  k=r.index.get_indexer([dest])[0]
  ranks=[]
  for score in [-d[i],f.sum(0),.25*np.log(f.sum(0))-.75*np.log1p(d[i]/50)]:
   ranks.append(1+np.sum((score>score[k])&(np.arange(len(r))!=j)) if k>=0 else 999)
  out.append([y+1,u,r.index[j],dest,k>=0,*ranks])
a=pd.DataFrame(out,columns='year sender old new eligible Local Scale Hybrid'.split());a.to_csv(P/'switches.csv',index=False)
for y,v in a.groupby('year'):
 print(y,len(v),v.eligible.sum(),(v.iloc[:,5:]<=8).sum().tolist(),(v.iloc[:,5:]<=15).sum().tolist())
