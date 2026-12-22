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

> **just say it** /dʒʌst seɪ ɪt/ *(anglais : « dis-le, tout simplement »)* : laissez le clavier — appuyez sur un raccourci, dites ce que vous voulez, marquez une pause, et le texte arrive là où vous tapiez.

**Envie d'arrêter de taper — dans le chat, les e-mails, les notes, les documents, le terminal ou n'importe quel champ du navigateur — sans que votre voix quitte votre PC ?**

`JustSayIt` est un outil de dictée vocale locale pour Windows. Il enregistre pendant que vous parlez, s'arrête tout seul quand vous marquez une pause, transcrit avec Whisper sur votre propre ordinateur et colle le texte dans le champ actif — prêt à relire et à envoyer. Il répond à trois questions :

| Question | Réponse |
|---|---|
| **Ce qu'il fait** | Écoute via votre microphone, détecte la fin de la parole (VAD), transcrit localement avec Whisper et colle le texte avec `Ctrl+V` (ou l'envoie via une commande CLI). L'audio ne quitte jamais votre machine. |
| **À quoi il sert** | Dicter des messages, e-mails, notes, documents, prompts et messages de commit dans toute application avec un champ de texte — parlez au lieu de taper. |
| **Comment l'utiliser** | Installez avec `install.ps1`, le `.exe` des Releases ou `pipx install justsayit` ; lancez `justsayit setup` une fois ; puis appuyez sur `Ctrl+Alt+D`, parlez et faites une pause. En option : `justsayit widget` ajoute un bouton flottant qui enregistre et ouvre une boîte en verre pour modifier le texte avant de copier ou coller. |

## Quoi de neuf

- **0.5.0** — le widget flottant tourne maintenant sur **Qt (PySide6)** avec une vraie surface **liquid glass** : il capture le bureau derrière lui, le floute et le réfracte, et la forme d'onde et la lueur suivent les niveaux réels du micro et le curseur. Réglez le rendu dans la nouvelle section `glass` de `config.json` ; la boîte de relecture a aussi été peaufinée.
- **0.4.5** — le widget ouvre maintenant une **boîte de relecture en verre liquide** avec la transcription pour que vous puissiez la modifier avant **Copier** ou **Coller**. Widget désactivé, la dictée colle automatiquement comme avant. Le projet est désormais totalement générique : parlez au lieu de taper, dans n'importe quelle application.
- **0.4.4** — tapez la commande en minuscules : `justsayit setup`, `justsayit run`, `justsayit widget`. La forme majuscule `JustSayIt` fonctionne toujours.
- **0.4.3** — `justsayit setup` demande maintenant le **raccourci pour commencer l'enregistrement** avec une liste d'options (`Ctrl+Alt+D` par défaut, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) et l'affiche à la fin. Vous pouvez aussi passer `--hotkey "ctrl+alt+space"`.
- **0.4.2** — le setup commence toujours en anglais jusqu'à ce que vous choisissiez la langue de l'interface.

Voir le [CHANGELOG.md](CHANGELOG.md) pour toutes les versions.

## Ce qu'il fait

Appuyez sur un raccourci (ou cliquez sur le widget flottant), parlez, et le texte apparaît là où vous tapiez. Un **détecteur d'activité vocale (VAD)** arrête l'enregistrement dès que vous marquez une pause et **Whisper** transcrit localement (l'audio ne quitte jamais votre machine). Widget désactivé, le texte est collé dans le champ actif avec `Ctrl+V` — prêt à relire et à envoyer ; widget activé, une boîte de relecture en verre s'ouvre pour que vous le modifiiez d'abord.

`Ctrl+Alt+D` → parlez → pause → texte dans le champ actif — ou cliquez sur le widget 🎙 flottant, qui enregistre puis affiche la transcription dans une boîte modifiable en verre liquide.

- 🔒 **100 % local** : l'audio ne quitte jamais votre ordinateur. Seul le modèle est téléchargé une fois.
- ⚡ **Pas de bouton d'arrêt** : le VAD met fin à l'enregistrement au silence.
- 🎙 **Widget flottant avec aperçu modifiable** : cliquez pour enregistrer ; à la fin, une boîte en verre liquide vous laisse corriger le texte, puis **Copier** ou **Coller** dans la fenêtre qui était active avant le clic.
- 🌍 **Interface traduite** : anglais par défaut, avec Português (Brasil), Español, Français et Deutsch ; le setup choisit le bon modèle Whisper pour votre langue.
- 🧠 **Aide au vocabulaire** : `initial_prompt` aide Whisper avec les noms et termes que vous utilisez souvent (par défaut, une phrase neutre du quotidien).
- ⌨️ **Mode CLI optionnel** : envoyez la transcription à n'importe quelle commande avec `run_command` et `run_cwd`.

## À qui il s'adresse

- **À ceux qui préfèrent parler qu'écrire** — chat, e-mail, notes, documents, recherches et formulaires : JustSayIt agit au niveau du système, donc il fonctionne dans toute application avec un champ de texte (navigateur, chat, bureautique, éditeur, terminal).
- **Aux développeurs qui vivent dans le terminal** — dictez messages de commit, descriptions de PR, rapports d'issue et prompts sans lâcher le clavier.
- **Aux équipes support, ventes et bureau** — répondez aux clients et rédigez des rapports en parlant, avec une étape de relecture avant l'envoi.
- **Aux personnes sujettes aux TMS** — moins de frappes et moins de saisie.
- **Aux personnes soucieuses de la confidentialité** — pas de compte, pas de clé d'API, pas de cloud : le modèle tourne sur votre PC et l'audio n'est jamais envoyé.

## Démarrage rapide

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # installe, lance justsayit setup, ajoute la commande au PATH et active le démarrage automatique
```

1. Répondez aux quatre questions du setup : **langue de l'interface**, **langue de dictée**, **raccourci** et **qualité du modèle**.
2. Ouvrez n'importe quelle application avec un champ de texte (chat, e-mail, notes, document, éditeur, terminal) et cliquez là où le texte doit aller.
3. Widget désactivé : appuyez sur `Ctrl+Alt+D`, parlez, faites une pause d'~1 seconde — relisez le texte et appuyez sur Entrée. Widget activé : appuyez sur le raccourci ou cliquez sur le micro, modifiez le texte dans la boîte de relecture et choisissez **Copier** ou **Coller**.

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

Le widget est une carte en verre liquide toujours visible, rendue avec Qt (PySide6) : elle capture le bureau derrière elle, le floute et le réfracte, et réagit au curseur et aux niveaux réels du microphone :

| État | Aspect | Titre |
| --- | --- | --- |
| Prêt | pilule de verre bleue, bouton micro brillant | `Prêt` + rappel du raccourci |
| Enregistrement | verre rougeâtre, halo rose et barres d'onde | `Écoute…` |
| Transcription | verre ambré, barres ambrées | `Transcription…` |
| Rien détecté | flash gris ardoise | `Rien détecté` |
| Relecture | boîte en verre agrandie avec texte modifiable et boutons | `Relire et copier` |

Le bureau derrière la carte est capturé uniquement dans la zone du widget (avec limitation de fréquence) et flouté sur place ; hors Windows ou quand la capture n'est pas disponible, un dégradé de verre procédural est utilisé. Sous Windows 10 2004+, le widget s'exclut de la capture pour que le verre ne prenne jamais sa propre image. La langue d'interface choisie s'applique à tous les libellés.

- **Cliquez sur le micro** pour commencer à enregistrer ; cliquez de nouveau (ou faites silence) pour arrêter.
- Quand la transcription est prête, le widget s'agrandit en **boîte de relecture** : modifiez le texte librement, puis :
  - **Copier** — place le texte modifié dans le presse-papiers et affiche `Copié !` (la boîte reste ouverte).
  - **Coller** — copie le texte modifié, ferme la boîte, rend le focus à la fenêtre qui était active avant le clic et envoie `Ctrl+V`.
  - **Réenregistrer** — abandonne le brouillon et démarre un nouvel enregistrement.
  - **×** ou `Esc` — ferme la boîte sans copier.
- **Glissez** la pilule de verre ou l'en-tête de la boîte de relecture pour déplacer ; la position est enregistrée dans `%LOCALAPPDATA%\justsayit\widget.json`.
- **Clic droit** : enregistrer/arrêter, ouvrir `config.json`, quitter le widget.

Comme le clic retire le focus à l'application que vous utilisiez, JustSayIt surveille la dernière fenêtre au premier plan qui n'est pas la sienne, appelle `SetForegroundWindow` pour rendre le focus, puis seulement envoie `Ctrl+V`.

Widget **désactivé** (par défaut), rien ne change : le raccourci enregistre, s'arrête au silence et colle immédiatement.

Pour l'ouvrir avec `justsayit run` (y compris au démarrage automatique) :

```powershell
justsayit config --set widget=true
# ou, pour une seule fois :
justsayit run --widget
```

> Le widget utilise Qt (PySide6), installé comme dépendance normale de `justsayit`. Si Qt ne démarre pas (`justsayit doctor` vous prévient), utilisez seulement le raccourci global.

### Dans n'importe quelle application

1. `justsayit run` (ou le démarrage automatique de Windows) et, si vous voulez, `justsayit widget`.
2. Ouvrez n'importe quelle application avec un champ de texte — chat, e-mail, notes, document, éditeur, navigateur, terminal — et cliquez là où le texte doit aller.
3. Widget désactivé : appuyez sur `Ctrl+Alt+D`, parlez, attendez le texte.
4. Widget activé : appuyez sur `Ctrl+Alt+D` ou cliquez sur le micro, modifiez le texte dans la boîte de relecture et choisissez **Copier** ou **Coller**.
5. Relisez et envoyez.

La plupart des applications acceptent `Ctrl+V` pour coller. Si une application ou un terminal ne l'accepte pas, utilisez `"paste_mode": "shift+insert"` ou `"type"`. Sous Windows, si l'application cible tourne en administrateur, JustSayIt aussi.

### Envoyer directement par la CLI

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Chaque dictée ajoute le texte comme dernier argument de cette commande dans ce dossier — utilisez-la pour votre propre script de notes, une application de tâches ou n'importe quelle CLI.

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
| `initial_prompt` | phrase neutre du quotidien | Vocabulaire qui aide Whisper avec les noms et termes que vous utilisez souvent |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` ou `type` |
| `beep` | `true` | Bips de retour |
| `run_command` / `run_cwd` | `null` | Envoyer via une commande CLI (texte ajouté en dernier argument) |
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
                                                     │ or any CLI command         │
                                                     └────────────────────────────┘
```

| Module | Rôle |
| --- | --- |
| `src/justsayit/audio.py` | Capture, VAD WebRTC (secours par énergie), découpe du silence |
| `src/justsayit/asr.py` | Chargement du modèle et transcription |
| `src/justsayit/app.py` | État de la dictée (repos/enregistrement/transcription) et crochet d'aperçu |
| `src/justsayit/setup.py` | Règles langue → modèle Whisper et l'assistant `setup` |
| `src/justsayit/i18n.py` + `locales/` | Messages traduisibles de l'interface (anglais en secours) |
| `src/justsayit/output.py` | Collage, saisie, bips et envoi par CLI |
| `src/justsayit/focus.py` | Retenir la dernière fenêtre externe et rendre le focus avant `Ctrl+V` |
| `src/justsayit/widget.py` + `qt_widget.py` | Point d'entrée du widget flottant et interface Qt : clic/glisser/menu, boîte de relecture avec texte modifiable, Copier/Coller |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | Moteur de verre liquide : fond d'écran réel, flou/réfraction, réglages du matériau |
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
| Ne colle pas dans l'application active | Curseur hors du champ de texte, ou application/terminal sans `Ctrl+V` : utilisez `shift+insert`/`type`. Si l'application cible tourne en administrateur, JustSayIt aussi. |
| Le widget colle au mauvais endroit | Le focus revient à la dernière fenêtre active avant le clic ; si elle a été fermée/réduite, le texte arrive dans la fenêtre actuelle. Widget activé, vérifiez le texte dans la boîte de relecture avant de cliquer sur Coller. |
| La transcription comporte une erreur | Widget activé, modifiez-la dans la boîte de relecture avant Copier/Coller. Sinon, utilisez un modèle plus grand ou ajoutez des termes dans `initial_prompt`. |
| Le widget ne s'ouvre pas | Qt (PySide6) n'a pas pu démarrer (`justsayit doctor` prévient) ; réinstallez l'application ou exécutez `pip install PySide6`, ou utilisez le raccourci global. |
| N'entend rien | `justsayit devices` puis définissez `device` ; essayez `vad_aggressiveness: 1`. |
| Coupe la parole en plein milieu | Augmentez `silence_ms` (p. ex. 1500). |
| Mots erronés | Utilisez `model: medium` et ajoutez des termes dans `initial_prompt`. |
| Dictée en français avec des résultats étranges | C'est peut-être un modèle anglais uniquement : lancez `justsayit setup` (ou `justsayit doctor` pour voir l'avertissement). |
| Le raccourci ne marche pas | Une autre application utilise `Ctrl+Alt+D` ; passez à `ctrl+shift+d` ou `f9` avec `justsayit config --set hotkey=ctrl+shift+d`. |
| Le premier lancement est lent | C'est le téléchargement unique du modèle Whisper. |

Journal : `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Feuille de route

- [x] Widget flottant cliquable, avec états colorés et retour du focus avant `Ctrl+V`
- [x] Boîte de relecture en verre liquide dans le widget : modifier la transcription, puis Copier ou Coller (widget désactivé, collage automatique inchangé)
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
