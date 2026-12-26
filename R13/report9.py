# coding: utf-8
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from matplotlib.lines import Line2D
d=pd.read_csv('tests.csv')
p=d.query('k==4')
z=p.query('f==0').groupby('case').mean(numeric_only=True)
w=pd.read_csv('weights.csv',index_col=0)
for j in w:
 a=z[['Cu','Pb','Zn']].mul(w[j].values)
 z[j+'Pb']=a.Pb/a.sum(axis=1)*100
 z[j]=a.sum(axis=1)
print(z[['Cu','Pb','Zn','ITWPb','OTWPb']].round(3))
b=d.query('case=="base"')
old=pd.read_csv('runs.csv').query('year==2024 and rank==4 and b==.2')
sel=old[old.policy!='Zn first'].copy()
sel['f']=sel.policy.map({'Pool':0,'Dedicated':1,'Reserve':.5})
u=sel.merge(b,on=['k','seed','f'])
assert len(u)==900 and np.allclose(u.rate,u.total) and np.allclose(u.loss_x,u.loss_y,atol=.001)
g=b.query('k==4 and f==0')
assert (g.lp4>=g.rate-1e-8).all()
print(g.lp4.mean(),g.rate.mean(),g.loss.quantile([.05,.5,.95]))
print(p.query('case=="base"').groupby('f').loss.agg(lambda x:sum(x>100000)))
z.to_csv('weighted.csv')
colors=['#1C425F','#007F76','#B85B35']
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlesize':9,'axes.labelcolor':colors[0],'text.color':colors[0],'axes.edgecolor':'#a4b2bf','pdf.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':False})
f,axes=plt.subplots(2,2,figsize=(6.19,4.85))
f.subplots_adjust(left=.11,right=.965,top=.92,bottom=.17,wspace=.38,hspace=.65)
for ax,title in zip(axes.flat,['a   累计承接率（%）','b   已用尽备用量的接收点数','c   完全共享的分类损失（千磅）','d   预留比例与分配结果']):
 ax.set_title(title,pad=8);ax.grid(axis='y',color='#e2e8eb',lw=.55);ax.set_axisbelow(True);ax.tick_params(length=2)
a,e,c,h=axes.flat
for col,m,r in zip(colors,['s','o','^'],[1,0,.5]):
 t=b[b.f==r].groupby('k')
 for ax,key,mul in [(a,'rate',100),(e,'empty',1)]:
  y=t[key].mean()*mul;ax.plot(y.index,y,marker=m,color=col,ms=3,lw=1.35)
  if ax==e:ax.fill_between(y.index,t[key].quantile(.05).values,t[key].quantile(.95).values,color=col,alpha=.09)
for ax in [a,e,c]:ax.set(xticks=range(1,9),xlabel='联系轮次')
s=b[b.f==0].groupby('k')[['Cu','Pb','Zn']].mean()/1000
c.bar(s.index,s.Pb,width=.67,color='#5166a2',label='铅')
c.bar(s.index,s.Cu+s.Zn,bottom=s.Pb,width=.67,color='#91c8be',label='铜与锌')
c.legend(frameon=False,ncol=2,fontsize=7,loc='upper right',handlelength=1,columnspacing=.7);c.set_ylim(0,460)
v=b[b.k==4].groupby('f').mean(numeric_only=True)
h.plot(v.loss/1000,v.rate*100,color=colors[0],lw=1.2,marker='o',ms=3)
for r,col in zip([1,0,.5],colors):
 x=v.loss[r]/1000;y=v.rate[r]*100
 h.plot(x,y,'o',color=col);h.annotate(f'{r:.0%}',(x,y),xytext=(10,-3) if r==1 else (-13,7) if r==.5 else (-18,-13),textcoords='offset points',color=col)
h.set(xlabel='转移负担（千磅）',ylabel='承接率（%）',ylim=(17.99,19.76))
f.legend([Line2D([],[],color=col,marker=m,ms=4) for col,m in zip(colors,['s','o','^'])],['分类专用','完全共享','半数预留'],loc='lower center',ncol=3,frameon=False)
for ext in ['pdf','svg','png']:f.savefig('dynamics.'+ext,dpi=330)

