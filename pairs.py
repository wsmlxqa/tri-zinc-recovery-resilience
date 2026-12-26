import pandas as pd,numpy as np
d=pd.concat([pd.read_csv('data/'+f+'.csv.gz') for f in ['adaptive','adapt25']])
assert len(d)==43200 and d.served.between(0,1.000001).all()
d=d[(d.period>=9)&(d.gain==1)]
rows=[]
for (y,g,t),a in d.groupby(['year','g','tie']):
 v=a.groupby(['seed','learn','broadcast']).served.mean().unstack([1,2])
 for name,x in [('learn',v[1,0]-v[0,0]),('public',v[1,1]-v[1,0]),('interaction',v[1,1]-v[1,0]-v[0,1]+v[0,0])]:
  lo,hi=np.quantile(np.random.default_rng(998).choice(x.values,(5000,30)).mean(1),[.025,.975])
  rows.append([y,g,t,name,x.mean()*100,lo*100,hi*100])
a=pd.DataFrame(rows,columns='year g tie contrast mean lo hi'.split());a.to_csv('data/paired.csv',index=False)
print(a.query('g==1 and tie==0').round(3).to_string(index=False))
