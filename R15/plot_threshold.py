import matplotlib as mpl
mpl.use('Agg')
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from matplotlib.lines import Line2D
from pathlib import Path
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#afbec3','xtick.color':'#364f60','ytick.color':'#364f60','text.color':'#16334a','axes.labelcolor':'#16334a','xtick.major.size':0,'ytick.major.size':0})
ink='#16334a';teal='#00786e';red='#bf501f';gray='#577085'
d=pd.read_csv('loss15.csv').pivot(index='seed',columns='policy',values='loss_t')
t=pd.read_csv('threshold15.csv');v=t[t.threshold_t!='mean'].copy()
def save(fig,n):
 fig.savefig(n+'.pdf');fig.savefig(n+'.png',dpi=400)

f,(a,b)=plt.subplots(1,2,figsize=(7.05,3.25),gridspec_kw={'width_ratios':[1.1,1]})
f.subplots_adjust(left=.075,bottom=.25,top=.82,right=.97,wspace=.36)
for ax,ttl in [(a,'a   Probability of a larger shortfall'),(b,'b   Timed minus fixed reservation')]:
 ax.set_title(ttl,loc='left',fontsize=9,pad=14,weight='bold')
 ax.set_axisbelow(True)
a.grid(axis='y',color='#dee6e8',lw=.6)
for val in [45.359237,226.796185]:a.axvline(val,ls=':',color=gray,lw=.9)
for key,c,l,s in [('release',red,'Timed','-'),('R50',teal,'Fixed 50%','--')]:
 x=np.sort(d.iloc[:1000][key].values);a.step(np.r_[0,x],100-np.arange(1001)/10,where='post',color=c,lw=1.55,ls=s,label=l)
 for h in [45.359237,226.796185]:a.scatter(h,(x>h).mean()*100,color=c,s=17,edgecolors='white',linewidth=.55,zorder=4)
a.set(xlim=(0,250),ylim=(-1,100),xticks=[0,45.359237,100,150,226.796185],xticklabels=['0','45.36','100','150','226.80'],xlabel='Shortfall threshold (t)')
a.yaxis.set_major_formatter(PercentFormatter(100,decimals=0));a.legend(frameon=False,handlelength=2.1,loc='upper right',fontsize=8)
b.axvline(0,lw=.9,c=ink);b.grid(axis='x',lw=.5,color='#e1e9ea')
for block,dy,marker,col,lab in [('main',.1,'o',ink,'Main (1,000)'),('replication',-.1,'s','#648dab','New draws (5,000)')]:
 q=v[v.block==block];b.errorbar(q.difference,np.arange(3,-1,-1)+dy,xerr=q.high-q.difference,fmt=marker,color=col,ms=4,capsize=2,lw=1.2,label=lab)
b.set(yticks=range(3,-1,-1),yticklabels=['45.36 t','100 t','150 t','226.80 t'],ylim=(-.45,3.5),xticks=[-10,0,10,20],xlim=(-12,22),xlabel='Difference (percentage points)')
b.legend(frameon=False,ncol=2,loc='upper center',bbox_to_anchor=(.46,-.23),fontsize=7.2,columnspacing=.8,handletextpad=.15)
save(f,'threshold')
