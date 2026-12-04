# 作业小助手 HomeworkBot

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

在后台读取班级 QQ 群消息，找出作业，可用 AI 规范化，按日期归档，并推送到企业微信群。

作业小助手的流程是：班级 QQ 群 → NapCat（OneBot v11）→ HomeworkBot → 企业微信群机器人 Webhook。自 v3.0 起不再需要 QQ 或微信窗口保持打开。现有说明中的版本为 **3.3.0**。本仓库不包含安装包。

## 界面截图

![作业小助手仪表盘（v3.3.0）](docs/screenshots/01-main.png)

*作业小助手仪表盘（v3.3.0）*

![企业微信推送设置：Webhook、消息格式与消息模板](docs/screenshots/02-wecom-push.png)

*企业微信推送设置：Webhook、消息格式与消息模板*

![AI 设置：兼容 DeepSeek 的接口、提示词与测试](docs/screenshots/03-ai-settings.png)

*AI 设置：兼容 DeepSeek 的接口、提示词与测试*

## 功能特性

- 流程：班级 QQ 群 → NapCat（OneBot v11）→ HomeworkBot → 企业微信群 Webhook。
- 可选大模型（例如 DeepSeek 或通义）规范化作业；未配置密钥时使用内置规则。
- 可完全无窗口运行：NapCat 用小号登录 QQ，推送走企业微信 Webhook。
- 可通过反向或正向 WebSocket 或 HTTP 回传连接 NapCat，并在应用内测试连通。

## 运行环境

Python 3.9+、配有 NapCat（OneBot v11）的 QQ 小号，以及企业微信群机器人 Webhook。

## 安装

源码在仓库根目录。本仓库不包含安装包。

```bash
# Windows 可双击 run.bat（首次会安装依赖）
# 或：
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

另外需要 NapCat 和企业微信 Webhook。请按仓库文档中的步骤配置，并忽略本仓库中并不存在的安装包文件名。

## 技术栈

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/homeworkbot/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。
