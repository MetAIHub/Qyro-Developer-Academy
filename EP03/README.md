# 怎么查看 Q1 的可用接口？
查找话题与服务，分别验证语音对话、触摸联动、单帧拍照和视频流。


## 每个 SSH 窗口先加载环境
使用本课 Q1 的 ROS 2 Humble 工作区。每新开一个机器人终端都重做这三步。任何一行报错先核对固件与路径。
~~~
source /opt/ros/humble/setup.bash
source /robot/software/lumina/setup.bash
source /robot/software/interface/setup.bash
~~~

## 列出清单，按关键词筛选
本次记录包含 95 个话题和 276 个服务，数量随环境变化。左边是名字，右边是类型。只读消息找 Topic，主动请求找 Service。
~~~
ros2 topic list -t
ros2 service list -t
ros2 topic list -t | grep -i asr
ros2 service list -t | grep -i camera
~~~

## 语音 · 两个窗口分别听谁在说话
征得同意后，A 看识别结果，重点看 text 和 is_final。第二条在另一个已加载环境的 B 窗口执行，读机器人显示文字。唤醒后提问，Ctrl+C 结束。也可选用下载包里的 q1_dialog.py 同时监听。
~~~
ros2 topic echo /aima/agent/asr_result --qos-reliability best_effort --qos-durability volatile
# B 窗口
timeout 30s ros2 topic echo /aima/agent_show_text --field text --qos-reliability best_effort --qos-durability volatile
~~~

## 触摸 · 先读事件再联动
监听后轻点 Q1 头部。课堂实测 sensor_id 为 1、event_type 为 1。Ctrl+C 后再查服务。q1_touch.py 会请求表情和播报，留出 3 秒并限制 15 秒内重复触发。
~~~
ros2 topic echo /aima/hal/touch/state
# Ctrl+C 停止后执行
ros2 service list -t | grep -Ew 'PlayEmotion|PlayTts'
ros2 interface show aimdk_msgs/srv/PlayTts
~~~

## 拍照 · 查类型，验原图
以下三段 Python 来自课堂教学重建，尚未在本机复测。照第 01 期方法逐个上传到家目录。确认授权和取景，避免拍到他人。相机服务就绪后等待 8 秒拍摄，已有同名文件会退出。
~~~
ros2 service type /aima/hal/camera/CaptureJpegImage
ros2 interface show aimdk_msgs/srv/CaptureJpegImage
python3 ~/q1_photo.py
ls -lh /tmp/q1_view.jpg
~~~

## 电脑端 · 取回照片，打开视频流
在第 02 期设置过 $key 与 $ip 的本机 PowerShell 中执行。先确认照片为本轮新文件。视频预览需要 ffplay，端口和路径以当前 SDK 为准。移动一件物体确认实时变化，按 Q 退出。
~~~
$out = "Q1_$(Get-Date -Format yyyyMMdd_HHmmss).jpg"
scp -i "$key" "run@${ip}:/tmp/q1_view.jpg" $out
if ($LASTEXITCODE -eq 0) { Invoke-Item $out }
ffplay "rtsp://${ip}:2554/live_head_monocular_centra"
~~~