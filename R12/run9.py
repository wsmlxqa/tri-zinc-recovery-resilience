from pathlib import Path
import subprocess,sys
for command in [['verify.py'],['tests.py'],['tests.py','--expanded'],['report9.py']]:
 subprocess.run([sys.executable]+command,check=True,cwd=Path(__file__).resolve().parent)
