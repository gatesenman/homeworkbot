# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Ingere em segundo plano mensagens QQ de grupos de turma, encontra trabalhos de casa, normaliza-os com IA quando está configurado, arquiva-os por data e envia-os para um grupo WeCom.

O HomeworkBot (作业小助手) segue o caminho: grupo QQ da turma → NapCat (OneBot v11) → HomeworkBot → webhook do grupo WeCom. Desde a v3.0 não precisa que as janelas do QQ ou do WeChat permaneçam abertas. A versão **3.3.0** é indicada no README existente. Este repositório não inclui instaladores.

## Capturas de ecrã

![Painel do assistente de trabalhos de casa (v3.3.0)](docs/screenshots/01-main.png)

*Painel do assistente de trabalhos de casa (v3.3.0)*

![Definições de envio do WeChat empresarial: webhook, formato da mensagem e modelo](docs/screenshots/02-wecom-push.png)

*Definições de envio do WeChat empresarial: webhook, formato da mensagem e modelo*

![Definições de IA: endpoint compatível com DeepSeek, prompt e teste](docs/screenshots/03-ai-settings.png)

*Definições de IA: endpoint compatível com DeepSeek, prompt e teste*

## Funcionalidades

- Fluxo: grupo de turma no QQ → NapCat (OneBot v11) → HomeworkBot → webhook do grupo WeCom.
- Um LLM opcional (por exemplo DeepSeek ou Qwen) para normalizar trabalhos; usam-se regras integradas quando não há uma chave configurada.
- Completamente sem interface: o NapCat inicia sessão com uma conta QQ secundária; a entrega usa um webhook WeCom.
- Ligue-se ao NapCat por WebSocket inverso ou direto ou por devolução HTTP, e teste a ligação na aplicação.

## Requisitos

Python 3.9+, uma conta QQ secundária com NapCat (OneBot v11) e um webhook de robot de grupo WeCom.

## Instalação

O código está na raiz do repositório. Este repositório não inclui instaladores.

```bash
# No Windows pode fazer duplo clique em run.bat (instala dependências na primeira execução)
# Ou:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

Também precisa do NapCat e de um webhook WeCom. Siga os passos de configuração na documentação do repositório e ignore nomes de instaladores que não estejam presentes neste repositório.

## Stack tecnológica

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.
