from pathlib import Path
exec(Path('tests.py').read_text().split("for y in [2023")[0])
_,x,_=prepare(2022)
t=read(2023);t=t.loc[t.groupby(['s','c']).m.idxmax()]
lat,lon=np.radians(pd.read_csv('sgeo2023.csv',index_col=0).reindex(t.s).values.T)[:,:,None]
y,w=np.radians(pd.read_csv('rgeo2022.csv',index_col=0).reindex(x.index).values.T)
dist=12.742*np.arcsin(np.sqrt(np.sin((lat-y)/2)**2+np.cos(lat)*np.cos(y)*np.sin((lon-w)/2)**2))
mask=mask&np.isfinite(dist);ok=ok&mask[np.arange(len(t)),idx]
group=t.s.values[ok];out=[]
for j in (2,3):
 if j==3:X=np.concatenate([X,np.nan_to_num(dist)[:,:,None]],axis=2)
 fit=minimize(fun,[.15,7]+[0]*(j-2),method='BFGS',tol=1e-6)
 A=X[ok];p=softmax(np.where(mask[ok],A@fit.x,-np.inf),axis=1)
 D=A-(p[:,:,None]*A).sum(axis=1,keepdims=True)
 V=np.linalg.inv(np.einsum('ij,ijk,ijl->kl',p,D,D))
 U=pd.DataFrame(D[np.arange(len(A)),idx[ok]]).groupby(group).sum().values
 se=np.sqrt(np.diag(V@U.T@U@V*len(U)/(len(U)-1)))
 print(fit.success,fit.x,se,len(A),len(U),-fit.fun*len(A),np.max(abs(fit.jac)))
 for name,b,h in zip(['size','tie','distance_1000km'],fit.x,se):out.append([j,name,b,h,len(A),len(U),-fit.fun*len(A)])
pd.DataFrame(out,columns='terms term coefficient se n clusters ll'.split()).to_csv('distance14.csv',index=False)
