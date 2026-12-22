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
  <b>日本語</b> |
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
  <a href="#新着情報">新着情報</a> ·
  <a href="#できること">できること</a> ·
  <a href="#対象ユーザー">対象ユーザー</a> ·
  <a href="#クイックスタート">クイックスタート</a> ·
  <a href="#インストール">インストール</a> ·
  <a href="#セットアップと言語">言語</a> ·
  <a href="#使い方">使い方</a> ·
  <a href="#設定">設定</a> ·
  <a href="#仕組み">仕組み</a> ·
  <a href="#トラブルシューティング">トラブルシューティング</a> ·
  <a href="#ロードマップ">ロードマップ</a>
</p>

> このページは[英語版 README](README.md) の翻訳です。内容に違いがある場合は英語版が優先されます。

---

> **just say it** /dʒʌst seɪ ɪt/ *（英語：「そのまま言えばいい」）*：キーボードから手を離して——ホットキーを押し、言いたいことを話し、少し間を置けば、さっきまで入力していた場所にテキストが入っています。

**チャットでも、メールでも、メモでも、ドキュメントでも、ターミナルでも、ブラウザーの入力欄でも——タイピングをやめて、音声を PC の外に出さずに話したいですか？**

`JustSayIt` は Windows 向けのローカル音声入力ツールです。話している間だけ録音し、間を置くと自動で止まり、Whisper が自分の PC 上で文字起こしをして、フォーカスされている入力欄にテキストを貼り付けます——確認してそのまま送信できます。次の 3 つの問いに答えます：

| 問い | 答え |
|---|---|
| **できること** | マイクから音声を取り込み、話し終わりを検出し（VAD）、Whisper でローカルに文字起こしして `Ctrl+V` でテキストを貼り付けます（CLI コマンドで送信することも可能）。音声は PC の外に出ません。 |
| **何のためか** | テキスト欄のあるあらゆるアプリに、メッセージ、メール、メモ、ドキュメント、プロンプト、コミットメッセージを音声で入力するため——タイピングの代わりに話すだけ。 |
| **使い方** | `install.ps1`、Releases の `.exe`、または `pipx install justsayit` でインストールし、`justsayit setup` を一度実行します。あとは `Ctrl+Alt+D` を押して話し、間を置くだけ。オプションで `justsayit widget` を使うと、録音してからコピー/貼り付けの前にテキストを編集できるガラス調の確認ボックスを開くフローティングボタンが追加されます。 |

## 新着情報

- **0.5.0** —— フローティングウィジェットが **Qt (PySide6)** で動作するようになり、本物の**リキッドグラス**表面を実現しました。背後にあるデスクトップを取り込んでぼかしと屈折を適用し、波形と光は実際のマイク音量とカーソルに反応します。見た目は `config.json` の新しい `glass` セクションで調整できます。確認ボックスの見た目も簡素しました。
- **0.4.5** —— ウィジェットが**リキッドグラス調の確認ボックス**を開き、文字起こしを表示するので、**コピー**や**貼り付け**の前にテキストを編集できます。ウィジェットをオフにしている場合、音声入力はこれまでどおり自動で貼り付けます。プロジェクトは完全に汎用的になりました：タイピングの代わりに話す、どのアプリでも。
- **0.4.4** —— コマンドは小文字で入力できます：`justsayit setup`、`justsayit run`、`justsayit widget`。大文字の `JustSayIt` も引き続き使えます。
- **0.4.3** —— `justsayit setup` が**録音を始めるホットキー**をリストから選べるようになりました（既定は `Ctrl+Alt+D`、ほかに `Ctrl+Alt+Space`、`Ctrl+Alt+J`、`Ctrl+Alt+K`、`Ctrl+Alt+U`、`Ctrl+Alt+X`）。完了時にも選んだホットキーが表示されます。`--hotkey "ctrl+alt+space"` で指定することもできます。
- **0.4.2** —— インターフェースの言語を選ぶまで、setup は常に英語で始まります。

すべてのリリースは [CHANGELOG.md](CHANGELOG.md) をご覧ください。

## できること

ホットキーを押す（またはフローティングウィジェットをクリックする）と録音が始まり、話すとテキストがさっきまで入力していた場所に入ります。**音声アクティビティ検出（VAD）** が間を置いたところで録音を止め、**Whisper** がローカルで文字起こしします（音声は PC の外に出ません）。ウィジェットをオフにすると、テキストは `Ctrl+V` でフォーカス中の入力欄に貼り付けられます——確認して送信するだけです。オンにすると、先にガラス調の確認ボックスが開いて編集できます。

`Ctrl+Alt+D` → 話す → 間を置く → テキストが入力欄に入る——またはフローティングの 🎙 ウィジェットをクリックすると、録音して、編集可能なリキッドグラス調のボックスに文字起こしを表示します。

- 🔒 **完全ローカル** —— 音声は PC の外に出ません。ダウンロードするのはモデルを一度だけです。
- ⚡ **停止ボタン不要** —— 無音になると VAD が録音を終了します。
- 🎙 **編集できるプレビュー付きのフローティングウィジェット** —— クリックで録音。終わるとリキッドグラス調のボックスでテキストを直せるので、**コピー**するか、クリック前にアクティブだったウィンドウに**貼り付け**ます。
- 🌍 **翻訳されたインターフェース** —— 標準は英語、ほかに Português (Brasil)、Español、Français、Deutsch。setup が言語に合った Whisper モデルを選びます。
- 🧠 **語彙のヒント** —— `initial_prompt` はよく使う名前や用語を Whisper に教えます（既定は日常的なニュートラルな一文）。
- ⌨️ **オプションの CLI モード** —— `run_command` と `run_cwd` で、文字起こしを任意のコマンドに送れます。

## 対象ユーザー

- **タイピングより話す方が好きな人** —— チャット、メール、メモ、ドキュメント、検索ボックス、フォーム：JustSayIt は OS レベルで動くので、テキスト欄のあるあらゆるアプリ（ブラウザー、チャット、オフィススイート、エディター、ターミナル）で使えます。
- **ターミナルで一日中作業する開発者** —— マウスに持ち替えずに、コミットメッセージ、PR の説明、issue、プロンプトを音声で入力できます。
- **サポート、営業、オフィスのチーム** —— 話して顧客に返信し、レポートを書けます。送信前に確認する手順もあります。
- **手首の疲労や RSI がある人** —— キー入力が減り、タイピングの負担も軽くなります。
- **プライバシーを気にする人** —— アカウントも API キーもクラウドも不要。モデルは PC 上で動き、音声はアップロードされません。

## クイックスタート

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # インストールし、justsayit setup を実行し、PATH にコマンドを追加して自動起動を有効にします
```

1. setup の 4 つの質問に答えます：**インターフェースの言語**、**音声入力の言語**、**ホットキー**、**モデルの品質**。
2. テキスト欄のある任意のアプリ（チャット、メール、メモ、ドキュメント、エディター、ターミナル）を開き、テキストを入れたい場所をクリックします。
3. ウィジェットがオフ：`Ctrl+Alt+D` を押して話し、約 1 秒間を置きます——テキストを確認して Enter を押します。オン：ホットキーを押すかマイクをクリックし、確認ボックスでテキストを編集して**コピー**か**貼り付け**を選びます。

> 単一ファイルの方がよければ、[Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) から `JustSayIt-windows-x64.zip` をダウンロードして展開し、`.\JustSayIt.exe setup`、続けて `.\JustSayIt.exe run` を実行します。pip 派なら `pipx install justsayit`。

## 動作環境

- Windows 10/11
- Python 3.10+（必要ならインストーラーが `winget` で導入します）
- 選ぶ Whisper モデルに応じて約 75 MB 〜 1.5 GB の空き容量

> Linux と macOS：コア部分（VAD と Whisper）は移植可能ですが、グローバルホットキー、ビープ音、インストーラーは Windows 向けです。コントリビュートは歓迎します。

## インストール

### 方法 1 —— インストーラー（推奨）

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

スクリプトは `%LOCALAPPDATA%\justsayit` に独立した環境を作り、パッケージをインストールし、**`justsayit setup`**（インターフェースの言語、音声入力の言語、ホットキー、Whisper モデル）を実行し、`justsayit` コマンドを PATH に追加して、Windows の自動起動を有効にします（既定のホットキー：`Ctrl+Alt+D`）。

GitHub から直接実行することもできます：

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

インストーラーのオプション：`-Hotkey "ctrl+shift+d"`、`-UiLanguage pt_BR`、`-Language pt`、`-Quality fast|balanced|accurate`、`-Model small`、`-Widget`、`-NoDownload`、`-NoSetup`、`-NoAutostart`、`-NoPath`。

### 方法 2 —— 実行ファイル

[Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) から `JustSayIt-windows-x64.zip` をダウンロードして展開し、次を実行します：

```powershell
.\JustSayIt.exe setup    # 言語とホットキーを選び、適切なモデルをダウンロードします
.\JustSayIt.exe run
```

### 方法 3 —— pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## セットアップと言語

`justsayit setup` は短い CLI ウィザードです（`install.ps1` からも実行されます）：

1. **インターフェースの言語** —— English、Português (Brasil)、Español、Français、Deutsch。
2. **音声入力の言語** —— 実際に話す言語。
3. **録音を始めるホットキー** —— エディター、ターミナル、ブラウザーのショートカットと衝突しないよう、リストから選びます（既定は `Ctrl+Alt+D`）。
4. **モデルの品質** —— 高速（`tiny`）、バランス（`small`）、高精度（`medium`）。

音声入力の言語によってダウンロードする Whisper モデルが決まります。Whisper には多言語モデルのほかに、より速く正確な **英語専用** モデル（`.en`）があるためです：

| 音声入力の言語 | 高速 | バランス | 高精度 |
| --- | --- | --- | --- |
| 英語（`en`） | `tiny.en` | `small.en` | `medium.en` |
| その他 / 自動 | `tiny` | `small` | `medium` |

Whisper は多言語モデルで対応している音声入力言語（`en`、`pt`、`es`、`fr`、`de`、`it`、`ja`、`zh`、`ru`）をすべて文字起こしできます。選んだ設定は `config.json`（`ui_language`、`language`、`model`、`hotkey`）に保存され、モデルは一度だけダウンロードされます。

言語を変えたときはもう一度実行するか、スクリプト用にフラグを渡します：

```powershell
justsayit setup                                   # 対話式
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # 現在の既定値をそのまま使う
justsayit setup --language pt --no-download       # 設定だけ保存する
```

設定を変えずに 1 回だけ表示言語を変えるには、`justsayit --ui-language pt_BR doctor` を使うか、`JUSTSAYIT_UI_LANGUAGE=pt_BR` を設定します。

## 使い方

```powershell
justsayit run          # バックグラウンドでホットキー（Ctrl+Alt+D）を待ち受けます
justsayit widget       # フローティングウィジェットを開きます（クリックで録音・貼り付け）
justsayit once         # 1 回分だけ録音・文字起こし・貼り付けして終了します
justsayit setup        # インターフェース/音声入力の言語、ホットキー、Whisper モデルを選びます
justsayit devices      # マイクの一覧（設定の "device" に指定するため）
justsayit doctor       # 依存関係、マイク、モデル、ウィジェット、ホットキーを確認します
justsayit config --open
```

録音中：

| 操作 | 動作 |
| --- | --- |
| 話して約 1 秒間を置く | 自動で停止して文字起こしします |
| ホットキーをもう一度押す（またはウィジェットをクリック） | すぐに録音を止めます |
| 6 秒間無音のままにする | 何も貼り付けずにキャンセルします |
| 高音 / 低音 / 低音 2 回 | 開始 / 文字起こし中 / 音声を検出せず |

### フローティングウィジェット（オプション）

ウィジェットは常に表示されるリキッドグラス調のカードで、Qt (PySide6) で描画されます。背後にあるデスクトップを取り込んでぼかしと屈折を適用し、カーソルと実際のマイク音量に反応します：

| 状態 | 見た目 | タイトル |
| --- | --- | --- |
| 待機中 | 青いガラスのピル、光沢のあるマイクボタン | `Ready` + ホットキーのヒント |
| 録音中 | 赤みがかったガラス、ピンクの光と波形バー | `Listening…` |
| 文字起こし中 | 琥珀色のガラス、琥珀色のバー | `Transcribing…` |
| 音声なし | スレートグレーのフラッシュ | `Nothing detected` |
| 確認 | 編集可能なテキストとボタン付きの展開されたガラスボックス | `Review & copy` |

カード背後のデスクトップはウィジェットの領域だけを（間隔を空けて）取り込み、その場でぼかします。Windows 以外のシステムや取り込みができない場合は、プログラム生成のガラスグラデーションを使います。Windows 10 2004+ ではウィジェット自身を取り込み対象から外すので、ガラスが自分の画像を取ることはありません。選んだインターフェースの言語がすべてのラベルに使われます。

- **マイクをクリック** で録音開始。もう一度クリックする（または間を置く）と終了します。
- 文字起こしができると、ウィジェットは**確認ボックス**に展開します：テキストを自由に編集してから：
  - **コピー** —— 編集したテキストをクリップボードに入れ、`Copied!` と表示します（ボックスは開いたまま）。
  - **貼り付け** —— 編集したテキストをコピーし、ボックスを閉じ、クリック前にアクティブだったウィンドウにフォーカスを戻して `Ctrl+V` を送ります。
  - **録音し直す** —— 下書きを捨てて新しい録音を始めます。
  - **×** または `Esc` —— コピーせずにボックスを閉じます。
- **ドラッグ** はガラスのピルまたは確認ボックスのヘッダーででき、位置は `%LOCALAPPDATA%\justsayit\widget.json` に保存されます。
- **右クリック**：録音/停止、`config.json` を開く、終了。

ウィジェットをクリックすると使っていたアプリからフォーカスが奪われるため、JustSayIt は自分以外の最後のフォアグラウンドウィンドウを覚えておき、`SetForegroundWindow` でフォーカスを戻してから `Ctrl+V` を送ります。

ウィジェットが**オフ**（既定）のときは何も変わりません：ホットキーで録音し、無音で止まり、すぐに貼り付けます。

`justsayit run` と一緒に開く（自動起動も含む）：

```powershell
justsayit config --set widget=true
# または 1 回だけ：
justsayit run --widget
```

> ウィジェットは `justsayit` の通常の依存関係としてインストールされる Qt (PySide6) を使います。Qt が起動できない場合（`justsayit doctor` が警告します）は、グローバルホットキーだけを使ってください。

### どのアプリでも

1. `justsayit run`（または Windows の自動起動）を実行し、必要なら `justsayit widget` も起動します。
2. テキスト欄のある任意のアプリ——チャット、メール、メモ、ドキュメント、エディター、ブラウザー、ターミナル——を開き、テキストを入れたい場所をクリックします。
3. ウィジェットがオフ：`Ctrl+Alt+D` を押して話し、テキストが出るのを待ちます。
4. オン：`Ctrl+Alt+D` を押すかマイクをクリックし、確認ボックスでテキストを編集して**コピー**か**貼り付け**を選びます。
5. 確認して送信します。

ほとんどのアプリは `Ctrl+V` で貼り付けられます。受け付けない場合は `"paste_mode": "shift+insert"` か `"type"` を設定してください。Windows で対象アプリを管理者として実行している場合は、JustSayIt も管理者として実行する必要があります。

### CLI から直接送る

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

音声入力のたびに、そのフォルダーでこのコマンドの最後の引数としてテキストが追加されます——自分のメモ用スクリプト、ToDo アプリ、お好みの CLI に使えます。

## 設定

ファイル：`%APPDATA%\justsayit\config.json`（初回実行時に作成）。

| キー | 既定値 | 説明 |
| --- | --- | --- |
| `ui_language` | `en` | インターフェースの言語：`en`、`pt_BR`、`es`、`fr`、`de`、`auto`（システム） |
| `hotkey` | `ctrl+alt+d` | グローバルホットキー（`keyboard` ライブラリの書式） |
| `suppress_hotkey` | `true` | フォーカス中のアプリにホットキーを渡さない |
| `widget` | `false` | `justsayit run` と一緒にフローティングウィジェットを開く |
| `model` | `small.en` | `tiny`、`base`、`small`、`medium`、`large-v3`（英語専用は `.en` を付ける） |
| `language` | `en` | 音声入力の言語（`auto` で自動検出。`justsayit setup` を参照） |
| `device` | `null` | マイク（番号または名前） |
| `vad` | `webrtc` | `webrtc` または `energy`（フォールバック） |
| `vad_aggressiveness` | `2` | 0〜3。騒がしい場所では上げる |
| `silence_ms` | `1000` | 発話の終わりとみなす無音の長さ |
| `start_timeout_s` | `6` | 話し始めるまでの待ち時間 |
| `max_record_s` | `120` | 1 回の録音の最大長 |
| `initial_prompt` | 日常的なニュートラルな一文 | よく使う名前や用語を Whisper に教える語彙 |
| `paste_mode` | `ctrl+v` | `ctrl+v`、`shift+insert`、`type` |
| `beep` | `true` | 通知音 |
| `run_command` / `run_cwd` | `null` | CLI コマンドで送信（テキストは最後の引数として追加） |
| `compute_type` | `int8` | `int8`（CPU）、`float16`/`int8_float16`（GPU） |

コマンドラインから設定する：

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## 仕組み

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

| モジュール | 役割 |
| --- | --- |
| `src/justsayit/audio.py` | 音声取り込み、WebRTC VAD（エネルギー方式のフォールバック付き）、無音の切り詰め |
| `src/justsayit/asr.py` | モデルの読み込みと文字起こし |
| `src/justsayit/app.py` | 音声入力の状態（待機/録音/文字起こし）とプレビューフック |
| `src/justsayit/setup.py` | 言語 → Whisper モデルの規則と `setup` ウィザード |
| `src/justsayit/i18n.py` + `locales/` | 翻訳可能なインターフェースメッセージ（英語フォールバック） |
| `src/justsayit/output.py` | 貼り付け、タイプ入力、通知音、CLI 送信 |
| `src/justsayit/focus.py` | 最後の外部ウィンドウを記憶し、`Ctrl+V` の前にフォーカスを戻す |
| `src/justsayit/widget.py` + `qt_widget.py` | フローティングウィジェットの準備と Qt UI：クリック/ドラッグ/メニュー、編集可能なテキスト付き確認ボックス、コピー/貼り付け |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | リキッドグラスレンダラー：リアルタイムのデスクトップ背景、ぼかし/屈折、マテリアル設定 |
| `src/justsayit/cli.py` | `run`、`widget`、`once`、`file`、`devices`、`config`、`autostart`、`doctor`、`setup` |

## 開発

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # .exe をビルドします
```

`tests/test_readme.py` がドキュメントの整合性を保ちます：すべての翻訳が他の翻訳すべてにリンクし、英語版 README と同じ見出し構成、同じヘッダー（ロゴとバッジ）、同じコマンドを持つことを確認します。

## 翻訳

- **インターフェース**：`en.py` と同じキーで `src/justsayit/locales/<code>.py` を作成し、`locales/__init__.py` と `i18n.py` に登録します。`pytest` が全カタログのキーとプレースホルダーが英語と同じか確認します。
- **README**：英語の `README.md` が原本です。翻訳は `README.pt-BR.md`、`README.es.md`、`README.fr.md`、`README.de.md`、`README.zh-CN.md`、`README.ja.md`、`README.ko.md` にあります。`README.md` をコピーして翻訳し、全 README の上部の言語バーに言語を追加して `pytest` を実行します（`tests/test_readme.py` が構成、リンク、コマンドを確認します）。
- **インストーラー（`install.ps1`）**：ほとんどのオープンソース Windows インストーラーと同じく英語のみです。

## トラブルシューティング

| 症状 | 考えられる原因 / 対処 |
| --- | --- |
| フォーカス中のアプリに貼り付かない | カーソルがテキスト欄の外にある、またはアプリ/ターミナルが `Ctrl+V` に対応していない：`shift+insert`/`type` を使ってください。対象アプリを管理者として実行している場合は JustSayIt も管理者で実行します。 |
| ウィジェットが違う場所に貼り付ける | フォーカスはクリック前に最後にアクティブだったウィンドウに戻ります。閉じていたり最小化されていた場合は現在のウィンドウに入ります。ウィジェットがオンのときは、貼り付けをクリックする前に確認ボックスでテキストを確認してください。 |
| 文字起こしに誤字がある | ウィジェットがオンのときは、コピー/貼り付けの前に確認ボックスで編集します。それ以外は大きめのモデルを使うか、`initial_prompt` に用語を追加します。 |
| ウィジェットが開かない | Qt (PySide6) を起動できない（`justsayit doctor` が警告）；アプリを入れ直すか `pip install PySide6` を実行するか、グローバルホットキーを使ってください。 |
| 何も聞こえない | `justsayit devices` で確認して `device` を設定；`vad_aggressiveness: 1` も試してください。 |
| 話の途中で切れる | `silence_ms` を増やします（例：1500）。 |
| 言葉を間違える | `model: medium` を使い、用語を `initial_prompt` に追加します。 |
| 英語以外の音声入力でおかしな結果になる | 英語専用モデルの可能性があります：`justsayit setup` を実行してください（`justsayit doctor` で警告を確認できます）。 |
| ホットキーが効かない | 別のアプリが `Ctrl+Alt+D` を使っています。`justsayit config --set hotkey=ctrl+shift+d` で `ctrl+shift+d` か `f9` に変えてください。 |
| 初回実行が遅い | Whisper モデルの一度きりのダウンロードです。 |

ログ：`%LOCALAPPDATA%\justsayit\justsayit.log`。

## ロードマップ

- [x] 色の状態と `Ctrl+V` 前のフォーカス復元を備えたクリック可能なフローティングウィジェット
- [x] ウィジェットのリキッドグラス調確認ボックス：文字起こしを編集してからコピー/貼り付け（オフのときは自動貼り付けのまま）
- [x] インターフェースの翻訳（English、Português、Español、Français、Deutsch）と言語に応じた Whisper モデルの選択
- [ ] JSON を編集せずに使える設定ウィンドウ（マイク、ホットキー、モデル）
- [ ] プッシュトゥトーク（ホットキーを押している間だけ録音）
- [ ] 状態表示付きのトレイアイコン（聞き取り中 / 文字起こし中）
- [ ] Linux/macOS 向けパッケージ
- [ ] オプションの後処理（句読点、音声コマンド）

## コントリビュート

[CONTRIBUTING.md](CONTRIBUTING.md)（英語）をお読みください。アイデア、バグ報告、PR を歓迎します——issue を立ててください。

## ライセンス

[MIT](LICENSE) © Pedro Furlani
