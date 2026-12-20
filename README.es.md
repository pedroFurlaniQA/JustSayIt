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
  <b>Español</b> |
  <a href="README.fr.md">Français</a> |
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
  <a href="#novedades">Novedades</a> ·
  <a href="#qué-hace">Qué hace</a> ·
  <a href="#para-quién-es">Para quién es</a> ·
  <a href="#inicio-rápido">Inicio rápido</a> ·
  <a href="#instalación">Instalación</a> ·
  <a href="#setup-e-idiomas">Idiomas</a> ·
  <a href="#uso">Uso</a> ·
  <a href="#configuración">Configuración</a> ·
  <a href="#cómo-funciona">Cómo funciona</a> ·
  <a href="#solución-de-problemas">Solución de problemas</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

> Esta es una traducción del [README en inglés](README.md). Si hay diferencias entre las versiones, prevalece la versión en inglés.

---

> **just say it** /dʒʌst seɪ ɪt/ *(inglés: "solo dilo")*: deja el teclado — pulsa un atajo, di lo que quieres, haz una pausa y el texto está en el prompt.

**¿Quieres dictar en [OpenCode](https://opencode.ai), tu terminal, tu editor o cualquier campo del navegador — sin que tu voz salga de tu PC?**

`JustSayIt` es una herramienta de dictado por voz local para Windows. Graba mientras hablas, se detiene solo cuando haces una pausa, transcribe con Whisper en tu propio ordenador y pega el texto en el campo enfocado — listo para revisar y enviar. Responde a tres preguntas:

| Pregunta | Respuesta |
|---|---|
| **Qué hace** | Escucha por el micrófono, detecta el final de la voz (VAD), transcribe localmente con Whisper y pega el texto con `Ctrl+V` (o lo envía con `opencode run`). El audio nunca sale de tu máquina. |
| **Para qué sirve** | Dictar prompts, mensajes de commit, issues, respuestas de chat y notas en OpenCode, terminales, editores, navegadores y cualquier app con campo de texto. |
| **Cómo usarlo** | Instala con `install.ps1`, con el `.exe` de Releases o con `pipx install justsayit`; ejecuta `justsayit setup` una vez; después pulsa `Ctrl+Alt+D`, habla, haz una pausa y pulsa Enter. Opcional: `justsayit widget` añade un botón flotante para hacer clic y dictar. |

## Novedades

- **0.4.4** — escribe el comando en minúsculas: `justsayit setup`, `justsayit run`, `justsayit widget`. La forma con mayúsculas `JustSayIt` sigue funcionando.
- **0.4.3** — `justsayit setup` ahora pregunta el **atajo para empezar a grabar** con una lista de opciones (`Ctrl+Alt+D` por defecto, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) y lo muestra al terminar. También puedes pasar `--hotkey "ctrl+alt+space"`.
- **0.4.2** — el setup siempre empieza en inglés hasta que eliges el idioma de la interfaz.

Consulta el [CHANGELOG.md](CHANGELOG.md) para ver todas las versiones.

## Qué hace

Pulsa un atajo (o haz clic en el widget flotante), habla, y el texto aparece en el prompt. Un **detector de actividad de voz (VAD)** detiene la grabación cuando haces una pausa, **Whisper** transcribe localmente (el audio nunca sale de tu máquina) y el texto se pega en el campo enfocado con `Ctrl+V` — listo para revisar y enviar.

`Ctrl+Alt+D` → habla → pausa → texto en el prompt — o haz clic en el widget 🎙 flotante, que graba y pega con `Ctrl+V` en la ventana que estaba activa antes del clic.

- 🔒 **100 % local** — el audio nunca sale de tu ordenador. Solo el modelo se descarga una vez.
- ⚡ **Sin botón de parar** — el VAD detiene la grabación al detectar silencio.
- 🎙 **Widget flotante opcional** — haz clic para grabar; al terminar devuelve el foco a la ventana anterior y pega con `Ctrl+V`.
- 🌍 **Interfaz traducida** — inglés por defecto, con Português (Brasil), Español, Français y Deutsch; el setup elige el modelo Whisper adecuado para tu idioma.
- 🧠 **Vocabulario de tu proyecto** — `initial_prompt` enseña nombres como `OpenCode`, `commit`, `deploy`.
- ⌨️ **Modo CLI opcional de OpenCode** — envía la transcripción con `opencode run "<texto>"`.

## Para quién es

- **Usuarios de OpenCode y de agentes de código con IA** — OpenCode no tiene entrada de voz: los adjuntos de audio nunca llegan al modelo y no hay botón de micrófono. JustSayIt lo resuelve a nivel del sistema operativo, así que funciona en OpenCode, terminales, editores y navegadores.
- **Desarrolladores que viven en la terminal** — dicta mensajes de commit, descripciones de PR, informes de issues y prompts sin soltar el teclado.
- **Quien escribe todo el día** — atención al cliente, redactores y quienes toman notas pueden usarlo en cualquier app con campo de texto, con un paso de revisión antes de enviar.
- **Quien prefiere hablar a escribir** — menos pulsaciones y menos esfuerzo en la muñeca.
- **Quien se preocupa por la privacidad** — sin cuenta, sin clave de API, sin nube: el modelo se ejecuta en tu PC y el audio nunca se sube.

## Inicio rápido

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # instala, ejecuta justsayit setup, añade el comando al PATH y activa el inicio automático
```

1. Responde a las cuatro preguntas del setup: **idioma de la interfaz**, **idioma del dictado**, **atajo** y **calidad del modelo**.
2. Abre OpenCode (o cualquier app con campo de texto) y haz clic donde debe ir el texto.
3. Pulsa `Ctrl+Alt+D`, habla, haz una pausa de ~1 segundo — revisa el texto y pulsa Enter.

> ¿Prefieres un solo archivo? Descarga `JustSayIt-windows-x64.zip` desde [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extráelo y ejecuta `.\JustSayIt.exe setup`, luego `.\JustSayIt.exe run`. ¿Prefieres pip? `pipx install justsayit`.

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

El script crea un entorno aislado en `%LOCALAPPDATA%\justsayit`, instala el paquete, ejecuta **`justsayit setup`** (idioma de la interfaz, idioma del dictado, atajo y modelo Whisper), añade el comando `justsayit` al PATH y configura el inicio automático con Windows (atajo por defecto: `Ctrl+Alt+D`).

También puedes ejecutarlo directamente desde GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Opciones del instalador: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Opción 2 — ejecutable

Descarga `JustSayIt-windows-x64.zip` desde [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extráelo y ejecuta:

```powershell
.\JustSayIt.exe setup    # elige el idioma, el atajo y descarga el modelo adecuado
.\JustSayIt.exe run
```

### Opción 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup e idiomas

`justsayit setup` es un asistente corto en la CLI (también lo ejecuta `install.ps1`):

1. **Idioma de la interfaz** — English, Português (Brasil), Español, Français o Deutsch.
2. **Idioma del dictado** — el idioma que vas a hablar de verdad.
3. **Atajo para empezar a grabar** — elígelo de la lista (`Ctrl+Alt+D` por defecto) para que no choque con los atajos de tu editor, terminal o navegador.
4. **Calidad del modelo** — rápido (`tiny`), equilibrado (`small`) o preciso (`medium`).

El idioma del dictado decide qué modelo Whisper se descarga, porque Whisper tiene modelos **solo inglés** (`.en`) más rápidos y precisos, además de los multilingües:

| Idioma del dictado | Rápido | Equilibrado | Preciso |
| --- | --- | --- | --- |
| Inglés (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Cualquier otro / automático | `tiny` | `small` | `medium` |

Whisper transcribe cualquiera de los idiomas ofrecidos (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) con los modelos multilingües. La elección se guarda en `config.json` (`ui_language`, `language`, `model`, `hotkey`) y el modelo se descarga una sola vez.

Vuelve a ejecutarlo cuando cambies de idioma o pasa opciones en scripts:

```powershell
justsayit setup                                   # interactivo
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # acepta los valores por defecto actuales
justsayit setup --language pt --no-download       # solo guarda los ajustes
```

Para traducir una sola ejecución sin tocar el config: `justsayit --ui-language pt_BR doctor` o `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Uso

```powershell
justsayit run          # queda en segundo plano esperando el atajo (Ctrl+Alt+D)
justsayit widget       # abre el widget flotante (clic para grabar y pegar)
justsayit once         # graba una frase, transcribe, pega y sale
justsayit setup        # elige idioma de interfaz/dictado, atajo y modelo Whisper
justsayit devices      # lista micrófonos (para definir "device" en el config)
justsayit doctor       # comprueba dependencias, micrófono, modelo, widget y atajo
justsayit config --open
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

Como el clic quita el foco a la terminal, JustSayIt vigila la última ventana en primer plano que no sea suya, llama a `SetForegroundWindow` para devolver el foco y solo entonces envía `Ctrl+V`.

Para abrirlo junto con `justsayit run` (incluso en el inicio automático):

```powershell
justsayit config --set widget=true
# o, solo una vez:
justsayit run --widget
```

> El widget usa el Tkinter que viene con Python en Windows. En instalaciones mínimas sin Tk, usa solo el atajo global (`justsayit doctor` te avisa).

### Con OpenCode

1. `justsayit run` (o el inicio automático de Windows) y, si quieres, `justsayit widget`.
2. Abre OpenCode y haz clic en el prompt.
3. `Ctrl+Alt+D` (o clic en el widget), habla, espera el texto.
4. Revisa y pulsa Enter.

OpenCode usa `Ctrl+V` para pegar (`prompt.paste`), así que el texto entra como un pegado normal. Si tu terminal no lo acepta, usa `"paste_mode": "shift+insert"` o `"type"`.

### Enviar directamente por CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\path\\to\\your\\project"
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
| `widget` | `false` | Abre el widget flotante junto con `justsayit run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` para solo inglés) |
| `language` | `en` | Idioma del dictado (`auto` detecta; ver `justsayit setup`) |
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
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## Cómo funciona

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

`tests/test_readme.py` mantiene la documentación sincronizada: cada traducción enlaza todas las demás, conserva los mismos títulos, el mismo encabezado (logo y badges) y los mismos comandos que el README en inglés.

## Traducciones

- **Interfaz**: crea `src/justsayit/locales/<codigo>.py` con las mismas claves que `en.py`, regístralo en `locales/__init__.py` e `i18n.py`. `pytest` comprueba que todos los catálogos tienen las mismas claves y marcadores que el inglés.
- **READMEs**: el `README.md` en inglés es la fuente; las traducciones están en `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` y `README.ko.md`. Copia `README.md`, tradúcelo, añade el idioma a la lista de la parte superior de todos los README y ejecuta `pytest` (`tests/test_readme.py` comprueba estructura, enlaces y comandos).
- **Instalador (`install.ps1`)**: solo en inglés, como en la mayoría de instaladores open source para Windows.

## Solución de problemas

| Síntoma | Causa probable / solución |
| --- | --- |
| No pega en OpenCode | Cursor fuera del prompt, o terminal sin `Ctrl+V`: usa `shift+insert`/`type`. Si OpenCode corre como administrador, JustSayIt también debe. |
| El widget pega en otro sitio | El foco vuelve a la última ventana activa antes del clic; si se cerró o minimizó, el texto cae en la ventana actual. |
| El widget no abre | Falta Tkinter en Python (`justsayit doctor` avisa); usa el atajo global o reinstala Python con Tcl/Tk. |
| No oye nada | `justsayit devices` y define `device`; prueba `vad_aggressiveness: 1`. |
| Corta la frase a medias | Aumenta `silence_ms` (p. ej. 1500). |
| Falla palabras | Usa `model: medium` y añade términos a `initial_prompt`. |
| Dictado en español con resultados raros | Puede ser un modelo solo inglés: ejecuta `justsayit setup` (o `justsayit doctor` para ver el aviso). |
| El atajo no funciona | Otra app usa `Ctrl+Alt+D`; cambia a `ctrl+shift+d` o `f9` con `justsayit config --set hotkey=ctrl+shift+d`. |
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
