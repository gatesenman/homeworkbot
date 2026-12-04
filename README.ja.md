# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

クラスグループの QQ メッセージを背景で取り込み、宿題を見つけ、設定されていれば AI で整え、日付ごとに保管し、企業微信のグループへ送ります。

HomeworkBot（作业小助手）は次の経路に従います：授業の QQ グループ → NapCat（OneBot v11）→ HomeworkBot → WeCom グループ webhook。v3.0 以降、QQ や WeChat のウィンドウを開いたままにする必要はありません。既存の README では版 **3.3.0** と述べられています。本リポジトリにインストーラーは含まれません。

## スクリーンショット

![宿題アシスタントのダッシュボード（v3.3.0）](docs/screenshots/01-main.png)

*宿題アシスタントのダッシュボード（v3.3.0）*

![企業微信プッシュ設定：Webhook、メッセージ形式、テンプレート](docs/screenshots/02-wecom-push.png)

*企業微信プッシュ設定：Webhook、メッセージ形式、テンプレート*

![AI 設定：DeepSeek 互換エンドポイント、プロンプト、テスト](docs/screenshots/03-ai-settings.png)

*AI 設定：DeepSeek 互換エンドポイント、プロンプト、テスト*

## 機能

- 流れ：クラス QQ グループ → NapCat（OneBot v11）→ HomeworkBot → 企業微信グループの Webhook。
- 任意の LLM（例：DeepSeek や Qwen）で課題を正規化します。キー未設定のときは組み込み規則を使います。
- 完全ヘッドレス：NapCat は副 QQ アカウントでログインし、配信は WeCom webhook を使います。
- 逆方向または順方向の WebSocket、あるいは HTTP コールバックで NapCat に接続し、アプリ内でリンクを試験できます。

## 動作環境

Python 3.9+、NapCat（OneBot v11）付きの副 QQ アカウント、WeCom グループロボットの webhook。

## インストール

ソースはリポジトリのルートにあります。本リポジトリにインストーラーは含まれません。

```bash
# Windows では run.bat をダブルクリックできます（初回実行で依存関係を入れます）
# または：
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

NapCat と WeCom の webhook も必要です。リポジトリ文書の手順に従い、このリポジトリにないインストーラー名は無視してください。

## 技術スタック

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。
