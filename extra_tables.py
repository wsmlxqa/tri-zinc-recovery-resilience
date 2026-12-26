from pathlib import Path
import pandas as pd
P=Path('data')
a=pd.read_csv(P/'crowding.csv')
a.query('k==8 and (radius==6000 or (radius==2000 and kind=="static"))').to_csv(P/'table4.csv',index=False)
b=pd.concat([pd.read_csv(P/f) for f in ['adaptive_summary.csv','adapt25.csv']])
b.query('g==1 and gain==1').to_csv(P/'table5.csv',index=False)
