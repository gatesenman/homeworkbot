# 作業小助手 HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

在後臺讀取班級 QQ 羣消息，找出作業，可用 AI 規範化，按日期歸檔，並推送到企業微信羣。

作業小助手的流程是：班級 QQ 羣 → NapCat（OneBot v11）→ HomeworkBot → 企業微信羣機器人 Webhook。自 v3.0 起不再需要 QQ 或微信窗口保持打開。現有說明中的版本爲 **3.3.0**。本倉庫不包含安裝包。

## 介面截圖

![作業小助手儀錶盤（v3.3.0）](docs/screenshots/01-main.png)

*作業小助手儀錶盤（v3.3.0）*

![企業微信推送設定：Webhook、訊息格式與訊息模板](docs/screenshots/02-wecom-push.png)

*企業微信推送設定：Webhook、訊息格式與訊息模板*

![AI 設定：相容 DeepSeek 的接口、提示詞與測試](docs/screenshots/03-ai-settings.png)

*AI 設定：相容 DeepSeek 的接口、提示詞與測試*

## 功能特色

- 流程：班級 QQ 羣 → NapCat（OneBot v11）→ HomeworkBot → 企業微信羣 Webhook。
- 可選大模型（例如 DeepSeek 或通義）規範化作業；未配置密鑰時使用內建規則。
- 可完全無窗口運行：NapCat 用小號登入 QQ，推送走企業微信 Webhook。
- 可通過反向或正向 WebSocket 或 HTTP 回傳連接 NapCat，並在應用內測試連通。

## 執行環境

Python 3.9+、配有 NapCat（OneBot v11）的 QQ 小號，以及企業微信羣機器人 Webhook。

## 安裝

源碼在倉庫根目錄。本倉庫不包含安裝包。

```bash
# Windows 可雙擊 run.bat（首次會安裝依賴）
# 或：
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

另外需要 NapCat 和企業微信 Webhook。請按倉庫文檔中的步驟配置，並忽略本倉庫中並不存在的安裝包文件名。

## 技術棧

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/homeworkbot/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。
