# 第一次连接启元机器人
从电脑登录机器人，区分本机与远端终端，确认本次连接走的是哪张网卡。
https://www.bilibili.com/video/BV1sTUazBEW2/

## 准备网络与凭证
向设备管理员取得本机对应的 SSH 私钥和登录地址，确认开发权限。无线连接同一局域网。有线课堂示例使用电脑 10.1.1.99/24、机器人 10.1.1.100，直连网卡网关留空。实际地址以现场为准。私钥只留在电脑。


## 电脑端 · 检查是否可达
打开 Windows PowerShell，逐行执行。输入文件路径，不要输入私钥内容。收到回复仅说明网络可达。超时先核对地址、网卡和局域网隔离。
~~~
$ip = Read-Host '输入已确认的机器人 IPv4'
$key = Read-Host '输入私钥完整路径，不带引号'
if (-not (Test-Path -LiteralPath $key -PathType Leaf)) { throw '私钥文件不存在' }
ping -n 4 $ip
~~~

## 电脑端 · 登录 Q1
在同一个窗口执行。首次连接向管理员核对主机指纹，匹配后再确认。遇到指纹变化先停下核查。若拒绝登录，核对用户名、设备和配套密钥。
~~~
ssh -i "$key" "run@$ip"
~~~

## 机器人端 · 验证连接
出现 run@localhost 提示符后执行。SSH_CONNECTION 第三项是本次连接的服务端地址，对照 eth0 或 wlan0。登录横幅里的 Last login 记录上一次登录。
~~~
ip -br -4 addr
printenv SSH_CONNECTION
~~~

## 回到电脑
看到原先的 PS 提示符才回到本机。要接着练第 03 期，可以保持连接。
~~~
exit
~~~