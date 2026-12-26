from pathlib import Path
exec(Path('simulate.py').read_text().split('def validate')[0])
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
rows=[]
for yr in [2022,2023,2024]:
 s,r,d,f=network(yr);m=f.sum(0);h=m.argmax();ids=np.where(f[:,h]>0)[0]
 q=f[ids,h]/m[h];D=d[ids];c=m*.25/m[h];c[h]=0
 i,j=np.where((D<=1000)&(c>0))
 n=len(i)
 A=coo_matrix((np.ones(n*2),(np.r_[i,j+len(q)],np.tile(np.arange(n),2))),shape=(len(m)+len(q),n))
 def solve(cost,v=None):
  z=linprog(cost,A_ub=A,b_ub=np.r_[q,c],A_eq=None if v is None else np.ones((1,n)),b_eq=None if v is None else [v],method='highs',options={'primal_feasibility_tolerance':1e-10})
  assert z.success,z.message
  return z.fun
 hi=-solve(-np.ones(n))
 a=pd.read_csv(P/'access.csv.gz');a=a[(a.year==yr)&(a.radius==1000)&(a['mode']=='volume')&(a.k==8)&(a.refresh==1)]
 assert abs(hi-a.F.mean())<1e-7
 for v in np.linspace(.005,hi,70):rows.append([yr,v,solve(D[i,j],v)/v])
 print(yr)
 for name,t in a.groupby('rule'):
  v=t.R.mean();print(name,round(v,4),round(t.work.mean()/v,2),round(solve(D[i,j],v)/v,2))
 t=a.pivot(index='seed',columns='rule',values='R')
 print((t.Hybrid-t.Scale).describe())
pd.DataFrame(rows,columns=['year','volume','km']).to_csv(P/'frontier.csv',index=False)

