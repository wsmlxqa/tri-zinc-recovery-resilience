from pathlib import Path
exec(Path('tests.py').read_text().split("for y in [2023")[0])
A=X[ok];p=softmax(np.where(mask[ok],A@fit.x,-np.inf),axis=1)
D=A-(p[:,:,None]*A).sum(axis=1,keepdims=True)
V=np.linalg.inv(np.einsum('ij,ijk,ijl->kl',p,D,D))
t=read(2023);groups=t.loc[t.groupby(['s','c']).m.idxmax()].s.values[ok]
U=pd.DataFrame(D[np.arange(len(A)),idx[ok]]).groupby(groups).sum().values
se=np.sqrt(np.diag(V@U.T@U@V*len(U)/(len(U)-1)))
print(len(A),len(U),se,fit.x-1.96*se,fit.x+1.96*se,-fun(fit.x)*len(A),1-fun(fit.x)/fun(np.zeros(2)))
pd.DataFrame(dict(term=['size','tie'],estimate=fit.x,cluster_se=se,lower=fit.x-1.96*se,upper=fit.x+1.96*se,loglik=-fun(fit.x)*len(A),rho2=1-fun(fit.x)/fun(np.zeros(2)),clusters=len(U),n=len(A))).to_csv('inference.csv',index=False)
z=pd.read_csv('tests.csv')
print(z.query("k==4 and case in ['highPb','fit']").groupby(['case','f'])[['rate','loss','Cu','Pb','Zn']].mean())
print(z.query("case=='base'").groupby(['k','f']).empty if False else z.query("case=='base'").groupby(['k','f'])['empty'].mean().unstack()[[.5,1]])
