import matplotlib as mpl
mpl.use('Agg')
import pandas as pd,numpy as np,matplotlib.pyplot as plt
mpl.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#c6cfda','axes.labelcolor':'#203655','text.color':'#203655','pdf.fonttype':42})
colors={'Hybrid':'#007f78','Local':'#828fa5','Scale':'#c45130','Live':'#365499'}
df=pd.read_csv('data/runs.csv.gz')
assert len(df)==32400 and (df.served<=df.bound+1e-9).all()
a=df[(df['rank']==1)&(df.slack==.25)]
def final(fig,name):
 fig.tight_layout(pad=1.4);fig.savefig(name+'.pdf',bbox_inches='tight');plt.close()
fig,ax=plt.subplots(1,2,figsize=(10,3.8))
for year,c in zip([2022,2023,2024],['#7485a3','#007f78','#c45130']):
 b=pd.read_csv(f'data/{year}.csv')
 t=b.groupby('r').m.sum().sort_values(ascending=False);v=t.cumsum()/t.sum()
 ax[0].plot(range(1,21),100*v.iloc[:20],label=str(year),color=c,lw=2)
 if year==2023:
  print(v.iloc[[0,2,9,19]])
  hub=t.index[0];B=b[b.r==hub]
  ax[1].scatter(b.lon,b.lat,s=10,c='#d4dbe3')
  for _,p in B.iterrows():ax[1].plot([p.lon,p.y],[p.lat,p.x],color='#007f78',alpha=.72,lw=.55+4*np.sqrt(p.m/t.iloc[0]))
  ax[1].scatter(B.lon,B.lat,s=18,c='#007f78')
  ax[1].scatter(p.y,p.x,s=95,c='#c45130',marker='D',zorder=5)
ax[0].set(xlabel='Number of largest receivers',ylabel='Cumulative mass (%)',xticks=[1,5,10,15,20],ylim=(25,101))
ax[0].legend(frameon=False);ax[1].set(xlabel='Longitude',ylabel='Latitude')
for e,title in zip(ax,['A   Concentration of reported flows','B   Largest receiver and senders, 2023']):e.set_title(title,loc='left',fontweight='bold',fontsize=11)
final(fig,'network')
fig,ax=plt.subplots(1,2,figsize=(10,3.9))
b=a.query('year==2023 and mode=="volume"')
for k,c in colors.items():
 v=b[b.rule==k].groupby('rounds')
 ax[0].plot([1,5,15],100*v.served.mean(),color=c,lw=2,marker='o',label=k)
 ax[0].fill_between([1,5,15],100*v.served.min().values,100*v.served.max().values,color=c,alpha=.14)
ax[0].axhline(100*b.bound.iloc[0],ls='--',color='#71819a')
ax[0].set(xlabel='Contact rounds',ylabel='Reassigned mass (%)',xticks=[1,5,15],ylim=(0,52))
ax[0].legend(frameon=False,ncol=2,fontsize=9,loc='lower right',bbox_to_anchor=(1,.21))
for i,k in enumerate(colors):
 z=a.query('year==2023 and rounds==15 and rule==@k').groupby('mode').served.mean()
 ax[1].bar(np.arange(4)+.185*(i-1.5),100*z[['equal','root','volume','restricted']],.17,color=colors[k])
ax[1].set(xticks=range(4),xticklabels=['Equal','Square root','Volume','Screened'],ylim=(0,52),ylabel='Reassigned mass (%)')
for e,title in zip(ax,['A   Search under proportional reserves','B   Same reserve, different access (15 rounds)']):
 e.set_title(title,loc='left',fontweight='bold',fontsize=11);e.grid(axis='y',alpha=.18);e.set_axisbelow(True)
final(fig,'policy')
for k in colors:
 z=b.query('rounds==15 and rule==@k')
 print(k,z[['served','km','complete']].mean().values)

