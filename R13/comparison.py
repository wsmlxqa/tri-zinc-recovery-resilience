from summary13 import *
from scipy.stats import norm
from statsmodels.stats.proportion import proportion_confint
import matplotlib.pyplot as plt
v=b.groupby(['mode','policy']).agg(rate=('rate','mean'),loss=('loss','mean'),tail=('tail','mean'),n=('tail','size'),hits=('tail','sum'))
v['lo'],v['hi']=proportion_confint(v.hits,v.n,method='wilson')
v.to_csv('policy13.csv')
print(v.round(4).to_string())
print(pd.read_csv('batch13.csv').query("policy=='P' and k==4").groupby(['mode','minimum'])[['rate','loss']].mean())
print(z.query('alpha==1 and km==0 and policy=="P"').groupby(['mode','k']).loss.mean().unstack())
for lang in ['en','zh']:
 cn=lang=='zh'
 plt.rcParams.update({'font.family':'Microsoft YaHei' if cn else 'Arial','pdf.fonttype':42,'font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b1bec7','axes.labelcolor':'#173855','text.color':'#173855'})
 fig,axs=plt.subplots(2,2,figsize=(7,4.65));fig.subplots_adjust(left=.1,right=.97,bottom=.16,top=.93,wspace=.32,hspace=.63)
 for i,(m,col,title) in enumerate(zip(['size','fit'],['#156b73','#b34a24'],['规模偏好','关系偏好（估计）'] if cn else ['Size-oriented','Estimated preferences'])):
  u=v.loc[m].loc[['P','R30','R40','R50','release','equal']]
  ax=axs[0,i];pos=np.arange(len(u))
  ax.errorbar(pos,u['tail']*100,yerr=np.vstack([u['tail']-u.lo,u.hi-u['tail']])*100,fmt='o',ms=4,capsize=3,color=col)
  ax.set(xticks=pos,xticklabels=['共享','30%','40%','50%','限时','均分'] if cn else ['Pool','30%','40%','50%','Timed','Equal'],ylim=(0,70),xlim=(-.5,5.5))
  ax.set_title('ab'[i]+'   '+title+(' · 超限概率（%）' if cn else ' · exceedance (%)'),loc='left',weight='bold',fontsize=9)
  for j,metric in enumerate(['rate','loss']):
   ax=axs[1,j];g=z.query('alpha==1 and km==0 and policy=="P" and mode==@m').groupby('k')[metric]
   ax.plot(range(1,9),g.mean(),marker=['o','s'][i],ms=3,color=col,label=title)
   ax.fill_between(np.arange(1,9),(g.mean()-1.96*g.sem()).values,(g.mean()+1.96*g.sem()).values,color=col,alpha=.15)
   ax.set(xticks=range(1,9),xlabel='联系轮次' if cn else 'Contact round')
   ax.set_title('cd'[j]+'   '+(['共享承接率（%）','共享分类损失（千磅）'] if cn else ['Pooled service (%)','Pooled loss (1,000 lb)'])[j],loc='left',weight='bold',fontsize=9)
 for ax in axs.flat:ax.grid(axis='y',color='#e2e8eb',lw=.5);ax.set_axisbelow(True);ax.tick_params(length=2)
 fig.legend(*axs[1,0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False)
 for ext in ['pdf','png']:fig.savefig('comparison_'+lang+'.'+ext,dpi=320)
