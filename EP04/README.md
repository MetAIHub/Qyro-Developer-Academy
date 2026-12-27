# 第 04 期｜机器人如何感知和控制自己的身体？

用官方 SDK 让 Q1 挥手、双手比心，再用右肘读数验证动作。没有真机也能对照两轮记录。

[官方下载中心](https://dev.primebot.com/download) · [B 站视频](https://www.bilibili.com/video/BV1xZUSzxEGa/) · [在线跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep04) · [Q1 SDK](https://github.com/QyroTech/qyro-q1-sdk)

**先选路线**　没有设备请直接到第 13 步。真机跟练先读安全条件，A 发动作，B 看反馈。包内不含官方 SDK。

## 01　先确认设备与现场条件

仅适用于获准使用的 Q1 探索版。先按第 02 期完成同网、开发者模式和 SSH 登录，保留原生运控，关闭低层运动控制。示例可能自动切换全身控制模式。按厂商要求准备防跌落、净空与急停，现场条件不足请直接做离线练习。

## 02　下载匹配的 SDK

SDK 是工具包，含文档和可运行的示例。在 App「关于设备 → 机器人升级」查看固件，按版本从官方下载中心的「其他资料包」选择 Q1 机器人 SDK。现场固件 v1.1.10.5，参考包 v1.2.2.7，现场示例来自未锁定提交的 main。仅验证了两项动作和上半身关节读取。版本不匹配先向厂商确认。

## 03　查编号，不用改源码

解压后把直接含 examples、docs、aimdk_msgs 和 README.md 的目录放到桌面，命名为 Q1_SDK。在 docs/zh/接口说明.md 查 Q_WAVE_HAND（3004 挥手）和 Q_MAKE_HEART（3007 双手比心）。3001 是招手。examples/python/set_preset_motion.py 把编号写入 request.motion.value，调用 SetMcPresetMotion 服务。菜单只显示部分推荐动作。

## 04　窗口 A · 电脑 PowerShell 检查目录

替换私钥路径和 IP。两个 True 只说明电脑上文件齐全。若返回 False，请修正 $src，确保它指向整个 examples\python 目录。

~~~powershell
$key = '替换为自己的私钥完整路径'
$ip = '替换为机器人当前IP'
$src = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Q1_SDK\examples\python'
Test-Path "$src\set_preset_motion.py"
Test-Path "$src\common\mc_action_switcher.py"
~~~

## 05　窗口 A · 首次复制并登录

仅当远端目标目录不存在时执行第一行。若已经上传，跳过第一行。等复制成功才执行第二行。请逐行操作，不要单独复制一个脚本。

~~~powershell
scp -i "$key" -r "$src" "run@${ip}:~/Q1_SDK_EP04"
ssh -i "$key" "run@$ip"
~~~

## 06　窗口 A · 在机器人上加载环境

逐行执行，任何加载错误都先停下。应看到两个文件。若缺失，先用 pwd 和 ls 检查。只有确认两份文件位于当前目录的 python 子目录时，才进入该子目录重新检查。

~~~bash
source /opt/ros/humble/setup.bash
source /robot/software/lumina/setup.bash
source /robot/software/interface/setup.bash
cd ~/Q1_SDK_EP04
ls set_preset_motion.py common/mc_action_switcher.py
~~~

## 07　窗口 B · 电脑另开 PowerShell

窗口 A 保持登录。新窗口需重新填写私钥路径和 IP，连接同一台 Q1。

~~~powershell
$key = '替换为自己的私钥完整路径'
$ip = '替换为机器人当前IP'
ssh -i "$key" "run@$ip"
~~~

## 08　窗口 B · 在机器人上认识单帧

逐行加载环境。最后一行只读当前一帧，不能回放动作。在同一条消息的 name 找 right_elbow_joint，再读 position 相同序号的数值。弧度乘 57.2958 约等于角度。

~~~bash
source /opt/ros/humble/setup.bash
source /robot/software/lumina/setup.bash
source /robot/software/interface/setup.bash
ros2 topic echo /upper_body_joint_states --once --qos-reliability best_effort
~~~

## 09　窗口 B · 先连续监听

去掉整个 --once，保留 QoS。等 name 和 position 持续刷新，再切回窗口 A。监听无输出时先检查话题，不要反复触发机器人。

~~~bash
ros2 topic echo /upper_body_joint_states --qos-reliability best_effort
~~~

## 10　窗口 A · 挥手

确认现场安全后启动示例。按提示逐项输入 1、Q、3004，每项单独回车。最后一次回车可能触发运动。若已输入 1 和 Q，继续当前程序即可。出现任务号只表示请求已受理。若有 GetMcAction 超时警告，先观察现场、核对日志，切勿连发。

~~~bash
python3 set_preset_motion.py
~~~

## 11　对照反馈 · 先看过程

动作收稳后在 B 按 Ctrl+C，只停止监听，不能代替急停。挥手这一轮选取三个时刻，右肘为 49.20° → −18.27° → 49.18°。中间的负值表示到了参考零点另一侧。这三个点无法描述完整手掌轨迹。

## 12　窗口 B → A · 双手比心

等上次动作结束，A 返回提示符。在 B 重启第 09 步连续监听，看到刷新后回 A。再次确认净空与急停条件，运行同一程序，依次输入 1、Q、3007。收稳后在 B 按 Ctrl+C。比心这一轮右肘为 49.18° → −2.96° → 49.20°。

~~~bash
python3 set_preset_motion.py
~~~

## 13　电脑离线练习 · 两轮对照

解压下载包，在包含 compare_elbow.py 的目录使用 Python 3。wave.csv 为挥手 996 帧，heart.csv 为比心 999 帧。time_s 是每轮接收相对秒数，与视频没有共同时间码。分别比较动作前、中、后三个时刻。

~~~bash
python compare_elbow.py
~~~

## 14　独立验收

合上指南，从文档找到比心编号，说明第二次只换了哪一项。任务号说明请求已受理，右肘变化说明关节位置改变，具体动作还要和现场或实拍对照。想一想，为什么只看起点和终点会漏掉动作？

## 反馈排查与保存

监听没有数据时，在窗口 B 停止监听后检查发布方和 QoS。先处理环境或话题问题。

~~~bash
ros2 topic info /upper_body_joint_states -v
~~~

消息滚动过快时，可用下面的命令替代第 09 步，在机器人家目录保存记录。此写法未经真机复跑。动作收稳后停止监听，再用 less 阅读文件。

~~~bash
ros2 topic echo /upper_body_joint_states --qos-reliability best_effort | tee "$HOME/ep04_feedback_$(date +%Y%m%d_%H%M%S).txt"
~~~

## 拓展练习 · 另一组十关节数据

在线实验室里的 Q1_01.csv 和 Q1_03.csv 是早期独立的静止与语音触发挥手记录，每轮 450 帧。用 read_q1.py 分析，不与本期 SDK 两轮数据拼接。单帧原文和两份 JSON 用于了解字段与资源，不能替代 SDK 的预设动作编号表。

~~~bash
python read_q1.py right_elbow_joint
~~~
