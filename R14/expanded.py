import pandas as pd,zipfile,re
y=2024
with zipfile.ZipFile('../2024.zip') as z:
 f=next(n for n in z.namelist() if '_3a_' in n.lower())
 names=['TRIFID','CHEMICAL NAME','OFFSITE RCRA ID NR','STD OTL NAME','STD OTL ADDRESS','STD OTL STATE ABBR','STD OTL ZIP CODE','OFFSITE METALS RECOVERY M24 LBS']
 d=pd.read_csv(z.open(f),sep='\t',encoding='latin1',dtype=str,usecols=lambda n:re.sub(r'^\d+\.\s*','',n) in names)
 d.columns=[re.sub(r'^\d+\.\s*','',n) for n in d]
 d=d[names];d.columns=['s','c','r','name','addr','st','zip','m']
d.c=d.c.str.strip().map({'Copper compounds':'Cu','Zinc compounds':'Zn','Lead compounds':'Pb'})
d.m=pd.to_numeric(d.m,errors='coerce')
d=d[d.c.notna()&(d.m>0)].copy()
ok=d.r.str.fullmatch('[A-Z]{2}[A-Z0-9]{10}',na=False)
cols=['name','addr','st','zip']
key=d[cols].apply(lambda x:x.str.upper().str.strip()).fillna('')
good=key.ne('').all(axis=1)
d['key']=key.agg('|'.join,axis=1)
lookup=d[ok&good].groupby('key').r.agg(lambda x:x.iloc[0] if x.nunique()==1 else 'ambiguous')
use=~ok&good&(d.key.map(lookup)!='ambiguous')
d.loc[use,'r']=d.loc[use,'key'].map(lookup).fillna('ALT'+d.loc[use,'key'])
print(len(d),ok.sum(),use.sum(),d[ok|use].m.sum()/d.m.sum())
d[ok|use].groupby(['s','c','r']).m.sum().reset_index().to_csv('expanded.csv',index=False)
