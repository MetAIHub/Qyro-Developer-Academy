# 启元开发者实战课堂

[![启元 Q1 与 T1](docs/cover.webp)](https://metaihub.github.io/Qyro-Developer-Academy/)

![EP01–06](https://img.shields.io/badge/EP01–06-Q1%20%2B%20T1%20Pro-16755d?style=flat-square) ![Python 3](https://img.shields.io/badge/Python-3-35424a?style=flat-square) ![ROS 2](https://img.shields.io/badge/ROS_2-Humble-35424a?style=flat-square)　 MetAIHub · 小北维护

**[打开互动课堂](https://metaihub.github.io/Qyro-Developer-Academy/)**　·　[下载六期跟练包](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP01-06.zip)　·　[含离线互动页的完整仓库](https://github.com/MetAIHub/Qyro-Developer-Academy/archive/refs/heads/main.zip)

## 快速开始

- **手边有 Q1**　先按 [EP02](https://metaihub.github.io/Qyro-Developer-Academy/#ep02) 检查连接，再跟着 [EP01](https://metaihub.github.io/Qyro-Developer-Academy/#ep01) 修改问候语。轻点头部，听机器人读出你写的那句话。
- **手边有 T1 Pro**　打开 [EP05](https://metaihub.github.io/Qyro-Developer-Academy/#ep05)，交替轻点胸前和背部，核对位置编号，再独立请求一次左眼拍照。接着在 [EP06](https://metaihub.github.io/Qyro-Developer-Academy/#ep06) 用 Python 连续读取运动状态。
- **没有真机**　先在[触摸实验](https://metaihub.github.io/Qyro-Developer-Academy/#touch)里对比单击和横滑，或进入[右肘反馈实验](https://metaihub.github.io/Qyro-Developer-Academy/#elbow)，切换挥手和双手比心，比较动作前、中、后的读数。
- **已有开发环境**　在下表点击课程名称查看源码，或单独下载需要的章节。

## 课程导航

| 课程与源码 | 跟练目标 | 在线指南 | 视频 | 下载 |
| --- | --- | --- | --- | --- |
| [EP01 · Hello World](EP01/) | 单击头部触发自定义问候 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep01) | [B 站](https://www.bilibili.com/video/BV126mdzuE57/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP01.zip) |
| [EP02 · 第一次连接](EP02/) | 通过 SSH 登录并验证网卡 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep02) | [B 站](https://www.bilibili.com/video/BV1sTUazBEW2/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP02.zip) |
| [EP03 · 如何查看 Q1 的可用接口？](EP03/) | 查看话题与服务，监听触摸事件 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep03) | [B 站](https://www.bilibili.com/video/BV1fbUfzMEgH/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP03.zip) |
| [EP04 · 机器人如何感知和控制自己的身体？](EP04/) | 用 SDK 调用挥手和双手比心，读取右肘反馈 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep04) | [B 站](https://www.bilibili.com/video/BV1xZUSzxEGa/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP04.zip) |
| [EP05 · T1 Pro 开发入门与核心能力解析](EP05/) | 校准胸背触摸，取回左眼照片与回执 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep05) | [B 站](https://www.bilibili.com/video/BV1EZ2KzDEjJ/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP05.zip) |
| [EP06 · T1 Pro 运动控制接口与多形态开发](EP06/) | 读取运动状态，比较全部输出和只显示变化 | [跟练](https://metaihub.github.io/Qyro-Developer-Academy/#ep06) | [B 站](https://www.bilibili.com/video/BV12Y2szSEkJ/) | [ZIP](https://raw.githubusercontent.com/MetAIHub/Qyro-Developer-Academy/main/EP06.zip) |

## 离线跟练

点击仓库的 Code → Download ZIP，解压后用浏览器打开 [docs/index.html](docs/index.html)。页面内可对照触摸消息、切换关节、复制命令和单独下载每期代码。也可以在解压目录运行 Python 3。

```sh
cd EP04
python compare_elbow.py
```

先比较挥手与比心的右肘读数。拓展练习另用 `python read_q1.py right_elbow_joint`，找到 Q1_03 中 15.5 到 17 秒的 75 帧，右肘极差约 0.1752 rad。换成 right_shoulder_pitch_joint 再试，右肩俯仰极差约 0.0003 rad。两次记录分别采集，脚本不连接机器人。

第 05 期在仓库根目录运行 `python EP05/replay.py`（Python 3.8+），即可查看四条触摸记录和一次左眼试拍回执。无需 ROS 2，脚本不会拍照。

第 06 期打开[运动状态回放](https://metaihub.github.io/Qyro-Developer-Academy/#motion)，或在仓库根目录运行 `python EP06/replay.py`，看看同一段历史记录中，194 次成功查询为什么只显示 3 行。

## 使用真机前

- 首次连接先读第 02 期。仅使用本人获准的设备。不要上传密钥、登录记录、设备地址或私人影像。
- 第 01 期采用配套版脚本。第 03 期三个程序来自教学重建，尚未完成整套上机复测。先核对接口和授权，再按需运行。拍照程序会自动取图。
- 第 04 期官方 SDK 示例会触发真机动作。先读安全条件，窗口 B 先监听，窗口 A 再发请求。离线脚本不控制机器人。
- 第 05 期按本机固件选择 T1 SDK，确认运控板与触摸编号。获得拍摄授权并检查取景范围后，再在运控板执行 `capture.py`。
- 第 06 期 Python 只查询运动状态。用静态读数即可完成练习。变形演示由设备负责人在防护和急停就绪后通过官方 App 操作，Ctrl+C 只能停止查询。

[Q1 SDK](https://github.com/QyroTech/qyro-q1-sdk) · [T1 SDK](https://github.com/QyroTech/qyro-t1-sdk) · [开发者资料包](https://my.feishu.cn/docx/Xm1Id4x5Yo5bpExcBB8cqnL0nGg)

[提交跟练问题](https://github.com/MetAIHub/Qyro-Developer-Academy/issues/new/choose)时请注明期号、机型、固件版本和脱敏后的报错。仓库未授予额外的开源许可。
