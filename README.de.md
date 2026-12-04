# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Nimmt im Hintergrund QQ-Nachrichten von Klassengruppen auf, findet Hausaufgaben, normalisiert sie mit KI, wenn das eingestellt ist, archiviert sie nach Datum und schickt sie an eine WeCom-Gruppe.

HomeworkBot (作业小助手) folgt dem Pfad: QQ-Gruppe der Klasse → NapCat (OneBot v11) → HomeworkBot → WeCom-Gruppen-Webhook. Seit v3.0 müssen die QQ- oder WeChat-Fenster nicht mehr geöffnet bleiben. Version **3.3.0** wird im vorhandenen README genannt. Dieses Repository enthält keine Installer.

## Screenshots

![Dashboard des Hausaufgaben-Assistenten (v3.3.0)](docs/screenshots/01-main.png)

*Dashboard des Hausaufgaben-Assistenten (v3.3.0)*

![Einstellungen für Enterprise-WeChat-Push: Webhook, Nachrichtenformat und Vorlage](docs/screenshots/02-wecom-push.png)

*Einstellungen für Enterprise-WeChat-Push: Webhook, Nachrichtenformat und Vorlage*

![KI-Einstellungen: DeepSeek-kompatibler Endpunkt, Prompt und Test](docs/screenshots/03-ai-settings.png)

*KI-Einstellungen: DeepSeek-kompatibler Endpunkt, Prompt und Test*

## Funktionen

- Ablauf: Klassen-QQ-Gruppe → NapCat (OneBot v11) → HomeworkBot → WeCom-Gruppen-Webhook.
- Optionales LLM (zum Beispiel DeepSeek oder Qwen) zur Normalisierung von Aufgaben; eingebaute Regeln gelten, wenn kein Schlüssel konfiguriert ist.
- Vollständig ohne Oberfläche: NapCat meldet sich mit einem sekundären QQ-Konto an; die Zustellung nutzt einen WeCom-Webhook.
- Verbinden Sie sich mit NapCat über rückwärts oder vorwärts gerichtetes WebSocket oder HTTP-Rückruf, und prüfen Sie die Verbindung in der App.

## Voraussetzungen

Python 3.9+, ein sekundäres QQ-Konto mit NapCat (OneBot v11) und ein Webhook eines WeCom-Gruppenroboters.

## Installation

Der Quellcode liegt im Wurzelverzeichnis des Repositories. Dieses Repository enthält keine Installer.

```bash
# Unter Windows können Sie run.bat doppelklicken (es installiert Abhängigkeiten beim ersten Lauf)
# Oder:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

Sie benötigen außerdem NapCat und einen WeCom-Webhook. Folgen Sie den Einrichtungsschritten in der Repository-Dokumentation und ignorieren Sie Installer-Dateinamen, die in diesem Repository nicht vorhanden sind.

## Technik

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.
