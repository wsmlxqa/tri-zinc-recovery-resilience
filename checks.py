"""Numerical and aggregation checks, including the exact common-list solution."""
import pandas as pd,numpy as np
a=pd.read_csv('data/runs.csv.gz')
b=pd.read_csv('data/gradient.csv.gz')
for t in (a,b):
 assert t.served.between(0,1.00000001).all()
 assert t.complete.between(0,1).all()
 assert (t.served<=t.bound+1e-9).all()
 assert t.groupby(['year','rank','mode','slack','seed','rule']).served.diff().dropna().min()>-1e-9
for y in (2022,2023,2024):
 f=pd.read_csv(f'data/{y}.csv')
 assert not f.duplicated(['s','r']).any()
 assert f.m.min()>0
 m=f.groupby('r').m.sum().sort_values(ascending=False).values
 for h in range(3):
  u=np.delete(m,h)
  for mode,gamma in [('volume',1),('root',.5),('equal',0)]:
   tv=a[(a.year==y)&(a['rank']==h+1)&(a['mode']==mode)&(a.rule=='Scale')]
   for k in (1,5,15):
    part=tv[tv.rounds==k]; w=u**gamma
    expected=np.minimum(1,part.slack*u.sum()*w[:k].sum()/w.sum()/m[h])
    np.testing.assert_allclose(part.served,expected,atol=1e-9)
for mode,gamma in [('volume',1),('root',.5),('equal',0)]:
 v=a[(a.slack==.25)&(a['rank']==1)&(a['mode']==mode)]
 t=b[b['mode']==gamma]
 assert len(v)==len(t)
 np.testing.assert_allclose(v.served,t.served)
print('Checks passed:',len(a),len(b))
