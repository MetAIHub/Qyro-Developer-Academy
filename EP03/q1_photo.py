"""据实测整理，未上机复测。运行前确保取景范围内允许拍摄。"""
import os
import time
from pathlib import Path
import rclpy
from rclpy.executors import ExternalShutdownException
from aimdk_msgs.srv import CaptureJpegImage

output = Path("/tmp/q1_view.jpg")
if output.exists() or output.is_symlink():
    raise SystemExit(f"{output} 已存在。请先备份并移走，或更改脚本中的输出路径。")

rclpy.init()
node = rclpy.create_node("q1_camera_demo")
try:
    client = node.create_client(CaptureJpegImage, "/aima/hal/camera/CaptureJpegImage")
    if not client.wait_for_service(timeout_sec=5):
        raise SystemExit("相机服务不可用，未拍摄。")
    print("8秒后自动拍照", flush=True)
    time.sleep(8)
    if not rclpy.ok():
        raise SystemExit("会话已关闭，未拍摄。")

    req = CaptureJpegImage.Request()
    req.request.header.stamp = node.get_clock().now().to_msg()
    req.camera_id = "head_monocular_centra"
    req.timeout_ms = 5000
    future = client.call_async(req)
    rclpy.spin_until_future_complete(node, future, timeout_sec=10)
    if not future.done() or future.result() is None:
        raise SystemExit("未收到拍照结果，未保存。")
    res = future.result()
    if res.response.header.code != 0:
        raise SystemExit(f"拍照返回码 {res.response.header.code}，{res.response.message}")
    data = bytes(res.jpeg.image.data)
    if not data.startswith(b"\xff\xd8"):
        raise SystemExit("未收到 JPEG 数据，未保存。")

    os.umask(0o077)
    with output.open("xb") as file:
        file.write(data)
    print("拍照成功！")
    print("分辨率:", res.jpeg.width, res.jpeg.height)
    print("图片大小:", len(data), "bytes")
    print("保存路径:", output)
except FileExistsError:
    raise SystemExit("拍摄期间目标文件已出现，未覆盖。")
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()