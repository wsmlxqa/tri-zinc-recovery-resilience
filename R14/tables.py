import pandas as pd
d=pd.read_csv('runs.csv')
assert len(d)==19200 and d.total.between(0,1).all()
d['frequency']=d.loss.gt(1)
d.groupby(['year','rank','k','b','policy'])[['Cu','Pb','Zn','total','loss','frequency']].mean().to_csv('policy_table.csv')
a=d.query('year==2024 and rank==4 and k==4 and b==.2')
r=pd.concat([a]+[pd.read_csv(n+'.csv') for n in ['flat','common','noTie']],keys=['baseline','flat','common','noTie'])
r.groupby([r.index.get_level_values(0),'policy'])[['total','loss']].mean().to_csv('ranking_table.csv')
g=a.pivot(index='seed',columns='policy',values='total')
assert (g.Pool>g.Dedicated).all() and sum(a[a.policy=='Pool'].frequency)==64
print(a.groupby('policy').mean(numeric_only=True).to_string())
