from pathlib import Path
import subprocess,sys,os
os.environ.update(PYTHONUTF8='1',MPLBACKEND='Agg',PYTHONDONTWRITEBYTECODE='1')
for n in 'network_stats model robustness audit6 validate6 strong6 check_links tables run9 plots fig10 network_draw surface inference english paired batch comparison'.split():
 print('Running',n,flush=True)
 subprocess.run([sys.executable,n+'.py'],check=True,cwd=Path(__file__).resolve().parent)
