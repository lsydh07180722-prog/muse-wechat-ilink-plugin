# Muse WeChat iLink Plugin

把 Muse 本人接进微信的社区开源插件包：通过腾讯官方 iLink 接口扫码登录，
在微信里和你的 Muse 对话，保留它的长期记忆、目标与提醒，并支持主动推送。

> 说明：微信 iLink 是腾讯提供的官方接口；本插件是社区项目，不是 Meta / Muse 官方通道，
> 桥接代码也不是腾讯的代码。登录在腾讯服务器上扫码授权，不需要输入微信密码，
> 登录凭证只保存在你自己的机器上。

## 特性

- 扫码登录 + 10 分钟主人绑定窗口，首个发信账号成为 Owner
- 主人白名单：名单外消息不唤醒 Muse，只进待批名单
- 长轮询收消息，连发消息合并成一轮回复
- 主动推送提醒（日程、快递、告警等）
- 图片 / 文件 / 视频收发，引用消息还原
- 看门狗与健康自检，登录过期只提醒一次
- 写操作（发消息、推送）支持幂等键，防重复发送

## 快速开始

1. 把本插件的 Skill 安装到 Muse 自定义技能目录：

   ```sh
   cp -r muse-wechat-ilink-plugin ~/workspace/custom-skills/muse-wechat-ilink
   ```

2. 对你的 Muse 说：

   ```text
   按 muse-wechat-ilink skill 把微信接入你
   ```

3. Muse 会克隆上游桥、安装依赖并做预检；到扫码一步时，用微信扫它发给你的二维码。
4. 登录后 10 分钟内给机器人发任意一条消息，完成主人绑定。
5. 再发一条正常消息测试收发与主动推送。

## 配置

复制 `examples/config.example.json` 为你的本地配置并按需修改。
配置里不要写任何密钥或登录凭证；`session.json` 等凭证文件只放本地数据目录，
绝不提交到仓库、绝不发给任何人。

可用 `scripts/check_config.py` 检查配置是否合法（不联网、不打印凭证）：

```sh
python3 scripts/check_config.py examples/config.example.json
```

## 安全

- 只批准你认识的发信人进白名单，批准只能从 Muse 主聊天发起。
- 登录会话会过期，过期需要重新扫码，这是正常现象。
- 机器人只能收到发给机器人的消息，读不到你的主账号聊天、联系人或朋友圈。
- 详见 `docs/security.md`。

## 架构

见 `docs/architecture.md`。

## 参与贡献

见 `CONTRIBUTING.md`。欢迎提交 issue 和 PR。

## License

MIT，见 `LICENSE`。
