import pandas as pd,numpy as np
m=.45359237
a=pd.read_csv('core14.csv')
b=a.query('k==4 and f in [0,.5,1]')
x=b.query('mode=="size"')
p=pd.read_csv('paired13.csv').query('k==4 and km==0 and alpha==1')
for mode in ['fit','size']:
 for name,t in [('Dedicated','D'),('Reserve','R50'),('Pool','P')]:
  u=b[(b['mode']==mode)&(b.policy==name)]
  v=p[(p['mode']==mode)&(p.policy==t)]
  assert np.allclose(u.loss.values,v.loss.values*1000,atol=.001) and np.allclose(u.total.values*100,v.rate.values)
names=['分类专用','半数预留','完全共享','锌优先','限时预留','类别均分']
pol=['Dedicated','Reserve','Pool','Zn first']
rows=[];summary=[]
for i,name in enumerate(names):
 row=[name]
 for mode in ['size','fit']:
  if i<4:
   u=b[(b['mode']==mode)&(b.policy==pol[i])]
   loss=u.loss/1000;rate=u.total*100
   if mode=='size':
    v=[name]+[f'{j:.2f}' for j in (u[['Cu','Pb','Zn','total']].mean()*100)]+[f'{loss.mean()*m:.2f}',str(sum(loss>100)),str(sum(loss>500))]
    rows.append(v)
  else:
   u=p[(p['mode']==mode)&(p.policy==['release','equal'][i-4])]
   loss=u.loss;rate=u.rate
  row.extend([f'{rate.mean():.2f}',f'{loss.mean()*m:.2f}',f'{(loss>100).mean()*100:.1f}'])
 summary.append(row)
pd.DataFrame(rows,columns='policy Cu_pct Pb_pct Zn_pct total_pct loss_t over_low over_high'.split()).to_csv('main2.csv',index=False)
pd.DataFrame(summary,columns='policy size_rate size_t size_tail fit_rate fit_t fit_tail'.split()).to_csv('main3.csv',index=False)

u=a[a.policy=='Pool'].pivot(index='seed',columns=['mode','k'],values='loss')*.00045359237
e=u['fit']-u['size']
v=e[8]-e[1]
print('Mean paired interaction in tonnes and CI:',v.mean(),v.mean()-1.96*v.sem(),v.mean()+1.96*v.sem())
