# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Ingiere en segundo plano mensajes QQ de grupos de clase, encuentra deberes, los normaliza con IA cuando está configurado, los archiva por fecha y los envía a un grupo de WeCom.

HomeworkBot (作业小助手) sigue la ruta: grupo QQ de la clase → NapCat (OneBot v11) → HomeworkBot → webhook del grupo WeCom. Desde la v3.0 no necesita que las ventanas de QQ o WeChat permanezcan abiertas. La versión **3.3.0** se indica en el README existente. Este repositorio no incluye instaladores.

## Capturas de pantalla

![Panel del asistente de deberes (v3.3.0)](docs/screenshots/01-main.png)

*Panel del asistente de deberes (v3.3.0)*

![Ajustes de envío de WeChat empresarial: webhook, formato de mensaje y plantilla](docs/screenshots/02-wecom-push.png)

*Ajustes de envío de WeChat empresarial: webhook, formato de mensaje y plantilla*

![Ajustes de IA: endpoint compatible con DeepSeek, prompt y prueba](docs/screenshots/03-ai-settings.png)

*Ajustes de IA: endpoint compatible con DeepSeek, prompt y prueba*

## Funciones

- Flujo: grupo de clase de QQ → NapCat (OneBot v11) → HomeworkBot → webhook del grupo de WeCom.
- Un LLM opcional (por ejemplo DeepSeek o Qwen) para normalizar las tareas; se usan reglas integradas cuando no hay una clave configurada.
- Completamente sin interfaz: NapCat inicia sesión con una cuenta QQ secundaria; la entrega usa un webhook WeCom.
- Conéctese a NapCat por WebSocket inverso o directo o por devolución HTTP, y pruebe el enlace en la aplicación.

## Requisitos

Python 3.9+, una cuenta QQ secundaria con NapCat (OneBot v11) y un webhook de robot de grupo WeCom.

## Instalación

El código está en la raíz del repositorio. Este repositorio no incluye instaladores.

```bash
# En Windows puede hacer doble clic en run.bat (instala dependencias en la primera ejecución)
# O:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

También necesita NapCat y un webhook WeCom. Siga los pasos de configuración de la documentación del repositorio e ignore nombres de instalador que no estén presentes en este repositorio.

## Stack tecnológico

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.
