# coding: utf-8
import pandas as pd,numpy as np,matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib import font_manager
from pathlib import Path
from itertools import product
ink='#173451';teal='#007C76';gold='#A96A09';red='#BE483C';gray='#66798C';pale='#DFE7EA'
pol=['Reserve','Pool','Zn first'];cols=[gold,teal,red];marks=['s','o','^']
years=range(2022,2026)
d=pd.read_csv('runs.csv')
assert len(d)==19200 and not d.duplicated(['year','rank','k','b','seed','policy']).any()
assert d.total.between(0,1).all() and d.loss.min()>=0
base=d.query('k==4 and b==.2')
joint=base.query('year==2024 and rank==4')
x={}
for y in years:
 t=pd.read_csv(f'{y}.csv')
 x[y]=t.pivot_table(index='r',columns='c',values='m',aggfunc='sum',fill_value=0)
assert len(x[2024])==373 and (x[2024]>0).all(axis=1).sum()==51
def T(en,zh):return zh if cn else en
def grid(titles,labels):
 global fig,axs
 fig=plt.figure(figsize=(6.28,4.65))
 axs=[]
 for i,(name,label) in enumerate(zip(titles,labels)):
  l=.006+.505*(i%2);top=.969-.462*(i//2)
  fig.text(l,top,chr(97+i),fontsize=12,weight='bold',va='center',color=teal)
  fig.text(l+.036,top,name,fontsize=9.6,weight='bold',va='center')
  fig.text(l+.036,top-.047,label,color=gray,fontsize=7.7,va='center')
  ax=fig.add_axes([l+.077,top-.327,.377,.236]);axs.append(ax)
  ax.tick_params(length=0,pad=3)
  ax.set_axisbelow(True)
  ax.grid(axis='x',color=pale,lw=.55)
 return axs
def save(n):
 stem=n+('_zh' if cn else '')
 for ext in ['pdf','svg','png']:
  fig.savefig(stem+'.'+ext,dpi=320,facecolor='white')
 plt.close(fig)

def key(labels,colors,markers):
 fig.legend([Line2D([],[],marker=m,ms=5,color=c,ls='') for c,m in zip(colors,markers)],labels,ncol=len(labels),frameon=False,loc='lower center',bbox_to_anchor=(.5,-.006),handletextpad=.15,columnspacing=1.7)
def val(a,x,y,s,c=ink,dx=4,dy=0):
 a.annotate(s,(x,y),xytext=(dx,dy),textcoords='offset points',ha='left' if dx>0 else 'right' if dx<0 else 'center',va='center',fontsize=7.3,color=c)
def exposure():
 a,b,c,e=grid(T(['Three-category receivers','Where the mass goes','Dependence on the top three','Concentration across receivers'],['三类兼收点的数量与承接份额','各类接收点承接的质量','各污染物对前三大接收点的依赖','接收质量的集中程度']),T(['Share of identifiers vs mass (%)','2024 reported mass (million lb)','2024 share of each category (%)','2024 cumulative share of mass (%)'],['占全部接收标识及质量的比例（%）','2024 年报告质量（百万磅）','2024 年占各类物料报告量的比例（%）','2024 年接收质量的累计占比（%）']))
 for i,y in enumerate(years):
  v=x[y];u=v.gt(0).all(axis=1)
  l=u.mean()*100;r=v[u].values.sum()/v.values.sum()*100
  a.plot([l+14,r],[i,i],color='#B2C9CD',lw=2)
  for z,h,m in [(l,ink,'s'),(r,teal,'o')]:
   a.plot(z,i,m,color=h,ms=5);val(a,z,i,f'{z:.1f}',h,5)
 a.set(yticks=range(4),yticklabels=years,ylim=(3.45,-.45),xlim=(0,100),xticks=[0,25,50,75,100])
 v=x[2024];u=v.gt(0).sum(axis=1)
 w=v.sum(axis=1).groupby(u).sum()/1e6
 b.barh([1,2,3],w,color=['#AABAC6',ink,teal],height=.52)
 for j,z in w.items():val(b,z,j,f'{z:.1f}')
 b.set(yticks=[1,2,3],yticklabels=T(['One','Two','Three'],['一类','两类','三类']),xlim=(0,530),xticks=[0,150,300,450])
 h=v.sum(axis=1).nlargest(3).index
 p=v.loc[h].div(v.sum()).values*100
 c.grid(False);c.set_xlim(-.5,2.5);c.set_ylim(2.5,-.5)
 c.set(xticks=range(3),xticklabels=v.columns,yticks=range(3),yticklabels=T(['1st','2nd','3rd'],['第 1','第 2','第 3']))
 c.pcolormesh(np.arange(4)-.5,np.arange(4)-.5,p,cmap=LinearSegmentedColormap.from_list('tone',['#eff5f6','#62B6AC','#0e4358']),vmin=0,vmax=40)
 for i,j in product(range(3),repeat=2):
  z=p[i,j];c.text(j,i,f'{z:.2f}' if z>=.01 else '<0.01',ha='center',va='center',color='white' if z>24 else ink,weight='bold')
 for j in [.5,1.5]:
  c.axhline(j,color='white',lw=2);c.axvline(j,color='white',lw=2)
 w=v.sum(axis=1).sort_values(ascending=False);s=w.cumsum()/w.sum()*100
 e.grid(False);e.set_xscale('log');e.set(xticks=[1,3,10,50,373],xticklabels=['1','3','10','50','373'],ylim=(0,105),xlim=(1,373),yticks=[0,25,50,75,100])
 e.minorticks_off();e.fill_between(range(1,len(s)+1),s.values,color='#E2F2F0')
 e.plot(range(1,len(s)+1),s,color=teal,lw=1.7)
 for k in [3,10]:
  z=s.iloc[k-1];e.plot(k,z,'o',color=ink,ms=4);val(e,k,z,f'{z:.1f}%',ink,5,-5)
 e.set_xlabel(T('Receiver rank by mass (log scale)','按接收质量排序（对数刻度）'),labelpad=2)
 key(T(['Identifiers in a','Mass in a'],['图 a 接收标识占比','图 a 质量占比']),[ink,teal],['s','o'])
 save('exposure')
def pair(t):
 w=t.pivot(index='seed',columns='policy',values='total')
 return 100*(w.Pool-w.Dedicated),t[t.policy=='Pool'].set_index('seed').loss.sort_index()/1000
def stress():
 axs=grid(T(['Largest receiver offline','Three largest offline','Displacement by shock','Gains and losses in the same run'],['最大接收点停运','前三大接收点同时停运','不同冲击下的转移负担','同次仿真中的总量增益与分类损失']),T(['Gain in service (percentage points)']*2+['Mean displaced workload (thousand lb)','2024 joint shock · displacement (thousand lb)'],['共享带来的承接率增益（百分点）']*2+['平均转移负担（千磅）','2024 年联合中断 · 转移负担（千磅）']))
 a,b,c,e=axs
 for ax,r,col,off in [(a,1,ink,.16),(b,4,teal,-.16)]:
  for i,y in enumerate(years):
   g,z=pair(base.query('year==@y and rank==@r'))
   lo,q1,q3,hi=np.percentile(g,[5,25,75,95])
   ax.plot([lo,hi],[i]*2,lw=1,color=col);ax.plot([q1,q3],[i]*2,lw=5,color=col,solid_capstyle='butt')
   ax.plot(g.mean(),i,'o',mec=col,mfc='white',ms=4);val(ax,5.85,i,f'{g.mean():+.2f}',col,-1)
   c.plot([0,z.mean()],[i+off]*2,color=col,lw=1);c.plot(z.mean(),i+off,"o",ms=3.7,color=col,clip_on=False)
   if z.mean()>.001:val(c,z.mean(),i+off,f'{z.mean():.1f}',col)
  ax.set(xlim=(-.25,6),xticks=range(5))
 for ax in [a,b,c]:ax.set(yticks=range(4),yticklabels=years,ylim=(3.45,-.45))
 c.set(xlim=(0,365),xticks=[0,100,200,300])
 g,z=pair(joint);mask=z>100
 assert mask.sum()==51 and g.min()>0
 for f,col in [(mask,red),(~mask,teal)]:
  e.scatter(g[f],z[f],s=13,alpha=.73,c=col,lw=.3,edgecolors='white')
 e.set(xlim=(0,2.5),ylim=(-100,1700),yticks=[0,500,1000,1500],xticks=np.arange(0,2.6,.5))
 e.set_xlabel(T('Service gain (percentage points)','承接率增益（百分点）'),labelpad=2)
 e.text(.54,.92,T('51 / 100 > 100k','51 / 100 超过十万磅'),transform=e.transAxes,fontsize=7.6,color=red,va='top')
 key(T(['Largest only','Three largest','Loss > 100k lb in d'],['单点中断','联合中断','图 d 损失超过 10 万磅']),[ink,teal,red],['s','s','o'])
 save('stress')
def allocation():
 a,b,c,e=grid(T(['Who gains access?','The cost of extra service','How often is work displaced?','Distribution of losses'],['哪些类别获得了更多服务？','总承接增益与转移负担','负担转移出现的频率','转移负担的分布']),T(['Change from dedicated service (pp)','Mean displacement (thousand lb)','Runs with displacement > 100k lb, out of 100','Runs above each threshold (%)'],['相对分类专用的承接率变化（百分点）','平均转移负担（千磅）','100 次中转移负担超过 10 万磅的次数','转移负担超过给定阈值的比例（%）']))
 m=joint.groupby('policy').mean(numeric_only=True)
 a.axvline(0,color=gray,lw=.8);labels=T(['Reserve','Pool','Zn first'],['预留','共享','锌优先'])
 for i,(p,col,mk) in enumerate(zip(pol,cols,marks)):
  t=joint[joint.policy==p];v=(m.loc[p]-m.loc['Dedicated'])*100
  for j,s in enumerate(['Cu','Pb','Zn']):
   y=j+(i-1)*.24;z=v[s];a.plot([0,z],[y,y],lw=1,color=col);a.plot(z,y,mk,color=col,ms=4)
   val(a,z,y,f'{z:+.2f}' if abs(z)>.005 else '0',col,5 if z>=0 else -5)
  r=t.loss/1000;z=r.mean()
  b.plot(v.total,z,mk,color=col,ms=6)
  val(b,v.total,z,f'{labels[i]}  {z:.0f}',col,-6)
  c.barh(i,sum(r>100),height=.48,color=col);val(c,sum(r>100),i,str(sum(r>100)),col)
  xx=np.unique(np.r_[.001,r[r>.001],1600])
  e.step(xx,[(r>q).mean()*100 for q in xx],where='post',color=col,lw=1.45,ls=['--','-',':'][i])
 a.set(yticks=range(3),yticklabels=['Cu','Pb','Zn'],ylim=(2.5,-.5),xlim=(-1.25,2.6),xticks=[-1,0,1,2])
 b.text(.05,.92,T('Pb: 85% of pooled loss','共享损失中铅占约 85%'),transform=b.transAxes,fontsize=7,color=ink,va='top')
 b.set(xlim=(0,1.65),ylim=(0,490),xticks=[0,.5,1,1.5]);b.set_xlabel(T('Mean service gain (pp)','平均承接率增益（百分点）'),labelpad=2)
 c.set(yticks=range(3),yticklabels=labels,ylim=(2.5,-.5),xlim=(0,100))
 e.set(xlim=(0,1600),xticks=[0,400,800,1200,1600],ylim=(-2,82))
 e.set_xlabel(T('Threshold (thousand lb)','转移负担阈值（千磅）'),labelpad=2)
 key(T(['Half reserved','Pooled','Zinc first'],['半数预留','完全共享','锌优先']),cols,marks)
 save('allocation')
def sensitivity():
 a,b,c,e=grid(T(['More contacts','More standby capacity','Frequency and severity','Alternative partner selection'],['增加联系机会','提高备用比例','频率与损失规模','改变伙伴选择规则']),T(['Mean displacement (thousand lb)']*2+['Pooled service · 100 runs per setting','Mean displacement (thousand lb)'],['平均转移负担（千磅）']*2+['完全共享 · 每个情景 100 次','平均转移负担（千磅）']))
 s=d.query('year==2024 and rank==4')
 for ax,f,cond,lab in [(a,'k','b==.2',T('Contacts per stream','每类物料联系次数')),(b,'b','k==4',T('Standby share (%)','备用比例（%）'))]:
  ax.grid(False);ax.grid(axis='y',color=pale,lw=.55)
  for i,(p,col,mk) in enumerate(zip(pol,cols,marks)):
   v=s.query(cond+' and policy==@p').groupby(f).loss.mean()/1000
   xx=v.index.values*(100 if f=='b' else 1)
   ax.plot(xx,v,marker=mk,color=col,ms=4,lw=1.35,ls=['--','-',':'][i])
   if p=='Pool':
    for u,w in zip(xx,v):val(ax,u,w,f'{w:.0f}',col,0,8)
  ax.set(ylim=(0,755),yticks=[0,200,400,600],xticks=xx);ax.margins(x=.09);ax.set_xlabel(lab,labelpad=2)
 t=s.query('k==4 and policy=="Pool"')
 for j,(q,g) in enumerate(t.groupby('b')):
  freq=(g.loss>1).sum();avg=g.loss.mean()/1000
  c.plot(avg,freq,'o',ms=6,color=teal);val(c,avg,freq,f'{q:.0%}',teal,6 if j<2 else -6)
 c.set(xlim=(0,550),ylim=(50,70),yticks=[50,55,60,65,70],xticks=[0,150,300,450])
 c.set_xlabel(T('Mean displacement (thousand lb)','平均转移负担（千磅）'),labelpad=2)
 c.set_ylabel(T('Runs > 1 lb','超过 1 磅的次数'),labelpad=2)
 v=pd.read_csv('ranking_table.csv',index_col=[0,1]).loss.unstack()/1000
 for j,h in enumerate(['baseline','noTie','flat','common']):
  l,r=v.loc[h,['Reserve','Pool']]
  e.plot([l,r],[j,j],color='#B8CACA',lw=2)
  for z,col,mk in [(l,gold,'s'),(r,teal,'o')]:e.plot(z,j,mk,color=col,ms=4)
  val(e,r,j,f'{r:.0f}',teal)
 e.set(yticks=range(4),yticklabels=T(['Base','No tie','No size','Shared list'],['基准','无关系偏好','无规模偏好','共同名单']),ylim=(3.45,-.45),xlim=(0,1100),xticks=[0,300,600,900])
 e.tick_params(axis='y',labelsize=7)
 key(T(['Half reserved','Pooled','Zinc first'],['半数预留','完全共享','锌优先']),cols,marks)
 save('sensitivity')
for cn in [False,True]:
 plt.rcParams.update({'font.family':T('Arial','Microsoft YaHei'),'font.size':8,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#a0b3c0','axes.linewidth':.65,'pdf.fonttype':42,'svg.fonttype':'none','axes.unicode_minus':False})
 for func in [stress,allocation]:func()



