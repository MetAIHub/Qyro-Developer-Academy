# 机器人如何感知和控制自己的身体？
读懂关节消息，用真实的九秒记录判断 Q1 挥手时，肩和肘是否同时停下。


## 读一帧上半身状态
先在机器人终端加载环境。按 name 找 right_elbow_joint，再用同一项读取 position。课堂这一帧排第八，约 1.049 rad。顺序可能变，空数组不等于数值零。
~~~
source /opt/ros/humble/setup.bash
source /robot/software/lumina/setup.bash
source /robot/software/interface/setup.bash
ros2 topic info -v /upper_body_joint_states
ros2 topic echo /upper_body_joint_states --once --qos-reliability best_effort
~~~

## 关节位置与身体朝向
腰部关节和躯干朝向是两种数据。查看 pose.pose.orientation 的四个分量。没有参考坐标系就不要把单个分量当成角度。
~~~
ros2 topic echo /torso_imu_orientation --once --qos-reliability best_effort
~~~

## 资源、运控与触发来源
本次 44 项动作资源与 26 项运控条目分属不同清单。下载包包含两份真实查询返回。现场由设备原生语音触发挥手，程序只读。资源编号不能证明执行了哪个动作。
~~~
ros2 service list -t | grep -E "GetMotionList|GetMcAvailableActions"
~~~

## 电脑端 · 用 Python 复算
解压后进入第 04 期目录，使用 Python 3，无需安装第三方库。每轮 450 帧，统计区间含起点、不含终点。第一组九秒，第二组高位 1.5 秒。
~~~
python read_q1.py right_shoulder_pitch_joint
python read_q1.py right_elbow_joint
python read_q1.py right_shoulder_yaw_joint
~~~

## 检查你的结论
挥手高位 75 帧里，右肩俯仰极差约 0.0003 rad，右肘约 0.1752 rad。完整九秒内右肩偏航极差约 1.08 rad。只比较动作前后，会漏掉中间的变化。
