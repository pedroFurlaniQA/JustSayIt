# 🎙️ JustSayIt

**Dictée vocale locale pour Windows, conçue pour [OpenCode](https://opencode.ai).**

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

Appuyez sur un raccourci (ou cliquez sur le widget flottant), parlez, et le texte apparaît dans le prompt. Un **détecteur d'activité vocale (VAD)** arrête l'enregistrement dès que vous marquez une pause, **Whisper** transcrit localement (l'audio ne quitte jamais votre machine) et le texte est collé dans le champ actif — prêt à relire et à envoyer.

```
Ctrl+Alt+D  →  "refactorise la fonction de connexion et lance les tests"  →  texte dans le prompt d'OpenCode
(ou cliquez sur le 🎙 flottant → enregistre → colle avec Ctrl+V dans la fenêtre qui était active)
```

[![CI](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pedroFurlaniQA/JustSayIt)](https://github.com/pedroFurlaniQA/JustSayIt/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6.svg)](#prérequis)

---

## Pourquoi

OpenCode n'a pas de saisie vocale : les pièces jointes audio n'atteignent jamais le modèle et il n'y a pas de bouton microphone. JustSayIt règle le problème au niveau du système, donc il fonctionne dans OpenCode, les terminaux, les éditeurs et les navigateurs.

- 🔒 **100 % local** : l'audio ne quitte jamais votre ordinateur. Seul le modèle est téléchargé une fois.
- ⚡ **Pas de bouton d'arrêt** : le VAD met fin à l'enregistrement au silence.
- 🎙 **Widget flottant optionnel** : cliquez pour dicter ; à la fin, il rend le focus à la fenêtre précédente et colle avec `Ctrl+V`.
- 🌍 **Interface traduite** : anglais par défaut, avec Português (Brasil), Español, Français et Deutsch ; le setup choisit le bon modèle Whisper pour votre langue.
- 🧠 **Vocabulaire du projet** : `initial_prompt` apprend des noms comme `OpenCode`, `commit`, `deploy`.
- ⌨️ **Mode CLI OpenCode optionnel** : envoyer la transcription avec `opencode run "<texte>"`.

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

Le script crée un environnement isolé dans `%LOCALAPPDATA%\justsayit`, installe le paquet, lance **`JustSayIt setup`** (langue de l'interface, langue de dictée et modèle Whisper), ajoute la commande `JustSayIt` au PATH et active le démarrage avec Windows (raccourci par défaut : `Ctrl+Alt+D`).

Vous pouvez aussi l'exécuter directement depuis GitHub :

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Options de l'installateur : `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Option 2 — exécutable

Téléchargez `JustSayIt-windows-x64.zip` depuis [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extrayez-le et lancez :

```powershell
.\JustSayIt.exe setup    # choisissez la langue et téléchargez le bon modèle
.\JustSayIt.exe run
```

### Option 3 — pipx / pip

```powershell
pipx install justsayit
JustSayIt setup
JustSayIt run
```

## Setup et langues

`JustSayIt setup` est un court assistant en CLI (également lancé par `install.ps1`) :

1. **Langue de l'interface** — English, Português (Brasil), Español, Français ou Deutsch.
2. **Langue de dictée** — la langue que vous parlerez réellement.
3. **Qualité du modèle** — rapide (`tiny`), équilibré (`small`) ou précis (`medium`).

La langue de dictée détermine le modèle Whisper téléchargé, car Whisper propose des modèles **anglais uniquement** (`.en`) plus rapides et plus précis à côté des modèles multilingues :

| Langue de dictée | Rapide | Équilibré | Précis |
| --- | --- | --- | --- |
| Anglais (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Toute autre / auto | `tiny` | `small` | `medium` |

Whisper transcrit chacune des langues proposées (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) avec les modèles multilingues. Les choix sont enregistrés dans `config.json` (`ui_language`, `language`, `model`) et le modèle n'est téléchargé qu'une fois.

Relancez-le à chaque changement de langue, ou passez des options pour les scripts :

```powershell
JustSayIt setup                                   # interactif
JustSayIt setup --ui-language fr --language fr --quality accurate
JustSayIt setup --language en --quality fast      # tiny.en
JustSayIt setup --yes                             # accepte les valeurs par défaut actuelles
JustSayIt setup --language pt --no-download       # enregistre seulement les réglages
```

Pour traduire une seule exécution sans toucher au config : `JustSayIt --ui-language fr doctor` ou `JUSTSAYIT_UI_LANGUAGE=fr`.

## Utilisation

```powershell
JustSayIt run          # reste en arrière-plan en attendant le raccourci (Ctrl+Alt+D)
JustSayIt widget       # ouvre le widget flottant (cliquer pour dicter et coller)
JustSayIt once         # enregistre une phrase, transcrit, colle, puis quitte
JustSayIt setup        # choisit la langue interface/dictée et le modèle Whisper
JustSayIt devices      # liste les microphones (pour définir "device" dans le config)
JustSayIt doctor       # vérifie dépendances, micro, modèle, widget et raccourci
JustSayIt config --open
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

Pour l'ouvrir avec `JustSayIt run` (y compris au démarrage automatique) :

```powershell
JustSayIt config --set widget=true
# ou, pour une seule fois :
JustSayIt run --widget
```

> Le widget utilise le Tkinter fourni avec Python sous Windows. Sur une installation minimale sans Tk, utilisez seulement le raccourci global (`JustSayIt doctor` vous prévient).

### Avec OpenCode

1. `JustSayIt run` (ou le démarrage automatique de Windows) et, si vous voulez, `JustSayIt widget`.
2. Ouvrez OpenCode et cliquez dans le prompt.
3. `Ctrl+Alt+D` (ou clic sur le widget), parlez, attendez le texte.
4. Relisez et appuyez sur Entrée.

OpenCode colle avec `Ctrl+V` (`prompt.paste`), le texte arrive donc comme un collage normal. Si votre terminal ne l'accepte pas, utilisez `"paste_mode": "shift+insert"` ou `"type"`.

### Envoyer directement par la CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\chemin\\de\\votre\\projet"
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
| `widget` | `false` | Ouvre le widget flottant avec `JustSayIt run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` pour anglais uniquement) |
| `language` | `en` | Langue de dictée (`auto` détecte ; voir `JustSayIt setup`) |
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
JustSayIt config --set model=medium --set hotkey="ctrl+shift+d"
```

## Fonctionnement

```
┌────────────────┐   ┌────────────────┐   ┌──────────────┐   ┌──────────────────┐
│ raccourci /    │ → │ capture 16 kHz │ → │ VAD (WebRTC) │ → │ faster-whisper   │
│ widget         │   │ sounddevice    │   │ parole/silence│  │ int8 sur CPU     │
└────────────────┘   └────────────────┘   └──────────────┘   └────────┬─────────┘
                                                                      ↓
                                                 ┌───────────────────────────────┐
                                                 │ colle (pyperclip + Ctrl+V) ou │
                                                 │ `opencode run "<texte>"`      │
                                                 └───────────────────────────────┘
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

## Traductions

- **Interface** : ajoutez `src/justsayit/locales/<code>.py` avec les mêmes clés que `en.py`, enregistrez-le dans `locales/__init__.py` et `i18n.py`. `pytest` vérifie que chaque catalogue a les mêmes clés et variables que l'anglais.
- **Documentation** : copiez `README.md` en `README.<code>.md`, traduisez-le et ajoutez la langue à la liste en haut de tous les README.
- **Installateur (`install.ps1`)** : en anglais uniquement, comme la plupart des installateurs open source pour Windows.

## Dépannage

| Symptôme | Cause probable / solution |
| --- | --- |
| Ne colle pas dans OpenCode | Curseur hors du prompt, ou terminal sans `Ctrl+V` : utilisez `shift+insert`/`type`. Si OpenCode tourne en administrateur, JustSayIt aussi. |
| Le widget colle au mauvais endroit | Le focus revient à la dernière fenêtre active avant le clic ; si elle a été fermée/réduite, le texte arrive dans la fenêtre actuelle. |
| Le widget ne s'ouvre pas | Tkinter manque dans Python (`JustSayIt doctor` prévient) ; utilisez le raccourci global ou réinstallez Python avec Tcl/Tk. |
| N'entend rien | `JustSayIt devices` puis définissez `device` ; essayez `vad_aggressiveness: 1`. |
| Coupe la parole en plein milieu | Augmentez `silence_ms` (p. ex. 1500). |
| Mots erronés | Utilisez `model: medium` et ajoutez des termes dans `initial_prompt`. |
| Dictée en français avec des résultats étranges | C'est peut-être un modèle anglais uniquement : lancez `JustSayIt setup` (ou `JustSayIt doctor` pour voir l'avertissement). |
| Le raccourci ne marche pas | Une autre application utilise `Ctrl+Alt+D` ; passez à `ctrl+shift+d` ou `f9` avec `JustSayIt config --set hotkey=ctrl+shift+d`. |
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
