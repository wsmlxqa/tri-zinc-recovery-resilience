import pandas as pd,zipfile
for y in range(2022,2026):
 z=zipfile.ZipFile(f'../{y}.zip')
 f=next(n for n in z.namelist() if '_3a_' in n.lower())
 d=pd.read_csv(z.open(f),sep='\t',encoding='latin1',low_memory=False,usecols=[1,5,104,110,171])
 d.columns=['s','c','r','st','m']
 d.c=d.c.str.strip().map({'Zinc compounds':'Zn','Lead compounds':'Pb','Copper compounds':'Cu'})
 d.m=pd.to_numeric(d.m,errors='coerce')
 d=d[(d.m>0)&d.c.notna()]
 a=d[d.r.str.fullmatch('[A-Z]{2}[A-Z0-9]{10}',na=False)]
 print(y,len(d),len(a),a.m.sum()/d.m.sum(),a.groupby('r').st.nunique().max(),a.groupby('r').m.sum().nlargest(3))
 a.groupby(['s','c','r','st'],dropna=False).m.sum().reset_index().to_csv(f'{y}.csv',index=False)
