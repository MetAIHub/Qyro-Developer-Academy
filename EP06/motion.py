import time
import rclpy
from rclpy.executors import ExternalShutdownException
from aimdk_msgs.srv import GetMcAction

ONLY_CHANGES = False
SERVICE = "/aimdk_5Fmsgs/srv/GetMcAction"

rclpy.init()
node = rclpy.create_node("t1_motion_reader")
client = node.create_client(GetMcAction, SERVICE)
previous = None
queries = shown = 0

try:
    if not client.wait_for_service(timeout_sec=5):
        raise SystemExit("找不到服务，请核对环境和服务名")
    time.sleep(0.2)
    start = time.monotonic()
    while rclpy.ok():
        req = GetMcAction.Request()
        req.request.header.stamp = node.get_clock().now().to_msg()
        future = client.call_async(req)
        rclpy.spin_until_future_complete(node, future, timeout_sec=2)
        if not rclpy.ok():
            break
        if not future.done():
            client.remove_pending_request(future)
            raise SystemExit("查询超时，停止读取")
        res = future.result()
        if res.header.code != 0:
            raise SystemExit(f"查询失败 code={res.header.code}")

        info = res.info
        action = info.current_action.value
        status = info.status.value
        current = (action, status, info.action_desc)
        queries += 1
        if not ONLY_CHANGES or current != previous:
            t = time.monotonic() - start
            print(f"{t:6.2f}s  动作={action}  阶段={status}  {info.action_desc}")
            shown += 1
        previous = current
        time.sleep(0.2)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    print(f"成功查询 {queries} 次，显示 {shown} 行")
    node.destroy_node()
    rclpy.try_shutdown()
