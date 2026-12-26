# Reuse the exact simulator on a finer reserve gradient.
from pathlib import Path
p=Path('simulate.py').read_text()
a=p.index('for mode,a in');b=p.index('for policy,score',a)
p=p[:a]+'for mode,a in [(h/20,.25) for h in range(21)]:\n                '+p[b:]
p=p.replace('{"equal":0,"root":.5}.get(mode,1)','mode').replace('for target in [1,2,3]','for target in [1]').replace("P/'runs.csv.gz'","P/'gradient.csv.gz'").split("g=o.groupby")[0]
exec(compile(p,'gradient','exec'))
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,3,figsize=(10.6,3.5),sharey=True)
for e,(year,b) in zip(ax,o[o.rounds==15].groupby('year')):
 t=b.pivot_table(index='mode',columns='rule',values='served')*100
 print(year,t.idxmax(axis=1).groupby(t.idxmax(axis=1)).apply(lambda x:list(x.index)).to_dict())
 for k,c in zip(['Hybrid','Local','Scale','Live'],['#007f78','#828fa5','#c45130','#365499']):
    e.plot(t.index,t[k],lw=2.25,label=k,color=c)
 e.grid(axis='y',alpha=.2);e.set_title(str(year),weight='bold',loc='left')
 e.spines[['top','right']].set_visible(False)
 e.set_xlabel('Reserve exponent')
ax[0].set_ylabel('Reassigned mass (%)')
fig.legend(*ax[0].get_legend_handles_labels(),loc='upper center',ncol=4,frameon=False)
fig.tight_layout(rect=(0,0,1,.9));fig.savefig('gradient.pdf')
