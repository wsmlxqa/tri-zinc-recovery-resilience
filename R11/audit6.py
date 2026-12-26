import pandas as pd,numpy as np
from pathlib import Path
d=pd.read_csv('2024.csv')
x=d.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
h=x.sum(axis=1).nlargest(3).index
t=d[d.r.isin(h)].groupby(['s','c']).m.sum().reset_index()
q=t.groupby('c').m.sum()
u=x.drop(h)
print(q,q.sum(),len(t),t.s.nunique(),t.groupby('s').size().value_counts(),(u>0).sum(),(u>0).all(axis=1).sum(),u.sum()*.2)
p=pd.read_csv('runs.csv')
a=p.query('year==2024 and rank==4 and b==.2 and k==4')
v=a[a.policy=='Dedicated'].set_index('seed')
for n in ['Reserve','Pool','Zn first']:
 w=a[a.policy==n].set_index('seed')
 gap=(w[q.index]-v[q.index])*q
 print(n,'loss',(-gap).clip(lower=0).mean().values,'count',(gap<-1).sum().values,'gain',gap.clip(lower=0).sum(axis=1).mean(),'net',gap.sum(axis=1).mean(),'se',(w.total-v.total).std()*10,'freq',[(w.loss>z).sum() for z in [1000,10000,100000,500000,1000000]])
 assert np.allclose((-gap).clip(lower=0).sum(axis=1),w.loss)
pivot=a.pivot(index='seed',columns='policy',values='loss')
print('reserve vs pool',[(pivot.Reserve-pivot.Pool>1).sum(),(pivot.Reserve-pivot.Pool<-1).sum()])
s=Path('model.py').read_text()
s=s.replace('range(2022,2026)','[2024]').replace('if y>2022:', 'if False:').replace('  t=d[','  if rank!=4:continue\n  t=d[').replace('[(4,.2),(1,.2),(8,.2),(4,.1),(4,.4)]','[(i,.2) for i in range(1,9)]').replace('runs.csv','rounds.csv').replace('means.csv','roundMeans.csv')
exec(s)
z=p.groupby(['k','policy'])[['total','loss']].mean()
print(z.total.unstack().round(5),z.loss.unstack().round(0))
