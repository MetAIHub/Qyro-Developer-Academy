"""按原始时间顺序读取历史回执。只使用标准库，无需连接机器人。"""

import argparse
import csv
import math
from pathlib import Path


def replay(path, only_changes=True, seconds=None):
    previous = None
    queries = shown = 0
    last_time = -1
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            t = float(row["elapsed"])
            if not math.isfinite(t) or t < 0 or t < last_time:
                raise ValueError("请核对记录的时间顺序")
            if seconds is not None and t >= seconds:
                break
            last_time = t
            code = int(row["code"])
            if code != 0:
                raise ValueError(f"查询失败 code={code}")

            action = int(row["action"])
            status = int(row["status"])
            desc = row["action_desc"]
            current = (action, status, desc)
            queries += 1
            if not only_changes or current != previous:
                print(f"{t:6.3f}s  动作={action}  阶段={status}  {desc}")
                shown += 1
            previous = current

    print(f"历史记录中成功查询 {queries} 次，显示 {shown} 行")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="显示每条记录，默认仅显示首条和变化")
    parser.add_argument("--seconds", type=float, help="只看开头指定秒数的记录，不含右端点")
    args = parser.parse_args()
    if args.seconds is not None and (not math.isfinite(args.seconds) or args.seconds <= 0):
        parser.error("秒数必须是有限的正数")
    print("历史真机数据离线回放，按记录时间展示，不实时等待。")
    try:
        replay(Path(__file__).with_name("history.csv"), not args.all, args.seconds)
    except (OSError, KeyError, ValueError, TypeError, csv.Error) as exc:
        parser.exit(1, f"读取 history.csv 失败，{exc}\n")


if __name__ == "__main__":
    main()
