"""离线读取右肘记录。只用 Python 标准库，不连接机器人。"""
import csv
from pathlib import Path

for name, moments in [('wave', [0.013, 12.606, 13.306, 13.707, 14.006, 15.425, 16.425]),
                      ('heart', [0.005, 14.382, 17.322])]:
    with Path(__file__).with_name(name + '.csv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    print(name, len(rows), 'samples')
    for t in moments:
        row = min(rows, key=lambda r: abs(float(r['time_s']) - t))
        print(f"{float(row['time_s']):7.3f} s   {float(row['right_elbow_rad']):8.5f} rad   {float(row['right_elbow_deg']):7.2f} deg")
