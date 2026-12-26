from network_stats import *
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from scipy.spatial.distance import cdist
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none','text.color':'#163853','axes.unicode_minus':False})
d=read(2024);g=graph(d)
h=list(d.groupby('r').m.sum().nlargest(3).index)
colors=['#B9562B','#5761A6','#008679','#214C6C']
cats=['Cu','Pb','Zn','All']
names=['铜化合物','铅化合物','锌化合物','三层合并']
def layout():
 comps=sorted(nx.connected_components(g),key=len,reverse=True)
 nodes=sorted(comps[0]);N=len(nodes)
 print([('R'+r in nodes) for r in h])
 a=nx.to_numpy_array(g.subgraph(nodes),nodelist=nodes)
 p=np.random.default_rng(42).normal(size=(N,2))
 for t in range(420):
  L=np.maximum(.02,cdist(p,p))
  w=1/L**2-a*L/3
  delta=p*w.sum(1)[:,None]-w@p
  p+=delta/np.maximum(.1,np.linalg.norm(delta,axis=1))[:,None]*.52*(1-t/420)
 p-=p.mean(0)
 length=np.linalg.norm(p,axis=1)
 p=p/length[:,None]*(length[:,None]/max(length))**.76*.78
 pos=dict(zip(nodes,p))
 for j,comp in enumerate(comps[1:]):
  rad,total,num=(.86,72,j) if j<72 else (.976,88,j-72)
  k=2*np.pi*num/total
  center=np.array([np.cos(k),np.sin(k)])*rad
  sub=g.subgraph(sorted(comp))
  for n,v in nx.spring_layout(sub,seed=j,scale=.026 if len(comp)<4 else .035).items():
   pos[n]=center+v
 pd.DataFrame(pos,index=['x','y']).T.rename_axis('node').to_csv('positions.csv')
 return pos
def save(n):
 for ext in ['pdf','png','svg']:plt.savefig(n+'.'+ext,dpi=330,facecolor='white')
 plt.close()
def full():
 pos=pd.read_csv('positions.csv',index_col=0).T.to_dict('list') if Path('positions.csv').exists() else layout()
 assert set(pos)==set(g)
 fig=plt.figure(figsize=(6.28,7.32))
 for i,c in enumerate(cats):
  t=d[d.c==c] if i<3 else d.groupby(['s','r'],as_index=False).m.sum()
  v=t.groupby('r').m.sum();col=colors[i]
  ax=fig.add_axes([.005+.50*(i%2),.523-.47*(i//2),.49,.408])
  ax.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),aspect='equal');ax.axis('off')
  ax.text(0,1.106,'abcd'[i]+'   '+names[i],color=col,weight='bold',fontsize=10,transform=ax.transAxes)
  ax.text(0,1.036,f'{t.s.nunique()} 个转出点   /   {len(v)} 个接收点   /   {len(t)} 条边',transform=ax.transAxes,fontsize=7.5)
  edges=[[pos['S'+s],pos['R'+r]] for s,r in zip(t.s,t.r)]
  ax.add_collection(LineCollection(edges,linewidths=.29+.95*(t.m/1.26e8)**.36,colors=col,alpha=.48))
  ax.scatter(*np.array([pos['S'+s] for s in t.s.unique()]).T,s=2.1,c='#879AA9',lw=0)
  ax.scatter(*np.array([pos['R'+r] for r in v.index]).T,s=4+100*(v/1.26e8)**.64,c=col,edgecolors='white',lw=.26,zorder=4)
  for j,r in enumerate(h):
   z=pos['R'+r]
   ax.scatter(*z,s=10+136*(v[r]/1.26e8)**.64,facecolor='none',edgecolor='#142b3a',lw=.7,zorder=5)
   ax.annotate(str(j+1),z,xytext=[(-10,10),(3,-14),(12,7)][j],textcoords='offset points',ha='center',va='center',fontsize=7,weight='bold',bbox=dict(fc='white',ec='none',pad=.25),arrowprops=dict(arrowstyle='-',color='#253E50',lw=.55),zorder=8)
 fig.text(.5,.015,'灰点  转出设施      彩点  接收设施      连线  厂外回收关系      黑圈  合并质量前三位',ha='center',fontsize=8)
 save('layers')
if __name__=='__main__':full()

def ego():
 fig=plt.figure(figsize=(6.28,4.9))
 t=d[d.r.isin(h)]
 assert t.s.nunique()==71 and len(t)==141 and t.groupby('s').r.nunique().max()==1
 for i,r in enumerate(h):
  ax=fig.add_axes([.01,.676-.303*i,.98,.265])
  ax.axis('off');ax.set(xlim=(0,100),ylim=(-.6,4.05))
  z=t[t.r==r].pivot_table(index='s',columns='c',values='m',aggfunc='sum',fill_value=0)
  z=z.loc[z.index[np.argsort(-(z.gt(0).values@[2,1,3]))]]
  ax.text(.3,3.53,'abc'[i]+'   接收点 '+str(i+1),fontsize=10,weight='bold')
  ax.text(21,3.53,f'{len(z)} 家转出设施    /    {z.gt(0).sum().sum()} 条分类关系',fontsize=8)
  ax.text(99,3.53,f'合计  {z.values.sum()/1e6:.2f} 百万磅',ha='right',weight='bold')
  ax.plot([0,100],[3.2,3.2],lw=.55,c='#ADC0C9')
  xx=np.linspace(7,60,len(z))
  for x in xx:ax.plot([x,x],[0,2.65],lw=.4,color='#CBD8DF')
  ax.scatter(xx,np.repeat(2.65,len(z)),s=7,c='#6B8294',lw=0,zorder=4)
  for j,cat in enumerate(cats[:3]):
   y=2-j;col=colors[j];v=z[cat];mask=v>0
   ax.text(.4,y,cat,va='center',color=col,weight='bold')
   ax.scatter(xx[mask],np.repeat(y,mask.sum()),s=10,facecolor=col,lw=0,zorder=3)
   ax.text(64,y,f'{mask.sum()} 家',va='center',color=col,fontsize=7.4)
   ax.text(84,y,f'{v.sum()/1e6:.3f}',va='center',ha='right',color=col,weight='bold')
   ax.add_patch(PathPatch(MPath([(85,y),(91,y),(92,1),(96,1)],[1,4,4,4]),lw=1+10*np.sqrt(v.sum()/1.22e8),edgecolor=col,facecolor='none',alpha=.80))
  ax.scatter(97,1,s=180,color='#163853',zorder=6);ax.text(97,1,str(i+1),ha='center',va='center',color='white',weight='bold',zorder=7)
 fig.text(.015,.957,'转出设施及其申报类别',weight='bold',fontsize=9)
 fig.text(.99,.957,'来源数      质量（百万磅）     接收点',ha='right',weight='bold',fontsize=8)
 fig.text(.5,.02,'每列代表一家转出设施，彩点表示该设施报告的类别。曲线宽度随汇总质量增加。',ha='center',fontsize=7.6)
 save('ego')
if __name__=='__main__':ego()

