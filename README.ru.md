# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

В фоне собирает сообщения QQ классных групп, находит домашние задания, при настройке нормализует их ИИ, архивирует по дате и отправляет в группу WeCom.

HomeworkBot (作业小助手) следует пути: QQ-группа класса → NapCat (OneBot v11) → HomeworkBot → вебхук группы WeCom. Начиная с v3.0 окна QQ или WeChat держать открытыми не нужно. Версия **3.3.0** указана в существующем README. В этом репозитории установщиков нет.

## Снимки экрана

![Панель помощника по домашним заданиям (v3.3.0)](docs/screenshots/01-main.png)

*Панель помощника по домашним заданиям (v3.3.0)*

![Настройки рассылки Enterprise WeChat: webhook, формат сообщения и шаблон](docs/screenshots/02-wecom-push.png)

*Настройки рассылки Enterprise WeChat: webhook, формат сообщения и шаблон*

![Настройки ИИ: совместимый с DeepSeek endpoint, промпт и проверка](docs/screenshots/03-ai-settings.png)

*Настройки ИИ: совместимый с DeepSeek endpoint, промпт и проверка*

## Возможности

- Цепочка: классная группа QQ → NapCat (OneBot v11) → HomeworkBot → вебхук группы WeCom.
- Необязательная LLM (например DeepSeek или Qwen) для нормализации заданий; встроенные правила используются, если ключ не задан.
- Полностью без интерфейса: NapCat входит с дополнительной учётной записью QQ; доставка идёт через вебхук WeCom.
- Подключитесь к NapCat по обратному или прямому WebSocket или HTTP-обратному вызову и проверьте связь в приложении.

## Требования

Python 3.9+, дополнительная учётная запись QQ с NapCat (OneBot v11) и вебхук группового робота WeCom.

## Установка

Исходный код в корне репозитория. В этом репозитории установщиков нет.

```bash
# В Windows можно дважды щёлкнуть run.bat (при первом запуске ставит зависимости)
# Или:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

Также нужны NapCat и вебхук WeCom. Следуйте шагам настройки в документации репозитория и игнорируйте имена установщиков, которых в этом репозитории нет.

## Технологии

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.
