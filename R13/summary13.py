import pandas as pd,numpy as np
z=pd.read_csv('paired13.csv')
a=z.query('k==4')
b=a.query('alpha==1 and km==0')
print(b.groupby(['mode','policy'])[['rate','Cu','Pb','Zn','loss','tail']].mean().round(4).to_string())
print(a.query('policy=="P"').groupby(['mode','alpha','km'])[['rate','Cu','Pb','Zn','loss','tail']].mean().round(3))
for mode,t in b.groupby('mode'):
 for x,y,col in [('P','D','rate'),('R40','R30','tail'),('R50','R40','tail'),('R50','P','Zn'),('R50','P','loss')]:
  u=t.pivot(index='seed',columns='policy',values=col);d=u[x]-u[y];print(mode,x,y,col,d.mean().round(4),round(d.sem()*1.96,4))
p=pd.read_csv('tests.csv').query("k==4 and f==0 and case in ['base','fit']").sort_values(['case','seed'])
r=b.query('seed<100 and policy=="P"').sort_values(['mode','seed'],ascending=[False,True])
assert np.allclose(p.loss.values,r.loss.values*1000,atol=1e-4)
