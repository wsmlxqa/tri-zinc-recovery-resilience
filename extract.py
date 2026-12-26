from pathlib import Path
import zipfile,hashlib,subprocess,pandas as pd
D=Path('data');D.mkdir(exist_ok=True)
meta=[]
for y in range(2022,2025):
 p=Path('..')/f'{y}.zip'
 u=f'https://www.epa.gov/system/files/other-files/2026-12/us_{y}_1.zip'
 if not p.exists():subprocess.run(['curl','-fsSL',u,'-o',str(p)],check=True)
 z=zipfile.ZipFile(p); f=z.open(f'US_3a_{y}.txt')
 h=f.readline().decode('latin1').split('\t')
 assert 'M24 LBS' in h[171] and 'FRS ID' in h[129]
 rows=[];n=0; q=0
 for l in f:
  v=l.decode('latin1').split('\t')
  if v[4]!='N982' or v[11]!='Pounds' or v[121]!='US':continue
  m=float(v[171] or 0)
  if m<=0:continue
  n+=1;q+=m
  if not v[129].isdigit() or not all(v[i] for i in [73,74,123,124]):continue
  rows.append([v[1],v[129],*map(float,[v[i] for i in [73,74,123,124]]),m])
 a=pd.DataFrame(rows,columns='s r lat lon x y m'.split())
 a=a[a.lat.between(24,50)&a.x.between(24,50)&a.lon.between(-125,-66)&a.y.between(-125,-66)]
 a=a.groupby(['s','r'],as_index=False).agg(dict(lat='median',lon='median',x='median',y='median',m='sum'))
 a.to_csv(D/f'{y}.csv',index=False)
 print(y,n,q,len(a),a.s.nunique(),a.r.nunique(),a.m.sum(),a.groupby('r').m.sum().nlargest(4).tolist())
 meta.append([y,u,hashlib.sha256(p.read_bytes()).hexdigest(),n,q,len(a),a.m.sum()])
pd.DataFrame(meta,columns='year url sha256 positive_rows pounds arcs retained_lb'.split()).to_csv(D/'sources.csv',index=False)
