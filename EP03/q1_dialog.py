"""据实测整理，未上机复测。只在取得同意后使用。此程序只显示文本，不发起对话。"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.qos import qos_profile_sensor_data
from aimdk_msgs.msg import AgentShowText, AsrResult


def user_callback(msg):
    if msg.is_final and msg.text.strip():
        print("[开发者]", msg.text, flush=True)


def robot_callback(msg):
    if msg.text.strip():
        print("[启仔]", msg.text, flush=True)


rclpy.init()
node = rclpy.create_node("q1_dialog_demo")
try:
    node.create_subscription(AsrResult, "/aima/agent/asr_result",
                             user_callback, qos_profile_sensor_data)
    node.create_subscription(AgentShowText, "/aima/agent_show_text",
                             robot_callback, qos_profile_sensor_data)
    print("正在监听，请唤醒启仔并提问。按 Ctrl+C 停止。", flush=True)
    rclpy.spin(node)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
finally:
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()