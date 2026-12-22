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
  <b>Deutsch</b> |
  <a href="README.zh-CN.md">简体中文</a> |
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
  <a href="#neuigkeiten">Neuigkeiten</a> ·
  <a href="#was-es-macht">Was es macht</a> ·
  <a href="#für-wen-es-gedacht-ist">Für wen es gedacht ist</a> ·
  <a href="#schnellstart">Schnellstart</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#setup-und-sprachen">Sprachen</a> ·
  <a href="#verwendung">Verwendung</a> ·
  <a href="#konfiguration">Konfiguration</a> ·
  <a href="#funktionsweise">Funktionsweise</a> ·
  <a href="#fehlerbehebung">Fehlerbehebung</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

> Dies ist eine Übersetzung des [englischen README](README.md). Bei Unterschieden zwischen den Versionen gilt die englische Fassung.

---

> **just say it** /dʒʌst seɪ ɪt/ *(englisch: „sag es einfach“)*: Tastatur beiseite — Hotkey drücken, sagen, was du meinst, kurz pausieren, und der Text steht dort, wo du gerade getippt hast.

**Möchtest du aufhören zu tippen — in Chat, E-Mail, Notizen, Dokumenten, im Terminal oder in jedem Browser-Feld — ohne dass deine Stimme deinen PC verlässt?**

`JustSayIt` ist ein lokales Voice-Diktat-Tool für Windows. Es nimmt auf, während du sprichst, stoppt von selbst bei einer Pause, transkribiert mit Whisper auf deinem eigenen Computer und fügt den Text in das aktive Feld ein — bereit zum Prüfen und Absenden. Es beantwortet drei Fragen:

| Frage | Antwort |
|---|---|
| **Was es macht** | Hört über dein Mikrofon zu, erkennt das Ende der Sprache (VAD), transkribiert lokal mit Whisper und fügt den Text mit `Ctrl+V` ein (oder sendet ihn per CLI-Befehl). Das Audio verlässt nie deinen Computer. |
| **Wofür es gut ist** | Nachrichten, E-Mails, Notizen, Dokumente, Prompts und Commit-Nachrichten in jede App mit Textfeld diktieren — sprechen statt tippen. |
| **Wie du es benutzt** | Mit `install.ps1`, der `.exe` aus den Releases oder `pipx install justsayit` installieren; einmal `justsayit setup` ausführen; dann `Ctrl+Alt+D` drücken, sprechen und pausieren. Optional: `justsayit widget` fügt einen schwebenden Button hinzu, der aufnimmt und eine Glas-Box zum Bearbeiten des Textes vor Kopieren oder Einfügen öffnet. |

## Neuigkeiten

- **0.5.0** — das schwebende Widget läuft jetzt auf **Qt (PySide6)** mit einer echten **Liquid-Glass**-Oberfläche: Es erfasst den Desktop dahinter, blendet ihn weich und bricht ihn, und Wellenform sowie Leuchten folgen den echten Mikrofonpegeln und dem Cursor. Das Aussehen lässt sich im neuen Abschnitt `glass` der `config.json` einstellen; die Prüf-Box wurde ebenfalls optisch überarbeitet.
- **0.4.5** — das Widget öffnet jetzt eine **Prüf-Box aus flüssigem Glas** mit dem Transkript, damit du den Text vor **Kopieren** oder **Einfügen** bearbeiten kannst. Bei ausgeschaltetem Widget fügt das Diktat weiterhin automatisch ein wie bisher. Das Projekt ist jetzt vollständig allgemein: sprechen statt tippen, in jeder App.
- **0.4.4** — tippe den Befehl klein: `justsayit setup`, `justsayit run`, `justsayit widget`. Die großgeschriebene Form `JustSayIt` funktioniert weiterhin.
- **0.4.3** — `justsayit setup` fragt jetzt nach dem **Hotkey zum Starten der Aufnahme** mit einer Liste von Optionen (`Ctrl+Alt+D` als Standard, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) und zeigt ihn am Ende an. Du kannst auch `--hotkey "ctrl+alt+space"` übergeben.
- **0.4.2** — das Setup startet immer auf Englisch, bis du die Oberflächensprache wählst.

Alle Versionen stehen im [CHANGELOG.md](CHANGELOG.md).

## Was es macht

Hotkey drücken (oder auf das schwebende Widget klicken), sprechen, und der Text landet dort, wo du gerade getippt hast. Ein **Voice-Activity-Detector (VAD)** beendet die Aufnahme bei einer Pause und **Whisper** transkribiert lokal (Audio verlässt nie deinen Computer). Bei ausgeschaltetem Widget wird der Text mit `Ctrl+V` in das aktive Feld eingefügt — bereit zum Prüfen und Absenden; bei eingeschaltetem Widget öffnet sich zuerst eine Glas-Prüf-Box zum Bearbeiten.

`Ctrl+Alt+D` → sprechen → Pause → Text im aktiven Feld — oder auf das schwebende 🎙 Widget klicken: Es nimmt auf und zeigt danach das Transkript in einer editierbaren Box aus flüssigem Glas.

- 🔒 **100 % lokal** — das Audio verlässt nie deinen Computer. Nur das Modell wird einmal heruntergeladen.
- ⚡ **Kein Stopp-Button** — das VAD beendet die Aufnahme bei Stille.
- 🎙 **Schwebendes Widget mit editierbarer Vorschau** — klicken zum Aufnehmen; danach lässt dich eine Glas-Box aus flüssigem Glas den Text korrigieren und dann **Kopieren** oder **Einfügen** in das Fenster, das vor dem Klick aktiv war.
- 🌍 **Übersetzte Oberfläche** — standardmäßig Englisch, dazu Português (Brasil), Español, Français und Deutsch; das Setup wählt das passende Whisper-Modell für deine Sprache.
- 🧠 **Vokabel-Hinweis** — `initial_prompt` hilft Whisper bei Namen und Begriffen, die du oft nutzt (Standard ist ein neutraler Alltagssatz).
- ⌨️ **Optionaler CLI-Modus** — sende das Transkript mit `run_command` und `run_cwd` an jeden beliebigen Befehl.

## Für wen es gedacht ist

- **Alle, die lieber sprechen als tippen** — Chat, E-Mail, Notizen, Dokumente, Suchfelder und Formulare: JustSayIt arbeitet auf Betriebssystem-Ebene und funktioniert daher in jeder App mit Textfeld (Browser, Chat, Office-Paket, Editor, Terminal).
- **Entwickler, die im Terminal leben** — Commit-Nachrichten, PR-Beschreibungen, Issue-Berichte und Prompts diktieren, ohne die Hand von der Tastatur zu nehmen.
- **Support-, Vertriebs- und Büroteams** — Kundenanfragen beantworten und Berichte schreiben durch Sprechen, mit einem Prüfschritt vor dem Senden.
- **Menschen mit Handgelenksbelastung oder RSI** — weniger Tastenanschläge und weniger Tippen.
- **Datenschutzbewusste Nutzer** — kein Konto, kein API-Schlüssel, keine Cloud: Das Modell läuft auf deinem PC und das Audio wird nie hochgeladen.

## Schnellstart

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # installiert, startet justsayit setup, fügt den Befehl zum PATH hinzu und aktiviert den Autostart
```

1. Beantworte die vier Setup-Fragen: **Oberflächensprache**, **Diktiersprache**, **Hotkey** und **Modellqualität**.
2. Öffne eine beliebige App mit Textfeld (Chat, E-Mail, Notizen, Dokument, Editor, Terminal) und klicke dorthin, wo der Text erscheinen soll.
3. Widget aus: `Ctrl+Alt+D` drücken, sprechen, ~1 Sekunde pausieren — Text prüfen und Enter drücken. Widget an: Hotkey drücken oder aufs Mikro klicken, dann den Text in der Prüf-Box bearbeiten und **Kopieren** oder **Einfügen** wählen.

> Lieber eine einzelne Datei? Lade `JustSayIt-windows-x64.zip` von [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) herunter, entpacke sie und starte `.\JustSayIt.exe setup`, dann `.\JustSayIt.exe run`. Lieber pip? `pipx install justsayit`.

## Voraussetzungen

- Windows 10/11
- Python 3.10+ (der Installer installiert es bei Bedarf über `winget`)
- ~75 MB bis ~1,5 GB freier Speicher je nach gewähltem Whisper-Modell

> Linux und macOS: Der Kern (VAD und Whisper) ist portabel, Hotkey, Signaltöne und Installer sind aber auf Windows ausgelegt. Beiträge sind willkommen.

## Installation

### Option 1 — Installer (empfohlen)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

Das Skript erstellt eine isolierte Umgebung in `%LOCALAPPDATA%\justsayit`, installiert das Paket, startet **`justsayit setup`** (Oberflächensprache, Diktiersprache, Hotkey und Whisper-Modell), fügt den Befehl `justsayit` zum PATH hinzu und aktiviert den Autostart mit Windows (Standard-Hotkey: `Ctrl+Alt+D`).

Alternativ direkt von GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Installer-Optionen: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Option 2 — ausführbare Datei

Lade `JustSayIt-windows-x64.zip` von [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases) herunter, entpacke sie und starte:

```powershell
.\JustSayIt.exe setup    # Sprache, Hotkey wählen und passendes Modell herunterladen
.\JustSayIt.exe run
```

### Option 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup und Sprachen

`justsayit setup` ist ein kurzer CLI-Assistent (wird auch von `install.ps1` aufgerufen):

1. **Oberflächensprache** — English, Português (Brasil), Español, Français oder Deutsch.
2. **Diktiersprache** — die Sprache, in der du tatsächlich sprichst.
3. **Hotkey zum Starten der Aufnahme** — wähle einen aus der Liste (`Ctrl+Alt+D` als Standard), damit er nicht mit Tastenkürzeln deines Editors, Terminals oder Browsers kollidiert.
4. **Modellqualität** — schnell (`tiny`), ausgewogen (`small`) oder genau (`medium`).

Die Diktiersprache bestimmt, welches Whisper-Modell heruntergeladen wird, denn Whisper hat schnellere und genauere **nur-englische** Modelle (`.en`) neben den mehrsprachigen:

| Diktiersprache | Schnell | Ausgewogen | Genau |
| --- | --- | --- | --- |
| Englisch (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Jede andere / auto | `tiny` | `small` | `medium` |

Whisper transkribiert alle angebotenen Sprachen (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) mit den mehrsprachigen Modellen. Die Auswahl wird in `config.json` gespeichert (`ui_language`, `language`, `model`, `hotkey`) und das Modell nur einmal heruntergeladen.

Starte es erneut, wenn du die Sprache wechselst, oder nutze Optionen für Skripte:

```powershell
justsayit setup                                   # interaktiv
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # aktuelle Standardwerte übernehmen
justsayit setup --language pt --no-download       # nur Einstellungen speichern
```

Für eine einzelne Ausführung ohne Config-Änderung: `justsayit --ui-language pt_BR doctor` oder `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Verwendung

```powershell
justsayit run          # im Hintergrund auf den Hotkey warten (Ctrl+Alt+D)
justsayit widget       # schwebendes Widget öffnen (klicken zum Aufnehmen und Einfügen)
justsayit once         # eine Äußerung aufnehmen, transkribieren, einfügen, beenden
justsayit setup        # Oberflächen-/Diktiersprache, Hotkey und Whisper-Modell wählen
justsayit devices      # Mikrofone auflisten (für "device" in der Config)
justsayit doctor       # Abhängigkeiten, Mikrofon, Modell, Widget und Hotkey prüfen
justsayit config --open
```

Während der Aufnahme:

| Aktion | Was passiert |
| --- | --- |
| Sprechen und ~1 s pausieren | Stoppt und transkribiert automatisch |
| Hotkey erneut drücken (oder Widget klicken) | Beendet die Aufnahme sofort |
| 6 s still bleiben | Bricht ab, ohne etwas einzufügen |
| Hoher / tiefer / zwei tiefe Töne | Gestartet / Transkription / nichts erkannt |

### Schwebendes Widget (optional)

Das Widget ist eine immer sichtbare Karte aus flüssigem Glas, gerendert mit Qt (PySide6): Sie erfasst den Desktop dahinter, blendet ihn weich, bricht ihn und reagiert auf Cursor und echte Mikrofonpegel:

| Zustand | Aussehen | Titel |
| --- | --- | --- |
| Bereit | blaue Glas-Pille, glänzender Mikro-Button | `Bereit` + Hotkey-Hinweis |
| Aufnahme | rot getöntes Glas, rosa Halo und Wellen-Balken | `Höre zu…` |
| Transkription | bernsteinfarbenes Glas, bernsteinfarbene Balken | `Transkribiere…` |
| Nichts erkannt | schiefergrauer Blitz | `Nichts erkannt` |
| Prüfen | erweiterte Glas-Box mit editierbarem Text und Buttons | `Prüfen & kopieren` |

Der Desktop hinter der Karte wird nur im Widget-Bereich erfasst (gedrosselt) und direkt dort weichgezeichnet; auf Nicht-Windows-Systemen oder wenn die Erfassung nicht verfügbar ist, wird ein prozeduraler Glasverlauf verwendet. Unter Windows 10 2004+ schließt sich das Widget von der Erfassung aus, damit das Glas nie sein eigenes Bild aufnimmt. Die gewählte Oberflächensprache gilt für alle Beschriftungen.

- **Aufs Mikro klicken** zum Aufnehmen; erneut klicken (oder Stille) beendet die Aufnahme.
- Wenn das Transkript fertig ist, klappt das Widget zur **Prüf-Box** auf: Bearbeite den Text frei und dann:
  - **Kopieren** — legt den bearbeiteten Text in die Zwischenablage und zeigt `Kopiert!` (die Box bleibt offen).
  - **Einfügen** — kopiert den bearbeiteten Text, schließt die Box, holt den Fokus zurück in das Fenster, das vor dem Klick aktiv war, und sendet `Ctrl+V`.
  - **Neu aufnehmen** — verwirft den Entwurf und startet eine neue Aufnahme.
  - **×** oder `Esc` — schließt die Box ohne zu kopieren.
- **Ziehen** an der Glas-Pille oder an der Kopfzeile der Prüf-Box verschiebt das Widget; die Position wird in `%LOCALAPPDATA%\justsayit\widget.json` gespeichert.
- **Rechtsklick**: Aufnehmen/Stopp, `config.json` öffnen, Widget beenden.

Da der Klick dem gerade genutzten Fenster den Fokus nimmt, merkt sich JustSayIt das letzte Vordergrundfenster, das nicht von JustSayIt stammt, holt den Fokus per `SetForegroundWindow` zurück und sendet erst dann `Ctrl+V`.

Bei **ausgeschaltetem** Widget (Standard) ändert sich nichts: Der Hotkey nimmt auf, stoppt bei Stille und fügt sofort ein.

Zusammen mit `justsayit run` öffnen (auch beim Autostart):

```powershell
justsayit config --set widget=true
# oder einmalig:
justsayit run --widget
```

> Das Widget nutzt Qt (PySide6), das als normale Abhängigkeit von `justsayit` installiert wird. Wenn Qt nicht startet (`justsayit doctor` warnt), nutze nur den globalen Hotkey.

### In jeder App

1. `justsayit run` (oder Windows-Autostart) und optional `justsayit widget`.
2. Öffne eine beliebige App mit Textfeld — Chat, E-Mail, Notizen, Dokument, Editor, Browser, Terminal — und klicke dorthin, wo der Text erscheinen soll.
3. Widget aus: `Ctrl+Alt+D` drücken, sprechen, auf den Text warten.
4. Widget an: `Ctrl+Alt+D` drücken oder aufs Mikro klicken, den Text in der Prüf-Box bearbeiten und **Kopieren** oder **Einfügen** wählen.
5. Prüfen und senden.

Die meisten Apps akzeptieren `Ctrl+V` zum Einfügen. Falls nicht, setze `"paste_mode": "shift+insert"` oder `"type"`. Läuft die Ziel-App unter Windows als Administrator, muss JustSayIt das auch.

### Direkt über die CLI senden

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Jedes Diktat hängt den Text als letztes Argument an diesen Befehl in diesem Ordner an — nutze es für dein eigenes Notiz-Skript, eine Todo-App oder jede CLI.

## Konfiguration

Datei: `%APPDATA%\justsayit\config.json` (wird beim ersten Start erstellt).

| Schlüssel | Standard | Beschreibung |
| --- | --- | --- |
| `ui_language` | `en` | Oberflächensprache: `en`, `pt_BR`, `es`, `fr`, `de` oder `auto` (System) |
| `hotkey` | `ctrl+alt+d` | Globaler Hotkey (Syntax der `keyboard`-Bibliothek) |
| `suppress_hotkey` | `true` | Hotkey gelangt nicht an die aktive App |
| `widget` | `false` | Schwebendes Widget mit `justsayit run` öffnen |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` für nur Englisch) |
| `language` | `en` | Diktiersprache (`auto` erkennt; siehe `justsayit setup`) |
| `device` | `null` | Mikrofon (Nummer oder Name) |
| `vad` | `webrtc` | `webrtc` oder `energy` (Ersatz) |
| `vad_aggressiveness` | `2` | 0–3; in lauter Umgebung erhöhen |
| `silence_ms` | `1000` | Stille, die die Äußerung beendet |
| `start_timeout_s` | `6` | Wartezeit, bis du zu sprechen beginnst |
| `max_record_s` | `120` | Maximale Länge einer Aufnahme |
| `initial_prompt` | neutraler Alltagssatz | Vokabular, das Whisper bei Namen und Begriffen hilft, die du oft nutzt |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` oder `type` |
| `beep` | `true` | Signaltöne |
| `run_command` / `run_cwd` | `null` | Per CLI-Befehl senden (Text als letztes Argument angehängt) |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Per Kommandozeile setzen:

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## Funktionsweise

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

| Modul | Aufgabe |
| --- | --- |
| `src/justsayit/audio.py` | Aufnahme, WebRTC-VAD (mit Energie-Fallback), Stille zuschneiden |
| `src/justsayit/asr.py` | Modell laden und transkribieren |
| `src/justsayit/app.py` | Diktat-Zustand (bereit/aufnehmen/transkribieren) und Vorschau-Hook |
| `src/justsayit/setup.py` | Regeln Sprache → Whisper-Modell und der `setup`-Assistent |
| `src/justsayit/i18n.py` + `locales/` | Übersetzbare Oberflächentexte (Englisch als Rückfall) |
| `src/justsayit/output.py` | Einfügen, Tippen, Signaltöne und CLI-Versand |
| `src/justsayit/focus.py` | Letztes externes Fenster merken und Fokus vor `Ctrl+V` zurückholen |
| `src/justsayit/widget.py` + `qt_widget.py` | Einstieg des schwebenden Widgets und Qt-Oberfläche: Klick/Ziehen/Menü, Prüf-Box mit editierbarem Text, Kopieren/Einfügen |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | Liquid-Glass-Renderer: echter Desktop-Hintergrund, Unschärfe/Brechung, Materialeinstellungen |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Entwicklung

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # baut die .exe
```

`tests/test_readme.py` hält die Dokumentation synchron: Jede Übersetzung verlinkt alle anderen, behält dieselben Überschriften, denselben Kopfbereich (Logo und Badges) und dieselben Befehle wie das englische README.

## Übersetzungen

- **Oberfläche**: `src/justsayit/locales/<code>.py` mit denselben Schlüsseln wie `en.py` anlegen, in `locales/__init__.py` und `i18n.py` registrieren. `pytest` prüft, dass alle Kataloge dieselben Schlüssel und Platzhalter wie Englisch haben.
- **READMEs**: Das englische `README.md` ist die Quelle; Übersetzungen liegen in `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` und `README.ko.md`. `README.md` kopieren, übersetzen, die Sprache oben in allen READMEs ergänzen und `pytest` ausführen (`tests/test_readme.py` prüft Struktur, Links und Befehle).
- **Installer (`install.ps1`)**: nur auf Englisch, wie bei den meisten Open-Source-Installs für Windows.

## Fehlerbehebung

| Symptom | Wahrscheinliche Ursache / Lösung |
| --- | --- |
| Fügt nicht in die aktive App ein | Cursor nicht im Textfeld oder App/Terminal ohne `Ctrl+V`: `shift+insert`/`type` nutzen. Läuft die Ziel-App als Administrator, muss JustSayIt das auch. |
| Widget fügt an falscher Stelle ein | Der Fokus geht an das zuletzt aktive Fenster vor dem Klick zurück; wurde es geschlossen/minimiert, landet der Text im aktuellen Fenster. Widget an: Text vor dem Klick auf Einfügen in der Prüf-Box prüfen. |
| Transkript enthält einen Tippfehler | Widget an: vor Kopieren/Einfügen in der Prüf-Box bearbeiten. Sonst ein größeres Modell nutzen oder Begriffe in `initial_prompt` ergänzen. |
| Widget öffnet nicht | Qt (PySide6) konnte nicht starten (`justsayit doctor` warnt); installiere die App neu oder führe `pip install PySide6` aus, oder nutze den globalen Hotkey. |
| Hört nichts | `justsayit devices` und `device` setzen; `vad_aggressiveness: 1` testen. |
| Schneidet Sprache ab | `silence_ms` erhöhen (z. B. 1500). |
| Falsche Wörter | `model: medium` nutzen und Begriffe in `initial_prompt` ergänzen. |
| Deutsches Diktat liefert seltsame Ergebnisse | Möglicherweise ein nur-englisches Modell: `justsayit setup` ausführen (oder `justsayit doctor` für eine Warnung). |
| Hotkey funktioniert nicht | Eine andere App nutzt `Ctrl+Alt+D`; auf `ctrl+shift+d` oder `f9` wechseln mit `justsayit config --set hotkey=ctrl+shift+d`. |
| Erster Start dauert lange | Das ist der einmalige Download des Whisper-Modells. |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Klickbares schwebendes Widget mit Farbzuständen und Fokus-Wiederherstellung vor `Ctrl+V`
- [x] Prüf-Box aus flüssigem Glas im Widget: Transkript bearbeiten, dann Kopieren oder Einfügen (Widget aus fügt weiter automatisch ein)
- [x] Oberflächenübersetzungen (English, Português, Español, Français, Deutsch) und sprachabhängige Whisper-Modellwahl
- [ ] Einstellungsfenster (Mikrofon, Hotkey, Modell) ohne JSON-Bearbeitung
- [ ] Push-to-Talk (Hotkey gedrückt halten)
- [ ] Tray-Icon mit Zustand (hört zu / transkribiert)
- [ ] Linux-/macOS-Paketierung
- [ ] Optionale Nachbearbeitung (Zeichensetzung, Sprachbefehle)

## Mitwirken

Lies [CONTRIBUTING.md](CONTRIBUTING.md) (auf Englisch). Ideen, Bugs und PRs sind willkommen — öffne ein Issue.

## Lizenz

[MIT](LICENSE) © Pedro Furlani
