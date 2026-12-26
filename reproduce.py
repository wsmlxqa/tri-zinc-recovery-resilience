import sys,subprocess
for task in 'simulate sweep checks validation_extra tables access frontier switch adaptive holdout crowding pairs extra_tables atlas redraw'.split():
    print(task,flush=True)
    subprocess.run([sys.executable, task+'.py'],check=True)
