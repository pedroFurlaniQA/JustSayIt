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

> **just say it** /dʒʌst seɪ ɪt/ *(inglés: "solo dilo")*: deja el teclado — pulsa un atajo, di lo que quieres, haz una pausa y el texto está donde estabas escribiendo.

**¿Quieres dejar de escribir — en el chat, el correo, las notas, los documentos, la terminal o cualquier campo del navegador — sin que tu voz salga de tu PC?**

`JustSayIt` es una herramienta de dictado por voz local para Windows. Graba mientras hablas, se detiene solo cuando haces una pausa, transcribe con Whisper en tu propio ordenador y pega el texto en el campo enfocado — listo para revisar y enviar. Responde a tres preguntas:

| Pregunta | Respuesta |
|---|---|
| **Qué hace** | Escucha por el micrófono, detecta el final de la voz (VAD), transcribe localmente con Whisper y pega el texto con `Ctrl+V` (o lo envía por un comando CLI). El audio nunca sale de tu máquina. |
| **Para qué sirve** | Dictar mensajes, correos, notas, documentos, prompts y mensajes de commit en cualquier app con campo de texto — habla en vez de escribir. |
| **Cómo usarlo** | Instala con `install.ps1`, con el `.exe` de Releases o con `pipx install justsayit`; ejecuta `justsayit setup` una vez; después pulsa `Ctrl+Alt+D`, habla y haz una pausa. Opcional: `justsayit widget` añade un botón flotante que graba y abre una caja de cristal para editar el texto antes de copiar o pegar. |

## Novedades

- **0.5.0** — el widget flotante ahora usa **Qt (PySide6)** con una superficie **liquid glass** real: captura el escritorio detrás de él, lo desenfoca y refracta, y la forma de onda y el brillo siguen los niveles reales del micrófono y el cursor. Ajusta el aspecto en la nueva sección `glass` de `config.json`; la caja de revisión también recibió un pulido visual.
- **0.4.5** — el widget ahora abre una **caja de revisión de vidrio líquido** con la transcripción para que la edites antes de **Copiar** o **Pegar**. Con el widget desactivado, el dictado sigue pegando automáticamente como antes. El proyecto ahora es totalmente genérico: habla en vez de escribir, en cualquier app.
- **0.4.4** — escribe el comando en minúsculas: `justsayit setup`, `justsayit run`, `justsayit widget`. La forma con mayúsculas `JustSayIt` sigue funcionando.
- **0.4.3** — `justsayit setup` ahora pregunta el **atajo para empezar a grabar** con una lista de opciones (`Ctrl+Alt+D` por defecto, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) y lo muestra al terminar. También puedes pasar `--hotkey "ctrl+alt+space"`.
- **0.4.2** — el setup siempre empieza en inglés hasta que eliges el idioma de la interfaz.

Consulta el [CHANGELOG.md](CHANGELOG.md) para ver todas las versiones.

## Qué hace

Pulsa un atajo (o haz clic en el widget flotante), habla, y el texto aparece donde estabas escribiendo. Un **detector de actividad de voz (VAD)** detiene la grabación cuando haces una pausa y **Whisper** transcribe localmente (el audio nunca sale de tu máquina). Con el widget desactivado, el texto se pega en el campo enfocado con `Ctrl+V` — listo para revisar y enviar; con el widget activado, se abre una caja de revisión de cristal para que lo edites antes.

`Ctrl+Alt+D` → habla → pausa → texto en el campo enfocado — o haz clic en el widget 🎙 flotante, que graba y luego muestra la transcripción en una caja editable de vidrio líquido.

- 🔒 **100 % local** — el audio nunca sale de tu ordenador. Solo el modelo se descarga una vez.
- ⚡ **Sin botón de parar** — el VAD detiene la grabación al detectar silencio.
- 🎙 **Widget flotante con vista previa editable** — haz clic para grabar; al terminar, una caja de vidrio líquido te deja corregir el texto y luego **Copiar** o **Pegar** en la ventana que estaba activa antes del clic.
- 🌍 **Interfaz traducida** — inglés por defecto, con Português (Brasil), Español, Français y Deutsch; el setup elige el modelo Whisper adecuado para tu idioma.
- 🧠 **Ayuda de vocabulario** — `initial_prompt` ayuda a Whisper con nombres y términos que usas siempre (por defecto es una frase neutra del día a día).
- ⌨️ **Modo CLI opcional** — envía la transcripción a cualquier comando con `run_command` y `run_cwd`.

## Para quién es

- **Quien prefiere hablar a escribir** — chat, correo, notas, documentos, búsquedas y formularios: JustSayIt funciona a nivel del sistema operativo, así que funciona en cualquier app con campo de texto (navegador, chat, ofimática, editor, terminal).
- **Desarrolladores que viven en la terminal** — dicta mensajes de commit, descripciones de PR, informes de issues y prompts sin soltar el teclado.
- **Equipos de soporte, ventas y oficina** — responde a clientes y escribe informes hablando, con un paso de revisión antes de enviar.
- **Personas con molestias en la muñeca o LER** — menos pulsaciones y menos escritura.
- **Quien se preocupa por la privacidad** — sin cuenta, sin clave de API, sin nube: el modelo se ejecuta en tu PC y el audio nunca se sube.

## Inicio rápido

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # instala, ejecuta justsayit setup, añade el comando al PATH y activa el inicio automático
```

1. Responde a las cuatro preguntas del setup: **idioma de la interfaz**, **idioma del dictado**, **atajo** y **calidad del modelo**.
2. Abre cualquier app con campo de texto (chat, correo, notas, documento, editor, terminal) y haz clic donde debe ir el texto.
3. Con el widget desactivado: pulsa `Ctrl+Alt+D`, habla, haz una pausa de ~1 segundo — revisa el texto y pulsa Enter. Con el widget activado: pulsa el atajo o haz clic en el micrófono, edita el texto en la caja de revisión y elige **Copiar** o **Pegar**.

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

El widget es una tarjeta de vidrio líquido siempre visible, renderizada con Qt (PySide6): captura el escritorio detrás de ella, lo desenfoca y refracta, y reacciona al cursor y a los niveles reales del micrófono:

| Estado | Aspecto | Título |
| --- | --- | --- |
| Listo | píldora de vidrio azul, botón de micrófono brillante | `Listo` + pista del atajo |
| Grabando | vidrio rojizo, halo rosa y barras de onda | `Escuchando…` |
| Transcribiendo | vidrio ámbar, barras ámbar | `Transcribiendo…` |
| Nada detectado | destello gris pizarra | `Nada detectado` |
| Revisión | caja de vidrio expandida con texto editable y botones | `Revisar y copiar` |

El escritorio detrás de la tarjeta se captura solo en el área del widget (con limitación de frecuencia) y se desenfoca ahí mismo; en sistemas que no son Windows o cuando la captura no está disponible se usa un degradado de vidrio procedural. En Windows 10 2004+ el widget se excluye de la captura para que el vidrio nunca tome su propia imagen. El idioma de la interfaz elegido se usa en todas las etiquetas.

- **Haz clic en el micrófono** para empezar a grabar; otro clic (o silencio) para terminar.
- Cuando la transcripción está lista, el widget se expande en la **caja de revisión**: edita el texto libremente y luego:
  - **Copiar** — pone el texto editado en el portapapeles y muestra `¡Copiado!` (la caja sigue abierta).
  - **Pegar** — copia el texto editado, cierra la caja, devuelve el foco a la ventana que estaba activa antes del clic y envía `Ctrl+V`.
  - **Grabar de nuevo** — descarta el borrador y empieza una nueva grabación.
  - **×** o `Esc` — cierra la caja sin copiar.
- **Arrastra** la píldora de vidrio o el encabezado de la caja de revisión para moverla; la posición se guarda en `%LOCALAPPDATA%\justsayit\widget.json`.
- **Clic derecho**: grabar/parar, abrir `config.json`, cerrar el widget.

Como el clic quita el foco a la app que estabas usando, JustSayIt vigila la última ventana en primer plano que no sea suya, llama a `SetForegroundWindow` para devolver el foco y solo entonces envía `Ctrl+V`.

Con el widget **desactivado** (por defecto) nada cambia: el atajo graba, se detiene con el silencio y pega al momento.

Para abrirlo junto con `justsayit run` (incluso en el inicio automático):

```powershell
justsayit config --set widget=true
# o, solo una vez:
justsayit run --widget
```

> El widget usa Qt (PySide6), instalado como dependencia normal de `justsayit`. Si Qt no puede iniciarse (`justsayit doctor` te avisa), usa solo el atajo global.

### En cualquier app

1. `justsayit run` (o el inicio automático de Windows) y, si quieres, `justsayit widget`.
2. Abre cualquier app con campo de texto — chat, correo, notas, documento, editor, navegador, terminal — y haz clic donde debe ir el texto.
3. Con el widget desactivado: pulsa `Ctrl+Alt+D`, habla, espera el texto.
4. Con el widget activado: pulsa `Ctrl+Alt+D` o haz clic en el micrófono, edita el texto en la caja de revisión y elige **Copiar** o **Pegar**.
5. Revisa y envía.

La mayoría de las apps acepta `Ctrl+V` para pegar. Si alguna app o terminal no lo acepta, usa `"paste_mode": "shift+insert"` o `"type"`. En Windows, si la app de destino se ejecuta como administrador, JustSayIt también debe hacerlo.

### Enviar directamente por CLI

```json
{
  "run_command": "python C:\\path\\to\\my_script.py",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Cada dictado añade el texto como último argumento de ese comando en esa carpeta — úsalo para tu propio script de notas, una app de tareas o cualquier CLI.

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
| `initial_prompt` | frase neutra del día a día | Vocabulario que ayuda a Whisper con nombres y términos que usas siempre |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` o `type` |
| `beep` | `true` | Pitidos de respuesta |
| `run_command` / `run_cwd` | `null` | Enviar por un comando CLI (texto añadido como último argumento) |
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
                                                     │ or any CLI command         │
                                                     └────────────────────────────┘
```

| Módulo | Responsabilidad |
| --- | --- |
| `src/justsayit/audio.py` | Captura, VAD WebRTC (con reserva por energía), recorte de silencio |
| `src/justsayit/asr.py` | Carga del modelo y transcripción |
| `src/justsayit/app.py` | Estado del dictado (inactivo/grabando/transcribiendo) y gancho de vista previa |
| `src/justsayit/setup.py` | Reglas idioma → modelo Whisper y el asistente `setup` |
| `src/justsayit/i18n.py` + `locales/` | Mensajes traducibles de la interfaz (inglés como reserva) |
| `src/justsayit/output.py` | Pegado, escritura, pitidos y envío por CLI |
| `src/justsayit/focus.py` | Recordar la última ventana externa y devolver el foco antes de `Ctrl+V` |
| `src/justsayit/widget.py` + `qt_widget.py` | Entrada del widget flotante e interfaz Qt: clic/arrastrar/menú, caja de revisión con texto editable, Copiar/Pegar |
| `src/justsayit/material_engine.py` + `glass_config.py` + `backdrop.py` | Renderizador de vidrio líquido: fondo real de la pantalla, desenfoque/refracción y ajustes del material |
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
| No pega en la app enfocada | Cursor fuera del campo de texto, o app/terminal sin `Ctrl+V`: usa `shift+insert`/`type`. Si la app de destino corre como administrador, JustSayIt también debe. |
| El widget pega en otro sitio | El foco vuelve a la última ventana activa antes del clic; si se cerró o minimizó, el texto cae en la ventana actual. Con el widget activado, revisa el texto en la caja de revisión antes de pulsar Pegar. |
| La transcripción tiene errores | Con el widget activado, edítala en la caja de revisión antes de Copiar/Pegar. Si no, usa un modelo mayor o añade términos a `initial_prompt`. |
| El widget no abre | Qt (PySide6) no pudo iniciarse (`justsayit doctor` avisa); reinstala la app o ejecuta `pip install PySide6`, o usa el atajo global. |
| No oye nada | `justsayit devices` y define `device`; prueba `vad_aggressiveness: 1`. |
| Corta la frase a medias | Aumenta `silence_ms` (p. ej. 1500). |
| Falla palabras | Usa `model: medium` y añade términos a `initial_prompt`. |
| Dictado en español con resultados raros | Puede ser un modelo solo inglés: ejecuta `justsayit setup` (o `justsayit doctor` para ver el aviso). |
| El atajo no funciona | Otra app usa `Ctrl+Alt+D`; cambia a `ctrl+shift+d` o `f9` con `justsayit config --set hotkey=ctrl+shift+d`. |
| La primera ejecución tarda | Es la descarga única del modelo Whisper. |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Widget flotante clicable, con estados por color y restauración de foco antes de `Ctrl+V`
- [x] Caja de revisión de vidrio líquido en el widget: editar la transcripción y luego Copiar o Pegar (con el widget desactivado sigue pegando solo)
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
