#!/usr/bin/env python3
"""Q1 Hello World Touch: 触摸头部后通过官方 PlayTts 服务播报问候。"""

import time

import rclpy
from rclpy.node import Node

from aimdk_msgs.msg import TouchState
from aimdk_msgs.srv import PlayTts

TOUCH_TOPIC = "/aima/hal/touch/state"
TTS_SERVICE = "/aimdk_5Fmsgs/srv/PlayTts"
HEAD_SENSOR_ID = 1
SINGLE_CLICK = 1
THROTTLE_SEC = 2.0
GREETING = "你好，世界！"


class HelloWorldTouch(Node):
    def __init__(self):
        super().__init__("hello_world_touch")
        self.last_react = 0.0
        self.tts_client = self.create_client(PlayTts, TTS_SERVICE)
        self.touch_sub = self.create_subscription(
            TouchState,
            TOUCH_TOPIC,
            self.on_touch,
            1,
        )
        self.get_logger().info("Hello World Touch 已启动：摸摸 Q1 的头试试！")

    def on_touch(self, msg: TouchState):
        if msg.sensor_id != HEAD_SENSOR_ID or msg.event_type != SINGLE_CLICK:
            return

        now = time.monotonic()
        if now - self.last_react < THROTTLE_SEC:
            return
        self.last_react = now

        self.get_logger().info("检测到头部单击，准备播报问候。")
        self.speak(GREETING)

    def speak(self, text: str):
        if not self.tts_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warning(f"TTS 服务暂不可用：{TTS_SERVICE}")
            return

        req = PlayTts.Request()
        req.tts_req.text = text
        req.tts_req.domain = "hello_world_touch"
        req.tts_req.trace_id = f"hwt_{int(time.time())}"
        req.tts_req.is_interrupted = True
        req.tts_req.priority_level.value = 6

        future = self.tts_client.call_async(req)
        future.add_done_callback(self.on_tts_done)

    def on_tts_done(self, future):
        if future.exception() is not None:
            self.get_logger().error(f"TTS 请求异常：{future.exception()}")
            return
        self.get_logger().info("Hello World 播报请求已发送。")


def main(args=None):
    rclpy.init(args=args)
    node = HelloWorldTouch()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
