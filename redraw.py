from pathlib import Path
exec(Path('atlas.py').read_text().split('f=plt.figure')[0])
from matplotlib.ticker import PercentFormatter
C={'Local':'#77869b','Hybrid':c[0],'Scale':c[1],'Live':c[2]}
def grid(e):e.grid(axis='y',alpha=.19);e.set_axisbelow(True)
def canvas():
 f,z=plt.subplots(2,2,figsize=(11,7.4),layout='constrained')
 return f,z.ravel()
f,z=canvas()
for yr,col in zip([2022,2023,2024],[c[2],c[0],c[1]]):
 d=pd.read_csv(f'data/{yr}.csv')
 v=d.groupby('r').m.sum().sort_values(ascending=False)
 z[0].semilogx(np.arange(len(v))+1,v.cumsum()/v.sum()*100,label=str(yr),color=col,lw=2)
 if yr==2023:
  h=d[d.r==v.index[0]].sort_values('m',ascending=False)
  for _,p in d.iterrows():z[1].plot([p.lon,p.y],[p.lat,p.x],color='#c1cfda',lw=.6,alpha=.5)
  for _,p in h.iterrows():z[1].plot([p.lon,p.y],[p.lat,p.x],color=c[0],lw=.6+4*p.m/h.m.max(),alpha=.68)
  z[1].scatter(h.lon,h.lat,color=c[2],s=16);z[1].scatter(p.y,p.x,s=90,marker='D',color=c[1])
  v=d.groupby('s').r.count().value_counts().sort_index()
  z[2].bar(v.index,v,color=[c[1]]+[c[2]]*(len(v)-1))
  for x,y in v.items():z[2].text(x,y+5,str(y),ha='center')
  z[2].set(ylim=(0,255),xlabel='Receivers per sender',ylabel='Senders')
  z[3].bar(range(1,len(h)+1),100*h.m/h.m.sum(),color=c[0])
  z[3].set(xlabel='Affected sender rank',ylabel='Share of hub load (%)')
z[0].set(xlabel='Largest receivers included (log scale)',ylabel='Cumulative mass (%)');z[0].legend(frameon=False)
z[1].set(xlabel='Longitude',ylabel='Latitude')
for e,t in zip(z,['A   Concentration across reporting years','B   Millport links within the 2023 network','C   Observed fallback relationships, 2023','D   Exposure within the largest hub, 2023']):title(e,t);grid(e)
save(f,'network')
f,z=canvas()
t=pd.read_csv('data/runs.csv.gz').query('year==2023 and rank==1 and slack==.25')
for i,(k,col) in enumerate(C.items()):
 y=t[(t.rule==k)&(t['mode']=='volume')]
 u=y.groupby('rounds').served
 z[0].plot([1,5,15],u.mean()*100,'o-',color=col,label=k,lw=2)
 z[0].fill_between([1,5,15],100*u.min().values,100*u.max().values,color=col,alpha=.15)
 y=y.query('rounds==15')
 z[1].scatter(y.km,100*y.served,s=14,color=col,alpha=.5)
 z[1].text(y.km.mean(),100*y.served.mean()+5,k,ha='center',color=col,weight='bold')
 v=t[(t.rule==k)&(t.rounds==15)].groupby('mode')[['served','complete']].mean().loc[['equal','root','volume','restricted']]
 for j,e in enumerate(z[2:]):e.bar(np.arange(4)+.185*(i-1.5),v.iloc[:,j]*100,.17,color=col);e.set_xticks(range(4),['Equal','Root','Volume','Screened']);e.set_ylabel('Percent')
z[0].axhline(49.69,color=ink,ls='--');z[0].legend(frameon=False,ncol=2,fontsize=8,loc='upper center',bbox_to_anchor=(.5,-.21));z[0].set(xlabel='Contact round',ylabel='Coverage (%)',xticks=[1,5,15])
z[1].set(xlim=(280,1040),ylim=(0,58),xlabel='Mean distance served (km)',ylabel='Coverage (%)')
for e,t in zip(z,['A   Speed of reassignment','B   Distance and coverage by seed','C   Mass reassigned after 15 rounds','D   Senders fully served after 15 rounds']):title(e,t);grid(e)
save(f,'policy')
g=pd.read_csv('data/gradient.csv.gz').query('rounds==15')
f,z=canvas()
for e,(year,t) in zip(z,g.groupby('year')):
 p=t.pivot_table(index='mode',columns='rule',values='served')*100
 for k,col in C.items():e.plot(p.index,p[k],color=col,lw=2,label=k)
 e.set(xlabel='Reserve exponent',ylabel='Coverage (%)',ylim=(0,55));title(e,chr(65+year-2022)+'   '+str(year));grid(e)
z[0].legend(ncol=2,frameon=False,fontsize=8)
res=g.pivot_table(index='year',columns=['mode','rule'],values='served')
for j,(_,t) in enumerate(res.iterrows()):
 p=t.unstack()
 for k,col in C.items():
  ix=np.where(p.idxmax(axis=1)==k)[0]
  z[3].scatter(p.index[ix],np.full(len(ix),j),s=110,c=col,marker='s')
z[3].set(yticks=[0,1,2],yticklabels=[2022,2023,2024],ylim=(-.6,2.6),xlabel='Reserve exponent')
title(z[3],'D   Highest mean at each tested setting')
save(f,'gradient')
f,z=canvas()
a=pd.read_csv('data/adaptive.csv.gz').query('gain==1 and tie==0 and g==1')
for (i,j),col,name in zip([(0,0),(1,0),(0,1),(1,1)],[ink,c[0],c[1],c[2]],['Static','Personal','Public','Both']):
 for e,metric in zip(z,['served','overlap','switch','complete']):
  v=a[(a.learn==i)&(a.broadcast==j)].groupby('period')[metric].mean()
  e.plot(v.index,v*100,'o-',color=col,label=name,ms=3);e.set(xlabel='Order cycle',ylabel='Percent',xticks=[1,3,6,9,12])
for e,t in zip(z,['A   Mass served','B   Pairwise first-choice overlap','C   Change of first choice','D   Senders fully served']):title(e,t);grid(e)
z[1].legend(frameon=False,ncol=2,fontsize=8)
save(f,'learning')

