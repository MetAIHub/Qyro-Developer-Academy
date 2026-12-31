# EP06 · T1 Pro 运动控制接口与多形态开发

[B 站视频](https://www.bilibili.com/video/BV12Y2szSEkJ/) · [在线跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep06) · [互动回放](https://metaihub.github.io/Qyro-Developer-Academy/#motion) · [本期 ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP06.zip) · [T1 SDK](https://github.com/QyroTech/qyro-t1-sdk)

**为什么查了 194 次，终端只显示 3 行？** 本期从空文件写一个 Python 程序，先读 T1 Pro 的每条运动状态，再改一行代码，只在状态变化时打印。静态查询就可以完成编程练习。

[运动状态查询程序](motion.py) 只调用 GetMcAction。变形由设备负责人通过官方 App 操作。按 Ctrl+C 只会停止查询，不能代替急停。

## 先用历史记录做个对照

打开[运动状态回放](https://metaihub.github.io/Qyro-Developer-Academy/#motion)，选择「前 5 秒」，先看全部回复，再切到「只看变化」。切换到「全程」后，点选三种姿态，看看变的是动作编号还是运行阶段。

也可以解压 ZIP，在 EP06 目录运行下面三条命令。只需 Python 3.8 或更高版本，无需 ROS 2 或机器人。[replay.py](replay.py) 会按顺序读取同目录里的 [history.csv](history.csv)。

```sh
python replay.py --all --seconds 5
python replay.py --seconds 5
python replay.py
```

| 回放范围 | 显示方式 | 成功查询 | 显示行数 |
| --- | --- | ---: | ---: |
| 前 5 秒 | 全部显示 | 44 | 44 |
| 前 5 秒 | 只看变化 | 44 | 1 |
| 全程 | 只看变化 | 194 | 3 |

第一条总会打印。连续两条回复的动作、阶段、描述完全相同时，程序只增加查询次数。单独改变时间不会多打印一行。想查全程的每一条回复，可以运行 `python replay.py --all`。

数据来自 2026 年 12 月 24 日的一次历史真机采集，保留相对时间和状态字段。表中数字用于对照同一批记录的筛选结果。新版脚本的现场查询次数会受设备和网络影响。

## 在机器人上跟练

按顺序完成下面 7 节。共 [25 条终端命令](commands.json)，每条均标注执行位置。真机练习只需在运控板创建一个 `motion.py`，无需上传 CSV 或安装离线包。第一次连接可参考[第五期](https://metaihub.github.io/Qyro-Developer-Academy/#ep05)。

## 01　连到 T1 Pro 运控板

先选定获准使用的 T1 Pro，确认电脑、手机和机器人在同一个受控局域网中。打开官方 App，选中这台设备，进入「设置 → 开发者功能」。确认开发者模式已启用，层级为「基础开发（Basic）」，保留原厂运控。若需变更，先阅读须知，按官方提示保存并重新上电。核对本机固件和对应的 [T1 SDK 版本](https://github.com/QyroTech/qyro-t1-sdk/tags)。

**先做静态查询。** 开发者模式下自动避障关闭。请在受控场地按设备要求做好防护。人员与机器人保持至少 2 米距离，确保急停可用。条件不足就用离线实验。不要在机器人运动时靠近或操作键盘。

在电脑打开 Windows PowerShell。若已确认登录到这台机器的运控板 soc0，可直接到第 02 节。下面的命令按块执行，每次只复制一块。任何一步报错，先停下排查。

**01　电脑 · PowerShell**

```powershell
Get-Command ssh.exe
```

看到 ssh.exe 后，依次输入设备方确认的 soc0 地址和对应私钥的完整文件路径。私钥只保存在电脑上。公钥文件以 .pub 结尾，不能用来登录。

**02　电脑 · PowerShell**

```powershell
$board = (Read-Host '输入本机 soc0 的 IPv4 地址').Trim()
```

**03　电脑 · PowerShell**

```powershell
$key = (Read-Host '输入这台设备 soc0 私钥的完整路径').Trim().Trim('"')
```

**04　电脑 · PowerShell**

```powershell
if (-not (Test-Path -LiteralPath $key -PathType Leaf) -or $key -like '*.pub') {
    Write-Host '请检查私钥路径'
} else {
    ssh.exe -o IdentitiesOnly=yes -i "$key" "run@$board"
}
```

第 04 条是一个完整的条件判断，请整块复制。首次登录先向设备负责人核实主机指纹，一致再接受。登录成功后，确认板卡和机载版本。后续命令都在这个 SSH 窗口的机器人端执行。

## 02　检查模式，加载 ROS 2

**05　运控板 · Bash**

```bash
env | grep '^RUNNING_MODE='
```

看到 `RUNNING_MODE=develop` 再继续。若为空或显示其他值，回 App 检查。这个值只表明运行模式，还要在 App 中单独核对 Basic 层级。

**06　运控板 · Bash**

```bash
source /opt/ros/humble/setup.bash
```

**07　运控板 · Bash**

```bash
source /robot/software/lumina/setup.bash
```

**08　运控板 · Bash**

```bash
source /robot/software/interface/setup.bash
```

依次加载 ROS 2、机器人软件和接口定义。路径来自课堂设备，任一行失败时先核对安装路径。每次重新登录都需要重新加载。

**09　运控板 · Bash**

```bash
echo "$ROS_DISTRO"
```

**10　运控板 · Bash**

```bash
ros2 pkg prefix aimdk_msgs
```

**11　运控板 · Bash**

```bash
python3 -c "import rclpy; from aimdk_msgs.srv import GetMcAction; print('SDK OK')"
```

依次核对 `humble`、`aimdk_msgs` 的安装路径和 `SDK OK`。模块能导入之后，还要查服务是否在线。

## 03　先查一次 GetMcAction

**12　运控板 · Bash**

```bash
ros2 service list -t | grep -F GetMcAction
```

**13　运控板 · Bash**

```bash
ros2 service type /aimdk_5Fmsgs/srv/GetMcAction
```

**14　运控板 · Bash**

```bash
ros2 node info /mc_ros2_node
```

在服务列表和节点的 Service Servers 中找同一个目标。课堂设备使用 `/mc_ros2_node`。若节点名不同、发现多台设备或无法确认服务来源，先查清本机提供者再继续。

**注意这两个名字的区别。** 服务名是 `/aimdk_5Fmsgs/srv/GetMcAction`，保留 `_5F`。服务类型是 `aimdk_msgs/srv/GetMcAction`，没有 `_5F`。确认一致后发出一次空请求。第 15 条执行结束，紧接着执行第 16 条，中间不要插入其他命令。

**15　运控板 · Bash**

```bash
timeout 15s ros2 service call /aimdk_5Fmsgs/srv/GetMcAction aimdk_msgs/srv/GetMcAction '{}'
```

**16　运控板 · Bash**

```bash
echo "CLI exit=$?"
```

先看终端是否正常结束，`CLI exit=0` 表示命令正常退出。再看这次响应里的 `header.code` 是否为 0。发生超时、没有响应或任意一项非零时，保留脱敏报错，先检查环境与服务。

| 返回字段 | 读什么 | 一次独立查询的例子 |
| --- | --- | --- |
| `info.current_action.value` | 当前动作编号 | 300 |
| `info.status.value` | 所处运行阶段 | 100，运行中 |
| `info.action_desc` | 动作描述 | BIPED_LOCOMOTION_WBC，双足全身控制 |

这条示例来自 12 月 22 日的独立查询。你的机器人可能返回不同的值。动作编号和阶段都不能单独证明机身已经站稳。

## 04　从空文件写出 motion.py

在运控板上创建一个独立目录，记下输出路径。确认能找到 nano 后再打开编辑器。

**17　运控板 · Bash**

```bash
work=$(mktemp -d "$HOME/t1_motion.XXXXXX") && cd "$work" && pwd
```

**18　运控板 · Bash**

```bash
command -v nano
```

**19　运控板 · Bash**

```bash
nano motion.py
```

从第一行开始输入下面的程序，也可复制完整源码。保留空行和缩进，先让第 6 行保持 `ONLY_CHANGES = False`。在 nano 中按 Ctrl+O、回车保存，再按 Ctrl+X 回到命令行。

[查看完整源码](motion.py)

```python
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
```

读程序时，先找 `call_async`，它发出一次查询。再找 `current`，它把动作、阶段和描述放在一起。最后找 `previous`，它保存上一次成功读取的状态，供下一轮比较。

服务最多等待 5 秒，每次响应最多等待 2 秒。成功后额外等 0.2 秒才进入下一轮，实际查询间隔还包括响应和处理时间。不要用历史数据的条数推算这份脚本的固定频率。

## 05　第一遍，显示每条成功回复

**20　运控板 · Bash**

```bash
grep '^ONLY_CHANGES =' motion.py
```

确认开关显示 `False`。让机器人保持原状态，运行约 5 秒。

**21　运控板 · Bash**

```bash
python3 -u motion.py
```

按 Ctrl+C 停止查询，看末尾的汇总。成功次数应大于 1，显示行数应与成功次数相等。若找不到服务或查询超时，先回到第 03 节核对。**Ctrl+C 只停止查询脚本，不能用作急停。**

## 06　只改第 6 行，再看同一台机器

**22　运控板 · Bash**

```bash
nano +6 motion.py
```

把第 6 行改为 `ONLY_CHANGES = True`。保存、退出，先核对修改，确认输出为 `ONLY_CHANGES = True`，再运行同一条命令。

**23　运控板 · Bash**

```bash
grep '^ONLY_CHANGES =' motion.py
```

**24　运控板 · Bash**

```bash
python3 -u motion.py
```

第一条成功回复总会显示。之后只要动作、阶段、描述中的任意一项变化，就再打印一行。时间不参与比较。若状态相同，终端会暂时安静，查询仍在继续。

保持静止约 5 秒即可完成编程练习。若只做静态练习，按 Ctrl+C，看是否有重复状态被省略，再跳到第 07 节末尾退出。只有出现连续相同的回复，显示行数才会少于成功次数。

## 07　对照一次变形，读懂三行输出

**可选真机观察。** 先核对现场防护、急停、人员距离、设备起始状态与 App 允许的操作。保留原厂高层运控，由设备负责人通过官方 App 发起一次允许的变形。Python 全程只读。操作时专注现场，结束后再回看记录。遇到拒绝、异常或断连，停止实验并按设备安全流程处理。

下表是 12 月 24 日的一段历史真机记录。对 194 条成功回复按相邻状态去重后，首条和后面两次变化共显示 3 行。

| 首次读到的时间 | 动作编号 | 阶段 | 动作描述 |
| --- | --- | --- | --- |
| 0.01 秒 | 102 | 100 | 四足运动 · QUADRUPED_LOCOMOTION_DEFAULT |
| 11.76 秒 | 11 | 100 | 旋转变形 · QUADRUPED_TO_BIPED_ROTATE |
| 16.14 秒 | 300 | 100 | 双足全身控制 · BIPED_LOCOMOTION_WBC |

这段记录的动作编号改变了，读到的阶段一直是 100（运行中）。时间是相对采样时刻，不能据此算出机械变形的精确耗时。实际路径以本机为准，勿按编号判断站稳或触发下一动作。

现场操作结束后，若脚本仍在运行，按 Ctrl+C 停止查询并查看汇总。回到运控板提示符后再退出 SSH。

**25　运控板 · Bash**

```bash
exit
```

**试着合上教程回答两个问题。** 为什么同样是前 5 秒，第一次显示 44 行，第二次只显示 1 行？如果只有描述变了，程序会再打印吗？

## 官方资料与反馈

- [SDK 快速入门与集成指南](https://github.com/QyroTech/qyro-t1-sdk/blob/main/docs/zh/SDK快速入门与集成指南.md)
- [GetMcAction 接口说明](https://github.com/QyroTech/qyro-t1-sdk/blob/main/docs/zh/接口说明.md#service查询运动模式)
- [设备操作与防护要求](https://github.com/QyroTech/qyro-t1-sdk/blob/main/docs/zh/友好用户使用声明.md)
- [反馈跟练问题](https://github.com/MetAIHub/Qyro-Developer-Academy/issues/new/choose)时注明设备型号、固件、SDK 版本、执行到哪一步和脱敏后的报错。请勿上传私钥、设备地址、序列号或完整终端日志。
