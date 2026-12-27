# 参与贡献

欢迎 issue 和 PR。

- 改部署流程前，先在真实环境验证一遍扫码、绑定、收发与推送。
- 不要提交任何凭证、登录态、真实微信 ID 或聊天记录。
- 文档与代码注释请说明「为什么」，尤其是防重复发送、白名单与
  会话过期这类踩过坑的地方。
- 提交前运行测试：`python3 -m pytest tests/`（或直接运行
  `python3 scripts/check_config.py examples/config.example.json`）。
