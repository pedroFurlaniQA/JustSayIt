# 🎙️ JustSayIt

**Ditado por voz local para o Windows, feito para o [OpenCode](https://opencode.ai).**

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

Aperte um atalho (ou clique no widget flutuante), fale, e o texto aparece no prompt. O **detector de voz (VAD)** encerra a gravação sozinho quando você faz uma pausa, o **Whisper** transcreve no seu PC (sem enviar áudio para nenhum serviço) e o texto é colado no campo em foco — pronto para revisar e dar Enter.

```
Ctrl+Alt+D  →  "refatora a função de login e roda os testes"  →  texto no prompt do OpenCode
(ou clique no 🎙 flutuante → grava → cola via Ctrl+V na janela que estava ativa)
```

[![CI](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/JustSayIt/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pedroFurlaniQA/JustSayIt)](https://github.com/pedroFurlaniQA/JustSayIt/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6.svg)](#requisitos)

---

## Por que existe

O OpenCode não tem entrada de voz: anexos de áudio não chegam ao modelo e não há botão de microfone. O JustSayIt resolve isso no nível do sistema operacional, então funciona no OpenCode, no terminal, no editor, no navegador — em qualquer campo de texto.

- 🔒 **100% local**: o áudio nunca sai da sua máquina. Só o modelo é baixado uma vez.
- ⚡ **Sem botão de parar**: o VAD detecta o fim da fala e transcreve automaticamente.
- 🎙 **Widget flutuante opcional**: clique no botão para gravar; ao terminar, ele devolve o foco para a janela anterior e cola com `Ctrl+V`.
- 🌍 **Interface traduzida**: inglês por padrão, com Português (Brasil), Español, Français e Deutsch; o setup escolhe o modelo Whisper certo para o seu idioma.
- 🧠 **Vocabulário do seu projeto**: `initial_prompt` ensina nomes como `OpenCode`, `commit`, `deploy`.
- ⌨️ **Integração opcional com o OpenCode**: em vez de colar, pode disparar `opencode run "<texto>"`.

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

O script cria um ambiente isolado em `%LOCALAPPDATA%\justsayit`, instala o pacote, roda o **`JustSayIt setup`** (idioma da interface, idioma do ditado e modelo Whisper), adiciona o comando `JustSayIt` ao PATH e configura o início automático com o Windows (atalho padrão: `Ctrl+Alt+D`).

Também dá para rodar direto do GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/JustSayIt/main/install.ps1 | iex
```

Opções do instalador: `-Hotkey "ctrl+shift+d"`, `-UiLanguage pt_BR`, `-Language pt`, `-Quality fast|balanced|accurate`, `-Model small`, `-Widget`, `-NoDownload`, `-NoSetup`, `-NoAutostart`, `-NoPath`.

### Opção 2 — executável

Baixe `JustSayIt-windows-x64.zip` em [Releases](https://github.com/pedroFurlaniQA/JustSayIt/releases), extraia e rode:

```powershell
.\JustSayIt.exe setup    # escolha o idioma e baixe o modelo certo
.\JustSayIt.exe run
```

### Opção 3 — pipx / pip

```powershell
pipx install justsayit
JustSayIt setup
JustSayIt run
```

## Setup e idiomas

O `JustSayIt setup` é um assistente curto no terminal (também chamado pelo `install.ps1`):

1. **Idioma da interface** — English, Português (Brasil), Español, Français ou Deutsch.
2. **Idioma do ditado** — o idioma que você vai realmente falar.
3. **Qualidade do modelo** — rápido (`tiny`), equilibrado (`small`) ou preciso (`medium`).

O idioma do ditado define qual modelo Whisper é baixado, porque o Whisper tem modelos **só para inglês** (`.en`) mais rápidos e precisos, além dos multilíngues:

| Idioma do ditado | Rápido | Equilibrado | Preciso |
| --- | --- | --- | --- |
| Inglês (`en`) | `tiny.en` | `small.en` | `medium.en` |
| Qualquer outro / automático | `tiny` | `small` | `medium` |

O Whisper transcreve qualquer um dos idiomas oferecidos (`en`, `pt`, `es`, `fr`, `de`, `it`, `ja`, `zh`, `ru`) com os modelos multilíngues. As escolhas vão para o `config.json` (`ui_language`, `language`, `model`) e o modelo é baixado uma única vez.

Rode de novo quando trocar de idioma, ou use flags em scripts:

```powershell
JustSayIt setup                                   # interativo
JustSayIt setup --ui-language pt_BR --language pt --quality accurate
JustSayIt setup --language en --quality fast      # tiny.en
JustSayIt setup --yes                             # aceita os padrões atuais
JustSayIt setup --language pt --no-download       # só salva as configurações
```

Para traduzir só uma execução sem mexer no config: `JustSayIt --ui-language pt_BR doctor` ou `JUSTSAYIT_UI_LANGUAGE=pt_BR`.

## Uso

```powershell
JustSayIt run          # fica em segundo plano esperando o atalho (Ctrl+Alt+D)
JustSayIt widget       # abre o widget flutuante (clique para gravar e colar)
JustSayIt once         # grava uma fala, transcreve, cola e sai
JustSayIt setup        # escolhe idioma da interface/ditado e modelo Whisper
JustSayIt devices      # lista microfones (para definir "device" no config)
JustSayIt doctor       # checa dependências, microfone, modelo, widget e atalho
JustSayIt config --open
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

Para abrir junto com o `JustSayIt run` (inclusive no início automático):

```powershell
JustSayIt config --set widget=true
# ou, uma vez só:
JustSayIt run --widget
```

> O widget usa o Tkinter que já vem com o Python do Windows. Em instalações mínimas sem Tk, use só o atalho global (o `JustSayIt doctor` avisa).

### Com o OpenCode

1. `JustSayIt run` (ou o início automático do Windows) e, se quiser, `JustSayIt widget`.
2. Abra o OpenCode e clique no prompt.
3. `Ctrl+Alt+D` (ou clique no widget), fale, espere o texto aparecer.
4. Revise e dê Enter.

O OpenCode usa `Ctrl+V` para colar (`prompt.paste`), então o texto entra como uma colagem normal. Se o seu terminal não aceitar, use `"paste_mode": "shift+insert"` ou `"type"`.

### Enviar direto por CLI

```json
{
  "run_command": "opencode run",
  "run_cwd": "C:\\caminho\\do\\seu\\projeto"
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
| `widget` | `false` | Abre o widget flutuante junto com o `JustSayIt run` |
| `model` | `small.en` | `tiny`, `base`, `small`, `medium`, `large-v3` (+ `.en` para só inglês) |
| `language` | `en` | Idioma do ditado (`auto` detecta; veja `JustSayIt setup`) |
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
JustSayIt config --set model=medium --set hotkey="ctrl+shift+d"
```

## Como funciona

```
┌──────────────┐   ┌────────────────┐   ┌──────────────┐   ┌──────────────────┐
│ atalho/widget│ → │ captura 16 kHz │ → │ VAD (WebRTC) │ → │ faster-whisper   │
│              │   │ sounddevice    │   │ fala/silêncio│   │ int8 na CPU      │
└──────────────┘   └────────────────┘   └──────────────┘   └────────┬─────────┘
                                                                    ↓
                                               ┌───────────────────────────────┐
                                               │ cola (pyperclip + Ctrl+V) ou  │
                                               │ `opencode run "<texto>"`      │
                                               └───────────────────────────────┘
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

## Traduções

- **Interface**: crie `src/justsayit/locales/<codigo>.py` com as mesmas chaves de `en.py`, registre em `locales/__init__.py` e `i18n.py`. O `pytest` garante que todo catálogo tem as mesmas chaves e marcadores do inglês.
- **Documentação**: copie `README.md` para `README.<codigo>.md`, traduza e adicione o idioma à lista no topo de todos os READMEs.
- **Instalador (`install.ps1`)**: somente em inglês, como na maioria dos instaladores open source para Windows.

## Solução de problemas

| Sintoma | Causa provável / solução |
| --- | --- |
| Não cola no OpenCode | Cursor fora do prompt, ou terminal sem `Ctrl+V`: use `shift+insert`/`type`. Se o OpenCode roda como administrador, o JustSayIt também precisa. |
| Widget cola no lugar errado | O foco volta para a última janela ativa antes do clique; se ela foi fechada/minimizada, o texto cai na janela atual. |
| Widget não abre | Falta Tkinter no Python (`JustSayIt doctor` avisa); use o atalho global ou reinstale o Python com Tcl/Tk. |
| Não ouve nada | `JustSayIt devices` e defina `device`; teste `vad_aggressiveness: 1`. |
| Corta a fala no meio | Aumente `silence_ms` (ex.: 1500). |
| Erra palavras | Use `model: medium` e inclua os termos em `initial_prompt`. |
| Ditado em português com resultados estranhos | Pode ser um modelo só de inglês: rode `JustSayIt setup` (ou `JustSayIt doctor` para ver o aviso). |
| Atalho não funciona | Outro app usa `Ctrl+Alt+D`; troque para `ctrl+shift+d` ou `f9` com `JustSayIt config --set hotkey=ctrl+shift+d`. |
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
