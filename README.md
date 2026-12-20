# 🎙️ VozCode

**Ditado por voz local para o Windows, feito para o [OpenCode](https://opencode.ai).**

Aperte um atalho (ou clique no widget flutuante), fale, e o texto aparece no prompt. O **detector de voz (VAD)** encerra a gravação sozinho quando você faz uma pausa, o **Whisper** transcreve no seu PC (sem enviar áudio para nenhum serviço) e o texto é colado no campo em foco — pronto para revisar e dar Enter.

```
Ctrl+Alt+D  →  "refatora a função de login e roda os testes"  →  texto no prompt do OpenCode
(ou clique no 🎙 flutuante → grava → cola via Ctrl+V na janela que estava ativa)
```

[![CI](https://github.com/pedroFurlaniQA/vozcode/actions/workflows/ci.yml/badge.svg)](https://github.com/pedroFurlaniQA/vozcode/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pedroFurlaniQA/vozcode)](https://github.com/pedroFurlaniQA/vozcode/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6.svg)](#requisitos)

---

## Por que existe

O OpenCode não tem entrada de voz: anexos de áudio não chegam ao modelo e não há botão de microfone. O VozCode resolve isso no nível do sistema operacional, então funciona no OpenCode, no terminal, no editor, no navegador — em qualquer campo de texto.

- 🔒 **100% local**: o áudio nunca sai da sua máquina. Só o modelo é baixado uma vez.
- ⚡ **Sem botão de parar**: o VAD detecta o fim da fala e transcreve automaticamente.
- 🎙 **Widget flutuante opcional**: clique no botão para gravar; ao terminar, ele devolve o foco para a janela anterior e cola com `Ctrl+V`.
- 🧠 **Vocabulário do seu projeto**: `initial_prompt` ensina nomes como `OpenCode`, `commit`, `deploy`.
- ⌨️ **Integração opcional com o OpenCode**: em vez de colar, pode disparar `opencode run "<texto>"`.

## Requisitos

- Windows 10/11
- Python 3.10+ (o instalador instala via `winget` se necessário)
- ~1 GB de espaço livre para o modelo `small`

> Linux e macOS: o código é multiplataforma (o VAD e o Whisper funcionam), mas atalho global, bipes e instalação automática são focados em Windows. Contribuições são bem-vindas.

## Instalação

### Opção 1 — instalador (recomendado)

```powershell
git clone https://github.com/pedroFurlaniQA/vozcode.git
cd vozcode
powershell -ExecutionPolicy Bypass -File install.ps1
```

O script cria um ambiente isolado em `%LOCALAPPDATA%\vozcode`, instala o pacote, adiciona o comando `vozcode` ao PATH e configura o início automático com o Windows (atalho padrão: `Ctrl+Alt+D`).

Opções úteis do instalador: `-Hotkey "ctrl+shift+d"`, `-Model medium`, `-Widget` (abre o widget flutuante junto com o `vozcode run`), `-NoAutostart`, `-NoPath`.

Também dá para rodar direto do GitHub:

```powershell
irm https://raw.githubusercontent.com/pedroFurlaniQA/vozcode/main/install.ps1 | iex
```

### Opção 2 — executável

Baixe `vozcode-windows-x64.zip` em [Releases](https://github.com/pedroFurlaniQA/vozcode/releases), extraia e rode:

```powershell
.\vozcode.exe run
```

### Opção 3 — pipx / pip

```powershell
pipx install vozcode
vozcode run
```

## Uso

```powershell
vozcode run          # fica em segundo plano esperando o atalho (Ctrl+Alt+D)
vozcode widget       # abre o widget flutuante (clique para gravar e colar)
vozcode once         # grava uma fala, transcreve e cola; depois sai
vozcode devices      # lista microfones (para definir "device" no config)
vozcode doctor       # checa dependências, microfone, widget e atalho
vozcode config --open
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

- **Clique** para começar a gravar; clique de novo (ou faça silêncio) para encerrar. Ao terminar, o texto é colado com `Ctrl+V` na janela que estava ativa antes do clique.
- **Arraste** para mover; a posição fica salva em `%LOCALAPPDATA%\vozcode\widget.json`.
- **Botão direito**: gravar/parar, abrir `config.json`, sair do widget.

Como funciona o foco: clicar no widget tira o foco do terminal. O VozCode monitora a janela em primeiro plano (ignorando as próprias janelas) e, antes de colar, chama `SetForegroundWindow` para devolver o foco ao OpenCode/editor/navegador e só então envia o `Ctrl+V`.

Para abrir junto com o `vozcode run` (inclusive no início automático):

```powershell
vozcode config --set widget=true
# ou, uma vez só:
vozcode run --widget
```

> O widget usa o Tkinter que já vem com o Python do Windows. Em instalações mínimas sem Tk, use só o atalho global (o `vozcode doctor` avisa).

### Com o OpenCode

1. `vozcode run` (ou o início automático do Windows) e, se quiser, `vozcode widget`.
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

Arquivo: `%APPDATA%\vozcode\config.json` (criado no primeiro uso).

| Chave | Padrão | Descrição |
| --- | --- | --- |
| `hotkey` | `ctrl+alt+d` | Atalho global (sintaxe da lib `keyboard`) |
| `suppress_hotkey` | `true` | Não deixa o atalho chegar no app em foco |
| `widget` | `false` | Abre o widget flutuante junto com o `vozcode run` |
| `model` | `small` | `tiny`, `base`, `small`, `medium`, `large-v3` |
| `language` | `pt` | Idioma (`auto` detecta) |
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
vozcode config --set model=medium --set hotkey="ctrl+shift+d"
```

## Como funciona

```
┌──────────┐   ┌───────────────┐   ┌──────────────┐   ┌──────────────────┐
│ atalho   │ → │ captura 16 kHz│ → │ VAD (WebRTC) │ → │ faster-whisper   │
│ global   │   │ sounddevice   │   │ fala/silêncio│   │ int8 na CPU      │
└──────────┘   └───────────────┘   └──────────────┘   └────────┬─────────┘
                                                               ↓
                                          ┌───────────────────────────────┐
                                          │ cola (pyperclip + Ctrl+V) ou  │
                                          │ `opencode run "<texto>"`      │
                                          └───────────────────────────────┘
```

| Módulo | Responsabilidade |
| --- | --- |
| `src/vozcode/audio.py` | Captura, VAD WebRTC (com reserva por energia), corte de silêncio |
| `src/vozcode/asr.py` | Carregamento do modelo e transcrição |
| `src/vozcode/app.py` | Estado do ditado (ocioso/gravando/transcrevendo) e atalho global |
| `src/vozcode/output.py` | Colagem, digitação, bipes e envio por CLI |
| `src/vozcode/focus.py` | Janela em foco: lembrar a última janela externa e devolver o foco antes do `Ctrl+V` |
| `src/vozcode/widget.py` | Widget flutuante em Tkinter (clique, arrastar, menu, estados por cor) |
| `src/vozcode/cli.py` | Comandos `run`, `widget`, `once`, `file`, `devices`, `config`, `autostart`, `doctor` |

## Desenvolvimento

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
powershell -ExecutionPolicy Bypass -File build.ps1   # gera o .exe
```

## Solução de problemas

| Sintoma | Causa provável / solução |
| --- | --- |
| Não cola no OpenCode | Cursor fora do prompt, ou terminal sem `Ctrl+V`: use `shift+insert`/`type`. Se o OpenCode roda como administrador, o VozCode também precisa. |
| Widget cola no lugar errado | Clique no widget e o texto foi para outra janela: o foco é devolvido para a última janela ativa antes do clique; se ela foi fechada/minimizada, o texto cai na janela atual. |
| Widget não abre | Falta Tkinter no Python (`vozcode doctor` avisa); use o atalho global ou reinstale o Python com Tcl/Tk. |
| Não ouve nada | `vozcode devices` e defina `device`; teste `vad_aggressiveness: 1`. |
| Corta a fala no meio | Aumente `silence_ms` (ex.: 1500). |
| Erra palavras | Use `model: medium` e inclua os termos em `initial_prompt`. |
| Atalho não funciona | Outro app usa `Ctrl+Alt+D`; troque para `ctrl+shift+d` ou `f9` (`vozcode config --set hotkey=ctrl+shift+d`). |
| Primeira execução demora | É o download do modelo Whisper (uma vez só). |

Log: `%LOCALAPPDATA%\vozcode\vozcode.log`.

## Roadmap

- [x] Widget flutuante clicável, com estados por cor e restauração de foco antes do `Ctrl+V`
- [ ] Janela de preferências (microfone, atalho, modelo) sem editar JSON
- [ ] Suporte a push-to-talk (segurar o atalho)
- [ ] Ícone na bandeja com estado (ouvindo / transcrevendo)
- [ ] Empacotamento para Linux/macOS
- [ ] Pós-processamento opcional (pontuação, comandos falados)

## Contribuindo

Leia [CONTRIBUTING.md](CONTRIBUTING.md). Ideias, bugs e PRs são bem-vindos — abra uma issue.

## Licença

[MIT](LICENSE) © Pedro Furlani
