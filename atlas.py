import pandas as pd,numpy as np,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
c=['#087f78','#d45b34','#4567a4','#d7a249'];ink='#172f48'
mpl.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#bcc6cf','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
a=pd.read_csv('data/access.csv.gz');b=a.query('year==2023 and k==8 and refresh==1 and mode=="volume"')
def title(e,t):
 e.set_title(t,loc='left',weight='bold',pad=12,fontsize=11,color=ink)
def save(f,n):
 f.savefig(n+'.pdf',bbox_inches='tight');f.savefig(n+'.png',dpi=300,bbox_inches='tight');plt.close(f)
f=plt.figure(figsize=(11,7),layout='constrained');g=f.add_gridspec(2,2,height_ratios=[.7,1.3]);e=f.add_subplot(g[0,:]);e.axis('off')
x=[1,.4969,.4252,.3971,.3814]
for h,(lab,v,sub) in enumerate(zip(['Displaced','Pooled','Within radius','On shortlists','Assigned'],x,['Annual exposure','Standby budget','Feasible flow','Best coordination','First come, first served'])):
 l=h*.203
 e.add_patch(FancyBboxPatch((l+.003,.25),.17,.59,boxstyle='round,pad=.006,rounding_size=.018',edgecolor='none',facecolor=ink if h in [0,4] else '#e6f2f1'))
 col='white' if h in [0,4] else ink
 e.text(l+.014,.71,lab,color=col,weight='bold');e.text(l+.014,.48,f'{100*v:.2f}%',color=col,fontsize=17,weight='bold');e.text(l+.014,.32,sub,color=col,fontsize=8)
 if h<4:e.annotate('',(l+.201,.55),(l+.18,.55),arrowprops=dict(arrowstyle='->',color=ink))
 if h:e.text(l-.016,.09,f'−{100*(x[h-1]-v):.2f} pp',ha='center',color=c[1],weight='bold')
title(e,'A   From disrupted volume to service   /   Hybrid, 1,000 km')
e=f.add_subplot(g[1,0]);title(e,'B   Where does accessible volume disappear?')
t=b[b.radius==1000].groupby('rule')[['U','F','H','R']].mean()*100
base=0
for v,col,lab in zip([t.R,t.H-t.R,t.F-t.H,t.U-t.F],[c[0],c[1],c[3],'#9eb3ca'],['Assigned','Queue loss','List loss','Radius loss']):
 e.barh(t.index,v,left=base,color=col,height=.52,label=lab);base=base+v
e.legend(frameon=False,ncol=2,loc='lower left',fontsize=9);e.set_ylim(-1.2,2.6);e.set_xlabel('Share of displaced mass (%)')
e=f.add_subplot(g[1,1]);title(e,'C   Which constraint responds to longer reach?')
t=b[b.rule=='Hybrid'].groupby('radius')[['U','F','H','R']].mean()*100
for k,col,lab in zip(t.columns,[ink,c[2],c[1],c[0]],['Pooled','Feasible','Listed','Assigned']):
 e.plot(range(5),t[k],'o-',color=col,label=lab,lw=2,ms=4)
e.set_xticks(range(5),t.index);e.set_xlabel('Maximum distance (km)');e.set_ylabel('Coverage (%)');e.legend(frameon=False,fontsize=9)
save(f,'loss')
f,axs=plt.subplots(2,2,figsize=(11,8),layout='constrained')
e=axs[0,0];title(e,'A   Central routing frontier and decentralized outcomes')
t=pd.read_csv('data/frontier.csv').query('year==2023');e.plot(100*t.volume,t.km,color=ink,lw=2)
for (k,z),col in zip(b[b.radius==1000].groupby('rule'),c):
 v=100*z.R.mean();w=z.work.mean()/z.R.mean()
 e.plot([v,v],[np.interp(v,100*t.volume,t.km),w],ls=':',color=col);e.scatter(v,w,color=col,s=48);e.text(v-1,w+8,k,ha='right',color=col,weight='bold')
e.set(xlabel='Reassigned mass (%)',ylabel='Mean distance (km)',ylim=(0,700),xlim=(-4,46))
e=axs[0,1];title(e,'B   Paired coverage differences by arrival order')
for h,(yr,z) in enumerate(a.query('radius==1000 and k==8 and refresh==1 and mode=="volume"').groupby('year')):
 t=z.pivot(index='seed',columns='rule',values='R');v=np.sort((t.Hybrid-t.Scale)*100)
 e.scatter(v,h+np.linspace(-.18,.18,30),color=c[h],s=13);e.scatter(v.mean(),h,marker='D',color=ink,s=42)
e.axvline(0,ls='--',color='#99aabb');e.set_yticks(range(3),[2022,2023,2024]);e.set_xlabel('Hybrid minus Scale (percentage points)')
for e,k,lab in zip(axs[1],['Hybrid','Local'],['C','D']):
 title(e,lab+'   '+k+' coverage (%) by search budget')
 t=a[(a.year==2023)&(a.rule==k)&(a['mode']=='volume')&(a.refresh==1)].pivot_table(index='k',columns='radius',values='R')*100
 e.imshow(t,cmap='BuGn',vmin=0,vmax=50,aspect='auto')
 for i,j in np.ndindex(t.shape):e.text(j,i,f'{t.iloc[i,j]:.1f}',ha='center',va='center',color='white' if t.iloc[i,j]>30 else ink,weight='bold')
 e.set_xticks(range(5),t.columns);e.set_yticks(range(3),t.index);e.set(xlabel='Radius (km)',ylabel='List length')
save(f,'front')

