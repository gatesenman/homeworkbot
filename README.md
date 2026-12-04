# HomeworkBot

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Ingests class-group QQ messages in the background, finds homework, normalizes it with AI when configured, archives it by date, and pushes it to a WeCom group.

HomeworkBot (作业小助手) follows the path: class QQ group → NapCat (OneBot v11) → HomeworkBot → WeCom group webhook. Since v3.0 it does not need the QQ or WeChat windows to stay open. Version **3.3.0** is stated in the existing README. This repository does not include installers.

## Screenshots

![Homework assistant dashboard (v3.3.0)](docs/screenshots/01-main.png)

*Homework assistant dashboard (v3.3.0)*

![Enterprise WeChat push settings: webhook, message format, and template](docs/screenshots/02-wecom-push.png)

*Enterprise WeChat push settings: webhook, message format, and template*

![AI settings: DeepSeek-compatible endpoint, prompt, and test](docs/screenshots/03-ai-settings.png)

*AI settings: DeepSeek-compatible endpoint, prompt, and test*

## Features

- Flow: class QQ group → NapCat (OneBot v11) → HomeworkBot → WeCom group webhook.
- Optional LLM (for example DeepSeek or Qwen) to normalize assignments; built-in rules are used when no key is configured.
- Fully headless: NapCat logs in with a secondary QQ account; delivery uses a WeCom webhook.
- Connect to NapCat over reverse or forward WebSocket or HTTP postback, and test the link in the app.

## Requirements

Python 3.9+, a secondary QQ account with NapCat (OneBot v11), and a WeCom group robot webhook.

## Installation

Source is at the repository root. This repository does not include installers.

```bash
# On Windows you can double-click run.bat (it installs dependencies on first run)
# Or:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

You also need NapCat and a WeCom webhook. Follow the setup steps in the repository documentation, and ignore installer filenames that are not present in this repository.

## Tech stack

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/homeworkbot/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.
