"""V10 联动版，据实测整理，未上机复测。单击头部会请求表情和播报。"""
import time
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.qos import qos_profile_sensor_data
from aimdk_msgs.msg import TouchState
from aimdk_msgs.srv import PlayEmotion, PlayTts

WELCOME = "嗨，各位开发者！我是启仔。今天我和小北一起，带大家解锁机器人开发的更多玩法。"
last_touch = float("-inf")
pending = {}


def touch(msg):
    global last_touch
    if msg.sensor_id != 1 or msg.event_type != 1:
        return
    now = time.monotonic()
    if now - last_touch < 15 or pending:
        return
    last_touch = now
    print("检测到头部单击！给原生反馈留出 3 秒。", flush=True)
    time.sleep(3)
    if not rclpy.ok():
        return

    e = PlayEmotion.Request()
    e.header.header.stamp = node.get_clock().now().to_msg()
    e.type = "emotion"
    e.emotion_ids = [3003]
    e.priority = 0
    e.loop_count = 1

    t = PlayTts.Request()
    t.header.header.stamp = node.get_clock().now().to_msg()
    t.tts_req.text = WELCOME
    t.tts_req.priority_level.value = 6
    t.tts_req.priority_weight = 0
    t.tts_req.domain = "metaihub_touch_demo"
    t.tts_req.is_interrupted = False

    for label, client, request in [("表情", emotion, e), ("播报", tts, t)]:
        try:
            pending[label] = (client.call_async(request), time.monotonic() + 10)
        except Exception as error:
            print(label, "请求异常", error, flush=True)


def check_replies():
    for label, (future, deadline) in list(pending.items()):
        if future.done():
            try:
                reply = future.result()
                print(label, "code", reply.header.header.code,
                      "status", reply.header.status.value, flush=True)
                if label == "播报":
                    print("播报受理", reply.tts_resp.is_success,
                          reply.tts_resp.error_message, flush=True)
            except Exception as error:
                print(label, "回执异常", error, flush=True)
        elif time.monotonic() >= deadline:
            future.cancel()
            print(label, "等待超时，设备执行结果未知。", flush=True)
        else:
            continue
        del pending[label]


rclpy.init()
node = rclpy.create_node("q1_touch_demo")
try:
    emotion = node.create_client(PlayEmotion, "/aimdk_5Fmsgs/srv/PlayEmotion")
    tts = node.create_client(PlayTts, "/aimdk_5Fmsgs/srv/PlayTts")
    for client, name in [(emotion, "表情"), (tts, "语音")]:
        if not client.wait_for_service(timeout_sec=5):
            raise SystemExit(name + "服务不可用，未启动监听。")
    node.create_subscription(TouchState, "/aima/hal/touch/state",
                             touch, qos_profile_sensor_data)
    print("等待 Q1 头部单击。按 Ctrl+C 停止。", flush=True)
    while rclpy.ok():
        rclpy.spin_once(node, timeout_sec=0.1)
        check_replies()
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()