import zipfile,pandas as pd
z=zipfile.ZipFile('../2024.zip')
d=pd.read_csv(z.open(next(n for n in z.namelist() if '_3a_' in n.lower())),sep='\t',encoding='latin1',usecols=[1,5,73,74,104,123,124,171],low_memory=False)
d.columns=['s','c','lat','lon','r','y','x','m']
d=d[d.c.isin(['Copper compounds','Zinc compounds','Lead compounds'])&(pd.to_numeric(d.m,errors='coerce')>0)]
for i,u,v in [('s','lat','lon'),('r','y','x')]:
 a=d[d[i].isin(pd.read_csv('2024.csv')[i])].groupby(i)[[u,v]].median()
 print(a.describe());a.to_csv(i+'geo.csv')
