import pandas as pd,numpy as np,matplotlib.pyplot as plt
for y in range(2022,2026):
 d=pd.read_csv(f'{y}.csv')
 x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
 if y>2022:
  for g in [0,3]:
   old=set(zip(last.s,last.c,last.r))
   hit=[]
   for (s,c),t in d.groupby(['s','c']):
    v=prev[c];v=v[v>0]
    ids=(np.log1p(v)+g*np.array([(s,c,r) in old for r in v.index])).nlargest(4).index
    hit.extend(t.r.isin(ids))
   print(y,g,np.mean(hit))
 prev=x;last=d
