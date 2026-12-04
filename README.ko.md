# HomeworkBot

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

반 모둠 QQ 메시지를 백그라운드에서 수집하고, 숙제를 찾아, 구성되어 있으면 AI로 정규화하고, 날짜별로 보관하며, 기업 위챗 그룹으로 보냅니다.

HomeworkBot(作业小助手)은 다음 경로를 따릅니다: 수업 QQ 그룹 → NapCat(OneBot v11) → HomeworkBot → WeCom 그룹 webhook. v3.0부터는 QQ나 WeChat 창을 열어 둘 필요가 없습니다. 기존 README는 버전 **3.3.0**이라고 명시합니다. 이 저장소에는 설치 프로그램이 포함되지 않습니다.

## 스크린샷

![숙제 도우미 대시보드 (v3.3.0)](docs/screenshots/01-main.png)

*숙제 도우미 대시보드 (v3.3.0)*

![기업 위챗 푸시 설정: Webhook, 메시지 형식 및 템플릿](docs/screenshots/02-wecom-push.png)

*기업 위챗 푸시 설정: Webhook, 메시지 형식 및 템플릿*

![AI 설정: DeepSeek 호환 엔드포인트, 프롬프트 및 테스트](docs/screenshots/03-ai-settings.png)

*AI 설정: DeepSeek 호환 엔드포인트, 프롬프트 및 테스트*

## 기능

- 흐름: 학급 QQ 그룹 → NapCat(OneBot v11) → HomeworkBot → 기업 위챗 그룹 웹훅.
- 선택적 LLM(예: DeepSeek 또는 Qwen)으로 과제를 정규화합니다. 키가 없으면 내장 규칙을 씁니다.
- 완전 헤드리스: NapCat은 보조 QQ 계정으로 로그인하고, 전달은 WeCom webhook을 씁니다.
- 역방향 또는 순방향 WebSocket이나 HTTP 회신으로 NapCat에 연결하고, 앱에서 링크를 시험할 수 있습니다.

## 요구 사항

Python 3.9+, NapCat(OneBot v11)이 있는 보조 QQ 계정, WeCom 그룹 로봇 webhook.

## 설치

소스는 저장소 루트에 있습니다. 이 저장소에는 설치 프로그램이 포함되지 않습니다.

```bash
# Windows에서는 run.bat를 두 번 클릭할 수 있습니다(첫 실행 시 종속성을 설치합니다)
# 또는:
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python main.py
```

NapCat과 WeCom webhook도 필요합니다. 저장소 문서의 설정 단계를 따르고, 이 저장소에 없는 설치 프로그램 파일 이름은 무시하세요.

## 기술 스택

- Python 3.9+
- NapCat (OneBot v11)
- WeCom webhook

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.
