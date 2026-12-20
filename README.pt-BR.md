<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-dark.svg">
    <img alt="JustSayIt: local voice dictation. Speak, pause, paste." src="https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/docs/assets/logo-light.svg" width="760">
  </picture>
</p>

<!-- languages:start -->
<p align="center">
  <a href="README.md">English</a> |
  <b>Português</b> |
  <a href="README.es.md">Español</a> |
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
  <a href="#novidades">Novidades</a> ·
  <a href="#o-que-faz">O que faz</a> ·
  <a href="#para-quem-é">Para quem é</a> ·
  <a href="#início-rápido">Início rápido</a> ·
  <a href="#instalação">Instalação</a> ·
  <a href="#setup-e-idiomas">Idiomas</a> ·
  <a href="#uso">Uso</a> ·
  <a href="#configuração">Configuração</a> ·
  <a href="#como-funciona">Como funciona</a> ·
  <a href="#solução-de-problemas">Solução de problemas</a> ·
  <a href="#roadmap">Roadmap</a>
</p>

> Esta é uma tradução do [README em inglês](README.md). Se houver diferenças entre as versões, a versão em inglês prevalece.

---

> **just say it** /dʒʌst seɪ ɪt/ *(inglês: "é só dizer")*: deixe o teclado de lado — aperte um atalho, diga o que quer, faça uma pausa, e o texto está no prompt.

**Quer ditar no [OpenCode](https://opencode.ai), no terminal, no editor ou em qualquer campo do navegador — sem que sua voz saia do seu PC?**

O `JustSayIt` é uma ferramenta de ditado por voz local para Windows. Ele grava enquanto você fala, para sozinho quando você faz uma pausa, transcreve com Whisper no seu próprio computador e cola o texto no campo em foco — pronto para revisar e enviar. Ele responde a três perguntas:

| Pergunta | Resposta |
|---|---|
| **O que faz** | Ouve pelo microfone, detecta o fim da fala (VAD), transcreve localmente com Whisper e cola o texto com `Ctrl+V` (ou envia com `opencode run`). O áudio nunca sai da sua máquina. |
| **Para que serve** | Ditar prompts, mensagens de commit, issues, respostas de chat e anotações no OpenCode, no terminal, em editores, navegadores e qualquer app com campo de texto. |
| **Como usar** | Instale com `install.ps1`, com o `.exe` das Releases ou com `pipx install justsayit`; rode `justsayit setup` uma vez; depois aperte `Ctrl+Alt+D`, fale, faça uma pausa e dê Enter. Opcional: `justsayit widget` adiciona um botão flutuante de clicar e ditar. |

## Novidades

- **0.4.4** — digite o comando em minúsculas: `justsayit setup`, `justsayit run`, `justsayit widget`. A forma com maiúsculas `JustSayIt` continua funcionando.
- **0.4.3** — o `justsayit setup` agora pergunta o **atalho para começar a gravar** com uma lista de opções (`Ctrl+Alt+D` padrão, `Ctrl+Alt+Space`, `Ctrl+Alt+J`, `Ctrl+Alt+K`, `Ctrl+Alt+U`, `Ctrl+Alt+X`) e mostra o atalho ao terminar. Também dá para passar `--hotkey "ctrl+alt+space"`.
- **0.4.2** — o setup sempre começa em inglês até você escolher o idioma da interface.

Veja o [CHANGELOG.md](CHANGELOG.md) para todas as versões.

## O que faz

Aperte um atalho (ou clique no widget flutuante), fale, e o texto aparece no prompt. Um **detector de atividade de voz (VAD)** encerra a gravação quando você faz uma pausa, o **Whisper** transcreve localmente (o áudio nunca sai da sua máquina) e o texto é colado no campo em foco com `Ctrl+V` — pronto para revisar e enviar.

`Ctrl+Alt+D` → fale → pause → texto no prompt — ou clique no widget 🎙 flutuante, que grava e cola com `Ctrl+V` na janela que estava ativa antes do clique.

- 🔒 **100% local** — o áudio nunca sai do seu computador. Só o modelo é baixado uma vez.
- ⚡ **Sem botão de parar** — o VAD encerra a gravação no silêncio.
- 🎙 **Widget flutuante opcional** — clique para gravar; ao terminar, ele devolve o foco à janela anterior e cola com `Ctrl+V`.
- 🌍 **Interface traduzida** — inglês por padrão, com Português (Brasil), Español, Français e Deutsch; o setup escolhe o modelo Whisper certo para o seu idioma.
- 🧠 **Vocabulário do seu projeto** — `initial_prompt` ensina nomes como `OpenCode`, `commit`, `deploy`.
- ⌨️ **Modo CLI opcional do OpenCode** — envie a transcrição com `opencode run "<texto>"`.

## Para quem é

- **Usuários do OpenCode e de agentes de código com IA** — o OpenCode não tem entrada de voz: anexos de áudio nunca chegam ao modelo e não há botão de microfone. O JustSayIt resolve isso no nível do sistema operacional, então funciona no OpenCode, no terminal, no editor e no navegador.
- **Desenvolvedores que vivem no terminal** — dite mensagens de commit, descrições de PR, relatos de issue e prompts sem tirar a mão do teclado.
- **Quem digita o dia inteiro** — atendentes, redatores e quem toma notas podem usar em qualquer app com campo de texto, com uma etapa de revisão antes de enviar.
- **Quem prefere falar a digitar** — menos teclas e menos esforço no pulso.
- **Quem se preocupa com privacidade** — sem conta, sem chave de API, sem nuvem: o modelo roda no seu PC e o áudio nunca é enviado.

## Início rápido

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1   # instala, roda o justsayit setup, adiciona o comando ao PATH e ativa o autostart
```

1. Responda às quatro perguntas do setup: **idioma da interface**, **idioma do ditado**, **atalho** e **qualidade do modelo**.
2. Abra o OpenCode (ou qualquer app com campo de texto) e clique onde o texto deve entrar.
3. Aperte `Ctrl+Alt+D`, fale, faça uma pausa de ~1 segundo — revise o texto e dê Enter.

> Prefere um arquivo só? Baixe `JustSayIt-windows-x64.zip` nas [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extraia e rode `.\JustSayIt.exe setup`, depois `.\JustSayIt.exe run`. Prefere pip? `pipx install justsayit`.

## Requisitos

- Windows 10/11
- Python 3.10+ (o instalador instala via `winget` se necessário)
- ~75 MB a ~1,5 GB de espaço livre, dependendo do modelo Whisper escolhido

> Linux e macOS: o núcleo (VAD e Whisper) é portável, mas atalho global, bipes e instalador são focados em Windows. Contribuições são bem-vindas.

## Instalação

### Opção 1 — instalador (recomendado)

```powershell
git clone https://github.com/pedroFurlaniQA/JustSayIt.git
cd JustSayIt
powershell -ExecutionPolicy Bypass -File install.ps1
```

O script cria um ambiente isolado em `%LOCALAPPDATA%\justsayit`, instala o pacote, roda o **`justsayit setup`** (idioma da interface, idioma do ditado, atalho e modelo Whisper), adiciona o comando `justsayit` ao PATH e configura o início automático com o Windows (atalho padrão: `Ctrl+Alt+D`).

Também dá para rodar direto do GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Opções do instalador: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Opção 2 — executável

Baixe `JustSayIt-windows-x64.zip` em [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extraia e rode:

```powershell
.\JustSayIt.exe setup    # escolha o idioma, o atalho e baixe o modelo certo
.\JustSayIt.exe run
```

### Opção 3 — pipx / pip

```powershell
pipx install justsayit
justsayit setup
justsayit run
```

## Setup e idiomas

O `justsayit setup` é um assistente curto no terminal (também chamado pelo `install.ps1`):

1. **Idioma da interface** — English, Português (Brasil), Español, Français ou Deutsch.
2. **Idioma do ditado** — o idioma que você vai realmente falar.
3. **Atalho para começar a gravar** — escolha na lista (`Ctrl+Alt+D` por padrão) para não brigar com os atalhos do seu editor, terminal ou navegador.
4. **Qualidade do modelo** — rápido (`tiny`), equilibrado (`small`) ou preciso (`medium`).

O idioma do ditado define qual modelo Whisper é baixado, porque o Whisper tem modelos **só para inglês** (`.en`) mais rápidos e precisos, além dos multilíngues:

| Idioma do ditado | Rápido | Equilibrado | Preciso |
| --- | --- | --- | --- |
| Inglês (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Qualquer outro / automático | `tiny` | `small` | `medium` |

O Whisper transcreve qualquer um dos idiomas oferecidos (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) com os modelos multilíngues. As escolhas vão para o `config.json` (`ui_language`, `language`, `model`, `hotkey`) e o modelo é baixado uma única vez.

Rode de novo quando trocar de idioma, ou use flags em scripts:

```powershell
justsayit setup                                   # interativo
justsayit setup --ui-language pt_BR --language pt --quality accurate
justsayit setup --language pt --hotkey "ctrl+alt+space"
justsayit setup --language en --quality fast      # tiny.en
justsayit setup --yes                             # aceita os padrões atuais
justsayit setup --language pt --no-download       # só salva as configurações
```

Para traduzir só uma execução sem mexer no config: `justsayit --ui-language pt_BR doctor` ou `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Uso

```powershell
justsayit run          # fica em segundo plano esperando o atalho (Ctrl+Alt+D)
justsayit widget       # abre o widget flutuante (clique para gravar e colar)
justsayit once         # grava uma fala, transcreve, cola e sai
justsayit setup        # escolhe idioma da interface/ditado, atalho e modelo Whisper
justsayit devices      # lista microfones (para definir "device" no config)
justsayit doctor       # checa dependências, microfone, modelo, widget e atalho
justsayit config --open
```

Durante a gravação:

| Ação | O que acontece |
| --- | --- |
| Falar e pausar ~1 s | Para e transcreve automaticamente |
| Apertar o atalho de novo (ou clicar no widget) | Encerra a gravação na hora |
| Ficar 6 s sem falar | Cancela sem colar nada |
| Bip agudo / grave / dois graves | Começou / transcrevendo / nada detectado |

### Widget flutuante (opcional)

O widget é uma bolinha flutuante sempre visível, desenhada com Tkinter (sem imagens externas nem dependências novas):

| Estado | Cor | Legenda |
| --- | --- | --- |
| Pronto | azul | — |
| Gravando | vermelho | `gravando...` |
| Transcrevendo | laranja | `transcrevendo...` |
| Nada detectado | cinza | `nada detectado` |

As legendas e o menu seguem o idioma da interface que você escolheu.

- **Clique** para começar a gravar; clique de novo (ou faça silêncio) para encerrar. Ao terminar, o texto é colado com `Ctrl+V` na janela que estava ativa antes do clique.
- **Arraste** para mover; a posição fica salva em `%LOCALAPPDATA%\justsayit\widget.json`.
- **Botão direito**: gravar/parar, abrir `config.json`, sair do widget.

Como funciona o foco: clicar no widget tira o foco do terminal. O JustSayIt monitora a janela em primeiro plano (ignorando as próprias janelas) e, antes de colar, chama `SetForegroundWindow` para devolver o foco ao OpenCode/editor/navegador e só então envia o `Ctrl+V`.

Para abrir junto com o `justsayit run` (inclusive no início automático):

```powershell
justsayit config --set widget=true
# ou, uma vez só:
justsayit run --widget
```

> O widget usa o Tkinter que já vem com o Python do Windows. Em instalações mínimas sem Tk, use só o atalho global (o `justsayit doctor` avisa).

### Com o OpenCode

1. `justsayit run` (ou o início automático do Windows) e, se quiser, `justsayit widget`.
2. Abra o OpenCode e clique no prompt.
3. `Ctrl+Alt+D` (ou clique no widget), fale, espere o texto aparecer.
4. Revise e dê Enter.

O OpenCode usa `Ctrl+V` para colar (`prompt.paste`), então o texto entra como uma colagem normal. Se o seu terminal não aceitar, use `"paste_mode": "shift+insert"` ou `"type"`.

### Enviar direto por CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\path\\to\\your\\project"
}
```

Cada ditado vira uma chamada `opencode run "<texto>"` na pasta indicada.

## Configuração

Arquivo: `%APPDATA%\justsayit\config.json` (criado no primeiro uso).

| Chave | Padrão | Descrição |
| --- | --- | --- |
| `ui_language` | `en` | Idioma da interface: `en`, `pt_BR`, `es`, `fr`, `de` ou `auto` (sistema) |
| `hotkey` | `ctrl+alt+d` | Atalho global (sintaxe da lib `keyboard`) |
| `suppress_hotkey` | `true` | Não deixa o atalho chegar no app em foco |
| `widget` | `false` | Abre o widget flutuante junto com o `justsayit run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` para só inglês) |
| `language` | `en` | Idioma do ditado (`auto` detecta; veja `justsayit setup`) |
| `device` | `null` | Microfone (número ou nome) |
| `vad` | `webrtc` | `webrtc` ou `energy` (reserva) |
| `vad_aggressiveness` | `2` | 0–3; aumente em ambiente ruidoso |
| `silence_ms` | `1000` | Silêncio que encerra a fala |
| `start_timeout_s` | `6` | Tempo esperando você começar a falar |
| `max_record_s` | `120` | Duração máxima de uma gravação |
| `initial_prompt` | termos técnicos | Vocabulário que ajuda o Whisper |
| `paste_mode` | `ctrl+v` | `ctrl+v`, `shift+insert` ou `type` |
| `beep` | `true` | Bipes de feedback |
| `run_command` / `run_cwd` | `null` | Enviar por CLI em vez de colar |
| `compute_type` | `int8` | `int8` (CPU), `float16`/`int8_float16` (GPU) |

Definir pela linha de comando:

```powershell
justsayit config --set model=medium --set hotkey="ctrl+shift+d"
```

## Como funciona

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

| Módulo | Responsabilidade |
| --- | --- |
| `src/justsayit/audio.py` | Captura, VAD WebRTC (com reserva por energia), corte de silêncio |
| `src/justsayit/asr.py` | Carregamento do modelo e transcrição |
| `src/justsayit/app.py` | Estado do ditado (ocioso/gravando/transcrevendo) e alternância |
| `src/justsayit/setup.py` | Regras idioma → modelo Whisper e o assistente `setup` |
| `src/justsayit/i18n.py` + `locales/` | Mensagens traduzíveis da interface (inglês como reserva) |
| `src/justsayit/output.py` | Colagem, digitação, bipes e envio por CLI |
| `src/justsayit/focus.py` | Lembrar a última janela externa e devolver o foco antes do `Ctrl+V` |
| `src/justsayit/widget.py` | Widget flutuante em Tkinter (clique, arrastar, menu, estados por cor) |
| `src/justsayit/cli.py` | `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor`, `setup` |

## Desenvolvimento

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
powershell -ExecutionPolicy Bypass -File build.ps1   # gera o .exe
```

O `tests/test_readme.py` mantém a documentação em sincronia: toda tradução linka todas as outras, mantém os mesmos títulos, o mesmo cabeçalho (logo e badges) e os mesmos comandos do README em inglês.

## Traduções

- **Interface**: crie `src/justsayit/locales/<codigo>.py` com as mesmas chaves de `en.py`, registre em `locales/__init__.py` e `i18n.py`. O `pytest` garante que todo catálogo tem as mesmas chaves e marcadores do inglês.
- **READMEs**: o `README.md` em inglês é a fonte; as traduções ficam em `README.pt-BR.md`, `README.es.md`, `README.fr.md`, `README.de.md`, `README.zh-CN.md`, `README.ja.md` e `README.ko.md`. Copie o `README.md`, traduza, adicione o idioma à lista no topo de todos os READMEs e rode `pytest` (o `tests/test_readme.py` confere estrutura, links e comandos).
- **Instalador (`install.ps1`)**: somente em inglês, como na maioria dos instaladores open source para Windows.

## Solução de problemas

| Sintoma | Causa provável / solução |
| --- | --- |
| Não cola no OpenCode | Cursor fora do prompt, ou terminal sem `Ctrl+V`: use `shift+insert`/`type`. Se o OpenCode roda como administrador, o JustSayIt também precisa. |
| Widget cola no lugar errado | O foco volta para a última janela ativa antes do clique; se ela foi fechada/minimizada, o texto cai na janela atual. |
| Widget não abre | Falta Tkinter no Python (`justsayit doctor` avisa); use o atalho global ou reinstale o Python com Tcl/Tk. |
| Não ouve nada | `justsayit devices` e defina `device`; teste `vad_aggressiveness: 1`. |
| Corta a fala no meio | Aumente `silence_ms` (ex.: 1500). |
| Erra palavras | Use `model: medium` e inclua os termos em `initial_prompt`. |
| Ditado em português com resultados estranhos | Pode ser um modelo só de inglês: rode `justsayit setup` (ou `justsayit doctor` para ver o aviso). |
| Atalho não funciona | Outro app usa `Ctrl+Alt+D`; troque para `ctrl+shift+d` ou `f9` com `justsayit config --set hotkey=ctrl+shift+d`. |
| Primeira execução demora | É o download do modelo Whisper (uma vez só). |

Log: `%LOCALAPPDATA%\justsayit\justsayit.log`.

## Roadmap

- [x] Widget flutuante clicável, com estados por cor e restauração de foco antes do `Ctrl+V`
- [x] Traduções da interface (English, Português, Español, Français, Deutsch) e escolha do modelo Whisper pelo idioma
- [ ] Janela de preferências (microfone, atalho, modelo) sem editar JSON
- [ ] Suporte a push-to-talk (segurar o atalho)
- [ ] Ícone na bandeja com estado (ouvindo / transcrevendo)
- [ ] Empacotamento para Linux/macOS
- [ ] Pós-processamento opcional (pontuação, comandos falados)

## Contribuindo

Leia [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês). Ideias, bugs e PRs são bem-vindos — abra uma issue.

## Licença

[MIT](LICENSE) © Pedro Furlani
