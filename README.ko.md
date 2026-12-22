<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-dark.svg">
    <img alt="JustSayIt: local voice dictation. Speak, pause, paste." src="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-light.svg" width="760">
  </picture>
</p>

<!-- languages:start -->
<p align="center">
  <a href="README.md">English</a> |
  <a href="README.pt-BR.md">Português</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.ja.md">日本語</a> |
  <b>한국어</b>
</p>
<!-- languages:end -->

<p align="center">
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/pedroFurlaniQA/JustSayIt?style=flat&logo=github&label=stars"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="PyPI" src="https://img.shields.io/pypi/v/justsayit?logo=pypi&logoColor=white&label=pypi"></a>
  <a href="https://pepy.tech/projects/justsayit"><img alt="Downloads" src="https://img.shields.io/pepy/dt/justsayit?label=downloads"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml"><img alt="Test suite" src="https://img.shields.io/github/actions/workflow/status/pedroFurlaniQA/JustSayIt/ci.yml?branch=main&logo=githubactions&logoColor=white&label=test%20suite"></a>
  <a href="https://pypi.org/project/justsayit/"><img alt="Python versions" src="https://img.shields.io/pypi/pyversions/justsayit?logo=python&logoColor=white"></a>
  <a href="https://github.com/pedroFurlaniQA/JustSayIt/releases"><img alt="Platform: Windows" src="https://img.shields.io/badge/platform-Windows-0078D6?logo=windows&logoColor=white"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/github/license/pedroFurlaniQA/JustSayIt?label=license"></a>
  <a href="https://github.com/astral-sh/ruff"><img alt="Ruff" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json"></a>
</p>

<p align="center">
  <a href="#새로운-소식">새로운 소식</a> ·
  <a href="#하는-일">하는 일</a> ·
  <a href="#누구를-위한-도구인가">누구를 위한 도구인가</a> ·
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#설치">설치</a> ·
  <a href="#설정과-언어">언어</a> ·
  <a href="#사용법">사용법</a> ·
  <a href="#설정-항목">설정</a> ·
  <a href="#작동-방식">작동 방식</a> ·
  <a href="#문제-해결">문제 해결</a> ·
  <a href="#로드맵">로드맵</a>
</p>

> 이 문서는 [영문 README](README.md)를 번역한 것입니다. 내용이 다를 경우 영문판이 우선합니다.

---

> **just say it** /dʒʌst seɪ ɪt/ *(영어: "그냥 말하면 돼")*: 키보드는 잠시 내려놓고——단축키를 누르고, 하고 싶은 말을 하고, 잠깐 멈추면 글이 방금 타이핑하던 곳에 들어옵니다.

**채팅, 이메일, 메모, 문서, 터미널, 브라우저 입력창 어디서든——타이핑을 멈추고 음성이 PC 밖으로 나가지 않게 말하고 싶으신가요?**

`JustSayIt`는 Windows용 로컬 음성 받아쓰기 도구입니다. 말하는 동안 녹음하고, 멈추면 스스로 끝나며, 내 컴퓨터에서 Whisper로 받아쓰고, 텍스트를 현재 입력창에 붙여 넣습니다——검토한 뒤 바로 보내면 됩니다. 세 가지 질문에 답합니다:

| 질문 | 답 |
| --- | --- |
| **하는 일** | 마이크로 듣고, 말이 끝난 지점을 감지하고(VAD), Whisper로 로컬에서 받아쓴 다음 `Ctrl+V`로 텍스트를 붙여 넣습니다(CLI 명령으로 보낼 수도 있음). 오디오는 컴퓨터 밖으로 나가지 않습니다. |
| **무엇에 쓰나** | 텍스트 입력란이 있는 모든 앱에 메시지, 이메일, 메모, 문서, 프롬프트, 커밋 메시지를 받아쓰는 데 씁니다——타이핑 대신 말하세요. |
| **사용 방법** | `install.ps1`, Releases의 `.exe`, 또는 `pipx install justsayit`으로 설치하고, `justsayit setup`을 한 번 실행하세요. 그다음 `Ctrl+Alt+D`를 누르고 말한 뒤 잠깐 멈추면 됩니다. 선택 사항: `justsayit widget`은 녹음 후 복사/붙여넣기 전에 텍스트를 편집할 수 있는 유리 상자를 여는 플로팅 버튼을 추가합니다. |

## 새로운 소식

- **0.5.0** —— 플로팅 위젯이 이제 **Qt (PySide6)** 기반으로 실제 **리퀴드 글래스** 표면을 사용합니다. 뒤에 있는 데스크통을 캐처해 흐림과 굴절을 적용하고, 파형과 빛은 실제 마이크 음량과 커서를 따라갑니다. `config.json`의 새로운 `glass` 섹션에서 모양을 조정할 수 있으며, 검토 상자의 시각도 다듬었습니다.
- **0.4.5** —— 위젯이 이제 **리퀴드 글래스 검토 상자**를 열어 받아쓴 내용을 보여 주므로 **복사**나 **붙여넣기** 전에 텍스트를 편집할 수 있습니다. 위젯을 끄면 받아쓰기는 예전처럼 자동으로 붙여 넣습니다. 프로젝트가 이제 완전히 범용적입니다: 타이핑 대신 말하기, 어떤 앱에서든.
- **0.4.4** —— 명령을 소문자로 입력하세요: `justsayit setup`, `justsayit run`, `justsayit widget`. 대문자 `JustSayIt`도 계속 작동합니다.
- **0.4.3** —— `justsayit setup`이 이제 **녹음 시작 단축키**를 목록에서 고르게 합니다(기본 `Ctrl+Alt+D`, 그 외 `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`). 완료할 때 선택한 단축키도 보여 줍니다. `--hotkey "ctrl+alt+space"`로 바로 지정할 수도 있습니다.
- **0.4.2** —— 인터페이스 언어를 고르기 전까지 setup은 항상 영어로 시작합니다.

모든 릴리스는 [CHANGELOG.md](CHANGELOG.md)에서 확인하세요.

## 하는 일

단축키를 누르거나(또는 플로팅 위젯을 클릭하거나) 말하면 텍스트가 방금 타이핑하던 곳에 들어옵니다. **음성 활동 감지(VAD)** 가 멈춘 지점에서 녹음을 끝내고, **Whisper** 가 로컬에서 받아씁니다(오디오는 컴퓨터 밖으로 나가지 않음). 위젯을 끄면 텍스트가 `Ctrl+V`로 현재 입력창에 붙여집니다——검토하고 보내기만 하면 됩니다. 위젯을 켜면 먼저 유리 검토 상자가 열려 편집할 수 있습니다.

`Ctrl+Alt+D` → 말하기 → 멈춤 → 입력창에 텍스트——또는 플로팅 🎙 위젯을 클릭하세요. 녹음한 뒤 편집 가능한 리퀴드 글래스 상자에 받아쓴 내용을 보여 줍니다.

- 🔒 **100% 로컬** —— 오디오는 컴퓨터 밖으로 나가지 않습니다. 모델만 한 번 다운로드합니다.
- ⚡ **정지 버튼 없음** —— 조용해지면 VAD가 녹음을 끝냅니다.
- 🎙 **편집 가능한 미리보기가 있는 플로팅 위젯** —— 클릭해서 녹음하고, 끝나면 리퀴드 글래스 상자에서 텍스트를 고친 뒤 **복사**하거나 클릭 전에 활성화되어 있던 창에 **붙여넣기**합니다.
- 🌍 **번역된 인터페이스** —— 기본은 영어이고 Português (Brasil), Español, Français, Deutsch를 지원합니다. setup이 언어에 맞는 Whisper 모델을 고릅니다.
- 🧠 **어휘 힌트** —— `initial_prompt`가 자주 쓰는 이름과 용어를 Whisper에 알려 줍니다(기본값은 중립적인 일상 문장).
- ⌨️ **선택형 CLI 모드** —— `run_command`와 `run_cwd`로 받아쓴 내용을 원하는 명령에 보냅니다.

## 누구를 위한 도구인가

- **타이핑보다 말하는 걸 선호하는 사람** —— 채팅, 이메일, 메모, 문서, 검색창, 양식: JustSayIt은 OS 수준에서 작동하므로 텍스트 입력란이 있는 모든 앱(브라우저, 채팅, 오피스, 편집기, 터미널)에서 작동합니다.
- **터미널에서 하루를 보내는 개발자** —— 마우스로 손을 옮기지 않고 커밋 메시지, PR 설명, 이슈, 프롬프트를 받아쓸 수 있습니다.
- **상담, 영업, 사무팀** —— 말하면서 고객에게 답하고 보고서를 작성하되, 보내기 전에 검토 단계를 거칩니다.
- **손목 통증이나 RSI가 있는 사람** —— 키 입력과 타이핑 부담이 줄어듭니다.
- **개인정보에 민감한 사용자** —— 계정도, API 키도, 클라우드도 없습니다. 모델은 내 PC에서 돌고 오디오는 업로드되지 않습니다.

## 빠른 시작

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # 설치, justsayit setup 실행, PATH에 명령 추가, 자동 시작 설정
```

1. setup의 네 가지 질문에 답합니다: **인터페이스 언어**, **받아쓰기 언어**, **단축키**, **모델 품질**.
2. 텍스트 입력란이 있는 아무 앱(채팅, 이메일, 메모, 문서, 편집기, 터미널)을 열고 텍스트가 들어갈 곳을 클릭합니다.
3. 위젯 끔: `Ctrl+Alt+D`를 누르고 말한 뒤 약 1초 멈추고——텍스트를 확인한 뒤 Enter를 누릅니다. 위젯 켬: 단축키를 누르거나 마이크를 클릭하고, 검토 상자에서 텍스트를 편집한 뒤 **복사** 또는 **붙여넣기**를 고릅니다.

> 파일 하나가 편하신가요? [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases)에서 `JustSayIt-windows-x64.zip`을 내려받아 압축을 풀고 `.\JustSayIt.exe setup`, 이어서 `.\JustSayIt.exe run`을 실행하세요. pip가 편하다면 `pipx install justsayit`.

## 요구 사항

- Windows 10/11
- Python 3.10+ (필요하면 설치 스크립트가 `winget`으로 설치)
- 선택한 Whisper 모델에 따라 약 75 MB ~ 1.5 GB의 여유 공간

> Linux와 macOS: 핵심(VAD와 Whisper)은 이식 가능하지만 전역 단축키, 알림음, 설치 스크립트는 Windows용입니다. 기여는 언제나 환영합니다.

## 설치

### 방법 1 —— 설치 스크립트 (권장)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

스크립트는 `%LOCALAPPDATA%\justsayit`에 독립 환경을 만들고, 패키지를 설치하고, **`justsayit setup`**(인터페이스 언어, 받아쓰기 언어, 단축키, Whisper 모델)을 실행하고, `justsayit` 명령을 PATH에 추가하고, Windows 자동 시작을 켭니다(기본 단축키: `Ctrl+Alt+D`).

GitHub에서 바로 실행할 수도 있습니다:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

설치 스크립트 옵션: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### 방법 2 —— 실행 파일

[Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases)에서 `JustSayIt-windows-x64.zip`을 내려받아 압축을 풀고 실행합니다:

```powershell
.\JustSayIt.exe setup    # 언어와 단축키를 선택하고 맞는 모델을 다운로드합니다
.\JustSayIt.exe run
```

### 방법 3 —— pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## 설정과 언어

`justsayit setup`은 짧은 CLI 마법사입니다(`install.ps1`도 실행합니다):

1. **인터페이스 언어** —— English, Português (Brasil), Español, Français, Deutsch.
2. **받아쓰기 언어** —— 실제로 말할 언어.
3. **녹음 시작 단축키** —— 편집기, 터미널, 브라우저 단축키와 겹치지 않도록 목록에서 고릅니다(기본값 `Ctrl+Alt+D`).
4. **모델 품질** —— 빠름(`tiny`), 균형(`small`), 정확(`medium`).

받아쓰기 언어가 어떤 Whisper 모델을 내려받을지 정합니다. Whisper에는 다국어 모델 외에 더 빠르고 정확한 **영어 전용** 모델(`.en`)이 있기 때문입니다:

| 받아쓰기 언어 | 빠름 | 균형 | 정확 |
| --- | --- | --- | --- |
| 영어 (`en`) | `tiny.en` | `small.en` | `medium.en` |
| 그 외 / 자동 | `tiny` | `small` | `medium` |

Whisper는 다국어 모델로 지원되는 모든 받아쓰기 언어(`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`)를 받아쓸 수 있습니다. 설정은 `config.json`(`ui_language`, `language`, `model`, `hotkey`)에 저장되고 모델은 한 번만 다운로드됩니다.

언어를 바꿀 때 다시 실행하거나, 스크립트용 플래그를 넘기세요:

```powershell
justsayit setup                                   # 대화형
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # 현재 기본값 사용
justsayit setup --language pt --no-download       # 설정만 저장
```

설정을 바꾸지 않고 한 번만 인터페이스 언어를 바꾸려면 `justsayit --ui-language pt_BR doctor`를 쓰거나 `JUSTSAYIT_UI_LANGUAGE=pt_BR`를 설정하세요.

## 사용법

```powershell
justsayit run          # 백그라운드에서 단축키(Ctrl+Alt+D) 대기
justsayit widget       # 플로팅 위젯 열기 (클릭해서 녹음하고 붙여 넣기)
justsayit once         # 한 번 녹음·받아쓰기·붙여넣기 후 종료
justsayit setup        # 인터페이스/받아쓰기 언어, 단축키, Whisper 모델 선택
justsayit devices      # 마이크 목록 (설정의 "device"에 지정)
justsayit doctor       # 의존성, 마이크, 모델, 위젯, 단축키 점검
justsayit config --open
```

녹음 중:

| 동작 | 결과 |
| --- | --- |
| 말하고 약 1초 멈춤 | 자동으로 멈추고 받아씁니다 |
| 단축키를 다시 누름 (또는 위젯 클릭) | 즉시 녹음을 끝냅니다 |
| 6초 동안 조용히 있음 | 아무것도 붙여 넣지 않고 취소합니다 |
| 높은음 / 낮은음 / 낮은음 두 번 | 시작 / 받아쓰는 중 / 아무것도 감지되지 않음 |

### 플로팅 위젯 (선택)

위젯은 항상 보이는 리퀴드 글래스 카드로, Qt (PySide6)로 렌더링합니다. 뒤에 있는 데스크통을 캐처해 흐림과 굴절을 적용하고, 커서와 실제 마이크 음량에 반응합니다:

| 상태 | 모습 | 제목 |
| --- | --- | --- |
| 준비 | 파란 유리 알약, 광택 마이크 버튼 | `Ready` + 단축키 힌트 |
| 녹음 중 | 붉게 물든 유리, 분홍 후광과 파형 막대 | `Listening…` |
| 받아쓰는 중 | 호박색 유리, 호박색 막대 | `Transcribing…` |
| 감지 안 됨 | 슬레이트 회색 번쩍임 | `Nothing detected` |
| 검토 | 편집 가능한 텍스트와 버튼이 있는 확장된 유리 상자 | `Review & copy` |

카드 뒤의 데스크통은 위젯 영역에서만(주기 제한) 캐처되어 그자리에서 흐리게 처리됩니다. Windows가 아니거나 캐처가 사용 부능한 환경에서는 절차적으로 생성한 글래스 그라데이션을 사용합니다. Windows 10 2004+ 에서는 위젯이 자신을 캐처에서 제외하므로 글래스가 자신의 이미지를 잡지 않습니다. 선택한 인터페이스 언어가 모든 라벨에 사용됩니다.

- **마이크 클릭**으로 녹음을 시작하고, 다시 클릭하거나 멈추면 끝납니다.
- 받아쓰기가 끝나면 위젯이 **검토 상자**로 펼쳐집니다: 텍스트를 자유롭게 편집한 뒤:
  - **복사** —— 편집한 텍스트를 클립보드에 넣고 `Copied!`를 표시합니다(상자는 열린 채로 유지).
  - **붙여넣기** —— 편집한 텍스트를 복사하고, 상자를 닫고, 클릭 전에 활성화되어 있던 창에 포커스를 되돌린 뒤 `Ctrl+V`를 보냅니다.
  - **다시 녹음** —— 초안을 버리고 새 녹음을 시작합니다.
  - **×** 또는 `Esc` —— 복사하지 않고 상자를 닫습니다.
- **드래그**는 유리 알약이나 검토 상자 머리글에서 할 수 있고, 위치는 `%LOCALAPPDATA%\justsayit\widget.json`에 저장됩니다.
- **오른쪽 클릭**: 녹음/정지, `config.json` 열기, 종료.

위젯을 클릭하면 사용하던 앱에서 포커스를 빼앗기므로, JustSayIt은 자기 것이 아닌 마지막 포그라운드 창을 기억하고 `SetForegroundWindow`로 포커스를 돌려준 뒤에야 `Ctrl+V`를 보냅니다.

위젯이 **꺼져 있을 때**(기본값)는 아무것도 달라지지 않습니다: 단축키로 녹음하고, 침묵에 멈추고, 바로 붙여 넣습니다.

`justsayit run`과 함께 열기(자동 시작 포함):

```powershell
justsayit config --set widget=true
# 또는 한 번만:
justsayit run --widget
```

> 위젯은 `justsayit`의 일반 의존성으로 설치되는 Qt (PySide6)를 사용합니다. Qt가 시작되지 않으면(`justsayit doctor`가 경고) 전역 단축키만 사용하세요.

### 어떤 앱에서든

1. `justsayit run`(또는 Windows 자동 시작)과 원한다면 `justsayit widget`을 실행합니다.
2. 텍스트 입력란이 있는 아무 앱——채팅, 이메일, 메모, 문서, 편집기, 브라우저, 터미널——을 열고 텍스트가 들어갈 곳을 클릭합니다.
3. 위젯 끔: `Ctrl+Alt+D`를 누르고 말한 뒤 텍스트를 기다립니다.
4. 위젯 켬: `Ctrl+Alt+D`를 누르거나 마이크를 클릭하고, 검토 상자에서 텍스트를 편집한 뒤 **복사** 또는 **붙여넣기**를 고릅니다.
5. 검토하고 보냅니다.

대부분의 앱은 `Ctrl+V` 붙여넣기를 받습니다. 받지 않으면 `"paste_mode": "shift+insert"` 또는 `"type"`을 설정하세요. Windows에서 대상 앱이 관리자로 실행 중이라면 JustSayIt도 관리자로 실행해야 합니다.

### CLI로 직접 보내기

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

받아쓸 때마다 해당 폴더에서 이 명령의 마지막 인수로 텍스트가 추가됩니다——자신만의 메모 스크립트, 할 일 앱, 아무 CLI에나 활용하세요.

## 설정 항목

파일: `%APPDATA%\justsayit\config.json` (처음 실행 시 생성).

| 키 | 기본값 | 설명 |
| --- | --- | --- |
| `ui_language` | `en` | 인터페이스 언어: `en`, `pt_BR`, `es`, `fr`, `de`, `auto`(시스템) |
| `hotkey` | `ctrl+alt+d` | 전역 단축키 (`keyboard` 라이브러리 문법) |
| `suppress_hotkey` | `true` | 단축키가 현재 앱으로 전달되지 않게 함 |
| `widget` | `false` | `justsayit run`과 함께 플로팅 위젯 열기 |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (영어 전용은 `.en`) |
| `language` | `en` | 받아쓰기 언어 (`auto`는 자동 감지; `justsayit setup` 참고) |
| `device` | `null` | 마이크 (번호 또는 이름) |
| `vad` | `webrtc` | `webrtc` 또는 `energy`(대체) |
| `vad_aggressiveness` | `2` | 0–3; 시끄러운 곳에서는 올리세요 |
| `silence_ms` | `1000` | 발화를 끝내는 침묵 길이 |
| `start_timeout_s` | `6` | 말을 시작할 때까지 기다리는 시간 |
| `max_record_s` | `120` | 한 번 녹음의 최대 길이 |
| `initial_prompt` | 중립적인 일상 문장 | 자주 쓰는 이름과 용어를 Whisper에 알려 주는 어휘 |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert`, `type` |
| `beep` | `true` | 알림음 |
| `run_command` / `run_cwd` | `null` | CLI 명령으로 보내기(텍스트가 마지막 인수로 추가됨) |
| `compute_type` | `int8` | `int8`(CPU), `float16`/`int8_float16`(GPU) |

명령줄에서 설정:

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## 작동 방식

```
┌──────────┐   ┌────────────────┐   ┌──────────────────┐   ┌────────────────┐
│ hotkey / │ → │ 16 kHz capture │ → │ VAD (WebRTC)     │ → │ faster-whisper │
│ widget   │   │ sounddevice    │   │ speech / silence │   │ int8 on CPU    │
└──────────┘   └────────────────┘   └──────────────────┘   └────────┬───────┘
                                                                    │
                                                                    ↓
                                                     ┌────────────────────────────┐
                                                     │ paste (pyperclip + Ctrl+V) │
                                                     │ or any CLI command         │
                                                     └────────────────────────────┘
```

| 모듈 | 역할 |
| --- | --- |
| `src/justsayit/audio.py` | 캡처, WebRTC VAD(에너지 방식 대체 포함), 침묵 잘라내기 |
| `src/justsayit/asr.py` | 모델 로딩과 받아쓰기 |
| `src/justsayit/app.py` | 받아쓰기 상태(대기/녹음/받아쓰기)와 미리보기 훅 |
| `src/justsayit/setup.py` | 언어 → Whisper 모델 규칙과 `setup` 마법사 |
| `src/justsayit/i18n.py` + `locales/` | 번역 가능한 인터페이스 메시지 (영어 대체) |
| `src/justsayit/output.py` | 붙여넣기, 타이핑, 알림음, CLI 전달 |
| `src/justsayit/focus.py` | 마지막 외부 창을 기억하고 `Ctrl+V` 전에 포커스 복원 |
| `src/justsayit/widget.py` + `qt_widget.py` | 플로팅 위젯 진입점과 Qt UI: 클릭/드래그/메뉴, 편집 가능한 텍스트가 있는 검토 상자, 복사/붙여넣기 |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | 리퀴드 글래스 렌더러: 실시간 데스크통 배경, 흐림/굴절, 재질 설정 |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## 개발

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # .exe 빌드
```

`tests/test_readme.py`가 문서를 일관되게 유지합니다: 모든 번역이 서로를 링크하고, 영문 README와 같은 제목 구조, 같은 헤더(로고와 배지), 같은 명령을 유지하는지 확인합니다.

## 번역

- **인터페이스**: `en.py`와 같은 키로 `src/justsayit/locales/<code>.py`를 만들고 `locales/__init__.py`와 `i18n.py`에 등록하세요. `pytest`가 모든 카탈로그의 키와 자리 표시자가 영어와 같은지 확인합니다.
- **README**: 영문 `README.md`가 원본입니다. 번역은 `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`에 있습니다. `README.md`를 복사해 번역하고, 모든 README 상단 언어 바에 해당 언어를 추가한 뒤 `pytest`를 실행하세요(`tests/test_readme.py`가 구조, 링크, 명령을 확인합니다).
- **설치 스크립트(`install.ps1`)**: 대부분의 오픈 소스 Windows 설치 스크립트처럼 영어만 지원합니다.

## 문제 해결

| 증상 | 가능한 원인 / 해결 |
| --- | --- |
| 입력창에 붙여 넣어지지 않음 | 커서가 텍스트 입력란 밖에 있거나 앱/터미널이 `Ctrl+V`를 지원하지 않음: `shift+insert`/`type`을 사용하세요. 대상 앱을 관리자로 실행한다면 JustSayIt도 관리자로 실행해야 합니다. |
| 위젯이 엉뚱한 곳에 붙여 넣음 | 포커스가 클릭 전 마지막 활성 창으로 돌아갑니다. 그 창이 닫혔거나 최소화되었다면 현재 창에 들어갑니다. 위젯을 켰다면 붙여넣기를 누르기 전에 검토 상자에서 텍스트를 확인하세요. |
| 받아쓴 내용에 오타가 있음 | 위젯을 켰다면 복사/붙여넣기 전에 검토 상자에서 편집하세요. 아니면 더 큰 모델을 쓰거나 `initial_prompt`에 용어를 추가하세요. |
| 위젯이 열리지 않음 | Qt (PySide6)를 시작할 수 없음(`justsayit doctor`가 경고); 앱을 다시 설치하거나 `pip install PySide6`를 실행하거나 전역 단축키를 사용하세요. |
| 아무것도 못 들음 | `justsayit devices`로 확인하고 `device`를 설정하세요. `vad_aggressiveness: 1`도 시도해 보세요. |
| 말이 중간에 잘림 | `silence_ms`를 늘리세요(예: 1500). |
| 단어를 틀림 | `model: medium`을 쓰고 용어를 `initial_prompt`에 추가하세요. |
| 영어 외 받아쓰기 결과가 이상함 | 영어 전용 모델일 수 있습니다: `justsayit setup`을 실행하세요(`justsayit doctor`에서 경고 확인). |
| 단축키가 안 먹힘 | 다른 앱이 `Ctrl+Alt+D`를 쓰고 있습니다. `justsayit config --set hotkey=ctrl+shift+d`로 `ctrl+shift+d`나 `f9`로 바꾸세요. |
| 첫 실행이 느림 | Whisper 모델을 한 번 내려받는 중입니다. |

로그: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## 로드맵

- [x] 색 상태와 `Ctrl+V` 전 포커스 복원을 갖춘 클릭 가능한 플로팅 위젯
- [x] 위젯의 리퀴드 글래스 검토 상자: 받아쓴 내용을 편집한 뒤 복사 또는 붙여넣기(위젯을 끄면 자동 붙여넣기 유지)
- [x] 인터페이스 번역(English, Português, Español, Français, Deutsch)과 언어별 Whisper 모델 선택
- [ ] JSON을 편집하지 않는 환경 설정 창(마이크, 단축키, 모델)
- [ ] 푸시 투 토크(단축키 누르고 있는 동안 녹음)
- [ ] 상태 표시가 있는 트레이 아이콘(듣는 중 / 받아쓰는 중)
- [ ] Linux/macOS 패키징
- [ ] 선택적 후처리(문장 부호, 음성 명령)

## 기여

[CONTRIBUTING.md](CONTRIBUTING.md)(영어)를 읽어 주세요. 아이디어, 버그, PR은 환영합니다——이슈를 열어 주세요.

## 라이선스

[MIT](LICENSE) © Pedro Furlani
