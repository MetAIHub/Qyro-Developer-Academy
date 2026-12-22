"""Python 3，离线读取同轮数据，按名称查找。时间为接收相对秒。"""
import csv,sys
from pathlib import Path
joint=sys.argv[1] if len(sys.argv)>1 else 'right_elbow_joint'
for run in ('Q1_01','Q1_03'):
    with (Path(__file__).parent/(run+'.csv')).open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    if joint not in rows[0] or joint=='receive_s':sys.exit('请复制 CSV 中的完整关节名')
    print(run,joint)
    for a,b in [(12,21),(15.5,17)]:
        v=[float(r[joint]) for r in rows if a<=float(r['receive_s'])<b]
        print(a,b,len(v),'max-min',round(max(v)-min(v),4),'rad')
    for t in [13,14,15,15.5,16,16.5,17.5,18,19]:
        row=min(rows,key=lambda r:abs(float(r['receive_s'])-t))
        print(row['receive_s'],round(float(row[joint]),4))
