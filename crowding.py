from pathlib import Path
exec(Path('access.py').read_text().split('out=[]')[0])
rows=[]
for yr in [2022,2023,2024]:
 s,r,d,f=network(yr);m=f.sum(0);h=m.argmax();ids=np.where(f[:,h]>0)[0];q=f[ids,h]/m[h];D=d[ids]
 c=m*.25/m[h];c[h]=0
 for k in [3,8,15]:
  for radius in [500,1000,2000,6000]:
   E=(D<=radius)&(c>0)
   L=np.zeros_like(E);np.put_along_axis(L,np.argsort(-np.where(E,m,-np.inf),axis=1)[:,:k],True,axis=1);L&=E
   H=optimum(L,q,c)
   cover=c[L.any(0)].sum()
   for kind in ['static','dedup']:
    B=L.copy()
    if kind=='dedup':
     # Preserve seven common contacts at K=8. Replace last entry with the largest globally unused eligible site.
     used=B.any(0)
     for i in np.argsort(-q):
      candidates=np.flatnonzero(E[i]&~used)
      shared=np.flatnonzero(B[i]&(B.sum(0)>1))
      if len(shared)*len(candidates):
       j=candidates[np.argmax(c[candidates])]
       B[i,shared[np.argmin(c[shared])]]=False
       used[j]=B[i,j]=True
    assert (L.sum(1)==B.sum(1)).all()
    rows.append([yr,k,radius,kind,B.any(0).sum(),c[B.any(0)].sum(),optimum(B,q,c)])
a=pd.DataFrame(rows,columns='year k radius kind distinct union H'.split())
a.to_csv(P/'crowding.csv',index=False)
print(a.query('k==8 and radius>=2000').to_string(index=False))
