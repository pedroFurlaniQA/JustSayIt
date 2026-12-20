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
  <b>Français</b> |
  <a href="README.de.md">Deutsch</a> |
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
  <a href="#quoi-de-neuf">Quoi de neuf</a> ·
  <a href="#ce-quil-fait">Ce qu'il fait</a> ·
  <a href="#à-qui-il-sadresse">À qui il s'adresse</a> ·
  <a href="#démarrage-rapide">Démarrage rapide</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#setup-et-langues">Langues</a> ·
  <a href="#utilisation">Utilisation</a> ·
  <a href="#configuration">Configuration</a> ·
  <a href="#fonctionnement">Fonctionnement</a> ·
  <a href="#dépannage">Dépannage</a> ·
  <a href="#feuille-de-route">Feuille de route</a>
</p>

> Ceci est une traduction du [README anglais](README.md). En cas de différence entre les versions, la version anglaise prévaut.

---

> **just say it** /dʒʌst seɪ ɪt/ *(anglais : « dis-le, tout simplement »)* : laissez le clavier — appuyez sur un raccourci, dites ce que vous voulez, marquez une pause, et le texte est dans le prompt.

**Envie de dicter dans [OpenCode](https://opencode.ai), votre terminal, votre éditeur ou n'importe quel champ du navigateur — sans que votre voix quitte votre PC ?**

`JustSayIt` est un outil de dictée vocale locale pour Windows. Il enregistre pendant que vous parlez, s'arrête tout seul quand vous marquez une pause, transcrit avec Whisper sur votre propre ordinateur et colle le texte dans le champ actif — prêt à relire et à envoyer. Il répond à trois questions :

| Question | Réponse |
|---|---|
| **Ce qu'il fait** | Écoute via votre microphone, détecte la fin de la parole (VAD), transcrit localement avec Whisper et colle le texte avec `Ctrl+V` (ou l'envoie avec `opencode run`). L'audio ne quitte jamais votre machine. |
| **À quoi il sert** | Dicter des prompts, messages de commit, issues, réponses de chat et notes dans OpenCode, les terminaux, les éditeurs, les navigateurs et toute application avec un champ de texte. |
| **Comment l'utiliser** | Installez avec `install.ps1`, le `.exe` des Releases ou `pipx install justsayit` ; lancez `justsayit setup` une fois ; puis appuyez sur `Ctrl+Alt+D`, parlez, faites une pause et appuyez sur Entrée. En option : `justsayit widget` ajoute un bouton flottant pour cliquer et dicter. |

## Quoi de neuf

- **0.4.4** — tapez la commande en minuscules : `justsayit setup`, `justsayit run`, `justsayit widget`. La forme majuscule `JustSayIt` fonctionne toujours.
- **0.4.3** — `justsayit setup` demande maintenant le **raccourci pour commencer l'enregistrement** avec une liste d'options (`Ctrl+Alt+D` par défaut, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) et l'affiche à la fin. Vous pouvez aussi passer `--hotkey "ctrl+alt+space"`.
- **0.4.2** — le setup commence toujours en anglais jusqu'à ce que vous choisissiez la langue de l'interface.

Voir le [CHANGELOG.md](CHANGELOG.md) pour toutes les versions.

## Ce qu'il fait

Appuyez sur un raccourci (ou cliquez sur le widget flottant), parlez, et le texte apparaît dans le prompt. Un **détecteur d'activité vocale (VAD)** arrête l'enregistrement dès que vous marquez une pause, **Whisper** transcrit localement (l'audio ne quitte jamais votre machine) et le texte est collé dans le champ actif avec `Ctrl+V` — prêt à relire et à envoyer.

`Ctrl+Alt+D` → parlez → pause → texte dans le prompt — ou cliquez sur le widget 🎙 flottant, qui enregistre et colle avec `Ctrl+V` dans la fenêtre qui était active avant le clic.

- 🔒 **100 % local** : l'audio ne quitte jamais votre ordinateur. Seul le modèle est téléchargé une fois.
- ⚡ **Pas de bouton d'arrêt** : le VAD met fin à l'enregistrement au silence.
- 🎙 **Widget flottant optionnel** : cliquez pour dicter ; à la fin, il rend le focus à la fenêtre précédente et colle avec `Ctrl+V`.
- 🌍 **Interface traduite** : anglais par défaut, avec Português (Brasil), Español, Français et Deutsch ; le setup choisit le bon modèle Whisper pour votre langue.
- 🧠 **Vocabulaire du projet** : `initial_prompt` apprend des noms comme `OpenCode`, `commit`, `deploy`.
- ⌨️ **Mode CLI OpenCode optionnel** : envoyer la transcription avec `opencode run "<texte>"`.

## À qui il s'adresse

- **Aux utilisateurs d'OpenCode et d'agents de code IA** — OpenCode n'a pas de saisie vocale : les pièces jointes audio n'atteignent jamais le modèle et il n'y a pas de bouton microphone. JustSayIt règle le problème au niveau du système, donc il fonctionne dans OpenCode, les terminaux, les éditeurs et les navigateurs.
- **Aux développeurs qui vivent dans le terminal** — dictez messages de commit, descriptions de PR, rapports d'issue et prompts sans lâcher le clavier.
- **À tous ceux qui tapent toute la journée** — support, rédaction, prise de notes : utilisez-le dans toute application avec un champ de texte, avec une étape de relecture avant l'envoi.
- **À ceux qui préfèrent parler qu'écrire** — moins de frappes et moins de tension au poignet.
- **Aux personnes soucieuses de la confidentialité** — pas de compte, pas de clé d'API, pas de cloud : le modèle tourne sur votre PC et l'audio n'est jamais envoyé.

## Démarrage rapide

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # installe, lance justsayit setup, ajoute la commande au PATH et active le démarrage automatique
```

1. Répondez aux quatre questions du setup : **langue de l'interface**, **langue de dictée**, **raccourci** et **qualité du modèle**.
2. Ouvrez OpenCode (ou toute application avec un champ de texte) et cliquez là où le texte doit aller.
3. Appuyez sur `Ctrl+Alt+D`, parlez, faites une pause d'~1 seconde — relisez le texte et appuyez sur Entrée.

> Vous préférez un seul fichier ? Téléchargez `JustSayIt-windows-x64.zip` depuis [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extrayez-le et lancez `.\JustSayIt.exe setup`, puis `.\JustSayIt.exe run`. Vous préférez pip ? `pipx install justsayit`.

## Prérequis

- Windows 10/11
- Python 3.10+ (l'installateur peut l'installer via `winget`)
- ~75 Mo à ~1,5 Go d'espace libre selon le modèle Whisper choisi

> Linux et macOS : le cœur (VAD et Whisper) est portable, mais le raccourci global, les bips et l'installateur visent Windows. Les contributions sont bienvenues.

## Installation

### Option 1 — installateur (recommandé)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

Le script crée un environnement isolé dans `%LOCALAPPDATA%\justsayit`, installe le paquet, lance **`justsayit setup`** (langue de l'interface, langue de dictée, raccourci et modèle Whisper), ajoute la commande `justsayit` au PATH et active le démarrage avec Windows (raccourci par défaut : `Ctrl+Alt+D`).

Vous pouvez aussi l'exécuter directement depuis GitHub :

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Options de l'installateur : `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Option 2 — exécutable

Téléchargez `JustSayIt-windows-x64.zip` depuis [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extrayez-le et lancez :

```powershell
.\JustSayIt.exe setup    # choisissez la langue, le raccourci et téléchargez le bon modèle
.\JustSayIt.exe run
```

### Option 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup et langues

`justsayit setup` est un court assistant en CLI (également lancé par `install.ps1`) :

1. **Langue de l'interface** — English, Português (Brasil), Español, Français ou Deutsch.
2. **Langue de dictée** — la langue que vous parlerez réellement.
3. **Raccourci pour commencer l'enregistrement** — choisissez-le dans la liste (`Ctrl+Alt+D` par défaut) pour ne pas entrer en conflit avec les raccourcis de votre éditeur, terminal ou navigateur.
4. **Qualité du modèle** — rapide (`tiny`), équilibré (`small`) ou précis (`medium`).

La langue de dictée détermine le modèle Whisper téléchargé, car Whisper propose des modèles **anglais uniquement** (`.en`) plus rapides et plus précis à côté des modèles multilingues :

| Langue de dictée | Rapide | Équilibré | Précis |
| --- | --- | --- | --- |
| Anglais (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Toute autre / auto | `tiny` | `small` | `medium` |

Whisper transcrit chacune des langues proposées (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) avec les modèles multilingues. Les choix sont enregistrés dans `config.json` (`ui_language`, `language`, `model`, `hotkey`) et le modèle n'est téléchargé qu'une fois.

Relancez-le à chaque changement de langue, ou passez des options pour les scripts :

```powershell
justsayit setup                                   # interactif
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # accepte les valeurs par défaut actuelles
justsayit setup --language pt --no-download       # enregistre seulement les réglages
```

Pour traduire une seule exécution sans toucher au config : `justsayit --ui-language pt_BR doctor` ou `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Utilisation

```powershell
justsayit run          # reste en arrière-plan en attendant le raccourci (Ctrl+Alt+D)
justsayit widget       # ouvre le widget flottant (cliquer pour dicter et coller)
justsayit once         # enregistre une phrase, transcrit, colle, puis quitte
justsayit setup        # choisit la langue interface/dictée, le raccourci et le modèle Whisper
justsayit devices      # liste les microphones (pour définir "device" dans le config)
justsayit doctor       # vérifie dépendances, micro, modèle, widget et raccourci
justsayit config --open
```

Pendant l'enregistrement :

| Action | Ce qui se passe |
| --- | --- |
| Parler puis faire une pause ~1 s | Arrêt et transcription automatiques |
| Rappuyer sur le raccourci (ou cliquer sur le widget) | Arrête l'enregistrement tout de suite |
| Rester silencieux 6 s | Annule sans rien coller |
| Bip aigu / grave / deux graves | Démarré / transcription / rien détecté |

### Widget flottant (optionnel)

Le widget est un petit bouton toujours visible, dessiné avec Tkinter (sans images externes ni dépendances supplémentaires) :

| État | Couleur | Légende |
| --- | --- | --- |
| Prêt | bleu | — |
| Enregistrement | rouge | `enregistrement...` |
| Transcription | ambre | `transcription...` |
| Rien détecté | gris | `rien détecté` |

Les légendes et le menu suivent la langue de l'interface choisie.

- **Cliquez** pour commencer à dicter ; cliquez de nouveau (ou faites silence) pour arrêter. À la fin, le texte est collé avec `Ctrl+V` dans la fenêtre qui était active avant le clic.
- **Glissez** pour le déplacer ; la position est enregistrée dans `%LOCALAPPDATA%\justsayit\widget.json`.
- **Clic droit** : enregistrer/arrêter, ouvrir `config.json`, quitter le widget.

Comme le clic retire le focus au terminal, JustSayIt surveille la dernière fenêtre au premier plan qui n'est pas la sienne, appelle `SetForegroundWindow` pour rendre le focus, puis seulement envoie `Ctrl+V`.

Pour l'ouvrir avec `justsayit run` (y compris au démarrage automatique) :

```powershell
justsayit config --set widget=true
# ou, pour une seule fois :
justsayit run --widget
```

> Le widget utilise le Tkinter fourni avec Python sous Windows. Sur une installation minimale sans Tk, utilisez seulement le raccourci global (`justsayit doctor` vous prévient).

### Avec OpenCode

1. `justsayit run` (ou le démarrage automatique de Windows) et, si vous voulez, `justsayit widget`.
2. Ouvrez OpenCode et cliquez dans le prompt.
3. `Ctrl+Alt+D` (ou clic sur le widget), parlez, attendez le texte.
4. Relisez et appuyez sur Entrée.

OpenCode colle avec `Ctrl+V` (`prompt.paste`), le texte arrive donc comme un collage normal. Si votre terminal ne l'accepte pas, utilisez `"paste_mode": "shift+insert"` ou `"type"`.

### Envoyer directement par la CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Chaque dictée devient `opencode run "<texte>"` dans ce dossier.

## Configuration

Fichier : `%APPDATA%\justsayit\config.json` (créé au premier lancement).

| Clé | Défaut | Description |
| --- | --- | --- |
| `ui_language` | `en` | Langue de l'interface : `en`, `pt_BR`, `es`, `fr`, `de` ou `auto` (système) |
| `hotkey` | `ctrl+alt+d` | Raccourci global (syntaxe de la lib `keyboard`) |
| `suppress_hotkey` | `true` | Empêche le raccourci d'atteindre l'application active |
| `widget` | `false` | Ouvre le widget flottant avec `justsayit run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` pour anglais uniquement) |
| `language` | `en` | Langue de dictée (`auto` détecte ; voir `justsayit setup`) |
| `device` | `null` | Microphone (numéro ou nom) |
| `vad` | `webrtc` | `webrtc` ou `energy` (secours) |
| `vad_aggressiveness` | `2` | 0–3 ; augmentez-le dans un environnement bruyant |
| `silence_ms` | `1000` | Silence qui clôt la phrase |
| `start_timeout_s` | `6` | Temps d'attente avant que vous parliez |
| `max_record_s` | `120` | Durée maximale d'un enregistrement |
| `initial_prompt` | termes techniques | Vocabulaire qui aide Whisper |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` ou `type` |
| `beep` | `true` | Bips de retour |
| `run_command` / `run_cwd` | `null` | Envoyer via la CLI au lieu de coller |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Définir en ligne de commande :

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## Fonctionnement

```
┌──────────┐   ┌────────────────┐   ┌──────────────────┐   ┌────────────────┐
│ hotkey / │ → │ 16 kHz capture │ → │ VAD (WebRTC)     │ → │ faster-whisper │
│ widget   │   │ sounddevice    │   │ speech / silence │   │ int8 on CPU    │
└──────────┘   └────────────────┘   └──────────────────┘   └────────┬───────┘
                                                                    │
                                                                    ↓
                                                     ┌────────────────────────────┐
                                                     │ paste (pyperclip + Ctrl+V) │
                                                     │ or opencode run "<text>"   │
                                                     └────────────────────────────┘
```

| Module | Rôle |
| --- | --- |
| `src/justsayit/audio.py` | Capture, VAD WebRTC (secours par énergie), découpe du silence |
| `src/justsayit/asr.py` | Chargement du modèle et transcription |
| `src/justsayit/app.py` | État de la dictée (repos/enregistrement/transcription) et bascule |
| `src/justsayit/setup.py` | Règles langue → modèle Whisper et l'assistant `setup` |
| `src/justsayit/i18n.py` + `locales/` | Messages traduisibles de l'interface (anglais en secours) |
| `src/justsayit/output.py` | Collage, saisie, bips et envoi par CLI |
| `src/justsayit/focus.py` | Retenir la dernière fenêtre externe et rendre le focus avant `Ctrl+V` |
| `src/justsayit/widget.py` | Widget flottant Tkinter (clic, glisser, menu, états colorés) |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Développement

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # génère le .exe
```

`tests/test_readme.py` garde la documentation synchronisée : chaque traduction renvoie à toutes les autres, conserve les mêmes titres, le même en-tête (logo et badges) et les mêmes commandes que le README anglais.

## Traductions

- **Interface** : ajoutez `src/justsayit/locales/<code>.py` avec les mêmes clés que `en.py`, enregistrez-le dans `locales/__init__.py` et `i18n.py`. `pytest` vérifie que chaque catalogue a les mêmes clés et variables que l'anglais.
- **READMEs** : le `README.md` anglais est la source ; les traductions sont `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` et `README.ko.md`. Copiez `README.md`, traduisez-le, ajoutez la langue à la liste en haut de tous les READMEs et lancez `pytest` (`tests/test_readme.py` vérifie la structure, les liens et les commandes).
- **Installateur (`install.ps1`)** : en anglais uniquement, comme la plupart des installateurs open source pour Windows.

## Dépannage

| Symptôme | Cause probable / solution |
| --- | --- |
| Ne colle pas dans OpenCode | Curseur hors du prompt, ou terminal sans `Ctrl+V` : utilisez `shift+insert`/`type`. Si OpenCode tourne en administrateur, JustSayIt aussi. |
| Le widget colle au mauvais endroit | Le focus revient à la dernière fenêtre active avant le clic ; si elle a été fermée/réduite, le texte arrive dans la fenêtre actuelle. |
| Le widget ne s'ouvre pas | Tkinter manque dans Python (`justsayit doctor` prévient) ; utilisez le raccourci global ou réinstallez Python avec Tcl/Tk. |
| N'entend rien | `justsayit devices` puis définissez `device` ; essayez `vad_aggressiveness: 1`. |
| Coupe la parole en plein milieu | Augmentez `silence_ms` (p. ex. 1500). |
| Mots erronés | Utilisez `model: medium` et ajoutez des termes dans `initial_prompt`. |
| Dictée en français avec des résultats étranges | C'est peut-être un modèle anglais uniquement : lancez `justsayit setup` (ou `justsayit doctor` pour voir l'avertissement). |
| Le raccourci ne marche pas | Une autre application utilise `Ctrl+Alt+D` ; passez à `ctrl+shift+d` ou `f9` avec `justsayit config --set hotkey=ctrl+shift+d`. |
| Le premier lancement est lent | C'est le téléchargement unique du modèle Whisper. |

Journal : `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Feuille de route

- [x] Widget flottant cliquable, avec états colorés et retour du focus avant `Ctrl+V`
- [x] Traductions de l'interface (English, Português, Español, Français, Deutsch) et choix du modèle Whisper selon la langue
- [ ] Fenêtre de préférences (microphone, raccourci, modèle) sans éditer le JSON
- [ ] Prise en charge du push-to-talk (maintenir le raccourci)
- [ ] Icône dans la zone de notification avec état (écoute / transcription)
- [ ] Empaquetage Linux/macOS
- [ ] Post-traitement optionnel (ponctuation, commandes vocales)

## Contribuer

Lisez [CONTRIBUTING.md](CONTRIBUTING.md) (en anglais). Les idées, bugs et PR sont bienvenus — ouvrez une issue.

## Licence

[MIT](LICENSE) © Pedro Furlani
