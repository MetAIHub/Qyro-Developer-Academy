# 启元机器人开发者实战课堂

维护人 **小北** · 第 01–04 期配套资源

![启元 Q1 与 T1](docs/cover.webp)

从自定义问候开始，学习如何连接 Q1、查看 ROS 2 接口，再用两段真实采集数据分析一次挥手。本仓库提供教学示例，设备能力以对应固件和官方 SDK 为准。

[下载 EP01–04 跟练包](EP01-04.zip) · [含离线互动页的完整仓库](https://github.com/MetAIHub/Qyro-Developer-Academy/archive/refs/heads/main.zip)

## 选择一节课

| 课程 | 实操内容 | 视频 |
| --- | --- | --- |
| [01 · Hello World](EP01/) | 修改欢迎语，监听头部单击并请求播报 | [B 站](https://www.bilibili.com/video/BV126mdzuE57/) |
| [02 · 第一次连接](EP02/) | Windows PowerShell、SSH 和网卡验证 | [B 站](https://www.bilibili.com/video/BV1sTUazBEW2/) |
| [03 · 探索接口](EP03/) | 对话监听、触摸联动、相机与实时视频流 | 见目录指南 |
| [04 · 身体感知](EP04/) | 对比十个关节的真实位置变化 | 可离线跟练 |

## 没有机器人也能开始

点击仓库的 Code → Download ZIP，解压后用浏览器打开 [docs/index.html](docs/index.html)。页面内可切换关节、复制命令和单独下载每期代码。也可以在解压目录运行 Python 3。

```sh
cd EP04
python read_q1.py right_elbow_joint
```

找到 Q1_03 中 15.5 到 17 秒的 75 帧，右肘极差约 0.1752 rad。换成 right_shoulder_pitch_joint 再试，右肩俯仰极差约 0.0003 rad。两次记录分别采集，脚本不连接机器人。

## 使用真机前

- 首次连接先读第 02 期。仅使用本人获准的设备。不要上传密钥、登录记录、设备地址或私人影像。
- 第 01 期采用配套版脚本。第 03 期三个程序来自教学重建，尚未完成整套上机复测。先核对接口和授权，再按需运行。拍照程序会自动取图。
- 第 04 期动作由设备原生语音触发，课程程序只读取数据。

[Q1 SDK](https://github.com/QyroTech/qyro-q1-sdk) · [T1 SDK](https://github.com/QyroTech/qyro-t1-sdk) · [开发者资料包](https://my.feishu.cn/docx/Xm1Id4x5Yo5bpExcBB8cqnL0nGg)

反馈问题时请注明期号、机型、固件版本和脱敏后的报错。仓库未授予额外的开源许可。
