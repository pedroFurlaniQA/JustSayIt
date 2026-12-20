# 🎙️ JustSayIt

**Dictado por voz local para Windows, hecho para [OpenCode](https://opencode.ai).**

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

Pulsa un atajo (o haz clic en el widget flotante), habla, y el texto aparece en el prompt. Un **detector de voz (VAD)** detiene la grabación cuando haces una pausa, **Whisper** transcribe en tu PC (el audio nunca sale de tu equipo) y el texto se pega en el campo enfocado — listo para revisar y pulsar Enter.

```
Ctrl+Alt+D  →  "refactoriza la función de login y ejecuta los tests"  →  texto en el prompt de OpenCode
(o haz clic en el 🎙 flotante → graba → pega con Ctrl+V en la ventana que estaba activa)
```

[![CI](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pedroFurlaniQA/JustSayIt)](https://github.com/pedroFurlaniQA/JustSayIt/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6.svg)](#requisitos)

---

## Por qué existe

OpenCode no tiene entrada de voz: los adjuntos de audio no llegan al modelo y no hay botón de micrófono. JustSayIt lo resuelve a nivel del sistema operativo, así que funciona en OpenCode, terminales, editores y navegadores.

- 🔒 **100 % local**: el audio nunca sale de tu máquina. Solo el modelo se descarga una vez.
- ⚡ **Sin botón de parar**: el VAD detecta el final de la voz y transcribe automáticamente.
- 🎙 **Widget flotante opcional**: haz clic para grabar; al terminar devuelve el foco a la ventana anterior y pega con `Ctrl+V`.
- 🌍 **Interfaz traducida**: inglés por defecto, con Português (Brasil), Español, Français y Deutsch; el setup elige el modelo Whisper adecuado para tu idioma.
- 🧠 **Vocabulario de tu proyecto**: `initial_prompt` enseña nombres como `OpenCode`, `commit`, `deploy`.
- ⌨️ **Integración opcional con OpenCode**: en vez de pegar, puede lanzar `opencode run "<texto>"`.

## Requisitos

- Windows 10/11
- Python 3.10+ (el instalador lo instala con `winget` si hace falta)
- ~75 MB a ~1,5 GB de espacio libre según el modelo Whisper elegido

> Linux y macOS: el núcleo (VAD y Whisper) es portable, pero el atajo global, los pitidos y el instalador están enfocados en Windows. Las contribuciones son bienvenidas.

## Instalación

### Opción 1 — instalador (recomendado)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

El script crea un entorno aislado en `%LOCALAPPDATA%\justsayit`, instala el paquete, ejecuta **`JustSayIt setup`** (idioma de la interfaz, idioma del dictado y modelo Whisper), añade el comando `JustSayIt` al PATH y configura el inicio automático con Windows (atajo por defecto: `Ctrl+Alt+D`).

También puedes ejecutarlo directamente desde GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Opciones del instalador: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Opción 2 — ejecutable

Descarga `JustSayIt-windows-x64.zip` desde [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extráelo y ejecuta:

```powershell
.\JustSayIt.exe setup    # elige el idioma y descarga el modelo adecuado
.\JustSayIt.exe run
```

### Opción 3 — pipx / pip

```powershell
pipx install justsayit
JustSayIt setup
JustSayIt run
```

## Setup e idiomas

`JustSayIt setup` es un asistente corto en la CLI (también lo ejecuta `install.ps1`):

1. **Idioma de la interfaz** — English, Português (Brasil), Español, Français o Deutsch.
2. **Idioma del dictado** — el idioma que vas a hablar de verdad.
3. **Calidad del modelo** — rápido (`tiny`), equilibrado (`small`) o preciso (`medium`).

El idioma del dictado decide qué modelo Whisper se descarga, porque Whisper tiene modelos **solo inglés** (`.en`) más rápidos y precisos, además de los multilingües:

| Idioma del dictado | Rápido | Equilibrado | Preciso |
| --- | --- | --- | --- |
| Inglés (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Cualquier otro / automático | `tiny` | `small` | `medium` |

Whisper transcribe cualquiera de los idiomas ofrecidos (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) con los modelos multilingües. La elección se guarda en `config.json` (`ui_language`, `language`, `model`) y el modelo se descarga una sola vez.

Vuelve a ejecutarlo cuando cambies de idioma o pasa opciones en scripts:

```powershell
JustSayIt setup                                   # interactivo
JustSayIt setup --ui-language es --language es --quality accurate
JustSayIt setup --language en --quality fast      # tiny.en
JustSayIt setup --yes                             # acepta los valores por defecto actuales
JustSayIt setup --language pt --no-download       # solo guarda los ajustes
```

Para traducir una sola ejecución sin tocar el config: `JustSayIt --ui-language es doctor` o `JUSTSAYIT_UI_LANGUAGE=es`.

## Uso

```powershell
JustSayIt run          # queda en segundo plano esperando el atajo (Ctrl+Alt+D)
JustSayIt widget       # abre el widget flotante (clic para grabar y pegar)
JustSayIt once         # graba una frase, transcribe, pega y sale
JustSayIt setup        # elige idioma de interfaz/dictado y modelo Whisper
JustSayIt devices      # lista micrófonos (para definir "device" en el config)
JustSayIt doctor       # comprueba dependencias, micrófono, modelo, widget y atajo
JustSayIt config --open
```

Durante la grabación:

| Acción | Qué ocurre |
| --- | --- |
| Hablar y pausar ~1 s | Para y transcribe automáticamente |
| Pulsar el atajo otra vez (o hacer clic en el widget) | Detiene la grabación al instante |
| Quedarse 6 s sin hablar | Cancela sin pegar nada |
| Pitido agudo / grave / dos graves | Empezó / transcribiendo / nada detectado |

### Widget flotante (opcional)

El widget es un botón flotante siempre visible, dibujado con Tkinter (sin imágenes externas ni dependencias nuevas):

| Estado | Color | Leyenda |
| --- | --- | --- |
| Listo | azul | — |
| Grabando | rojo | `grabando...` |
| Transcribiendo | ámbar | `transcribiendo...` |
| Nada detectado | gris | `nada detectado` |

Las leyendas y el menú siguen el idioma de la interfaz elegido.

- **Clic** para empezar a grabar; otro clic (o silencio) para terminar. Al acabar, el texto se pega con `Ctrl+V` en la ventana que estaba activa antes del clic.
- **Arrastra** para moverlo; la posición se guarda en `%LOCALAPPDATA%\justsayit\widget.json`.
- **Clic derecho**: grabar/parar, abrir `config.json`, cerrar el widget.

Como el clic quita el foco al terminal, JustSayIt vigila la última ventana en primer plano que no sea suya, llama a `SetForegroundWindow` para devolver el foco y solo entonces envía `Ctrl+V`.

Para abrirlo junto con `JustSayIt run` (incluso en el inicio automático):

```powershell
JustSayIt config --set widget=true
# o, solo una vez:
JustSayIt run --widget
```

> El widget usa el Tkinter que viene con Python en Windows. En instalaciones mínimas sin Tk, usa solo el atajo global (`JustSayIt doctor` te avisa).

### Con OpenCode

1. `JustSayIt run` (o el inicio automático de Windows) y, si quieres, `JustSayIt widget`.
2. Abre OpenCode y haz clic en el prompt.
3. `Ctrl+Alt+D` (o clic en el widget), habla, espera el texto.
4. Revisa y pulsa Enter.

OpenCode usa `Ctrl+V` para pegar (`prompt.paste`), así que el texto entra como un pegado normal. Si tu terminal no lo acepta, usa `"paste_mode": "shift+insert"` o `"type"`.

### Enviar directamente por CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\ruta\\de\\tu\\proyecto"
}
```

Cada dictado se convierte en `opencode run "<texto>"` en esa carpeta.

## Configuración

Archivo: `%APPDATA%\justsayit\config.json` (se crea en el primer uso).

| Clave | Por defecto | Descripción |
| --- | --- | --- |
| `ui_language` | `en` | Idioma de la interfaz: `en`, `pt_BR`, `es`, `fr`, `de` o `auto` (sistema) |
| `hotkey` | `ctrl+alt+d` | Atajo global (sintaxis de la lib `keyboard`) |
| `suppress_hotkey` | `true` | No deja que el atajo llegue a la app enfocada |
| `widget` | `false` | Abre el widget flotante junto con `JustSayIt run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` para solo inglés) |
| `language` | `en` | Idioma del dictado (`auto` detecta; ver `JustSayIt setup`) |
| `device` | `null` | Micrófono (número o nombre) |
| `vad` | `webrtc` | `webrtc` o `energy` (reserva) |
| `vad_aggressiveness` | `2` | 0–3; súbelo en entornos ruidosos |
| `silence_ms` | `1000` | Silencio que cierra la frase |
| `start_timeout_s` | `6` | Tiempo esperando a que empieces a hablar |
| `max_record_s` | `120` | Duración máxima de una grabación |
| `initial_prompt` | términos técnicos | Vocabulario que ayuda a Whisper |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` o `type` |
| `beep` | `true` | Pitidos de respuesta |
| `run_command` / `run_cwd` | `null` | Enviar por CLI en vez de pegar |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Definir desde la línea de comandos:

```powershell
JustSayIt config --set model=medium --set hotkey="ctrl+shift+d"
```

## Cómo funciona

```
┌───────────────┐   ┌────────────────┐   ┌──────────────┐   ┌──────────────────┐
│ atajo / widget│ → │ captura 16 kHz │ → │ VAD (WebRTC) │ → │ faster-whisper   │
│               │   │ sounddevice    │   │ voz/silencio │   │ int8 en CPU      │
└───────────────┘   └────────────────┘   └──────────────┘   └────────┬─────────┘
                                                                     ↓
                                                ┌───────────────────────────────┐
                                                │ pega (pyperclip + Ctrl+V) o   │
                                                │ `opencode run "<texto>"`      │
                                                └───────────────────────────────┘
```

| Módulo | Responsabilidad |
| --- | --- |
| `src/justsayit/audio.py` | Captura, VAD WebRTC (con reserva por energía), recorte de silencio |
| `src/justsayit/asr.py` | Carga del modelo y transcripción |
| `src/justsayit/app.py` | Estado del dictado (inactivo/grabando/transcribiendo) y alternancia |
| `src/justsayit/setup.py` | Reglas idioma → modelo Whisper y el asistente `setup` |
| `src/justsayit/i18n.py` + `locales/` | Mensajes traducibles de la interfaz (inglés como reserva) |
| `src/justsayit/output.py` | Pegado, escritura, pitidos y envío por CLI |
| `src/justsayit/focus.py` | Recordar la última ventana externa y devolver el foco antes de `Ctrl+V` |
| `src/justsayit/widget.py` | Widget flotante en Tkinter (clic, arrastrar, menú, estados por color) |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Desarrollo

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # genera el .exe
```

## Traducciones

- **Interfaz**: crea `src/justsayit/locales/<codigo>.py` con las mismas claves que `en.py`, regístralo en `locales/__init__.py` e `i18n.py`. `pytest` comprueba que todos los catálogos tienen las mismas claves y marcadores que el inglés.
- **Documentación**: copia `README.md` a `README.<codigo>.md`, tradúcelo y añade el idioma a la lista de la parte superior de todos los README.
- **Instalador (`install.ps1`)**: solo en inglés, como en la mayoría de instaladores open source para Windows.

## Solución de problemas

| Síntoma | Causa probable / solución |
| --- | --- |
| No pega en OpenCode | Cursor fuera del prompt, o terminal sin `Ctrl+V`: usa `shift+insert`/`type`. Si OpenCode corre como administrador, JustSayIt también debe. |
| El widget pega en otro sitio | El foco vuelve a la última ventana activa antes del clic; si se cerró o minimizó, el texto cae en la ventana actual. |
| El widget no abre | Falta Tkinter en Python (`JustSayIt doctor` avisa); usa el atajo global o reinstala Python con Tcl/Tk. |
| No oye nada | `JustSayIt devices` y define `device`; prueba `vad_aggressiveness: 1`. |
| Corta la frase a medias | Aumenta `silence_ms` (p. ej. 1500). |
| Falla palabras | Usa `model: medium` y añade términos a `initial_prompt`. |
| Dictado en español con resultados raros | Puede ser un modelo solo inglés: ejecuta `JustSayIt setup` (o `JustSayIt doctor` para ver el aviso). |
| El atajo no funciona | Otra app usa `Ctrl+Alt+D`; cambia a `ctrl+shift+d` o `f9` con `JustSayIt config --set hotkey=ctrl+shift+d`. |
| La primera ejecución tarda | Es la descarga única del modelo Whisper. |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Widget flotante clicable, con estados por color y restauración de foco antes de `Ctrl+V`
- [x] Traducciones de la interfaz (English, Português, Español, Français, Deutsch) y elección del modelo Whisper según el idioma
- [ ] Ventana de preferencias (micrófono, atajo, modelo) sin editar JSON
- [ ] Soporte push-to-talk (mantener el atajo)
- [ ] Icono en la bandeja con estado (escuchando / transcribiendo)
- [ ] Empaquetado para Linux/macOS
- [ ] Posprocesamiento opcional (puntuación, comandos hablados)

## Contribuir

Lee [CONTRIBUTING.md](CONTRIBUTING.md) (en inglés). Ideas, errores y PRs son bienvenidos — abre un issue.

## Licencia

[MIT](LICENSE) © Pedro Furlani
