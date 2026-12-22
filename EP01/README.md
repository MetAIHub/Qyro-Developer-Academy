# 从真机连接到 Hello World
认识 Q1 和 T1 的开发方向，在 Q1 上把一次头部单击变成一句自定义问候。
https://www.bilibili.com/video/BV126mdzuE57/

## 先选机型，再选入口
近距离语音、表情和人形动作可从 Q1 探索版入手。轮足移动、多形态和双目感知可关注 T1 Pro。先核对完整版本、固件和开发权限。本例仅适用 Q1。还没登录？先看第 02 期。


## 改一句欢迎语
解压后在 touch_hello_world.py 中找到 GREETING，修改引号内文字并保存。程序只处理头部单击，两秒内不会重复请求。下面是源码节选。
~~~
HEAD_SENSOR_ID = 1
SINGLE_CLICK = 1
THROTTLE_SEC = 2.0
GREETING = "你好，世界！"
~~~

## 电脑端 · 上传源码
在解压目录打开 PowerShell。用第 02 期已核实的地址和密钥，确认远端家目录无同名文件后再上传。此处用独立脚本复现课堂逻辑，不需要安装 RPK。
~~~
$ip = Read-Host '输入已确认的机器人 IPv4'
$key = Read-Host '输入私钥完整路径，不带引号'
if (-not (Test-Path -LiteralPath $key -PathType Leaf)) { throw '私钥文件不存在' }
ping -n 4 $ip
scp -i "$key" ./touch_hello_world.py "run@${ip}:~/touch_hello_world.py" 
ssh -i "$key" "run@$ip"
~~~

## 机器人端 · 在 SSH 里运行
已获设备授权后，逐行加载环境，确认触摸话题与语音服务存在。看到等待提示再轻点一次，按 Ctrl+C 结束。
~~~
source /opt/ros/humble/setup.bash
source /robot/software/lumina/setup.bash
source /robot/software/interface/setup.bash
ros2 topic list -t | grep -i touch
ros2 service list -t | grep -w PlayTts
python3 ~/touch_hello_world.py
~~~

## 怎样算成功？
听到自己改过的句子，同时终端记录了触摸和播报请求。原生回应可能先响。只有请求日志不能证明实际出声。若只有原生语音，去第 03 期检查事件和服务。
