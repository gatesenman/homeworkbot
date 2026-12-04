# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Ingère en arrière-plan des messages QQ de groupes de classe, trouve les devoirs, les normalise avec l'IA lorsqu'elle est configurée, les archive par date et les envoie vers un groupe WeCom.

HomeworkBot (作业小助手) suit le chemin : groupe QQ de la classe → NapCat (OneBot v11) → HomeworkBot → webhook du groupe WeCom. Depuis la v3.0, il n'a plus besoin que les fenêtres QQ ou WeChat restent ouvertes. La version **3.3.0** est indiquée dans le README existant. Ce dépôt ne contient pas d'installeurs.

## Captures d'écran

![Tableau de bord de l’assistant de devoirs (v3.3.0)](docs/screenshots/01-main.png)

*Tableau de bord de l’assistant de devoirs (v3.3.0)*

![Paramètres de diffusion WeChat Entreprise : webhook, format de message et modèle](docs/screenshots/02-wecom-push.png)

*Paramètres de diffusion WeChat Entreprise : webhook, format de message et modèle*

![Paramètres IA : point de terminaison compatible DeepSeek, prompt et test](docs/screenshots/03-ai-settings.png)

*Paramètres IA : point de terminaison compatible DeepSeek, prompt et test*

## Fonctionnalités

- Flux : groupe QQ de classe → NapCat (OneBot v11) → HomeworkBot → webhook du groupe WeCom.
- Un LLM facultatif (par exemple DeepSeek ou Qwen) pour normaliser les devoirs ; des règles intégrées sont utilisées lorsqu'aucune clé n'est configurée.
- Entièrement sans interface : NapCat se connecte avec un compte QQ secondaire ; la livraison utilise un webhook WeCom.
- Connectez-vous à NapCat par WebSocket inverse ou direct ou par renvoi HTTP, et testez la liaison dans l'application.

## Prérequis

Python 3.9+, un compte QQ secondaire avec NapCat (OneBot v11) et un webhook de robot de groupe WeCom.

## Installation

Les sources sont à la racine du dépôt. Ce dépôt ne contient pas d'installeurs.

```bash
# Sous Windows vous pouvez double-cliquer sur run.bat (il installe les dépendances au premier lancement)
# Ou :
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

Vous avez aussi besoin de NapCat et d'un webhook WeCom. Suivez les étapes de configuration dans la documentation du dépôt, et ignorez les noms d'installeurs qui ne sont pas présents dans ce dépôt.

## Pile technique

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.
