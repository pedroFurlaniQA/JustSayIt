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
  <b>简体中文</b> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a>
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
  <a href="#最新动态">最新动态</a> ·
  <a href="#它做什么">它做什么</a> ·
  <a href="#适合谁用">适合谁用</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#安装">安装</a> ·
  <a href="#初始设置与语言">语言</a> ·
  <a href="#使用方法">使用方法</a> ·
  <a href="#配置">配置</a> ·
  <a href="#工作原理">工作原理</a> ·
  <a href="#故障排查">故障排查</a> ·
  <a href="#路线图">路线图</a>
</p>

> 本文是[英文 README](README.md) 的译文；如与英文版有出入，以英文版为准。

---

> **just say it** /dʒʌst seɪ ɪt/ *（英语："直接说出来"）*：放下键盘——按一下热键，说出你的意思，停顿一下，文字就出现在你刚才打字的地方。

**想停止打字——无论是在聊天、邮件、笔记、文档、终端还是浏览器的任何输入框里——同时让声音始终留在本机吗？**

`JustSayIt` 是一款面向 Windows 的本地语音听写工具。它会一直录音直到你停顿，自动停下，用 Whisper 在你自己的电脑上转写，并把文字粘贴到当前输入框——检查一下就能发送。它回答三个问题：

| 问题 | 回答 |
|---|---|
| **它做什么** | 通过麦克风收音，检测说话结束（VAD），用 Whisper 在本地转写，再用 `Ctrl+V` 把文字粘贴到当前输入框（或通过 CLI 命令发送）。音频不会离开你的电脑。 |
| **它用来做什么** | 向任何带文本框的应用口述消息、邮件、笔记、文档、提示词和提交说明——用说话代替打字。 |
| **怎么使用** | 用 `install.ps1`、Releases 里的 `.exe` 或 `pipx install justsayit` 安装；运行一次 `justsayit setup`；然后按 `Ctrl+Alt+D`，说话，停顿。可选：`justsayit widget` 会添加一个悬浮按钮，点击录音后会打开一块玻璃面板，让你在复制或粘贴前编辑文字。 |

## 最新动态

- **0.5.0** —— 悬浮小组件现在基于 **Qt (PySide6)**，采用真正的**液态玻璃**表面：它会捕获背后的桌面并进行模糊和折射，波形和光晕会跟随真实的麦克风音量与光标移动。可以在 `config.json` 新增的 `glass` 部分调整外观；审阅面板的视觉也做了打磨。
- **0.4.5** —— 小组件现在会打开一个**液态玻璃审阅面板**，显示转写文字，让你在**复制**或**粘贴**前先编辑。关闭小组件时，听写仍像以前一样自动粘贴。项目现在完全通用：用说话代替打字，适用于任何应用。
- **0.4.4** —— 用小写输入命令：`justsayit setup`、`justsayit run`、`justsayit widget`。大写的 `JustSayIt` 仍然可用。
- **0.4.3** —— `justsayit setup` 现在会询问**开始录音的热键**，并列出选项（默认 `Ctrl+Alt+D`，另有 `Ctrl+Alt+Space`、`Ctrl+Alt+J`、`Ctrl+Alt+K`、`Ctrl+Alt+U`、`Ctrl+Alt+X`），完成后还会显示所选热键。也可以直接传入 `--hotkey "ctrl+alt+space"`。
- **0.4.2** —— 在你选择界面语言之前，setup 始终以英文开始。

完整更新记录见 [CHANGELOG.md](CHANGELOG.md)。

## 它做什么

按一下热键（或点击悬浮小组件），说话，文字就会出现在你刚才打字的地方。**语音活动检测（VAD）** 会在你停顿时结束录音，**Whisper** 在本地转写（音频不会离开你的电脑）。关闭小组件时，文字通过 `Ctrl+V` 粘贴到当前输入框——可以先检查再发送；开启小组件时，会先打开一块玻璃审阅面板让你编辑。

`Ctrl+Alt+D` → 说话 → 停顿 → 文字进入当前输入框——或者点击悬浮的 🎙 小组件，它会录音并在可编辑的液态玻璃面板中显示转写。

- 🔒 **完全本地** —— 音频不会离开你的电脑。只有模型需要下载一次。
- ⚡ **无需停止按钮** —— VAD 会在静音时结束录音。
- 🎙 **带可编辑预览的悬浮小组件** —— 点击开始录音；结束后，一块液态玻璃面板让你修改文字，然后**复制**或**粘贴**到点击前处于活动状态的窗口。
- 🌍 **界面已翻译** —— 默认英语，另有 Português (Brasil)、Español、Français 和 Deutsch；setup 会为你的语言选择正确的 Whisper 模型。
- 🧠 **词汇提示** —— `initial_prompt` 帮助 Whisper 识别你常用的名称和术语（默认是一句中性的日常句子）。
- ⌨️ **可选 CLI 模式** —— 用 `run_command` 和 `run_cwd` 把转写内容发给任何命令。

## 适合谁用

- **更喜欢说话而不是打字的人** —— 聊天、邮件、笔记、文档、搜索框和表单：JustSayIt 在操作系统层面工作，所以适用于任何带文本框的应用（浏览器、聊天、办公套件、编辑器、终端）。
- **整天待在终端里的开发者** —— 口述提交说明、PR 描述、issue 报告和提示词，不用把手离开键盘。
- **客服、销售和办公室团队** —— 通过说话回复客户和撰写报告，发送前先审阅一遍。
- **手腕劳损或有 RSI 的人** —— 更少按键，更少打字。
- **注重隐私的用户** —— 不需要账号、API 密钥或云端：模型在你的电脑上运行，音频从不上传。

## 快速开始

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # 安装、运行 justsayit setup、把命令加入 PATH 并启用开机自启
```

1. 回答 setup 的四个问题：**界面语言**、**听写语言**、**热键**和**模型质量**。
2. 打开任何带文本框的应用（聊天、邮件、笔记、文档、编辑器、终端），点击要输入文字的位置。
3. 关闭小组件：按 `Ctrl+Alt+D`，说话，停顿约 1 秒——检查文字后按回车。开启小组件：按热键或点击麦克风，然后在审阅面板中编辑文字并选择**复制**或**粘贴**。

> 想要单个文件？从 [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) 下载 `JustSayIt-windows-x64.zip`，解压后运行 `.\JustSayIt.exe setup`，再运行 `.\JustSayIt.exe run`。想用 pip？`pipx install justsayit`。

## 系统要求

- Windows 10/11
- Python 3.10+（如有需要，安装脚本可通过 `winget` 安装）
- 根据所选 Whisper 模型，需要约 75 MB 到 1.5 GB 的可用空间

> Linux 和 macOS：核心部分（VAD 和 Whisper）可以移植，但全局热键、提示音和安装脚本面向 Windows。欢迎贡献。

## 安装

### 方式 1 —— 安装脚本（推荐）

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

脚本会在 `%LOCALAPPDATA%\justsayit` 创建独立环境，安装软件包，运行 **`justsayit setup`**（界面语言、听写语言、热键和 Whisper 模型），把 `justsayit` 命令加入 PATH，并启用随 Windows 开机自启（默认热键：`Ctrl+Alt+D`）。

也可以直接从 GitHub 运行：

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

安装脚本选项：`-Hotkey "ctrl+shift+d"`、`-UiLanguage pt_BR`、`-Language pt`、`-Quality fast|balanced|accurate`、`-Model small`、`-Widget`、`-NoDownload`、`-NoSetup`、`-NoAutostart`、`-NoPath`。

### 方式 2 —— 可执行文件

从 [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) 下载 `JustSayIt-windows-x64.zip`，解压后运行：

```powershell
.\JustSayIt.exe setup    # 选择语言、热键并下载合适的模型
.\JustSayIt.exe run
```

### 方式 3 —— pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## 初始设置与语言

`justsayit setup` 是一个简短的命令行向导（`install.ps1` 也会调用它）：

1. **界面语言** —— English、Português (Brasil)、Español、Français 或 Deutsch。
2. **听写语言** —— 你实际会说的语言。
3. **开始录音的热键** —— 从列表中选择（默认是 `Ctrl+Alt+D`），避免与编辑器、终端或浏览器的快捷键冲突。
4. **模型质量** —— 快速（`tiny`）、均衡（`small`）或精确（`medium`）。

听写语言决定下载哪个 Whisper 模型，因为 Whisper 除了多语言模型，还有更快、更准确的 **仅英语** 模型（`.en`）：

| 听写语言 | 快速 | 均衡 | 精确 |
| --- | --- | --- | --- |
| 英语（`en`） | `tiny.en` | `small.en` | `medium.en` |
| 其他 / 自动 | `tiny` | `small` | `medium` |

Whisper 可以用多语言模型转写所有支持的听写语言（`en`、`pt`、`es`、`fr`、`de`、`it`、`ja`、`zh`、`ru`）。选择会保存到 `config.json`（`ui_language`、`language`、`model`、`hotkey`），模型只下载一次。

切换语言时重新运行即可，也可以在脚本中传入参数：

```powershell
justsayit setup                                   # 交互式
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # 接受当前默认值
justsayit setup --language pt --no-download       # 只保存设置
```

如果只想为单次运行切换界面语言而不改配置，可以用 `justsayit --ui-language pt_BR doctor` 或设置 `JUSTSAYIT_UI_LANGUAGE=pt_BR`。

## 使用方法

```powershell
justsayit run          # 后台运行，等待热键（Ctrl+Alt+D）
justsayit widget       # 打开悬浮小组件（点击录音并粘贴）
justsayit once         # 录一句话、转写、粘贴后退出
justsayit setup        # 选择界面/听写语言、热键和 Whisper 模型
justsayit devices      # 列出麦克风（用于在配置中设置 "device"）
justsayit doctor       # 检查依赖、麦克风、模型、小组件和热键
justsayit config --open
```

录音时：

| 操作 | 会发生什么 |
| --- | --- |
| 说话后停顿约 1 秒 | 自动停止并转写 |
| 再次按热键（或点击小组件） | 立即停止录音 |
| 保持静音 6 秒 | 取消，不粘贴任何内容 |
| 高音 / 低音 / 两声低音 | 已开始 / 转写中 / 未检测到语音 |

### 悬浮小组件（可选）

小组件是一张始终可见的液态玻璃卡片，使用 Qt (PySide6) 渲染：它会捕获背后的桌面并进行模糊和折射，还会跟随光标和真实的麦克风音量：

| 状态 | 外观 | 标题 |
| --- | --- | --- |
| 就绪 | 蓝色玻璃胶囊、光泽麦克风按钮 | `Ready` + 热键提示 |
| 录音中 | 偏红玻璃、粉色光晕和声波条 | `Listening…` |
| 转写中 | 琥珀色玻璃、琥珀色声波条 | `Transcribing…` |
| 未检测到 | 石板灰闪烁 | `Nothing detected` |
| 审阅 | 展开的玻璃面板，带可编辑文字和按钮 | `Review & copy` |

卡片背后的桌面仅在小组件区域捕获（限制频率）并就地模糊；非 Windows 系统或无法捕获时，使用程序生成的玻璃渐变。在 Windows 10 2004+ 上，小组件会将自身排除在捕获之外，使玻璃不会捕到自己的画面。你选择的界面语言会用于所有标签。

- **点击麦克风** 开始录音；再次点击（或停顿）结束。
- 转写完成后，小组件会展开为**审阅面板**：随意编辑文字，然后：
  - **复制** —— 把编辑后的文字放入剪贴板并显示 `Copied!`（面板保持打开）。
  - **粘贴** —— 复制编辑后的文字，关闭面板，把焦点还给点击前处于活动状态的窗口，然后发送 `Ctrl+V`。
  - **重新录制** —— 丢弃草稿并开始新的录音。
  - **×** 或 `Esc` —— 关闭面板，不复制内容。
- **拖动** 玻璃胶囊或审阅面板的标题栏可以移动位置；位置保存在 `%LOCALAPPDATA%\justsayit\widget.json`。
- **右键**：录音/停止、打开 `config.json`、退出。

点击小组件会抢走你正在使用的应用的焦点，所以 JustSayIt 会记住最后一个不属于自己的前台窗口，调用 `SetForegroundWindow` 把焦点还回去，然后才发送 `Ctrl+V`。

**关闭**小组件（默认）时没有任何变化：热键录音、静音停止并立即粘贴。

让 `justsayit run` 同时打开它（包括开机自启）：

```powershell
justsayit config --set widget=true
# 或者只运行一次：
justsayit run --widget
```

> 小组件使用 Qt (PySide6)，它作为 `justsayit` 的常规依赖安装。如果 Qt 无法启动（`justsayit doctor` 会警告），请只使用全局热键。

### 在任何应用中使用

1. 运行 `justsayit run`（或使用 Windows 开机自启），需要的话再运行 `justsayit widget`。
2. 打开任何带文本框的应用——聊天、邮件、笔记、文档、编辑器、浏览器、终端——点击要输入文字的位置。
3. 关闭小组件：按 `Ctrl+Alt+D`，说话，等待文字出现。
4. 开启小组件：按 `Ctrl+Alt+D` 或点击麦克风，在审阅面板中编辑文字并选择**复制**或**粘贴**。
5. 检查并发送。

大多数应用都接受 `Ctrl+V` 粘贴。如果不接受，设置 `"paste_mode": "shift+insert"` 或 `"type"`。在 Windows 上，如果目标应用以管理员身份运行，JustSayIt 也必须以管理员身份运行。

### 通过 CLI 直接发送

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

每次听写都会把文字作为最后一个参数追加到该目录下的这个命令——可以用于你自己的笔记脚本、待办应用或任何 CLI。

## 配置

文件：`%APPDATA%\justsayit\config.json`（首次运行时创建）。

| 键 | 默认值 | 说明 |
| --- | --- | --- |
| `ui_language` | `en` | 界面语言：`en`、`pt_BR`、`es`、`fr`、`de` 或 `auto`（跟随系统） |
| `hotkey` | `ctrl+alt+d` | 全局热键（`keyboard` 库的语法） |
| `suppress_hotkey` | `true` | 不让热键传到当前应用 |
| `widget` | `false` | 随 `justsayit run` 打开悬浮小组件 |
| `model` | `small.en` | `tiny`、`base`、`small`、`medium`、`large-v3`（英语专用加 `.en`） |
| `language` | `en` | 听写语言（`auto` 自动检测；见 `justsayit setup`） |
| `device` | `null` | 麦克风（编号或名称） |
| `vad` | `webrtc` | `webrtc` 或 `energy`（备用） |
| `vad_aggressiveness` | `2` | 0–3；环境嘈杂时调高 |
| `silence_ms` | `1000` | 判定说话结束的静音时长 |
| `start_timeout_s` | `6` | 等待你开始说话的秒数 |
| `max_record_s` | `120` | 单次录音的最长时间 |
| `initial_prompt` | 中性的日常句子 | 帮助 Whisper 识别你常用的名称和术语的提示 |
| `paste_mode` | `ctrl+v` | `ctrl+v`、`shift+insert` 或 `type` |
| `beep` | `true` | 提示音 |
| `run_command` / `run_cwd` | `null` | 通过 CLI 命令发送（文字作为最后一个参数追加） |
| `compute_type` | `int8` | `int8`（CPU）、`float16`/`int8_float16`（GPU） |

通过命令行设置：

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## 工作原理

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

| 模块 | 职责 |
| --- | --- |
| `src/justsayit/audio.py` | 采集、WebRTC VAD（带能量回退）、静音裁剪 |
| `src/justsayit/asr.py` | 加载模型和转写 |
| `src/justsayit/app.py` | 听写状态（空闲/录音/转写）和预览钩子 |
| `src/justsayit/setup.py` | 语言 → Whisper 模型规则和 `setup` 向导 |
| `src/justsayit/i18n.py` + `locales/` | 可翻译的界面消息（英语回退） |
| `src/justsayit/output.py` | 粘贴、键入、提示音和 CLI 发送 |
| `src/justsayit/focus.py` | 记住最后一个外部窗口并在 `Ctrl+V` 前恢复焦点 |
| `src/justsayit/widget.py` + `qt_widget.py` | 浮动小组件入口与 Qt 界面：点击/拖动/菜单、带可编辑文字的审阅面板、复制/粘贴 |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | 液态玻璃渲染器：实时桌面背景、模糊/折射、材质设置 |
| `src/justsayit/cli.py` | `run`、`widget`、`once`、`file`、`devices`、`config`、`autostart`、`doctor`、`setup` |

## 开发

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # 构建 .exe
```

`tests/test_readme.py` 让文档保持一致：每个译文都链接其他所有译文，并与英文 README 拥有相同的标题结构、相同的页眉（logo 和徽章）以及相同的命令。

## 翻译

- **界面**：按 `en.py` 的键创建 `src/justsayit/locales/<code>.py`，在 `locales/__init__.py` 和 `i18n.py` 中注册。`pytest` 会检查每个语言目录的键和占位符是否与英文一致。
- **README**：英文 `README.md` 是源文件；译文位于 `README.pt-BR.md`、`README.es.md`、`README.fr.md`、`README.de.md`、`README.zh-CN.md`、`README.ja.md` 和 `README.ko.md`。复制 `README.md` 并翻译，把该语言加入所有 README 顶部的语言栏，然后运行 `pytest`（`tests/test_readme.py` 会检查结构、链接和命令）。
- **安装脚本（`install.ps1`）**：仅提供英文，和大多数开源 Windows 安装脚本一样。

## 故障排查

| 症状 | 可能原因 / 解决方法 |
| --- | --- |
| 无法粘贴到当前应用 | 光标不在文本框内，或应用/终端不支持 `Ctrl+V`：改用 `shift+insert`/`type`。如果目标应用以管理员身份运行，JustSayIt 也必须以管理员身份运行。 |
| 小组件粘贴到错误位置 | 焦点会回到点击前最后活动的窗口；如果它已关闭或最小化，文字会落到当前窗口。开启小组件时，点击粘贴前先在审阅面板中检查文字。 |
| 转写有错字 | 开启小组件时，在复制/粘贴前于审阅面板中修改。否则使用更大的模型，或把词汇加入 `initial_prompt`。 |
| 小组件打不开 | Qt (PySide6) 无法启动（`justsayit doctor` 会警告）；请重新安装应用或运行 `pip install PySide6`，或使用全局热键。 |
| 听不到声音 | 运行 `justsayit devices` 并设置 `device`；试试 `vad_aggressiveness: 1`。 |
| 说话被截断 | 增大 `silence_ms`（例如 1500）。 |
| 识别错词 | 使用 `model: medium`，并把专业词汇加入 `initial_prompt`。 |
| 非英语听写结果奇怪 | 可能是仅英语模型：运行 `justsayit setup`（或运行 `justsayit doctor` 查看警告）。 |
| 热键不起作用 | 其他应用占用了 `Ctrl+Alt+D`；用 `justsayit config --set hotkey=ctrl+shift+d` 改成 `ctrl+shift+d` 或 `f9`。 |
| 第一次运行很慢 | 这是一次性的 Whisper 模型下载。 |

日志：`%LOCALAPPDATA%\justsayit\justsayit.log`。

## 路线图

- [x] 可点击的悬浮小组件，带颜色状态和 `Ctrl+V` 前的焦点恢复
- [x] 小组件中的液态玻璃审阅面板：编辑转写文字，然后复制或粘贴（关闭小组件时仍自动粘贴）
- [x] 界面翻译（English、Português、Español、Français、Deutsch）和按语言选择 Whisper 模型
- [ ] 无需编辑 JSON 的偏好设置窗口（麦克风、热键、模型）
- [ ] 按住说话（push-to-talk）
- [ ] 带状态的托盘图标（监听中 / 转写中）
- [ ] Linux/macOS 打包
- [ ] 可选后处理（标点、语音命令）

## 参与贡献

阅读 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。欢迎提出想法、报告 bug 和提交 PR——开一个 issue 即可。

## 许可证

[MIT](LICENSE) © Pedro Furlani
