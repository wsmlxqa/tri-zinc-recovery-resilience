import pandas as pd,numpy as np
from pathlib import Path
a=pd.read_csv('rounds.csv')
p=pd.read_csv('runs.csv').query('year==2024 and rank==4 and b==.2')
keys=['seed','k','policy']
s=a.set_index(keys).sort_index()
o=p.set_index(keys).sort_index()
assert np.allclose(o.values,s.loc[o.index].values)
assert (s.reset_index().groupby(['seed','policy']).total.diff().dropna()>-1e-10).all()
print('round check',len(o))
out=[]
for y in range(2022,2026):
 d=pd.read_csv(str(y)+'.csv').groupby(['s','c','r']).m.sum().reset_index()
 if y>2022:
  for g in [0,1,2,3,4,6]:
   hit=[]
   for (i,c),f in d.groupby(['s','c']):
    v=x[c];v=v[v>0]
    l=(np.log1p(v)+g*np.array([(i,c,j) in seen for j in v.index])).nlargest(4).index
    for j,m in zip(f.r,f.m):hit.append([j in l,m,(i,c,j) in seen,j in v.index])
   h,m,old,ok=np.array(hit).T
   out.append([y,g,h.mean(),h@m/m.sum(),h[old==1].mean(),h[old==0].mean(),ok.mean()])
 x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
 seen=set(zip(d.s,d.c,d.r))
r=pd.DataFrame(out,columns='year gamma hit mass old new eligible'.split())
print(r.round(4).to_string(index=False));r.to_csv('validation.csv',index=False)
