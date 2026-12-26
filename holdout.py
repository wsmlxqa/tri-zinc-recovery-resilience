from pathlib import Path
if not Path('data/2025.csv').exists() or '--extract' in __import__('sys').argv:exec(Path("extract.py").read_text().replace('range(2022,2025)','[2025]').replace('2026-12/us_{y}_1','2026-11/us_{y}').replace('sources.csv','source25.csv'))
exec(Path("simulate.py").read_text().split("tests=[]")[0])
tests=[];validate(2024,(.75,.25));print(tests)
pd.DataFrame(tests,columns='year method eligible senders all_edges hit1 hit5 hit15 logloss'.split()).to_csv(P/'test25.csv',index=False)
exec(Path("switch.py").read_text().replace('[2022,2023]','[2024]').replace('switches.csv','switch25.csv'))
exec(Path('adaptive.py').read_text().replace('[2023,2024]','[2025]').replace('adaptive.csv.gz','adapt25.csv.gz').replace('adaptive_summary.csv','adapt25.csv'))
