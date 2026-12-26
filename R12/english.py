from pathlib import Path
import matplotlib.pyplot as plt
import shutil
for name in ['exposure','stress','allocation','sensitivity']:
 for ext in ['pdf','svg','png']:shutil.copyfile(name+'.'+ext,name+'_en.'+ext)
pairs="""Microsoft YaHei|Arial
累计承接率（%）|Cumulative service (%)
已用尽备用量的接收点数|Receivers at capacity
完全共享的分类损失（千磅）|Pooled loss (1,000 lb)
预留比例与分配结果|Protected share
联系轮次|Contact round
铜与锌|Cu + Zn
转移负担（千磅）|Displacement (1,000 lb)
承接率（%）|Service (%)
分类专用|Dedicated
完全共享|Pooled
半数预留|50% protected
总承接率增益（百分点）|Service gain (pp)
平均分类损失（千磅）|Mean loss (1,000 lb)
联系次数|Contact rounds
备用比例|Standby share
铜化合物|Copper compounds
铅化合物|Lead compounds
锌化合物|Zinc compounds
三层合并|All layers
个转出点|senders
个接收点|receivers
条边|links
灰点  转出设施      彩点  接收设施      连线  厂外回收关系      黑圈  合并质量前三位|Grey: senders     Colour: receivers     Lines: recovery links     Rings: top three by mass
家转出设施|senders
条分类关系|layer links
合计  |Total  
转出设施及其申报类别|Senders by compound group
来源数      质量（百万磅）     接收点|Senders     Mass (million lb)     Receiver
每列代表一家转出设施，彩点表示该设施报告的类别。曲线宽度随汇总质量增加。|Each column represents a sender. Dots identify compound groups. Band width increases with mass.
百万磅|million lb
接收点|Receiver
 家|
铅|Pb"""
for n in ['network_draw','report9','surface']:
 s=Path(n+'.py').read_text(encoding='utf8')
 for row in sorted(pairs.splitlines(),key=lambda r: -len(r.split("|")[0])):s=s.replace(*row.split('|'))
 for name in ['layers','ego','dynamics','surface']:s=s.replace("'"+name+".","'"+name+"_en.").replace("save('"+name+"')","save('"+name+"_en')")
 s=s.replace('surface_en.csv','surface.csv')
 exec(compile(s,n,'exec'),{'__name__':'__main__'})
 plt.close('all')
