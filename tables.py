import pandas as pd,numpy as np
from pathlib import Path
P=Path("data");rows=[]
for year in (2022,2023,2024):
 a=pd.read_csv(P/f"{year}.csv")
 m=a.groupby("r").m.sum();z=m/m.sum()
 l,u,x,y=np.radians(a[['lat','lon','x','y']].to_numpy().T)
 d=12742*np.arcsin(np.sqrt(np.sin((l-x)/2)**2+np.cos(l)*np.cos(x)*np.sin((u-y)/2)**2))
 rows.append([year,a.s.nunique(),len(m),len(a),a.m.sum()/1e6,z.max()*100,z@z,np.average(d,weights=a.m)])
t=pd.DataFrame(rows,columns='year senders receivers links million_lb largest_percent hhi km'.split())
t.to_csv(P/'table1.csv',index=False)
v=pd.read_csv(P/'validation.csv');v.to_csv(P/'table2.csv',index=False)
r=pd.read_csv(P/'runs.csv.gz')
a=r[(r['mode']=='volume')&(r.year==2023)&(r['rank']==1)&(r.slack==.25)]
h=a.pivot_table(index='rule',columns='rounds',values='served')*100
g=a[a.rounds==15].groupby('rule')
h['SD_pp']=g.served.std()*100
h['km']=g.km.mean();h['complete_percent']=g.complete.mean()*100
h.to_csv(P/'table3.csv')
print(t.round(4).to_string(index=False),h.round(3),sep='\n')
