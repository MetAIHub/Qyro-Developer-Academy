# EP05 · T1 Pro 开发入门与核心能力解析

[B 站视频](https://www.bilibili.com/video/BV1EZ2KzDEjJ/) · [在线跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep05) · [触摸实验](https://metaihub.github.io/Qyro-Developer-Academy/#touch) · [下载本期 ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP05.zip) · [T1 官方 SDK](https://github.com/QyroTech/qyro-t1-sdk)

想知道手指碰了哪里，就**订阅话题**，等触摸消息到来。想看机器人眼前的画面，就**调用服务**，主动请求一张照片。两项实验独立进行，触摸不会触发拍照。

| 视频位置 | 跟着做什么 | 怎样判断成功 |
| --- | --- | --- |
| 00:08 · 认识 T1 Pro | 分辨胸前、背部触点和双目相机 | 知道本期只连运控板 soc0 |
| 00:48 · T1 SDK | 按本机固件选择开发包，登录并加载环境 | 看到 develop、humble 和 SDK OK |
| 02:54 · 触摸感知 | 交替轻点，再向相反方向横滑 | 能区分位置编号和手势类型 |
| 04:02 · 视觉拍照 | 让左眼拍一张照片，取回照片和记录 | 相机、状态和字节数核对通过，照片能打开 |

## 没有真机，先读一遍记录

在解压后的 EP05 目录里用 Python 3.8 或更高版本运行以下命令。只用标准库，无需 ROS 2。

```sh
python replay.py
```

[replay.py](replay.py) 会读取 [observations.json](observations.json) 里的四条触摸记录和一次独立的左眼试拍回执。把前两行放在一起看，再比较后两行。每一组里，哪一列变了？离线包只含字段摘录，不含照片。

## 真机跟练前

先由设备负责人确认开发者模式已生效。首次启用请阅读设备提示，保存后按提示重新上电。电脑和机器人应位于同一受控子网。全程用一个 PowerShell 窗口，登录后在运控板执行命令，退出 SSH 后再回到电脑。

[commands.json](commands.json) 按执行顺序收录 46 条命令。拍照时用本期的 [capture.py](capture.py)。只有第 31 步会发起拍照请求，请先获得授权，让镜头避开人脸、屏幕及私人信息。不要把私钥、设备地址、照片或原始日志上传到公开仓库。

**请逐条执行，先看当前终端。** 每条命令独立成块。遇到报错先停下，尤其不要一次粘贴整组步骤。

## 01　连接运控板

**电脑 · Windows PowerShell　·　命令 01–09**

用同一个 Windows PowerShell 窗口完成全程。电脑需要安装 OpenSSH 客户端。确认设备已授权、开发者功能已开启，电脑与目标机器人在可控的开发网络内。先向设备管理者核实运控板 `soc0` 的 IPv4 地址、`run` 账号、配套私钥和可信的 SSH 主机指纹。

触摸话题和获取原图的相机服务在本课的运控板上就能访问。以后若要分析照片，再考虑使用大脑板 `soc1` 的算力。

**01**

```powershell
Get-Command ssh.exe, scp.exe
```

**02**

```powershell
Get-Location
```

**03**

```powershell
Test-Path -LiteralPath '.\T1_Lesson'
```

确认能找到两个工具，当前目录可写，且第 03 步显示 `False`。若已有同名目录，先换一个空的工作位置，再从第 02 步核对。不要覆盖旧照片。

**04**

```powershell
$board = (Read-Host '运控板 IPv4 地址').Trim()
```

**05**

```powershell
$robot = "run@$board"
```

**06**

```powershell
$key = (Read-Host '运控板私钥完整路径').Trim().Trim('"')
```

在提示后分别输入已核实的 IPv4 地址和电脑上私钥文件的完整路径。私钥留在电脑上。不要输入公钥文件名、密钥内容或把密钥放入课程目录。

**07**

```powershell
if (-not $key -or $key -match '\.pub$' -or
    -not (Test-Path -LiteralPath $key -PathType Leaf)) {
    throw '核对私钥路径'
}
```

**08**

```powershell
$opt = @('-i',$key,'-o','IdentitiesOnly=yes','-o','PreferredAuthentications=publickey','-o','StrictHostKeyChecking=ask')
```

**09**

```powershell
ssh.exe @opt $robot
```

第 07 步有多行，整段是一个命令。第 08 步把连接选项存到变量里，第 09 步才连接。首次连接逐项比对主机指纹，只有一致才确认。遇到指纹变化、身份不明或权限错误就停下核实。

登录后同一窗口已切到运控板。画面中的 `run@soc0:~$` 只示意当前端，实际提示符可能不同。不要把提示符当命令输入。

## 02　加载开发环境

**运控板 soc0 · SSH / Bash　·　命令 10–17**

先核对固件，再查匹配的 SDK。录制设备的固件为 `T1_v1.1.10.0`，对应 [v1.1.10.0](https://github.com/QyroTech/qyro-t1-sdk/tree/v1.1.10.0)，仅供参考。请按本机固件选 T1 SDK 标签，再到 `docs` 查接口、`examples` 找示例。若路径或类型不同，先核对对应版本的说明。

**10**

```bash
env | grep RUNNING_MODE
```

应看到 `RUNNING_MODE=develop`。缺少这个值，先核实设备模式。

**11**

```bash
source /opt/ros/humble/setup.bash
```

**12**

```bash
source /robot/software/lumina/setup.bash
```

**13**

```bash
source /robot/software/interface/setup.bash
```

在同一次 SSH 会话的 Bash 里依次加载 ROS、机器人软件和接口环境。任一步报错就停下核对安装路径。重新登录后需要重新加载。

**14**

```bash
echo "$ROS_DISTRO"
```

**15**

```bash
ros2 pkg prefix aimdk_msgs
```

**16**

```bash
python3 -c "import rclpy; from aimdk_msgs.msg import TouchState; from aimdk_msgs.srv import CaptureJpegImage; print('SDK OK')"
```

**17**

```bash
command -v nano
```

依次确认 `humble`、接口包路径、`SDK OK` 和 `nano` 的路径。`SDK OK` 只说明 Python 能导入所需模块，还要继续检查话题和服务。

## 03　观察一次触摸

**运控板 soc0 · SSH / Bash　·　命令 18–21**

**18**

```bash
ros2 topic list -t | grep -i touch
```

**19**

```bash
ros2 topic info /aima/hal/touch/state -v
```

**20**

```bash
ros2 interface show aimdk_msgs/msg/TouchState
```

找到 `/aima/hal/touch/state`，确认类型为 `aimdk_msgs/msg/TouchState`。看第 19 步发布端 `PUBLISHER` 的 QoS 配置。本例使用 `RELIABLE` 和 `VOLATILE`。若来源不明、配置不符或没有发布端，先核实设备与网络。

**21**

```bash
ros2 topic echo /aima/hal/touch/state --qos-reliability reliable --qos-durability volatile
```

消息会持续输出。依次轻点背部和胸前，再在背部朝两个相反方向横滑。每次抬手，等消息刷新，先看 `sensor_id` 判断位置，再看 `event_type` 判断动作。

| 录制设备的实测记录 | sensor_id | event_type |
| --- | --- | --- |
| 背部轻点 | 2 | 1 |
| 胸前轻点 | 1 | 1 |
| 背部滑动，设备判为右滑 | 2 | 9 |
| 背部滑动，设备判为左滑 | 2 | 8 |

两次单击的手势相同，位置编号从 2 变为 1。两次横滑都在背部，位置编号保持 2，手势从 9 变为 8。请在自己的设备上交替轻点几次，确认哪个编号对应胸前、哪个对应背部，再写进程序。

按 `Ctrl+C` 停止监听。等提示符回来，留在运控板上。

## 04　查服务，创建程序

**运控板 soc0 · SSH / Bash　·　命令 22–27**

**22**

```bash
ros2 service list -t | grep CaptureJpegImage
```

**23**

```bash
ros2 node info /hal_camera
```

**24**

```bash
ros2 interface show aimdk_msgs/srv/CaptureJpegImage
```

对照服务名 `/aima/hal/camera/CaptureJpegImage` 和类型 `aimdk_msgs/srv/CaptureJpegImage`。在 `/hal_camera` 的服务列表确认目标，核对接口定义中 `---` 上面的请求和下面的响应。只看一个节点不能证明网络里只有一个服务端。目标有歧义就先停下。

**25**

```bash
mkdir -m 700 ~/T1_Lesson && cd ~/T1_Lesson
```

**26**

```bash
pwd
```

第 25 步创建运控板目录 `~/T1_Lesson`，成功后才进入。若目录已存在，停下确认并另行保管旧文件。第 26 步确认当前位置是登录用户主目录下的 `T1_Lesson`，再打开编辑器。

**27**

```bash
nano capture.py
```

现在在 nano 编辑器里。将下面 `capture.py` 的完整 Python 源码粘贴一次，保留空行和缩进。不要粘贴行号、反引号或命令行提示符。

打开 [capture.py](capture.py)，复制文件内全部 77 行，包括空行。

按 `Ctrl+O` 写入，确认文件名是 `capture.py`，按 `Enter` 保存，再按 `Ctrl+X` 回到运控板终端。

## 05　读懂程序，执行一次

**运控板 soc0 · SSH / Bash　·　命令 28–33**

写下第 9 行的 `def take(node)` 只是定义函数。运行脚本后，主程序先检查旧文件并创建节点，第 72 行才调用这个函数。

| 程序阶段 | 源码行 | 要解决的问题 |
| --- | --- | --- |
| 01　找到相机与服务 | 1–14 | 选左眼 head_stereo_left，等拍照服务就绪。 |
| 02　请求一张照片 | 16–26 | 填入相机编号和取帧时限，第 19 行发出请求，再等响应。 |
| 03　检查拍摄结果 | 28–50 | 核对返回码、业务状态、相机、尺寸、数据及 JPEG 基本结构。 |
| 04　保存照片和记录 | 52–62 | 写出 left.jpg，再写 left.json。第 64–77 行负责启动与清理。 |

三种等待各管一件事。先用最多 8 秒等服务可用。请求中的 `5000 ms` 是给相机的取帧时限。请求发出后，客户端最多等 10 秒收响应，取帧通常就发生在这段等待中。三个数字不能直接相加来预测总耗时。客户端超时退出也不能证明设备端已经取消请求。

**28**

```bash
pwd
```

**29**

```bash
ls capture.py
```

**30**

```bash
python3 -m py_compile capture.py
```

确认仍在同一目录、文件存在、语法检查无报错。语法检查不会启动拍照。若有错误，回第 27 步按提示行号修正，再重新检查。

确认镜头前的场景适合拍摄，避免拍到人脸、屏幕隐私或密钥。第 31 步只执行一次。等程序结束，紧接着执行第 32 步，中间不要敲其他命令。

**31**

```bash
python3 capture.py
```

**32**

```bash
echo $?
```

成功时应看到 `已保存 left.jpg 和 left.json` 和拍摄记录，紧随其后的退出码为 `0`。`echo $?` 检查的是刚结束的程序。服务的 `code` 和拍照业务的 `status` 要看返回记录。

| 历史试拍 | code | status | 宽 × 高 | 图像字节数 |
| --- | --- | --- | --- | --- |
| head_stereo_left | 0 | 1 | 2592 × 1944 | 477688 |

这是一次单独的左眼试拍。图像大小会随画面变化，477688 只代表这张照片。程序先确认 `code = 0` 和 `status = 1`，再取图片数据，检查返回相机、宽高和数据长度。示例脚本还会额外检查 JPEG 首尾标记和扫描段。通过这些初检后，仍需在电脑上打开照片查看。

若提示同名文件、等待超时、状态异常或写入失败，请先停下检查。两次文件写入独立进行，中途报错可能只留下照片或不完整文件。保留现场，排查清楚再用空目录开始，不要反复执行。

**33**

```bash
exit
```

确认两个文件都已保存，再退出 SSH。原来的 PowerShell 窗口仍保留第 04–08 步的变量。

## 06　把照片取回电脑

**电脑 · Windows PowerShell　·　命令 34–46**

确认回到原来的 Windows PowerShell，当前路径和第 02 步一致。运控板的 `~/T1_Lesson` 和电脑的 `.\T1_Lesson` 是两个独立目录。

**34**

```powershell
$base = 'left'
```

**35**

```powershell
$dest = New-Item -ItemType Directory -Path '.\T1_Lesson' -ErrorAction Stop
```

新建电脑端接收目录。若提示已存在，停下核对目录和旧文件，避免沿用上一次的目标变量。

**36**

```powershell
scp.exe @opt "${robot}:T1_Lesson/$base.jpg" $dest.FullName
```

**37**

```powershell
if ($LASTEXITCODE -ne 0) { throw '照片取回失败' }
```

先取照片，立即检查上一步的退出码。若提示失败就停止。命令里的远端路径从登录用户主目录算起。

**38**

```powershell
scp.exe @opt "${robot}:T1_Lesson/$base.json" $dest.FullName
```

**39**

```powershell
if ($LASTEXITCODE -ne 0) { throw '拍摄记录取回失败' }
```

再取记录，同样立即检查退出码。手动逐条执行时，一条命令报错并不会阻止你再输入下一条。

**40**

```powershell
$jpg = Join-Path $dest.FullName 'left.jpg'
```

**41**

```powershell
$meta = Join-Path $dest.FullName 'left.json'
```

**42**

```powershell
$info = Get-Content -LiteralPath $meta -Raw -Encoding UTF8 -ErrorAction Stop |
ConvertFrom-Json -ErrorAction Stop
```

**43**

```powershell
$info
```

第 42 步连同第二行一起复制。第 43 步查看记录，`requested_camera` 和 `camera_id` 都应为 `head_stereo_left`，`code` 为 0，`status` 为 1，`width`、`height` 和 `bytes` 均大于 0。

**44**

```powershell
$size = (Get-Item -LiteralPath $jpg -ErrorAction Stop).Length
```

**45**

```powershell
$size -eq $info.bytes
```

看到 `True` 说明电脑上照片的长度与这份记录一致。若显示 `False`，先核对文件配对和传输。相同长度仍可能有内容错误。

**46**

```powershell
Invoke-Item -LiteralPath $jpg
```

用系统默认图片查看器打开 `left.jpg`，确认可以正常显示，画面符合预期。`left.json` 是程序生成的拍摄记录，和照片放在一起，便于回查。

## 官方资料

- [SDK 版本标签](https://github.com/QyroTech/qyro-t1-sdk/tags)
- [固件与版本说明](https://github.com/QyroTech/qyro-t1-sdk/blob/v1.1.10.0/docs/zh/CHANGELOG.md#L12-L14)
- [SDK 快速入门与集成指南](https://github.com/QyroTech/qyro-t1-sdk/blob/v1.1.10.0/docs/zh/SDK快速入门与集成指南.md)
- [触摸消息定义](https://github.com/QyroTech/qyro-t1-sdk/blob/v1.1.10.0/aimdk_msgs/hal/msg/TouchState.msg#L8-L26)
- [拍照服务定义](https://github.com/QyroTech/qyro-t1-sdk/blob/v1.1.10.0/aimdk_msgs/hal/camera/srv/CaptureJpegImage.srv)
- [官方 Python 示例](https://github.com/QyroTech/qyro-t1-sdk/tree/v1.1.10.0/examples/python)

这里的接口链接对应录制版本。真机跟练请使用本期的 [capture.py](capture.py)，官方示例仅供对照接口。离线记录只用于理解字段，实际结果以本机为准。
