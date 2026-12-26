from pathlib import Path
s=Path('model.py').read_text()
s=s.replace('range(2022,2026)','[2024]').replace('if y>2022:', 'if False:').replace('  t=d[','  if rank!=4:continue\n  t=d[').replace('if rank in (1,4)','if False').replace('prior*3','prior*6').replace('runs.csv','strong.csv').replace('means.csv','strongMean.csv')
exec(s)
print(p.groupby('policy')[['total','loss']].mean())
