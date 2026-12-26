from pathlib import Path
s=Path('model.py').read_text()
for name,change in [('noTie',('*3,-np.inf','*0,-np.inf')),('flat',('np.log1p(a.T[cc])','0')),('common',('   order=', '''   for sender in t.s.unique():
    ii=np.where(t.s.values==sender)[0]
    if len(ii)>1:
     score[ii]=np.mean(score[ii],axis=0)
   order='''))]:
 z=s.replace('range(2022,2026)','[2024]').replace('if y>2022:', 'if False:').replace('  t=d[','  if rank!=4:continue\n  t=d[').replace('if rank in (1,4)','if False').replace(*change).replace('runs.csv',name+'.csv').replace('means.csv',name+'Mean.csv')
 exec(z)
 print(name,p.groupby('policy')[['total','loss']].mean())
