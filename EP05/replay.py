"""离线读课堂记录。只需 Python 3.8+，不连接机器人，不拍照。"""

import json
from pathlib import Path


def show_touch(events):
    gestures = {1: "单击", 8: "左滑", 9: "右滑"}
    print("触摸记录｜位置由操作者标注，手势按设备返回值解读。")
    for event in events:
        position = event["observed_position"]
        sensor = event["sensor_id"]
        kind = event["event_type"]
        gesture = gestures.get(kind, "请查 TouchState 定义")
        print(f"{position}  sensor_id={sensor}  event_type={kind}（{gesture}）")
    print("对比两次单击和两次横滑，分别是哪一列发生了变化？")
    print("换设备后，先交替轻点背部和胸前，核对各自的编号。")


def show_capture(record):
    print("\n左眼单次试拍｜这是一次独立请求，触摸不会触发拍照。")
    print(f"code={record['code']}  status={record['status']}")
    print(f"{record['camera_id']}  {record['width']} × {record['height']}  "
          f"{record['bytes']} 字节")
    if record["code"] != 0 or record["status"] != 1:
        raise SystemExit("请检查服务返回码和拍摄状态。")
    if record["requested_camera"] != record["camera_id"] or record["camera_id"] != "head_stereo_left":
        raise SystemExit("请核对请求和返回的相机编号。")
    if min(record["width"], record["height"], record["bytes"]) <= 0:
        raise SystemExit("请核对图像宽高和字节数。")
    print("回执字段检查通过。离线记录不含照片，无法验证图像内容。")
    print("真机示例 capture.py 会额外初查 JPEG 结构。取回照片后还要打开查看。")


if __name__ == "__main__":
    path = Path(__file__).with_name("observations.json")
    records = json.loads(path.read_text(encoding="utf-8"))
    show_touch(records["touch"])
    show_capture(records["capture"])
