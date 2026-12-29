import json
from pathlib import Path
import rclpy
from aimdk_msgs.srv import CaptureJpegImage

CAMERA = "head_stereo_left"
SERVICE = "/aima/hal/camera/CaptureJpegImage"

def take(node):
    client = node.create_client(
        CaptureJpegImage, SERVICE
    )
    if not client.wait_for_service(timeout_sec=8):
        raise RuntimeError("找不到拍照服务")

    req = CaptureJpegImage.Request()
    req.camera_id = CAMERA
    req.timeout_ms = 5000
    future = client.call_async(req)

    rclpy.spin_until_future_complete(
        node, future, timeout_sec=10
    )
    if not future.done():
        client.remove_pending_request(future)
        raise TimeoutError("请求超时，先检查设备")

    res = future.result()
    if res is None:
        raise RuntimeError("没有拍照结果")
    code = res.response.header.code
    status = res.response.status.value
    if code != 0 or status != 1:
        raise RuntimeError(f"拍照失败 {code} / {status}")

    jpg = res.jpeg
    if jpg.camera_id != CAMERA:
        raise ValueError("返回的相机不匹配")
    data = bytes(jpg.image.data)
    if min(jpg.width, jpg.height, len(data)) <= 0:
        raise ValueError("图像为空或尺寸无效")

    edges = data[:2] + data[-2:]
    if edges != b"\xff\xd8\xff\xd9":
        raise ValueError("JPEG 文件不完整")
    scan = data.find(b"\xff\xda", 2)
    size = int.from_bytes(data[scan+2:scan+4], "big")
    end = scan + 2 + size
    if scan < 0 or size < 8 or end >= len(data) - 2:
        raise ValueError("缺少扫描数据")

    info = dict(requested_camera=CAMERA,
                camera_id=jpg.camera_id, code=code,
                width=jpg.width, height=jpg.height,
                status=status, bytes=len(data))
    with open("left.jpg", "xb") as f:
        if f.write(data) != len(data):
            raise OSError("照片没有写完整")

    with open("left.json", "x", encoding="utf-8") as f:
        json.dump(info, f, indent=2)
    print("已保存 left.jpg 和 left.json", info)

if __name__ == "__main__":
    files = ["left.jpg", "left.json"]
    if any(Path(f).exists() for f in files):
        raise FileExistsError("请换用新的空目录")
    rclpy.init()
    try:
        node = rclpy.create_node("t1_photo")
        try:
            take(node)
        finally:
            node.destroy_node()
    finally:
        if rclpy.ok():
            rclpy.shutdown()
