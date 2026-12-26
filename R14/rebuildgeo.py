from pathlib import Path
for year in [2022,2023]:
 exec(Path('geo.py').read_text().replace('for i,u,v', '''for col in ['lat','lon','y','x']:d[col]=pd.to_numeric(d[col],errors='coerce')
for i,u,v''').replace('2024',str(year)).replace("i+'geo.csv'","i+'geo'+str(year)+'.csv'"))
