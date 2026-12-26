from pathlib import Path
s=Path('paired.py').read_text().replace('req=np.bincount(r*3+cc,rem,','req=np.bincount(r*3+cc,np.where(rem>=minimum,rem,0),').replace('rem*=np.clip','rem*=np.where(rem<minimum,1,np.clip').replace('[r,cc],0,1)','[r,cc],0,1))').replace('for alpha,km in [(1,0),(.75,0),(.5,0),(1,500),(1,1000)]:','for minimum in [1000,10000]:\n   alpha,km=1,0').replace('core=alpha==1 and km==0','core=False').replace('seed,mode,alpha,km','seed,mode,minimum,km').replace('mode alpha km','mode minimum km').replace('paired13.csv','batch13.csv')
exec(s)
